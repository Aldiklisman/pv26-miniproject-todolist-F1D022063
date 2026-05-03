from PySide6.QtWidgets import (
    QDialog,
    QFormLayout,
    QLineEdit,
    QTextEdit,
    QComboBox,
    QSpinBox,
    QDialogButtonBox,
)
from PySide6.QtCore import Qt


class ItemDialog(QDialog):
    def __init__(self, parent=None, item=None):
        super().__init__(parent)
        self.setWindowTitle("Item")
        self.setMinimumWidth(400)

        self.form = QFormLayout(self)
        self.title_input = QLineEdit()
        self.desc_input = QTextEdit()
        self.desc_input.setFixedHeight(100)
        self.category_input = QComboBox()
        self.category_input.addItems(["Personal", "Work", "Study", "Other"])
        self.priority_input = QSpinBox()
        self.priority_input.setRange(1, 5)
        self.due_date_input = QLineEdit()

        self.form.addRow("Title:", self.title_input)
        self.form.addRow("Description:", self.desc_input)
        self.form.addRow("Category:", self.category_input)
        self.form.addRow("Priority (1-5):", self.priority_input)
        self.form.addRow("Due Date:", self.due_date_input)

        self.buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel, Qt.Horizontal, self)
        self.buttons.accepted.connect(self.accept)
        self.buttons.rejected.connect(self.reject)
        self.form.addRow(self.buttons)

        self._item = item
        if item:
            self._load_item(item)

    def _load_item(self, item):
        self.title_input.setText(item.title)
        self.desc_input.setPlainText(item.description)
        idx = self.category_input.findText(item.category)
        if idx >= 0:
            self.category_input.setCurrentIndex(idx)
        self.priority_input.setValue(int(item.priority))
        self.due_date_input.setText(item.due_date)

    def get_data(self):
        return {
            "title": self.title_input.text().strip(),
            "description": self.desc_input.toPlainText().strip(),
            "category": self.category_input.currentText(),
            "priority": int(self.priority_input.value()),
            "due_date": self.due_date_input.text().strip(),
        }
