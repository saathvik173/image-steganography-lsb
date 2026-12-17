
from PIL import Image


def encode(image_path, message, output_path):
    image = Image.open(image_path).convert("RGB")
    pixels = list(image.getdata())

    # Add delimiter to identify the end of the message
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


def image_info(image_path):
    from PIL import Image

    image = Image.open(image_path)

    width, height = image.size
    capacity = (width * height * 3) // 8

    print("\n--- IMAGE INFORMATION ---")
    print("File:", image_path)
    print("Format:", image.format)
    print("Dimensions:", width, "x", height)
    print("Total pixels:", width * height)
    print("Maximum message capacity:", capacity - 5, "bytes")
    print("-------------------------")
