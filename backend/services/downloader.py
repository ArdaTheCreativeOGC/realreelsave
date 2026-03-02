import yt_dlp
import os
import uuid
import logging
from ..core.config import settings

logger = logging.getLogger(__name__)

class DownloaderService:
    def __init__(self):
        self.ydl_opts_base = {
            'quiet': True,
            'no_warnings': True,
            'outtmpl': os.path.join(settings.TEMP_DIR, '%(id)s.%(ext)s'),
            'restrictfilenames': True,
        }

    def get_video_info(self, url: str):
        """Video bilgilerini çeker."""
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts_base) as ydl:
                info = ydl.extract_info(url, download=False)
                return {
                    "id": info.get('id'),
                    "title": info.get('title'),
                    "thumbnail": info.get('thumbnail'),
                    "duration": info.get('duration'),
                    "uploader": info.get('uploader'),
                }
        except Exception as e:
            logger.error(f"Error fetching info: {e}")
            raise Exception("Video bilgileri alınamadı.")

    def download_media(self, url: str, format_type: str = "mp4"):
        """
        Medyayı indirir.
        format_type: 'mp4' (video) veya 'mp3' (ses)
        """
        file_id = str(uuid.uuid4())
        outtmpl = os.path.join(settings.TEMP_DIR, f"{file_id}.%(ext)s")
        
        ydl_opts = self.ydl_opts_base.copy()
        ydl_opts['outtmpl'] = outtmpl
        
        if format_type == "mp3":
            ydl_opts.update({
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            })
            final_filename = os.path.join(settings.TEMP_DIR, f"{file_id}.mp3")
        else:
            ydl_opts.update({
                'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            })
            final_filename = os.path.join(settings.TEMP_DIR, f"{file_id}.mp4")

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
                
            if os.path.exists(final_filename):
                return final_filename
            else:
                # Bazen yt-dlp farklı bir uzantı ile kaydedebilir, kontrol etmek gerekebilir
                # Şimdilik basit tutuyoruz.
                raise Exception("Dosya oluşturulamadı.")
                
        except Exception as e:
            logger.error(f"Download error: {e}")
            raise Exception(f"İndirme hatası: {str(e)}")

downloader = DownloaderService()
