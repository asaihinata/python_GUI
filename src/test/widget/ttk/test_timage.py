from pathlib import Path

from sgg import gui

img_path = Path(__file__).parent / "Lenna.png"
layout = [
    [gui.TImage(file=img_path)],
]
win = gui.window(layout=layout, title="TImage(test)")
win.run()
