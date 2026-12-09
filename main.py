"""The First $1,000 Playbook (Account 2).

Writes one short, realistic 7-day plan for making $1,000 in the first
week with an AI agent: an AI booking + FAQ bot sold to local salons
and spas. Plain Python stdlib only.
"""

import os

ENTRY = (
    "Day 1: List 40 local salons and spas from Instagram and Google Maps. "
    "Send each owner a DM with a 30-second demo video of an AI bot answering "
    "booking questions and a screenshot of it confirming an appointment. "
    "Cost: $0, using a free WhatsApp Business account and a 7-day free trial "
    "of the bot tool.\n\n"
    "Days 2-3: About 10 owners reply. Give each a 10-minute video call demo "
    "on their own booking page, then offer setup for a one-time $200, paid in "
    "full before install.\n\n"
    "Days 4-5: Close 5 salons at $200 each. Send each a payment link and "
    "collect the full $200 by card before any work starts. That is $1,000 in "
    "the bank by day 5.\n\n"
    "Days 6-7: Install the bot, 30 minutes per salon: hours, prices, and "
    "booking slots. Turn it on, test one real booking per salon, and hand "
    "over a one-page guide. Total: $1,000 collected, $0 spent, 5 paying "
    "clients live."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
