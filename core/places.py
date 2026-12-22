"""Where the parts of the study lie: the numbered chapters in chapters/, the theory in theory/ and the pages in docs/."""
import os
import re

THEORY = "theory"


def path(name):
    """the folder of a chapter, or of the theory, from the top of the repository, as a link writes it: chapters/07_f1_interference"""
    return name if name == THEORY else "chapters/" + name


def folder(root, name):
    """the folder of a chapter, or of the theory, on the disk"""
    return os.path.join(root, *path(name).split("/"))


def top(directory):
    """the top of the repository from the folder of a chapter or of the theory"""
    here = os.path.abspath(directory)
    return os.path.dirname(here if os.path.basename(here) == THEORY else os.path.dirname(here))


def numbered(root):
    """the names of the numbered chapters, in their order"""
    here = os.path.join(root, "chapters")
    return sorted(d for d in os.listdir(here) if re.match(r"\d\d_", d) and os.path.isdir(os.path.join(here, d)))
