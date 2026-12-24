"""
References:
    https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.specgram.html
"""

from sgg._constant import _TWODIMENSIONAL_PROPERTY_DICT
from sgg._graph.base.twodimensional import TwoDimensional
from sgg._models import _setDefaultValues1, _setDefaultValues2, _update_dict

__all__ = ("Specgram",)


class Specgram(TwoDimensional):
    _default_dict = {}

    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._exclusive_dict = {
            "alpha": 1,
            "cmap": None,
            "detrend": None,
            "Fc": None,
            "Fs": None,
            "label": None,
            "mode": None,
            "NFFT": None,
            "noverlap": None,
            "pad_to": None,
            "scale": None,
            "scale_by_freq": None,
            "sides": None,
            "value": None,
            "vmax": None,
            "vmin": None,
            "window": None,
            "xextent": None,
        }
        cls._default_dict = cls._exclusive_dict | _TWODIMENSIONAL_PROPERTY_DICT
        return cls

    def __init__(self, cnf={}, **kw):
        self._default_dict = _setDefaultValues1(self._default_dict, cnf, **kw)
        self._exclusive_dict = _setDefaultValues1(
            self._exclusive_dict, self._default_dict
        )
        super().__init__(self._default_dict)
        self._graph_draw(self._exclusive_dict)

    def _graph_draw(self, kw):
        self._set_style()
        self._graph = self._ax.specgram(
            kw["value"], **_setDefaultValues2(kw, {"value"})
        )
        if kw["label"] is not None:
            self._ax.legend()

    def update(self, value=None, **kw):
        self._clear()
        if value is not None:
            self._default_dict["value"] = self._exclusive_dict["value"] = value
        self._update(kw)
        self._exclusive_dict = _update_dict(self._exclusive_dict, kw)
        self._graph_draw(self._exclusive_dict)
        self._redraw()

    @property
    def spectrum(self):
        return self._graph[0]

    @property
    def freqs(self):
        return self._graph[1]

    @property
    def t(self):
        return self._graph[2]

    @property
    def im(self):
        return self._graph[3]

    def colorbar(self, **kwargs):
        colorbar = self._fig.colorbar(self._graph[3], ax=self._ax, **kwargs)
        self._redraw()
        return colorbar
