#type: ignore

def stcode(content, env, line_num):
    global_vars = env.variables
    global execute_block
    global doom
    global ppz
    global ycc_bl
    global jyenter
    global frbl
    global fun_meet
    global while_meet_down
    global wx
    global functiond_env
    global function_meet
    global zjcounas_list
    global wdplugind_menu
    global button_bcmbc
    global newelseif_count
    global iflineinpackagetoimport
    while_meet = 0
    fun_meet = 0
    
    def globals_get(name):
        return global_vars.get(name)
    def globals_set(name, value):
        global_vars[name] = value
    globals().update({
        'get_variable': globals_get,
        'set_variable': globals_set
    })
    with open(content, 'r',encoding="utf-8") as file:
        filepathdpc2 = content
        line_num = 1
        for line_num, line in enumerate(file, start=line_num):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if ('<include ispc-y>' in line):
                iflineinpackagetoimport[0] = 1
            if ('<include ispc-y>' not in line):
                if(iflineinpackagetoimport[0] == 0):
                    prinfq('未引入标准库<include ispc-y>')
                    break
            if('<include coryp-file>' in line):
                iflineinpackagetoimport[1] = 1
            if('net-mail' in line):
                iflineinpackagetoimport[2] = 1
            if('database' in line):
                iflineinpackagetoimport[3] = 1
            if('gui-wd' in line):
                iflineinpackagetoimport[4] = 1
            if 'if' in line:
                newelseif_count = 0
                doomn = searchdef(filepathdpc2, 'if', 2)
                doonmnew = doomn[newelseif_count][0].split('}else{')
                doom_true = remove_empty_lines(doonmnew[0])
                doom_false = remove_empty_lines(doonmnew[1]) if len(doonmnew) > 1 else ''
                get_keycontent = zddeget(line)
                condition_result = execute_if_statement(get_keycontent, env)
                if condition_result:
                    if temp_while(doom_true):
                        stcode(ppz, env, 1)
                else:
                    if doom_false:
                        if temp_while(doom_false):
                            stcode(ppz, env, 1)
                newelseif_count += 1
                doom = searchdef(filepathdpc2, 'if', 1)[newelseif_count-1]
            if 'while' in line:
                while_meet+=1
                function_meet = 1
                doom_while = searchdef2(filepathdpc2,'while',2,while_meet-1)
                function_meet = 0
                get_keycontent_while = zddeget2(line)
                if temp_while(doom_while[0]):
                    for i_bmx in range(int(get_keycontent_while)-1):
                        stcode(ppz,env,1)
                    doom = int(get_keycontent_while)
            if 'cinget' in line:
                get_keycontent = get_codekey('cinget', line,env)
                ycc_bl = cinget(get_keycontent[0])
            if 'function' in line:
                fun_meet+=1
                get_keycontent = emample_functionfunc_s(zddeget3(line))
                funcname = get_keycontent[0]
                function_meet = 1
                get_keycontent2 = searchdef_def(filepathdpc2,'function',fun_meet-1)
                doom = int(get_keycontent2[0])
                temp_build = temp_while3(get_keycontent2[1])
                functiond[funcname] = temp_build
            if 'run' in line:
                aviable = get_codekey2('run',line,env)
                run_content = aviable[0]
                paramall = aviable[1:]
                emample_functionfunc_s2(functiond_env[run_content], paramall)
                if run_content in functiond:
                    stcode(functiond[run_content],functiond_env[run_content],1)
            if doom == 0:
                function_meet = 0
                if zsfxjh_match(line):
                    continue
                if 'prinf' in line:
                    get_keycontent = get_codekey2('prinf', line,env)
                    getallkey = ''.join(get_keycontent)
                    prinfq(getallkey)
                if '=' in line:
                    parts = line.split('=', 1)
                    if len(parts) == 2:
                        name, expr = parts
                        name = name.strip()
                        if '(' in expr:
                            open_fz(name,expr,env)
                        else:
                            env.set_variable(name, expr)
                elif 'fgstr' in line:
                    get_keycontent = get_codekey2('fgstr', line,env)
                    fgstr2 = get_keycontent[0].split(get_keycontent[1])
                    prinfq(fgstr2)
                elif 'smtp_send' in line:
                    if(iflineinpackagetoimport[2] == 0):
                        prinfq('未引入邮件库<include net-mail>')
                        break
                    get_m23 = get_codekey2('smtp_send', line,env)
                    mail(get_m23[0], get_m23[1], get_m23[2], get_m23[3], get_m23[4], get_m23[5])
                elif 'list_high' in line:
                    get_keycontent = get_listkey('list_high', line)
                    get_keycontent.sort()
                    prinfq(get_keycontent)
                elif 'web_open' in line:
                    get_keycontent = get_codekey('web_open',line,env)
                    link_tursk = get_keycontent[0].replace('\\', '/')
                    webbrowser.open(link_tursk)
                elif 'list_low' in line:
                    get_keycontent = get_listkey('list_low', line)
                    get_keycontent.sort(reverse=True)
                    prinfq(get_keycontent)
                elif 'max' in line:
                    get_keycontent = get_listkey('max', line)
                    maxcxki2 = sum(get_keycontent)
                    prinfq(maxcxki2)
                elif 'list_rept' in line:
                    get_keycontent = get_listkey('list_rept', line)
                    newlist = list(set(get_keycontent))
                    ycc_bl = newlist
                #-------------------------------------------
                elif 'md5' in line:
                    get_keycontent = get_codekey2("md5", line,env)[0]
                    md5_obj = hashlib.md5()
                    md5_obj.update(get_keycontent.encode('utf-8'))
                    ycc_bl = md5_obj.hexdigest()
                elif 'time()' in line:
                    prinfq(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
                elif 'web_getwy' in line:
                    get_keycontent = get_codekey2('web_getwy', line,env)
                    dofile, dourl = get_keycontent
                    corrected_url = dofile
                    response = requests.get(corrected_url, headers={
                        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
                    })
                    if response.status_code == 200:
                        pattern = r'\"note_title\":\"(-?[\d\|]+)\"'
                        matches = re.search(pattern, response.text)
                        if matches:
                            note_title = matches.group(1)
                        else:
                            prinfq("请求异常")
                    else:
                        prinfq("请求失败，状态码：", response.status_code)
                    ycc_bl = note_title
                elif 'web_get' in line:
                    get_keycontent = get_codekey2('web_get',line,env)
                    corrected_url = get_keycontent[0]
                    response = requests.get(corrected_url, headers={
                        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
                    })
                    ycc_bl = response.text
                elif 'web_speed' in line:
                    get_keycontent = get_codekey2('web_speed',line,env)
                    url = get_keycontent[0]
                    startTime = time.time()
                    response = requests.get(url)
                    endTime = time.time()
                    time_taken = endTime - startTime
                    ztime_taken = format(time_taken,".3f")
                    ycc_bl = ztime_taken
                elif 'web_fetch' in line:
                    get_keycontent = get_codekey2('web_fetch',line,env)
                    url = get_keycontent[0]
                    if(get_keycontent[1] == 'get'):
                        response = requests.get(url)
                        if response.status_code == 200:
                            ycc_bl = str(response.json())
                        else:
                            prinfq('请求失败，状态码：'+str( response.status_code))
                elif 'web_json_get' in line:
                    json_getcontent = get_codekey2('web_json_get',line,env)
                    loadjsonb = globals_get(json_getcontent[0])
                    if(json_getcontent[2]):
                        jxzdata = loadjsonb[f'{json_getcontent[1]}'][f'{json_getcontent[2]}']
                    else:
                        jxzdata = loadjsonb[f'{json_getcontent[1]}']
                    ycc_bl = jxzdata
                elif 'download' in line:
                    get_keycontent = get_codekey2('download', line,env)
                    dofile, dourl = get_keycontent
                    corrected_url = dourl
                    try:
                        urllib.request.urlretrieve(corrected_url, dofile)
                        prinfq(f"文件已成功下载为 {dofile}")
                    except Exception as e:
                        prinfq(f"下载文件时出错: {e}")
                elif 'get_sjs' in line:
                    get_keycontent = get_codekey2('get_sjs',line,env)
                    a_sj = 1664525
                    c_sj = 1013904223
                    m_sj = 2**32
                    seed = random.randint(40,90)
                    seed = (a_sj * seed + c_sj) % m_sj
                    range_size = int(get_keycontent[1]) - int(get_keycontent[0]) + 1
                    random_value = seed % range_size
                    prinfq(int(get_keycontent[0]) + random_value)
                elif 'find' in line:
                    get_keycontent = get_codekey2('find',line,env)
                    returns = get_keycontent[0].find(get_keycontent[1])
                    bl_fz(get_keycontent[2], returns, env)
                elif 'get_num' in line:
                    get_keycontent = get_codekey2('get_num',line,env)
                    returns = len(get_keycontent[0])
                    bl_fz(get_keycontent[1], returns, env)
                elif 'get_see' in line:
                    get_keycontent = get_codekey2('get_see',line,env)
                    returns = get_keycontent[0].replace(get_keycontent[1],get_keycontent[2])
                    bl_fz(get_keycontent[3], returns, env)
                elif 'get_full' in line:
                    num_ff = 0
                    get_keycontent_d,get_keycontent_c,get_keycontent_f = get_codekey2('get_full',line,env)
                    for numf in get_keycontent_d:
                        if numf == get_keycontent_c:
                            num_ff +=1
                    bl_fz(get_keycontent_f, num_ff, env)
                elif 'file_size' in line:
                    get_keycontent = get_codekey2('file_size',line,env)
                    returns = os.path.getsize(get_keycontent[0])
                    bl_fz(get_keycontent[1], returns, env)
                elif 'sleep' in line:
                    get_keycontent = get_codekey2('sleep',line,env)
                    time.sleep(int(get_keycontent[0]))
                elif 'file_encrypt' in line:
                    if(iflineinpackagetoimport[1] == 0):
                        prinfq("请先引入coryp-file库")
                        return
                    filepath_get = get_codekey2('file_encrypt',line,env)
                    filepath_get = filepath_get[0]
                    package_file.file_encrypt_v1(filepath_get)
                elif 'file_destroy' in line:
                    if(iflineinpackagetoimport[1] == 0):
                        prinfq("请先引入coryp-file库")
                        return
                    filepath_get = get_codekey2('file_destroy',line,env)
                    filepath_get = filepath_get[0]
                    package_file.file_decrypt_v1(filepath_get)
                elif 'file_v2destroy' in line:
                    if(iflineinpackagetoimport[1] == 0):
                        prinfq("请先引入coryp-file库")
                        return
                    filepath_get = get_codekey2('file_v2destroy',line,env)
                    decrypt_file(filepath_get[0], filepath_get[1], filepath_get[2],filepath_get[3])
                    prinfq("解密成功")
                elif 'file_v2encrypt' in line:
                    if(iflineinpackagetoimport[1] == 0):
                        prinfq("请先引入coryp-file库")
                        return
                    filepath_get = get_codekey2('file_v2encrypt',line,env)
                    encrypt_file(filepath_get[0], filepath_get[1], filepath_get[2],filepath_get[3])
                    prinfq("加密成功")
                elif 'sql_connect' in line:
                    if(iflineinpackagetoimport[3] == 0):
                        prinfq('未引入database库<include database>')
                        break
                    get_cn2 = get_codekey2("sql_connect", line,env)
                    get_cn = [convert_arg(arg) for arg in get_cn2]
                    try:
                        connection = pymysql.connect(host=get_cn[0],
                        user=get_cn[1],
                        password=get_cn[2],
                        database=get_cn[3],
                        port=get_cn[4],
                        cursorclass=pymysql.cursors.DictCursor)
                        prinfq("数据库连接成功！")
                        cursor = connection.cursor()
                    except pymysql.MySQLError as e:
                        prinfq("数据库连接失败：", e)
                elif 'sql_select' in line:
                    if(iflineinpackagetoimport[3] == 0):
                        prinfq('未引入database库<include database>')
                        break
                    get_cn2 = get_codekey2("sql_select", line,env)
                    get_cn = [convert_arg(arg) for arg in get_cn2]
                    field_name = get_cn[1]
                    table_name = get_cn[0]
                    search_value = str(get_cn[2])
                    sql_query = f"SELECT {field_name} FROM {table_name} WHERE {field_name} = %s LIMIT 1"
                    try:
                        with connection.cursor() as cursor:
                            cursor.execute(sql_query, (search_value,))
                            result = cursor.fetchone()
                            if result:
                                prinfq(True, result)
                            else:
                                prinfq(False)
                    except pymysql.MySQLError as e:
                        prinfq("数据库查询失败：", e)
                elif 'sql_delin' in line:
                    if(iflineinpackagetoimport[3] == 0):
                        prinfq('未引入database库<include database>')
                        break
                    try:
                        with connection.cursor() as cursor:
                            cursor.execute("SHOW FULL PROCESSLIST")
                            process_list = cursor.fetchall()
                            for conn in process_list:
                                thread_id = conn['Id']
                                if thread_id != connection.thread_id:
                                    cursor.execute(f"KILL {thread_id}")
                        prinfq("所有活动连接已被关闭。")
                    except pymysql.MySQLError as e:
                        prinfq("数据库操作失败：", e)
                    finally:
                        if connection:
                            connection.close()
                            prinfq("数据库连接已关闭。")
                elif 'sql_delall' in line:
                    if(iflineinpackagetoimport[3] == 0):
                        prinfq('未引入database库<include database>')
                        break
                    sql = "SHOW TABLES"
                    cursor.execute(sql)
                    tables = cursor.fetchall()
                    if tables:
                        for table in tables:
                            tableName = table[0]
                            delete_table_sql = f"DROP TABLE IF EXISTS {tableName}"
                            try:
                                cursor.execute(delete_table_sql)
                                connection.commit()
                                prinfq(f"表 {tableName} 删除成功")
                            except pymysql.Error as e:
                                prinfq(f"删除表 {tableName} 失败: {e}")
                    else:
                        prinfq("数据库一个毛线表都没有")
                elif 'sql_tadd' in line:
                    if(iflineinpackagetoimport[3] == 0):
                        prinfq('未引入database库<include database>')
                        break
                    get_cn2 = get_codekey2("sql_tadd", line,env)
                    args = [convert_arg(arg) for arg in get_cn2]
                    table_name = args[0]
                    sql = f"CREATE TABLE {table_name} (id INT)"
                    try:
                        cursor.execute(sql)
                        prinfq(f"表 {table_name} 创建成功。")
                    except pymysql.MySQLError as e:
                        prinfq(f"创建表失败: {e}")
                elif 'sql_tdel' in line:  
                    if(iflineinpackagetoimport[3] == 0):
                        prinfq('未引入database库<include database>')
                        break
                    get_cn2 = get_codekey2("sql_tdel", line,env)
                    args = [convert_arg(arg) for arg in get_cn2]
                    table_name = args[0]
                    sql = f"DROP TABLE IF EXISTS {table_name}"
                    try:
                        cursor.execute(sql)
                        prinfq(f"表 {table_name} 删除成功")
                    except pymysql.MySQLError as e:
                        prinfq(f"删除表失败: {e}")
                elif 'sql_add' in line:  
                    if(iflineinpackagetoimport[3] == 0):
                        prinfq('未引入database库<include database>')
                        break
                    table_name, data_tuples = list_tuples(line)
                    column_names = [column for column, value in data_tuples]
                    values = [value for column, value in data_tuples]
                    columns_str = ', '.join(column_names)
                    placeholders = ', '.join(['%s'] * len(column_names))
                    sql = f"INSERT INTO {table_name} ({columns_str}) VALUES ({placeholders})"
                    try:
                        with connection.cursor() as cursor:
                            cursor.executemany(sql, [values])
                            connection.commit()
                            prinfq("数据添加成功。")
                    except pymysql.MySQLError as e:
                        prinfq(f"添加数据失败: {e}")
                        connection.rollback()
                elif 'sql_update' in line:  
                    if(iflineinpackagetoimport[3] == 0):
                        prinfq('未引入database库<include database>')
                        break
                    your_table = get_codekey2("sql_update", line,env)
                    args = [convert_arg(arg) for arg in your_table]
                    your_table, your_column, kill_del, gxcontnr = args
                    try:
                        with connection.cursor() as cursor:
                            sql = f"UPDATE `{your_table}` SET `{your_column}` = %s WHERE `{your_column}` = %s"
                            cursor.execute(sql, (gxcontnr, kill_del))
                            connection.commit()
                            prinfq("数据更新成功")
                    except pymysql.MySQLError as e:
                        prinfq(f"数据更新失败{e}")
                        connection.rollback()
                    finally:
                        connection.close()
                elif 'sql_del' in line:  
                    if(iflineinpackagetoimport[3] == 0):
                        prinfq('未引入database库<include database>')
                        break
                    your_table, your_column, kill_del = get_codekey2("sql_del", line,env)
                    try:
                        with connection.cursor() as cursor:
                            sql = f"DELETE FROM `{your_table}` WHERE `{your_column}` = %s"
                            cursor.execute(sql, (kill_del,))
                            connection.commit()
                            prinfq("数据删除成功")
                    except pymysql.MySQLError as e:
                        prinfq(f"数据删除失败{e}")
                        connection.rollback()
                    finally:
                        connection.close()
                elif 'temp_add' in line:
                     content_am = get_codekey('temp_add',line,env)
                     filepathls = gn_temp_add(content_am)
                     ycc_bl = filepathls
                #-------------------GUI---------------------
                elif 'wd_go()' in line:
                    if(iflineinpackagetoimport[4] == 0):
                        prinfq('未引入GUI库<include gui-wd>')
                        break
                    wx = package_gui.wd_go()
                elif 'wd_loop()' in line:
                    if(iflineinpackagetoimport[4] == 0):
                        prinfq('未引入GUI库<include gui-wd>')
                        break
                    package_gui.wd_mainloop(wx)
                elif 'wd_atbt' in line:
                    if(iflineinpackagetoimport[4] == 0):
                        prinfq('未引入GUI库<include gui-wd>')
                        break
                    wd_atbt_win = get_codekey2('wd_atbt',line,env)
                    package_gui.wd_atbt(wx,wd_atbt_win)
                elif 'wd_place' in line:
                    if(iflineinpackagetoimport[4] == 0):
                        prinfq('未引入GUI库<include gui-wd>')
                        break
                    zjcounas = get_codekey2('wd_place',line,env)
                    package_gui.wd_place(zjcounas,env)
                elif 'wd_messagebox' in line:
                    if(iflineinpackagetoimport[4] == 0):
                        prinfq('未引入GUI库<include gui-wd>')
                        break
                    messacounas = get_codekey2('wd_messagebox',line,env)
                    package_gui.wd_messagebox(messacounas)
                elif 'wd_lost' in line:
                    if(iflineinpackagetoimport[4] == 0):
                        prinfq('未引入GUI库<include gui-wd>')
                        break
                    lostcounas = get_codekey('wd_lost',line,env)[0]
                    package_gui.wd_lost(lostcounas)
                elif 'wd_gets' in line:
                    if(iflineinpackagetoimport[4] == 0):
                        prinfq('未引入GUI库<include gui-wd>')
                        break
                    gets_counas = get_codekey('wd_gets',line,env)[0]
                    package_gui.wd_gets(gets_counas)
                elif 'wd_destory()' in line:
                    if(iflineinpackagetoimport[4] == 0):
                        prinfq('未引入GUI库<include gui-wd>')
                        break
                    package_gui.wd_destory(wx)
                elif 'wd_menu' in line:
                    if(iflineinpackagetoimport[4] == 0):
                        prinfq('未引入GUI库<include gui-wd>')
                        break
                    wd_menu_counas = get_codekey2('wd_menu',line,env)
                    package_gui.wd_menu(wd_menu_counas,env)
                elif 'wd_bind' in line:
                    if(iflineinpackagetoimport[4] == 0):
                        prinfq('未引入GUI库<include gui-wd>')
                        break
                    wd_bind_counas = get_codekey2('wd_bind',line,env)
                    package_gui.wd_bind(wd_bind_counas,env)
                #------------------------------------------------------
                elif('kz_gethandle') in line:
                    get_keycontent = get_codekey2('kz_gethandle',line,env)
                    getwindowtitle = get_keycontent[0]
                    refuhandle = yhdll.get_handle_title(getwindowtitle)
                    ycc_bl = refuhandle
                elif('kz_getpid') in line:
                    get_keycontent = get_codekey2('kz_getpid',line,env) 
                    getwindowtitle = get_keycontent[0]
                    refupid = yhdll.get_GetProcessIdFromName(getwindowtitle)
                    ycc_bl = refupid
                elif('kz_del') in line:
                    get_keycontent = get_codekey2('kz_del',line,env)
                    getwindowtitle = get_keycontent[0]
                    yhdll.kill_process(getwindowtitle)
                #------------------------------------------------#
                elif is_function_line(line):
                    function_name, arguments_raw = parse_function_call(line, env)
                    arguments = parse_arguments(arguments_raw, env)
                    func = function_map.get(function_name)
                    if func is None:
                        continue
                    func(*arguments, env=env)
            else:
                doom -= 1
                continue