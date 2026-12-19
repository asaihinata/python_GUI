from types import FunctionType

import numpy as np

__all__ = (
    "_Plot",
    "_Plot3D",
)


class _Plot:
    def linex(self):
        if isinstance(self._graph, list):
            return [i.get_xdata() for i in self._graph]
        return [self._graph.get_xdata()]

    def liney(self):
        if isinstance(self._graph, list):
            return [i.get_ydata() for i in self._graph]
        return [self._graph.get_ydata()]

    get_xdata = linex
    get_ydata = liney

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
        # func:書式設定もしくは文字列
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
            for xi, yi in zip(
                np.asarray(self.get_xdata()).ravel(),
                np.asarray(self.get_ydata()).ravel(),
            )
        ]
        self._redraw()
        return result


class _Plot3D:
    def linex(self):
        if isinstance(self._graph, list):
            return np.array([i.get_data_3d()[0] for i in self._graph])
        return [self._graph.get_data_3d()[0]]

    def liney(self):
        if isinstance(self._graph, list):
            return np.array([i.get_data_3d()[1] for i in self._graph])
        return [self._graph.get_data_3d()[1]]

    def linez(self):
        if isinstance(self._graph, list):
            return np.array([i.get_data_3d()[2] for i in self._graph])
        return [self._graph.get_data_3d()[2]]

    get_xdata = linex
    get_ydata = liney
    get_zdata = linez

    def date_label(
        self,
        obj,
        *,
        zdir="z",
        **kwargs,
    ):
        """
        References:
            https://matplotlib.org/stable/api/_as_gen/mpl_toolkits.mplot3d.axes3d.Axes3D.text.html
        """
        # func:書式設定もしくは文字列
        result = [
            self._ax.text(
                xi,
                yi,
                zi,
                obj(xi, yi, zi) if isinstance(obj, FunctionType) else obj,
                zdir=zdir,
                **kwargs,
            )
            for xi, yi, zi in zip(
                np.asarray(self.get_xdata()).ravel(),
                np.asarray(self.get_ydata()).ravel(),
                np.asarray(self.get_zdata()).ravel(),
            )
        ]
        self._redraw()
        return result
