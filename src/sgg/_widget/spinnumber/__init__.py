from math import ceil, floor, trunc
from numbers import Real

__all__ = ("_Spinnumber",)


class _Spinnumber:
    def __int__(self):
        return int(self._textvariable.get())

    def __float__(self):
        return float(self._textvariable.get())

    def __complex__(self):
        return complex(self._textvariable.get())

    def __abs__(self):
        return abs(self._textvariable.get())

    def __neg__(self):
        return self._textvariable.get().__neg__()

    def __pos__(self):
        return self._textvariable.get().__pos__()

    def __round__(self, ndigits=None):
        return round(self._textvariable.get(), ndigits)

    def __trunc__(self):
        return trunc(self._textvariable.get())

    def __floor__(self):
        return floor(self._textvariable.get())

    def __ceil__(self):
        return ceil(self._textvariable.get())

    def __format__(self, format_spec):
        self.configure(format=format_spec)
        self._default_dict["format"] = format_spec

    format = __format__

    def set(self, value):
        if not isinstance(value, Real):
            raise TypeError
        self._textvariable.set(value)
