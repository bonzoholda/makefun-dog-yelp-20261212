"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line (max 199 chars) to /output/entry.txt: a Yelp-style
review of the owner, from the dog's point of view.
"""

import os

LINE = (
    "★★★★☆ Toast crusts rain under the table, the vacuum steals my "
    "hair, and still I return — the warm dent on the couch is "
    "legally mine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
