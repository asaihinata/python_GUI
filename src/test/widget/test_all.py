from pathlib import Path

from sgg import *


def end():
    win.quit()


def commands():
    popup_i = PopupInformation(message="commands実行")
    print(popup_i)


file = Path(__file__).parent / "Lenna.png"
menubar = (
    {"メニューバー1": [{"label": "label1"}, "---", "label2"]},
    {"メニューバー2": [{"label": "quit", "command": end}]},
)
frame_layout = [[gui.Label(text="frame"), gui.Button(text="frame")]]
layout = [
    [gui.Menu(menubar=menubar)],
    [
        gui.Label(text="ラベル1"),
        gui.TLabel(text="ラベル2"),
    ],
    [
        gui.Button(text="ボタン1", command=commands),
        gui.TButton(text="ボタン2", command=commands),
    ],
    [
        gui.AskColorButton(text="色を探す"),
        gui.AskDirectoryButton(text="フォルダを選択する"),
        gui.AskFileButton(text="ファイルを選択する"),
        gui.SaveFileButton(text="ファイルかフォルダを保存する"),
    ],
    [
        gui.TAskColorButton(text="色を探す"),
        gui.TAskDirectoryButton(text="フォルダを選択する"),
        gui.TAskFileButton(text="ファイルを選択する"),
        gui.TSaveFileButton(text="ファイルかフォルダを保存する"),
    ],
    [
        gui.Checkbutton(text="チェックボタン1"),
        gui.Checkbutton(text="チェックボタン1"),
        gui.Checkbutton(text="チェックボタン1", command=commands),
        gui.TCheckbutton(text="チェックボタン2"),
        gui.TCheckbutton(text="チェックボタン2"),
        gui.TCheckbutton(text="チェックボタン2", command=commands),
    ],
    [
        gui.Radiobutton(text="ラジオボタン1"),
        gui.Radiobutton(text="ラジオボタン1"),
        gui.Radiobutton(text="ラジオボタン1", command=commands),
        gui.TRadiobutton(text="ラジオボタン2"),
        gui.TRadiobutton(text="ラジオボタン2"),
        gui.TRadiobutton(text="ラジオボタン2", command=commands),
    ],
    [gui.Entry(value="入力欄1"), gui.TEntry(value="入力欄2")],
    [gui.SpinNumber(), gui.TSpinNumber()],
    [gui.Spinlist(values=range(10)), gui.TSpinlist(values=range(10))],
    [
        gui.Text(text="複数行の入力欄"),
    ],
    [
        gui.Listbox(values=["a", "b", "c"]),
    ],
    [gui.Image(file=file), gui.TImage(file=file)],
    [
        gui.Label(text="プログレスバー"),
        gui.TProgressbar(),
    ],
    [
        gui.Label(text="ノートブック"),
        gui.TNotebook(
            tab=[
                {"tabname": "tab1", "layout": [[gui.Label(text="tab1")]]},
                {"tabname": "tab2", "layout": [[gui.Label(text="tab2")]]},
            ]
        ),
    ],
    [
        gui.Frame(layout=frame_layout),
        gui.TFrame(layout=frame_layout),
    ],
    [
        gui.FrameLabel(layout=frame_layout, title="FrameLabel"),
        gui.TFrameLabel(layout=frame_layout, title="TFrameLabel"),
    ],
]
win = gui.window(layout=layout, scroll=True, maximize=True)
win.run()
