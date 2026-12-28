from sgg import gui

tframelabel_layout = [[gui.Label(text="tframe1label"), gui.Button(text="tframe1label")]]
layout = [[gui.TFrameLabel(layout=tframelabel_layout, bg="red", title="tframelabel")]]
win = gui.window(layout=layout, title="TFrameLabel(test)")
win.run()
