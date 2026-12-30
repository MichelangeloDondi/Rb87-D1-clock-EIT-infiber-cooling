"""The ranges of the numbers that simulate.py and experiment.py take. An input outside its range ends the program with one line that names the range, before any computation. This file imports nothing of core, since the programs
write the choices of the apparatus into config.py before core reads them."""
import argparse
import json
import math


def between(low, high, unit="", kind=float):
    """a type for argparse: a number from low to high"""
    def read(text):
        try:
            value = kind(text)
        except ValueError:
            raise argparse.ArgumentTypeError("%r is not a%s number" % (text, " whole" if kind is int else ""))
        if not low <= value <= high or not math.isfinite(value):
            raise argparse.ArgumentTypeError("%s lies outside the range from %g to %g%s" % (text, low, high, " " + unit if unit else ""))
        return value
    return read


def numbers(text):
    """a type for argparse: a list of numbers in JSON"""
    try:
        values = json.loads(text)
        return [float(v) for v in values]
    except (ValueError, TypeError):
        raise argparse.ArgumentTypeError("%r is not a list of numbers such as '[1.5, -2, 30]'" % text)
