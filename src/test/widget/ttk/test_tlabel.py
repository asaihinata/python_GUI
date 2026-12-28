from sgg import gui

layout = [
    [gui.TLabel(text="ラベル")],
    [
        gui.TLabel(text="文字色を変える", fg="red"),
        gui.TLabel(text="背景色を変える", bg="aqua"),
    ],
]
win = gui.window(layout=layout, title="TLabel(test)")
win.run()
