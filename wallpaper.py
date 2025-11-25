import time
import pyglet
from pyglet import shapes
import win32gui, win32api

SCREEN_W = win32api.GetSystemMetrics(0)
SCREEN_H = win32api.GetSystemMetrics(1)
class CreateWallpaper():
	def __init__(self):
		self.window = pyglet.window.Window(
			width=SCREEN_W, height=SCREEN_H,
			caption="Wallpaper", visible=True)

		self.batch = pyglet.graphics.Batch()

		self.box = shapes.Rectangle(
			50, SCREEN_H // 2 - 50,
			120, 120,
			color=(255, 80, 60),
			batch=self.batch
		)
		self.vx = 150

		@self.window.event
		def on_draw():
			self.window.clear()
			self.batch.draw()

		pyglet.clock.schedule(self.update)

	def run(self):
		pyglet.app.run()

	def update(self, delta):
		self.box.x += self.vx * delta
		if self.box.x + self.box.width > SCREEN_W:
			self.box.x = SCREEN_W - self.box.width
			self.vx *= -1
		elif self.box.x < 0:
			self.box.x = 0
			self.vx *= -1

	def getWindowsHandle(self):
		windowsHandle = None
		title = self.window.caption
		while True:
			windowsHandle = win32gui.FindWindow(None, title)
			if windowsHandle: break
			time.sleep(0.01)

		return windowsHandle