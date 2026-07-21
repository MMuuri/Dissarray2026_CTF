import base64

raw = bytearray(base64.b64decode("LGVqcVNd0qLX3nXDMHD5KxmBwLQGJlNj8jlOPv2DlxKsO5dKMPd9Jg1gSgVUIS0fss5PvEhwrnOqzHTd0qUG0w=="))

raw[25] ^= ord('0') ^ ord('1')

print(base64.b64encode(raw).decode())
