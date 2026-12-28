from sgg import gui


def command():
    print("command")


layout = [
    [gui.TScale()],
    [gui.TScale(command=command), gui.Label(text="関数を実行する")],
]
win = gui.window(layout=layout, title="TScale(test)")
win.run()
