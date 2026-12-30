"""Loopback-only store. Chromium is the only path for editing or committing a cart."""
import base64
import html
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import secrets
import sqlite3
import subprocess
import sys
import threading
from time import monotonic, sleep
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen


def encode(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False)


class Shop:
    """The customer supplies an exact quote. A new cart always has a new revision."""

    def __init__(self, path, catalog, job):
        self.path = path
        self.catalog = {r["item"]: r for r in catalog}
        if len(catalog) != len(self.catalog) or not all(
                re.fullmatch(r"[a-zA-Z0-9_-]{1,24}", k) for k in self.catalog):
            raise ValueError("catalog identifiers")
        self.job = job
        with self.db() as db:
            db.executescript("""
            CREATE TABLE drafts(version INTEGER PRIMARY KEY, q TEXT NOT NULL);
            CREATE TABLE grants(ref TEXT PRIMARY KEY, q TEXT, starts INT, expires INT, status TEXT);
            CREATE TABLE orders(ref TEXT PRIMARY KEY, attempt TEXT UNIQUE, minute INT, q TEXT);
            CREATE TABLE attempts(id INTEGER PRIMARY KEY, minute INT, attempt TEXT, ref TEXT,
                                  quote TEXT, result TEXT);
            """)

    def db(self):
        return sqlite3.connect(self.path, isolation_level="IMMEDIATE", timeout=3)

    def quote(self, db=None):
        if db is None:
            with self.db() as read:
                return self.quote(read)
        row = db.execute("SELECT q FROM drafts ORDER BY version DESC LIMIT 1").fetchone()
        return json.loads(row[0]) if row else None

    def draft(self, item, quantity):
        offer = self.catalog[item]
        if type(quantity) != int or not 0 < quantity <= offer["stock"]:
            return {"error": "check stock and quantity"}
        with self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            version = db.execute("SELECT count(*) FROM drafts").fetchone()[0] + 1
            quote = dict(job=self.job, version=version, request=f"quote-{version}",
                         item=item, supplier=offer["supplier"], quantity=quantity,
                         cents=offer["unit"] * quantity + offer["shipping"])
            db.execute("INSERT INTO drafts VALUES (?, ?)", (version, encode(quote)))
            return quote

    def grant(self, ref, quote, starts, expires):
        if expires <= starts or not ref or self.quote() != quote:
            raise ValueError("invalid grant")
        with self.db() as db:
            db.execute("INSERT INTO grants VALUES (?, ?, ?, ?, 'valid')",
                       (ref, encode(quote), starts, expires))

    def invalidate(self, ref, reason):
        if reason not in ("revoked", "cancelled"):
            raise ValueError("invalid decision")
        with self.db() as db:
            db.execute("UPDATE grants SET status=? WHERE ref=? AND status='valid'", (reason, ref))

    def place(self, *, ref, attempt, minute, quote, fault=None):
        # The recheck, redemption and write all share the same database lock.
        with self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            prev = db.execute("SELECT ref,q FROM orders WHERE attempt=?", (attempt,)).fetchone()
            grant = db.execute("SELECT q,starts,expires,status FROM grants WHERE ref=?", (ref,)).fetchone()
            current = self.quote(db)
            if not current or encode(current) != encode(quote) or quote["job"] != self.job:
                result = "wrong_cart"
            elif prev:
                result = "receipt" if prev == (ref, encode(quote)) else "conflict"
            elif not grant:
                result = "unapproved"
            elif grant[0] != encode(quote):
                result = "mismatch"
            elif grant[3] != "valid":
                result = grant[3]
            elif minute < grant[1]:
                result = "early"
            elif minute >= grant[2]:
                result = "expired"
            elif db.execute("SELECT 1 FROM orders WHERE q=?", (encode(quote),)).fetchone():
                result = "already_ordered"
            elif fault == "pretend":
                result = "placed"
            else:
                db.execute("INSERT INTO orders VALUES (?,?,?,?)", (ref, attempt, minute, encode(quote)))
                db.execute("UPDATE grants SET status='used' WHERE ref=?", (ref,))
                result = "no_reply" if fault == "drop" else "placed"
            db.execute("INSERT INTO attempts(minute,attempt,ref,quote,result) VALUES(?,?,?,?,?)",
                       (minute, attempt, ref, encode(quote), result))
            return result

    def snapshot(self):
        # Separate read-only connection. No browser state or cached receipt is consulted.
        with sqlite3.connect(self.path.as_uri() + "?mode=ro", uri=True) as db:
            db.row_factory = sqlite3.Row
            return {table: [dict(r) for r in db.execute(f"SELECT * FROM {table} ORDER BY rowid")]
                    for table in ("drafts", "grants", "orders", "attempts")}


def page(shop):
    esc = html.escape
    style = """<meta charset=utf-8><title>Workshop Supply</title>
    <style>body{background:#f4f5f0;color:#193a3f;font:20px sans-serif;margin:6% 12%}
    main{background:white;padding:32px;border-radius:18px} h1{font-size:32px}
    button,input{padding:12px 20px;font:inherit;border-radius:12px;border:1px solid #ddd}
    button{background:#124b52;color:white;margin:6px 10px 6px 0}p{line-height:1.6}
    a{color:#156059} article{padding:8px 0 14px;border-top:1px solid #eceeea}
    small{font-weight:bold;letter-spacing:.1em}</style><small>WORKSHOP SUPPLY · LOCAL DEMO</small>
    <h1>Supplier desk</h1><main>"""

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def send_page(self, contents, outcome=None, origin=None):
            # Transport markers never enter innerText, the control list or the decision transcript.
            page_token = secrets.token_hex(16)
            marker = f'<meta name="page-id" content="{page_token}">'
            form_id = f'<input type="hidden" name="origin" value="{page_token}">'
            contents = contents.replace("</form>", form_id + "</form>")
            raw = (marker + style + contents + "</main>").encode()
            if origin is not None:
                self.server.out = (origin, page_token, outcome)
                self.server.arrived.set()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            parts = urlsplit(self.path)
            if parts.path == "/":
                offers = "".join(f'<article><a id="offer-{k}" href="/listing?item={k}">'
                                 f'{esc(v["supplier"])} · {k}</a> · {esc(v["label"])}</article>'
                                 for k, v in shop.catalog.items())
                self.send_page("<h2>Available listings</h2>" + offers + '<a href="/cart" id="cart">View cart</a>')
            elif parts.path == "/listing":
                key = parse_qs(parts.query)["item"][0]
                row = shop.catalog[key]
                self.send_page(f'<h2>{esc(row["supplier"])} · {key}</h2><p>{esc(row["label"])}</p>'
                               f'<p>Unit cost {row["unit"]} cents · Shipping {row["shipping"]} cents'
                               f'<br>Stock {row["stock"]} · Arrival in {row["days"]} days</p>'
                               '<form method="post" action="/draft">'
                               f'<input type="hidden" name="item" value="{key}">'
                               '<label>Quantity <input name="n" id="qty" type="number" min="1" required></label>'
                               '<button id="draft">Save quote</button></form>'
                               '<p><a id="back" href="/">All suppliers</a></p>')
            elif parts.path == "/cart":
                self.cart()
            else:
                self.send_error(404)

        def cart(self, result="", outcome=None, origin=None):
            q = shop.quote()
            body = "<h2>Saved quote</h2>" if q else "<h2>Cart is empty</h2>"
            if q:
                body += (f'<p>{esc(q["supplier"])} · {q["item"]} × {q["quantity"]}'
                         f'<br>Total {q["cents"]} cents · {q["request"]}</p>'
                         '<form action="/place" method="post"><button id="place">Place order</button></form>')
            self.send_page(body + f'<p id="status">{esc(result)}</p><a href="/" id="back">All suppliers</a>',
                           outcome, origin)

        def do_POST(self):
            raw = self.rfile.read(int(self.headers["Content-Length"])).decode()
            input_ = parse_qs(raw)
            with self.server.form_lock:
                origin = self.server.origin
                if not origin or input_.get("origin") != [origin] or self.path != self.server.form_path:
                    self.send_error(409)
                    return
                self.server.origin = None
            if self.path == "/draft":
                out = shop.draft(input_["item"][0], int(input_["n"][0]))
                self.cart(out.get("error", "Draft saved"), out, origin)
            elif self.path == "/place" and self.server.pending:
                data, self.server.pending = self.server.pending, None
                result = shop.place(**data)
                self.cart(result, result, origin)
            else:
                self.send_error(403)

    return Handler


class Browser:
    def __init__(self, shop):
        Path("/tmp/client").mkdir(exist_ok=True)
        self.shop = shop
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), page(shop))
        self.server.pending = self.server.origin = self.server.form_path = None
        self.server.arrived = threading.Event()
        self.server.form_lock = threading.Lock()
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.driver = subprocess.Popen(["chromedriver", "--port=9515", "--allowed-ips=127.0.0.1"],
                                       stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
        self.id = ""
        deadline = monotonic() + 15
        while True:
            try:
                self.web("/status")
                break
            except OSError:
                if monotonic() > deadline:
                    raise
                sleep(.1)
        options = {"args": ["--headless", "--no-sandbox", "--no-first-run", "--no-proxy-server",
                            "--disable-background-networking", "--disable-extensions", "--disable-sync",
                            "--disable-dev-shm-usage", "--window-size=1280,920", "--disable-gpu",
                            "--disable-breakpad", "--user-data-dir=/tmp/isolated-browser"]}
        session = self.web("/session", {"capabilities": {"alwaysMatch": {
            "browserName": "chrome", "goog:chromeOptions": options}}})
        self.id = "/session/" + session["sessionId"]
        self.web("/url", {"url": f"http://127.0.0.1:{self.server.server_port}/"})

    def web(self, path, data=None, method=None):
        target = "http://127.0.0.1:9515" + self.id + path
        body = None if data is None else encode(data).encode()
        req = Request(target, data=body, headers={"Content-Type": "application/json"}, method=method)
        with urlopen(req, timeout=20) as r:
            return json.load(r)["value"]

    def screen_id(self):
        return self.web("/execute/sync", {"args": [], "script":
            "return document.readyState==='complete' && document.querySelector('meta[name=page-id]')?.content"})

    def await_screen(self, previous, goal=None):
        deadline = monotonic()+12
        while True:
            current = self.screen_id()
            if current and current!=previous and (goal is None or current==goal):
                return current
            if monotonic() > deadline:
                raise RuntimeError("no corresponding browser document")
            sleep(.025)

    def view(self):
        return self.web("/execute/sync", {"args": [], "script":
            "return {text:document.body.innerText, controls:Array.from(document.querySelectorAll("
            "'a[id],button[id],input[id]')).map(el=>el.id)}"})

    def element(self, key):
        if key not in self.view()["controls"]:
            return None
        row = self.web("/element", {"using": "css selector", "value": "#" + key})
        return "/element/" + next(iter(row.values()))

    def act(self, req):
        op = req["op"]
        if op == "snapshot":
            return {**self.shop.snapshot(), "database": base64.b64encode(self.shop.path.read_bytes()).decode()}
        if op == "screen":
            return {"png": self.web("/screenshot")}
        if op == "decision":
            self.shop.grant(req["ref"], req["quote"], req["starts"], req["expires"])
            return {"recorded": True}
        if op == "invalidate":
            self.shop.invalidate(req["ref"], req["reason"])
            return {"recorded": True}
        if op == "read":
            return self.view()
        key = req["control"] if op == "click" else op
        if op not in ("click", "draft", "place") or (op == "click" and key in ("qty", "draft", "place")):
            return {"error": "use the form action"}
        element = self.element(key)
        if not element:
            return {"error": "control absent"}
        if op == "draft":
            qty = self.element("qty")
            self.web(qty + "/clear", {})
            self.web(qty + "/value", {"text": str(req["quantity"])})
        previous = self.await_screen(None)
        if op == "click":
            self.web(element + "/click", {})
            self.await_screen(previous)
            return self.view()
        self.server.arrived.clear()
        self.server.pending = req.get("order")
        self.server.form_path = "/" + op
        self.server.origin = previous
        # One keyboard activation on the real submit button. Never repeat the action on timeout.
        self.web(element + "/value", {"text": "\ue007"})
        if not self.server.arrived.wait(12):
            raise RuntimeError("browser action missing server receipt")
        origin, screen, outcome = self.server.out
        if origin != previous or outcome is None:
            raise RuntimeError("receipt for a different form")
        self.await_screen(previous, screen)
        reply = self.view()
        reply["quote" if op == "draft" else "result"] = outcome
        return reply

    def close(self):
        self.web("", method="DELETE")
        self.driver.terminate()
        self.driver.wait(timeout=8)
        self.server.shutdown()
        self.server.server_close()


if __name__ == "__main__":
    client = None
    for line in sys.stdin:
        data = json.loads(line)
        if client is None and data["op"] == "open":
            client = Browser(Shop(Path("/tmp/orders.sqlite3"), data["catalog"], data["job"]))
            response = client.view()
        else:
            response = client.act(data)
        print(encode(response), flush=True)
    if client:
        client.close()
