from PySide6.QtCore import QThread, Signal, QObject
from core.downloader import VideoDownloader
import traceback

class DownloadWorker(QThread):
    # Signals to communicate with the UI
    progress = Signal(dict)      # Emits the progress dictionary from yt-dlp
    finished = Signal()          # Emits when download is complete
    download_error = Signal(str) # Emits error message if runs into exception
    log = Signal(str)            # Emits log messages

    def __init__(self, url, options):
        super().__init__()
        self.url = url
        self.options = options
        self._is_cancelled = False
        self.downloader = VideoDownloader()

    def run(self):
        self._is_cancelled = False
        try:
            # We can define a simplified hook that checks for cancellation
            # yt-dlp doesn't have a direct 'cancel' method during download easily, 
            # but we can try to raise an error or check status in the hook.
            
            self.downloader.download(
                self.url, 
                self.options, 
                progress_hook=self.progress_hook,
                logger=self
            )
            
            if not self._is_cancelled:
                self.finished.emit()
            
        except Exception as e:
            # yt-dlp might raise DownloadError
            if not self._is_cancelled:
                self.download_error.emit(str(e))
                self.log.emit(traceback.format_exc())

    def progress_hook(self, d):
        if self._is_cancelled:
            raise Exception("Download Cancelled") # This stops yt-dlp
            
        if d['status'] == 'downloading':
            # We can process the dictionary to make it safer for UI or just pass it raw
            self.progress.emit(d)
        elif d['status'] == 'finished':
            self.progress.emit(d)

    def cancel(self):
        self._is_cancelled = True
        
    # Logger interface for yt-dlp
    def debug(self, msg):
        if not msg.startswith('[debug] '):
            self.log.emit(msg)

    def warning(self, msg):
        self.log.emit(f"Warning: {msg}")

    def error(self, msg):
        self.log.emit(f"Error: {msg}")
