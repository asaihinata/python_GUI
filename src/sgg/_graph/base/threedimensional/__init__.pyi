from typing import Any, Literal

from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Text3D

from sgg._graph._axes import _AXES3D
from sgg._graph._base import _Top_Graph

__all__ = ("ThreeDimensional",)

class ThreeDimensional(_Top_Graph, _AXES3D):
    _ax: Axes3D
    def disable_mouse_rotation(self) -> None:
        """3D回転,パン,ズーム操作におけるマウスボタンの使用を無効にします。"""

    def view_init(
        self,
        elev: int | float | None = ...,
        azim: int | float | None = ...,
        roll: int | float | None = ...,
        vertical: Literal["x", "y", "z"] = ...,
        share: bool = ...,
    ) -> None:
        """
        カメラの視点を設定する。

        :py:references:[`Axes3D.view_init`](https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.mplot3d.axes3d.Axes3D.view_init.html)

        :param elev: `elev`からの角度(度数)を指定する。`elev`は垂直軸が貫通する平面に対してカメラを回転させます。
        :type elev: int | float | None
        :param azim: `azim`からの角度(度数)を指定する。`azim`はカメラを垂直軸を中心に回転させます。
        :type azim: int | float | None
        :param roll: `roll`からの角度(度数)を指定する。`roll`はカメラを視軸を中心に回転させます。
        :type roll: int | float | None
        :param vertical: 垂直方向に合わせる軸を指定する。
        :type vertical: Literal["x", "y", "z"]
        :param share: 視点を共有している他のグラフに同じ設定を共有するか指定する。
        :type share: bool
        """

    def text(
        self,
        text: str,
        x: int | float = 0,
        y: int | float = 0,
        z: int | float = 0,
        zdir: Literal["x", "y", "z"] | None = ...,
        **kwargs: Any,
    ) -> Text3D:
        """
        グラフにテキストを追加する。

        :py:references:[`Axes3D.text`](https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.mplot3d.axes3d.Axes3D.text.html)

        :param text: グラフに表示させるテキストの文字列を指定する。
        :type text: str
        :param x: 表示させるテキストのx座標を指定する。
        :type x: int | float
        :param y: 表示させるテキストのy座標を指定する。
        :type y: int | float
        :param z: 表示させるテキストのz座標を指定する。
        :type z: int | float
        :param zdir: テキストの方向を指定する。値の詳細については,[mpl_toolkits.mplot3d.art3d.get_dir_vector](https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.mplot3d.art3d.get_dir_vector.html)を参照してください。
        :type zdir: Literal["x", "y", "z"] | None
        :return:
        :rtype: [`mpl_toolkits.mplot3d.art3d.Text3D`](https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.mplot3d.art3d.Text3D.html)
        """
