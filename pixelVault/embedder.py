from PIL import Image
from .compression import compress_text
from .encryption import encrypt
from .randomizer import generate_positions


def embed_text(input_image, output_image, text, key):

    compressed = compress_text(text)
    encrypted = encrypt(compressed, key)

    length_bytes = len(encrypted).to_bytes(4, "big")
    payload = length_bytes + encrypted

    img = Image.open(input_image).convert("RGB")
    pixels = bytearray(img.tobytes())

    capacity = len(pixels)
    total_bits = len(payload) * 8

    if total_bits > capacity:
        raise ValueError("Message too large for this image.")

    indices = generate_positions(capacity, total_bits, key)

    bit_index = 0
    for byte in payload:
        for i in range(8):
            bit = (byte >> (7 - i)) & 1
            idx = indices[bit_index]
            pixels[idx] = (pixels[idx] & 254) | bit
            bit_index += 1

    new_img = Image.frombytes("RGB", img.size, bytes(pixels))
    new_img.save(output_image)