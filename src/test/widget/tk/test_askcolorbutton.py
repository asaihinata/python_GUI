from sgg import AskColorButton, gui


def get_color():
    askcolorbutton: AskColorButton = win.get("askcolorbutton")
    print(askcolorbutton.get_color())


def get_rgb():
    askcolorbutton: AskColorButton = win.get("askcolorbutton")
    print(askcolorbutton.get_rgb())


def get_hex():
    askcolorbutton: AskColorButton = win.get("askcolorbutton")
    print(askcolorbutton.get_hex())


layout = [
    [gui.AskColorButton(text="色を尋ねる")],
    [
        gui.AskColorButton(text="色を尋ねる", key="askcolorbutton"),
        gui.Button(text="指定された色のデータ取得する", command=get_color),
        gui.Button(text="指定された色のRGB取得する", command=get_rgb),
        gui.Button(text="指定された色の16進数カラーコードを取得する", command=get_hex),
    ],
    [
        gui.AskColorButton(text="尋ねる色の初期値を指定する", initialcolor="white"),
        gui.AskColorButton(text="タイトルを変更する", title="タイトル"),
    ],
]
win = gui.window(layout=layout, title="AskColorButton(test)")
win.run()
