import numpy as np

from sgg.models import _update_dict

__all__ = ("_Scatter", "_Radarscatter")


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
