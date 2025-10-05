# importing required libraries
from PyQt5.QtCore import *
from PyQt5.QtWidgets import * 
from PyQt5.QtGui import * 
from PyQt5.QtWebEngineWidgets import * 
from PyQt5.QtPrintSupport import * 
import os
import sys
import json

def read_datas() :
    with open("settings_data.json" , "r") as sd :
        settings_datas = json.loads(sd.read())
        sd.close()
    default_search_engine = settings_datas["default_search_engine"]
    theme = settings_datas["theme"]
    return [default_search_engine , theme]

default_search_engine , theme = read_datas()

print(os.getpid())

# main window
class MainWindow(QMainWindow):
    # Constructor :
    def __init__(self , *args , **kwargs) :
        super(MainWindow , self).__init__(*args , **kwargs)
        self.setWindowIcon(QIcon('icons/normal.png'))
        self.showMaximized()

        # Creating a tab widget :
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        self.tabs.tabBarDoubleClicked.connect(self.tab_open_doubleclick)
        self.tabs.currentChanged.connect(self.current_tab_changed)
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_current_tab)

        self.setCentralWidget(self.tabs)

        self.status = QStatusBar()
        self.setStatusBar(self.status)

        self.navtb = QToolBar("Navigation")
        self.addToolBar(self.navtb)

        # creating home action
        home_btn = QAction("⌂", self)
        home_btn.setStatusTip("Go home")
        home_btn.triggered.connect(self.navigate_home)
        self.navtb.addAction(home_btn)
        # creating back action
        back_btn = QAction("←", self)
        back_btn.setStatusTip("Back to previous page")
        back_btn.triggered.connect(lambda: self.tabs.currentWidget().back())
        self.navtb.addAction(back_btn)
        # similarly adding next button
        next_btn = QAction("→", self)
        next_btn.setStatusTip("Forward to next page")
        next_btn.triggered.connect(lambda: self.tabs.currentWidget().forward())
        self.navtb.addAction(next_btn)
        # similarly adding reload button
        reload_btn = QAction("⟳", self)
        reload_btn.setStatusTip("Refresh page")
        reload_btn.triggered.connect(lambda: self.tabs.currentWidget().reload())
        self.navtb.addAction(reload_btn)
        # similarly adding stop action
        stop_btn = QAction("x", self)
        stop_btn.setStatusTip("Stop loading current page")
        stop_btn.triggered.connect(lambda: self.tabs.currentWidget().stop())
        self.navtb.addAction(stop_btn)
        # adding a separator
        self.navtb.addSeparator()
        # creating a line edit widget for URL
        self.urlbar = QLineEdit()
        self.urlbar.returnPressed.connect(self.navigate_to_url)
        self.navtb.addWidget(self.urlbar)
        # adding a separator
        self.navtb.addSeparator()
        
        site_button = QAction("|:::|>" , self)
        site_button.setStatusTip("Show more options")
        site_button.triggered.connect(lambda: self.enable_more_options())
        self.navtb.addAction(site_button)


        # More settings :
        self.more_options = QToolBar("More options")
        self.addToolBar(self.more_options)

        site_button2 = QAction("<|:::|" , self)
        site_button2.setStatusTip("Hide more options")
        site_button2.triggered.connect(lambda: self.enable_more_options())
        self.more_options.addAction(site_button2)

        settings_button = QAction("Settings" , self)
        settings_button.setStatusTip("Open settings")
        settings_button.triggered.connect(lambda: self.open_settings())
        self.more_options.addAction(settings_button)

        main_website_button = QAction("Company website" , self)
        main_website_button.setStatusTip("It's obvious of know what this button do")
        main_website_button.triggered.connect(lambda: self.navigate_to_wolfY_website())
        self.more_options.addAction(main_website_button)


        # creating first tab
        self.add_new_tab(None, 'Homepage')
        # showing all the components
        self.show()
        self.more_options.hide()
        # setting window title
        self.setWindowTitle("WindWolf")

    # Method for adding a new tab :
    def add_new_tab(self , qurl = None , label = "Blank") :
        # if url is blank
        if qurl is None :
            # creating a eco-friendly new Ecosia url
            qurl = QUrl(read_datas()[0])    # default_search_engine
        
        # creating a QWebEngineView object
        browser = QWebEngineView()
        # setting url to browser
        browser.setUrl(qurl)
        # setting tab index
        i = self.tabs.addTab(browser , label)
        self.tabs.setCurrentIndex(i)
        # adding action to the browser when url is changed
        # update the url
        browser.urlChanged.connect(lambda qurl, browser = browser:
                                   self.update_urlbar(qurl, browser))

        # adding action to the browser when loading is finished
        # set the tab title
        browser.loadFinished.connect(lambda _, i = i, browser = browser:
                                     self.tabs.setTabText(i, browser.page().title()))

    # When double clicked is pressed on tabs :
    def tab_open_doubleclick(self , i) :
        if i == -1 :
            self.add_new_tab()

    # When tab is changed :
    def current_tab_changed(self, i) :
        qurl = self.tabs.currentWidget().url()
        self.update_urlbar(qurl, self.tabs.currentWidget())
        self.update_title(self.tabs.currentWidget())

    # When tab is closed :
    def close_current_tab(self , i) :
        if self.tabs.count() < 2 :
            self.close()
        self.tabs.removeTab(i)

    # Method for updating the title :
    def update_title(self, browser):
        if browser != self.tabs.currentWidget() :
            return
        title = self.tabs.currentWidget().page().title()
        self.setWindowTitle("WindWolf")

    # Action to go to home :
    def navigate_home(self) :
        self.tabs.currentWidget().setUrl(QUrl(read_datas()[0]))   # default_search_engine

    # Method for navigate to url :
    def navigate_to_url(self) :
        q = QUrl(self.urlbar.text())
        if q.scheme() == "" :
            q.setScheme("http")
        self.tabs.currentWidget().setUrl(q)

    def navigate_to_wolfY_website(self) :
        q = QUrl("http://wolfyd3v.github.io/WolfY_CorpCompanyWebsite/")
        if q.scheme() == "" :
            q.setScheme("http")
        self.tabs.currentWidget().setUrl(q)
    
    def enable_more_options(self) :
        self.more_options.setVisible(not(self.more_options.isVisible()))
        self.navtb.setVisible(not(self.navtb.isVisible()))
    
    def open_settings(self) :
        self.p = QProcess()  # Keep a reference to the QProcess (e.g. on self) while it's running.
        self.p.start("python3", ["settings.py"])

    # Method to update the url :
    def update_urlbar(self , q , browser = None) :
        if browser != self.tabs.currentWidget() :
            return
        self.urlbar.setText(q.toString())
        self.urlbar.setCursorPosition(0)
    
    def quit(self) :
        print("e")
        self.close()

if __name__ == "__main__" :
    app = QApplication(sys.argv)
    app.setApplicationName("WindWolf")
    app.setStyleSheet(open(theme).read())
    window = MainWindow()
    sys.exit(app.exec_())
