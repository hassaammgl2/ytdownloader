from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QComboBox, QFileDialog, 
    QMessageBox
)
from core.config_manager import ConfigManager
import os

class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Settings")
        self.setMinimumWidth(400)
        self.config = ConfigManager()
        
        self.layout = QVBoxLayout(self)
        
        # Download Path Section
        path_layout = QHBoxLayout()
        path_label = QLabel("Download Path:")
        self.path_input = QLineEdit()
        self.path_input.setText(self.config.get("download_path"))
        self.browse_btn = QPushButton("Browse")
        
        path_layout.addWidget(path_label)
        path_layout.addWidget(self.path_input)
        path_layout.addWidget(self.browse_btn)
        
        self.layout.addLayout(path_layout)
        
        # Theme Section
        theme_layout = QHBoxLayout()
        theme_label = QLabel("Theme Mode:")
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Light", "Dark"])
        self.theme_combo.setCurrentText(self.config.get("theme_mode"))
        
        theme_layout.addWidget(theme_label)
        theme_layout.addWidget(self.theme_combo)
        theme_layout.addStretch()
        
        self.layout.addLayout(theme_layout)
        
        # Buttons
        btn_layout = QHBoxLayout()
        self.save_btn = QPushButton("Save")
        self.cancel_btn = QPushButton("Cancel")
        
        btn_layout.addStretch()
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.cancel_btn)
        
        self.layout.addStretch()
        self.layout.addLayout(btn_layout)
        
        # Connections
        self.browse_btn.clicked.connect(self.browse_path)
        self.save_btn.clicked.connect(self.save_settings)
        self.cancel_btn.clicked.connect(self.reject)

    def browse_path(self):
        directory = QFileDialog.getExistingDirectory(self, "Select Download Directory", self.path_input.text())
        if directory:
            self.path_input.setText(directory)

    def save_settings(self):
        path = self.path_input.text()
        if not os.path.exists(path):
             QMessageBox.critical(self, "Error", "The selected download path does not exist.")
             return
        if not os.path.isdir(path):
             QMessageBox.critical(self, "Error", "The selected path is not a directory.")
             return
             
        self.config.set("download_path", path)
        self.config.set("theme_mode", self.theme_combo.currentText())
        
        QMessageBox.information(self, "Success", "Settings saved successfully.")
        self.accept()
