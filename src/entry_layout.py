from PySide6.QtWidgets import (
    QLineEdit,
    QHBoxLayout,
    QPushButton,
    QLabel
)


class EntryLayout(QHBoxLayout):
    """layout for an entry"""

    def __init__(self, input_slot, active_slot, clear_slot) -> None:
        """
        :param input_slot: function that will be called when the text changes
        :param active_slot: function that will be called when active button is pressed
        """
        super().__init__()
        self.addWidget(QLabel("y = "))
        self.input: QLineEdit = QLineEdit(placeholderText="Enter function", text="sin(x)")
        self.input.textChanged.connect(input_slot)
        self.addWidget(self.input)
        self.active: QPushButton = QPushButton("set active")
        self.active.clicked.connect(active_slot)
        self.addWidget(self.active)
        self.clear: QPushButton = QPushButton("clear points")
        self.active.clicked.connect(clear_slot)
        self.addWidget(self.clear)

    def text(self) -> str:
        """
        :return: text in input
        """
        return self.input.text()
