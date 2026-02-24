import hashlib
import random


def generate_positions(capacity, total_bits, key):
    try:
        seed = int(hashlib.sha256(key.encode()).hexdigest(), 16)
        rng = random.Random(seed)
        return rng.sample(range(capacity), total_bits)
    except:
        print('something wrong with image or key')
