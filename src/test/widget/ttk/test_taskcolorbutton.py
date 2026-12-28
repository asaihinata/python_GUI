from sgg import TAskColorButton, gui


def get_color():
    taskcolorbutton: TAskColorButton = win.get("taskcolorbutton")
    print(taskcolorbutton.get_color())


def get_rgb():
    taskcolorbutton: TAskColorButton = win.get("taskcolorbutton")
    print(taskcolorbutton.get_rgb())


def get_hex():
    taskcolorbutton: TAskColorButton = win.get("taskcolorbutton")
    print(taskcolorbutton.get_hex())


layout = [
    [gui.TAskColorButton(text="色を尋ねる")],
    [
        gui.TAskColorButton(text="色を尋ねる", key="taskcolorbutton"),
        gui.Button(text="指定された色のデータ取得する", command=get_color),
        gui.Button(text="指定された色のRGB取得する", command=get_rgb),
        gui.Button(text="指定された色の16進数カラーコードを取得する", command=get_hex),
    ],
    [
        gui.TAskColorButton(text="尋ねる色の初期値を指定する", initialcolor="white"),
        gui.TAskColorButton(text="タイトルを変更する", title="タイトル"),
    ],
]
win = gui.window(layout=layout, title="TAskColorButton(test)")
win.run()
