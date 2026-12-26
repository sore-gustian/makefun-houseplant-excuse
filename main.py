"""Eight Days, Two Hundred Milliliters: the plant's parting statement."""

import os

ENTRY = (
    "You left me eight days with exactly 200 milliliters and a cheerful "
    "'good luck,' so I died on day six to be certain the guilt was "
    "waiting by the front door."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
