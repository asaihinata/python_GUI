from sgg import gui


def command():
    print("commandの実行")


layout = [
    [gui.TSpinNumber(value=-30, from_=-30, to=-30)],
    [gui.TSpinNumber(command=command), gui.Label(text="関数を実行する")],
    [gui.TSpinNumber(value=5, from_=0, to=10, wrap=True), gui.Label(text="繰り返す")],
]
win = gui.window(layout=layout, title="TSpinNumber(test)")
win.run()
