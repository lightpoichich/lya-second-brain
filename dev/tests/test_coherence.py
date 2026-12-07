#!/usr/bin/env python3
"""Cohérence du plugin : renvois entre fichiers, fonctions retirées jamais citées.

  python3 dev/tests/test_coherence.py
"""
import os, re, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REMOVED = re.compile(r"_personas|\bpersonas?\b|brief-du-jour|\bcos\b|Chief of Staff|vault-(?:memory|journal|approve)|"
                     r"JOURNAL_|MEMORY_M|`assistants`|entretien\.md|langue-dirigeant|derivation", re.I)


def files(*tops):
    for top in tops:
        path = os.path.join(ROOT, top)
        if os.path.isfile(path):
            yield path
        for root, _, names in os.walk(path):
            for n in names:
                if n.endswith((".md", ".py", ".sh", ".json", ".conf")):
                    yield os.path.join(root, n)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


class Coherence(unittest.TestCase):
    def test_rien_de_retire_n_est_cite(self):
        hits = []
        for p in files("skills", "hooks", "docs", "README.md"):
            hits += [f"{os.path.relpath(p, ROOT)}:{i}: {l.strip()}" for i, l in enumerate(read(p).split("\n"), 1) if REMOVED.search(l)]
        self.assertEqual(hits, [], "\n" + "\n".join(hits))

    def test_references_des_skills_existent(self):
        skills = os.path.join(ROOT, "skills")
        missing = []
        for p in files("skills"):
            skill = os.path.relpath(p, skills).split(os.sep)[0]
            for other, ref in re.findall(r"(?:([a-z-]+)/)?(references/[a-z-]+\.md)", read(p)):
                if not os.path.isfile(os.path.join(skills, other or skill, ref)):
                    missing.append(f"{os.path.relpath(p, ROOT)} : {other or skill}/{ref}")
        self.assertEqual(missing, [])

    def test_scripts_cites_existent(self):
        missing = {f"{os.path.relpath(p, ROOT)} : {s}" for p in files("skills", "docs", "hooks")
                   for s in re.findall(r"\bvault-[a-z-]+\.(?:py|sh)\b", read(p)) if not os.path.isfile(os.path.join(ROOT, "hooks", s))}
        self.assertEqual(missing, set())


if __name__ == "__main__":
    unittest.main(verbosity=2)
