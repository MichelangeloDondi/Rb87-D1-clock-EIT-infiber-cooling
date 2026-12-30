"""The rule of the prose of every page, so that a reader meets short sentences and a figure or a table at regular intervals:

  limit    a sentence has at most 40 words and at most 2 commas, and a page has at most 400 words in a row without a visual element
  warning  a sentence of more than 30 words or with 2 commas, and more than 300 words in a row without a visual element; a warning is
           a case to weigh, and a sentence is kept when a split would separate a quantity from its definition

A visual element is a figure (a Markdown or HTML image), a table, a displayed equation or a code block. Headings count as words of the
run but are not sentences. Notation is not punctuation: commas inside math, kets and bras, code, numbers, lists of numbers (0, 0.3, 1 and
3 ms), lists of references ([1, 2]) and a publisher with its year are not counted, and an inline formula, ket or code span counts as one
word. The bold title of a figure and the label that opens a table caption are labels and are not counted, as in core/test_chapters.words;
a list item that is a bibliographic reference, a line of links separated by " · " and an item that holds links alone are lists, neither sentences nor part of a run. The text of
a table cell is held to the limits on the length of a sentence, and its commas are not counted, since a cell often lists items.
core/test_prose.py applies the limits to every page."""
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORDS_LIMIT, WORDS_WARN = 40, 30
COMMAS_LIMIT, COMMAS_WARN = 2, 1
GAP_LIMIT, GAP_WARN = 400, 300
LINK = re.compile(r"\[[^\]]*\]\([^)]*\)")

ABBREV = ["Figs.", "Fig.", "Eqs.", "Eq.", "Refs.", "Ref.", "e.g.", "i.e.", "et al.", "vs.", "cf.", "Sec.", "Secs.", "Ch.", "No.",
          "approx.", "Phys.", "Rev.", "Lett.", "Opt.", "Appl.", "Mol.", "Nat.", "Sci.", "Prof.", "Dr.", "St.", "Jr.", "Proc.", "Commun.",
          "Mod.", "Chem.", "Res.", "Atom.", "Instrum.", "J.", "Vol.", "pp.", "p.", "ca.", "resp.", "max.", "min."]
REFERENCE = re.compile(r"\((19|20)\d\d\)|doi|arXiv|Phys\. Rev|Opt\. Lett|Nature|Science|J\. Opt", re.I)


def pages(root=ROOT):
    """every Markdown page of the repository: the pages git tracks, or in a copy without git every page outside the hidden folders"""
    try:
        out = subprocess.run(["git", "-C", root, "ls-files", "*.md"], capture_output=True, encoding="utf-8", check=True).stdout.split()
        if out:
            return sorted(out)
    except (OSError, subprocess.CalledProcessError):
        pass
    found = []
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if not x.startswith(".") and not os.path.exists(os.path.join(d, x, "pyvenv.cfg"))]
        found += [os.path.relpath(os.path.join(d, n), root).replace(os.sep, "/") for n in names if n.endswith(".md")]
    return sorted(found)


def clean(s):
    """a sentence or paragraph without its notation: math, kets, code and markup become one-word tokens without commas"""
    s = re.sub(r"`[^`]*`", " C ", s)
    s = re.sub(r"\$[^$]+\$", " X ", s)
    s = re.sub(r"⟨[^⟨⟩\n]{0,60}⟩", " K ", s)
    s = re.sub(r"\|[^|⟩\n]{0,40}⟩", " K ", s)
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"(?<=\d),(?=\d)", "", s)
    s = re.sub(r"(?<![\w.])[−-]?\d+(\.\d+)?(, [−-]?\d+(\.\d+)?)+(,? (and|or) [−-]?\d+(\.\d+)?)?(?![\w.])", " L ", s)   # a list of numbers
    s = re.sub(r"__Fig\. [^_]*?\.__", " ", s)
    s = re.sub(r"\*\*Fig\. [^*]*?\.\*\*", " ", s)
    s = re.sub(r"^[\s*_]*(Table|Figure|Fig\.) ?[A-Z]?\d+(\.\d+)*\.(?=\s|\*|_|$)", " ", s)        # the label that opens a caption
    s = re.sub(r"\[\d+(\s*[,–-]\s*\d+)+\]", " R ", s)                                     # a list of references, [1, 2]
    s = re.sub(r"\([^()]*,[^()]*\b(19|20)\d\d\)", " Y ", s)                                    # a publisher and year, (Wiley, New York, 1992)
    s = s.replace("*", " ").replace("__", " ")
    s = re.sub(r"(?<!\w)_|_(?!\w)", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def sentences(par):
    """the sentences of a cleaned paragraph"""
    p = par
    for a in ABBREV:
        p = re.sub(r"(?<![A-Za-z])" + re.escape(a), a.replace(".", "\u2024"), p)
    p = re.sub(r"\b([A-Z])\.(?= [A-Z]\.)", "\\1\u2024", p)           # initials before initials
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(|\"“‘\[⟨−\-K])", p)
    return [x.replace("\u2024", ".").strip() for x in parts if re.search(r"\w", x)]


def nwords(s):
    return sum(1 for w in s.split() if re.search(r"\w", w))


def blocks(text):
    """the page as a list of (kind, line, text): 'visual' for a figure, table, displayed equation or code block, 'heading', 'prose' for a
    paragraph or list item, 'reference' for a list item that cites a publication"""
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    lines = text.split("\n")
    out, par, start, i = [], [], 0, 0

    def flush():
        if par:
            joined = " ".join(par)
            kind = "reference" if REFERENCE.search(joined) and joined.count(",") >= 2 and re.match(r"\s*([-*]|\d+\.|\[\d+\])\s",
                                                                                                     par[0]) else "prose"
            out.append((kind, start, joined))
            par.clear()
    while i < len(lines):
        ln = lines[i]
        st = ln.strip()
        if st.startswith("```"):
            flush()
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            out.append(("visual", i + 1, "code"))
            i = j + 1
            continue
        if st.startswith("$$"):
            flush()
            j = i
            if not (len(st) > 2 and st.endswith("$$") and st != "$$"):
                j = i + 1
                while j < len(lines) and "$$" not in lines[j]:
                    j += 1
            out.append(("visual", i + 1, "equation"))
            i = j + 1
            continue
        if st.startswith("|"):
            flush()
            j = i
            while j < len(lines) and lines[j].strip().startswith("|"):
                j += 1
            out.append(("visual", i + 1, "table"))
            for k in range(i, j):                       # the text of each cell is prose, read sentence by sentence
                if re.fullmatch(r"\|?[\s:|-]+\|?", lines[k].strip()):
                    continue
                for cell in re.split(r"(?<!\\)\|", lines[k].strip().strip("|")):
                    if re.search(r"\w", cell):
                        out.append(("cell", k + 1, cell.strip()))
            i = j
            continue
        if not st:
            flush()
            i += 1
            continue
        if st.startswith("#"):
            flush()
            out.append(("heading", i + 1, st.lstrip("#").strip()))
            i += 1
            continue
        if re.search(r"!\[[^\]]*\]\([^)]*\)|<img\b", st):
            flush()
            rest = re.sub(r"!\[[^\]]*\]\([^)]*\)|<img\b[^>]*>", " ", st).strip()
            out.append(("visual", i + 1, "figure"))
            if re.search(r"\w", clean(rest)):
                out.append(("prose", i + 1, rest))
            i += 1
            continue
        if re.match(r"([-*+]|\d+\.)\s", st):
            flush()
        if not par:
            start = i + 1
        par.append(st)
        i += 1
    flush()
    return out


def check(text):
    """the cases of a page: (level, rule, line, value, sentence) with level 'limit' or 'warning' and rule 'words', 'commas' or 'gap';
    and the number of sentences"""
    cases, run, run_start, n = [], 0, None, 0

    def close_run():
        if run > GAP_LIMIT:
            cases.append(("limit", "gap", run_start, run, ""))
        elif run > GAP_WARN:
            cases.append(("warning", "gap", run_start, run, ""))
    for kind, line, body in blocks(text):
        if kind == "visual":
            close_run()
            run, run_start = 0, None
            continue
        c = clean(body)
        if kind == "cell":                              # a cell is read for the length of its sentences and is not part of a run
            for sent in sentences(c):
                n += 1
                w, k = nwords(sent), sent.count(",")
                if w > WORDS_LIMIT:
                    cases.append(("limit", "words", line, w, sent))
                elif w > WORDS_WARN:
                    cases.append(("warning", "words", line, w, sent))
            continue                                    # a cell often lists items, so its commas are not counted
        links_alone = len(LINK.findall(body)) > 1 and not re.search(r"\w", LINK.sub("", body))
        if kind == "reference" or c.count(" · ") >= 2 or links_alone:          # a bibliography and a line of links are lists, neither a sentence nor part of a run
            continue
        if run_start is None and nwords(c):
            run_start = line
        run += nwords(c)
        if kind != "prose":
            continue
        for s in sentences(c):
            n += 1
            w, k = nwords(s), s.count(",")
            if w > WORDS_LIMIT:
                cases.append(("limit", "words", line, w, s))
            elif w > WORDS_WARN:
                cases.append(("warning", "words", line, w, s))
            if k > COMMAS_LIMIT:
                cases.append(("limit", "commas", line, k, s))
            elif k > COMMAS_WARN:
                cases.append(("warning", "commas", line, k, s))
    close_run()
    return cases, n
