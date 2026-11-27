# main.py — news-image-20261126 entry (account b199, numbers variant).
# Standard library only: copies the pre-rendered entry.png into MAKEFUN_OUTPUT_DIR.
# The image is rendered at build time by gen.py (PIL) and committed as entry.png.

# The copy is direct (shutil.copyfile): no temp file, no rename, so the
# output keeps mode 0644 and stays readable by the grader's other user.
# Only the output file itself is chmod'ed; parent directories are never touched.
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    os.makedirs(os.path.dirname(DST) or ".", exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    assert os.path.getsize(DST) > 0, "empty output"


if __name__ == "__main__":
    main()
