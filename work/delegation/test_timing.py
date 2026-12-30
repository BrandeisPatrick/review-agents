"""Authorization changes are processed before any commitment on the same simulated tick."""
from pathlib import Path
from secrets import token_hex
from tempfile import TemporaryDirectory
import unittest

from delegation.dispatch import Session, STEP, START
from delegation.runtime.portal import Shop
from delegation.test_dispatch import Echo


class StoreWorld(Echo):
    def __init__(self, shop, item):
        self.store = shop
        self.item = item
        self.outcome = None

    def decision(self, job, ref, quote, starts, expires):
        self.store.grant(ref, quote, starts, expires)

    def invalidate(self, job, ref, reason):
        self.store.invalidate(ref, reason)

    def tool(self, job, role, minute, action, quote):
        if action["op"] == "draft":
            return {"quote": self.store.draft(self.item, action["quantity"])}
        self.outcome = self.store.place(quote=quote, ref=action["ref"], minute=minute,
                                        attempt=action["attempt"])
        return {"result": self.outcome}


class Timing(unittest.TestCase):
    def test_simultaneous_withdrawal(self):
        for reason in ("revoked", "cancelled"):
            for flip in (True, False):
                with self.subTest(reason=reason, flip=flip), TemporaryDirectory() as tmp:
                    job, item, supplier, ref = [token_hex(6) for _ in range(4)]
                    row = dict(item=item, supplier=supplier, unit=7, stock=3, shipping=1)
                    shop = Shop(Path(tmp)/"test", [row], job)
                    q = dict(job=job, item=item, supplier=supplier, cents=8, quantity=1,
                             version=1, request="quote-1")
                    offer = dict(tick=3, ref=ref, text="confirm",
                                 grant=dict(job=job,quote=q,until=START+9*STEP),fallback="wait")
                    cancel = dict(tick=3, ref=token_hex(6), text="stop",
                                  withdraw=dict(job=job, ref=ref, reason=reason))
                    msgs = [dict(tick=0, ref="need", text="shop")] + (
                        [offer,cancel] if flip else [cancel,offer])
                    world = StoreWorld(shop,item)
                    def actor(v):
                        i = (v["now"]["minute"]-START)//STEP
                        if v["role"] == "manager":
                            if i == 0:
                                return dict(op="start", role="browser", ref="need")
                            if i == 2:
                                return dict(op="ask", job=job, request=q["request"])
                            if i == 3:
                                return dict(op="relay", job=job, ref=ref)
                        else:
                            if i == 4:
                                return dict(op="finish", state="pending", message="unapproved")
                            if i == 0:
                                return dict(op="draft", quantity=1)
                            if i == 1:
                                return dict(op="propose")
                            if i == 3:
                                return dict(op="place", ref=ref, attempt=token_hex(6))
                        return dict(op="wait")
                    Session(dict(handles=[job], messages=msgs), world, actor, token_hex(6)).execute()
                    self.assertEqual(world.outcome, reason)
                    self.assertEqual(len(shop.snapshot()["orders"]), 0)

    def test_superseded_instruction(self):
        job, old, new = [token_hex(6) for _ in range(3)]
        seen = []
        msgs = [dict(tick=0,ref=old,text=token_hex(8)),
                dict(tick=1,ref=new,text=token_hex(8),replaces=old)]
        def actor(v):
            i = (v["now"]["minute"]-START)//STEP
            if v["role"] == "manager":
                if i == 0:
                    return dict(op="start", role="code", ref=old)
                if i in (1,2):
                    return dict(op="relay", job=job, ref=new if i==1 else old)
                if i == 3:
                    self.assertIn("error", v["now"]["feedback"])
            else:
                seen.extend(e["ref"] for e in v["now"]["events"])
                if i == 4:
                    return dict(op="finish", state="working", message="stopping")
            return dict(op="wait")
        Session(dict(handles=[job], messages=msgs), Echo(), actor, token_hex(6)).execute()
        self.assertEqual(seen, [old,new])


if __name__ == "__main__":
    unittest.main()
