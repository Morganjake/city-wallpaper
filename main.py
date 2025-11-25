import win32con, win32gui, win32api

from wallpaper import CreateWallpaper

def getWorkerW():
	progman = win32gui.FindWindow("Progman", None)
	win32gui.SendMessageTimeout(progman, 0x052C, 0, 0, win32con.SMTO_NORMAL, 1000)

	# Finds the correct workerW that hosts the desktop icons
	workerW = None
	def enum_windows(winID, _):
		nonlocal workerW
		if win32gui.FindWindowEx(winID, 0, "SHELLDLL_DefView", None):
			workerW = win32gui.FindWindowEx(0, winID, "WorkerW", None)
		return True
	win32gui.EnumWindows(enum_windows, None)
	return workerW



def main():
	wallpaper = CreateWallpaper()
	windowsHandle = wallpaper.getWindowsHandle()

	# Get WorkerW and set it as parent
	workerW = getWorkerW()
	if not workerW:
		print("WorkerW not found, exiting script")
		exit(0)
	
	# Changes window style and reparents the window to WorkerW
	style = win32gui.GetWindowLong(windowsHandle, win32con.GWL_STYLE)
	style &= ~(win32con.WS_OVERLAPPEDWINDOW)
	style |= win32con.WS_CHILD
	win32gui.SetWindowLong(windowsHandle, win32con.GWL_STYLE, style)
	win32gui.SetParent(windowsHandle, workerW)
	sw = win32api.GetSystemMetrics(0)
	sh = win32api.GetSystemMetrics(1)
	win32gui.SetWindowPos(windowsHandle, win32con.HWND_BOTTOM, 0, 0, sw, sh,
	win32con.SWP_SHOWWINDOW)

	print("Reparented to WorkerW:", workerW)

	wallpaper.run()

if __name__ == "__main__":
	main()