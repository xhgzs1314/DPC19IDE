plugin = package_plugin_code() # type: ignore # 拉取开发者包
keyboard = plugin.keyboard()
voice = plugin.voice()
thread = plugin.thread()
sound = voice.load('./plugin/voice-coding-music/gg.mp3') 
def on_press(key):
    global sound
    sound.play()

def on_release(key):
    pass
def new_tcy():
    global keyboard
    global on_press
    global on_release
    keyboard.listen(on_press,on_release)
fk = thread.new(new_tcy)
thread.set_daemon(fk,True)
thread.start(fk)