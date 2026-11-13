#!/usr/bin/env python3
"""Static checks for the midterm report LaTeX sources (prompt 41, section 5).

No TeX compiler is run. The script only reads files under the report folder.

Usage:  python latex_static_check.py [REPORT_DIR] [--inprocess-out FILE]

Checks (ERROR unless stated):
  1  \\begin{X} / \\end{X} match per file (stack order)
  2  braces balanced per file, ignoring \\{ and \\}
  3  every \\input, \\includegraphics, \\bibliography target exists
  4  every \\ref/\\autoref/... has a \\label; no duplicate labels
  5  every \\cite*{key} exists in references.bib; no duplicate bib keys;
     every bib entry has a "% verified-in:" comment above it
  6  every \\addplot table file exists, columns in the options match the
     header, rows have the header width, x values are in "symbolic x coords"
  7  no non-ASCII character outside comments and \\foreignlanguage{vietnamese}{..}
  8  special characters: unescaped & _ # % $ " in text
  9  structure: % DRAFT and % SOURCES lines before every \\chapter/\\section;
     every figure/table has \\caption and \\label; figures fig01..fig10 are
     \\input and \\ref'd; status macros are defined
 10  data sanity: agreement %, cumulative spend, split files, kept <= eligible
 INFO  unreferenced labels, unused bib keys, unknown macros, page estimate,
       list of \\inprocess and \\pending places
"""
import re
import sys
from pathlib import Path

argv = sys.argv[1:]
INPROCESS_OUT = None
if "--inprocess-out" in argv:
    k = argv.index("--inprocess-out")
    INPROCESS_OUT = Path(argv[k + 1])
    del argv[k:k + 2]
args = [a for a in argv if not a.startswith("--")]
ROOT = Path(args[0]).resolve() if args else Path(__file__).resolve().parent.parent / "midterm_2026-11"

errors = []
infos = []


def err(f, line, msg):
    errors.append((str(f), line, msg))


def info(msg):
    infos.append(msg)


def rel(p):
    try:
        return str(Path(p).resolve().relative_to(ROOT)).replace("\\", "/")
    except ValueError:
        return str(p)


# ---------------------------------------------------------------------------
# text helpers
# ---------------------------------------------------------------------------
def blank_verbatim(text):
    """Replace verbatim bodies by blank lines (keeps line numbers)."""
    def repl(m):
        return m.group(1) + "\n" * m.group(2).count("\n") + m.group(3)
    return re.sub(r"(\\begin\{verbatim\})(.*?)(\\end\{verbatim\})", repl, text, flags=re.S)


def strip_comments(text):
    out = []
    for line in text.split("\n"):
        i = 0
        cut = None
        while i < len(line):
            c = line[i]
            if c == "\\":
                i += 2
                continue
            if c == "%":
                cut = i
                break
            i += 1
        out.append(line if cut is None else line[:cut])
    return "\n".join(out)


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def remove_balanced(text, start_pat):
    """Remove 'start_pat{...}' blocks with balanced braces; keep newlines."""
    out = []
    i = 0
    rx = re.compile(start_pat)
    while True:
        m = rx.search(text, i)
        if not m:
            out.append(text[i:])
            break
        out.append(text[i:m.start()])
        j = m.end()
        depth = 1
        while j < len(text) and depth:
            if text[j] == "\\":
                j += 2
                continue
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
            j += 1
        out.append("\n" * text[m.start():j].count("\n"))
        i = j
    return "".join(out)


tex_files = sorted(p for p in ROOT.rglob("*.tex"))
bib_file = ROOT / "references.bib"
raw = {}
clean = {}
for p in tex_files:
    t = p.read_text(encoding="utf-8")
    raw[p] = t
    clean[p] = strip_comments(blank_verbatim(t))

# ---------------------------------------------------------------------------
# 1 begin/end   2 braces
# ---------------------------------------------------------------------------
BE = re.compile(r"\\(begin|end)\{([^}]*)\}")
for p, t in clean.items():
    stack = []
    for m in BE.finditer(t):
        kind, name = m.group(1), m.group(2)
        ln = line_of(t, m.start())
        if kind == "begin":
            stack.append((name, ln))
        else:
            if not stack:
                err(rel(p), ln, f"\\end{{{name}}} without \\begin")
            elif stack[-1][0] != name:
                err(rel(p), ln, f"\\end{{{name}}} closes \\begin{{{stack[-1][0]}}} from line {stack[-1][1]}")
                stack.pop()
            else:
                stack.pop()
    for name, ln in stack:
        err(rel(p), ln, f"\\begin{{{name}}} never closed")

    depth = 0
    i = 0
    first_neg = None
    while i < len(t):
        c = t[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth < 0 and first_neg is None:
                first_neg = line_of(t, i)
        i += 1
    if first_neg is not None:
        err(rel(p), first_neg, "closing brace without opening brace")
    if depth != 0:
        err(rel(p), 0, f"braces unbalanced (net {depth:+d})")

# ---------------------------------------------------------------------------
# 3 file targets
# ---------------------------------------------------------------------------
all_input_targets = {}
for p, t in clean.items():
    for m in re.finditer(r"\\input\{([^}]*)\}", t):
        target = m.group(1).strip()
        cand = ROOT / (target if target.endswith(".tex") else target + ".tex")
        all_input_targets.setdefault(cand.resolve(), []).append((p, line_of(t, m.start())))
        if not cand.exists():
            err(rel(p), line_of(t, m.start()), f"\\input target missing: {target}")
    for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", t):
        target = m.group(1).strip()
        found = False
        for base in (ROOT, ROOT / "figures"):
            for ext in ("", ".png", ".pdf", ".jpg", ".jpeg"):
                if (base / (target + ext)).is_file():
                    found = True
        if not found:
            err(rel(p), line_of(t, m.start()), f"\\includegraphics target missing: {target}")
    for m in re.finditer(r"\\bibliography\{([^}]*)\}", t):
        for b in m.group(1).split(","):
            if not (ROOT / (b.strip() + ".bib")).is_file():
                err(rel(p), line_of(t, m.start()), f".bib file missing: {b}")

# ---------------------------------------------------------------------------
# 4 labels and refs
# ---------------------------------------------------------------------------
labels = {}
label_file = {}
refs = []
for p, t in clean.items():
    for m in re.finditer(r"\\label\{([^}]*)\}", t):
        lab = m.group(1)
        if lab in labels:
            err(rel(p), line_of(t, m.start()), f"duplicate label {lab} (also {labels[lab]})")
        labels[lab] = f"{rel(p)}:{line_of(t, m.start())}"
        label_file[lab] = p
    for m in re.finditer(r"\\(?:ref|autoref|pageref|eqref|cref|Cref|nameref|vref)\{([^}]*)\}", t):
        for lab in m.group(1).split(","):
            refs.append((lab.strip(), p, line_of(t, m.start())))
for lab, p, ln in refs:
    if lab not in labels:
        err(rel(p), ln, f"\\ref to undefined label {lab}")
ref_counts = {}
for lab, p, ln in refs:
    ref_counts.setdefault(lab, []).append(p)
unref = sorted(l for l in labels if l not in ref_counts)
if unref:
    info("labels never referenced (not an error): " + ", ".join(unref))

# ---------------------------------------------------------------------------
# 5 bibliography
# ---------------------------------------------------------------------------
bib_keys = []
if bib_file.is_file():
    braw = bib_file.read_text(encoding="utf-8")
    blines = braw.split("\n")
    entry_rx = re.compile(r"^\s*@(\w+)\s*\{\s*([^,\s]+)\s*,")
    for i, line in enumerate(blines):
        m = entry_rx.match(line)
        if not m or m.group(1).lower() in ("comment", "string", "preamble"):
            continue
        key = m.group(2)
        if key in bib_keys:
            err("references.bib", i + 1, f"duplicate bib key {key}")
        bib_keys.append(key)
        j = i - 1
        while j >= 0 and not blines[j].strip():
            j -= 1
        if j < 0 or not blines[j].lstrip().startswith("% verified-in:"):
            err("references.bib", i + 1, f"entry {key} lacks a '% verified-in:' comment line above it")
    bclean = strip_comments(braw)
    depth = 0
    for i, c in enumerate(bclean):
        if c == "\\":
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
    if depth != 0:
        err("references.bib", 0, f"braces unbalanced (net {depth:+d})")
    for i, line in enumerate(bclean.split("\n")):
        if any(ord(ch) > 127 for ch in line):
            err("references.bib", i + 1, "non-ASCII character")
else:
    err("references.bib", 0, "missing")

cited = set()
for p, t in clean.items():
    for m in re.finditer(r"\\(?:cite|citep|citet|citealp|citealt|citeauthor|citeyear|nocite)\*?(?:\[[^\]]*\]){0,2}\{([^}]*)\}", t):
        for k in m.group(1).split(","):
            k = k.strip()
            if k == "*":
                continue
            cited.add(k)
            if k not in bib_keys:
                err(rel(p), line_of(t, m.start()), f"cited key not in references.bib: {k}")
unused = sorted(set(bib_keys) - cited)
if unused:
    info("bib entries not cited (not printed by BibTeX, not an error): " + ", ".join(unused))
info(f"citations used: {len(cited)} of {len(bib_keys)} bib entries")

# ---------------------------------------------------------------------------
# 6 pgfplots tables
# ---------------------------------------------------------------------------
def read_table(path):
    rows = [ln.split() for ln in path.read_text(encoding="utf-8").split("\n") if ln.strip() and not ln.lstrip().startswith("%")]
    return rows

for p, t in clean.items():
    for ax in re.finditer(r"\\begin\{axis\}(.*?)\\end\{axis\}", t, flags=re.S):
        block = ax.group(1)
        base_ln = line_of(t, ax.start())
        sym = re.search(r"symbolic x coords\s*=\s*\{([^}]*)\}", block)
        symset = set(s.strip() for s in sym.group(1).split(",")) if sym else None
        for m in re.finditer(r"\\addplot[^;]*?\btable\s*(?:\[([^\]]*)\])?\s*\{([^}]*)\}", block, flags=re.S):
            opts = m.group(1) or ""
            fpath = ROOT / m.group(2).strip()
            ln = base_ln + block.count("\n", 0, m.start())
            if not fpath.is_file():
                err(rel(p), ln, f"\\addplot table file missing: {m.group(2)}")
                continue
            rows = read_table(fpath)
            header = rows[0]
            for row_i, row in enumerate(rows[1:], start=2):
                if len(row) != len(header):
                    err(rel(fpath), row_i, f"row has {len(row)} columns, header has {len(header)}")
            cols = {}
            for key in ("x", "y", "meta"):
                mm = re.search(r"(?:^|,)\s*" + key + r"\s*=\s*([^,\]]+)", opts)
                if mm:
                    cols[key] = mm.group(1).strip()
            for key, name in cols.items():
                if name.isdigit():
                    if int(name) >= len(header):
                        err(rel(p), ln, f"column index {name} out of range for {m.group(2)}")
                elif name not in header:
                    err(rel(p), ln, f"column '{name}' ({key}) not in header {header} of {m.group(2)}")
            if symset is not None and "x" in cols and cols["x"] in header:
                xi = header.index(cols["x"])
                for row in rows[1:]:
                    if row[xi] not in symset:
                        err(rel(p), ln, f"x value '{row[xi]}' of {m.group(2)} not in symbolic x coords")

# ---------------------------------------------------------------------------
# 7 non-ASCII outside comments and Vietnamese blocks
# ---------------------------------------------------------------------------
for p, t in clean.items():
    tv = remove_balanced(t, r"\\foreignlanguage\{vietnamese\}\{")
    for i, line in enumerate(tv.split("\n"), start=1):
        bad = [ch for ch in line if ord(ch) > 127]
        if bad:
            err(rel(p), i, "non-ASCII character outside Vietnamese block/comment: " + "".join(sorted(set(bad))))
for p in ROOT.rglob("*.dat"):
    for i, line in enumerate(p.read_text(encoding="utf-8").split("\n"), start=1):
        if any(ord(ch) > 127 for ch in line):
            err(rel(p), i, "non-ASCII character in data file")

# ---------------------------------------------------------------------------
# 8 special characters
# ---------------------------------------------------------------------------
TABULAR_ENVS = {"tabular", "tabularx", "tabular*", "longtable", "array", "align", "align*", "aligned",
                "matrix", "pmatrix", "cases", "split", "eqnarray", "eqnarray*"}
MATH_ENVS = {"equation", "equation*", "align", "align*", "aligned", "eqnarray", "eqnarray*", "displaymath", "math"}


def mask_math(text):
    """Blank out math so that _ and ^ are not flagged there."""
    text = re.sub(r"\\begin\{(equation\*?|align\*?|eqnarray\*?|displaymath)\}.*?\\end\{\1\}",
                  lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    text = re.sub(r"\\\[.*?\\\]", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    text = re.sub(r"\\\(.*?\\\)", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    text = text.replace("\\$", "\x01\x01")
    text = re.sub(r"\$[^$]*\$", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    return text.replace("\x01\x01", "\\$")


for p, t in clean.items():
    name = rel(p)
    # percent after a digit (accidental comment start)
    for i, line in enumerate(raw[p].split("\n"), start=1):
        if line.lstrip().startswith("%"):
            continue
        if re.search(r"(?<!\\)\d%", line):
            err(name, i, "unescaped % after a digit (starts a comment): write \\%")
    # dollar balance per paragraph
    paras = re.split(r"\n\s*\n", t)
    pos = 0
    for para in paras:
        pl = line_of(t, t.find(para, pos)) if para else 0
        pos += len(para)
        if para.replace("\\$", "").count("$") % 2 == 1:
            err(name, pl, "odd number of $ in paragraph")
    # straight double quotes
    for i, line in enumerate(t.split("\n"), start=1):
        if '"' in line:
            err(name, i, 'straight double quote: use ``..\'\' ')
    # & outside tabular-like environments
    events = []
    for m in BE.finditer(t):
        events.append((m.start(), m.group(1), m.group(2)))
    for m in re.finditer(r"(?<!\\)&", t):
        events.append((m.start(), "amp", ""))
    events.sort()
    env_stack = []
    for pos_, kind, nm in events:
        if kind == "begin":
            env_stack.append(nm)
        elif kind == "end":
            if env_stack:
                env_stack.pop()
        else:
            if not any(e in TABULAR_ENVS for e in env_stack):
                src_line = t.split("\n")[line_of(t, pos_) - 1]
                if src_line.lstrip().startswith("\\usepackage"):
                    continue  # package option such as sort&compress
                err(name, line_of(t, pos_), "unescaped & outside a tabular/align environment")
    # underscores and carets in text mode
    tm = mask_math(t)
    tm = remove_balanced(tm, r"\\detokenize\{")
    tm = re.sub(r"\\fileb\{[^}]*\}\{[^}]*\}", lambda m: " " * len(m.group(0)), tm)
    tm = re.sub(r"\\file\{[^}]*\}", lambda m: " " * len(m.group(0)), tm)
    tm = re.sub(r"\\addplot[^;]*;", lambda m: "\n" * m.group(0).count("\n"), tm, flags=re.S)
    tm = re.sub(r"\\(?:label|ref|autoref|pageref|eqref|input|includegraphics|bibliography|bibliographystyle|"
                r"cite[a-z]*|usepackage|usetikzlibrary|documentclass|geometry|hypersetup|graphicspath|"
                r"url|href|pgfplotsset|captionsetup|setlength|definecolor|newcommand|renewcommand|"
                r"DeclareRobustCommand|newenvironment|newcolumntype|setlist|tikzset|newif)\*?"
                r"(?:\[[^\]]*\])?(?:\{[^}]*\})?", lambda m: " " * len(m.group(0)), tm)
    if name in ("macros.tex", "main.tex"):
        continue
    orig_lines = t.split("\n")
    for i, line in enumerate(tm.split("\n"), start=1):
        if re.search(r"(?<!\\)_", line):
            err(name, i, "unescaped _ in text mode")
        if "#" in line and not re.search(r"\\(newcommand|renewcommand|DeclareRobustCommand|newenvironment)", orig_lines[i - 1]):
            if re.search(r"(?<!\\)#", line):
                err(name, i, "unescaped # in text")

# ---------------------------------------------------------------------------
# 9 structure
# ---------------------------------------------------------------------------
DRAFT = "% DRAFT (AI-assisted, to be rewritten by the authors)"
for p, t in raw.items():
    name = rel(p)
    lines = t.split("\n")
    if not lines[0].startswith("% ") and name != "main.tex":
        err(name, 1, "file does not start with a comment header")
    if name not in ("main.tex",) and not any(l.startswith(DRAFT) for l in lines[:4]):
        err(name, 1, "missing '% DRAFT (AI-assisted, to be rewritten by the authors)' in the first lines")
    if name.startswith(("chapters/", "appendices/", "frontmatter/")):
        for i, line in enumerate(lines):
            if re.match(r"\s*\\(chapter|section)\*?\{", line):
                prev = [l for l in lines[max(0, i - 2):i]]
                ok = (len(prev) == 2 and prev[0].startswith(DRAFT) and prev[1].startswith("% SOURCES:"))
                if not ok:
                    err(name, i + 1, "\\chapter/\\section is not directly preceded by '% DRAFT' and '% SOURCES:' lines")
    if name.startswith(("chapters/", "appendices/")):
        pass

# float environments need caption and label
for p, t in clean.items():
    for m in re.finditer(r"\\begin\{(figure|table)\*?\}(.*?)\\end\{\1\*?\}", t, flags=re.S):
        body = m.group(2)
        ln = line_of(t, m.start())
        if "\\caption" not in body:
            err(rel(p), ln, f"{m.group(1)} without \\caption")
        if "\\label" not in body:
            err(rel(p), ln, f"{m.group(1)} without \\label")
    for m in re.finditer(r"\\begin\{longtable\}(.*?)\\end\{longtable\}", t, flags=re.S):
        if "\\caption" not in m.group(1) and rel(p) != "frontmatter/abbreviations.tex":
            err(rel(p), line_of(t, m.start()), "longtable without \\caption")

# figures fig01..fig10
fig_files = sorted((ROOT / "figures").glob("fig*.tex"))
if len(fig_files) != 12:
    err("figures", 0, f"expected 12 figure files, found {len(fig_files)}")
for fp in fig_files:
    users = all_input_targets.get(fp.resolve(), [])
    if len(users) != 1:
        err(rel(fp), 0, f"figure is \\input {len(users)} times (expected exactly once)")
    flabs = [l for l, f in label_file.items() if f == fp]
    if not flabs:
        err(rel(fp), 0, "figure file has no label")
    outside = False
    for l in flabs:
        for q in ref_counts.get(l, []):
            if q != fp:
                outside = True
    if flabs and not outside:
        err(rel(fp), 0, "no \\ref to any label of this figure from another file")
    sub_used = [l for l in flabs if ref_counts.get(l)]
    info(f"{rel(fp)}: labels {', '.join(flabs)}; referenced from {sorted(set(rel(q) for l in flabs for q in ref_counts.get(l, [])))}")

# macros defined / used
mac_text = clean.get(ROOT / "macros.tex", "") + clean.get(ROOT / "main.tex", "")
defined = set(re.findall(r"\\(?:newcommand|renewcommand|DeclareRobustCommand|providecommand)\*?\{\\([A-Za-z]+)\}", mac_text))
defined |= set(re.findall(r"\\newenvironment\{([A-Za-z]+)\}", mac_text))
defined |= set(re.findall(r"\\newif\\(if[A-Za-z]+)", mac_text))
for p, t in clean.items():
    for m in re.finditer(r"\\(st[A-Z][A-Za-z]*)\b", t):
        if m.group(1) not in defined:
            err(rel(p), line_of(t, m.start()), f"undefined status macro \\{m.group(1)}")
    for m in re.finditer(r"\\begin\{(keybox)\}", t):
        if "keybox" not in defined:
            err(rel(p), line_of(t, m.start()), "keybox environment not defined")

KNOWN = set("""
documentclass usepackage begin end chapter section subsection paragraph label ref cite citep citet input includegraphics
bibliography bibliographystyle appendix tableofcontents listoffigures listoftables maketitle clearpage pagenumbering
geometry graphicspath hypersetup setlength renewcommand newcommand DeclareRobustCommand newenvironment newcolumntype
newif newsavebox setlist captionsetup definecolor usetikzlibrary pgfplotsset tikzset addcontentsline chapter
textbf textit texttt emph textcolor fcolorbox colorbox parbox noindent par medskip smallskip bigskip small footnotesize
scriptsize tiny large Large bfseries itshape centering raggedright arraybackslash hfill vfill vspace hspace quad qquad
item caption subcaption subfigure toprule midrule bottomrule endhead endfirsthead endfoot endlastfoot cmidrule hline
foreignlanguage titlepage resizebox linewidth textwidth columnwidth dimexpr relax allowbreak detokenize ifshowauthortodos
showauthortodostrue showauthortodosfalse fi usebox savebox ttfamily strut mathrm text mathbf mathit kappa pi times le ge
ldots dots cdot leq geq in neq approx blacksquare pm sim mathcal underline url FloatBarrier fill draw node path foreach
coordinate addplot legend axis tikzpicture figure table tabularx longtable tabular verbatim itemize enumerate equation
document center flushright flushleft minipage lrbox tabcolsep arraystretch strut hbox the textsc textrm textsf footnote
S T U H B Delta Big big left right sqrt frac sum prod binom pgfmathprintnumber pgfplotspointmeta pgfmathparse
inprocess inprocessblock pending todoauthor file fileb mk statuslegend keybox pdfoutput nobreakspace space
sCompleted sCompletedDEV sInProgress sPending sPlanned sGated sFuture arr arrd box
gbar gdia pgfplotstableread
""".split())
KNOWN |= defined
unknown = {}
for p, t in clean.items():
    t_nodbl = t.replace("\\\\", "  ")
    for m in re.finditer(r"\\([A-Za-z]+)", t_nodbl):
        nm = m.group(1)
        if nm not in KNOWN:
            unknown.setdefault(nm, []).append(f"{rel(p)}:{line_of(t, m.start())}")
if unknown:
    info("macros not in the known list (review by eye, not an error): " + "; ".join(
        f"\\{k} ({v[0]}{' +' + str(len(v) - 1) if len(v) > 1 else ''})" for k, v in sorted(unknown.items())))

# ---------------------------------------------------------------------------
# 10 data sanity
# ---------------------------------------------------------------------------
def table_dict(path):
    rows = read_table(path)
    h = rows[0]
    return h, [dict(zip(h, r)) for r in rows[1:]]


try:
    h, rows = table_dict(ROOT / "data" / "grading_agreement.dat")
    for r in rows:
        pct = 100.0 * int(r["matches"]) / int(r["n"])
        if abs(pct - float(r["agreement_pct"])) > 0.06:
            err("data/grading_agreement.dat", 0, f"{r['stage']}: agreement_pct {r['agreement_pct']} != {pct:.2f}")
    d = {r["stage"]: r for r in rows}
    if int(d["G2w0"]["matches"]) + int(d["G2v1"]["matches"]) + int(d["G2v2"]["matches"]) != int(d["G2all"]["matches"]):
        err("data/grading_agreement.dat", 0, "G2 per-view matches do not add up to G2all")
    if int(d["G2all"]["n"]) != 3 * int(d["G2w0"]["n"]):
        err("data/grading_agreement.dat", 0, "G2all n is not 3 x per-view n")

    h, rows = table_dict(ROOT / "data" / "t0_spend_by_stage.dat")
    run = 0.0
    nreq = 0
    for r in rows:
        run += float(r["settled_usd"])
        nreq += int(r["requests"])
        if abs(run - float(r["cumulative_usd"])) > 0.00002:
            err("data/t0_spend_by_stage.dat", 0, f"{r['stage']}: cumulative {r['cumulative_usd']} != running sum {run:.6f}")
    info(f"spend rows: {nreq} requests, ledger sum {run:.4f} USD (key total in brief: 16.18 incl. late pass)")

    h, allrows = table_dict(ROOT / "data" / "pgen1_partA_times.dat")
    _, mfg = table_dict(ROOT / "data" / "pgen1_partA_times_mfg.dat")
    _, stf = table_dict(ROOT / "data" / "pgen1_partA_times_stf.dat")
    key = lambda r: (r["seed"], r["seconds"], r["artifact_count"])
    if sorted(key(r) for r in allrows if r["industry"] == "manufacturing") != sorted(key(r) for r in mfg):
        err("data/pgen1_partA_times_mfg.dat", 0, "differs from manufacturing rows of pgen1_partA_times.dat")
    if sorted(key(r) for r in allrows if r["industry"] != "manufacturing") != sorted(key(r) for r in stf):
        err("data/pgen1_partA_times_stf.dat", 0, "differs from staffing rows of pgen1_partA_times.dat")
    for nm, sel in (("manufacturing", mfg), ("staffing", stf)):
        v = [float(r["seconds"]) for r in sel]
        info(f"Part A {nm}: n={len(v)} mean={sum(v)/len(v):.3f} min={min(v):.3f} max={max(v):.3f}")

    h, rows = table_dict(ROOT / "data" / "pgen1_partB_coverage.dat")
    kept = 0
    for r in rows:
        kept += int(r["kept"])
        if int(r["kept"]) > int(r["eligible"]):
            err("data/pgen1_partB_coverage.dat", 0, f"{r['label']}: kept > eligible")
        if int(r["mismatches"]) != 0:
            err("data/pgen1_partB_coverage.dat", 0, f"{r['label']}: mismatches != 0")
    info(f"Part B kept targets: {kept}")
    if kept != 357:
        err("data/pgen1_partB_coverage.dat", 0, f"kept total {kept} != 357 stated in the text")
except Exception as e:  # noqa: BLE001
    err("data", 0, f"data sanity check failed: {e!r}")

# ---------------------------------------------------------------------------
# listing of unfinished places, page estimate
# ---------------------------------------------------------------------------
places = []
for p, t in clean.items():
    for m in re.finditer(r"\\(inprocess|pending)\{", t):
        j = m.end()
        depth = 1
        while j < len(t) and depth:
            if t[j] == "\\":
                j += 2
                continue
            if t[j] == "{":
                depth += 1
            elif t[j] == "}":
                depth -= 1
            j += 1
        txt = re.sub(r"\s+", " ", t[m.end():j - 1]).replace("\\_", "_")
        places.append((rel(p), line_of(t, m.start()), m.group(1), txt))
for m in places:
    if not m[3].strip():
        err(m[0], m[1], f"empty \\{m[2]}")
info(f"unfinished places (\\inprocess / \\pending): {len(places)}")
if INPROCESS_OUT:
    INPROCESS_OUT.write_text("\n".join(f"{a}:{b}\t{c}\t{d}" for a, b, c, d in places) + "\n", encoding="utf-8")

words = 0
floats = {"figure": 0, "table": 0}
for p, t in clean.items():
    name = rel(p)
    if not name.startswith("chapters/"):
        continue
    body = t
    for env in ("figure", "table", "longtable", "keybox"):
        body = re.sub(r"\\begin\{" + env + r"\}.*?\\end\{" + env + r"\}", " ", body, flags=re.S)
    body = re.sub(r"\\(?:input|label|ref|cite[a-z]*|FloatBarrier)\{[^}]*\}", " ", body)
    body = re.sub(r"\\begin\{[^}]*\}|\\end\{[^}]*\}", " ", body)
    body = mask_math(body)
    body = re.sub(r"\\[A-Za-z]+\*?", " ", body)
    body = re.sub(r"[{}~\\]", " ", body)
    wc = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'.,\-]*", body))
    words += wc
    info(f"words in {name}: {wc}")
    for env in ("figure", "table"):
        floats[env] += len(re.findall(r"\\begin\{" + env + r"\}", t))
# figures that are \input from chapters
figs_in_chapters = sum(1 for fp in fig_files if any(rel(u[0]).startswith("chapters/") for u in all_input_targets.get(fp.resolve(), [])))
n_chap = sum(1 for p in clean if rel(p).startswith("chapters/"))
pages = words / 520.0 + figs_in_chapters * 0.55 + (floats["table"]) * 0.33 + n_chap * 0.3
info(f"main body (chapters 1-8): about {words} words of running text, {figs_in_chapters} figures, {floats['table']} tables")
info(f"page estimate for the main body (words/520 + 0.55 per figure + 0.33 per table + 0.3 per chapter break): about {pages:.1f} pages (target 15-25; rough, not compiled)")

# ---------------------------------------------------------------------------
# report
# ---------------------------------------------------------------------------
print(f"Static check of {ROOT}")
print(f"  {len(tex_files)} .tex files, {len(bib_keys)} bib entries, {len(labels)} labels, {len(refs)} refs")
for f, ln, msg in sorted(errors):
    print(f"ERROR {f}:{ln}: {msg}")
for m in infos:
    print("INFO  " + m)
print(f"RESULT: {len(errors)} error(s)")
sys.exit(1 if errors else 0)
