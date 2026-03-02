from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
import logging

from backend.core.config import settings
from backend.services.downloader import downloader
from backend.utils.validators import is_valid_instagram_url, is_audio_url
from backend.utils.cleanup import cleanup_temp_files

# Logging ayarları
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.PROJECT_NAME)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Geliştirme için tüm originler açık
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class URLRequest(BaseModel):
    url: str

@app.get("/")
def read_root():
    return {"message": "ReelSave API is running"}

@app.post("/api/info")
def get_info(request: URLRequest):
    if is_audio_url(request.url):
        raise HTTPException(
            status_code=400, 
            detail="Audio sayfası desteklenmiyor. Lütfen bu sesi kullanan bir Reel videosunun linkini girin."
        )

    if not is_valid_instagram_url(request.url):
        raise HTTPException(status_code=400, detail="Geçersiz Instagram Linki")
    
    try:
        info = downloader.get_video_info(request.url)
        return info
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/download")
def download_media(request: URLRequest, type: str = "mp4", background_tasks: BackgroundTasks = None):
    """
    type: 'mp4' veya 'mp3'
    """
    if is_audio_url(request.url):
        raise HTTPException(
            status_code=400, 
            detail="Audio sayfası desteklenmiyor. Lütfen bu sesi kullanan bir Reel videosunun linkini girin."
        )

    if not is_valid_instagram_url(request.url):
        raise HTTPException(status_code=400, detail="Geçersiz Instagram Linki")
    
    if type not in ["mp4", "mp3"]:
        raise HTTPException(status_code=400, detail="Geçersiz dosya tipi. 'mp4' veya 'mp3' olmalı.")

    try:
        # Cleanup işlemini her indirme isteğinde tetikle (veya cron ile yapılabilir)
        if background_tasks:
            background_tasks.add_task(cleanup_temp_files)
            
        file_path = downloader.download_media(request.url, format_type=type)
        filename = os.path.basename(file_path)
        
        return FileResponse(
            path=file_path,
            filename=filename,
            media_type="video/mp4" if type == "mp4" else "audio/mpeg"
        )
    except Exception as e:
        logger.error(f"Download endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
