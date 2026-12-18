#type: ignore

class Environment:
    def __init__(self):
        self.variables = {}
    def set_variable(self, name, value):
        self.variables[name] = self.evaluate_expression(value)
    def get_variable(self, name):
        return self.variables.get(name)
    def evaluate_expression(self, expr):
        try:
            return eval(expr, {}, self.variables)
        except NameError:
            return expr
        except SyntaxError:
            return expr
        except TypeError:
            return eval(str(expr), {}, self.variables)
    def evaluate_expression2(self, expression):
        for key, value in self.variables.items():
            if isinstance(value, str):
                expression = expression.replace('{' + key + '}', f"'{value}'")
            else:
                expression = expression.replace('{' + key + '}', str(value))
        try:
            return eval(expression)
        except Exception as e:
            return False
def is_function_line(line):
    return re.match(r'^\s*\b\w+\s*\(', line)
def parse_arguments(arguments_raw, env):
    arg_pattern = re.compile(r'(?:(\d+\.?\d*)|\"([^"]+)\"|\{([^}]+)\})')
    arguments = []
    for match in arg_pattern.finditer(arguments_raw):
        if match.group(1):  
            arguments.append(float(match.group(1)))
        elif match.group(2):  
            arguments.append(match.group(2))
        elif match.group(3):  
            expr = match.group(3).strip()  
            arguments.append(env.evaluate_expression(expr))
    return arguments
def file_del(*content,env=None):
    file_pathdel = (' '.join(str(arg) for arg in content))
    if os.path.exists(file_pathdel):
        try:
            os.remove(file_pathdel)
            prinfq(f"文件已删除: {file_pathdel}")
        except OSError as e:
            prinfq(f"删除文件时出错: {e}")
    else:
        prinfq(f"文件不存在: {file_pathdel}")
def file_add(*content,env=None):
    file_addpath = (' '.join(str(arg) for arg in content))
    with open(file_addpath, 'w') as file:
        prinfq("文件已创建成功")
def file_write(*content,env=None):
    file_addpath = (' '.join(str(arg) for arg in content))
    file_addpath2,file_addpath3 = file_addpath.split("||")
    with open(file_addpath2, 'w',encoding="utf-8") as file:
        file.write(file_addpath3)
        prinfq("成功写入")
def file_list(*content,env=None):
    directory = (' '.join(str(arg) for arg in content))
    prinfq("该目录下文件（文件夹）：")
    prinfq("--------------------")
    for filename in os.listdir(directory):
        prinfq(filename)
    prinfq("--------------------")
def parse_single_argument(arg, env):
    return arg
def parse_function_call(line, env):
    if not '(' in line or not ')' in line:
        return None, None
    parts = line.split('(', 1)
    if len(parts) != 2:
        return None, None
    function_name, arguments_raw = parts
    function_name = function_name.strip()
    arguments_raw = arguments_raw.strip()[:-1]
    return function_name, arguments_raw
def define_variable(line, env):
    parts = line.split('=')
    if len(parts) != 2:
        return
    name = parts[0].strip()
    value = parts[1].strip()
    env.set_variable(name, value)
function_map = {
        "file_del" : file_del,
        "file_add" : file_add,
        "file_write" : file_write,
        "file_list" : file_list
    }
def execute_statement(line, env, line_num):
    if '=' in line:
        parts = line.split('=', 1)
        if len(parts) == 2:
            name, expr = parts
            name = name.strip()
            env.set_variable(name, env.evaluate_expression(expr))
    elif is_function_line(line):
        function_name, arguments_raw = parse_function_call(line, env)
        arguments = parse_arguments(arguments_raw, env)
        if function_name in function_map:
            func = function_map[function_name]
            func(*arguments, env=env)

def execute_if_statement(condition, env):
    variable_pattern = r'\{(\w+)\}'
    simple_comparison_pattern = r'(\d+|\w+)[ ]?([><=]{2}[ ]?)(\d+|\w+)'
    simple_match = re.match(simple_comparison_pattern, condition)
    if simple_match:
        left, operator, right = simple_match.groups()
        left_value = env.get_variable(left) if left.strip('{}') else int(left) if left.isdigit() else left
        right_value = env.get_variable(right) if right.strip('{}') else int(right) if right.isdigit() else right
        if operator == '==':
            return left_value == right_value
        elif operator == '>':
            return left_value > right_value
        elif operator == '<':
            return left_value < right_value
        elif operator == '>=':
            return left_value >= right_value
        elif operator == '<=':
            return left_value <= right_value
    else:
        try:
            condition_result = env.evaluate_expression2(condition)
            return bool(condition_result)
        except Exception as e:
            return False
def get_codekey(keyword, text, env):
    pattern = rf".*?{re.escape(keyword)}\((.*?)\)"
    match = re.search(pattern, text)
    if match:
        args_raw = match.group(1)
        def replace_variables(arg):
            for var_match in re.finditer(r'\{(\w+)\}', arg):
                var_name = var_match.group(1)
                arg = arg.replace('{' + var_name + '}', str(env.get_variable(var_name)))
            return arg
        args = [replace_variables(arg.strip()) for arg in args_raw.split(',') if arg.strip()]
        return tuple(args[:2]) if len(args) >= 2 else (args[0] if args else None, None)
    else:
        return None, None
def get_codekey2(keyword, text, env):
    pattern = rf".*?{re.escape(keyword)}\(((?:[^()]|//|/|\\)*)\)"
    match = re.search(pattern, text)
    if match:
        args_raw = match.group(1).strip()
        def replace_variable(matchobj):
            var_name = matchobj.group(1).strip()
            return str(env.get_variable(var_name))
        args_processed = re.sub(r'\{(\w+)\}', replace_variable, args_raw)
        if ',' in args_processed:
            return [arg.strip() for arg in args_processed.split(',') if arg.strip()]
        else:
            return [args_processed]
    else:
        return None
def zddeget(contentb):
    pattern = r'if\((.*?)\)'
    match = re.search(pattern, contentb)
    if match:
        value_inside_brackets = match.group(1)
        return value_inside_brackets
def zddeget2(contentb):
    pattern = r'while\((.*?)\)'
    match = re.search(pattern, contentb)
    if match:
        value_inside_brackets = match.group(1)
        return value_inside_brackets
def zddeget3(contentb):
    pattern = r'function\((.*?)\)'
    match = re.search(pattern, contentb)
    if match:
        value_inside_brackets = match.group(1)
        return (value_inside_brackets)
def convert_arg(arg):
    if (arg.startswith('"') and arg.endswith('"')):
        return arg[1:-1]  
    try:
        return int(arg)
    except ValueError:
        pass
    try:
        return float(arg)
    except ValueError:
        pass
    return arg
def get_listkey(keyword, text):
    pattern = rf"{re.escape(keyword)}\(\s*(\[.*?\])\s*\)"
    match = re.search(pattern, text)
    if match:
        list_str = match.group(1)
        try:
            args = eval(list_str)
        except Exception as e:
            prinfq(f"Error evaluating list: {e}")
            return None   
        return args
    else:
        return None
def listjx_wd(text):
    english_chars = re.findall(r'[a-zA-Z]', text)
    english_string = ''.join(english_chars)
    return english_string
def list_tuples(text):
    pattern = r'sql_add\("(\w+)",\s*(\[.*?\])\)'
    match = re.search(pattern, text)
    if match:
        table_name = match.group(1)
        list_str = match.group(2).strip()
        try:
            list_str = list_str.replace("'", '"').strip('[]')
            args = eval(list_str)
            return table_name, args
        except Exception as e:
            prinfq(f"Error evaluating list: {e}")
            return None, None
    else:
        return None, None
def bl_fz(get_keycontent,encrypted_string,env):
    if get_keycontent:
        env.variables[get_keycontent] = encrypted_string
def mail(title,content,name,my_sender,my_pass,my_user):
    ret = True
    try:
        msg = MIMEText(content, 'plain', 'utf-8')  
        msg['From'] = formataddr([name, my_sender])  
        msg['To'] = formataddr(["Mail message", my_user])  
        msg['Subject'] = title 
        server = smtplib.SMTP_SSL("smtp.qq.com", 465)  
        server.login(my_sender, my_pass)  
        server.sendmail(my_sender, [my_user, ], msg.as_string())  
        server.quit()  
    except Exception:  
        ret = False
    if ret:
        prinfq("邮件发送成功")
    else:
        prinfq("邮件发送失败")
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
def cinget(prompt):
    global load_ly
    load_ly +=1
    if load_ly == 2:
        root2 = tk.Tk()
        root2.withdraw()
        user_input = simpledialog.askstring("Cinget输入", prompt,parent=root2)
        if user_input is not None: 
            load_ly = 0
            return user_input
        root2.destroy()
def searchdef(file_path, keyword, wbornum):
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    function_contents = []
    block_nesting = 0
    else_started = False
    current_content = []

    for i, line in enumerate(lines):
        stripped_line = line.strip()

        if stripped_line.startswith(keyword) and '(' in stripped_line and ')' in stripped_line:
            if '{' in stripped_line:
                block_nesting += 1
                current_content = []
                continue

        if block_nesting > 0:
            if stripped_line == '{':
                block_nesting += 1
            elif stripped_line == '}':
                block_nesting -= 1
                if block_nesting == 0 and not else_started:
                    function_contents.append((''.join(current_content).strip(), False))
                    current_content = []
            else:
                current_content.append(line)

        if stripped_line.startswith('else') and block_nesting == 0:
            else_started = True

    results = []
    for content, is_else in function_contents:
        if wbornum == 1:
            results.append(len(content.splitlines()) + 1 if content else 0)
        elif wbornum == 2:
            else_content = content if is_else else ""
            results.append((content, else_content))

    return results if wbornum in (1, 2) else None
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
def temp_while(temp_content):
    global ppz
    with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file:
        temp_file.write(temp_content)
        temp_file.seek(0)
        temp = temp_file.name
        ppz = temp
        return True
def gn_temp_add(write_content):
    with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file_add:
        temp_file_add.write(write_content)
        return temp_file_add.name
def extract_variable_name(line):
    match = re.search(r'(\w+)\s*=\s*(\w+)\(.*?\)', line)
    if match:
        variable_name = match.group(1)
        return variable_name
    return None
def temp_while2(temp_content):
    with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file:
        temp_file.write(temp_content)
        temp_file.seek(0)
        temp = temp_file.name
        return temp
def temp_while3(temp_content): #function-添加临时文件-+子类
    global iflineinpackagetoimport
    global importpackageall
    collegec = ''
    for i in range(len(iflineinpackagetoimport)):
        if(iflineinpackagetoimport[i] == 1):
            collegec += importpackageall[i]
    oldsplco = collegec+temp_content
    with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as temp_file:
        temp_file.write(oldsplco)
        temp_file.seek(0)
        temp = temp_file.name
        return temp
def wd_runcode(run_content,lisup):
    emample_functionfunc_s2(functiond_env[run_content], lisup)
    if run_content in functiond:
        stcode(functiond[run_content],functiond_env[run_content],1)
    else:
        prinfq(run_content+'函数不存在')
def wd_runcode2(run_content,env): #bind事件不带参
    if run_content in functiond:
        stcode(functiond[run_content],env,1)
    else:
        prinfq(run_content+'函数不存在')
def window_button_click(functi_guic,env):
    stcode(functiond[functi_guic],env,1)
def open_fz(blname,code_line,env):
    global ycc_bl
    file_pathbn = temp_while2(code_line)
    stcode(file_pathbn,env,1)
    env.set_variable(blname, ycc_bl)
def zsfxjh_match(linecon):
    comment_pattern = re.compile(r'^[ ]*#|^[ ]*//.*')
    if comment_pattern.match(linecon):
        return True
    else:
        return False
def emample_functionfunc_s(content):
    global functiond_env
    local_env = Environment()
    if(re.search(',', content)):
        parts = content.split(',', 1)
        if len(parts) < 2:
            return
        function_name = parts[0].strip()
        parameters_raw = parts[1].strip()
        parameters = parameters_raw.split(',')
        for param in parameters:
            if '::' in param:
                param = param.split('::')[-1]
            varname = param.replace("{", "").replace("}", "")
            local_env.set_variable(varname, None)
    else:
        function_name = content
        local_env.set_variable(function_name, None)
    functiond_env[function_name] = local_env
    return [function_name,local_env]
def emample_functionfunc_s2(log_env, values):
    if not values:  
        return
    all_variables = log_env.variables
    list_length = len(values)
    for var_name in all_variables:
        new_value = values.pop(0) if values else None
        log_env.variables[var_name] = new_value
