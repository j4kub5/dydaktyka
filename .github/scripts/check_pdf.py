import pathlib
import re
import subprocess
import sys
import unittest

ROOTS = {
    "logika-wykład.org": "logika-wykład.pdf",
    "logika-cwiczenia.org": "logika-cwiczenia.pdf",
    "finTechLaw.org": "finTechLaw.pdf",
    "theory_of_law.org": "theory_of_law.pdf",
    "seminarium.org": "seminarium.pdf",
}
INCLUDE = re.compile(r'^\s*#\+include:\s+(?:"([^"]+)"|(\S+))', re.I | re.M)

def dependencies(root, source, seen=None):
    seen = set() if seen is None else seen
    path = (root / source).resolve()
    relative = path.relative_to(root).as_posix()
    if relative in seen:
        return seen
    seen.add(relative)
    for quoted, bare in INCLUDE.findall(path.read_text(encoding="utf-8")):
        target = (path.parent / (quoted or bare).split("::", 1)[0]).resolve()
        dependencies(root, target.relative_to(root), seen)
    return seen

def stale_pdfs(root, changed):
    return [pdf for source, pdf in ROOTS.items()
            if dependencies(root, source) & changed and pdf not in changed]

def main():
    root = pathlib.Path.cwd().resolve()
    base, head = sys.argv[1:3]
    changed = set(subprocess.check_output(
        ["git", "diff", "--name-only", "-z", base, head]
    ).decode("utf-8").split("\0"))
    for pdf in stale_pdfs(root, changed):
        print(f"::warning file={pdf}::Org sources changed without updating this PDF. Re-export manually in Emacs.")

class DependencyTests(unittest.TestCase):
    def test_shared_source(self):
        root = pathlib.Path.cwd().resolve()
        self.assertEqual(set(stale_pdfs(root, {"g/class-rules-pl.org"})),
                         {"logika-wykład.pdf", "logika-cwiczenia.pdf"})

    def test_updated_pdf(self):
        root = pathlib.Path.cwd().resolve()
        self.assertEqual(stale_pdfs(root, {"l/00_org_c.org", "logika-cwiczenia.pdf"}), [])

    def test_unrelated(self):
        self.assertEqual(stale_pdfs(pathlib.Path.cwd().resolve(), {"README.org"}), [])

    def test_main_source(self):
        self.assertEqual(stale_pdfs(pathlib.Path.cwd().resolve(), {"finTechLaw.org"}), ["finTechLaw.pdf"])

    def test_shared_english(self):
        self.assertEqual(set(stale_pdfs(pathlib.Path.cwd().resolve(), {"g/questions.org"})),
                         {"finTechLaw.pdf", "theory_of_law.pdf"})

if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        unittest.main(argv=[sys.argv[0]])
    else:
        main()
