import sys


def _short_hook(exc_type, exc_value, tb):
    print("error / wrong input")


sys.excepthook = _short_hook

from .expression import only_expression
from .value import only_value
from .variable import only_variable

__all__ = ["only_expression", "only_value", "only_variable"]
