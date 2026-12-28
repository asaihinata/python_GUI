from numbers import Real

__all__ = ("Format",)


class Format:
    __slots__ = ("_obj",)

    def __new__(cls, obj):
        cls = super().__new__(cls)
        cls._obj = obj
        return cls

    def __str__(self):
        return str(self._obj)

    def __format__(self, format_spec, /):
        return type(self._obj).__format__(self._obj, format_spec)

    def format(self, format_spec, /):
        return type(self._obj).__format__(self._obj, format_spec)

    # 表示位置
    def center(self, width=0, fill=" "):
        self._check_digits(width)
        if len(fill) != 1:
            raise ValueError('"fill"の文字列の長さは1文字のみです。')
        return self.format(f"{fill}^{width}")

    def right(self, width=0, fill=" "):
        self._check_digits(width)
        if len(fill) != 1:
            raise ValueError('"fill"の文字列の長さは1文字のみです。')
        return self.format(f"{fill}<{width}")

    def left(self, width=0, fill=" "):
        self._check_digits(width)
        if len(fill) != 1:
            raise ValueError('"fill"の文字列の長さは1文字のみです。')
        return self.format(f"{fill}>{width}")

    # 数値
    def percent(self, digits=0):
        self._check_obj(Real)
        self._check_digits(digits)
        return self.format(f".{digits}%")

    def comman(self, digits=None):
        self._check_obj(Real)
        if digits is None:
            return self.format("f")
        self._check_digits(digits)
        return self.format(f".{digits}f")

    def e(self, digits=None):
        self._check_obj(Real)
        if digits is None:
            return self.format("e")
        self._check_digits(digits)
        return self.format(f".{digits}e")

    def E(self, digits=None):
        self._check_obj(Real)
        if digits is None:
            return self.format("E")
        self._check_digits(digits)
        return self.format(f".{digits}E")

    def threeseparator(self):
        self._check_obj(Real)
        return self.format(",")

    def bin(self):
        self._check_obj(Real)
        return self.format("b")

    def oct(self):
        self._check_obj(Real)
        return self.format("o")

    def dec(self):
        self._check_obj(Real)
        return self.format("d")

    def hex(self):
        self._check_obj(Real)
        return self.format("x")

    def Hex(self):
        self._check_obj(Real)
        return self.format("X")

    def Unicode(self):
        self._check_obj(Real)
        return self.format("c")

    unicode = Unicode

    # 判定
    def _check_digits(self, digits):
        if not isinstance(digits, int):
            raise TypeError
        elif digits < 0:
            raise ValueError

    def _check_obj(self, type):
        if not isinstance(self._obj, type):
            raise TypeError
