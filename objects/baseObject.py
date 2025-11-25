import win32api
import pyglet

SCREEN_W = win32api.GetSystemMetrics(0)
SCREEN_H = win32api.GetSystemMetrics(1)

class BaseObject():
	def __init__(self):
		self.SCREEN_X = SCREEN_W
		self.SCREEN_Y = SCREEN_H

		pyglet.clock.schedule(self.update)

	def update(self):
		pass