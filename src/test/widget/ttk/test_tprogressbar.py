from sgg import TProgressbar, gui


def start():
    tprogressbar: TProgressbar = win.get("tprogressbar")
    tprogressbar.start()


def stop():
    tprogressbar: TProgressbar = win.get("tprogressbar")
    tprogressbar.stop()


layout = [
    [gui.TProgressbar()],
    [
        gui.TProgressbar(key="tprogressbar"),
        gui.Button(text="プログレスバーを動かす", command=start),
        gui.Button(text="プログレスバーを止める", command=stop),
    ],
]
win = gui.window(layout=layout, title="TProgressbar(test)")
win.run()
