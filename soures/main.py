#type:ignore
ccinfilep = []
def starcom(filepathdpc,logwri=None):
    global env
    env = Environment()
    stcode(filepathdpc, env, 1)
save_path = ''
def show_about_dialog():
    about_dialog = tk.Toplevel()
    about_dialog.title("About US")
    about_dialog.geometry("300x200")
    title_label = tk.Label(about_dialog, text="因为热爱编程！!", font=("Helvetica", 16))
    title_label.pack(pady=10)
    version_label = tk.Label(about_dialog, text="Version: 1.23")
    version_label.pack()
    copyright_label = tk.Label(about_dialog, text="Copyright © 2024 yh")
    copyright_label.pack()
    close_button = tk.Button(about_dialog, text="Close", command=about_dialog.destroy)
    close_button.pack(pady=10)
def help():
    show_about_dialog()
def coding_all_docx():
    global package_browner_yhs
    package_browner_yhs.new_webpage('Docx(参考文档不保证实时跟随更新进度)','https://note.youdao.com/s/4XLRhPbh')

def update_log():
    log_directory = ''
    def show_file_content(event):
        widget = event.widget
        try:
            index = int(widget.curselection()[0])
        except Exception as e:
            pass
        filename = widget.get(index)
        filename = os.path.join(log_directory, filename)
        with open(filename, 'r') as file:
            content = file.read()
        text_widget.delete('1.0', tk.END)  
        text_widget.insert(tk.END, content)  

    def update_log_list():
        logs = []  
        try:
            for file in os.listdir(log_directory):  
                if file.endswith('.log'): 
                    logs.append(file)
            listbox.delete(0, tk.END)  
            for log in logs:  
                listbox.insert(tk.END, log)
        except Exception as e:
            print('指定资源库不存在')

    about_upda = tk.Toplevel()
    about_upda.title("Update Log")
    listbox = tk.Listbox(about_upda, width=50, height=15)
    listbox.pack(pady=5)
    listbox.bind('<<ListboxSelect>>', show_file_content)  
    current_path = os.getcwd()
    log_directory = current_path+'/log/update/'
    update_log_list()
    text_widget = tk.Text(about_upda, width=80, height=20)
    text_widget.pack(pady=5)
def sj_filenumname(prefix="dev-", suffix=".dpc"):
    unique_id = uuid.uuid4()
    random_str = str(unique_id)
    return f'C:\\dpc-19\\{prefix}{random_str}{suffix}'
def file_new(notebook):
    global tab_contents
    global save_path
    open_path = filedialog.askopenfilename(
        initialdir="/",
        title="打开项目",
        filetypes=(("dpcd项目", "*.dpcd"),)
    )
    save_path = open_path
    if not open_path:
        return
    try:
        num_tabs = notebook.index("end")
        for i in range(num_tabs-1, -1, -1):
            notebook.forget(i)
        with open(open_path, 'r', encoding='utf-8') as json_file:
            project_data = json.load(json_file)  
        tab_contents = {}
        for tab_name, file_path in project_data.items():
            new_tab = ttk.Frame(notebook)
            notebook.add(new_tab, text=tab_name, sticky='nsew')
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                tab_contents[len(tab_contents)] = content  
        if tab_contents:  
            current_tab_id = next(iter(tab_contents))  
            display_current_tab_content(current_tab_id)  
        file_save()
        root.title(open_path)
        text.simulate_configure()
        text.highlight_code()
    except Exception as e:
        messagebox.showinfo("打开失败", f"打开项目时发生错误:\n{e}")
def display_current_tab_content(tab_id):
    if tab_id in tab_contents:
        text.delete('1.0', tk.END)  
        text.insert('1.0', tab_contents[tab_id])
def file_save(sjjsjd=None):
    global save_path
    global ccinfilep
    ccinfilep = []
    if save_path == '':
        save_path = filedialog.asksaveasfilename(defaultextension=".dpcd",
                                              filetypes=(("保存项目", "*.dpcd"),),
                                              initialdir="/", title="保存项目")
    if save_path:
        project_data = {} 
        for tab_id, content in tab_contents.items():
            tab_name = notebook.tab(tab_id, "text")  
            file_path = sj_filenumname()
            if file_path:
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(content)
                project_data[tab_name] = file_path 
                ccinfilep.append(file_path) 
        with open(save_path, 'w', encoding='utf-8') as json_file:
            json.dump(project_data, json_file, ensure_ascii=False, indent=4)
        root.title(save_path)
    
def file_run(xxmdd=None):
    global save_path
    global ccinfilep
    new_info_text.delete('1.0',tk.END)
    for i in ccinfilep:
        starcom(i)
def dellete_all():
    new_info_text.delete('1.0',tk.END)
    prinfq("当前时间："+datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")+'\n')
def callgood():
    webbrowser.open("https://gitee.com/bei-mio/aimgrit")
root = ttk.Window(
        title="Dpc",        
        themename="darkly",     
        size=(1366,900),        
        position=(100,100),     
        minsize=(0,0),         
        maxsize=(1920,1080),    
        resizable=None,         
        alpha=1.0,             
)
root.state('zoomed')
root.title("Dpc Writing Tool-未命名项目")
root.iconbitmap(r'logo.ico')
menubar = tk.Menu(root)
edit_menu = tk.Menu(menubar, tearoff=0)
text_properties = {
    'wrap': 'none',
    'bd': 2,
    'font': ('Times', 16),
    'padx': 5,
    'pady': 5,
    'height':15
}
right_click_menu2 = tk.Menu(root, tearoff=0)
right_click_menu2.add_command(label="复制", command=lambda: text.event_generate('<<Copy>>'))
right_click_menu2.add_command(label="粘贴", command=lambda: text.event_generate('<<Paste>>'))
right_click_menu2.add_command(label="剪切", command=lambda: text.event_generate('<<Cut>>'))
def on_right_click2(event,notebook,menu):
    right_click_menu2.post(event.x_root, event.y_root)
def on_double_click_noall(event):
    pass
def searchkeyword(none=None):
    highlight_tag = "highlight-search"  
    def on_close_search_window_gight(jaa=None):
        text.tag_remove(highlight_tag, '1.0', tk.END)
    def on_button_getcontent():
        search_text = entry.get()
        if search_text:
            on_close_search_window_gight()
            found_lines = []  
            text_content = text.get('1.0', tk.END).split('\n')
            for line_no, line in enumerate(text_content, start=1):
                if search_text in line:
                    found_lines.append(line_no)
                    for match in re.finditer(search_text, line):
                        start_index = f"{line_no}.0+{match.start()}c"
                        end_index = f"{line_no}.0+{match.end()}c"
                        text.tag_add(highlight_tag, start_index, end_index)
                    new_info_text.insert(tk.END, f'搜索结果：被搜索文本在第{line_no}行\n')
            if not found_lines:
                new_info_text.insert(tk.END, '搜索结果：未找到被搜索文本\n')
            else:
                if len(found_lines) == 1:  
                    current_line = found_lines[0]
                    text.tag_config(highlight_tag, background="blue")  
                    text.see(f'{current_line}.0')  
                    text.simulate_configure()
                else:
                    text.tag_config(highlight_tag, background="green") 
    aboson = ttk.Window(
        title="Dpc",        
        themename="darkly",     
        size=(1366,900),        
        position=(100,100),     
        minsize=(0,0),         
        maxsize=(1920,1080),    
        resizable=None,         
        alpha=1.0,             
        )
    aboson.title("查找文本")
    aboson.geometry("300x150+200+200")
    aboson.iconbitmap(r'logo.ico')
    entry = ttk.Entry(aboson)
    entry.pack(pady=10)  
    button = ttk.Button(aboson, text="搜索", command=on_button_getcontent)
    button.pack(pady=10)
    aboson.bind('<Destroy>', on_close_search_window_gight)  
def plugin_docx():
    docplug = tk.Toplevel()
    docplug.title("插件介绍")
    docplug.geometry("300x200")
    title_label = tk.Label(docplug, text="What Plugin is?", font=("Helvetica", 16))
    title_label.pack(pady=10)
    version_label = tk.Label(docplug, text="辅助您更好的Coding!\n插件开发文档内容更新会有延迟", font=("Helvetica", 12))
    version_label.pack()
    copyright_label = tk.Label(docplug, text="Copyright © 2024 熙鹤yh")
    copyright_label.pack()
    close_button = tk.Button(docplug, text="Close", command=docplug.destroy)
    close_button.pack(pady=10)
def plugin_invite_docx():
    global package_browner_yhs
    package_browner_yhs.new_webpage('开发文档(v1)','https://note.youdao.com/s/1fIm0hJ0')
def plugin_center():
    global package_plugin_market
    package_plugin_market.run()
def file_byexe():
    yh_jb_to_build()
text = HighlightText(root, **text_properties)
text.pack(fill=tk.BOTH, expand=True)
edit_menu2 = tk.Menu(menubar, tearoff=0)
edit_menu3 = tk.Menu(menubar, tearoff=0)
edit_menu4 = tk.Menu(menubar, tearoff=0)
plugin_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="项目", menu=edit_menu2)
menubar.add_cascade(label="工具", menu=edit_menu4)
menubar.add_cascade(label="执行", menu=edit_menu3)
menubar.add_cascade(label="辅助", menu=edit_menu)
menubar.add_cascade(label="扩展插件", menu=plugin_menu)
advanced_menu = tk.Menu(edit_menu, tearoff=0)
edit_menu.add_cascade(label="关于",command=help)
edit_menu.add_cascade(label="更新日志",command=update_log)
edit_menu.add_cascade(label="参考文档",command=coding_all_docx)
doof_line = 1
edit_menu3.add_command(label="运行",command=file_run)
edit_menu3.add_command(label="打包",command=file_byexe)
edit_menu2.add_cascade(label="保存",command=file_save)
edit_menu4.add_cascade(label="查找",command=searchkeyword)
plugin_menu.add_cascade(label="介绍",command=plugin_docx)
plugin_menu.add_cascade(label="开发文档",command=plugin_invite_docx)
plugin_menu.add_cascade(label="插件管理",command=plugin_center)
new_info_text = ttk.Text(root, wrap='word',width=66, height=10, relief='solid', borderwidth=1, font=('Times', 15))
new_info_text.pack(side=tk.LEFT, fill=tk.X, padx=5, pady=5)
notebook = ttk.Notebook(root)
right_click_menu = tk.Menu(root, tearoff=0)
right_click_menu.add_command(label="添加选项卡", command=lambda: add_tab(notebook, "新标签页"))
right_click_menu.add_command(label="删除选项卡", command=lambda: delete_tab(notebook.index("current")))
tab1 = ttk.Frame(notebook)
notebook.add(tab1, text='Code 1', sticky='nsew')
text_width = text.winfo_width()
text_height = text.winfo_height()
notebook.bind("<Button-3>", lambda event: on_right_click(event, notebook, right_click_menu))
notebook.pack(fill=tk.BOTH, expand=True)
edit_menu2.add_cascade(label="打开",command=lambda: file_new(notebook))
def add_tab(notebook, tab_text):
    user_input = simpledialog.askstring("此标签页-Name", "这个标签页叫什么好呢？")
    if user_input is not None:
        new_tab = ttk.Frame(notebook)
        tab_id = len(tab_contents)  
        tab_contents[tab_id] = ""
        notebook.add(new_tab, text=user_input, sticky='nsew')
def highlight_code(self):
    for tag in list(self.tag_names()):
        if tag.startswith("hl_"):
            self.tag_remove(tag, '1.0', 'end')
    self.highlight_variables()
    self.highlight_functions()
def delete_tab(tab_id):
    if tab_id != 0:  
        notebook.forget(tab_id)
        if tab_id in tab_contents:
            del tab_contents[tab_id]
def on_tab_changed(event):
    current_tab_id = notebook.index("current")
    text.delete('1.0', tk.END)  
    if current_tab_id in tab_contents:
        text.insert('1.0', tab_contents[current_tab_id])
        text.highlight_code()
        text.on_configure()
def on_right_click(event, notebook, menu):
    menu.post(event.x_root, event.y_root)
def show_completions(jsjsopw):
    new_info_text.delete('1.0', tk.END) 
def text_modified(event):
    current_tab_id = notebook.index("current")
    tab_contents[current_tab_id] = text.get('1.0', tk.END)  
    text.highlight_code()
    text.simulate_configure()
text.bind('<KeyRelease>', text_modified)
new_info_text.bind('<KeyRelease>', show_completions)
notebook.bind("<<NotebookTabChanged>>", on_tab_changed)
root.bind('<Control-s>', file_save)
root.bind('<Control-g>', file_run)
root.bind('<Control-n>', lambda event: file_new(notebook))
root.bind('<Control-h>', searchkeyword)
text.bind("<Button-3>", lambda event: on_right_click2(event, notebook, right_click_menu))
text.bind("<Double-1>", on_double_click_noall)
root.config(menu=menubar)
root.mainloop()