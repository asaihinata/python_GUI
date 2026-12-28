import os
from pathlib import Path

from sgg import TAskDirectoryButton, gui


def get_directory():
    taskdirectorybutton: TAskDirectoryButton = win.get("taskdirectorybutton")
    print(os.fspath(taskdirectorybutton))
    print(Path(taskdirectorybutton))


layout = [
    [gui.TAskDirectoryButton(text="ディレクトリを尋ねる")],
    [
        gui.TAskDirectoryButton(text="ディレクトリを尋ねる", key="taskdirectorybutton"),
        gui.Button(text="ディレクトリのパスを取得する", command=get_directory),
    ],
    [
        gui.TAskDirectoryButton(
            text="存在しているディレクトリしか選択できないようにする", mustexist=True
        ),
        gui.TAskDirectoryButton(
            text="ダイアログが表示される場所を指定する",
            initialdir=Path(__file__).parent.parent,
        ),
        gui.TAskDirectoryButton(text="タイトルを変更する", title="タイトル"),
    ],
]
win = gui.window(layout=layout, title="TAskDirectoryButton(test)")
win.run()
