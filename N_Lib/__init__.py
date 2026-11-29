import sys

from .expression import only_expression
from .value import only_value
from .variable import only_variable


def _clean_error(exc_type, exc_value, tb):
    print("error")


sys.excepthook = _clean_error

__all__ = ["only_expression", "only_value", "only_variable"]
