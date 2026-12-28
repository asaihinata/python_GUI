import matplotlib_fontja
import numpy as np

from sgg import *

rnd = np.random.default_rng(42)
x1 = np.arange(0, 10, 1)
y1 = rnd.integers(0, 10, 10)
fill_y = rnd.integers(0, 10, 10)
histdata = rnd.integers(0, 200, 500)
boxplotdata = rnd.integers(0, 100, (5, 40))
data = rnd.integers(0, 100, (40, 3))
errbar = (1, 2, 3)
x2 = np.random.randn(5000)
y2 = 1.2 * x2 + np.random.randn(5000) / 3
piedata = [30, 90, 40, 55]
layout = [
    [gui.Plot(x=x1, y=y1, title="折線グラフ"), gui.Bar(x=x1, y=y1, title="棒グラフ")],
    [
        gui.Barh(x=x1, y=y1, title="横向き棒グラフ"),
        gui.Scatter(x=x1, y=y1, title="散布図"),
    ],
    [
        gui.Stackplot(x=x1, y=y1, label="ラベル", title="積み上げグラフ"),
        gui.Stairs(values=x1, title="階段グラフ"),
    ],
    [
        gui.Fill_Between(x=x1, y1=x1 * 2, y2=x1 * 3, title="面グラフ"),
        gui.Hist(values=histdata, title="ヒストグラフ"),
    ],
    [
        gui.Boxplot(values=boxplotdata, title="箱ひげ図"),
        gui.Errorbar(x=errbar, y=errbar, xerr=errbar, yerr=errbar, title="エラーバー"),
    ],
    [
        gui.Violinplot(values=data, title="バイオリングラフ"),
        gui.Eventplot(values=data, title="イベントグラフ"),
    ],
    [
        gui.Hist2D(x=x2, y=y2, title="ヒートマップ"),
        gui.Hexbin(x=x2, y=y2, title="六角形ビンプロット"),
    ],
    [
        gui.Pie(value=piedata, title="円グラフ"),
    ],
    [
        gui.DScatter(x=x1, y=x1, z=x1, title="3次元散布図"),
        gui.DBar(x=[3, 4, 5], y=[3, 4, 5]),
    ],
    [
        gui.DPlot(x=x1, y=x1, z=x1, title="3次元折線グラフ"),
        gui.DBar(x=[3, 4, 5], y=[3, 4, 5]),
    ],
    [
        gui.Radarplot(value=[2, 3, 4, 10]),
        gui.Radarplotclose(value=[3, 9, 14]),
    ],
    [
        gui.Radarfill(value=[2, 3, 4, 10]),
        gui.Radarscatter(value=[2, 3, 4, 10]),
    ],
    [
        gui.Polarplot(x=[2, 3, 4], y=[3, 4, 10], title="極座標の折線グラフ"),
        gui.Polarscatter(x=[2, 3, 4], y=range(3)),
    ],
]
win = gui.window(layout=layout, scroll=True, maximize=True)
win.run()
