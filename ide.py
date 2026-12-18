import tkinter as tk
from tkinter import Menu, PhotoImage, Tk, messagebox,filedialog,simpledialog
import sys
import hashlib
import os
import datetime
import tkinter
import urllib.request
import uuid
import requests
import json
import webbrowser
import pymysql
import re
import tempfile
import time
import smtplib 
import random
import base64
from email.mime.text import MIMEText
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from email.utils import formataddr
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
from os import listdir
import pyzipper
from os.path import isfile, join
import webview
import string
import shutil
import pygame
import threading
from pynput.keyboard import Listener, Key
import ctypes
from tkinter import Button, Entry, Frame, Label, Text, Tk, messagebox
from tkinter.ttk import Notebook
import subprocess

from config import PACKAGE_AES_KEY, PACKAGE_ZIP_PASSWORD

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PACKAGE_PATH = os.path.join(BASE_DIR, 'package.dpc')


def decrypt_file_content(encrypted_data, password):
    iv = encrypted_data[:16]
    encrypted_data = encrypted_data[16:]
    key = password.encode()
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    decrypted_padded_data = decryptor.update(encrypted_data) + decryptor.finalize()
    unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
    try:
        decrypted_data = unpadder.update(decrypted_padded_data) + unpadder.finalize()
    except ValueError as e:
        print("资源包解包失败")
        raise e
    return decrypted_data
def read_encrypted_zip_files(zip_path, password, file_list):
    file_contents = {}
    with pyzipper.AESZipFile(zip_path) as zip_ref:
        zip_ref.setpassword(password.encode())
        for file_name in file_list:
            if file_name in zip_ref.namelist():
                with zip_ref.open(file_name) as file:
                    data = file.read()
                    if(file_name == 'coding-helper.json'):
                        file_contents[file_name] = data
                    else:    
                        data_j = decrypt_file_content(data, PACKAGE_AES_KEY)
                        file_contents[file_name] = data_j
            else:
                prinfq(f"文件 {file_name} 不在资源包内")
    return file_contents
completions_funcall = {}
main_inthebeginingof_reszip = None
try :   
        main_inthebeginingof_reszip = read_encrypted_zip_files(PACKAGE_PATH, PACKAGE_ZIP_PASSWORD, 
        ['coding-helper.json','file.dpc','gui.dpc','main.dpc','main2.dpc',
         'plugin.dpc','stcode.dpc','browner.dpc','plugin_center.dpc','func.dpc','build.dpc'])
        data = json.loads(main_inthebeginingof_reszip['coding-helper.json'])
        if 'coding_tips' in data:
            value = data['coding_tips']
            completions_funcall = value
        else:
            print('资源项目异常')
        exec(main_inthebeginingof_reszip['build.dpc'])
        exec(main_inthebeginingof_reszip['file.dpc'])
        exec(main_inthebeginingof_reszip['gui.dpc'])
        exec(main_inthebeginingof_reszip['browner.dpc'])
        exec(main_inthebeginingof_reszip['plugin_center.dpc'])
        exec(main_inthebeginingof_reszip['func.dpc'])
except Exception as e:
    print('未找到Package包!!!或package包异常'+e)
package_file = package_file_i() # type: ignore # 获取包文件
package_gui = package_gui_i() # type: ignore # 获取GUI包
package_browner_yhs = NewBrowser_yhuang() # type: ignore # 获取浏览器包
package_plugin_market = plugin_market_s() # type: ignore # 获取插件包
package_plugin_market_code = plugin_market_code() # type: ignore # 拉取开发者包
yhdll = yh_dll_func() # type: ignore # 获取Dll函数包
def package_plugin_code():
    return package_plugin_market_code
completions_funcall_func = []
completions_funcall_variable = []
exec(main_inthebeginingof_reszip['main2.dpc'])
def remove_empty_lines(text):
    lines = text.split("\n")  
    non_empty_lines = [line for line in lines if line.strip() != ""]  
    return "\n".join(non_empty_lines)
filepathdpc2 = ""
jmrun = 0
line_num = 0
frbl = ''
wx = ''
doom = 0
load_ly = 0
newelseif_count = 0
wdplugind_menu = ''
tab_contents = {}
function_meet = 0
while_meet_down = 0
iflineinpackagetoimport = [0,0,0,0,0]
jyenter = 0
padder = padding.PKCS7(128).padder()
unpadder = padding.PKCS7(128).unpadder()
fun_meet = 0
my_sender = ''  
my_pass = ''  
zjcounas_list = []
functiond = {}
functiond_env = {}
importpackageall = ['<include ispc-y>\n','<include coryp-file>\n','<include net-mail>\n','<include< database>\n','<include gui-wd>\n']
env = ''
ycc_bl = ''
execute_block = True
button_bcmbc = 0
my_user = '' 
ppz=''
def encrypt_file(file_path, out_path,keys,ivs): #加密文件v2
    package_file.encrypt_file(file_path, out_path,keys,ivs)
def decrypt_file(file_path, out_path,keys,ivs):#解密文件v2
    package_file.decrypt_file(file_path, out_path,keys,ivs)
def prinfq(prinf_content):
    new_info_text.insert(tk.END,prinf_content+'\n') # type: ignore
exec(main_inthebeginingof_reszip['plugin.dpc'])
exec(main_inthebeginingof_reszip['stcode.dpc'])
def plugin_use():
    plugins_dir = "plugin"
    for plugin_folder in os.listdir(plugins_dir):
        plugin_path = os.path.join(plugins_dir, plugin_folder)
        if os.path.isdir(plugin_path):
            info_path = os.path.join(plugin_path, 'index.py')
            info_path2 = os.path.join(plugin_path, 'info.json')
            if os.path.exists(info_path):
                with open(info_path2, 'r', encoding="utf-8") as f:
                    infos = json.loads(f.read())
                    if(infos['插件状态'] == 'open'):
                        with open(info_path, 'r', encoding="utf-8") as f:
                            info = f.read()
                            try:
                                exec(info)
                            except Exception as e:
                                prinfq(f"插件 {plugin_folder} 加载失败")
try:
    plugin_use()
except Exception as e:
    prinfq(f"插件加载失败")
exec(main_inthebeginingof_reszip['main.dpc'])