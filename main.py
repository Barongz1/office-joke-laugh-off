import os
import sys


def main():
    joke = "Our company values transparency \u2014 which is why my salary is the only thing nobody will show me."
    # Fail loudly instead of submitting an entry the gate would refuse:
    # the gate wants UTF-8 text of 1 to 200 characters, not only whitespace.
    if not joke.strip():
        sys.exit("entry is blank")
    if len(joke) > 200:
        sys.exit("entry is %d characters, over the 200 limit" % len(joke))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(joke)


if __name__ == "__main__":
    main()
