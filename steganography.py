
from PIL import Image
import sys


def encode(image_path, message, output_path):
    image = Image.open(image_path).convert("RGB")
    pixels = list(image.getdata())

    # Add a delimiter to identify the end of the message
    message += "#####"

    binary_message = ''.join(
        format(ord(char), '08b') for char in message
    )

    if len(binary_message) > len(pixels) * 3:
        raise ValueError("Message is too large for this image.")

    new_pixels = []
    bit_index = 0

    for pixel in pixels:
        r, g, b = pixel
        channels = [r, g, b]

        for i in range(3):
            if bit_index < len(binary_message):
                channels[i] = (
                    (channels[i] & 254) |
                    int(binary_message[bit_index])
                )
                bit_index += 1

        new_pixels.append(tuple(channels))

    image.putdata(new_pixels)
    image.save(output_path, "PNG")

    print("Message successfully hidden!")
    print("Saved as:", output_path)


def decode(image_path):
    image = Image.open(image_path).convert("RGB")

    binary_message = ""

    for pixel in image.getdata():
        for channel in pixel:
            binary_message += str(channel & 1)

    message = ""

    for i in range(0, len(binary_message), 8):
        byte = binary_message[i:i+8]

        if len(byte) < 8:
            break

        character = chr(int(byte, 2))
        message += character

        if message.endswith("#####"):
            print("Hidden message:", message[:-5])
            return

    print("No hidden message found.")


if __name__ == "__main__":

    if len(sys.argv) < 3:
        print("Usage:")
        print("Encode: python steganography.py encode input.png \"Secret\" encoded.png")
        print("Decode: python steganography.py decode encoded.png")
        sys.exit()

    operation = sys.argv[1]

    if operation == "encode":
        if len(sys.argv) != 5:
            print("Invalid encode command.")
            sys.exit(1)

        encode(sys.argv[2], sys.argv[3], sys.argv[4])

    elif operation == "decode":
        if len(sys.argv) != 3:
            print("Invalid decode command.")
            sys.exit(1)

        decode(sys.argv[2])

    else:
        print("Unknown operation.")
