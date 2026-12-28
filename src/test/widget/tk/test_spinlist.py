import string

from sgg import gui


def command():
    print("command")


list_ = [i for i in string.ascii_lowercase]
layout = [
    [gui.Spinlist(values=list_)],
    [gui.Spinlist(values=list_, command=command), gui.Label(text="関数を実行する")],
    [gui.Spinlist(values=list_, wrap=True), gui.Label(text="繰り返す")],
]
win = gui.window(layout=layout, title="Spinlist(test)")
win.run()
