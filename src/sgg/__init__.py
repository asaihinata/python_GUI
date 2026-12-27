__lazy_modules__ = ("sgg.widget",)
from sgg.dialog import (AskColor, AskDirectoryname, AskOpenFilename,
                        AskSaveAsFilename)
from sgg.popup import (Popup, PopupError, PopupInformation, PopupQuestion,
                       PopupWarning)
from sgg.version import __version__, __version_info__, _check_module_versions
from sgg.widget import *


class gui(object):
    @classmethod
    def window(cls, cnf={}, **kw):
        return Window(cnf, **kw)

    @staticmethod
    def Label(**kw):
        return {"type": "Label", "kw": kw}

    @staticmethod
    def Image(**kw):
        return {"type": "Image", "kw": kw}

    @staticmethod
    def Button(**kw):
        return {"type": "Button", "kw": kw}

    @staticmethod
    def AskColorButton(**kw):
        return {"type": "AskColorButton", "kw": kw}

    @staticmethod
    def AskDirectoryButton(**kw):
        return {"type": "AskDirectoryButton", "kw": kw}

    @staticmethod
    def AskFileButton(**kw):
        return {"type": "AskFileButton", "kw": kw}

    @staticmethod
    def SaveFileButton(**kw):
        return {"type": "SaveFileButton", "kw": kw}

    @staticmethod
    def Checkbutton(**kw):
        return {"type": "Checkbutton", "kw": kw}

    @staticmethod
    def Radiobutton(**kw):
        return {"type": "Radiobutton", "kw": kw}

    @staticmethod
    def Scale(**kw):
        return {"type": "Scale", "kw": kw}

    @staticmethod
    def Listbox(**kw):
        return {"type": "Listbox", "kw": kw}

    @staticmethod
    def Text(**kw):
        return {"type": "Text", "kw": kw}

    @staticmethod
    def Entry(**kw):
        return {"type": "Entry", "kw": kw}

    @staticmethod
    def Spinlist(**kw):
        return {"type": "Spinlist", "kw": kw}

    @staticmethod
    def SpinNumber(**kw):
        return {"type": "SpinNumber", "kw": kw}

    @staticmethod
    def Menu(**kw):
        return {"type": "Menu", "kw": kw}

    @staticmethod
    def Frame(**kw):
        return {"type": "Frame", "kw": kw}

    @staticmethod
    def FrameLabel(**kw):
        return {"type": "FrameLabel", "kw": kw}

    @staticmethod
    def TLabel(**kw):
        return {"type": "TLabel", "kw": kw}

    @staticmethod
    def TImage(**kw):
        return {"type": "TImage", "kw": kw}

    @staticmethod
    def TButton(**kw):
        return {"type": "TButton", "kw": kw}

    @staticmethod
    def TAskColorButton(**kw):
        return {"type": "TAskColorButton", "kw": kw}

    @staticmethod
    def TAskDirectoryButton(**kw):
        return {"type": "TAskDirectoryButton", "kw": kw}

    @staticmethod
    def TAskFileButton(**kw):
        return {"type": "TAskFileButton", "kw": kw}

    @staticmethod
    def TSaveFileButton(**kw):
        return {"type": "TSaveFileButton", "kw": kw}

    @staticmethod
    def TCheckbutton(**kw):
        return {"type": "TCheckbutton", "kw": kw}

    @staticmethod
    def TRadiobutton(**kw):
        return {"type": "TRadiobutton", "kw": kw}

    @staticmethod
    def TSpinlist(**kw):
        return {"type": "TSpinlist", "kw": kw}

    @staticmethod
    def TSpinNumber(**kw):
        return {"type": "TSpinNumber", "kw": kw}

    @staticmethod
    def TEntry(**kw):
        return {"type": "TEntry", "kw": kw}

    @staticmethod
    def TScale(**kw):
        return {"type": "TScale", "kw": kw}

    @staticmethod
    def TProgressbar(**kw):
        return {"type": "TProgressbar", "kw": kw}

    @staticmethod
    def TFrame(**kw):
        return {"type": "TFrame", "kw": kw}

    @staticmethod
    def TFrameLabel(**kw):
        return {"type": "TFrameLabel", "kw": kw}

    @staticmethod
    def TNotebook(**kw):
        return {"type": "TNotebook", "kw": kw}

    # グラフ

    @staticmethod
    def Plot(**kw):
        return {"type": "Plot", "kw": kw}

    @staticmethod
    def Bar(**kw):
        return {"type": "Bar", "kw": kw}

    @staticmethod
    def Barh(**kw):
        return {"type": "Barh", "kw": kw}

    @staticmethod
    def Scatter(**kw):
        return {"type": "Scatter", "kw": kw}

    @staticmethod
    def Stem(**kw):
        return {"type": "Stem", "kw": kw}

    @staticmethod
    def Stackplot(**kw):
        return {"type": "Stackplot", "kw": kw}

    @staticmethod
    def Stairs(**kw):
        return {"type": "Stairs", "kw": kw}

    @staticmethod
    def Fill(**kw):
        return {"type": "Fill", "kw": kw}

    @staticmethod
    def Fill_Between(**kw):
        return {"type": "Fill_Between", "kw": kw}

    @staticmethod
    def Hist(**kw):
        return {"type": "Hist", "kw": kw}

    @staticmethod
    def Boxplot(**kw):
        return {"type": "Boxplot", "kw": kw}

    @staticmethod
    def Errorbar(**kw):
        return {"type": "Errorbar", "kw": kw}

    @staticmethod
    def Violinplot(**kw):
        return {"type": "Violinplot", "kw": kw}

    @staticmethod
    def Eventplot(**kw):
        return {"type": "Eventplot", "kw": kw}

    @staticmethod
    def Hist2D(**kw):
        return {"type": "Hist2D", "kw": kw}

    @staticmethod
    def Hexbin(**kw):
        return {"type": "Hexbin", "kw": kw}

    @staticmethod
    def Pie(**kw):
        return {"type": "Pie", "kw": kw}

    @staticmethod
    def Ecdf(**kw):
        return {"type": "Ecdf", "kw": kw}

    @staticmethod
    def Waterfall(**kw):
        return {"type": "Waterfall", "kw": kw}

    @staticmethod
    def Waterfallh(**kw):
        return {"type": "Waterfallh", "kw": kw}

    @staticmethod
    def Specgram(**kw):
        return {"type": "Specgram", "kw": kw}

    @staticmethod
    def HeatMap(**kw):
        return {"type": "HeatMap", "kw": kw}

    @staticmethod
    def PercentageBar(**kw):
        return {"type": "PercentageBar", "kw": kw}

    @staticmethod
    def PercentageBarh(**kw):
        return {"type": "PercentageBarh", "kw": kw}

    @staticmethod
    def StackedBar(**kw):
        return {"type": "StackedBar", "kw": kw}

    @staticmethod
    def StackedBarh(**kw):
        return {"type": "StackedBarh", "kw": kw}

    @staticmethod
    def Loglog(**kw):
        return {"type": "Loglog", "kw": kw}

    @staticmethod
    def Acorr(**kw):
        return {"type": "Acorr", "kw": kw}

    @staticmethod
    def GroupBar(**kw):
        _check_module_versions("matplotlib", "3.11")
        return {"type": "GroupBar", "kw": kw}

    @staticmethod
    def DPlot(**kw):
        return {"type": "DPlot", "kw": kw}

    @staticmethod
    def DBar(**kw):
        return {"type": "DBar", "kw": kw}

    @staticmethod
    def DStem(**kw):
        return {"type": "DStem", "kw": kw}

    @staticmethod
    def DScatter(**kw):
        return {"type": "DScatter", "kw": kw}

    @staticmethod
    def Radarplot(**kw):
        return {"type": "Radarplot", "kw": kw}

    @staticmethod
    def Radarplotclose(**kw):
        return {"type": "Radarplotclose", "kw": kw}

    @staticmethod
    def Radarscatter(**kw):
        return {"type": "Radarscatter", "kw": kw}

    @staticmethod
    def Radarfill(**kw):
        return {"type": "Radarfill", "kw": kw}

    @staticmethod
    def Polarplot(**kw):
        return {"type": "Polarplot", "kw": kw}

    @staticmethod
    def Polarscatter(**kw):
        return {"type": "Polarscatter", "kw": kw}

    @staticmethod
    def Polarstem(**kw):
        return {"type": "Polarstem", "kw": kw}

    @staticmethod
    def Polarhist(**kw):
        return {"type": "Polarhist", "kw": kw}

    @staticmethod
    def AskColor(color=None, **kw):
        return AskColor(color, **kw)

    @staticmethod
    def AskDirectoryname(**kw):
        return AskDirectoryname(**kw)

    @staticmethod
    def AskOpenFilename(**kw):
        return AskOpenFilename(**kw)

    @staticmethod
    def AskSaveAsFilename(**kw):
        return AskSaveAsFilename(**kw)

    @staticmethod
    def Popup(
        title=None, message=None, *, detail=None, icon=None, type=None, default=None
    ):
        return Popup(
            title, message, detail=detail, icon=icon, type=type, default=default
        )

    @staticmethod
    def PopupInformation(title="Information", message="Information", *, detail=None):
        return PopupInformation(title, message, detail=detail)

    @staticmethod
    def PopupWarning(title="Warning", message="Warning", *, detail=None):
        return PopupWarning(title, message, detail=detail)

    @staticmethod
    def PopupError(title="Error", message="Error", *, detail=None):
        return PopupError(title, message, detail=detail)

    @staticmethod
    def PopupQuestion(
        title="Question", message="Question", *, detail=None, default="yes"
    ):
        return PopupQuestion(title, message, detail=detail, default=default)

    def __init_subclass__(cls):
        super().__init_subclass__()
        raise TypeError(f'type "{gui.__name__}" is not an acceptable base type')


def quit(win):
    if not isinstance(win, Window):
        raise TypeError
    win.quit()


class matplotlib_font_japanese:
    """`matplotlib_fontja`をインポートする。"""

    _MATPLOTLIB_FONTJA_JUDGE = True

    def __init__(self):
        """
        `matplotlib_fontja`をインポートする。

        :raises ImportError: `matplotlib_fontja`がインポートできない場合に発生させる
        """
        if self._MATPLOTLIB_FONTJA_JUDGE is not None and self._MATPLOTLIB_FONTJA_JUDGE:
            try:
                import matplotlib_fontja

                self._MATPLOTLIB_FONTJA_JUDGE = False
            except ImportError as e:
                self._MATPLOTLIB_FONTJA_JUDGE = None
                raise ImportError(e)

    def __init_subclass__(cls):
        super().__init_subclass__()
        raise TypeError(
            f'type "{matplotlib_font_japanese.__name__}" is not an acceptable base type'
        )
