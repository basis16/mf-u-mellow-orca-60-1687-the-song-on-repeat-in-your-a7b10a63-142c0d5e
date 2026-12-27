"""Entry for make.fun bounty: The Song on Repeat in Your Headphones the Longest.

Writes one line (1-200 characters, UTF-8) to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Pure standard library,
no network, deterministic: every run produces byte-identical output.
"""
import os

LINE = (
    '"Holocene" by Bon Iver has lived in my headphones since 2019; '
    "when he whispers 'and at once I knew I was not magnificent' on "
    "the last train home, I restart it before the silence can."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
