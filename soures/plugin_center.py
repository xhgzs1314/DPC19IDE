#type: ignore
class plugin_market_code:
    def __init__(code):
        pass
    class keyboard:
        def __init__(self):
            pass
        def listen(self,kssj,endinge):
            with Listener(on_press=kssj, on_release=endinge) as listener:
                listener.join()
    class voice:
        def __init__(self):
            pygame.init()
            pygame.mixer.init()
        def load(self,path):
            return pygame.mixer.Sound(path)
        def play(self,yink):
            yink.play()
    class thread:
        def __init__(self):
            pass
        def new(self,func):
            return threading.Thread(target=func)
        def set_daemon (self,main,sts):
            if(sts):
                main.setDaemon(True)
            else:
                main.setDaemon(False)
        def start(self,main):
            main.start()
class plugin_market_s:
    def __init__(self):
        self.root = None

    def create_window(self):
        self.root = tk.Tk()
        self.root.title("Plugin-Market")
        self.root.geometry('649x458')
        self.root.resizable(False, False)
        self.create_main_frame()


    def create_main_frame(self):
        self.main_frame = ttk.Notebook(self.root)
        self.main_frame.place(x=2, y=0, width=647, height=458)

        self.installed_plugins_frame = self.create_frame("已安装")
        self.plugin_market_frame = self.create_frame("插件市场")

        self.main_frame.add(self.installed_plugins_frame, text="已安装")
        self.main_frame.add(self.plugin_market_frame, text="插件市场")

    def create_frame(self, title):
        frame = ttk.Frame(self.main_frame)
        frame.place(x=2, y=0, width=647, height=458)
        label = ttk.Label(frame, text=title, anchor="center")
        label.place(x=0, y=0, width=647, height=56)
        return frame

    def create_scrollbars(self):
        vbar = ttk.Scrollbar(self.root, orient="vertical")
        hbar = ttk.Scrollbar(self.root, orient="horizontal")
        self.v_scrollbar(vbar, self.installed_plugins_frame, 0, 56, 642, 378, 649, 458)
        self.h_scrollbar(hbar, self.installed_plugins_frame, 0, 56, 642, 378, 649, 458)

    def v_scrollbar(self, vbar, widget, x, y, w, h, pw, ph):
        widget.configure(yscrollcommand=vbar.set)
        vbar.config(command=widget.yview)
        vbar.place(relx=(w + x) / pw, rely=y / ph, relheight=h / ph, anchor='ne')

    def h_scrollbar(self, hbar, widget, x, y, w, h, pw, ph):
        widget.configure(xscrollcommand=hbar.set)
        hbar.config(command=widget.xview)
        hbar.place(relx=x / pw, rely=(y + h) / ph, relwidth=w / pw, anchor='sw')

    def scrollbar_autohide(self, vbar, hbar, widget):
        def show():
            if vbar: vbar.lift(widget)
            if hbar: hbar.lift(widget)
        def hide():
            if vbar: vbar.lower(widget)
            if hbar: hbar.lower(widget)
        hide()
        widget.bind("<Enter>", lambda e: show())
        if vbar: vbar.bind("<Enter>", lambda e: show())
        if vbar: vbar.bind("<Leave>", lambda e: hide())
        if hbar: hbar.bind("<Enter>", lambda e: show())
        if hbar: hbar.bind("<Leave>", lambda e: hide())
        widget.bind("<Leave>", lambda e: hide())

    

    def create_treeview(self, parent):
        columns = ("插件ID", "插件名称", "插件描述", "插件作者", "插件状态")
        tree = ttk.Treeview(parent, show="headings", columns=columns)
        for text in columns:
            tree.heading(text, text=text, anchor='center')
            tree.column(text, anchor='center', width=128, stretch=False)
        tree.place(x=0, y=56, width=642, height=378)
        return tree
    def create_right_click_menu(self, tree, parent, plugin_name):
        def on_right_click(event, plugin_name=plugin_name):
            menu = tk.Menu(tree, tearoff=0)
            menu.add_command(label="删除", command=lambda: self.delete_plugin(tree, parent, plugin_name))
            menu.add_command(label="切换负状态", command=lambda: self.change_plugin(tree, parent, plugin_name))
            menu.post(event.x_root, event.y_root)
    
        tree.bind("<Button-3>", lambda event, plugin_name=plugin_name: on_right_click(event, plugin_name))

    def load_installed_plugins(self):
        plugins_dir = "plugin"
        installed_plugins = self.create_treeview(self.installed_plugins_frame)
        for i in installed_plugins.get_children():
            installed_plugins.delete(i)
        for plugin_folder in os.listdir(plugins_dir):
            plugin_path = os.path.join(plugins_dir, plugin_folder)
            if os.path.isdir(plugin_path):
                info_path = os.path.join(plugin_path, 'info.json')
                if os.path.exists(info_path):
                    with open(info_path, 'r', encoding="utf-8") as f:
                        info = json.load(f)
                        parent = installed_plugins.insert('', 'end', values=(info["插件ID"], info["插件名称"], info["插件描述"], info["插件作者"], info["插件状态"]))
                        self.create_right_click_menu(installed_plugins, parent, plugin_folder)
    
    def right_click_event(self, tree, parent, event, menu):
        tree.selection_set(parent)
        menu.post(event.x_root, event.y_root)
    def change_plugin(self, tree, parent, plugin_name):
        plugins_dir = "plugin"
        plugin_path = os.path.join(plugins_dir, plugin_name)
        if os.path.exists(plugin_path):
            info_path = os.path.join(plugin_path, 'info.json')
            if os.path.exists(info_path):
                with open(info_path, 'r', encoding="utf-8") as f:
                    info = json.load(f)
                    if info["插件状态"] == "open":
                        info["插件状态"] = "close"
                    else:
                        info["插件状态"] = "open"
                    with open(info_path, 'w', encoding="utf-8") as f:
                        json.dump(info, f, ensure_ascii=False, indent=4)
                    tree.set(parent, column="插件状态", value=info["插件状态"])
                    messagebox.showinfo("切换插件状态", "插件状态已切换!请重启")
                    pythonss = sys.executable
                    os.execl(pythonss, pythonss, *sys.argv)
    def delete_plugin(self, tree, parent, plugin_name):
        confirm = messagebox.askyesno("删除插件", "确定要删除这个插件吗？")
        if confirm:
            plugins_dir = "plugin"
            plugin_path = os.path.join(plugins_dir, plugin_name)
            shutil.rmtree(plugin_path)
            tree.delete(parent)
            messagebox.showinfo("删除插件", "插件已删除")

    def run(self):
        if self.root:
            pass
        self.create_window()  
        try:
            self.load_installed_plugins()
        except Exception as e:
            print('指定插件文件夹不存在')
        self.root.mainloop()