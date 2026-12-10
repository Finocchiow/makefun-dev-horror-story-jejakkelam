"""One-Sentence Dev Horror Story entry.

Writes the locked one-sentence entry to /output/entry.txt
(falling back to a local output/ folder when /output is absent).
"""

import os

LINE = (
    "For eleven months, my nightly cron job emailed every password-reset "
    "link to the previous tenant's inbox, and I only found out when he "
    "reset the CEO's password and logged in as her."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.count(".") == 1
    assert len(LINE) == 180
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
