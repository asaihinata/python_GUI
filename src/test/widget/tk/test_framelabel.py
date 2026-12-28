from sgg import gui

framelabel_layout = [[gui.Label(text="framelabel1"), gui.Button(text="framelabel1")]]
layout = [[gui.FrameLabel(layout=framelabel_layout, bg="red", title="framelabel")]]
win = gui.window(layout=layout, title="FrameLabel(test)")
win.run()
