from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtPrintSupport import *
import sys
import json

datas = {}
datas_to_write = {}

with open("settings_data.json" , "r") as sd :
    datas = json.loads(sd.read())
    datas_to_write = datas
    theme = datas["theme"]
    sd.close()

def write_settings_data() :
    datas = datas_to_write
    with open("settings_data.json" , "w") as sd :
        json.dump(datas , sd , indent=4)
        sd.close()

def edit_datas(data , value) :
    if data in datas_to_write.keys() :
        datas_to_write[data] = value


class SettingWindow(QMainWindow) :
    # Constructor :
    def __init__(self , *args , **kwargs) :
        super(SettingWindow , self).__init__(*args , **kwargs)
        self.setWindowIcon(QIcon('icons/settings.png'))
        self.showMaximized()

        # Create a central widget and a vertical layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        self.settings_tab = QToolBar("Settings")
        settings_label = QLabel("Settings ->" , self)
        self.settings_tab.addWidget(settings_label)
        main_layout.addWidget(self.settings_tab) # Add toolbar to layout

        self.search_engine_tab = QToolBar("Default search engine selection")
        search_engine_choice_label = QLabel("Default search engine " , self)
        self.search_engine_tab.addWidget(search_engine_choice_label)

        self.search_engine_tab.addSeparator()
        ecosia_button = QAction("Ecosia", self)
        ecosia_button.setStatusTip("Set Ecosia as the default search engine")
        ecosia_button.triggered.connect(lambda: edit_datas("default_search_engine" , "http://www.ecosia.org"))
        self.search_engine_tab.addAction(ecosia_button)

        self.search_engine_tab.addSeparator()

        dudckduckgo_button = QAction("DuckDuckGo", self)
        dudckduckgo_button.setStatusTip("Set DuckDuckGo as the default search engine")
        dudckduckgo_button.triggered.connect(lambda: edit_datas("default_search_engine" , "http://duckduckgo.com/"))
        self.search_engine_tab.addAction(dudckduckgo_button)

        self.search_engine_tab.addSeparator()

        self.actual_default_search_engine_label = QLabel(" Current engine selected : " + datas["default_search_engine"] , self)
        self.search_engine_tab.addWidget(self.actual_default_search_engine_label)
        main_layout.addWidget(self.search_engine_tab) # Add toolbar to layout

        self.theme_tab = QToolBar("Theme selection")
        theme_label = QLabel("Theme selection " , self)
        self.theme_tab.addWidget(theme_label)

        self.theme_tab.addSeparator()
        light_theme_button = QAction("Normal", self)
        light_theme_button.setStatusTip("Set the light theme")
        light_theme_button.triggered.connect(lambda: edit_datas("theme" , "styles/light_theme.qss"))
        self.theme_tab.addAction(light_theme_button)
        self.theme_tab.addSeparator()
        main_layout.addWidget(self.theme_tab) # Add toolbar to layout

        dark_theme_button = QAction("Inverted", self)
        dark_theme_button.setStatusTip("Set the dark theme")
        dark_theme_button.triggered.connect(lambda: edit_datas("theme" , "styles/dark_theme.qss"))
        self.theme_tab.addAction(dark_theme_button)
        self.theme_tab.addSeparator()

        no_name_label = QLabel(" Re-open the brower to see the new theme applyed")
        self.theme_tab.addWidget(no_name_label)



        self.alert_tab = QToolBar("Quit to see changes")
        alert_label = QLabel("Apply your modifications to see them in action. Some need a restart of the brower." , self)
        self.alert_tab.addWidget(alert_label)
        self.alert_tab.addSeparator()
        apply_button = QAction("Apply" , self)
        apply_button.setStatusTip("Apply changes done")
        apply_button.triggered.connect(lambda : write_settings_data())
        apply_button.triggered.connect(lambda: self.actual_default_search_engine_label.setText(" Current engine selected : " + datas["default_search_engine"]))
        self.alert_tab.addAction(apply_button)
        self.alert_tab.addSeparator()
        main_layout.addWidget(self.alert_tab) # Add toolbar to layout

        # Add a stretch to push everything to the top
        main_layout.addStretch()
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0 , 0 , 0 , 0)

        self.show()



if __name__ == "__main__" :
    app = QApplication(sys.argv)
    app.setApplicationName("WindWolf - Settings")
    app.setStyleSheet(open(theme).read())
    window = SettingWindow()
    sys.exit(app.exec_())
