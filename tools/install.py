import winreg
import os
script_path = os.path.abspath(__file__)
script_dir = os.path.dirname(script_path)
logo_path = os.path.join(script_dir, 'logo.ico')
file_type_key = winreg.CreateKey(winreg.HKEY_CLASSES_ROOT, ".dpcd")
default_icon_key = winreg.CreateKey(file_type_key, "DefaultIcon")
winreg.SetValueEx(default_icon_key, "", 0, winreg.REG_SZ, logo_path)
winreg.CloseKey(default_icon_key)
winreg.CloseKey(file_type_key)
os.system('ie4uinit.exe -show')

