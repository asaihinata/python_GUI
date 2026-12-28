import os
from pathlib import Path

from sgg import AskDirectoryButton, gui


def get_directory():
    askdirectorybutton: AskDirectoryButton = win.get("askdirectorybutton")
    print(os.fspath(askdirectorybutton))
    print(Path(askdirectorybutton))


layout = [
    [gui.AskDirectoryButton(text="ディレクトリを尋ねる")],
    [
        gui.AskDirectoryButton(text="ディレクトリを尋ねる", key="askdirectorybutton"),
        gui.Button(text="ディレクトリのパスを取得する", command=get_directory),
    ],
    [
        gui.AskDirectoryButton(
            text="存在しているディレクトリしか選択できないようにする", mustexist=True
        ),
        gui.AskDirectoryButton(
            text="ダイアログが表示される場所を指定する",
            initialdir=Path(__file__).parent.parent,
        ),
        gui.AskDirectoryButton(text="タイトルを変更する", title="タイトル"),
    ],
]
win = gui.window(layout=layout, title="AskDirectoryButton(test)")
win.run()
