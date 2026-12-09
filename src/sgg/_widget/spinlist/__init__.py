from numpy import ndarray

__all__ = ("_Spinlist", "_to_array")


def _to_array(arr):
    if isinstance(arr, range):
        return list(arr)
    elif isinstance(arr, ndarray):
        return arr.tolist()
    elif isinstance(arr, list | tuple):
        return arr
    raise TypeError


class _Spinlist:
    def __len__(self):
        self._val_check()
        return len(self._value)

    def __iter__(self):
        self._val_check()
        return iter(self._value)

    def __contains__(self, item):
        self._val_check()
        return item in self._value

    def __reversed__(self):
        self._val_check()
        return reversed(self._value)

    def _val_check(self):
        if self._value is None:
            raise NameError("値が存在しません")
        if not isinstance(self._value, list | tuple):
            raise TypeError("値の型が不正です")
