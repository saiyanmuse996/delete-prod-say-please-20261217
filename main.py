"""Polite note left after deleting production: a good guest, a bad deploy."""

import os

LINE = (
    "Thank you for having me, and I'm so sorry \u2014 I deleted the "
    "production database by mistake; I've washed up, left biscuits "
    "by the backups, and I'll stay all weekend restoring every row."
)
assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE
assert "production database" in LINE and "sorry" in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
