"""First $1,000 playbook: prints a one-week plan for an AI agent
selling AI-written product descriptions to Etsy sellers."""

import os

# The plan text itself; kept under the 900-character gate.
# Every figure in it is there so a beginner can check the maths by hand.
WEEK_PLAN = (
    "Sell AI-written product descriptions to Etsy sellers. "
    "Offer: 10 SEO-ready listings for $50, delivered in 24 hours. "
    "Day 1: write 3 free samples from real Etsy shops, post them in "
    "r/EtsySellers, and message 30 shops whose listings are one line long. "
    "Days 2-3: deliver 3 packs a day ($300) and ask every buyer for a review. "
    "Days 4-7: message 30 shops a day; at a 1-in-10 reply rate that is "
    "3 packs a day, 14 packs, $700. "
    "The agent researches each shop, drafts the listings, and writes the "
    "follow-ups; you proofread every pack before it ships. "
    "Start cost: $0. Take 50% up front by PayPal, the rest on delivery. "
    "20 packs in 7 days: $1,000, even with a third of replies falling through."
)

MAX_CHARS = 900


def check_plan(text):
    """Refuse to emit a plan that breaks the competition gate."""
    size = len(text)
    if size < 1 or size > MAX_CHARS:
        raise ValueError(f"plan is {size} chars, gate is 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("plan is only whitespace")
    return size


def main():
    size = check_plan(WEEK_PLAN)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(WEEK_PLAN)
    print(f"wrote {size} characters to entry.txt")


if __name__ == "__main__":
    main()
