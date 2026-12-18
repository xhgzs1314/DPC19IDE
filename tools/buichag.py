import re
import tempfile
import random
import sys
import string
doemlist = []
infobuild = []
while_meet = 0
alldemsapath = ''
newelseif_count = 0
fun_meet = 0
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
                return f"'{arg}'"
            return arg
        args_list = [add_quotes_if_needed(arg,doemlist) for arg in args_list if arg.strip()]
        args_raw = ','.join(args_list)
        args_raw = re.sub(r',+', ',', args_raw).strip(',')
        return args_raw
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
    file1 = build_start(temp2,1)
    file2 = build_start(temp3,1)
    with open(file1, 'r', encoding='utf-8') as file_one:
        temp2content = file_one.read()
    with open(file2, 'r', encoding='utf-8') as file_two:
        temp3content = file_two.read()
    return [temp2content, temp3content]
def tempifnow2(doom_true):
    with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file2:
        temp2 = temp_file2.name
        temp_file2.write(doom_true)
    file1 = build_start(temp2,1)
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
def build_start(filename,domu=''):
    global while_meet
    global newelseif_count
    doom = 0
    global fun_meet
    global allpathin
    with open(filename, 'r', encoding='utf-8') as file:
        total_lines = sum(1 for _ in file)  
        file.seek(0)
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file:
            temp = temp_file.name
            for line_num, line in enumerate(file, start=1):
                if doom != 0:
                    doom -=1
                    continue
                if '=' in line:
                    parts = line.split('=', 1)
                    if len(parts) == 2:
                        name, expr = parts
                        name = name.strip()
                        if('(' in expr and ')' in expr):
                            continues=0
                        else:
                            temp_file.write(f'{line}')
                            doemlist.append(name)
                if 'prinf' in line:
                    wrtcontent = get_codekey2('prinf', line)
                    temp_file.write(f'print({wrtcontent})\n')
                elif 'cinget' in line:
                    parts = line.split('=', 1)
                    if len(parts) == 2:
                        name, expr = parts
                        name = name.strip()
                        wrtcontent = get_codekey2('cinget', expr)
                        temp_file.write(f'{name} = input({wrtcontent})\n')
                elif 'sleep' in line:
                    if ('import time' not in temp_file.read()):
                        temp_file.seek(0)
                        original_content = temp_file.read()
                        new_content = 'import time\n' + original_content
                        temp_file.seek(0)
                        temp_file.write(new_content)
                        temp_file.truncate()  
                    wrtcontent = get_codekey2('sleep', line)
                    temp_file.write(f'time.sleep({wrtcontent})\n')
                elif 'while' in line:
                    while_meet+=1
                    num_chars = 5
                    random_chars = [random.choice(string.ascii_lowercase) for _ in range(num_chars)]
                    fivebl = ''.join(random_chars)
                    temp_file.write(f'{fivebl} = 0\n')
                    doom_while = searchdef2(filename,'while',2,while_meet-1)[0].strip('}')
                    get_keycontent_while = zddeget2(line)
                    temp_file.write(f'while({fivebl} <{get_keycontent_while})''{\n   ')
                    temp_file.write(fivebl + ' += 1\n')
                    godit_while = tempifnow2(doom_while)
                    for i in godit_while.split('\n'):
                        temp_file.write('   ' + i + '\n')
                    temp_file.write('}\n')
                    doom = searchdef2(filename,'while',1,while_meet-1)
                elif 'if' in line:
                    newelseif_count +=1
                    doomn = searchdef(filename,'if',2)
                    doom2 = searchdef(filename,'if',1)
                    doom = doom2[newelseif_count-1]
                    doonmnew = doomn[newelseif_count-1][0].split('}else{')
                    doom_true = remove_empty_lines(doonmnew[0])
                    try:
                        doom_false = remove_empty_lines(doonmnew[1])
                    except IndexError:
                        doom_false = ''
                    get_keycontent = zddeget(line)
                    temp_file.write(f'if({get_keycontent}):\n')
                    godit = tempifnow(doom_true, doom_false)
                    goditonen = len(remove_empty_lines(godit[0]).split('\n'))
                    goditonen2 = len(remove_empty_lines(godit[1]).split('\n'))
                    goditnock = 0
                    for i in godit[0].split('\n'):
                        if(goditnock+1 == goditonen):
                            temp_file.write('   ' + i )
                        else:
                            temp_file.write('   ' + i + '\n')
                        goditnock+=1
                    goditnock = 0
                    if(doom_false != ''):
                        temp_file.write('else:\n')
                        for i in godit[1].split('\n'):
                            if(goditnock+1 == goditonen2):
                                temp_file.write('   ' + i )
                            else:
                                temp_file.write('   ' + i + '\n')
                            goditnock+=1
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
                print(temp)
            return temp
if __name__ == "__main__":
    sample_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '1.dpc')
    build_start(sample_path, '')