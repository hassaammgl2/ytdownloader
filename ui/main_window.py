from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLineEdit, QPushButton, QListWidget, QLabel, 
    QComboBox, QProgressBar, QSystemTrayIcon, QMenu,
    QCheckBox, QFileDialog, QGroupBox, QListWidgetItem,
    QApplication
)
from PySide6.QtGui import QIcon, QAction, QPalette, QColor
from PySide6.QtCore import Qt, QSize
from ui.download_item import DownloadItemWidget
from workers.download_worker import DownloadWorker
from ui.settings_dialog import SettingsDialog
from ui.history_window import HistoryWindow
from core.config_manager import ConfigManager
from core.history_manager import HistoryManager
import yt_dlp
import os

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("YouTube Downloader")
        self.setMinimumSize(900, 650)
        self.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), "..", "assets", "icon.png")))
        
        # Central widget
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)
        self.layout.setSpacing(10)
        self.layout.setContentsMargins(15, 15, 15, 15)
        
        self.setup_ui()
        
        # Managers
        self.config = ConfigManager()
        self.history = HistoryManager()
        
        # Apply initial theme
        self.apply_theme()

    def apply_theme(self):
        theme = self.config.get("theme_mode")
        if theme == "Dark":
            self.setStyle("Fusion")
            palette = QPalette()
            palette.setColor(QPalette.Window, QColor(53, 53, 53))
            palette.setColor(QPalette.WindowText, Qt.white)
            palette.setColor(QPalette.Base, QColor(25, 25, 25))
            palette.setColor(QPalette.AlternateBase, QColor(53, 53, 53))
            palette.setColor(QPalette.ToolTipBase, Qt.white)
            palette.setColor(QPalette.ToolTipText, Qt.white)
            palette.setColor(QPalette.Text, Qt.white)
            palette.setColor(QPalette.Button, QColor(53, 53, 53))
            palette.setColor(QPalette.ButtonText, Qt.white)
            palette.setColor(QPalette.BrightText, Qt.red)
            palette.setColor(QPalette.Link, QColor(42, 130, 218))
            palette.setColor(QPalette.Highlight, QColor(42, 130, 218))
            palette.setColor(QPalette.HighlightedText, Qt.black)
            QApplication.instance().setPalette(palette)
        else:
            QApplication.instance().setPalette(QApplication.style().standardPalette())

    def setup_ui(self):
        # Title Header
        title_label = QLabel("YouTube Video Downloader")
        font = title_label.font()
        font.setPointSize(18)
        font.setBold(True)
        title_label.setFont(font)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(title_label)

        # Input Area Group
        input_group = QGroupBox("Add Download")
        input_layout = QVBoxLayout()
        
        url_row = QHBoxLayout()
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("Enter YouTube URL (Video, Playlist, or Channel)...")
        self.paste_btn = QPushButton("Paste Clipboard")
        self.paste_btn.setFixedWidth(120)
        
        url_row.addWidget(self.url_input)
        url_row.addWidget(self.paste_btn)
        
        options_row = QHBoxLayout()
        
        self.format_combo = QComboBox()
        self.format_combo.addItems(["Video + Audio", "Audio Only (MP3)", "Audio Only (M4A)"])
        
        self.res_combo = QComboBox()
        self.res_combo.addItems(["Best Available", "4K (2160p)", "1440p", "1080p", "720p", "480p", "360p"])
        
        self.add_btn = QPushButton("Add to Queue")
        self.add_btn.setFixedWidth(120)

        options_row.addWidget(QLabel("Format:"))
        options_row.addWidget(self.format_combo)
        options_row.addWidget(QLabel("Resolution:"))
        options_row.addWidget(self.res_combo)
        options_row.addStretch()
        options_row.addWidget(self.add_btn)

        input_layout.addLayout(url_row)
        input_layout.addLayout(options_row)
        input_group.setLayout(input_layout)
        
        self.layout.addWidget(input_group)
        
        # Download Queue
        queue_group = QGroupBox("Download Queue")
        queue_layout = QVBoxLayout()
        self.queue_list = QListWidget()
        queue_layout.addWidget(self.queue_list)
        queue_group.setLayout(queue_layout)
        
        self.layout.addWidget(queue_group)
        
        # Global Controls using Groups
        controls_layout = QHBoxLayout()
        
        # App Controls Group
        app_group = QGroupBox("App Controls")
        app_layout = QHBoxLayout()
        
        self.settings_btn = QPushButton("Settings")
        self.history_btn = QPushButton("History")
        self.toggle_theme_btn = QPushButton("Dark/Light Mode")
        
        app_layout.addWidget(self.settings_btn)
        app_layout.addWidget(self.history_btn)
        app_layout.addWidget(self.toggle_theme_btn)
        app_group.setLayout(app_layout)
        
        # Queue Actions Group
        queue_action_group = QGroupBox("Queue Actions")
        queue_action_layout = QHBoxLayout()
        
        self.start_all_btn = QPushButton("Start All")
        self.stop_all_btn = QPushButton("Stop All")
        self.clear_completed_btn = QPushButton("Clear Completed")
        
        queue_action_layout.addWidget(self.start_all_btn)
        queue_action_layout.addWidget(self.stop_all_btn)
        queue_action_layout.addWidget(self.clear_completed_btn)
        queue_action_group.setLayout(queue_action_layout)
        
        # Add groups to main controls layout
        controls_layout.addWidget(app_group)
        controls_layout.addWidget(queue_action_group)
        # controls_layout.addStretch() # Groups usually take care of spacing, or we can add stretch between them if needed

        
        self.layout.addLayout(controls_layout)
        
        # Status Bar
        self.status_bar = self.statusBar()
        self.status_bar.showMessage("Ready")
        
        # Connect signals
        self.paste_btn.clicked.connect(self.paste_from_clipboard)
        self.add_btn.clicked.connect(self.add_download)
        self.settings_btn.clicked.connect(self.open_settings)
        self.history_btn.clicked.connect(self.open_history)
        self.toggle_theme_btn.clicked.connect(self.toggle_theme)
        self.start_all_btn.clicked.connect(self.start_all_downloads)
        self.stop_all_btn.clicked.connect(self.stop_all_downloads)
        self.clear_completed_btn.clicked.connect(self.clear_completed)
        
    def paste_from_clipboard(self):
        clipboard = QApplication.clipboard()
        text = clipboard.text()
        if text:
            self.url_input.setText(text)

    def add_download(self):
        url = self.url_input.text().strip()
        if not url:
            return
            
        # Create a list item
        item = QListWidgetItem(self.queue_list)
        item_widget = DownloadItemWidget(url, title=url) # Use URL as title initially
        item.setSizeHint(item_widget.sizeHint())
        
        self.queue_list.addItem(item)
        self.queue_list.setItemWidget(item, item_widget)
        
        self.start_download(url, item_widget)
        self.url_input.clear()

    def start_download(self, url, widget):
        fmt_index = self.format_combo.currentIndex()
        if fmt_index == 0: # Video + Audio
            fmt = 'bestvideo+bestaudio/best'
        else: # Audio Only
            fmt = 'bestaudio/best'
            
        options = {
            'format': fmt,
            'outtmpl': os.path.join(self.config.get("download_path"), '%(title)s.%(ext)s'), 
            'noplaylist': True, 
        }
        
        if fmt_index == 1: # MP3
            options['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }]
        elif fmt_index == 2: # M4A
             options['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'm4a',
                'preferredquality': '192',
            }]

        worker = DownloadWorker(url, options)
        widget.worker = worker 
        
        # Connect signals using lambda to pass widget
        worker.progress.connect(lambda d: self.handle_progress(d, widget))
        worker.finished.connect(lambda: self.on_download_finished(widget, url, fmt))
        worker.download_error.connect(lambda e: widget.set_status(f"Error: {e}"))
        
        widget.set_status("Downloading...")
        worker.start()
        
    def on_download_finished(self, widget, url, fmt):
        widget.set_status("Finished")
        # Save to history
        # Note: We ideally need the filename title, which is available in progress hook or result
        # For now, using the title from the widget
        self.history.add_entry(
            url, 
            widget.title_label.text(), 
            self.config.get("download_path"),
            fmt
        )

    def open_settings(self):
        dialog = SettingsDialog(self)
        if dialog.exec():
            self.apply_theme() # Re-apply theme if changed

    def open_history(self):
        self.history_window = HistoryWindow()
        self.history_window.show()

    def toggle_theme(self):
        current = self.config.get("theme_mode")
        new_theme = "Dark" if current == "Light" else "Light"
        self.config.set("theme_mode", new_theme)
        self.apply_theme()

    def start_all_downloads(self):
        # Retrieve items from queue and start if not running
        # Complex to re-trigger if already added, but for now assuming user just wants to start pending
        pass # The current architecture starts downloads immediately upon addition. 
             # To support this properly, we'd need to add items in a 'Pending' state first.
             # Given the current flow, "Start All" might be redundant or we change flow to 'Queued' state.
             # Let's leaving it as is: if items failed or stopped, maybe restart them?
             # For this task, I'll implement a restart for items in 'Error' or 'Stopped' state?
        for i in range(self.queue_list.count()):
            item = self.queue_list.item(i)
            widget = self.queue_list.itemWidget(item)
            if widget and hasattr(widget, 'worker') and not widget.worker.isRunning():
                 # We would need to recreate worker as threads can't be restarted
                 self.start_download(widget.url, widget) # Requires storing URL in widget

    def stop_all_downloads(self):
        for i in range(self.queue_list.count()):
            item = self.queue_list.item(i)
            widget = self.queue_list.itemWidget(item)
            if widget and hasattr(widget, 'worker') and widget.worker.isRunning():
                widget.worker.terminate() # Force terminate for now as we don't have graceful cancel in worker yet
                widget.set_status("Stopped")

    def clear_completed(self):
        for i in range(self.queue_list.count() - 1, -1, -1):
            item = self.queue_list.item(i)
            widget = self.queue_list.itemWidget(item)
            if widget and widget.status_label.text() == "Finished":
                self.queue_list.takeItem(i)
        
    def handle_progress(self, d, widget):
        if d['status'] == 'downloading':
            p = d.get('_percent_str', '0%').replace('%','')
            try:
                percent = float(p)
            except:
                percent = 0
            widget.update_progress(
                percent, 
                d.get('_speed_str', 'N/A'), 
                d.get('_eta_str', 'N/A')
            )
            
            # Update title if available
            if 'info_dict' in d and 'title' in d['info_dict']:
                 pass # Title usually set at start or extraction
            
        elif d['status'] == 'finished':
             widget.set_status("Processing logic...")
