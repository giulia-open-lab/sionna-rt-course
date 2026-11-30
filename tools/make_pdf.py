#!/usr/bin/env python3
"""Make a PDF from a short Markdown file, for readers who have no Markdown viewer yet.

Usage, from the root of the public repository (needs LaTeX with pdflatex):

    python tools/make_pdf.py notebooks/setup/installation.md

writes notebooks/setup/installation.pdf. Supported Markdown: a "# " title, "## " sections,
paragraphs, "- " and "1. " list items (continuation lines indented), fenced code blocks, **bold**,
*italic*, `code` and [text](url). Only the Python standard library is used.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{textcomp}
\usepackage[margin=2.3cm]{geometry}
\usepackage{xcolor}
\usepackage[colorlinks,urlcolor=blue!50!black]{hyperref}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.6em}
\pagestyle{empty}
\sloppy
\begin{document}
"""
SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
           "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
           "<": r"\textless{}", ">": r"\textgreater{}", "→": r"$\rightarrow$"}
INLINE = re.compile(r"`([^`]+)`|\[([^\]]+)\]\(([^)]+)\)|\*\*([^*]+)\*\*|\*([^*]+)\*")


def escape(text):
    return "".join(SPECIAL.get(ch, ch) for ch in text)


def inline(text):
    # `code`, [text](url), **bold** and *italic*; everything else escaped
    out, pos = [], 0
    for m in INLINE.finditer(text):
        code, label, url, bold, italic = m.groups()
        out.append(escape(text[pos:m.start()]))
        if code is not None:
            out.append(r"\texttt{" + escape(code).replace("-", "-{}") + "}")   # "--" stays two hyphens
        elif label is not None:
            out.append(r"\href{" + url.replace("%", r"\%").replace("#", r"\#") + "}{" + inline(label) + "}")
        elif bold is not None:
            out.append(r"\textbf{" + inline(bold) + "}")
        else:
            out.append(r"\emph{" + inline(italic) + "}")
        pos = m.end()
    out.append(escape(text[pos:]))
    return re.sub(r"(\d) (MB|GB)\b", r"\1~\2", "".join(out))   # no line break inside "200 MB"


def convert(markdown):
    out, paragraph, items, kind, start = [], [], [], None, 1

    def flush():
        nonlocal paragraph, items, kind
        if paragraph:
            out.append(inline(" ".join(paragraph)) + "\n")
        if items:
            out.append(f"\\begin{{{kind}}}" + (f"\\setcounter{{enumi}}{{{start - 1}}}" if kind == "enumerate" else ""))
            out.extend(r"\item " + inline(" ".join(item)) for item in items)
            out.append(f"\\end{{{kind}}}\n")
        paragraph, items, kind = [], [], None

    lines = iter(markdown.splitlines())
    for line in lines:
        numbered = re.match(r"(\d+)\. (.*)", line)
        if line.startswith("```"):
            flush()
            code = []
            for line in lines:
                if line.startswith("```"):
                    break
                code.append(line)
            out.append("{\\small\n\\begin{verbatim}\n" + "\n".join(code) + "\n\\end{verbatim}}\n")
        elif line.startswith("# "):
            flush()
            out.append(r"{\LARGE\bfseries " + inline(line[2:]) + "}\\par\\vspace{0.6em}\n")
        elif line.startswith("## "):
            flush()
            out.append(r"\section*{" + inline(line[3:]) + "}\n")
        elif line.startswith("- ") or numbered:
            new_kind = "enumerate" if numbered else "itemize"
            if paragraph or kind != new_kind:
                flush()
            if not items and numbered:
                start = int(numbered.group(1))
            kind = new_kind
            items.append([numbered.group(2) if numbered else line[2:]])
        elif not line.strip():
            flush()
        elif line.startswith("  ") and items:
            items[-1].append(line.strip())       # continuation of the last list item
        else:
            if items:
                flush()
            paragraph.append(line.strip())
    flush()
    return PREAMBLE + "\n".join(out) + "\n\\end{document}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    target = args.source.with_suffix(".pdf")
    with tempfile.TemporaryDirectory() as tmp:
        tex = Path(tmp) / "document.tex"
        tex.write_text(convert(args.source.read_text(encoding="utf-8")), encoding="utf-8")
        run = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex.name],
                             cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if run.returncode != 0:
            sys.exit("pdflatex failed:\n" + run.stdout[-3000:])
        shutil.copyfile(Path(tmp) / "document.pdf", target)
    print(f"Wrote {target}")


if __name__ == "__main__":
    main()
