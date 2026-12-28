"""Token-level cost estimate. Prices: platform.claude.com pricing page, read 27 Dec 2026 (USD per million tokens)."""
P = {"sonnet": dict(inp=2.0, write=2.5, read=.10, out=10.0), "opus": dict(inp=4.0, write=5.0, read=.20, out=20.0),
     "haiku": dict(inp=.10, write=.125, read=.01, out=.50)}

def chat(calls, new_in, out, fixed=6000, compact_at=150_000, summary=6000, start=0):
    """One chat: every call reads the cached history, writes what is new, and writes `out` tokens."""
    ctx = fixed + start; w = fixed + start; r = 0; o = 0; n = 0
    for _ in range(calls):
        r += ctx; w += new_in; o += out; ctx += new_in + out; w += out
        if ctx > compact_at:
            r += ctx; o += summary; ctx = fixed + summary; w += summary; n += 1
    return dict(write=w, read=r, out=o, compactions=n)

def usd(u, m): p = P[m]; return (u["write"]*p["write"] + u["read"]*p["read"] + u["out"]*p["out"]) / 1e6

if __name__ == "__main__":
    for label, new_in, out in [("light calls", 800, 350), ("middle", 1500, 600), ("heavy calls", 3000, 1000)]:
        for calls in (25, 50):
            a = chat(calls, new_in, out)
            row = []
            for load in (3, 10):
                b = chat(calls*load, new_in, out); row.append(b)
            for m in ("sonnet", "opus"):
                A = usd(a, m); B3 = usd(row[0], m)/3; B10 = usd(row[1], m)/10
                print(f"{label:12s} {calls} calls/job {m:6s} per job run: alone ${A:.2f} | in a chat of 3 ${B3:.2f} | in a chat of 10 ${B10:.2f} "
                      f"(compactions {row[1]['compactions']}) || first guess, 10 jobs, 2 sides, 2 repeats: ${2*10*(A+B10):.0f}")
