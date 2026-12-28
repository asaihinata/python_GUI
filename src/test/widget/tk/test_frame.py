from sgg import gui

frame_layout = [[gui.Label(text="frame1"), gui.Button(text="frame1")]]
layout = [[gui.Frame(layout=frame_layout, bg="red")]]
win = gui.window(layout=layout, title="Frame(test)")
win.run()
