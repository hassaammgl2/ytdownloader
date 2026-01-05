from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, 
    QHeaderView, QPushButton, QHBoxLayout, QMenu, QApplication
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QCursor
from core.history_manager import HistoryManager
import sys
import os
import subprocess

class HistoryWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Download History")
        self.resize(800, 500)
        self.history_manager = HistoryManager()
        
        self.layout = QVBoxLayout(self)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Date", "Title", "URL", "Format", "Path"])
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self.show_context_menu)
        
        self.layout.addWidget(self.table)
        
        # Controls
        controls_layout = QHBoxLayout()
        self.refresh_btn = QPushButton("Refresh")
        self.clear_btn = QPushButton("Clear History")
        
        controls_layout.addStretch()
        controls_layout.addWidget(self.refresh_btn)
        controls_layout.addWidget(self.clear_btn)
        
        self.layout.addLayout(controls_layout)
        
        # Connections
        self.refresh_btn.clicked.connect(self.load_history)
        self.clear_btn.clicked.connect(self.clear_history)
        
        self.load_history()

    def load_history(self):
        history = self.history_manager.get_all()
        self.table.setRowCount(len(history))
        
        for i, entry in enumerate(history):
            self.table.setItem(i, 0, QTableWidgetItem(entry.get("date", "")))
            self.table.setItem(i, 1, QTableWidgetItem(entry.get("title", "")))
            self.table.setItem(i, 2, QTableWidgetItem(entry.get("url", "")))
            self.table.setItem(i, 3, QTableWidgetItem(entry.get("format", "")))
            self.table.setItem(i, 4, QTableWidgetItem(entry.get("file_path", "")))

    def clear_history(self):
        self.history_manager.clear_history()
        self.load_history()

    def show_context_menu(self, pos):
        item = self.table.itemAt(pos)
        if not item:
            return
            
        row = item.row()
        file_path_item = self.table.item(row, 4)
        url_item = self.table.item(row, 2)
        
        menu = QMenu()
        open_action = QAction("Open File", self)
        copy_url_action = QAction("Copy Link", self)
        
        open_action.triggered.connect(lambda: self.open_file(file_path_item.text()) if file_path_item else None)
        copy_url_action.triggered.connect(lambda: QApplication.clipboard().setText(url_item.text()) if url_item else None)
        
        menu.addAction(open_action)
        menu.addAction(copy_url_action)
        
        menu.exec(QCursor.pos())

    def open_file(self, path):
        if not path or not os.path.exists(path):
            return
            
        if sys.platform == 'win32':
            os.startfile(path)
        elif sys.platform == 'darwin':
            subprocess.call(('open', path))
        else:
            subprocess.call(('xdg-open', path))
