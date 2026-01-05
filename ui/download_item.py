from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QProgressBar, QPushButton, QFrame
from PySide6.QtCore import Qt

class DownloadItemWidget(QWidget):
    def __init__(self, url, title="Getting Info..."):
        super().__init__()
        self.url = url
        self.worker = None # Reference to the worker thread
        
        # Main layout
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(5, 5, 5, 5)
        
        # Header (Title)
        self.title_label = QLabel(title)
        self.title_label.setStyleSheet("font-weight: bold;")
        self.layout.addWidget(self.title_label)
        
        # Progress Bar
        self.progress_bar = QProgressBar()
        self.layout.addWidget(self.progress_bar)
        
        # Info Row (Status, Speed, ETA)
        self.info_layout = QHBoxLayout()
        self.status_label = QLabel("Waiting...")
        self.details_label = QLabel("") 
        
        self.info_layout.addWidget(self.status_label)
        self.info_layout.addStretch()
        self.info_layout.addWidget(self.details_label)
        
        self.layout.addLayout(self.info_layout)
        
        # Divider
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        self.layout.addWidget(line)
        
    def update_progress(self, percent, speed, eta):
        self.progress_bar.setValue(int(percent))
        self.details_label.setText(f"Speed: {speed} | ETA: {eta}")

    def set_status(self, status):
        self.status_label.setText(status)
        if "Finished" in status:
            self.progress_bar.setValue(100)
            self.details_label.setText("")
