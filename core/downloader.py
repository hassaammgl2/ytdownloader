import yt_dlp
import os

class VideoDownloader:
    def __init__(self):
        pass

    def get_info(self, url):
        """
        Get video information without downloading.
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            return ydl.extract_info(url, download=False)

    def download(self, url, options, progress_hook=None, logger=None):
        """
        Download the video/playlist with the given options.
        
        options: dict of yt-dlp options
        progress_hook: callback function for progress updates
        """
        ydl_opts = options.copy()
        
        # Ensure progress hooks are a list
        if progress_hook:
            ydl_opts['progress_hooks'] = [progress_hook]
            
        if logger:
            ydl_opts['logger'] = logger

        # Basic default options if not provided
        if 'outtmpl' not in ydl_opts:
            ydl_opts['outtmpl'] = '%(title)s.%(ext)s'
            
        # Ensure we don't block too much on network issues
        ydl_opts.setdefault('nocheckcertificate', True)
        ydl_opts.setdefault('ignoreerrors', True)
        ydl_opts.setdefault('no_warnings', True)
        
        # Audio extraction / Format handling logic could be pre-processed here or passed in 'options'
        # For now, we assume 'options' contains the correct 'format' string or postprocessors.

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            code = ydl.download([url])
            return code
