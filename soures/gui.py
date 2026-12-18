#type: ignore
class wd_zjkz():
    global zjcounas_list
    global wx
    global button_bcmbc
    def get_zj(zjcounas_second,zjcounas,env):
        button_bcmbc = 0
        if zjcounas_second[0] == 'label':
            wdplugind = tk.Label(wx, text=zjcounas[1])
        elif zjcounas_second[0] == 'entry':
            wdplugind = tk.Entry(wx)
        elif zjcounas_second[0] == 'text':
            wdplugind = tk.Text(wx)
            if(zjcounas[1] != ''):
                wdplugind.insert(tk.END, zjcounas[1])
        elif zjcounas_second[0] == 'button':
            if(':>' in zjcounas[1]):
                doc1 = (zjcounas[1]).split(':>')[0]
                doc2 = (zjcounas[1].split(':>')[1]).split('::')
            else:
                doc1 = zjcounas[1]
                doc2 = ['']
            wdplugind = tk.Button(wx, text=zjcounas[2], command=lambda envl=doc2,env=env,func_name=doc1: wd_runcode(func_name, envl))
            button_bcmbc = 1   
        if button_bcmbc == 1:
            wdplugind.place(x=eval(zjcounas[3]), y=eval(zjcounas[4]), width=eval(zjcounas[5]), height=eval(zjcounas[6]))
            button_bcmbc = 0
        else:
            wdplugind.place(x=eval(zjcounas[2]), y=eval(zjcounas[3]), width=eval(zjcounas[4]), height=eval(zjcounas[5]))
        zjcounas_list.append([zjcounas_second[1],wdplugind])
class package_gui_i:
    def __init__(self):
        pass
    def wd_go(self):
        wx = tk.Tk()
        wdplugind_menu = tk.Menu(wx)
        wx.config(menu = wdplugind_menu)  
        return wx
    def wd_mainloop(self, wx):
        wx.mainloop()
    def wd_atbt(self,wx,wd_atbt_win):
        if wd_atbt_win:
            if wd_atbt_win[0] != '':
                wx.title(wd_atbt_win[0])
            else:
                wx.title("这是一个新窗口")
            if wd_atbt_win[1] != '':
                geometrya,geometryb = map(int,wd_atbt_win[1].split("x"))
                wx.geometry(f"{geometrya}x{geometryb}")
            else:
                wx.geometry("400x400")
            if wd_atbt_win[2] != '':
                wx.iconbitmap(wd_atbt_win[2])
            else:
                wx.title("这是一个测试窗口")
                wx.geometry("400x400")
    def wd_place(self,zjcounas,env):
        zjcounas_second = zjcounas[0].split('-')
        wd_zjkz.get_zj(zjcounas_second,zjcounas,env)
    def wd_messagebox(self,messacounas):
        messagebox.showinfo(messacounas[0],messacounas[1])
    def wd_lost(self,lostcounas):
        global zjcounas_list
        for i in zjcounas_list:
            for im in i:
                if im == lostcounas:
                    i[1].place_forget()
    def wd_gets(self,gets_counas):
        global zjcounas_list
        global ycc_bl
        for i in zjcounas_list:
            for im in i:
                if im == gets_counas:
                    try:
                        gets_counas2 = i[1].get()
                    except:
                        gets_counas2 = i[1].get('1.0', 'end-1c')
                    ycc_bl =  f"'{gets_counas2}'"
    def wd_destory(self,wx):
        wx.destroy()
    def wd_menu(self,wd_menu_counas,env):
        global wdplugind_menu
        menu1now = tk.Menu(wdplugind_menu, tearoff=False)
        for i in wd_menu_counas[1:]:
            labal1 = i.replace('[','')
            index_in_original = wd_menu_counas.index(i) + 1
            if index_in_original < len(wd_menu_counas):
                labal3 = wd_menu_counas[index_in_original]
            labal2 = listjx_wd(labal3).strip()
            if((wd_menu_counas.index(i)+1) %2 != 0):
                continue
            menu1now.add_command(label=labal1, command=lambda env=env, func_name=labal2: wd_runcode(func_name, env))
            wdplugind_menu.add_cascade(label=wd_menu_counas[0], menu=menu1now)
    def wd_bind(self,wd_bind_counas,env):
        global zjcounas_list
        gets_cou_bind = None
        if(wd_bind_counas[0] == 'enter'):
            gets_counas = wd_bind_counas[2]
            for i in zjcounas_list:
                for im in i:
                    if im == gets_counas:
                        gets_cou_bind = i[1]
                        break
            if gets_cou_bind is None: 
                prinfq("未找到绑定的控件，无法绑定事件")
                return
            gets_cou_bind.bind('<KeyRelease>', lambda event, env=env, func_name=wd_bind_counas[1]: wd_runcode2(func_name, env))
        else:
            if(not wd_bind_counas[3]):
                if(wd_bind_counas[0] == 'ctrl'):
                    wx.bind(f'<Control-{wd_bind_counas[1]}>', lambda event, env=env, func_name=wd_bind_counas[2]: wd_runcode2(func_name, env))
                elif(wd_bind_counas[0] == 'shift'):
                    wx.bind(f'<Shift-{wd_bind_counas[1]}>', lambda event, env=env, func_name=wd_bind_counas[2]: wd_runcode2(func_name, env))
            else:
                gets_counas = wd_bind_counas[3]
                for i in zjcounas_list:
                    for im in i:
                        if im == gets_counas:
                            gets_cou_bind = i[1]
                if(wd_bind_counas[0] == 'ctrl'):
                    gets_cou_bind.bind(f'<Control-{wd_bind_counas[1]}>', lambda event, env=env, func_name=wd_bind_counas[2]: wd_runcode2(func_name, env))
                elif(wd_bind_counas[0] == 'shift'):
                    gets_cou_bind.bind(f'<Shift-{wd_bind_counas[1]}>', lambda event, env=env, func_name=wd_bind_counas[2]: wd_runcode2(func_name, env))