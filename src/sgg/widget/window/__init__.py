__lazy_modules__ = ("sgg",)
from tkinter import Canvas
from tkinter import Frame as tkframe
from tkinter import PhotoImage, Tk
from tkinter.ttk import Scrollbar

from sgg._graph._base import _Top_Graph
from sgg.path import Paths
from sgg.version import _check_module_versions
from sgg.widget.acorr import Acorr
from sgg.widget.askcolorbutton import AskColorButton
from sgg.widget.askdirectorybutton import AskDirectoryButton
from sgg.widget.askfilebutton import AskFileButton
from sgg.widget.bar import Bar
from sgg.widget.barh import Barh
from sgg.widget.boxplot import Boxplot
from sgg.widget.button import Button
from sgg.widget.checkbutton import Checkbutton
from sgg.widget.dbar import DBar
from sgg.widget.dplot import DPlot
from sgg.widget.dscatter import DScatter
from sgg.widget.dstem import DStem
from sgg.widget.ecdf import Ecdf
from sgg.widget.entry import Entry
from sgg.widget.errorbar import Errorbar
from sgg.widget.eventplot import Eventplot
from sgg.widget.fill import Fill
from sgg.widget.fill_between import Fill_Between
from sgg.widget.frame import Frame
from sgg.widget.framelabel import FrameLabel
from sgg.widget.groupbar import GroupBar
from sgg.widget.heatmap import HeatMap
from sgg.widget.hexbin import Hexbin
from sgg.widget.hist import Hist
from sgg.widget.hist2d import Hist2D
from sgg.widget.image import Image
from sgg.widget.label import Label
from sgg.widget.listbox import Listbox
from sgg.widget.loglog import Loglog
from sgg.widget.menu import Menu
from sgg.widget.percentagebar import PercentageBar
from sgg.widget.percentagebarh import PercentageBarh
from sgg.widget.pie import Pie
from sgg.widget.plot import Plot
from sgg.widget.polarhist import Polarhist
from sgg.widget.polarplot import Polarplot
from sgg.widget.polarscatter import Polarscatter
from sgg.widget.polarstem import Polarstem
from sgg.widget.radarfill import Radarfill
from sgg.widget.radarplot import Radarplot
from sgg.widget.radarplotclose import Radarplotclose
from sgg.widget.radarscatter import Radarscatter
from sgg.widget.radiobutton import Radiobutton
from sgg.widget.savefilebutton import SaveFileButton
from sgg.widget.scale import Scale
from sgg.widget.scatter import Scatter
from sgg.widget.specgram import Specgram
from sgg.widget.spinlist import Spinlist
from sgg.widget.spinnumber import SpinNumber
from sgg.widget.stackedbar import StackedBar
from sgg.widget.stackedbarh import StackedBarh
from sgg.widget.stackplot import Stackplot
from sgg.widget.stairs import Stairs
from sgg.widget.stem import Stem
from sgg.widget.taskcolorbutton import TAskColorButton
from sgg.widget.taskdirectorybutton import TAskDirectoryButton
from sgg.widget.taskfilebutton import TAskFileButton
from sgg.widget.tbutton import TButton
from sgg.widget.tcheckbutton import TCheckbutton
from sgg.widget.tentry import TEntry
from sgg.widget.text import Text
from sgg.widget.tframe import TFrame
from sgg.widget.tframelabel import TFrameLabel
from sgg.widget.timage import TImage
from sgg.widget.tlabel import TLabel
from sgg.widget.tnotebook import TNotebook
from sgg.widget.tprogressbar import TProgressbar
from sgg.widget.tradiobutton import TRadiobutton
from sgg.widget.tsavefilebutton import TSaveFileButton
from sgg.widget.tscale import TScale
from sgg.widget.tspinlist import TSpinlist
from sgg.widget.tspinnumber import TSpinNumber
from sgg.widget.violinplot import Violinplot
from sgg.widget.waterfall import Waterfall
from sgg.widget.waterfallh import Waterfallh

__all__ = ("Window",)


class Window:
    def __new__(cls, *args, **kw):
        cls = super().__new__(cls)
        cls._count = {"widget": 0}
        cls._scroll_canvas = None
        cls._key_widget_save = {}
        return cls

    def __init__(
        self,
        layout=None,
        *,
        alpha=1.0,
        maximize=False,
        scroll=False,
        scroll_x=False,
        scroll_y=False,
        title="window",
    ):
        self._root = Tk()
        self.title = title
        self.alpha = alpha
        if maximize:
            self.maximize()
        self._root.protocol("WM_DELETE_WINDOW", self._root.destroy)
        if scroll:
            scroll_x, scroll_y = True, True
        if scroll_x or scroll_y:
            parent = self._setup_scroll(scroll_x, scroll_y)
        else:
            parent = self._root
        self._win_creat(parent, layout)
        if self._scroll_canvas is not None:
            self._fit_canvas_to_content(parent)

    def __str__(self):
        return str(self._root)

    def __repr__(self):
        return repr(self._root)

    def _setup_scroll(self, scroll_x, scroll_y):
        canvas = Canvas(self._root, highlightthickness=0)
        inner = tkframe(canvas)
        win_id = canvas.create_window((0, 0), window=inner, anchor="nw")
        self._scroll_canvas = canvas

        def _update_scroll(e=None):
            req_w = inner.winfo_reqwidth()
            req_h = inner.winfo_reqheight()
            cvs_w = canvas.winfo_width()
            cvs_h = canvas.winfo_height()
            if scroll_x:
                w = max(req_w, cvs_w)
            else:
                w = cvs_w if cvs_w > 1 else req_w
            if scroll_y:
                h = max(req_h, cvs_h)
            else:
                h = cvs_h if cvs_h > 1 else req_h
            canvas.itemconfigure(win_id, width=w, height=h)
            canvas.configure(scrollregion=(0, 0, w, h))

        inner.bind("<Configure>", _update_scroll)
        canvas.bind("<Configure>", _update_scroll)
        if scroll_y:
            ybar = Scrollbar(self._root, orient="vertical", command=canvas.yview)
            canvas.configure(yscrollcommand=ybar.set)
            ybar.pack(side="right", fill="y")
        if scroll_x:
            xbar = Scrollbar(self._root, orient="horizontal", command=canvas.xview)
            canvas.configure(xscrollcommand=xbar.set)
            xbar.pack(side="bottom", fill="x")
        canvas.pack(fill="both", expand=True)
        return inner

    def _fit_canvas_to_content(self, inner):
        self._root.update_idletasks()
        self._scroll_canvas.configure(
            width=min(inner.winfo_reqwidth(), self._root.winfo_screenwidth() - 100),
            height=min(inner.winfo_reqheight(), self._root.winfo_screenheight() - 150),
        )

    def _win_creat(self, root, layout):
        if layout is None:
            return
        elif not isinstance(layout, list | tuple):
            raise TypeError('"layout"の値が不正です')
        for c, i in enumerate(layout):
            if not isinstance(i, list | tuple):
                raise TypeError('"layout"の値が不正です')
            row_frame = tkframe(root, name=f"layout_row_{c}")
            row_frame.pack(fill="x")
            for j in i:
                if not isinstance(j, dict):
                    raise TypeError()
                widget_name = j.get("widgetname", None)
                type_ = j.get("type", None)
                kw = j.get("kw", {})
                if type_ == 3:
                    cursor = kw.pop("cursor", None)
                key = kw.pop("key", None)
                if widget_name == "Label":
                    widget = Label(row_frame, **kw)
                elif widget_name == "Image":
                    widget = Image(row_frame, **kw)
                elif widget_name == "Button":
                    widget = Button(row_frame, **kw)
                elif widget_name == "AskColorButton":
                    widget = AskColorButton(row_frame, **kw)
                elif widget_name == "AskDirectoryButton":
                    widget = AskDirectoryButton(row_frame, **kw)
                elif widget_name == "AskFileButton":
                    widget = AskFileButton(row_frame, **kw)
                elif widget_name == "SaveFileButton":
                    widget = SaveFileButton(row_frame, **kw)
                elif widget_name == "Checkbutton":
                    widget = Checkbutton(row_frame, **kw)
                elif widget_name == "Radiobutton":
                    widget = Radiobutton(row_frame, **kw)
                elif widget_name == "Scale":
                    widget = Scale(row_frame, **kw)
                elif widget_name == "Listbox":
                    widget = Listbox(row_frame, **kw)
                elif widget_name == "Text":
                    widget = Text(row_frame, **kw)
                elif widget_name == "Entry":
                    widget = Entry(row_frame, **kw)
                elif widget_name == "Spinlist":
                    widget = Spinlist(row_frame, **kw)
                elif widget_name == "SpinNumber":
                    widget = SpinNumber(row_frame, **kw)
                elif widget_name == "Menu":
                    widget = Menu(row_frame, **kw)
                elif widget_name == "Frame":
                    layout = kw.pop("layout", None)
                    widget = Frame(row_frame, **kw)
                    self._win_creat(widget, layout)
                elif widget_name == "FrameLabel":
                    layout = kw.pop("layout", None)
                    widget = FrameLabel(row_frame, **kw)
                    self._win_creat(widget, layout)
                elif widget_name == "TLabel":
                    widget = TLabel(row_frame, **kw)
                elif widget_name == "TImage":
                    widget = TImage(row_frame, **kw)
                elif widget_name == "TButton":
                    widget = TButton(row_frame, **kw)
                elif widget_name == "TAskColorButton":
                    widget = TAskColorButton(row_frame, **kw)
                elif widget_name == "TAskDirectoryButton":
                    widget = TAskDirectoryButton(row_frame, **kw)
                elif widget_name == "TAskFileButton":
                    widget = TAskFileButton(row_frame, **kw)
                elif widget_name == "TSaveFileButton":
                    widget = TSaveFileButton(row_frame, **kw)
                elif widget_name == "TCheckbutton":
                    widget = TCheckbutton(row_frame, **kw)
                elif widget_name == "TRadiobutton":
                    widget = TRadiobutton(row_frame, **kw)
                elif widget_name == "TEntry":
                    widget = TEntry(row_frame, **kw)
                elif widget_name == "TSpinlist":
                    widget = TSpinlist(row_frame, **kw)
                elif widget_name == "TSpinNumber":
                    widget = TSpinNumber(row_frame, **kw)
                elif widget_name == "TScale":
                    widget = TScale(row_frame, **kw)
                elif widget_name == "TProgressbar":
                    widget = TProgressbar(row_frame, **kw)
                elif widget_name == "TFrame":
                    layout = kw.pop("layout", None)
                    widget = TFrame(row_frame, **kw)
                    self._win_creat(widget, layout)
                elif widget_name == "TFrameLabel":
                    layout = kw.pop("layout", None)
                    widget = TFrameLabel(row_frame, **kw)
                    self._win_creat(widget, layout)
                elif widget_name == "TNotebook":
                    tabs = kw.pop("tab", None)
                    widget = TNotebook(row_frame, **kw)
                    for k, tab in enumerate(tabs):
                        if not isinstance(tab, dict):
                            raise TypeError
                        frame = tkframe(widget, name=f"tab_parent_frame_{k}")
                        widget.add(frame, text=tab.get("tabname", ""))
                        self._win_creat(frame, tab.get("layout", None))
                elif widget_name == "Plot":
                    widget = Plot(**kw)
                elif widget_name == "Loglog":
                    widget = Loglog(**kw)
                elif widget_name == "Bar":
                    widget = Bar(**kw)
                elif widget_name == "Barh":
                    widget = Barh(**kw)
                elif widget_name == "Scatter":
                    widget = Scatter(**kw)
                elif widget_name == "Stem":
                    widget = Stem(**kw)
                elif widget_name == "Stackplot":
                    widget = Stackplot(**kw)
                elif widget_name == "Stairs":
                    widget = Stairs(**kw)
                elif widget_name == "Fill":
                    widget = Fill(**kw)
                elif widget_name == "Fill_Between":
                    widget = Fill_Between(**kw)
                elif widget_name == "Hist":
                    widget = Hist(**kw)
                elif widget_name == "Boxplot":
                    widget = Boxplot(**kw)
                elif widget_name == "Errorbar":
                    widget = Errorbar(**kw)
                elif widget_name == "Violinplot":
                    widget = Violinplot(**kw)
                elif widget_name == "Eventplot":
                    widget = Eventplot(**kw)
                elif widget_name == "Hist2D":
                    widget = Hist2D(**kw)
                elif widget_name == "Hexbin":
                    widget = Hexbin(**kw)
                elif widget_name == "Pie":
                    widget = Pie(**kw)
                elif widget_name == "Ecdf":
                    widget = Ecdf(**kw)
                elif widget_name == "Waterfall":
                    widget = Waterfall(**kw)
                elif widget_name == "Waterfallh":
                    widget = Waterfallh(**kw)
                elif widget_name == "Specgram":
                    widget = Specgram(**kw)
                elif widget_name == "HeatMap":
                    widget = HeatMap(**kw)
                elif widget_name == "PercentageBar":
                    widget = PercentageBar(**kw)
                elif widget_name == "PercentageBarh":
                    widget = PercentageBarh(**kw)
                elif widget_name == "StackedBar":
                    widget = StackedBar(**kw)
                elif widget_name == "StackedBarh":
                    widget = StackedBarh(**kw)
                elif widget_name == "Acorr":
                    widget = Acorr(**kw)
                elif widget_name == "GroupBar":
                    _check_module_versions("matplotlib", "3.11")
                    widget = GroupBar(**kw)
                elif widget_name == "DPlot":
                    widget = DPlot(**kw)
                elif widget_name == "DBar":
                    widget = DBar(**kw)
                elif widget_name == "DStem":
                    widget = DStem(**kw)
                elif widget_name == "DScatter":
                    widget = DScatter(**kw)
                elif widget_name == "Radarplot":
                    widget = Radarplot(**kw)
                elif widget_name == "Radarplotclose":
                    widget = Radarplotclose(**kw)
                elif widget_name == "Radarscatter":
                    widget = Radarscatter(**kw)
                elif widget_name == "Radarfill":
                    widget = Radarfill(**kw)
                elif widget_name == "Polarplot":
                    widget = Polarplot(**kw)
                elif widget_name == "Polarscatter":
                    widget = Polarscatter(**kw)
                elif widget_name == "Polarstem":
                    widget = Polarstem(**kw)
                elif widget_name == "Polarhist":
                    widget = Polarhist(**kw)
                else:
                    widget = Label(
                        row_frame,
                        text=f"{widget_name}というウィジェット名は存在しません",
                        fg="red",
                    )
                self._key_set(key, widget)
                if isinstance(widget, Menu):
                    self._root.config(menu=widget)
                elif isinstance(widget, _Top_Graph):
                    fig = widget._fig
                    dpi = fig.dpi
                    width, height = fig.get_size_inches()
                    w = widget.widget(row_frame)
                    w.pack(side="left")
                    w.pack_propagate(False)
                    w.config(cursor=cursor, width=width * dpi, height=height * dpi)
                else:
                    widget.pack(side="left")

    def _key_set(self, key, widget):
        if key is None or not isinstance(key, str):
            key = "widget"
        if key in self._count:
            self._key_widget_save[f"{key}_{self._count[key]}"] = widget
            self._count[key] = self._count[key] + 1
        else:
            self._count[key] = 0
            self._key_widget_save[key] = widget

    def get_key(self, key):
        if key not in self._key_widget_save:
            raise NameError(f'"{key}"というkey名は存在しません')
        return self._key_widget_save.get(key)

    def get(self, key):
        if key not in self._key_widget_save:
            raise NameError(f'"{key}"というkey名は存在しません')
        return self._key_widget_save.get(key)

    def widget_key_namelist(self):
        return self._key_widget_save

    def run(self, n=0):
        self._root.mainloop(n=n)

    def quit(self):
        self._root.quit()

    @property
    def tk(self):
        return self._root.tk

    @property
    def root(self):
        return self._root

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, title):
        self._title = title
        self._root.title(title)

    @property
    def alpha(self):
        return self._alpha

    @alpha.setter
    def alpha(self, alpha):
        if not isinstance(alpha, int | float | bool):
            raise TypeError('"alpha"の型が不正です')
        elif isinstance(alpha, bool):
            alpha = int(alpha)
        if not 0 <= alpha <= 1:
            raise ValueError('"alpha"の値が不正です')
        self._alpha = alpha
        self._root.attributes("-alpha", alpha)

    def iconphoto(self, icon):
        icon = Paths(icon)
        if not icon.is_file():
            raise FileNotFoundError(f"{icon}というファイルが見つかりませんでした")
        elif not icon.suffix.lower() in ("pgm", "ppm", "gif", "png"):
            raise IsADirectoryError(f"couldn't recognize data in image file {icon}")
        self.root.iconphoto(False, PhotoImage(file=icon))

    def iconbitmap(self, icon):
        icon = Paths(icon)
        if not icon.is_file():
            raise FileNotFoundError(f"{icon}というファイルが見つかりませんでした")
        elif not icon.suffix.lower() in ("pgm", "ppm", "gif", "png"):
            raise IsADirectoryError(f"couldn't recognize data in image file {icon}")
        self.root.iconbitmap(icon)

    def resizable(self, width=None, height=None):
        return self.root.resizable(width=width, height=height)

    def geometry(self, **kwargs):
        # win.geometry(x=...,y=...)
        # win.geometry(width=...,height=...)
        # win.geometry(x=...,y=...,width=...,height=...)
        # win.geometry()
        if len(kwargs):
            size, pos, keys, txt = {"width", "height"}, {"x", "y"}, set(kwargs), ""
            if size <= keys:
                txt += f"{kwargs["width"]}x{kwargs["height"]}"
            if pos <= keys:
                txt += f"+{kwargs["x"]}+{kwargs["y"]}"
            self.root.geometry(txt)
        return self.root.geometry()

    def maximize(self):
        self._root.state("zoomed")

    def minimize(self):
        self._root.iconify()

    def destroy(self):
        self._root.destroy()

    def allwidget(self, typename=None):
        # typename -> None or not object
        if typename is None or not isinstance(typename, type):
            return list(self._key_widget_save.values())
        # typename -> object
        return [i for i in self._key_widget_save.values() if isinstance(i, typename)]
