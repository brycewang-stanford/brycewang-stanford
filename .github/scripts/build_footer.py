#!/usr/bin/env python3
"""Print the shared "StatsPAI ecosystem" README block from ecosystem.json.

Usage:
    python3 .github/scripts/build_footer.py            # print the block
    python3 .github/scripts/build_footer.py README.md  # rewrite the block in a file

The block sits between the two marker comments. A file without markers gets
the block appended. Edit ecosystem.json, never the block itself.
"""
import json
import os
import sys

BEGIN = "<!-- BEGIN statspai-ecosystem (generated from brycewang-stanford/ecosystem.json) -->"
END = "<!-- END statspai-ecosystem -->"
GROUPS = [
    ("flagship", "Library"),
    ("tools-and-evidence", "Tools and evidence"),
    ("skills-and-workflows", "Skills and workflows"),
]
SHORT = {
    "StatsPAI": "causal inference and econometrics in Python, checked against R and Stata",
    "stata-code": "lets coding agents, Jupyter and VS Code drive Stata",
    "statspai-book": "Causal Inference with AI Agents, a free online book in English and Chinese",
    "awesome-econometric-books-with-code": "econometrics textbooks redone in Python and checked against Stata, number by number",
    "p-hacking-lab": "measures specification search by coding agents",
    "Auto-Empirical-Research-Skills": "agent skills for empirical research",
    "Awesome-Journal-Skills": "journal-specific skill packs",
    "Free-Research-Crew": "a crew of RA agents, you stay the PI",
    "Paper-WorkFlow": "staged workflow from idea to draft",
}


def block():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "..", "ecosystem.json"), encoding="utf-8") as f:
        eco = json.load(f)
    owner = eco["owner"]
    lines = [BEGIN, "", "## StatsPAI ecosystem", ""]
    for key, title in GROUPS:
        items = [
            f"[{p['repo']}](https://github.com/{owner}/{p['repo']}) ({SHORT[p['repo']]})"
            for p in eco["projects"] if p["group"] == key
        ]
        lines.append(f"- **{title}.** " + " · ".join(items))
    lines += ["", END]
    return "\n".join(lines)


def main():
    text = block()
    if len(sys.argv) < 2:
        print(text)
        return
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        doc = f.read()
    if BEGIN in doc and END in doc:
        a, b = doc.index(BEGIN), doc.index(END) + len(END)
        doc = doc[:a] + text + doc[b:]
    else:
        doc = doc.rstrip("\n") + "\n\n" + text + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(doc)


if __name__ == "__main__":
    main()
