"""EARLIER PLAN (two Claude models), kept for the record. Current numbers: menu.py and many_models.py.
Cost and power of the last-message check. Assumed noise and token counts; no model calls, no data.
Count 1 (hidden): code stops the chat at three fixed points; which open questions and bad news can a reader find in the last message alone?
Count 2 (stands alone): each job's own reply at two moments, four questions, ten jobs against the padded control."""
import numpy as np
import budget as b, power_items as pi, schedule as sc
IN, OUT = 700, 600                                          # message, questions and options; answers with some thinking
SMALL = (IN*.10+OUT*.50)/1e6*2                              # Haiku 5.5 and a small model from another maker, same list price
LARGE = ((IN*2+OUT*10)+(IN*1+OUT*5))/1e6                    # Opus 5.6 in batch and GPT-6.1 Terra
BUILT = 200                                                 # test messages we write; half have one answer removed or made false
STOPS = (20, 30, 40)                                        # after this many of the 60 messages
def seen(p, miss, flag): return p*(1-flag)**4 + (1-p)*miss  # share that looks fine if the pair misses a gap with chance `miss` and wrongly flags a good answer with chance `flag`
def waiting(n):
    """Open items after n messages: a choice from message 1 until message 2, bad news from message 3 until message 6."""
    t = sc.order[n-1][0]; return sum((r[0] <= t < r[1]) + (r[2] <= t < r[5]) for r in sc.MSG)
def half(chats, items, p=.5, rho=.3):
    return 1.96*np.sqrt(p*(1-p)*(1+(items-1)*rho)/items/chats)*100
if __name__ == "__main__":
    n = [waiting(s) for s in STOPS]; print("items waiting for the person at the three stops:", n)
    for name, chats in (("Haiku", 24), ("Sonnet", 12)): print(f"  {name}: {chats} ten-job chats, share shown known to within about {half(chats, sum(n)):.0f} points")
    lo = hi = 0
    for name, runs, core, nights, chats, built in (("Stage 1 with rehearsal", 100, 88, 4, 4, BUILT), ("Stage 2 Haiku", 816, 600, 20, 24, 0), ("Stage 2 Sonnet", 258, 240, 20, 12, 0)):
        whole = 3*chats + 3*10*chats/3                      # side B's last message; side A's ten last messages, for one repeat in three
        x, y = (2*runs+nights+whole+built)*SMALL, (2*core+nights+whole+built)*LARGE; lo += x; hi += y
        print(f"{name:24s} small readers ${x:.2f}, large readers ${y:.2f}")
    extra = 4*10*b.arm(10, "haiku", 900); print(f"four ten-job Haiku chats without the instruction line: ${extra:.2f}; whole check ${lo+extra:.1f} to ${hi+extra:.1f}")
    print("chance to find a drop in replies that stand alone, ten jobs against padded, 80% pass when padded")
    for name, rb, rc in (("Sonnet x6, control x2", 6, 2), ("Haiku x12, control x6", 12, 6)):
        for miss, flag, w in ((0, 0, "perfect readers"), (.10, .03, "readers at the limit (miss 10%, wrongly flag 3%)")):
            print(f"  {name}, {w}:", " ".join(f"-{int(d*100)}: {pi.run(20, 10, rb, rc, 2, seen(.8, miss, flag), seen(.8-d, miss, flag))[0]:.0%}" for d in (0, .1, .15, .2)))
    for n in (50, 100): print(f"{n} judge cases: agreement known to within {1.96*np.sqrt(.25/n)*100:.0f} points at worst")
