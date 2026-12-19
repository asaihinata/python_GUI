import numpy as np

__all__ = ("ceil", "floor", "round", "todegrees", "toradians")


def ceil(val, digit=None):
    int_ = isinstance(digit, int)
    if not int_ or (int_ and digit <= 0):
        digit = None
    int_ = np.pow(10, 0) if digit is None else np.pow(10, digit)
    return np.ceil(val * int_) / int_


def floor(val, digit=None):
    int_ = isinstance(digit, int)
    if not int_ or (int_ and digit <= 0):
        digit = None
    int_ = np.pow(10, 0) if digit is None else np.pow(10, digit)
    return np.floor(val * int_) / int_


def round(val, digit=None):
    int_ = isinstance(digit, int)
    if not int_ or (int_ and digit <= 0):
        digit = None
    int_ = np.pow(10, 0) if digit is None else np.pow(10, digit)
    return np.round(val * int_) / int_


def todegrees(val):
    return np.degrees(val)


def toradians(val):
    return np.radians(val)
