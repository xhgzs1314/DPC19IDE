#type: ignore
class Tooltip(object):
    def __init__(self, widget):
        self.widget = widget
        self.tip_window = None
        self.tip_text = ""

    def show_tip(self, event, tips):
        self.tip_text = self.tip_window
        if self.tip_window:
            self.tip_window.destroy()
        x = self.widget.winfo_rootx() + 25
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 25

        self.tip_window = tk.Toplevel(self.widget)
        self.tip_window.wm_overrideredirect(True)
        self.tip_window.wm_geometry(f"+{x}+{y}")
        label = tk.Label(self.tip_window, text=tips, justify=tk.LEFT,
                         background="#ffffe0", relief=tk.SOLID, borderwidth=1,
                         font=("tahoma", "14", "normal"))
        label.pack(ipadx=1)

    def bind_tooltip(self, tip_text):
        self.tip_text = tip_text
        self.widget.bind("<Button-1>", lambda event,tips_t=tip_text: self.show_tip(event,tips_t))
        self.widget.bind("<ButtonRelease-1>", lambda event: self.destroy_tip())

    def destroy_tip(self):
        if self.tip_window:
            self.tip_window.destroy()
            self.tip_window = None
class HighlightText(tk.Text):
    def __init__(self, master=None, **kw):
        super().__init__(master, **kw)
        self['wrap'] = 'none'
        self.isoktipss = True
        self.isoktipss_t = ''
        self.listbox = None
        self.bind("<KeyRelease>", self.on_key_release)
        self.bind("<Configure>", self.on_configure)  
        self.configure(spacing1=(0.5, 'pixels'), spacing3=(3.5, 'pixels'))
        self.vbar = tk.Scrollbar(root, command=self.yview) # type: ignore
        self.vbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.vbar.pack_forget()
        self.bind('<MouseWheel>', self.update_linenumbers)
        self['yscrollcommand'] = self.vbar.set
        self.linenumbers = tk.Text(root,width=4,font=('Times',16),bd=0, highlightthickness=0,takefocus=False) # type: ignore
        self.linenumbers.pack(side=tk.LEFT, fill=tk.Y)
        self.linenumbers.configure(spacing1=(0.5, 'pixels'), spacing3=(3.5, 'pixels'))
        self.linenumbers.yview('moveto', 0)
        self.linenumbers.configure(state='normal')
        self.linenumbers.tag_configure("center", justify='center')
        self.linenumbers.bind('<Button-1>', lambda event: 'break')
    def update_linenumbers(self, event=None):
        self.linenumbers.delete('1.0', tk.END)
        first_line = self.index('@0,0')
        last_line = self.index(f'@0,{self.winfo_height()}')
        for line in range(int(first_line.split('.')[0]), int(last_line.split('.')[0])+1):
            self.linenumbers.insert(tk.END, str(line) + '\n','center')
    def on_key_release(self, event=None):
        self.highlight_code()
    def on_configure(self, event=None):
        self.update_linenumbers()
    def simulate_configure(text_widget):
        text_widget.event_generate("<Configure>")
    def highlight_code(self):
        global completions_funcall
        global completions_funcall_func
        global completions_funcall_variable
        for tag in list(self.tag_names()):
            if tag.startswith("hl_"):
                self.tag_remove(tag, '1.0', 'end')
        self.highlight_exegesis()
        self.highlight_importpackage()
        self.highlight_variables()
        self.highlight_functions()
        self.codeingtips()
        justlist = []
        for key, value in completions_funcall.items():
            if '(^z^)' in value['description']:
                if key not in completions_funcall_func:
                    justlist.append(key)
            elif '(^v^)' in value['description']:
                if key not in completions_funcall_variable:
                    justlist.append(key)
        for itod in justlist:
            del completions_funcall[itod]
    def codeingtips(self):
        global completions_funcall
        current_line = self.get("insert linestart", "insert lineend").strip()
        if re.search(r'\b\w+\(.*?\)', current_line):
            self.isoktipss = False
            current_line = current_line.split('(')[1]
            current_line = current_line.split(')')[0]
            if re.search(',', current_line):
                current_line = current_line.split(',')[-1]
            self.isoktipss_t = current_line
        else:
            self.isoktipss = True
        matched_completions = [c for c in completions_funcall if c.startswith(current_line)]
        if not matched_completions:
            if self.listbox:
                self.listbox.destroy()
                self.listbox = None
            return
        if not self.listbox:
            self.listbox = tk.Listbox(self,font=('Consolas', 12),width=70)
            self.listbox.bind('<<ListboxSelect>>', self.on_listbox_select) 
        self.listbox.delete(0, tk.END)
        for completion in matched_completions:
            tooltip = Tooltip(self.listbox)
            tip = f"{completions_funcall[completion]['description']}"
            tooltip.bind_tooltip(tip)
            desc = (completions_funcall[completion]['description'][:20] + '...' 
                    if len(completions_funcall[completion]['description']) > 20 
                    else completions_funcall[completion]['description'])
            self.listbox.insert(tk.END, f"{completion}>" + desc)
        cursor_position = self.index(tk.INSERT)
        bbox = self.bbox(cursor_position)
        if bbox:  
            x, y, width, height = bbox
            if((y+20)>= 319):
                self.listbox.place(x=x, y=190)
            else:
                self.listbox.place(x=x, y=y+20)
    def on_listbox_select(self, event):
        try:
            selection = event.widget.get(event.widget.curselection())
        except IndexError:
            pass
        except AttributeError:
            pass
        except tkinter.TclError as e:
            return
        if selection:
            if(not self.isoktipss):
                if('(^v^)' in selection.split('>')[1]):
                    dtdex = len(self.isoktipss_t)
                    self.delete(f'insert-{dtdex}c', 'insert')
                    self.insert('insert', '{'+selection.split('>')[0]+'}')
                else:
                    self.insert('insert', selection.split('>')[0])
            else:
                self.delete('insert linestart', 'insert lineend')
                self.insert('insert linestart', selection.split('>')[0])
        else:
            pass

    def highlight_importpackage(self):
        pattern = r'<include\s+([^>]+)>'
        lines = self.get("1.0", "end-1c").split('\n')
        for line_num, line in enumerate(lines, start=1):
            if line.startswith('#'):
                continue
            match = re.search(pattern, line)
            if match:
                start_index = f"{line_num}.{match.start()}"
                end_index = f"{line_num}.{match.end()}"
                self.tag_add("hl_include", start_index, end_index)
        self.tag_config("hl_include", foreground="pink")
    def highlight_exegesis(self):
        pattern = r'^#(.*)$'
        lines = self.get("1.0", "end-1c").split('\n')
        for line_num, line in enumerate(lines, start=1):
            match = re.search(pattern, line)
            if match:
                start_index = f"{line_num}.0"
                end_index = f"{line_num}.{len(match.group(1))+1}"  
                self.tag_add("hl_comment", start_index, end_index)
        self.tag_config("hl_comment", foreground="green")
    def highlight_variables(self):
        global completions_funcall
        pattern1 = r'\{([a-zA-Z_]\w*)\}'
        pattern2 = r'([a-zA-Z_]\w*)\s*=\s*.+'
        matches1 = re.finditer(pattern1, self.get("1.0", "end-1c"))
        for match in matches1:
            var_name = match.group(1)
            if len(var_name) > 0:
                start_index = f"1.0+{match.start()}c"
                end_index = f"1.0+{match.end()}c"
                var_tag = f"hl_var_{var_name}"
                self.tag_config(var_tag, foreground="yellow")
                self.tag_add(var_tag, start_index, end_index)
                if var_name not in completions_funcall:
                    completions_funcall[var_name] = {"description":"自定义变量(^v^)"}
        matches2 = re.finditer(pattern2, self.get("1.0", "end-1c"))
        for match in matches2:
            var_name = match.group(1)
            if len(var_name) > 0:
                start_index = f"1.0+{match.start(1)}c"
                end_index = f"1.0+{match.end(1)}c"
                var_tag = f"hl_var_{var_name}"
                self.tag_config(var_tag, foreground="yellow") 
                self.tag_add(var_tag, start_index, end_index)
                if var_name not in completions_funcall:
                    completions_funcall[var_name] = {"description":"自定义变量(^v^)"}
    def highlight_functions(self):
        global completions_funcall
        global completions_funcall_func
        completions_funcall_func = [] #重置
        pattern = r'\b(\w+)\s*\(([^()]*)\)'
        matches = re.finditer(pattern, self.get("1.0", "end-1c"))
        for match in matches:
            func_name = match.group(1)
            args = match.group(2)
            if re.search(',', args):
                func_getname = args.split(',')[0]
            else:
                func_getname = args
            if not self.is_within_quotes(match.start(), match.end()):
                start_index = f"1.0+{match.start(1)}c"
                end_index = f"1.0+{match.end(1)}c"
                func_tag = f"hl_func_{func_name}"
                self.tag_config(func_tag, foreground="red")
                self.tag_add(func_tag, start_index, end_index)
                completions_funcall_func.append(func_getname)
                if func_getname not in completions_funcall:
                    completions_funcall[func_getname] = {"description":"自定义函数(^z^)"}
    def is_within_quotes(self, start_offset, end_offset):
        quotes = ("'", '"')  
        text = self.get("1.0", "end-1c")
        in_quotes = False
        for i, char in enumerate(text):
            if char in quotes:
                if start_offset <= i < end_offset:
                    in_quotes = not in_quotes
        return in_quotes