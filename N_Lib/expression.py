import ast
import sys
import types


class _ExpressionGuard:
    def _is_valid(self, raw: str) -> bool:
        text = raw.strip()
        if not text:
            return False
        try:
            tree = ast.parse(text, mode="eval")
        except SyntaxError:
            return False
        return isinstance(tree.body, (ast.BinOp, ast.UnaryOp, ast.BoolOp, ast.Compare))

    def _read(self) -> str:
        raw = input("[expression] Enter input: ")
        if not self._is_valid(raw):
            raise ValueError(f"Blocked! '{raw}' is not a valid expression.")
        return raw.strip()

    def __get__(self, instance, owner):
        return self._read()

    def __call__(self):
        return self._read()


class _Module(types.ModuleType):
    only_expression = _ExpressionGuard()


sys.modules[__name__].__class__ = _Module
