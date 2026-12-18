import unittest
from base64_file_tool import encode_bytes, decode_text
class T(unittest.TestCase):
    def test_roundtrip(self):
        data = bytes(range(256))
        self.assertEqual(decode_text(encode_bytes(data)), data)
if __name__ == "__main__": unittest.main()
