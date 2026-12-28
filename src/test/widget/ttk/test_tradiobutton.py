from sgg import gui


def command1():
    print("command1")


def command2():
    print("command2")


layout = [
    [
        gui.TRadiobutton(text="ラジオボタン"),
        gui.TRadiobutton(text="ラジオボタン"),
        gui.TRadiobutton(text="ラジオボタン"),
        gui.TRadiobutton(text="ラジオボタン"),
    ],
    [gui.Label(text="グループ名を指定する")],
    [
        gui.TRadiobutton(text="radio1", group="radio1"),
        gui.TRadiobutton(text="radio1", group="radio1"),
        gui.TRadiobutton(text="radio2", group="radio2"),
        gui.TRadiobutton(text="radio2", group="radio2"),
    ],
    [
        gui.TRadiobutton(group="radio1", text="関数を実行する", command=command1),
        gui.TRadiobutton(
            group="radio1", text="関数を複数実行する", command=(command1, command2)
        ),
        gui.TRadiobutton(
            group="radio1", text="lambda式で実行する", command=lambda: print("lambda")
        ),
    ],
]
win = gui.window(layout=layout, title="TRadiobutton(test)")
win.run()
