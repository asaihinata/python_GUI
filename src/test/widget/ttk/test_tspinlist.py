import string

from sgg import gui


def command():
    print("command")


list_ = [i for i in string.ascii_lowercase]
layout = [
    [gui.TSpinlist(values=list_)],
    [gui.TSpinlist(values=list_, command=command), gui.Label(text="関数を実行する")],
    [gui.TSpinlist(values=list_, wrap=True), gui.Label(text="繰り返す")],
]
win = gui.window(layout=layout, title="TSpinlist(test)")
win.run()
