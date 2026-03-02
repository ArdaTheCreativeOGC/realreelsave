import os

class Settings:
    PROJECT_NAME: str = "ReelSave API"
    TEMP_DIR: str = os.path.join(os.getcwd(), "temp_downloads")
    CLEANUP_INTERVAL: int = 600  # 10 dakika (saniye cinsinden)

settings = Settings()

# Temp klasörünü oluştur
os.makedirs(settings.TEMP_DIR, exist_ok=True)
