from typing import Any

from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.projections.polar import PolarAxes
from matplotlib.text import Text
from matplotlib.typing import LineStyleType
from numpy._typing import ArrayLike

from sgg._graph._axes import _AXESPOLAR
from sgg._graph._base import _Top_Graph
from sgg._typing import ColorListType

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

    def axvline(
        self, x: float = ..., ymin: float = ..., ymax: float = ..., **kwargs: Any
    ) -> Line2D:
        """
        軸全体またはその一部にわたる水平線を追加します。

        :py:references:`https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.axvline.html`

        :param x: データ座標におけるx座標を指定する。
        :type x: float
        :param ymin: 軸座標における開始位置のy座標を指定する。
        :type ymin: float
        :param ymax: 軸座標における終了位置のy座標を指定する。
        :type ymax: float
        """

    def axhline(
        self, y: float = ..., xmin: float = ..., xmax: float = ..., **kwargs: Any
    ) -> Line2D:
        """
        軸全体またはその一部にわたる水平線を追加します。

        :py:references:`https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.axhline.html`

        :param y: データ座標におけるy座標を指定する。
        :type y: float
        :param xmin: 軸座標における開始位置のx座標を指定する。
        :type xmin: float
        :param xmax: 軸座標における終了位置のx座標を指定する。
        :type xmax: float
        """

    def vlines(
        self,
        x: float | ArrayLike,
        ymin: float | ArrayLike,
        ymax: float | ArrayLike,
        colors: ColorListType | None = ...,
        linestyles: LineStyleType = ...,
        label: str = ...,
        **kwargs: Any,
    ) -> LineCollection:
        """
        `ymin`から`ymax`までの各x座標に水平線を描画する。

        :py:references:`https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.vlines.html`

        :param x: 線を描画する位置を示すx座標を指定する。
        :type x: float | ArrayLike
        :param ymin, ymax: 各行の始点および終点を指定する。
        :type ymin, ymax: float | ArrayLike
        :param colors:
        :type colors: ColorListType | None
        :param linestyles:
        :type linestyles: LineStyleType
        :param label:
        :type label: str
        """

    def hlines(
        self,
        y: float | ArrayLike,
        xmin: float | ArrayLike,
        xmax: float | ArrayLike,
        colors: ColorListType | None = ...,
        linestyles: LineStyleType = ...,
        label: str = ...,
        **kwargs: Any,
    ) -> LineCollection:
        """
        `xmin`から`xmax`までの各y座標に水平線を描画する。

        :py:references:`https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.hlines.html`

        :param y: 線を描画する位置を示すy座標を指定する。
        :type y: float | ArrayLike
        :param xmin, xmax: 各行の始点および終点を指定する。
        :type xmin, xmax: float | ArrayLike
        :param colors:
        :type colors: ColorListType | None
        :param linestyles:
        :type linestyles: LineStyleType
        :param label:
        :type label: str
        """
