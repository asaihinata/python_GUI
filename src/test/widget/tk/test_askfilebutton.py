import os
from pathlib import Path

from sgg import AskFileButton, gui


def get_directory():
    askfilebutton: AskFileButton = win.get("askfilebutton")
    print(os.fspath(askfilebutton))
    print(Path(askfilebutton))


layout = [
    [gui.AskFileButton(text="ファイルを尋ねる")],
    [
        gui.AskFileButton(text="ファイルを尋ねる", key="askfilebutton"),
        gui.Button(text="ファイルのパスを取得する", command=get_directory),
    ],
    [
        gui.AskFileButton(
            text="存在しているファイルしか選択できないようにする", mustexist=True
        )
    ],
    [
        gui.AskFileButton(
            text="ダイアログが表示される場所を指定する",
            initialdir=Path(__file__).parent.parent,
        )
    ],
    [
        gui.AskFileButton(
            text="ダイアログを開いたときに選択されたファイルを指定する",
            initialfile=__file__,
            initialdir=Path(__file__).parent,
        )
    ],
    [gui.AskFileButton(text="タイトルを変更する", title="タイトル")],
    [gui.AskFileButton(text="タイトルを変更する")],
]
win = gui.window(layout=layout, title="AskFileButton(test)")
win.run()
