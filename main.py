"""Write the one-line excuse entry (under 25 words) to entry.txt."""

import os

ENTRY = "Sorry I'm late — my neighbor's cat got locked in my bathroom, and freeing it required a full diplomatic negotiation and one tuna bribe."

assert len(ENTRY.split()) < 25, "entry must stay under 25 words"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
