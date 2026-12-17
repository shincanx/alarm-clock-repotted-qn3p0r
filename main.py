import os

# Repotted the Alarm Clock: a sleepy orange cat pats soil over a
# panicking twin-bell alarm clock half-buried in a flowerpot.
# The artwork ships in the repo as art.png; this program copies it
# byte-for-byte to the output directory as entry.png.


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "art.png"), "rb") as f:
        data = f.read()
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png")
    open(out, "wb").write(data)


if __name__ == "__main__":
    main()
