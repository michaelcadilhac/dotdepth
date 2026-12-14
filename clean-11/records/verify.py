"""Check the draft history against clean-10 and the delivered algorithm against its source."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]
old = root.parent / "clean-10"
records = root / "records"


def digest(data):
    return sha256(data).hexdigest()


def algorithm(data):
    return re.search(rb"\\begin{algorithm}.*?\\end{algorithm}", data, re.S)[0]


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O")
    subprocess.run(["sha256sum", "-c", "records/current.sha256"], cwd=root, check=True)
    before = re.sub(rb"\\input{(common/[^}]+)}\n",
                    lambda m: (old / (m[1].decode() + ".tex")).read_bytes(),
                    (old / "upper-lower.tex").read_bytes())
    patches = sorted(records.glob("?.patch"))
    assert patches
    with TemporaryDirectory() as directory:
        previous = Path(directory) / "source.tex"
        data = before
        for patch in patches:
            previous.write_bytes(data)
            data = subprocess.check_output(["patch", "--batch", "--quiet", "-o", "-",
                                            str(previous), str(patch)])
            hashes = patch.with_suffix(".sha256").read_text().splitlines()
            assert digest(data) == hashes[0].split()[0]
            assert algorithm(data) == algorithm(before)
            print(f"{patch.stem.upper()} matches its source hash and preserves Algorithm 1")
    assert data == (root / "main.tex").read_bytes()
    assert patches[-1].with_suffix(".sha256").read_bytes() == (records / "current.sha256").read_bytes()
    subprocess.run(["qpdf", "--check", "main.pdf"], cwd=root, check=True)
    text = subprocess.check_output(["pdftotext", "-layout", "main.pdf", "-"], cwd=root)
    assert b"??" not in text


if __name__ == "__main__":
    verify()
