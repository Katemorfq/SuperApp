from PySide6.QtWidgets import QLabel, QVBoxLayout
from core.base_utility import BaseUtility

class Stub1(BaseUtility):
    def __init__(self):
        super().__init__("Заглушка 1")
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Здесь будет новый инструмент"))