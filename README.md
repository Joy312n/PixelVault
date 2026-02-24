# PixelVault

PixelVault is a Python-based image steganography tool designed to securely hide secret text messages inside RGB images. It goes beyond standard Least Significant Bit (LSB) steganography by incorporating text compression, symmetric encryption, and randomized bit placement.

## 🚀 Features

* **Data Compression**: Uses the `zlib` library to compress the secret text before embedding, allowing you to store larger messages in smaller images.
* **Symmetric Encryption**: Secures your message using XOR encryption. A secret key is required to both encrypt and decrypt the hidden data.
* **Randomized Pixel Embedding**: Instead of embedding data sequentially, PixelVault hashes your secret key using SHA-256 to seed a random number generator. This spreads the message bits randomly across the image's capacity, making the hidden payload highly resistant to visual or statistical detection.

## 📂 Project Structure

* `control.py`: The main entry point containing the interactive terminal prompts.
* `pixelVault/embedder.py`: Handles the logic for embedding the encrypted text into the image.
* `pixelVault/extractor.py`: Handles reading the image, extracting bits, and reconstructing the message.
* `pixelVault/compression.py`: Contains the `zlib` text compression and decompression functions.
* `pixelVault/encryption.py`: Contains the XOR encryption and decryption logic.
* `pixelVault/randomizer.py`: Generates the randomized pixel positions based on the secret key.

## 🛠️ Requirements

* Python 3.x
* `pillow` (Python Imaging Library)

## 📦 Installation

1. Clone the repository to your local machine.
2. Install the required dependency using pip:

```bash
pip install -r requirements.txt
```




## 💻 Usage

Start the interactive script by running:


```bash
python control.py
```

You will be prompted to choose between **Encoding (E)** or **Decoding (D)**.



## 🔐 Encoding a Message

To hide a message inside an image, type `E` and provide the required information:

```text
Do you want to (E)ncode or (D)ecode? E
Enter input image path (e.g. input.png): cover_image.png
Enter output image path (e.g. output.png): secret_image.png
Enter text to encode: This is a highly classified secret.
Enter secret key: mySuperSecretKey123
Encoding complete.
```

> ⚠️ **Note:**
> If the message is too large for the provided image's capacity, the program will raise a `ValueError`.
> Use a larger image or a shorter message.

---

## 🔓 Decoding a Message

To extract a hidden message from an image, type `D` and provide the exact secret key used during encoding:

```text
Do you want to (E)ncode or (D)ecode? D
Enter image path to decode: secret_image.png
Enter secret key: mySuperSecretKey123
Decoded message: This is a highly classified secret.
```

> ⚠️ **Note:**
> If you provide the wrong key, or if the image has been corrupted (for example, compressed using lossy formats like JPEG),
> the program will return some error.


---
