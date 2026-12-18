

import os
import random
import re
import string
import subprocess
import tempfile
from tkinter import Button, Entry, Frame, Label, Text, Tk, filedialog
from tkinter.ttk import Notebook

import tk

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def yh_jb_to_build():
    doemlist = []
    infobuild = []
    alldemsapath = ''
    newelseif_count = 0
    fun_meet = 0
    def package_app(self):
        global allpathin
        global infobuild
        filepathbuld = allpathin
        script_path = os.path.abspath(filepathbuld)
        os.rename(script_path, script_path + ".cpp")
        script_path = script_path + ".cpp"
        viuo_path = os.path.abspath(infobuild[1])
        exe_name = infobuild[0]
        output_path = os.path.join(viuo_path, exe_name)
        compiler = os.path.join(BASE_DIR, 'MinGW64', 'bin', 'g++.exe')
        cmd = [compiler, '-fexec-charset=GBK', script_path, '-o', output_path]
        try:
            subprocess.run(cmd, check=True)
            fuckshit_new(self,f"脚本已成功打包为可执行程序至{output_path}",False)
        except subprocess.CalledProcessError as e:
            fuckshit_new(self,"打包失败："+str(e),False)
    def get_codekey2(keyword, text):
        pattern = rf"{re.escape(keyword)}\(([^)]+)\)"
        match = re.search(pattern, text)
        if match:
            args_raw = match.group(1)
            args_raw = re.sub(r'\[.*?\]', '', args_raw)
            def handle_braces(match):
                brace_content = match.group(0)
                before_brace = match.start()
                after_brace = match.end()
                pre_text = args_raw[:before_brace]
                post_text = args_raw[after_brace:]
                if pre_text and pre_text[-1] != ',':
                    brace_content = ',' + brace_content
                if post_text and post_text[0] != ',' and pre_text[-1] != ',':
                    brace_content += ','
                return brace_content
            args_raw = re.sub(r'{[^}]*}', handle_braces, args_raw)
            args_raw = args_raw.replace('{', '').replace('}', '')
            args_list = re.split(r'(?<!\\),', args_raw)
            def add_quotes_if_needed(arg, skip_values=None):
                if arg.replace('.', '', 1).isdigit() or (arg.startswith('-') and arg[1:].replace('.', '', 1).isdigit()):
                    try:
                        float(arg)
                        return arg 
                    except ValueError:
                        pass  
                if skip_values is None or arg not in skip_values:
                    return f'"{arg}"'
                return arg
            args_list = [add_quotes_if_needed(arg,doemlist) for arg in args_list if arg.strip()]
            args_raw = ','.join(args_list)
            args_raw = re.sub(r',+', ',', args_raw).strip(',')
            return args_raw
        else:
            return None
    def get_codekey_cout(keyword, text):
        pattern = rf"{re.escape(keyword)}\(([^)]+)\)"
        match = re.search(pattern, text)
        if match:
            args_raw = match.group(1)
            args_raw = re.sub(r'\[.*?\]', '', args_raw)
            def handle_braces(match):
                brace_content = match.group(0)
                before_brace = match.start()
                after_brace = match.end()
                pre_text = args_raw[:before_brace]
                post_text = args_raw[after_brace:]
                if pre_text and pre_text[-1] != ',':
                    brace_content = ',' + brace_content
                if post_text and post_text[0] != ',' and pre_text[-1] != ',':
                    brace_content += ','
                return brace_content
            args_raw = re.sub(r'{[^}]*}', handle_braces, args_raw)
            args_raw = args_raw.replace('{', '').replace('}', '')
            args_list = re.split(r'(?<!\\),', args_raw)
            def add_quotes_if_needed(arg, skip_values=None):
                if arg.replace('.', '', 1).isdigit() or (arg.startswith('-') and arg[1:].replace('.', '', 1).isdigit()):
                    try:
                        float(arg)
                        return arg 
                    except ValueError:
                        pass  
                if skip_values is None or arg not in skip_values:
                    return f'"{arg}"'
                return arg
            args_list = [add_quotes_if_needed(arg,doemlist) for arg in args_list if arg.strip()]
            args_raw = ','.join(args_list)
            args_raw = re.sub(r',+', ',', args_raw).strip(',')
            return (args_raw)
        else:
            return None
    def searchdef2(file_path, keyword, wbornum, whilenum):
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        in_function = False
        in_block = False
        collecting = False
        function_content = []
        current_content = []
        block_start_line = -1
        in_if_block = False 
        for i, line in enumerate(lines):
            stripped_line = line.strip()
            if stripped_line.startswith(keyword) and '(' in stripped_line and ')' in stripped_line:
                last_close_parenthesis = stripped_line.rfind(')')
                if last_close_parenthesis != -1:
                    if stripped_line[last_close_parenthesis + 1:].strip() == '{':
                        in_function = True
                        collecting = True
                        block_start_line = i
                        continue
            if collecting:
                if stripped_line == '{':
                    in_block = True
                elif stripped_line == '}':
                    in_block = False
                    if in_if_block:
                        in_if_block = False 
                    else:
                        collecting = False
                        function_content.append(''.join(current_content).strip() + '\n}')
                        current_content = []
                else:
                    if 'if' in stripped_line and '(' in stripped_line and ')' in stripped_line:
                        in_if_block = True  
                    current_content.append(line)
                if in_function and not in_block:
                    in_block = True
        full_content = function_content[whilenum]
        dpmvcjd = full_content.splitlines()
        doom2 = len(dpmvcjd) + 1
        if wbornum == 1:
            return doom2
        elif wbornum == 2:
            if in_if_block == True:
                return [full_content,0]
            else:
                return [full_content,1]
    def searchdef(file_path, keyword, wbornum):
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        function_contents = []
        function_count = 0  
        block_nesting = 0  
        else_started = False  
        for i, line in enumerate(lines):
            stripped_line = line.strip()
            if stripped_line.startswith(keyword) and '(' in stripped_line and ')' in stripped_line:
                if '{' in stripped_line:
                    function_count += 1  
                    block_nesting += 1 
                    function_name = f"{keyword}{function_count}"
                    function_contents.append((function_name, [])) 
                    continue
            if block_nesting > 0:
                if stripped_line == '{':
                    block_nesting += 1  
                elif stripped_line == '}':
                    block_nesting -= 1  
                    if block_nesting == 0:
                        function_contents[-1][1].append(line)
                else:
                    if stripped_line.startswith('else'):
                        else_started = True
                    function_contents[-1][1].append(line)
        results = []
        for func_name, content in function_contents:
            content_str = ''.join(content).strip()
            if wbornum == 1:
                results.append(len(content_str.splitlines()) + 1 if content_str else 0)
            elif wbornum == 2:
                else_content = [line for line in content if line.strip().startswith('else')]
                results.append((content_str, ''.join(else_content).strip()))
        return results if wbornum in (1, 2) else None
    allpathin = ''
    def zddeget2(contentb):
        pattern = r'while\((.*?)\)'
        match = re.search(pattern, contentb)
        if match:
            value_inside_brackets = match.group(1)
            return value_inside_brackets
    def remove_empty_lines(text):
        lines = text.split("\n")  
        non_empty_lines = [line for line in lines if line.strip() != ""]  
        return "\n".join(non_empty_lines)
    def zddeget(contentb):
        pattern = r'if\((.*?)\)'
        match = re.search(pattern, contentb)
        if match:
            value_inside_brackets = match.group(1)
            return value_inside_brackets
    def tempifnow(doom_true, doom_false):
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file2:
            temp2 = temp_file2.name
            temp_file2.write(doom_true)
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file3:
            temp3 = temp_file3.name
            temp_file3.write(doom_false)
        file1 = build_start(temp2,1,1)
        file2 = build_start(temp3,1,1)
        with open(file1, 'r', encoding='utf-8') as file_one:
            temp2content = file_one.read()
        with open(file2, 'r', encoding='utf-8') as file_two:
            temp3content = file_two.read()
        return [temp2content, temp3content]
    def tempifnow2(doom_true):
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file2:
            temp2 = temp_file2.name
            temp_file2.write(doom_true)
        file1 = build_start(temp2,1,1)
        with open(file1, 'r', encoding='utf-8') as file_one:
            temp2content = file_one.read()
        return temp2content
    def searchdef_def(file_path, keyword,whilenum):
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        in_function = False
        in_block = False
        collecting = False
        function_content = []
        current_content = []
        block_start_line = -1
        in_if_block = False 
        for i, line in enumerate(lines):
            stripped_line = line.strip()
            if stripped_line.startswith(keyword) and '(' in stripped_line and ')' in stripped_line:
                last_close_parenthesis = stripped_line.rfind(')')
                if last_close_parenthesis != -1:
                    if stripped_line[last_close_parenthesis + 1:].strip() == '{':
                        in_function = True
                        collecting = True
                        block_start_line = i
                        continue
            if collecting:
                if stripped_line == '{':
                    in_block = True
                elif stripped_line == '}':
                    in_block = False
                    if in_if_block:
                        in_if_block = False 
                    else:
                        collecting = False
                        function_content.append(''.join(current_content).strip() + '\n}')
                        current_content = []
                else:
                    if 'if' in stripped_line and '(' in stripped_line and ')' in stripped_line:
                        in_if_block = True  
                    current_content.append(line)
                if in_function and not in_block:
                    in_block = True
        full_content2 = function_content[whilenum]
        dpmvcjd = full_content2.splitlines()
        doom23 = len(dpmvcjd) + 1
        return [doom23,full_content2]
    def zddeget3(contentb):
        pattern = r'function\((.*?)\)'
        match = re.search(pattern, contentb)
        if match:
            value_inside_brackets = match.group(1)
            return value_inside_brackets

    def repair_brackets(code):
        stack = []  
        fixed_code = list(code)  
        i = 0
        while i < len(fixed_code):
            if fixed_code[i] in "([{":
                stack.append((fixed_code[i], i))  
            elif fixed_code[i] in ")]}":
                if stack and matching_bracket(stack[-1][0], fixed_code[i]):
                    stack.pop()  
                else:
                    opening_bracket = find_matching_opening_bracket(fixed_code[i])
                    if opening_bracket:
                        fixed_code.insert(i, opening_bracket)  
                    else:
                        return "无法修复的括号错误"  
            i += 1
        if stack:
            return "无法修复的括号错误"
        return ''.join(fixed_code)
    def matching_bracket(opening, closing):
        bracket_pairs = {"(": ")", "[": "]", "{": "}"}
        return bracket_pairs.get(opening) == closing
    def find_matching_opening_bracket(closing_bracket):
        bracket_pairs = {")": "(", "]": "[", "}": "{"}
        return bracket_pairs.get(closing_bracket)
    def replace_commas_with_angle_brackets_cout(text):
        result = ""
        quote_state = 0
        for char in text:
            if char == "'":
                if quote_state == 0 or (quote_state == 1 and result[-1] == '\\'):
                    quote_state = 1
                elif quote_state == 1 and result[-1] != '\\':
                    quote_state = 0
                result += char
            elif char == '"':
                if quote_state == 0 or (quote_state == 2 and result[-1] == '\\'):
                    quote_state = 2
                elif quote_state == 2 and result[-1] != '\\':
                    quote_state = 0
                result += char
            elif char == ',' and quote_state == 0:
                result += '<<'
            else:
                result += char
        return result
    def process_if_block(filename, true_block, false_block, whatn):
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file_true:
            temp_true = temp_file_true.name
            temp_file_true.write(true_block)
            processed_true_block = build_start(temp_true, whatn+1)

        with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file_false:
            temp_false = temp_file_false.name
            temp_file_false.write(false_block)
            processed_false_block = build_start(temp_false, whatn+1)

        return processed_true_block + processed_false_block
    def build_start(filename,domu='',whatn=0,self=''):
        while_meet = 0
        newelseif_count = 0
        doom = 0
        global fun_meet
        global allpathin
        __jct__wb_n = whatn
        __jct__wb = """#include<iostream>
    #include <windows.h>
    using namespace std;
    int main(){
    """ 
        with open(filename, 'r', encoding='utf-8') as file:
            total_lines = sum(1 for _ in file)  
            file.seek(0)
            with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file:
                temp = temp_file.name
                if(__jct__wb_n==0):
                    temp_file.write(__jct__wb)
                    __jct__wb_n+=1
                for line_num, line in enumerate(file, start=1):
                    if doom != 0:
                        doom -=1
                        continue
                    

                    if '=' in line:
                        if('==' in line or '!=' in line or '<=' in line or '>=' in line):
                            pass
                        else:
                            parts = line.split('=', 1)
                            if len(parts) == 2:
                                name, expr = parts
                                name = name.strip()
                                if(1 == 2):
                                    continues=0
                                else:
                                    if isinstance(expr, int):
                                        type_name = "int"
                                    elif isinstance(expr, float):
                                        type_name = "double"
                                    elif isinstance(expr, str):
                                        type_name = "string"
                                        line = f'{name} = "{expr}"'
                                        line = line.replace("\n", "")
                                    else:
                                        type_name = "unknown"
                                    if name in doemlist:
                                        pass
                                    else:
                                        temp_file.write(f'{type_name} {line};\n')
                                        doemlist.append(name)
                    if 'prinf' in line:
                        wrtcontent = get_codekey_cout('prinf', line)
                        newcon = replace_commas_with_angle_brackets_cout(wrtcontent)
                        temp_file.write(f'cout << {newcon};\n')
                    if 'system' in line:
                        wrtcontent = get_codekey2('system', line)
                        temp_file.write(f'system({wrtcontent});\n')
                    if 'cinget' in line:
                        parts = line.split('=', 1)
                        if len(parts) == 2:
                            name, expr = parts
                            name = name.strip()
                            wrtcontent = get_codekey2('cinget', expr)
                            temp_file.write(f"cout << {wrtcontent};\n")
                            temp_file.write(f'cin>> {name};\n')
                    if 'sleep' in line:
                        wrtcontent = get_codekey2('sleep', line)
                        temp_file.write(f'Sleep({wrtcontent});\n')
                    if 'while' in line:
                        while_meet+=1
                        num_chars = 5
                        random_chars = [random.choice(string.ascii_lowercase) for _ in range(num_chars)]
                        fivebl = ''.join(random_chars)
                        temp_file.write(f'int {fivebl} = 0;\n')
                        doom_while = searchdef2(filename,'while',2,while_meet-1)[0].strip('}')
                        get_keycontent_while = zddeget2(line)
                        temp_file.write(f'while({fivebl} <{get_keycontent_while})''{\n   ')
                        temp_file.write(fivebl + ' += 1;\n')
                        godit_while = tempifnow2(doom_while)
                        for i in godit_while.split('\n'):
                            temp_file.write('   ' + i + '\n')
                        temp_file.write('}\n')
                        doom = searchdef2(filename,'while',1,while_meet-1)-1
                    if 'if' in line:
                        newelseif_count += 1
                        get_keycontent = zddeget(line)
                        if '{' in get_keycontent and '}' in get_keycontent:
                            get_keycontent = get_keycontent.replace('{', '').replace('}', '')
                        temp_file.write(f'if({get_keycontent}){{\n')
                    # 递归调用 build_start 来处理嵌套的 if 语句
                        doom = searchdef(filename, 'if', 1)[newelseif_count-1]-1
                        doom_content = searchdef(filename, 'if', 2)[newelseif_count-1][0].split('}else{')
                        doom_true = remove_empty_lines(doom_content[0])
                        doom_false = remove_empty_lines(doom_content[1]) if len(doom_content) > 1 else ''
                        temp_file.write(process_if_block(filename, doom_true, doom_false, whatn))
                        temp_file.write('}\n')
                    elif 'else' in line and not 'elseif' in line:
                        temp_file.write('else{\n')
                    # 递归调用 build_start 来处理 else 块中的嵌套 if 语句
                        doom_else = searchdef(filename, 'if', 1)[newelseif_count-1]-1
                        doom_content_else = searchdef(filename, 'if', 2)[newelseif_count-1][1].split('}')[0]
                        temp_file.write(process_if_block(filename, doom_content_else, '', whatn))
                        temp_file.write('}\n')
                    elif 'function' in line:
                        fun_meet+=1
                        get_keycontent = zddeget3(line)
                        get_keycontent2 = searchdef_def(filename,'function',fun_meet-1)
                        doom = int(get_keycontent2[0])
                        temp_file.write(f'def {get_keycontent}():\n')
                        newgetcon = get_keycontent2[1].split('}')[0]
                        newconnow = tempifnow2(newgetcon)
                        doemlist.append(get_keycontent)
                        for i in newconnow.split('\n'):
                            temp_file.write('   ' + i + '\n')
                    elif 'run' in line:
                        getconentt = get_codekey2('run', line)
                        temp_file.write(f'{getconentt}()\n')
                    elif 'fgstr' in line:
                        parts = line.split('=', 1)
                        if len(parts) == 2:
                            name, expr = parts
                            name = name.strip()
                            wrtcontent = get_codekey2('fgstr', expr)
                            index = wrtcontent.rfind(',')
                            indexlast = wrtcontent[index:].replace(',','')
                            temp_file.write(f'{name} = {wrtcontent[:index]}.split({indexlast})\n')
                if(domu == ''):
                    temp_file.write('return 0;\n}')
                    allpathin = temp
                    print(temp)
            

                return temp
    class Win_m03yxkqv:
        def __init__(self):
            self.root = self.__win()
            self.tk_tabs_m03z6fbx = Frame_m03z6fbx(self.root)
        def __win(self):
            root = Tk()
            root.title("Package-Building")
            width = 663
            height = 480
            screenwidth = root.winfo_screenwidth()
            screenheight = root.winfo_screenheight()
            geometry = '%dx%d+%d+%d' % (width, height, (screenwidth - width) / 2, (screenheight - height) / 2)
            root.geometry(geometry)
            root.resizable(width=False, height=False)
            root.wm_attributes("-topmost", True) 
            return root
    class Frame_m03z6fbx:
        def __init__(self,parent):
            self.root = self.__frame(parent)
        def __frame(self,parent):
            frame = Notebook(parent)
            tk_tabs_m03z6fbx_0 = Frame_m03z6fbx_0(frame)
            frame.add(tk_tabs_m03z6fbx_0.root, text="准备")
            tk_tabs_m03z6fbx_1 = Frame_m03z6fbx_1(frame)
            frame.add(tk_tabs_m03z6fbx_1.root, text="打包")
            frame.place(x=0, y=0, width=664, height=480)
            return frame
    def chooseone_filein(self):
        global alldemsapath
        filename = filedialog.askopenfilename(initialdir="/", title="选择要打包的dpc文件", filetypes=(("dpc files","*.dpc"),("all files","*.*")))
        alldemsapath = filename
        if filename:
            self.tk_text_m03za44ia.delete(1.0, tk.END)
            self.tk_text_m03za44ia.insert(tk.INSERT, filename)
    
    class Frame_m03z6fbx_0:
        def __init__(self,parent):
            self.root = self.__frame(parent)
            self.tk_text_m03za44i = self.__tk_text_m03za44i()
            self.tk_text_m03za44ia = self.__tk_text_m03za44ia()
        def __frame(self,parent):
            frame = Frame(parent)
            frame.place(x=0, y=0, width=664, height=480)
            return frame
        def __tk_text_m03za44i(self):
            text = Text(self.root,font=('Times',20),state='normal')
            text.place(x=0, y=0, width=665, height=228)
            text.insert(tk.END, '部分函数暂不适配。打包前请先确定代码无误。\n注意格式,避免打包时被吞代码。\n在下方填上你要打包的dpc文件路径\n或双击选择dpc文件')
            return text
        def __tk_text_m03za44ia(self):
            text = Text(self.root,font=('Times',20))
            text.place(x=0, y=228, width=665, height=228)
            text.bind('<Double-Button-1>', lambda envent:chooseone_filein(self))
            return text
    def fuckshit_new(self,content,trus):
        if(trus):
            self.tk_text_log.delete(1.0, tk.END)
        self.tk_text_log.config(state='normal')
        self.tk_text_log.insert(tk.END,content+"\n")
        self.tk_text_log.config(state='disabled')
    def ifbeforeb(zj1,zj2,self):
        global infobuild
        global alldemsapath
        if(alldemsapath == ''):
            fuckshit_new(self,'请先选择要打包的dpc文件',True)
            return
        if(zj1.get() == '' or zj2.get() == ''):
            self.tk_label_m03zg2l8['text'] = '必填项不能为空'
            fuckshit_new(self,'必填项不能为空',True)
        else:
            infobuild = [zj1.get(), zj2.get()]
            build_start(alldemsapath,'',0,self)
    def chooseone_filedire(self):
        filename = filedialog.askdirectory(initialdir="/", title="选择输出目录")
        if filename:
            self.tk_input_m03ztem5.delete(0, tk.END)
            self.tk_input_m03ztem5.insert(tk.INSERT, filename)
    def package_apps(self):
         #ifbeforeb(self.tk_input_m03zt45g, self.tk_input_m03ztem5,self)
         global alldemsapath
         alldemsapath = os.path.join(BASE_DIR, 'tools', '3.dpc')
         build_start(alldemsapath,'',0,self)
         #package_app(self)
    class Frame_m03z6fbx_1:
        def __init__(self,parent):
            self.root = self.__frame(parent)
            self.tk_button_m03zc9rha = self.__tk_button_m03zc9rha()
            self.tk_text_log = self.__tk_text_log()
            self.tk_label_m03zg2l8 = self.__tk_label_m03zg2l8()
            self.tk_input_m03zt45g = self.__tk_input_m03zt45g()
            self.tk_input_m03ztem5 = self.__tk_input_m03ztem5()
            self.tk_label_m03zu267 = self.__tk_label_m03zu267()
            self.tk_label_m03zu3z3 = self.__tk_label_m03zu3z3()
        def __frame(self,parent):
            frame = Frame(parent)
            frame.place(x=0, y=0, width=664, height=480)
            return frame
        def __tk_button_m03zc9rha(self):
            btn = Button(self.root, text="打包", command=lambda:package_apps(self))
            btn.place(x=0, y=240, width=333, height=220)
            return btn
        def __tk_text_log(self):
            text = Text(self.root,font=('Times',15))
            text.config(state='disabled')
            text.place(x=333, y=240, width=333, height=220)
            return text
        def __tk_label_m03zg2l8(self):
            label = Label(self.root,text="Waiting...")
            label.place(x=0, y=0, width=662, height=73)
            return label
        def __tk_input_m03zt45g(self):
            ipt = Entry(self.root)
            ipt.place(x=100, y=80, width=559, height=50)
            return ipt
        def __tk_input_m03ztem5(self):
            ipt = Entry(self.root)
            ipt.place(x=100, y=170, width=559, height=50)
            ipt.bind('<Double-Button-1>', lambda envent:chooseone_filedire(self))
            return ipt
        def __tk_label_m03zu267(self):
            label = Label(self.root,text="Name")
            label.place(x=20, y=90, width=50, height=24)
            return label
        def __tk_label_m03zu3z3(self):
            label = Label(self.root,text="输出路径")
            label.place(x=20, y=180, width=50, height=24)
            return label
    '''win = Win_m03yxkqv()
    win.root.mainloop()
    '''
    package_apps('2')
yh_jb_to_build()