from types import FunctionType

import numpy as np

from sgg._models import _update_dict

__all__ = ("_Radarscatter", "_Scatter", "_Scatter3D")


class _Scatter:
    def coordinate(self, position=None):
        if isinstance(position, str):
            position = position.lower()
        if position == "x":
            return self._graph.get_offsets().T[0]
        elif position == "y":
            return self._graph.get_offsets().T[1]
        else:
            return self._graph.get_offsets().T

    def coordinate_x(self):
        return self.coordinate("x")

    def coordinate_y(self):
        return self.coordinate("y")

    def polynomial(self, deg, **kw):
        if not isinstance(deg, int):
            raise TypeError('"deg"にはint型で指定してください')
        elif deg < 0:
            raise ValueError('"deg"には正の整数を指定してください')
        x, y = self._graph.get_offsets().T
        poly_func = np.poly1d(np.polyfit(x, y, deg=deg))
        x_smooth = np.linspace(x.min(), x.max(), 100)
        dicts = {
            "alpha": None,
            "color": None,
            "linestyle": "-",
            "linewidth": None,
            "marker": None,
            "markeredgecolor": None,
            "markeredgewidth": None,
            "markerfacecolor": None,
            "markerfacecoloralt": None,
            "markersize": None,
            "zorder": None,
        }
        return self._ax.plot(x_smooth, poly_func(x_smooth), **_update_dict(dicts, kw))

    def date_label(
        self,
        obj,
        *,
        xytext=None,
        xycoords="data",
        textcoords=None,
        arrowprops=None,
        annotation_clip=None,
        **kwargs,
    ):
        """
        References:
            https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.annotate.html
            https://matplotlib.org/stable/api/text_api.html#matplotlib.text.Text
        """
        # func:書式設定
        x, y = self.coordinate()
        result = [
            self._ax.annotate(
                obj(xi, yi) if isinstance(obj, FunctionType) else obj,
                (xi, yi),
                xytext=xytext,
                xycoords=xycoords,
                textcoords=textcoords,
                arrowprops=arrowprops,
                annotation_clip=annotation_clip,
                **kwargs,
            )
            for xi, yi in zip(x, y)
        ]
        self._redraw()
        return result

    def colorbar(self, **kwargs):
        colorbar = self._fig.colorbar(self._graph, ax=self._ax, **kwargs)
        self._redraw()
        return colorbar


class _Radarscatter(_Scatter):
    def coordinate(self, position=None):
        if isinstance(position, str):
            position = position.lower()
        if position == "x":
            return self._theta
        elif position == "y":
            return self._graph.get_offsets()[:, 1]
        else:
            return self._graph.get_offsets().T

    def coordinate_x(self):
        return self._theta

    def coordinate_y(self):
        return self._graph.get_offsets()[:, 1]

    def polynomial(self, deg, *, closed=True, **kw):
        if not isinstance(deg, int):
            raise TypeError('"deg"にはint型で指定してください')
        elif deg < 0:
            raise ValueError('"deg"には正の整数を指定してください')
        y = self._graph.get_offsets()[:, 1]
        poly_func = np.poly1d(np.polyfit(self._theta, y, deg=deg))
        x_smooth = np.linspace(self._theta.min(), self._theta.max(), 100)
        dicts = {
            "alpha": None,
            "color": None,
            "linestyle": "-",
            "linewidth": None,
            "marker": None,
            "markeredgecolor": None,
            "markeredgewidth": None,
            "markerfacecolor": None,
            "markerfacecoloralt": None,
            "markersize": None,
            "zorder": None,
        }
        if closed:
            return self._ax.plot_close(
                x_smooth, poly_func(x_smooth), **_update_dict(dicts, kw)
            )
        else:
            return self._ax.plot(
                x_smooth, poly_func(x_smooth), **_update_dict(dicts, kw)
            )


class _Scatter3D:
    def coordinate(self, position=None):
        if isinstance(position, str):
            position = position.lower()
        if position == "x":
            return self._graph._offsets3d[0]
        elif position == "y":
            return self._graph._offsets3d[1]
        elif position == "z":
            return self._graph._offsets3d[2]
        else:
            return self._graph._offsets3d

    def coordinate_x(self):
        return self.coordinate("x")

    def coordinate_y(self):
        return self.coordinate("y")

    def coordinate_z(self):
        return self.coordinate("z")

    def date_label(self, obj, *, zdir="z", **kwargs):
        """
        References:
            https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.mplot3d.axes3d.Axes3D.text.html
        """
        # func:書式設定もしくは文字列
        x, y, z = self.coordinate()
        result = [
            self._ax.text(
                xi,
                yi,
                zi,
                obj(xi, yi, zi) if isinstance(obj, FunctionType) else obj,
                zdir=zdir,
                **kwargs,
            )
            for xi, yi, zi in zip(x, y, z)
        ]
        self._redraw()
        return result

    def colorbar(self, **kwargs):
        colorbar = self._fig.colorbar(self._graph, ax=self._ax, **kwargs)
        self._redraw()
        return colorbar
