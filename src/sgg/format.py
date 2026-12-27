from numbers import Real

__all__ = ("Format",)


class Format:
    def __new__(cls, obj):
        cls = super().__new__(cls)
        cls._obj = obj
        cls._type = type(obj)
        return cls

    def __str__(self):
        return str(self._obj)

    def __format__(self, format_spec=None):
        return type(self._obj).__format__(self._obj, format_spec)

    def format(self, format_spec):
        return self.__format__(format_spec)

    # 数値
    def percent(self, digits=0):
        self._check_digits(digits)
        self._check_obj(Real)
        return self.format(f".{digits}%")

    def decimal(self, digits=0):
        self._check_digits(digits)
        self._check_obj(Real)
        return self.format(f".{digits}f")

    def comman(self, digits=0):
        self._check_digits(digits)
        self._check_obj(Real)
        return self.format(f".{digits}f")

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
