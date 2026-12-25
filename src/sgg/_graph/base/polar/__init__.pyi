from typing import Any

from matplotlib.patches import Rectangle
from matplotlib.projections.polar import PolarAxes
from matplotlib.text import Text

from sgg._graph._axes import _AXESPOLAR
from sgg._graph._base import _Top_Graph

__all__ = ("TwoDimensional",)

class Polar(_Top_Graph, _AXESPOLAR):
    _ax: PolarAxes
    def text(
        self, text: str, x: int | float = 0, y: int | float = 0, **kwargs: Any
    ) -> Text:
        """
        グラフにテキストを追加する。

        :py:references:`https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.text.html`

        :param text: グラフに表示させるテキストの文字列を指定する。
        :type text: str
        :param x: 表示させるテキストのx座標を指定する。
        :type x: int | float
        :param y: 表示させるテキストのy座標を指定する。
        :type y: int | float
        :return:
        :rtype: `matplotlib.text.Text`
        """

    def axvspan(
        self,
        xmin: int | float,
        xmax: int | float,
        ymin: int | float = 0,
        ymax: int | float = 1,
        **kwargs: Any,
    ) -> Rectangle:
        """
        軸をまたぐように垂直方向の長方形を追加する。

        :py:references:`https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.axvspan.html`

        :param xmin: 範囲のx座標の下限を指定する。
        :type xmin: int | float
        :param xmax: 範囲のx座標の上限を指定する。
        :type xmax: int | float
        :param ymin: 長方形の下側のy座標を指定する。
        :type ymin: int | float
        :param ymax: 長方形の上限のy座標を指定する。
        :type ymax: int | float
        :return:
        :rtype: `matplotlib.patches.Rectangle`
        """

    def axhspan(
        self,
        ymin: int | float,
        ymax: int | float,
        xmin: int | float = 0,
        xmax: int | float = 1,
        **kwargs: Any,
    ) -> Rectangle:
        """
        軸を横切る水平方向の長方形を追加します。

        :py:references:`https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.axhspan.html`

        :param ymin: 長方形の下側のy座標を指定する。
        :type ymin: int | float
        :param ymax: 長方形の上限のy座標を指定する。
        :type ymax: int | float
        :param xmin: 範囲のx座標の下限を指定する。
        :type xmin: int | float
        :param xmax: 範囲のx座標の上限を指定する。
        :type xmax: int | float
        :return:
        :rtype: `matplotlib.patches.Rectangle`
        """
