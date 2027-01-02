"""`辞書型(dict)`についての処理を行うモジュール"""

from operator import itemgetter

__all__ = (
    "_delete_keys",
    "_getdictkv",
    "_setDefaultValues",
    "_update_dict",
)


def _delete_keys(key1, key2={}):
    common_keys = set(key1.keys()) & set(key2.keys())
    return {k: v for k, v in key1.items() if k not in common_keys}


def _getdictkv(dicts, *key):
    return {k: v for k, v in zip(key, itemgetter(*key)(dicts))}


def _setDefaultValues(default, removedict):
    return {k: default[k] for k in (default.keys() - removedict)}


def _update_dict(target, input_dict):
    for k, v in input_dict.items():
        if k in target:
            target[k] = v
    return target
