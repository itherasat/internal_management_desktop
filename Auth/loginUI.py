import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QCheckBox, QStyle # QAction حذف شد
)

from PySide6.QtGui import QIcon, QFont, QPixmap, QCursor, QImage
from PySide6.QtCore import Qt, QSize, QRect

class LoginForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("سامانه ثبت ورود و خروج کالا")
        self.setup_ui()
        self.setStyleSheet(self.setupStyleSheet())
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.center_on_screen()
    

    def setup_ui(self):
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        lbl_login = QLabel()
        lbl_login.setObjectName("lbl_login")
        lbl_login.setMaximumHeight(600)
        lbl_login.setMaximumWidth(650)
        lbl_login.setFixedWidth(450)
        
        lbl_bg = QLabel()
        lbl_bg.setObjectName("lbl_logo")
        lbl_bg.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_bg.setFixedHeight(400)
        lbl_bg.setMinimumWidth(450)
        original_image = QImage("Assets/logo.svg")
        scaled_image = original_image.scaled(
                            QSize(350,300),
                            Qt.AspectRatioMode.KeepAspectRatio, 
                            Qt.TransformationMode.SmoothTransformation
                        )
                        
        image_pixmap = QPixmap.fromImage(scaled_image)


        btn_enter = QPushButton("ورود")
        btn_enter.setObjectName("btn_enter")
        
        eText_username =  QLineEdit()
        eText_username.setObjectName("eText_username")
        eText_username.setAlignment(Qt.AlignmentFlag.AlignCenter)
        eText_username.setMaximumWidth(300)
        eText_username.setPlaceholderText("نام کاربری")
        eText_username.setFocusPolicy(Qt.FocusPolicy.ClickFocus)

        eText_password = QLineEdit()
        eText_password.setObjectName("eText_password")
        eText_password.setAlignment(Qt.AlignmentFlag.AlignCenter)
        eText_password.setMaximumWidth(300)
        eText_password.setPlaceholderText("**********")
        eText_password.setEchoMode(QLineEdit.EchoMode.Password)
        eText_password.setFocusPolicy(Qt.FocusPolicy.ClickFocus)

        lbl_title = QLabel("سامانه تسهیل روند سازمانی بنیاد مسکن")
        lbl_title.setObjectName("lbl_title")
        lbl_title.setFont(QFont("IRANYekan", 13, QFont.Black))
        lbl_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        remember_me_checkbox = QCheckBox("مـرا بـه خـاطر بســپار")
        remember_me_checkbox.setObjectName("chk_remember_me")
        remember_me_checkbox.setLayoutDirection(Qt.LayoutDirection.RightToLeft)


        login_layout = QVBoxLayout()
        login_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        login_layout.addWidget(lbl_title)
        login_layout.addWidget(eText_username)
        login_layout.addWidget(eText_password)
        login_layout.addWidget(remember_me_checkbox)
        login_layout.addWidget(btn_enter)
        lbl_login.setLayout(login_layout)

        
        lbl_bg.setPixmap(image_pixmap)
        lbl_bg.setScaledContents(False)

        main_layout.addWidget(lbl_login)
        main_layout.addWidget(lbl_bg)  
        self.setLayout(main_layout)

    def setupStyleSheet(self):
        with open("Style/login_style.qss", "r") as f:
            _style = f.read()
            return _style
    

    def center_on_screen(self):
        screen_geometry = QApplication.primaryScreen().geometry()
        self.setGeometry(0,0,800,600)
        window_geometry = self.geometry()
        center_x = (screen_geometry.width() - window_geometry.width()) // 2
        center_y = (screen_geometry.height() - window_geometry.height()) // 2
        self.move(center_x, center_y)