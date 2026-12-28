import string

import numpy as np

from sgg import Listbox, gui

list_ = [i for i in string.ascii_lowercase]
tuple_ = tuple(list_)
range_ = range(1, 10, 1)
np_ = np.array(list_)


def command2():
    listbox2: Listbox = win.get("listbox2")
    print(listbox2.add_height(1))


def command3():
    listbox3: Listbox = win.get("listbox3")
    print(len(listbox3))


def command4():
    listbox4: Listbox = win.get("listbox4")
    for i in listbox4:
        print(i)


layout = [
    [
        gui.Listbox(values=list_),
        gui.Listbox(values=tuple_),
        gui.Listbox(values=range_),
        gui.Listbox(values=np_),
    ],
    [
        gui.Listbox(values=list_, key="listbox1"),
        gui.Label(text="リストボックスの高さを配列の長さと合わせる"),
    ],
    [
        gui.Listbox(values=list_, key="listbox2"),
        gui.Button(text="リストボックスの高さを追加する", command=command2),
    ],
    [
        gui.Listbox(values=list_, key="listbox3"),
        gui.Button(text="リストボックスの値の数を取得する", command=command3),
    ],
    [
        gui.Listbox(values=list_, key="listbox4"),
        gui.Button(text="リストボックスの値のforで取得する", command=command4),
    ],
]
win = gui.window(layout=layout, title="Listbox(test)")
win.get("listbox1").max_set_height()
win.run()
