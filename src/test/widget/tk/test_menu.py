from sgg import gui


def end():
    win.quit()


def command1():
    print("command1")


def command2():
    print("command2")


menubar = (
    {"メニューバー1": [{"label": "label1"}, "---", "label2"]},
    {
        "メニューバー2": [
            {"label": "関数を実行する", "command": command1},
            {"label": "関数を複数実行する", "command": (command1, command2)},
        ]
    },
    {"メニューバー3": [{"label": "ウィンドウを閉じる", "command": end}]},
)

layout = [
    [gui.Menu(menubar=menubar)],
]
win = gui.window(layout=layout, title="Menu(test)")
win.run()
