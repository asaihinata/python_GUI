from sgg import gui

layout = [
    [
        gui.TNotebook(
            tab=[
                {"tabname": "tab1", "layout": [[gui.Label(text="tab1")]]},
                {"tabname": "tab2", "layout": [[gui.Label(text="tab2")]]},
                {"tabname": "tab3", "layout": [[gui.Label(text="tab3")]]},
            ]
        ),
    ]
]
win = gui.window(layout=layout, title="TNotebook(test)")
win.run()
