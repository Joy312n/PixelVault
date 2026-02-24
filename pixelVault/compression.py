import zlib


def compress_text(text):
    return zlib.compress(text.encode())


def decompress_text(data):
    return zlib.decompress(data).decode()