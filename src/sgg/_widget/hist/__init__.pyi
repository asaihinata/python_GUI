import numpy as np
from matplotlib.container import BarContainer
from numpy.typing import NDArray

__all__ = ("_Hist",)

class _Hist:
    @property
    def n(self) -> NDArray[np.float64]:
        """ヒストグラムビンの値を返す。"""

    @property
    def bin(self) -> NDArray[np.float64]:
        """各ビンの境界値の配列を返す。"""

    @property
    def patches(self) -> BarContainer:
        """描画されている棒グラフを返す。"""
