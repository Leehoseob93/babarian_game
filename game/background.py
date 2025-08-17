from PyQt5.QtGui import QPixmap

class Background:
    def __init__(self):
        self.bg = QPixmap("assets/background.png")
        self.wall_width = 200
        self.origin_x = 0
        self.origin_y = 0

    def play_rect(self):
        w = self.wall_width
        return(w,w,self.width()-w,self.height()-w)

    def draw(self, painter):
        painter.drawPixmap(0, 0, self.bg)

    def height(self):
        return self.bg.height()

    def width(self):
        return self.bg.width()
