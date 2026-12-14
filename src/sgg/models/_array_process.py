import numpy as np

__all__ = ("_to_list", "_to_tuple", "_realnumber_array", "_is_array1d")


def _to_list(arr):
    if isinstance(arr, list):
        return arr
    elif isinstance(arr, tuple | range):
        return list(arr)
    elif isinstance(arr, np.ndarray):
        return arr.tolist()
    return [arr]


def _to_tuple(arr):
    if isinstance(arr, tuple):
        return arr
    elif isinstance(arr, list | range):
        return tuple(arr)
    elif isinstance(arr, np.ndarray):
        return tuple(arr.tolist())
    return (arr,)


def _realnumber_array(arr):
    if np.isscalar(arr):
        return False
    return np.asarray(arr).dtype.kind in ("i", "u", "f")


def _is_array1d(arr):
    return np.asarray(arr).ndim == 1
