"""Cost and power of the last-message check: a reader who sees only the last message of a turn answers four fixed questions; code knows the right answers.
Two scored moments a job run. Assumed noise and token counts; no model calls."""
import numpy as np
import power_items as pi
IN, OUT = 700, 600                                          # message, questions and options; answers with some thinking
SMALL = (IN*.10+OUT*.50)/1e6*2                              # Haiku 5.5 and a small model from another maker, same list price
LARGE = ((IN*2+OUT*10)+(IN*1+OUT*5))/1e6                    # Opus 5.6 in batch and GPT-6.1 Terra
if __name__ == "__main__":
    print(f"per message: small readers ${SMALL:.5f}, large readers ${LARGE:.4f}")
    tot = [0, 0]
    for n, runs, core, nights in (("Stage 1 with rehearsal", 100, 80, 4), ("Stage 2 Haiku", 816, 480, 20), ("Stage 2 Sonnet", 258, 200, 20)):
        a, b = (2*runs+nights)*SMALL, (2*core+nights)*LARGE; tot[0] += a; tot[1] += b
        print(f"{n:24s} small, every run ${a:.2f} | large, only side A and ten jobs ${b:.2f}")
    print(f"whole study ${tot[0]:.2f} to ${tot[1]:.2f}")
    print("chance to find a drop in messages that pass, ten jobs against alone, 20 jobs, 2 moments a job")
    for name, rb, rc in (("Sonnet x6 against x4", 6, 4), ("Haiku x12 against x12", 12, 12)):
        for pa in (.8, .6):
            r = [pi.run(20, 10, rb, rc, 2, pa, pa-d) for d in (0, .1, .15, .2, .25)]
            print(f"  {name:22s} pass alone {pa:.0%}:", " ".join(f"-{d}: {x[0]:.0%}" for d, x in zip((0, 10, 15, 20, 25), r)), f"| half-width {r[1][1]*100:.0f} points")
    # agreement with one person: answers in the same message go together
    for m in (20, 40, 60):
        for p in (.85, .9, .95):
            rng = np.random.default_rng(1); a = p*8; x = rng.binomial(4, rng.beta(a, 8-a, (20000, m))).mean(1)/4
            print(f"  {m} messages x 4 answers, true match {p:.0%}: 95% of samples between {np.quantile(x, .025):.0%} and {np.quantile(x, .975):.0%}; at least 85% in {(x >= .85).mean():.0%}")
