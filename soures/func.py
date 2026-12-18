#type:ignore
class yh_dll_func:
    def __init__(self):
        self.yhdll = ctypes.CDLL("dll/expyh.dll")

    def get_handle_title(self, title):
        # 将字符串转换为字节串
        getti = title.encode('utf-8')  # 将字符串编码为UTF-8字节串
        self.yhdll.yh_getwindowhandle_title.restype = ctypes.c_void_p  
        self.yhdll.yh_getwindowhandle_title.argtypes = [ctypes.c_char_p]  # 修改参数类型为c_char_p
        res = self.yhdll.yh_getwindowhandle_title(getti)  
        return res
    def get_GetProcessIdFromName(self, process_name):
        self.yhdll.GetProcessIdFromName.argtypes = [ctypes.c_char_p]  # 参数类型为char*
        self.yhdll.GetProcessIdFromName.restype = ctypes.c_long
        return self.yhdll.GetProcessIdFromName(process_name.encode('utf-8'))
    def kill_process(self,tclname):
        self.yhdll.yh_closefromprocessname.argtypes = [ctypes.c_wchar_p]
        window_title = tclname
        self.yhdll.yh_closefromprocessname(window_title)