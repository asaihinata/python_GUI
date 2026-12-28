from sgg import Checkbutton, gui


def get_check():
    checkbutton1: Checkbutton = win.get("checkbutton1")
    print(checkbutton1.get())


def set_check():
    checkbutton2: Checkbutton = win.get("checkbutton2")
    checkbutton2.set(True)


def command1():
    print("command1")


def command2():
    print("command2")


layout = [
    [
        gui.Checkbutton(text="チェックボタンウィジェット"),
        gui.Checkbutton(text="チェックボタンウィジェット"),
        gui.Checkbutton(text="チェックボタンウィジェット"),
        gui.Checkbutton(text="チェックボタンウィジェット"),
    ],
    [
        gui.Checkbutton(text="チェックボタン", key="checkbutton1"),
        gui.Button(text="状態を取得する", command=get_check),
    ],
    [
        gui.Checkbutton(text="チェックボタン", key="checkbutton2"),
        gui.Button(text="状態を変更する", command=set_check),
    ],
    [
        gui.Checkbutton(text="関数を実行する", command=command1),
        gui.Checkbutton(text="関数を複数実行する", command=(command1, command2)),
        gui.Checkbutton(
            text="関数をlambda関数で実行する", command=lambda: print("lambda")
        ),
    ],
]
win = gui.window(layout=layout, title="Checkbutton(test)")
win.run()
