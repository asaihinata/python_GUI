from sgg import Entry, gui

count = 0


def get_input():
    entry1: Entry = win.get("entry1")
    print(entry1.get())


def set_input():
    global count
    entry1: Entry = win.get("entry2")
    count += 1
    entry1.set(f"文字を変更する({count}回目)")


layout = [
    [gui.Entry(value="文字を入力する")],
    [
        gui.Entry(value="入力された文字を調べる", key="entry1"),
        gui.Button(text="入力された文字を調べる", command=get_input),
    ],
    [
        gui.Entry(value="文字を変更する(0回目)", key="entry2"),
        gui.Button(text="文字の変更", command=set_input),
    ],
]
win = gui.window(layout=layout, title="Entry(test)")
win.run()
