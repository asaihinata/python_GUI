from sgg import Text, gui


def command():
    print("command")


layout = [
    [gui.Text(text="複数行の文字列を入力できる入力欄")],
    [gui.Label(text="複数行の入力")],
    [
        gui.Text(text="複数行の入力\n複数行の入力\n複数行の入力\n複数行の入力"),
    ],
]
win = gui.window(layout=layout, title="Text(test)")
win.run()
