import re

VIDEO_REGEX = re.compile(
    r'(https?://)?(www\.)?instagram\.com/(reel|p|tv)/[\w-]+/?'
)
AUDIO_REGEX = re.compile(
    r'(https?://)?(www\.)?instagram\.com/(reels/audio|music)/[\w-]+/?'
)

def is_valid_instagram_url(url: str) -> bool:
    """Verilen URL'in geçerli bir Instagram video/reel URL'i olup olmadığını kontrol eder."""
    return bool(VIDEO_REGEX.match(url) or AUDIO_REGEX.match(url))

def is_audio_url(url: str) -> bool:
    """Verilen URL'in bir Instagram audio/music sayfası olup olmadığını kontrol eder."""
    return bool(AUDIO_REGEX.match(url))
