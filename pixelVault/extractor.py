from PIL import Image
from .encryption import decrypt
from .compression import decompress_text
from .randomizer import generate_positions


def extract_text(image_path, key):

    img = Image.open(image_path)
    pixels = bytearray(img.tobytes())
    capacity = len(pixels)

    # First extract 32 bits for length
    length_indices = generate_positions(capacity, 32, key)

    length_value = 0
    for idx in length_indices:
        length_value = (length_value << 1) | (pixels[idx] & 1)

    message_length = length_value
    total_bits = 32 + message_length * 8

    indices = generate_positions(capacity, total_bits, key)

    encrypted = bytearray()
    bit_pointer = 32

    for _ in range(message_length):
        byte = 0
        for _ in range(8):
            idx = indices[bit_pointer]
            byte = (byte << 1) | (pixels[idx] & 1)
            bit_pointer += 1
        encrypted.append(byte)

    decrypted = decrypt(bytes(encrypted), key)

    try:
        return decompress_text(decrypted)
    except:
        return "Wrong key or corrupted image."