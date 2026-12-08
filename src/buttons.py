from PySide6.QtWidgets import (
    QPushButton,
    QVBoxLayout
)


class Buttons(QVBoxLayout):
    def __init__(self, plots: list, names: list):
        super().__init__()
        for i in range(len(plots)):
            button: QPushButton = QPushButton(names[i])
            button.clicked.connect(plots[i])
            self.addWidget(button)