import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout
)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        
        self.setWindowTitle("Приложение PyQt6 — ввод текста")
        self.setGeometry(300, 300, 350, 200)

        
        self.label = QLabel("Здесь появится ваш текст")
        self.input_field = QLineEdit()

        self.button_show = QPushButton("Показать текст")
        self.button_exit = QPushButton("Выход")

        
        self.button_show.clicked.connect(self.show_text)
        self.button_exit.clicked.connect(self.close_app)

        
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input_field)
        layout.addWidget(self.button_show)
        layout.addWidget(self.button_exit)

        self.setLayout(layout)

    def show_text(self):
        """Отображает введённый текст в метке"""
        text = self.input_field.text()
        self.label.setText(text)

    def close_app(self):
        """Закрывает приложение"""
        self.close()


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
