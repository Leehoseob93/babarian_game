import time
from PyQt5.QtCore import Qt
from .axe import Axe

class AxeManager:
    def __init__(self, character):
        self.character = character
        self.cooldown = 0.2
        self.last_throw_time = 0
        self.axes = {1:Axe(self.character,axe_id=1), 2:Axe(self.character,axe_id=2)}

    def key_press(self,key):
        if key != Qt.Key_A:
            return

        now = time.time()

        if now - self.last_throw_time < self.cooldown:
            return
        
        ready_axes = [ax for ax in self.axes.values() if ax.state == 'ready']
        if not ready_axes:
            return
        
        ready_axes.sort(key = lambda a: a.id)
        axe = ready_axes[0]

        axe.throw()
        self.last_throw_time = now

    def update(self):
        for axe in self.axes.values():
            axe.update()


    def draw(self, painter):
        for axe in self.axes.values():
            axe.draw(painter)