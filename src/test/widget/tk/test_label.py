from sgg import gui

layout = [
    [gui.Label(text="ラベル")],
    [
        gui.Label(text="文字色を変える", fg="red"),
        gui.Label(text="背景色を変える", bg="aqua"),
    ],
]
win = gui.window(layout=layout, title="Label(test)")
win.run()
