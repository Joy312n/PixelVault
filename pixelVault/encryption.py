def encrypt(data, key):
    return bytes(
        data[i] ^ ord(key[i % len(key)])
        for i in range(len(data))
    )


def decrypt(data, key):
    return encrypt(data, key)  # XOR is symmetric