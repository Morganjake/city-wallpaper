import time
import pyglet

import win32gui, win32api

from objects.box import Box

SCREEN_W = win32api.GetSystemMetrics(0)
SCREEN_H = win32api.GetSystemMetrics(1)

class CreateWallpaper():
	def __init__(self):
		self.window = pyglet.window.Window(
			width=SCREEN_W, height=SCREEN_H,
			caption="Wallpaper", visible=True)

		self.batch = pyglet.graphics.Batch()

		for _ in range(3):
			Box(self.batch)

		self.time = 0

		@self.window.event
		def on_draw():
			self.time = time.time()
			self.window.clear()
			self.batch.draw()

	def run(self):
		pyglet.app.run()

	def getWindowsHandle(self):
		windowsHandle = None
		title = self.window.caption
		while True:
			windowsHandle = win32gui.FindWindow(None, title)
			if windowsHandle: break
			time.sleep(0.01)

		return windowsHandle