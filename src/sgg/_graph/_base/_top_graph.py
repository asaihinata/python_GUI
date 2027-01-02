from inspect import stack
from pathlib import Path
from tkinter import Misc

from matplotlib import matplotlib_fname
from matplotlib.pyplot import rcParams

from sgg._graph._base import _Base_Graph

__all__ = ("_Top_Graph",)
rcParams.update(
    {
        "axes.grid": True,
        "axes.grid.axis": "both",
        "axes.grid.which": "major",
        "figure.dpi": 100,
        "figure.figsize": [5.0, 4.0],
        "grid.alpha": 0.5,
        "grid.color": "gray",
        "grid.linestyle": "--",
        "grid.linewidth": 0.7,
    }
)


class _Top_Graph:
    _last_child_ids = {}
    _master = None
    _widget = None

    def __str__(self):
        if hasattr(self, "_name"):
            return self._name
        return type(self).__name__

    def __repr__(self):
        class_ = self.__class__
        return f"<{class_.__module__}.{class_.__qualname__} object {self._name}>"

    @property
    def master(self):
        return self._master

    @master.setter
    def master(self, master):
        if not isinstance(master, Misc):
            raise TypeError
        self._master = master

    @property
    def ax(self):
        return self._ax

    @property
    def matplotlib_fname(self):
        return matplotlib_fname()

    def get_title(self, loc="center"):
        return self._ax.get_title(
            loc if loc.lower() in ("left", "center", "right") else "center"
        )

    def set_title(
        self, label=None, fontdict=None, loc=None, pad=None, *, y=None, **kwargs
    ):
        if label is None:
            label = self._common_dict["title"]
        if label is None:
            raise ValueError('"title"の値がありません')
        self._common_dict["title"] = label
        title = self._ax.set_title(label, fontdict, loc, pad, y=y, **kwargs)
        self._redraw()
        return title

    def legend(self, labels, **kwargs):
        legend = self._ax.legend(labels=labels, **kwargs)
        self._redraw()
        return legend

    def delete_legend(self):
        leg = self._ax.get_legend()
        if leg is not None:
            leg.remove()
            self._redraw()

    def set_axis_on(self):
        self._ax.set_axis_on()
        self._redraw()

    def set_axis_off(self):
        self._ax.set_axis_off()
        self._redraw()

    @property
    def graph(self):
        return self._graph

    def graphdata(self):
        return self._graph

    def savefig(self, filename, path=None, dpi="figure"):
        if path is None:
            path = stack()[1].filename
        if not isinstance(filename, str):
            raise TypeError('"filename"の型が不正です')
        self._fig.savefig(
            Path(path).parent / f"{filename}.png",
            format="png",
            dpi=dpi,
            orientation="portrait",
            bbox_inches="tight",
        )

    def widget(self, master=None):
        self.master = master
        name = self.__class__.__name__.lower()
        if name[-1].isdigit():
            name += "!"
        if self._last_child_ids is None:
            self._last_child_ids = {}
        count = self._last_child_ids.get(name, 0) + 1
        self._last_child_ids[name] = count
        name = f"!{name}" if count == 1 else f"!{name}{count}"
        self._name = "." + name if master._w == "." else master._w + "." + name
        self._widget = _Base_Graph.__new__(self, master=master, figure=self._fig)
        self._canvas = self._widget.get_tk_widget()
        return self._canvas

    def configure(self, cnf=None, **kwargs):
        return self._canvas.configure(cnf=cnf, **kwargs)

    config = configure

    def _redraw(self):
        if self._widget is not None:
            self._widget.draw()

    def _clear(self):
        self._ax.clear()

    def _update(self, kw):
        for i in self._common_set:
            if i in kw:
                self._common_dict[i] = kw[i]
