from sgg import gui


def command_1():
    print("command1")


def command_2():
    print("command2")


layout = [
    [gui.TButton(text="ボタンウィジェット")],
    [
        gui.TButton(text="関数を実行する", command=command_1),
        gui.TButton(text="複数の関数を実行する", command=(command_1, command_2)),
        gui.TButton(text="lambda関数で実行する", command=lambda: print("lambda")),
    ],
]
win = gui.window(layout=layout, title="TButton(test)")
win.run()
