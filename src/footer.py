from PySide6.QtWidgets import (
    QLabel
)


class Footer(QLabel):
    def __init__(self, mode: str):
        super().__init__()
        self.x = 0
        self.y = 0
        self.mode = mode
        self.updateFooter()

    def updateFooter(self):
        self.setText(f"mode: {self.mode} ({self.x}, {self.y})")
