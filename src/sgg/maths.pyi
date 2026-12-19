import numpy as np
from numpy.typing import NDArray

__all__ = ("ceil", "floor", "round", "todegrees", "toradians")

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
