
from pixelVault.embedder import embed_text
from pixelVault.extractor import extract_text


def main():
    choice = input("Do you want to (E)ncode or (D)ecode? ").strip().upper()

    if choice == "E":
        input_img = input("Enter input image path(e.g. input.png): ")
        output_img = input("Enter output image path(e.g. output.png): ")
        text = input("Enter text to encode: ")
        key = input("Enter secret key: ")
        embed_text(input_img, output_img, text, key)
        print("Encoding complete.")

    elif choice == "D":
        output_img = input("Enter image path to decode: ")
        key = input("Enter secret key: ")
        message = extract_text(output_img, key)
        print("Decoded message:", message)


if __name__ == "__main__":
    main()