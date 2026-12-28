from sgg import TCheckbutton, gui


def get_check():
    tcheckbutton1: TCheckbutton = win.get("tcheckbutton1")
    print(tcheckbutton1.get())


def set_check():
    tcheckbutton2: TCheckbutton = win.get("tcheckbutton2")
    tcheckbutton2.set(True)


def command1():
    print("command1")


def command2():
    print("command2")


layout = [
    [
        gui.TCheckbutton(text="チェックボタンウィジェット"),
        gui.TCheckbutton(text="チェックボタンウィジェット"),
        gui.TCheckbutton(text="チェックボタンウィジェット"),
        gui.TCheckbutton(text="チェックボタンウィジェット"),
    ],
    [
        gui.TCheckbutton(text="チェックボタン", key="tcheckbutton1"),
        gui.Button(text="状態を取得する", command=get_check),
    ],
    [
        gui.TCheckbutton(text="チェックボタン", key="tcheckbutton2"),
        gui.Button(text="状態を変更する", command=set_check),
    ],
    [
        gui.TCheckbutton(text="関数を実行する", command=command1),
        gui.TCheckbutton(text="関数を複数実行する", command=(command1, command2)),
        gui.TCheckbutton(
            text="関数をlambda関数で実行する", command=lambda: print("lambda")
        ),
    ],
]
win = gui.window(layout=layout, title="TCheckbutton(test)")
win.run()
