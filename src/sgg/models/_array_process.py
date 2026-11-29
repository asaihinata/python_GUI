from numpy import ndarray

__all__ = ("_to_list", "_to_tuple")


def _to_list(arr):
    if isinstance(arr, list):
        return arr
    elif isinstance(arr, tuple | range):
        return list(arr)
    elif isinstance(arr, ndarray):
        return arr.tolist()
    return [arr]


def _to_tuple(arr):
    if isinstance(arr, tuple):
        return arr
    elif isinstance(arr, list | range):
        return tuple(arr)
    elif isinstance(arr, ndarray):
        return tuple(arr.tolist())
    return (arr,)
