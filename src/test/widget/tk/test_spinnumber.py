from sgg import gui


def command():
    print("command")


layout = [
    [gui.SpinNumber()],
    [gui.SpinNumber(command=command), gui.Label(text="関数を実行する")],
    [gui.SpinNumber(value=5, from_=0, to=10, wrap=True), gui.Label(text="繰り返す")],
]
win = gui.window(layout=layout, title="SpinNumber(test)")
win.run()
