from sgg import gui

tframe_layout = [[gui.Label(text="tframe1"), gui.Button(text="tframe1")]]
layout = [[gui.TFrame(layout=tframe_layout, bg="red")]]
win = gui.window(layout=layout, title="TFrame(test)")
win.run()
