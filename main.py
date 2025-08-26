import os
import eel
eel.init("www")
os.system('start msedge.exe --app"htto://localhost:8000/index.html"')
eel.start('index.html',mode=None,host='localhost',block=True)