lazy from collections.abc import Callable


def lazy[T](f: Callable[[], T]) -> T:
    name = f'{__name__}___{f.__module__}___{id(f):x}'

    g = {'_g': {'__builtins__': {'__import__': lambda *a, **k: f()}}}

    return eval(f'__lazy_import__({name!r}, _g)', g)
