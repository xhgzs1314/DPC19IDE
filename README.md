# Dpc-19

Dpc-19 是一套面向 Windows 的 DPC 脚本集成开发环境。程序提供多标签代码编辑、语法高亮与补全、脚本解释执行、C++ 编译打包、插件管理，以及文件、网络、数据库、邮件、图形界面和 Windows 进程操作等内建能力。

脚本源文件使用 `.dpcd` 扩展名；项目文件为 JSON 格式，记录各标签页对应的脚本路径。

## 功能特性

- 多标签编辑器，支持右键添加或删除标签页，保存时生成项目文件。
- 语法高亮、变量与函数识别、基于 `soures/coding-helper.json` 的补全提示。
- 解释执行 DPC 脚本，运行结果输出到信息面板。
- 将受支持的子集转换为 C++ 源代码，并调用 MinGW64 的 `g++.exe` 编译为独立可执行文件。
- 插件目录自动加载机制，插件可访问宿主提供的键盘监听、音频播放与线程接口。
- 内置文件加密、HTTP 请求、JSON 解析、浏览器调用、SMTP 邮件、MySQL 操作、Tk 界面组件封装。
- 通过 `ctypes` 调用 `dll/expyh.dll`，实现按窗口标题取句柄、按进程名取 PID 与结束进程。

## 目录结构

```
.
├── ide.py                 程序引导入口：解包并加载各功能模块，启动主窗口
├── config.py              资源包混淆密钥配置
├── db.py                  使用 PyInstaller 生成分发目录
├── db2.py                 从 soures/ 生成加密资源包 package.dpc
├── Dpc-19.spec            PyInstaller 构建配置
├── package.dpc            加密资源包，包含已编译的模块字节码文本
├── logo.ico               程序图标
├── dll/
│   └── expyh.dll          Windows 进程操作动态库
├── plugin/
│   └── voice-coding-music/ 示例插件：按键音效
├── soures/                各功能模块源码及补全定义
│   ├── coding-helper.json 内建函数说明与补全数据
│   ├── file.py            文件加解密接口
│   ├── gui.py             Tk 窗口与控件封装
│   ├── browner.py         pywebview 窗口封装
│   ├── main.py            主窗口、菜单与文件操作
│   ├── main2.py           编辑器高亮与补全
│   ├── plugin.py          表达式求值、变量环境与邮件发送
│   ├── plugin_center.py   插件管理界面
│   ├── func.py            动态库与文件加密接口
│   ├── build.py           DPC 到 C++ 的转换
│   └── stcode.py          DPC 解释器
├── tools/                 转译工具、安装脚本与测试样例
│   ├── build.py           C++ 打包工具窗体及转换逻辑
│   ├── buichag.py         Python 转译工具
│   ├── install.py         .dpcd 文件图标关联
│   ├── 1.dpc              转译测试样例
│   └── 3.dpc              打包测试样例
├── LICENSE                MIT 许可证
└── requirements.txt       Python 依赖清单
```

`soures/` 中的 Python 文件经 `db2.py` 加密后写入资源包，`ide.py` 在启动时解包并通过 `exec` 载入。修改模块源码后必须重新生成资源包，改动才会生效。

## 环境要求

- Windows 操作系统。程序依赖 `winreg`、`ctypes.CDLL` 以及 `pywebview`，未在 Linux 或 macOS 上验证。
- Python 3.9 或更高版本。
- `requirements.txt` 中列出的第三方依赖。
- C++ 打包功能需要 MinGW64 工具链。将包含 `bin/g++.exe` 的 `MinGW64/` 目录置于项目根目录；该目录体积较大，未随仓库分发。

## 安装

```bat
python -m pip install -r requirements.txt
```

## 运行

```bat
python ide.py
```

仓库已附带与当前源码一致的 `package.dpc`，可以直接启动。修改 `soures/` 下的模块后，执行以下命令重建资源包：

```bat
python db2.py
```

`db2.py` 与 `ide.py` 中的资源包路径均相对于脚本所在目录，从任意工作目录启动均可正确定位。

### 快捷键

| 快捷键 | 功能 |
| --- | --- |
| `Ctrl + S` | 保存项目 |
| `Ctrl + G` | 运行当前项目中的脚本 |
| `Ctrl + N` | 打开脚本文件 |
| `Ctrl + H` | 查找 |

菜单栏分为“项目”“工具”“执行”“辅助”“扩展插件”五组，分别提供打开与保存、查找、运行与打包、关于与参考文档、插件介绍与插件管理入口。

## 资源包与密钥

`config.py` 定义 `PACKAGE_AES_KEY` 与 `PACKAGE_ZIP_PASSWORD`。`db2.py` 使用前者对每个 `.py` 文件做 AES-CBC 加密，使用后者对 ZIP 容器做 AES 加密；`ide.py` 以相反顺序还原内容。非 Python 文件（例如 `coding-helper.json`）原样写入资源包。

上述值仅用于降低源码被直接读取的可能性，不构成安全边界。仓库公开后它们即为公开信息，不得在其他系统中复用为凭据。更换密钥时应同时修改 `config.py` 并重新执行 `python db2.py`。

## 打包为独立程序

```bat
python db.py
```

该脚本调用 PyInstaller，以 `--onedir` 模式在 `dist/Dpc-19` 下生成分发目录，并复制 `plugin/`、`log/`、`logo.ico`、`package.dpc` 与 `dll/`。缺失的可选文件会被跳过。`Dpc-19.spec` 中的入口脚本与图标均使用相对路径。

## DPC 语言

### 包含指令

脚本首行需要声明标准库，否则解释器停止执行并提示未引入标准库：

```
<include ispc-y>
```

其余包含指令按需声明，用于启用对应的内建函数集合：

| 指令 | 用途 |
| --- | --- |
| `<include coryp-file>` | 文件操作库 |
| `<include net-mail>` | 邮件发送库 |
| `<include database>` | 数据库扩展 |
| `<include gui-wd>` | 图形界面库 |

### 基本语法

- 赋值：`name = expression`
- 变量引用：`{name}`
- 注释：以 `#` 或 `//` 开头的行
- 条件：`if(condition) { ... } else { ... }`
- 循环：`while(times) { ... }`，参数为重复次数
- 函数定义：`function(name, parameters) { ... }`
- 函数调用：`run(name, arguments)`

示例：

```
<include ispc-y>
name = cinget(请输入姓名)
if({name} == "张三") {
prinf({name},欢迎使用)
} else {
prinf({name},欢迎体验)
}
```

### 内建函数

函数签名以 `soures/coding-helper.json` 为准。下表按用途分组。

基础运算与输出：

| 函数 | 说明 |
| --- | --- |
| `prinf(text)` | 输出文本或变量值，支持多个参数 |
| `cinget(prompt, variable)` | 读取输入并存入变量；解释器实现为 `cinget(prompt)`，结果写入内部变量 |
| `sleep(seconds)` | 等待指定秒数 |
| `time()` | 输出当前时间 |
| `fgstr(text, delimiter)` | 按分隔符拆分文本 |
| `md5(text)` | 计算文本的 MD5 值 |
| `get_sjs(min, max)` | 生成指定范围内的随机整数 |
| `find(text, substring, variable)` | 查找子串位置，未找到时返回 -1 |
| `get_see(text, substring, replacement, variable)` | 替换子串 |
| `get_num(text, variable)` | 统计文本字数 |
| `get_full(text, character, variable)` | 统计字符出现次数 |
| `list_high(list)` | 列表升序排序 |
| `list_low(list)` | 列表降序排序 |
| `list_rept(list)` | 去除列表重复元素 |
| `max(list)` | 返回列表中所有元素的和，与常规命名含义不同 |

文件操作：

| 函数 | 说明 |
| --- | --- |
| `file_del(path)` | 删除文件 |
| `file_add(path)` | 新建文件 |
| `file_write(path, content)` | 写入文件 |
| `file_list(directory)` | 枚举目录内容 |
| `file_size(path, variable)` | 获取文件大小，单位为 KB |
| `file_encrypt(path)` | 使用 v1 算法加密文件 |
| `file_destroy(path)` | 使用 v1 算法解密文件 |
| `file_v2encrypt(path, output, key, iv)` | 使用 AES-CBC 加密文件，密钥长度为 16 位 |
| `file_v2destroy(path, output, key, iv)` | 使用 AES-CBC 解密文件 |
| `temp_add(content)` | 创建临时文件并写入内容 |

网络与下载：

| 函数 | 说明 |
| --- | --- |
| `web_get(url, variable)` | 发起 GET 请求 |
| `web_fetch(url, method)` | 发起自定义请求并返回 JSON |
| `web_json_get(json, key, subkey)` | 读取 JSON 字段 |
| `web_open(url)` | 使用系统浏览器打开地址 |
| `web_speed(url)` | 测量响应耗时 |
| `web_getwy(link, variable)` | 读取微云笔记内容 |
| `download(path, url)` | 下载文件 |

邮件与数据库：

| 函数 | 说明 |
| --- | --- |
| `smtp_send(subject, content, senderName, email, code, recipient)` | 发送 SMTP 邮件，固定使用 `smtp.qq.com:465` |
| `sql_connect(host, port, user, password, database)` | 建立 MySQL 连接；解释器实际参数顺序为 host、user、password、database、port |
| `sql_select(table, field, value)` | 查询记录，存在时返回 True |
| `sql_delin()` | 关闭全部活动连接 |
| `sql_delall()` | 删除全部数据表 |
| `sql_tadd(table)` | 创建数据表 |
| `sql_tdel(table)` | 删除数据表 |
| `sql_add(table, fields)` | 插入记录 |
| `sql_update(table, field, oldValue, newValue)` | 更新记录 |
| `sql_del(table, field, value)` | 删除记录 |

图形界面：

| 函数 | 说明 |
| --- | --- |
| `wd_go()` | 初始化窗口 |
| `wd_loop()` | 进入事件循环 |
| `wd_atbt(title, size, icon)` | 设置窗口属性 |
| `wd_place(type-name, content, x, y, width, height)` | 放置控件 |
| `wd_lost(name)` | 隐藏控件 |
| `wd_gets(name)` | 读取输入框或文本域内容 |
| `wd_messagebox(title, content)` | 显示消息框 |
| `wd_menu(name, items)` | 创建菜单 |
| `wd_bind(modifier, key, function, name)` | 绑定快捷键或控件事件 |
| `wd_destory()` | 销毁窗口 |

Windows 进程：

| 函数 | 说明 |
| --- | --- |
| `kz_gethandle(title)` | 按窗口标题获取句柄 |
| `kz_getpid(processName)` | 按进程名获取 PID |
| `kz_del(processName)` | 按进程名结束进程 |

C++ 打包后端仅映射 `prinf`、`cinget`、`sleep`、`system`、`while`、`if`、`function`、`run`。上表中其余内建函数由解释器支持，不在编译输出中实现。

## 插件

插件放置于 `plugin/<插件名>/` 目录，包含两个文件：

- `index.py`：插件入口，在程序启动时通过 `exec` 载入。
- `info.json`：插件元数据，字段包括 `插件ID`、`插件名称`、`插件描述`、`插件作者`、`插件状态`。只有 `插件状态` 为 `open` 时入口文件才会被执行。

插件可调用宿主提供的 `package_plugin_code()` 接口，其中 `keyboard` 提供键盘监听，`voice` 基于 pygame 提供音频加载与播放，`thread` 提供守护线程封装。仓库中的 `plugin/voice-coding-music/` 为完整示例。

菜单“扩展插件 → 插件管理”打开插件管理窗口，包含“已安装”与“插件市场”两个页签。

## 文件关联

以管理员权限运行 `tools/install.py`，可在注册表 `HKEY_CLASSES_ROOT\.dpcd` 下写入 `DefaultIcon`，将 `.dpcd` 文件的图标指向 `logo.ico`。该脚本不注册打开方式命令，文件打开需通过编辑器的“项目 → 打开”完成。

## 开发

- 修改编辑器补全内容：编辑 `soures/coding-helper.json` 后重新执行 `python db2.py`。
- 修改功能模块：编辑 `soures/` 下对应 Python 文件后重新执行 `python db2.py`。
- 验证 C++ 转换：`cd tools && python buichag.py`，输入样例为 `tools/1.dpc`。
- 验证 C++ 打包：`cd tools && python build.py`，输入样例为 `tools/3.dpc`，输出位置由窗体指定。
- 修改程序打包配置：编辑 `Dpc-19.spec` 后重新执行 `python db.py`。

## 已知限制

- 图形界面与动态库调用仅适用于 Windows。
- MinGW64 工具链需自行准备，仓库不包含该目录。
- 邮件与数据库功能依赖外部服务，凭据由脚本参数传入，程序不保存这些信息。
- `max()` 的语义为求和，使用时需按现有实现处理。
- C++ 打包后端与解释器支持的内建函数集合不一致，打包前需确认脚本未使用不支持的指令。

## 许可证

本项目采用 MIT 许可证，详见 [LICENSE](LICENSE)。
