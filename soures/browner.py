#type: ignore

class NewBrowser_yhuang:
    def new_webpage(self,title,url):
        webview.create_window(title, url, width=800, height=600)
        webview.start()