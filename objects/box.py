from random import randint
from pyglet import shapes, clock
from pyglet.window import mouse

from objects.baseObject import BaseObject

class Box(BaseObject):
	def __init__(self, batch):
		super().__init__()

		self.box = shapes.Rectangle(
			randint(0, self.SCREEN_X), randint(0, self.SCREEN_Y),
			120, 120,
			color=(randint(0, 255), randint(0, 255), randint(0, 255), 255),
			batch=batch
		)


	def update(self, dt):
		self.box.position = (randint(0, self.SCREEN_X), randint(0, self.SCREEN_Y))