import os

LINE = "I saw your message, drafted a reply so good I got nervous, "
LINE += "and have been workshopping it with my houseplant ever since."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Approach note: one sentence must confess and charm at
# once. Pure apology is dull, pure deflection is obvious,
# so the line owns the read receipt and earns the laugh
# by being honest faster than expected.

# Revision check: the read receipt is all the setup the
# reader needs, so no extra context is spent. A short
# message was owed; a short sentence is finally sent,
# which is exactly the symmetry the brief rewards.
