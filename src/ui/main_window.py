# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QMainWindow,
    QPushButton, QSizePolicy, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        MainWindow.setStyleSheet(u"background-color: gray;\n"
"font-family: Times New Roman;")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(290, 220, 201, 81))
        font = QFont()
        font.setFamilies([u"Times New Roman"])
        font.setPointSize(12)
        font.setBold(True)
        self.pushButton.setFont(font)
        self.pushButton.setStyleSheet(u"QPushButton {\n"
"    background-color: #2b2b2b; /* \u0418\u0441\u0445\u043e\u0434\u043d\u044b\u0439 \u0446\u0432\u0435\u0442 \u043a\u043d\u043e\u043f\u043a\u0438 (\u043d\u0430\u043f\u0440\u0438\u043c\u0435\u0440, \u0442\u0435\u043c\u043d\u044b\u0439) */\n"
"    color: white;              /* \u0418\u0441\u0445\u043e\u0434\u043d\u044b\u0439 \u0446\u0432\u0435\u0442 \u0442\u0435\u043a\u0441\u0442\u0430 */\n"
"    border: 1px solid #555555;\n"
"    border-radius: 15px;\n"
"    padding: 6px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #ffffff; /* \u0411\u0435\u043b\u044b\u0439 \u0444\u043e\u043d \u043f\u0440\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"    color: #000000;            /* \u0427\u0435\u0440\u043d\u044b\u0439 \u0442\u0435\u043a\u0441\u0442 \u043f\u0440\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438, \u0447\u0442\u043e\u0431\u044b \u043e\u043d \u043d\u0435 \u0441\u043b\u0438\u043b\u0441\u044f \u0441 \u0444\u043e\u043d\u043e\u043c */\n"
"}\n"
"\n"
"Q"
                        "PushButton:pressed {\n"
"    background-color: #e0e0e0; /* \u0421\u043b\u0435\u0433\u043a\u0430 \u0441\u0435\u0440\u044b\u0439 \u0446\u0432\u0435\u0442 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 (\u0434\u043b\u044f \u043e\u0442\u043a\u043b\u0438\u043a\u0430) */\n"
"}")
        self.wagon_wash = QLabel(self.centralwidget)
        self.wagon_wash.setObjectName(u"wagon_wash")
        self.wagon_wash.setGeometry(QRect(300, 30, 191, 91))
        font1 = QFont()
        font1.setFamilies([u"Times New Roman"])
        font1.setPointSize(25)
        font1.setBold(True)
        self.wagon_wash.setFont(font1)
        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setGeometry(QRect(0, 100, 811, 16))
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(290, 320, 201, 91))
        self.frame.setStyleSheet(u"background-color: white;")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.widget = QWidget(self.frame)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 0, 79, 93))
        self.wagon_info = QVBoxLayout(self.widget)
        self.wagon_info.setObjectName(u"wagon_info")
        self.wagon_info.setContentsMargins(0, 0, 0, 0)
        self.speed = QLabel(self.widget)
        self.speed.setObjectName(u"speed")
        font2 = QFont()
        font2.setFamilies([u"Times New Roman"])
        font2.setPointSize(14)
        self.speed.setFont(font2)

        self.wagon_info.addWidget(self.speed)

        self.time_duration = QLabel(self.widget)
        self.time_duration.setObjectName(u"time_duration")
        self.time_duration.setFont(font2)

        self.wagon_info.addWidget(self.time_duration)

        self.wagon_id = QLabel(self.widget)
        self.wagon_id.setObjectName(u"wagon_id")
        self.wagon_id.setFont(font2)

        self.wagon_info.addWidget(self.wagon_id)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Wagon Wash", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Press button for washing", None))
        self.wagon_wash.setText(QCoreApplication.translate("MainWindow", u"Wagon Wash", None))
        self.speed.setText(QCoreApplication.translate("MainWindow", u"km/h:", None))
        self.time_duration.setText(QCoreApplication.translate("MainWindow", u"time:", None))
        self.wagon_id.setText(QCoreApplication.translate("MainWindow", u"wagon id:", None))
    # retranslateUi

