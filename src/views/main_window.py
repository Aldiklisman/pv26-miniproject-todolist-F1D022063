from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QLabel,
    QTextEdit,
    QPushButton,
    QTableView,
    QMessageBox,
    QAbstractItemView,
    QDialog,
)
from PySide6.QtCore import Qt, QAbstractTableModel, QModelIndex
from src.controllers.item_controller import ItemController
from src.models.item_model import Item
from src.views.item_dialog import ItemDialog



class ItemTableModel(QAbstractTableModel):
    HEADERS = ["ID", "Title", "Description", "Category", "Priority", "Due Date"]

    def __init__(self, items=None):
        super().__init__()
        self._items = items or []

    def data(self, index: QModelIndex, role=Qt.DisplayRole):
        if not index.isValid() or role != Qt.DisplayRole:
            return None
        item = self._items[index.row()]
        col = index.column()
        return [item.id, item.title, item.description, item.category, item.priority, item.due_date][col]

    def rowCount(self, parent=QModelIndex()):
        return len(self._items)

    def columnCount(self, parent=QModelIndex()):
        return len(self.HEADERS)

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role != Qt.DisplayRole:
            return None
        if orientation == Qt.Horizontal:
            return self.HEADERS[section]
        return section + 1

    def setItems(self, items):
        self.beginResetModel()
        self._items = items
        self.endResetModel()

    def getItemAt(self, row):
        if 0 <= row < len(self._items):
            return self._items[row]
        return None


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mini Project")
        self.setMinimumSize(800, 600)
        self.controller = ItemController()
    # Note: top-left Help menu removed per UI request. 'About' is available via header button.
        # central widget and main layout
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)

        # Header area (styled via QSS objectName)
        header_widget = QWidget()
        header_widget.setObjectName("appHeader")
        header_layout = QHBoxLayout(header_widget)
        header_label = QLabel("<b>Mini Project</b>")
        header_label.setTextFormat(Qt.RichText)
        header_label.setStyleSheet("font-size:14pt; margin:4px;")
        self.author_label = QLabel("Author: Mohammad Klisman Reynaldi — NIM: F1D022063")
        # keep styling to be handled by QSS; ensure it's readable on the header
        self.author_label.setObjectName("headerHelpButton")
        header_layout.addWidget(header_label)
        header_layout.addWidget(self.author_label)
        header_layout.addStretch()
        # Add a visible About button in the header for clearer affordance
        self.header_help_btn = QPushButton("About")
        self.header_help_btn.setObjectName("headerHelpButton")
        self.header_help_btn.clicked.connect(self.show_about)
        header_layout.addWidget(self.header_help_btn)
        main_layout.addWidget(header_widget)

        # Read-only details card
        details_card = QWidget()
        details_card.setObjectName("detailsCard")
        details_layout = QFormLayout(details_card)
        self.title_display = QLabel("")
        self.desc_display = QTextEdit()
        self.desc_display.setReadOnly(True)
        self.desc_display.setFixedHeight(100)
        self.desc_display.setStyleSheet("background: transparent; padding:0;")
        self.category_display = QLabel("")
        self.priority_display = QLabel("")
        self.due_date_display = QLabel("")
        details_layout.addRow("Title:", self.title_display)
        details_layout.addRow("Description:", self.desc_display)
        details_layout.addRow("Category:", self.category_display)
        details_layout.addRow("Priority:", self.priority_display)
        details_layout.addRow("Due Date:", self.due_date_display)
        main_layout.addWidget(details_card)


        # Buttons
        btn_layout = QHBoxLayout()
        self.create_btn = QPushButton("Create")
        self.update_btn = QPushButton("Update")
        self.delete_btn = QPushButton("Delete")
        btn_layout.addWidget(self.create_btn)
        btn_layout.addWidget(self.update_btn)
        btn_layout.addWidget(self.delete_btn)
        main_layout.addLayout(btn_layout)

        # Table view
        self.table = QTableView()
        self.table_model = ItemTableModel([])
        self.table.setModel(self.table_model)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.setMinimumHeight(200)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setVisible(False)
        main_layout.addWidget(self.table)

        # Connect signals
        self.create_btn.clicked.connect(self.open_create_dialog)
        self.update_btn.clicked.connect(self.open_update_dialog)
        self.delete_btn.clicked.connect(self.delete_item)
        # connect selection after model is set
        self.table.selectionModel().currentChanged.connect(self.on_table_selection)

        # Load initial data
        self.refresh_items()

    def refresh_items(self):
        items = self.controller.list_items()
        self.table_model.setItems(items)

    def clear_form(self):
        # clear displayed details and selection
        self.title_display.setText("")
        self.desc_display.clear()
        self.category_display.setText("")
        self.priority_display.setText("")
        self.due_date_display.setText("")
        self.table.clearSelection()

    def show_error(self, msg: str):
        QMessageBox.critical(self, "Error", msg)

    def show_success(self, msg: str):
        QMessageBox.information(self, "Success", msg)

    def show_about(self):
        # Placeholder: replace with your actual name and NIM if provided
        info = (
            "Mini Project - PySide6\n"
            "Author: Mohammad Klisman Reynaldi\n"
            "NIM: F1D022063\n"
            "Ini adalah aplikasi manajemen tugas sederhana yang dibuat menggunakan PySide6. Anda dapat membuat, melihat, memperbarui, dan menghapus tugas dengan berbagai atribut seperti kategori, prioritas, dan tanggal jatuh tempo."
        )
        QMessageBox.information(self, "About", info)

    def open_create_dialog(self):
        dlg = ItemDialog(self)
        if dlg.exec() == QDialog.Accepted:
            data = dlg.get_data()
            if not data["title"]:
                self.show_error("Title is required")
                return
            self.controller.create_item(data["title"], data["description"], data["category"], data["priority"], data["due_date"])
            self.refresh_items()
            self.show_success("Item created")

    def open_update_dialog(self):
        idx = self.table.currentIndex().row()
        selected = self.table_model.getItemAt(idx)
        if not selected:
            self.show_error("Select an item to update")
            return
        dlg = ItemDialog(self, item=selected)
        if dlg.exec() == QDialog.Accepted:
            data = dlg.get_data()
            if not data["title"]:
                self.show_error("Title is required")
                return
            self.controller.update_item(selected.id, data["title"], data["description"], data["category"], data["priority"], data["due_date"])
            self.refresh_items()
            self.show_success("Item updated")

    # note: inline editable update flow removed; use dialog (open_update_dialog) for editing

    def delete_item(self):
        idx = self.table.currentIndex().row()
        selected = self.table_model.getItemAt(idx)
        if not selected:
            self.show_error("Select an item to delete")
            return
        reply = QMessageBox.question(self, "Confirm", f"Delete item '{selected.title}'?", QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.controller.delete_item(selected.id)
            self.refresh_items()
            self.clear_form()
            self.show_success("Item deleted")
    def on_table_selection(self, current, previous):
        row = current.row()
        item = self.table_model.getItemAt(row)
        if item:
            self.title_display.setText(item.title)
            self.desc_display.setPlainText(item.description)
            self.category_display.setText(item.category)
            self.priority_display.setText(str(item.priority))
            self.due_date_display.setText(item.due_date)
