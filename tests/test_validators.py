import unittest
from backend.utils.validators import is_audio_url, is_valid_instagram_url, AUDIO_REGEX, VIDEO_REGEX

class TestValidators(unittest.TestCase):
    def test_audio_url(self):
        url = "https://www.instagram.com/reels/audio/766347399816219"
        self.assertTrue(is_audio_url(url))
        self.assertTrue(is_valid_instagram_url(url))
        self.assertIsNotNone(AUDIO_REGEX.match(url))

    def test_audio_url_with_slash(self):
        url = "https://www.instagram.com/reels/audio/766347399816219/"
        self.assertTrue(is_audio_url(url))

    def test_audio_url_with_params(self):
        url = "https://www.instagram.com/reels/audio/766347399816219?igsh=MzRlODBiNWFlZA=="
        self.assertTrue(is_audio_url(url))

    def test_reel_url(self):
        url = "https://www.instagram.com/reel/C3aBCd_L1aB/"
        self.assertFalse(is_audio_url(url))
        self.assertTrue(is_valid_instagram_url(url))
        self.assertIsNotNone(VIDEO_REGEX.match(url))

    def test_invalid_url(self):
        url = "https://www.google.com"
        self.assertFalse(is_audio_url(url))
        self.assertFalse(is_valid_instagram_url(url))

if __name__ == '__main__':
    unittest.main()
