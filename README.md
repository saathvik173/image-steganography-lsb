
# Image Steganography using LSB

A simple Python mini project that hides secret text messages inside images and retrieves them using the Least Significant Bit (LSB) technique.

## Project Objective

To demonstrate how information can be hidden inside an ordinary image without visibly changing its appearance.

## Features

- Hide text messages inside images.
- Extract hidden messages from encoded images.
- Save the encoded image as a new PNG file.
- Simple command-line interface.

## Technologies Used

- Python 3
- Pillow
- LSB (Least Significant Bit) Algorithm

## How It Works

1. The input image is opened and converted to RGB.
2. The secret message is converted into binary.
3. Each binary bit is stored in the least significant bit of an RGB channel.
4. The modified image is saved as a new PNG file.
5. During decoding, the program reads the hidden bits and reconstructs the original message.

## Installation

Install the required Pillow library:

```bash
python -m pip install pillow
```

## Project Structure

```text
Image-Steganography/
├── steganography.py
├── README.md
├── input.png
└── encoded.png
```

## How to Run

### Encode a message

```bash
python steganography.py encode input.png "Hello, this is my secret message" encoded.png
```

### Decode a message

```bash
python steganography.py decode encoded.png
```

Expected output:

```text
Hidden message: Hello, this is my secret message
```

## Project Screenshots

### Original Input Image

![Input Image](input.png)

### Encoded Image

![Encoded Image](encoded.png)

## Limitations

- PNG format is recommended for encoded images.
- JPEG compression can destroy hidden information.
- The current implementation supports basic ASCII text.
- Messages are not encrypted; this project demonstrates information hiding rather than secure encryption.

## Conclusion

This project demonstrates the basic concept of image steganography using the LSB algorithm and Python. It shows how secret messages can be embedded into image pixel data and retrieved later.
