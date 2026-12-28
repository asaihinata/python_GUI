from sgg import TEntry, gui

count = 0


def get_input():
    tentry1: TEntry = win.get("tentry1")
    print(tentry1.get())


def set_input():
    global count
    tentry1: TEntry = win.get("tentry2")
    count += 1
    tentry1.set(f"文字を変更する({count}回目)")


layout = [
    [gui.TEntry(value="文字を入力する")],
    [
        gui.TEntry(value="入力された文字を調べる", key="tentry1"),
        gui.Button(text="入力された文字を調べる", command=get_input),
    ],
    [
        gui.TEntry(value="文字を変更する(0回目)", key="tentry2"),
        gui.Button(text="文字の変更", command=set_input),
    ],
]
win = gui.window(layout=layout, title="TEntry(test)")
win.run()
