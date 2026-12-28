from sgg import gui


def command():
    print("command")


layout = [
    [gui.Scale()],
    [gui.Scale(command=command), gui.Label(text="関数を実行する")],
]
win = gui.window(layout=layout, title="Scale(test)")
win.run()
