"""The pages of the study as LaTeX, with the text, the equations, the numbers and the figures of the pages, ready for a thesis or a paper.

    python tools/latex.py               latex/: study.tex, a file for each page and references.bib
    python tools/latex.py pdf           the same, and latex/study.pdf (needs latexmk, pdflatex and bibtex)
    python tools/latex.py --self-test   the conversion of the marks of the pages, and that latex/ holds the present pages

Each page becomes one file that \\input reads into another document. The figures are the PDF files beside the images of the pages. Equations, figures and tables keep the numbers of the
pages through the three commands \\pageeq, \\pagefig and \\pagetab of latex/commands.tex, whose other definition there hands the numbering to the document that reads the file. This file is all that a document
with packages of its own needs, and latex/preamble.tex holds the packages of study.tex."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "latex")
WEB = "https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/blob/main/"
THEORY = ("two_level_atom", "dark_states", "motion", "cooling_rates", "d1_line", "magnetic_field", "four_paths", "stretched_pairs", "two_probe_tones")
DOCS = ("MODEL", "RESULTS", "FIRST_EXPERIMENT", "MEASUREMENT", "LIMITATIONS", "TESTING", "DESIGN", "APPARATUS", "MODULATORS", "OPTICS", "IMPLEMENTATIONS", "APPLICATIONS", "OPEN_QUESTIONS", "NOTATION")


def pages():
    """[(the page, the file in latex/ without its ending, the kind of its first heading)] in the order of study.tex"""
    chapters = sorted(d for d in os.listdir(os.path.join(ROOT, "chapters")) if re.match(r"\d\d_", d))
    out = [("theory/%s.md" % n, "theory/" + n, "theory") for n in THEORY] + [("theory/APPENDIX.md", "theory/appendix", "appendix")]
    for d in chapters:
        out += [("chapters/%s/README.md" % d, "chapters/" + d, "chapter"), ("chapters/%s/APPENDIX.md" % d, "chapters/%s_appendix" % d, "appendix")]
    return out + [("docs/%s.md" % n, "docs/" + n.lower(), "page") for n in DOCS]


# the text ---------------------------------------------------------------------------------------------------------------------------------------
SUPER, SUB = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ⁽⁾", "0123456789-+n()")), dict(zip("₀₁₂₃₄₅₆₇₈₉₊₋ₘₙₖ", "0123456789+-mnk"))
GREEK = dict(zip("αβγδεζηθκλμνξπρστφχψωΓΔΘΛΞΠΣΦΨΩϑ", ("alpha beta gamma delta varepsilon zeta eta theta kappa lambda mu nu xi pi rho sigma tau varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Phi Psi Omega vartheta").split()))
SIGNS = {"−": "-", "×": r"\times", "±": r"\pm", "∓": r"\mp", "≈": r"\approx", "≃": r"\simeq", "≤": r"\leq", "≥": r"\geq", "≪": r"\ll", "≫": r"\gg", "→": r"\to", "↔": r"\leftrightarrow", "∝": r"\propto", "≠": r"\neq",
         "√": r"\surd", "∂": r"\partial", "∞": r"\infty", "←": r"\leftarrow", "▲": r"\blacktriangle", "▼": r"\blacktriangledown", "·": r"\cdot", "†": r"^\dagger", "‖": r"\|", "≲": r"\lesssim", "⊗": r"\otimes", "°": r"^\circ", "′": "'", "ħ": r"\hbar", "ℓ": r"\ell",
         "𝒩": r"\mathcal{N}", "𝒜": r"\mathcal{A}", "𝓛": r"\mathcal{L}", "𝓥": r"\mathcal{V}", "ℰ": r"\mathcal{E}", "½": r"\tfrac{1}{2}", "⟨": r"\langle ", "⟩": r"\rangle", "ṙ": r"\dot r", "Ĥ": r"\hat H", "Ŝ": r"\hat S"}
LETTER = "A-Za-zα-ωΑ-Ωϑħℓ𝒩𝒜𝓛𝓥ℰĤŜṙ"
TAIL = r"(?:′|_(?:\{[^}]{1,12}\}|[A-Za-z0-9]+|[α-ωΑ-Ω])′?|[₀-₉₊₋ₘₙₖ]+|[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ]+|†)"
MARK = {"\u0302": r"\hat", "\u0303": r"\tilde", "\u0304": r"\bar"}                                              # the signs that stand above a letter
ATOM = (r"⟨[^⟩|]{1,16}\|(?:[^|⟩]{1,40}\|)?[^⟩|]{1,16}⟩"                                                      # a matrix element or an overlap
        + r"|\|[^|⟩\s][^|⟩]{0,36}⟩(?:⟨[^|⟩]{1,36}\|)?|⟨[^⟩|]{1,24}⟩(?:%s)*" % TAIL                           # a ket, a projector, a mean value
        + r"|(?:(?<![A-Za-z])(?:\d*|[dimn])[A-Za-z]|\d*[α-ωΑ-Ωϑħℓ𝒩𝒜𝓛𝓥ℰĤŜṙ])[\u0302-\u0304]?%s+" % TAIL        # a letter with an index, a power or a prime
        + r"|(?<![A-Za-z])[A-Za-zα-ω]\([a-z]\)(?!\^)|(?<![\w.])\d+\^\{[^}]{1,30}\}"                                     # a function of one variable, or a power in braces
        + r"|(?<![A-Za-z])[A-Za-z]\^\{[^}]{1,30}\}|(?<![A-Za-z])[A-Za-zα-ω]\([A-Za-z]\)\^\{[^}]{1,30}\}|\)\^\{[^}]{1,30}\}"
        + r"|(?<![A-Za-z])[A-Za-z][\u0302-\u0304]|(?<![\w.])[A-Za-z]′? = [−+]?\d+(?:\.\d+)?(?![\w.]*[⁰¹²³⁴⁵⁶⁷⁸⁹⁻])"      # a letter with a sign above it, or with its value
        + r"|\d*[α-λν-ωΑ-Ωϑħℓ𝒩𝒜𝓛𝓥ℰĤŜṙ][\u0302-\u0304]?|\d+(?:\.\d+)?[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+|(?<![\w.])[−±]\d+(?:\.\d+)?|[≈≃≤≥≪≫→←▲▼↔∝≠√∂∞†‖≲⊗×±−∓½°]")
SIGN = {"=", "+", "-", "/", "<", ">"} | {"\\" + s for s in "to approx simeq leq geq ll gg pm times propto neq leftrightarrow leftarrow".split()}
ALONE = re.compile(r"\\mu|\^\\circ|\^\{\d+\}")                                                               # a unit or a mass number, which no letter beside it joins


def joined(s):
    """the text with neighboring formulas written as one: those that touch, those with a sign between them, the argument and the value of a symbol, and the letters that touch a formula"""
    q = re.split(r"(?<!\\)\$", s)                                      # the text at the even places, the formulas at the odd ones
    if len(q) % 2 == 0:
        return s
    k = 1
    while k < len(q):
        f, after = q[k], q[k + 1]
        if ALONE.fullmatch(f) is None:
            m = re.search(r"(?:^|[^A-Za-z\\{}$~\x02])([A-Za-z])$", q[k - 1])
            if m:
                f, q[k - 1] = m.group(1) + " " + f, q[k - 1][:-1]
            m = re.match(r"\(((?:[A-Za-z0-9]|[-+/.()= ]){1,20}?)\)(?![\w(])", after)
            if m and not re.search(r"[A-Za-z]{2}", m.group(1)):
                f, after = "%s(%s)" % (f, m.group(1)), after[m.end():]
            m = re.match(r"([A-Za-z])(?![A-Za-z\\])", after)
            if m:
                f, after = f + " " + m.group(1), after[1:]
            m = re.match(r" (=|<|>) ([-+]?\d+(?:\.\d+)?)(?![\w.]*\d|[-\w])", after)
            if m:
                f, after = "%s %s %s" % (f, m.group(1), m.group(2)), after[m.end():]
        q[k], q[k + 1] = f, after
        if k + 2 < len(q) and (after == "" or after.strip() in SIGN):
            sign = after.strip()
            q[k:k + 3] = [f + (" " if after == "" else " %s " % sign if after != sign else sign) + q[k + 2]]
        elif k + 4 < len(q) and after == " " and q[k + 2] in SIGN and q[k + 3] == " ":
            q[k:k + 5] = ["%s %s %s" % (f, q[k + 2], q[k + 4])]
        else:
            k += 2
    return "$".join(q)


def math(s):
    """a formula of the text in LaTeX, without the dollar signs"""
    s = re.sub("(.)([\u0302-\u0304])", lambda m: "%s{%s}" % (MARK[m.group(2)], m.group(1)), s.replace(r"\|", "|"))
    s = re.sub(r"(?<![A-Za-z\\])(sin|cos|exp|ln|max|min)(?![A-Za-z])", r"\\\1", s)
    s = re.sub(r"_([A-Za-z0-9])(?=[A-Za-z](?:_|[₀-₉⁰¹²³⁴⁵⁶⁷⁸⁹]))", r"_{\1}", s)                     # Omega_pc_1 is the product of Omega_p and c_1
    s = re.sub(r"_(?:\{([^}]*)\}|([A-Za-z0-9]+|[α-ω]))(′?)",
               lambda m: ("'" if m.group(3) else "") + ("_{%s}" % m.group(1) if m.group(1) else "_" + m.group(2) if len(m.group(2)) == 1 else r"_{\mathrm{%s}}" % m.group(2)), s)
    s = re.sub("[%s]+" % "".join(SUPER), lambda m: "^{%s}" % "".join(SUPER[c] for c in m.group(0)), s)
    s = re.sub("[%s]+" % "".join(SUB), lambda m: "_{%s}" % "".join(SUB[c] for c in m.group(0)), s)
    out = ""
    for c in re.findall(r"\\[A-Za-z]+|\\.|.", s):
        new = "\\" + GREEK[c] if c in GREEK else SIGNS.get(c, c)
        out += (" " if re.search(r"\\[A-Za-z]+$", out) and new[:1].isalpha() else "") + new
    out = re.sub(r"'((?:_\{(?:[^{}]|\{[^}]*\})*\}|_\w)?)\^\{([^}]*)\}", r"^{\\prime \2}\1", out)              # a prime beside a power
    out = re.sub(r"\^\{([^}]*)\}((?:_\{(?:[^{}]|\{[^}]*\})*\}|_\w)?) ?'", r"^{\1\\prime}\2", out)
    return re.sub(r"\\surd ?(\\[A-Za-z]+|[A-Za-z0-9])", r"\\sqrt{\1}", re.sub(r"([_^])\\(\w+)", r"\1{\\\2}", out))


def escape(s):
    return re.sub(r"([%&#_{}$])", r"\\\1", s.replace("\\", "")).replace("~", r"\textasciitilde{}").replace("^", r"\textasciicircum{}")


class Text:
    """the conversion of the text of one page, which knows the labels of all pages and the references of its own"""

    def __init__(self, page, known, labels):
        self.page, self.known, self.labels, self.kept = page, known, labels, None

    def link(self, words, url):
        if re.match(r"https?://|mailto:", url):
            return r"\href{%s}{%s}" % (url.replace("%", r"\%").replace("#", r"\#"), self(words))
        path, _, anchor = url.partition("#")
        path = os.path.normpath(os.path.join(os.path.dirname(self.page), path)).replace(os.sep, "/") if path else self.page
        for label in ("%s#%s" % (path, anchor), path):
            if label in self.labels:
                return r"\hyperref[%s]{%s}" % (self.labels[label], self(words))
        return r"\href{%s}{%s}" % ((WEB + path + ("#" + anchor if anchor else "")).replace("%", r"\%").replace("#", r"\#"), self(words))

    def __call__(self, s):
        """the LaTeX of the text s. What is converted already waits in kept behind a sign of its own, also while the words of a link or of an emphasis are converted, and returns at the end"""
        outer = self.kept is None
        if outer:
            self.kept = []

        def keep(tex):
            self.kept.append(tex)
            return "\x00%d\x01" % (len(self.kept) - 1)
        s = re.sub(r"\$`(.+?)`\$", lambda m: keep("$%s$" % m.group(1)), s)
        s = re.sub(r"`([^`]+)`", lambda m: keep(r"\texttt{%s}" % re.sub(r"(\\_|/|\.)", r"\1\\allowbreak{}", escape(m.group(1))).replace("--", "-{}-")), s)
        s = re.sub(r"(\d)([SPDF])<sub>(\d/2)</sub>", lambda m: keep(r"$%s\mathrm{%s}_{%s}$" % m.groups()), s)          # a level of the atom
        s = re.sub(r"([A-Za-z]{2,})<(sub|sup)>(.*?)</\2>", lambda m: m.group(1) + keep("$%s{%s}$" % ("_" if m.group(2) == "sub" else "^", math(m.group(3)))), s)          # a mode or a unit
        s = re.sub(r"<(sub|sup)>(.*?)</\1>", lambda m: "%s{%s}" % ("_" if m.group(1) == "sub" else "^", m.group(2)), s)
        s = re.sub(r"<br ?/?>", " ", re.sub(r"</?(?:b|i|p|a|details|summary)[^>]*>", "", s)).replace(r"\|", "|").replace("&nbsp;", " ")
        s = re.sub(r"\[((?:[^\[\]]|\[[^\]]*\])+)\]\(([^)\s]+)\)", lambda m: keep(self.link(m.group(1), m.group(2))), s)

        def cite(m):
            keys = []
            for part in re.split(r"[,;] ?", m.group(1)):
                a, _, b = part.partition("–")
                keys += [self.known.get(str(k)) for k in range(int(a), int(b) + 1)] if a.isdigit() and b.isdigit() else [self.known.get(part.strip())]
            return keep(r"\cite{%s}" % ",".join(keys)) if keys and all(keys) else m.group(0)
        s = re.sub(r"\[(\d+(?:(?:, ?|–)\d+)*|[A-Z][A-Za-z ]+ \d{4}[a-z]?(?:, [A-Z][A-Za-z ]+ \d{4}[a-z]?)*)\]", cite, s)
        s = re.sub(r"\b(Figs?|Eqs?|Tables?|Sects?)(\.?) ((?:\(?(?:[A-Z]+\.?)?\d+(?:\.\d+)?[a-z]?\)?(?: to | and |, )?)+)", self.refer(keep), s)
        s = re.sub(r"\((?:[a-h](?:, | and | to |–)?)+\)", lambda m: keep(m.group(0).replace("–", "--")), s)                 # the panels of a figure
        s = re.sub(r"\*\*(.+?)\*\*", lambda m: keep(r"\textbf{%s}" % self(m.group(1))), s)
        s = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?!\w)", lambda m: keep(r"\emph{%s}" % self(m.group(1))), s)
        s = re.sub(r"__(.+?)__", lambda m: keep(r"\textbf{%s}" % self(m.group(1))), s)
        s = re.sub(r"(\d) (?=(?:ms|µs|ns|s|kHz|MHz|GHz|THz|Hz|µK|mK|nK|K|G|mG|µm|nm|cm|mm|km|mW|µW|W|dB|percent)\b)", "\\1\x02", s)
        s = re.sub(r"(\d[\d.]*) × 10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: keep(r"$%s\times10^{%s}$" % (m.group(1), "".join(SUPER[c] for c in m.group(2)))), s)
        s = re.sub(r"(\d)°", lambda m: m.group(1) + keep(r"$^\circ$"), s)
        s = re.sub(r"µ([A-Za-z]*)", lambda m: keep(r"$\mu$" + m.group(1)), s)          # with the letters of its unit, which are no symbols
        s = re.sub(ATOM, lambda m: keep("$%s$" % math(m.group(0))), s)
        s = re.sub(r"(?<![\w.$\\{'\x02-])(?<!Appendix )(?<!Part )([b-zB-HJ-Z])(?=[\s,.;:)\x00]|$)(?!\. [A-Z][a-z]+,)", lambda m: keep("$%s$" % m.group(1)), s)          # a letter that stands alone is a symbol
        s = re.sub("([%s]+)" % "".join(SUPER), lambda m: keep("$^{%s}$" % "".join(SUPER[c] for c in m.group(1))), s)
        s = re.sub("([%s]+)" % "".join(SUB), lambda m: keep("$_{%s}$" % "".join(SUB[c] for c in m.group(1))), s)
        s = escape(s).replace("\x02", "~").replace("–", "--").replace("—", "---").replace("·", r"$\cdot$").replace("“", "``").replace("”", "''").replace("′", "$'$")
        if not outer:
            return s
        while "\x00" in s:
            s = re.sub("\x00(\\d+)\x01", lambda m: self.kept[int(m.group(1))], s)
        self.kept = None
        return joined(s)

    def refer(self, keep):
        """a reference to a figure, an equation, a table or a section of the exported pages as \\ref, where its label is known"""
        kinds = {"Fig": "fig", "Eq": "eq", "Tab": "tab", "Sec": "sec"}

        def one(m):
            kind = kinds[m.group(1)[:3] if m.group(1)[:3] in kinds else m.group(1)[:2]]

            def number(q):
                name, part = q.group(1), q.group(2)
                label = self.labels.get("%s:%s" % (kind, name)) or self.labels.get("%s:%s:%s" % (self.page, kind, name))
                return keep((r"\eqref{%s}" if kind == "eq" else r"\ref{%s}") % label) + part if label else q.group(0)
            pattern = r"\(((?:[A-Z]+\.?)?\d+(?:\.\d+)?)()\)" if kind == "eq" else r"((?:[A-Z]+\.?)?\d+(?:\.\d+)?)([a-z]?)"
            return m.group(1) + m.group(2) + "\x02" + re.sub(pattern, number, m.group(3))
        return one


# the references ---------------------------------------------------------------------------------------------------------------------------------
def entry(text):
    """(key, the entry of BibTeX) of a reference as the pages write it: the authors, the journal, the volume in bold, the page and the year"""
    link = re.search(r"\]\((https?://[^)]+)\)", text)
    plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text).rstrip(". ")
    m = re.match(r"(.+?), ((?:\*?[A-Z][\w.&' ]*[\w.])\*?) \*\*(\w+)\*\*,? ([^,;()]+(?:\(R\))?) \((\d{4})\)$", plain)
    plain = plain.replace("et al.", "and others") if m else plain
    family = lambda s: re.sub(r"[^A-Za-z]", "", s.translate(str.maketrans("öäüéèôçćæøíãÖÄÜ", "oaueeoccaoiaOAU")))
    year = re.search(r"\((\d{4})\)", plain) or re.search(r"(\d{4})", plain)
    if m:
        authors = re.split(r", and | and |, ", re.sub(r",? ?\*?(?:et al\.|and others)\*?", " and others", m.group(1)).strip())
        authors = [a for a in authors if a and a != "others"] + (["others"] if "others" in m.group(1) or "et al" in m.group(1) else [])
        fields = [("author", " and ".join(accents(a) for a in authors)), ("journal", escape(m.group(2).strip("* "))), ("volume", m.group(3)), ("pages", m.group(4)), ("year", m.group(5))]
        doi = re.search(r"doi\.org/(\S+)", link.group(1)) if link else None
        fields += [("doi", doi.group(1))] if doi else []
        key = "%s%s_%s" % (family(authors[0].split(".")[-1].split()[-1] if "." in authors[0] else authors[0]), m.group(5), family(m.group(4)) + re.sub(r"\D", "", m.group(4)))
        return key, "@article{%s,\n%s\n}" % (key, ",\n".join("  %s = {%s}" % f for f in fields))
    said = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", plain)
    said = accents(re.sub(r"\*(.+?)\*", r"\\emph{\1}", said.replace("&", r"\&").replace("_", r"\_").replace("³", "$^3$").replace("–", "--")))
    key = family(re.split(r",| and ", plain)[0].split()[-1]) + (year.group(1) if year else "") + ("_" + family(plain)[len(family(plain)) // 2:][:6] if "Steck" in plain else "")
    return key, "@misc{%s,\n  howpublished = {%s%s}\n}" % (key, said, "" if not link or link.group(1) in plain else r", \url{%s}" % link.group(1))


def accents(s):
    marks = {"ö": r'{\"o}', "ä": r'{\"a}', "ü": r'{\"u}', "é": r"{\'e}", "è": r"{\`e}", "ô": r"{\^o}", "ç": r"{\c c}", "ć": r"{\'c}", "æ": r"{\ae}", "ø": r"{\o}", "í": r"{\'i}", "ã": r"{\~a}", "’": "'"}
    return "".join(marks.get(c, c) for c in s)


# the blocks of a page ---------------------------------------------------------------------------------------------------------------------------
HEADING, FIGURE = re.compile(r"^(#{1,4}) (.+)$"), re.compile(r"!\[[^\]]*\]\(([^)]+)\)|<img src=\"([^\"]+)\"[^>]*?(?:width=\"(\d+)(%?)\")?[^>]*>")
CAPTION = re.compile(r"^\*(__.+?__)(.*)\*$", re.S)
TABLE, TITLED = re.compile(r"^\|[-:| ]+\|$", re.M), re.compile(r"^\*(__)?Table ((?:[A-Z]+\.?)?\d+(?:\.\d+)?)\.? ?(.*)\*$", re.S)


LONG = 30                                                          # the rows of a table with paragraphs that fit on a page


def grid(body, tex):
    """a table of a page as tabular, with the columns of long text as paragraphs, and as wide as the line where it would be wider. A long one with paragraphs becomes several with the same head, between which a page can end"""
    rows = [[c.replace("\x03", r"\|").strip() for c in r.replace(r"\|", "\x03").strip().strip("|").split("|")] for r in body.split("\n")]
    head, rest = rows[0], rows[2:]
    plain = lambda c: re.sub(r"\]\([^)]*\)|[*`$_]|\\[a-z]+", "", c)
    longest = [max(len(plain(r[k])) if k < len(r) else 0 for r in rows) for k in range(max(len(r) for r in rows))]
    columns = "".join("X" if v > 34 else "l" for v in longest)
    lined = lambda rest: (" & ".join(tex(c) for c in head) + " \\\\\n" if any(head) else "") + "\\midrule\n" + "".join(" & ".join(tex(c) for c in r) + " \\\\\n" for r in rest)
    lines = lined(rest)
    if "X" in columns and sum(v for v, c in zip(longest, columns) if c == "l") + 2 * len(longest) > 55:
        columns = "l" * len(longest)
    if "X" in columns:
        each = -(-len(rest) // -(-len(rest) // LONG)) if len(rest) > LONG else max(len(rest), 1)
        return "\n\n\\medskip\n".join("\\begin{tabularx}{\\linewidth}{%s}\n\\toprule\n%s\\bottomrule\n\\end{tabularx}" % (columns, lined(rest[k:k + each])) for k in range(0, max(len(rest), 1), each))
    table = "\\begin{tabular}{%s}\n\\toprule\n%s\\bottomrule\n\\end{tabular}" % (columns, lines)
    return "\\resizebox{\\linewidth}{!}{%%\n%s}" % table if sum(longest) + 2 * len(longest) > 92 else table


def slug(title):
    """the anchor that GitHub gives a heading"""
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title).replace("`", "").replace("*", "").strip().lower()
    return re.sub(r"[^\w\- ]", "", s, flags=re.U).replace(" ", "-")


def source(page):
    """the text of a page without the marks of the generated parts, its navigation, its contents and its references, and these references"""
    with open(os.path.join(ROOT, page), encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^\*\*(?:Contents|Parts|Details):\*\*.*$", "", text, flags=re.M)
    text = re.sub(r"^(?:\[[^\]]*\]\([^)]*\)(?: · )?){2,}$", "", text, flags=re.M)
    known, i = {}, text.find("\n## References")
    if i >= 0:
        end = re.search(r"\n(?!\d+\. |- |\s*$)", text[i + 15:])
        for m in re.finditer(r"^(?:(\d+)\.|- \[([^\]]+)\]) (.+)$", text[i:], re.M):
            known[m.group(1) or m.group(2)] = m.group(3)
        text = text[:i] + (text[i + 15 + end.start():] if end else "")
    return text, known


def split(text):
    """the blocks of a page: ("fence", the language, the lines), ("heading", its depth, its title) or ("text", the paragraph)"""
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        if lines[i].lstrip().startswith("```"):
            j = next(k for k in range(i + 1, len(lines)) if lines[k].lstrip().startswith("```"))
            out.append(("fence", lines[i].strip()[3:].strip(), "\n".join(line.strip() if lines[i][:1] == " " else line for line in lines[i + 1:j])))
            i = j + 1
        elif HEADING.match(lines[i]):
            m = HEADING.match(lines[i])
            out.append(("heading", len(m.group(1)), m.group(2)))
            i += 1
        elif lines[i].strip():
            j = i
            while j < len(lines) and lines[j].strip() and not lines[j].lstrip().startswith("```") and not HEADING.match(lines[j]):
                j += 1
            out.append(("text", 0, "\n".join(lines[i:j])))
            i = j
        else:
            i += 1
    return out


def labels():
    """{what a page points to: its label}: the pages and their headings with their anchors, and the numbered figures, equations, tables and sections"""
    out = {}
    for page, name, kind in pages():
        text, _ = source(page)
        base = name.replace("/", ":")
        own = kind == "page"
        for block, depth, body in split(text):
            if block == "heading":
                label = base if depth == 1 else "%s:%s" % (base, re.sub(r"[^a-z0-9-]", "", slug(body).replace("λ", "lambda")))
                out["%s#%s" % (page, slug(body))] = label
                if depth == 1:
                    out[page] = label
                m = re.match(r"(T\.\d+) ", body)
                if m:
                    out["sec:" + m.group(1)] = label
            if block == "fence" and body:
                for n in re.findall(r"\(((?:(?:[A-Z]|\\text\{[A-Z]\})+\.?)?\d+(?:\.\d+)?)\)\s*(?:\\end\{aligned\}\s*)?$", body, re.M):
                    n = re.sub(r"\\text\{([A-Z])\}", r"\1", n)
                    out["%s:eq:%s" % (page, n) if own or "." not in n else "eq:" + n] = "eq:%s%s" % (base + ":" if own or "." not in n else "", n)
            if block == "text":
                m = re.match(r"\*__(?:\[[^\]]*\]\([^)]*\), )?Fig\. ((?:[A-Z]+\.?)?\d+(?:\.\d+)?)", body) or re.match(r"\*__\[Fig\. ((?:[A-Z]+\.?)?\d+(?:\.\d+)?)", body)
                if m:
                    out["%s:fig:%s" % (page, m.group(1)) if own else "fig:" + m.group(1)] = "fig:%s%s" % (base + ":" if own else "", m.group(1))
                m = TITLED.match(body)
                m = m and re.match(r"()(.*)", m.group(2)) and re.match(r"(.*)", m.group(2))
                if m:
                    out["%s:tab:%s" % (page, m.group(1)) if own else "tab:" + m.group(1)] = "tab:%s%s" % (base + ":" if own else "", m.group(1))
    return out


def convert(page, name, kind, marks, bib):
    """the LaTeX of one page"""
    text, listed = source(page)
    known = {}
    for n, said in listed.items():
        key, code = entry(said)
        known[n] = key
        bib.setdefault(key, code)
    tex, base = Text(page, known, marks), name.replace("/", ":")
    blocks, out, i = split(text), ["% written by tools/latex.py from " + page, ""], 0
    label = lambda what, n: marks.get("%s:%s:%s" % (page, what, n)) or marks.get("%s:%s" % (what, n)) or "%s:%s:%s" % (what, base, n)
    seen = set()
    while i < len(blocks):
        block, depth, body = blocks[i]
        follow = blocks[i + 1] if i + 1 < len(blocks) else ("", 0, "")
        if block == "heading":
            title = re.sub(r"^(?:\d+\.|[A-Z]\.|T\.\d+|Theory:) ", "", body)
            if depth == 1:
                if kind == "theory":
                    out.append(r"\pagegroup{%s}\label{%s}" % (tex(title[:1].upper() + title[1:]), base))
                elif kind == "appendix":
                    out.append(r"\pageappendix{%s}" % base)
                else:
                    out.append(r"\chapter{%s}\label{%s}" % (tex(title), base))
            else:
                level = ("section", "subsection", "subsubsection", "paragraph")[min(3, depth - 2)]
                out.append("\\%s{%s}\\label{%s}" % (level, tex(title), marks["%s#%s" % (page, slug(body))]))
        elif block == "fence" and depth == "math":
            m = re.search(r"(?:\\qquad|\\quad)?\s*\(((?:(?:[A-Z]|\\text\{[A-Z]\})+\.?)?\d+(?:\.\d+)?)\)\s*(\\end\{aligned\})?\s*$", body)
            body_, n = (body[:m.start()] + ("\n" + m.group(2) if m.group(2) else ""), re.sub(r"\\text\{([A-Z])\}", r"\1", m.group(1))) if m else (body, "")
            if i and blocks[i - 1][0] == "text" and out and out[-1] == "":            # an equation belongs to the paragraph before it
                out.pop()
            many = "\\begin{aligned}" not in body_ and re.search(r"\\\\\s*\n", body_)
            inner = body_.rstrip() if not many else "\\begin{gathered}\n%s\n\\end{gathered}" % body_.rstrip()
            out.append("\\begin{equation%s}\n%s\n%s\\end{equation%s}" % ("" if n else "*", inner, r"\pageeq{%s}{%s}" % (n, label("eq", n)) + "\n" if n else "", "" if n else "*"))
        elif block == "fence":
            out.append("\\begin{pagecode}\n%s\n\\end{pagecode}" % body)
        elif FIGURE.search(body) and not re.sub(r"</?p[^>]*>|</?a[^>]*>|\s", "", FIGURE.sub("", body)):
            shown = []
            for m in FIGURE.finditer(body):
                path = os.path.normpath(os.path.join(os.path.dirname(page), m.group(1) or m.group(2))).replace(os.sep, "/")
                vector = os.path.splitext(path)[0] + ".pdf"
                shown.append(vector if os.path.exists(os.path.join(ROOT, vector)) else path)
            width = "" if len(shown) == 1 else "[%.2f\\linewidth]" % (0.98 / min(2, len(shown)))          # the largest one: a figure keeps its own size where the text is wider
            images = "\n".join(r"  \pagegraphics%s{%s}" % (width, r"\pageroot/" + s) for s in shown)
            m = CAPTION.match(follow[2]) if follow[0] == "text" else None
            if m:
                bold = re.sub(r"^\[[^\]]*\]\([^)]*\), ", "", m.group(1)[2:-2])
                q = re.match(r"\[?Fig\. ((?:[A-Z]+\.?)?\d+(?:\.\d+)?)(?:\]\([^)]*\))?\.? ?(of \[[^\]]*\]\([^)]*\)\.? ?)?(.*)$", bold, re.S)
                n, title, copied = (q.group(1), q.group(3), ":copy" if q.group(2) else "") if q else ("", bold, "")          # a figure of another page shown again has the number of that page and a label of its own
                again = n in seen
                seen.add(n)
                mark = r"\pagefig{%s}{%s}" % (n, label("fig", n) + copied) if n and not again else ""
                out.append("\\begin{figure}[tbp]\n  \\centering\n%s\n  \\caption{%s\\textbf{%s}%s}\n\\end{figure}" % (images, mark, tex(title.strip()), " " + tex(m.group(2).strip()) if m.group(2).strip() else ""))
                i += 1
            else:
                out.append("\\begin{center}\n%s\n\\end{center}" % images)
        elif TABLE.search(body) or TITLED.match(body) and TABLE.search(follow[2]) and follow[0] == "text":
            above = not TABLE.search(body)                             # the caption of a table stands above it or below it
            table, said = (follow[2], body) if above else (body, follow[2] if follow[0] == "text" else "")
            m = TITLED.match(said)
            table = grid(table, tex)
            if m:
                title, _, rest = m.group(3).partition("__") if m.group(1) else ("", "", m.group(3))
                caption = (r"\textbf{%s}" % tex(title.strip()) if title else "") + (" " if title and rest.strip() else "") + tex(rest.replace("__", "").strip())
                out.append("\\begin{table}[tbp]\n\\centering\\small\n\\caption{\\pagetab{%s}{%s}%s}\n%s\n\\end{table}" % (m.group(2), label("tab", m.group(2)), caption, table))
                i += 1
            else:
                out.append("\\begin{center}\\small\n%s\n\\end{center}" % table)
        elif re.match(r"(?:- |\d+\. )", body):
            kind_ = "itemize" if body.startswith("- ") else "enumerate"
            items, first = re.split(r"\n(?=(?:- |\d+\. ))", body), re.match(r"\d+", body)
            start = "\\setcounter{enumi}{%d}\n" % (int(first.group(0)) - 1) if first and first.group(0) != "1" else ""
            out.append("\\begin{%s}\n%s%s\n\\end{%s}" % (kind_, start, "\n".join("  \\item " + tex(re.sub(r"^(?:- |\d+\. )", "", x).replace("\n", " ").strip()) for x in items), kind_))
        else:
            plain = re.sub(r"</?(?:details|summary|p|b|a|br)[^>]*>", "", body).strip()
            if body.startswith("<summary") or body.startswith("<details"):
                plain = ""
            if plain:
                goes_on = i and blocks[i - 1][:2] == ("fence", "math") and plain[:1].islower()
                out.append(("\\noindent " if goes_on else "") + tex(plain.replace("\n", " ")))
        out.append("")
        i += 1
    return "\n".join(out).rstrip() + "\n"


def study():
    """the document that reads every page"""
    parts, out, last = {"theory": "Theory", "chapter": "Chapters", "page": "The study as a whole"}, [], None
    for page, name, kind in pages():
        if kind in parts and kind != last:
            out += ["", r"\part{%s}" % parts[kind]]
            last = kind
            if kind == "theory":
                out += [r"\renewcommand{\thechapter}{T}", r"\chapter{Theory}\label{theory}"]
            elif kind == "chapter":
                out += [r"\renewcommand{\thechapter}{\arabic{chapter}}", r"\setcounter{chapter}{0}"]
            else:
                out += [r"\setcounter{chapter}{0}", r"\renewcommand{\thechapter}{\Alph{chapter}}"]
        if kind == "chapter":
            out.append(r"\setcounter{chapter}{%d}" % (int(name.split("/")[1][:2]) - 1))
        out.append(r"\input{%s}" % name)
    return "\n".join([r"% written by tools/latex.py", r"\documentclass[11pt,a4paper]{report}", r"\input{preamble}", r"\title{%s}" % "A design for EIT cooling of $^{87}$Rb to the axial ground state\\\\in a hollow-core fiber",
                      r"\author{Michelangelo Dondi}", r"\date{Version %s}" % version(), r"\begin{document}", r"\maketitle", r"\tableofcontents"] + out +
                     ["", r"\bibliographystyle{unsrtnat}", r"\bibliography{references}", r"\end{document}", ""])


OWN = r"""\documentclass[12pt,a4paper,twoside]{book}
\usepackage[protrusion=true]{microtype}
\usepackage[a4paper,margin=2.5cm]{geometry}
\usepackage{titlesec,graphicx,xcolor}
\usepackage[textfont=it]{caption}
\usepackage[backend=biber,style=numeric,sorting=none]{biblatex}
\usepackage[colorlinks=true]{hyperref}
\newcommand{\pageroot}{%s}
\input{%s/latex/commands}
\addbibresource{%s/latex/references.bib}
\begin{document}
\input{%s/latex/%s}
\printbibliography
\end{document}
"""


def pasted(name):
    """the first fault of the page name of latex/ in a document with packages of its own, such as a thesis with biblatex, or an empty text"""
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        root = os.path.join(folder, "clone")                       # a path without spaces, whatever that of the repository
        os.symlink(ROOT, root)
        with open(os.path.join(folder, "own.tex"), "w", encoding="utf-8") as f:
            f.write(OWN % (root, root, root, root, name))
        r = subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "own.tex"], cwd=folder, capture_output=True, text=True, errors="replace")
        with open(os.path.join(folder, "own.log"), encoding="utf-8", errors="replace") as f:
            log = f.read()
        faults = re.findall(r"^! .*", log, re.M) + re.findall(r"Citation '[^']*' .*undefined", log)
        return (faults or ["latexmk ends with %d" % r.returncode])[0] if faults or r.returncode else ""


def version():
    with open(os.path.join(ROOT, "CITATION.cff"), encoding="utf-8") as f:
        return re.search(r'^version: "?([\d.]+)', f.read(), re.M).group(1)


def files():
    """{the file in latex/: its text} of everything that this program writes"""
    marks, bib, out = labels(), {}, {}
    marks["theory/README.md"] = "theory"
    for page, name, kind in pages():
        out[name + ".tex"] = convert(page, name, kind, marks, bib)
    out["references.bib"] = "\n\n".join(bib[k] for k in sorted(bib)) + "\n"
    out["study.tex"] = study()
    return out


def write():
    for name, text in files().items():
        path = os.path.join(OUT, *name.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


def pdf():
    """latex/study.pdf, compiled in a folder of its own beside the sources"""
    build = os.path.join(OUT, "build")
    r = subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-outdir=build", "study.tex"], cwd=OUT, capture_output=True, encoding="utf-8", errors="replace")
    log = os.path.join(build, "study.log")
    with open(log, encoding="utf-8", errors="replace") as f:
        said = f.read()
    print("\n".join(re.findall(r"^(?:!.*|l\.\d+.*|LaTeX Warning: (?:Reference|Citation).*|Output written.*)$", said, re.M)[:60]))
    if r.returncode == 0:
        shutil.copy(os.path.join(build, "study.pdf"), os.path.join(OUT, "study.pdf"))
    return r.returncode


def self_test():
    sys.path.insert(0, ROOT)
    from core.checks import report, finish
    tex = Text("docs/RESULTS.md", {"1": "Morigi2000_4458", "2": "Roos2000_5547"}, {"docs/RESULTS.md#noise": "docs:results:noise", "fig:7.1": "fig:7.1"})
    for said, want in (("⟨n⟩ = 5.2 × 10⁻³", r"$\langle n\rangle = 5.2\times10^{-3}$"), ("|1,−1⟩ of ⁸⁷Rb", r"$|1,-1\rangle$ of $^{87}$Rb"), ("Ω_p/Ω_c at 10 dB", r"$\Omega_p/\Omega_c$ at 10~dB"),
                       ("as shown [1, 2]", r"as shown \cite{Morigi2000_4458,Roos2000_5547}"), ("[noise](#noise)", r"\hyperref[docs:results:noise]{noise}"), ("ω_z/2π of 3 percent", r"$\omega_z/2\pi$ of 3~percent"),
                       ("Fig. 7.1a, `a_b.py` & 5 %", r"Fig.~\ref{fig:7.1}a, \texttt{a\_\allowbreak{}b.\allowbreak{}py} \& 5 \%"), ("|2,+1⟩ → |2′,0⟩", r"$|2,+1\rangle \to |2',0\rangle$")):
        report("the text %s in LaTeX" % said, tex(said) == want, "%s, expected %s" % (tex(said), want))
    key, code = entry("G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).")
    report("a reference as an entry of BibTeX", key == "Morigi2000_4458" and "author = {G. Morigi and J. Eschner and C. H. Keitel}" in code and "volume = {85}" in code, key)
    want, old = files(), []
    for name, text in want.items():
        path = os.path.join(OUT, *name.split("/"))
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != text:
            old.append(name)
    report("latex/ holds the present pages (python tools/latex.py writes them again)", not old, ", ".join(old[:5]))
    images = {os.path.join(ROOT, m) for text in want.values() for m in re.findall(r"\\pagegraphics(?:\[[^\]]*\])?\{\\pageroot/([^}]+)\}", text)}
    lost = sorted(i for i in images if not os.path.exists(i))
    report("every figure of latex/ exists", not lost, "%d figures, %d of them as PDF" % (len(images), sum(i.endswith(".pdf") for i in images)) if not lost else ", ".join(lost[:5]))
    if all(shutil.which(q) for q in ("latexmk", "pdflatex", "biber")):
        fault = pasted("chapters/17_stretched_pair")
        report("a page compiles in a document with packages of its own", not fault, fault)
    left = sorted({c for text in want.values() for c in re.sub(r"\\begin\{pagecode\}.*?\\end\{pagecode\}", "", text, flags=re.S) if ord(c) > 127 and c not in "öäüéèôçćæøíãÖÄÜ"})
    report("no sign is left that LaTeX does not know", not left, " ".join(left))
    finish()


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        write()
        if "pdf" in sys.argv[1:]:
            sys.exit(pdf())
