"""Planning arithmetic for Review Agents. No task data, random draws or model use.

From the project root run
    PYTHONPATH=work/planning python3 -B research/artifacts/control_arithmetic.py

This checks counts and prices, not actual matching, independence or detection.
Uses the unmodified December menu. All dollar values below include its fee.
"""

from fractions import Fraction

import menu
from budget_options import allocation, prices
from schedule import inside


def message_proxy(histories):
    """Six scheduled user messages per donor. These are not actual agent turns."""
    # Count inclusive 15 percent bounds by cross-multiplication, without rounding.
    return sum(85 * n <= 100 * 6 * histories <= 115 * n for n in inside)


def forecast(jobs, output, miss):
    """Reconstruct each subtotal from whole job counts. Apply fees before rounding."""
    models = menu.O
    k = dict(out=output, miss=miss)
    fee = menu.FEE

    def group(names, **counts):
        return sum(menu.total(name, counts, **k) for name in names)

    alone = group(models, alone=2 * jobs)
    lead = group(models, ten=3 * jobs, pad=2 * jobs)
    replay = group(models[:2], pad=jobs, msgs=0)
    four = alone + lead + replay

    # Checkpoint 05 uses two models, two repeats and two arms.
    five = sum(menu.bare(menu.PRICE[name], ten=2 * jobs, pad=2 * jobs, **k)
               for name in models[:2])
    six = group(models, ten=2 * jobs) + group(models[:1], ten=jobs, pad=jobs)
    seven = group(models, three=jobs, six=jobs)
    eight = group(models, nights=10)
    later = four + five + six + seven + eight + menu.OUTSIDE

    original = prices(allocation(jobs, 3, 2), output, miss)
    if (round(four * fee, 2), round(later * fee, 2)) != (
            original["with_fee_04"], original["with_fee_later"]):
        raise ArithmeticError("The historical comparison no longer reconciles.")

    pilot = sum(menu.study(**k)[:2])
    # This is a sensitivity only. bare() does not bill the standard picker allowance.
    picker = 2 * 2 * 2 * jobs * menu.PICK
    # With no spare qualifying histories, a further full padded repeat needs
    # one additional completed history per job per model in this layout.
    extra = group(models, ten=jobs, pad=jobs, alone=jobs)
    return {name: round(value * fee, 2) for name, value in (
        ("02-03", pilot), ("04 alone runs", alone), ("04 package", four),
        ("04-08 and outside", later), ("05 picker sensitivity", picker),
        ("later with picker", later + picker),
        ("pilot plus later with picker", pilot + later + picker),
        ("one extra paired repeat with donors", extra))}


def main():
    row = allocation(60, 3, 2)
    # These are nominal design counts. A library is shared by ten recipients.
    models, kinds = len(menu.O), len(inside)
    if (models, kinds, sum(inside)) != (3, 10, 409):
        raise ValueError("Check model roster and message schedule before reusing.")
    groups = row["padded_blocks"]
    per_stratum = groups // models
    print("Model by kind strata", models * kinds)
    print("Library slots per stratum", per_stratum,
          "planned alone runs per stratum", row["alone"] // (models * kinds))
    print("Required donor slots", row["donors"], "maximum supply", row["alone"])
    print("Padded recipients", kinds * groups,
          "synthetic links", (kinds - 2) * kinds * groups)
    print("Focal calls and short filler responses in the price model",
          menu.CALLS, menu.TURNS, "combined if both are live",
          menu.CALLS + menu.TURNS)
    print("Other user messages per slot", inside)
    print("Other user messages, mean", float(Fraction(sum(inside), kinds)))
    print("Schedule positions within 15% using only the message proxy",
          {n: message_proxy(n) for n in range(1, kinds - 1)})
    print("Nominal pairs, live chats, padded blocks and df",
          row["pairs"], row["live_chats"], groups, row["df"])
    print("If the two padded repeats share the same six libraries per model,",
          "padded blocks", groups // 2,
          "nominal df", min(row["pairs"], row["live_chats"], groups // 2) - 1)
    for j in (30, 60):
        for label, output, miss in (("baseline", 900, 0), ("stress", 1250, .1)):
            print(j, label, forecast(j, output, miss))


if __name__ == "__main__":
    main()
