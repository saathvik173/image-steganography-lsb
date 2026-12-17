
# Image Steganography Tool

A Python-based image steganography tool that uses the **Least Significant Bit (LSB)** technique to hide secret text messages inside images and retrieve them through a Command Line Interface (CLI).

## 1. Project Overview

Steganography is the practice of hiding information inside ordinary files so that the existence of the information is not immediately noticeable.

This project implements image-based steganography using the LSB algorithm. It modifies the least significant bits of RGB pixel values to embed text messages into images with minimal visual changes.

The application supports encoding, decoding, and viewing basic image information through terminal commands.

## 2. Objectives

- Understand the fundamentals of image steganography.
- Implement the Least Significant Bit (LSB) algorithm.
- Hide text messages inside image files.
- Retrieve hidden messages from encoded images.
- Develop a simple command-line interface using Python.

## 3. Features

- **Encode:** Hide a secret text message inside an image.
- **Decode:** Extract a hidden message from an encoded image.
- **Image Info:** Display image dimensions, format, and estimated message capacity.
- **CLI:** Execute operations using simple terminal commands.
- **PNG Output:** Save encoded images in PNG format to preserve hidden pixel data.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| Pillow | Image processing and pixel manipulation |
| LSB Algorithm | Hiding and extracting messages |
| Argparse | Command-line argument handling |

## 5. Project Structure

```text
Image-Steganography/
│
├── main.py
├── steganography.py
├── README.md
├── input.png
└── encoded.png
```

### File Description

- `main.py` – Handles command-line arguments and executes the requested operations.
- `steganography.py` – Contains the core encoding, decoding, and image information functions.
- `README.md` – Project documentation.
- `input.png` – Original image used for encoding.
- `encoded.png` – Image containing the hidden message.

## 6. Installation & Setup

### Prerequisites

- Python 3 installed on your system.
- pip package manager.

### Install Dependencies

Install Pillow using:

```bash
python -m pip install pillow
```

No additional external libraries are required.

## 7. Command Line Usage

Run the application from the project directory using the following commands.

### Display Help

```bash
python main.py --help
```

Displays available commands and usage instructions.

### Display Version

```bash
python main.py --version
```

Displays the current application version.

### Encode a Message

```bash
python main.py encode input.png "Hello World" encoded.png
```

Hides the specified message inside the input image and saves the resulting image.

### Decode a Message

```bash
python main.py decode encoded.png
```

Extracts and displays the hidden message.

### Display Image Information

```bash
python main.py info input.png
```

Displays image properties and estimated message capacity.

## 8. Working Principle – LSB Steganography

The project uses the Least Significant Bit technique.

Each pixel in an RGB image contains three colour channels:

- Red
- Green
- Blue

Each channel has an 8-bit value.

The algorithm replaces the least significant bit of these channel values with the binary bits of the secret message.

For example:

Original pixel channel:

```text
10110110
```

Modified pixel channel:

```text
10110111
```

Only the final bit changes, resulting in a very small modification to the pixel value.

During decoding, the program reads the least significant bits and reconstructs the original text message.

A delimiter (`#####`) is used to identify the end of the hidden message.

## 9. Limitations

- PNG format is recommended for encoded images.
- JPEG compression can destroy hidden information by modifying pixel values.
- The current implementation supports basic ASCII text.
- The message is not encrypted; steganography hides its existence but does not guarantee confidentiality.
- The image must have sufficient pixel capacity to store the message.

## 10. Future Improvements

- Implement password-based message encryption.
- Support Unicode and a wider range of characters.
- Improve message capacity handling.
- Add stronger validation and error handling.
- Support additional image formats where lossless pixel preservation is possible.

## 11. Conclusion

This project demonstrates the implementation of image steganography using Python and the Least Significant Bit algorithm.

It provides a simple way to embed and retrieve secret text messages inside images through a command-line interface while demonstrating fundamental concepts of information hiding and image processing.
