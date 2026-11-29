import ast
import sys
import types


class _VariableGuard:
    def _is_valid(self, raw: str) -> bool:
        text = raw.strip()
        if not text:
            return False
        try:
            tree = ast.parse(text, mode="eval")
        except SyntaxError:
            return False
        return isinstance(tree.body, ast.Name)

    def _read(self) -> str:
        raw = input("[variable] Enter input: ")
        if not self._is_valid(raw):
            raise ValueError(f"Blocked! '{raw}' is not a valid variable.")
        return raw.strip()

    def __get__(self, instance, owner):
        return self._read()

    def __call__(self):
        return self._read()


class _Module(types.ModuleType):
    only_variable = _VariableGuard()


sys.modules[__name__].__class__ = _Module
