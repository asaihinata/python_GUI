from typing import Literal, SupportsIndex

import numpy as np
from numpy._typing import (ArrayLike, NDArray, _ArrayLikeComplex_co,
                           _ArrayLikeObject_co)

__all__ = ("ceil", "floor", "hist_bin_edges", "round", "todegrees", "toradians")
type _Array1D[ScalarT: np.generic] = np.ndarray[tuple[int], np.dtype[ScalarT]]

def ceil(
    val: np.number | NDArray[np.number], digit: int | None = ...
) -> np.float64 | np.complexfloating | NDArray[np.float64 | np.complexfloating]:
    """数値を切り上げる

    :param digit: 切り上げる小数点の桁数を指定する。
    :type digit: int | None
    """

def floor(
    val: np.number | NDArray[np.number], digit: int | None = ...
) -> np.float64 | np.complexfloating | NDArray[np.float64 | np.complexfloating]:
    """数値を切り捨てる

    :param digit: 切り捨てる小数点の桁数を指定する。
    :type digit: int | None
    """

def round(
    val: np.number | NDArray[np.number], digit: int | None = ...
) -> np.float64 | np.complexfloating | NDArray[np.float64 | np.complexfloating]:
    """数値を四捨五入する

    :param digit: 四捨五入をする小数点の桁数を指定する。
    :type digit: int | None
    """

def todegrees(
    val: np.number | NDArray[np.number],
) -> np.float64 | np.complexfloating | NDArray[np.float64 | np.complexfloating]:
    """ラジアンから度数に角度を変換する。"""

def toradians(
    val: np.number | NDArray[np.number],
) -> np.float64 | np.complexfloating | NDArray[np.float64 | np.complexfloating]:
    """度数からラジアンに角度を変換する。"""

def histogram_bin_edges(
    a: NDArray[np.number],
    bins: (
        Literal["auto", "fd", "doane", "scott", "stone", "rice", "sturges", "sqrt"]
        | SupportsIndex
        | ArrayLike
    ) = ...,
    range: tuple[float, float] | None = ...,
    weights: _ArrayLikeComplex_co | _ArrayLikeObject_co | None = ...,
) -> _Array1D[np.float64 | np.complex128]:
    """
    ヒストグラムのビンの範囲を計算する。

    References:
        https://numpy.org/doc/stable/reference/generated/numpy.histogram.html
    """
