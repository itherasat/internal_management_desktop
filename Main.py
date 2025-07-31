import sys
from Auth.loginUI import LoginForm
from PySide6.QtWidgets import QApplication

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    login_form = LoginForm()
    login_form.show()

    sys.exit(app.exec())
