from sgg import gui


def command_1():
    print("command1")


def command_2():
    print("command2")


layout = [
    [gui.Button(text="ボタンウィジェット")],
    [
        gui.Button(text="関数を実行する", command=command_1),
        gui.Button(text="複数の関数を実行する", command=(command_1, command_2)),
        gui.Button(text="lambda関数で実行する", command=lambda: print("lambda")),
    ],
]
win = gui.window(layout=layout, title="Button(test)")
win.run()
