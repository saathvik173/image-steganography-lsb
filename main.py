
import argparse

from steganography import encode, decode, image_info


BANNER = r"""
==================================================
          IMAGE STEGANOGRAPHY TOOL
==================================================
       Hide Messages. Reveal Information.
                LSB Technique
==================================================
"""


def main():

    parser = argparse.ArgumentParser(
        prog="steg",
        description=BANNER + "\nA Python-based image steganography utility.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
EXAMPLES:

  Encode a message:
    python main.py encode input.png "Hello World" encoded.png

  Decode a message:
    python main.py decode encoded.png

  View image information:
    python main.py info input.png

  Display version:
    python main.py --version

==================================================
"""
    )

    parser.add_argument(
        "--version",
        action="version",
        version="Image Steganography Tool v1.0"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        title="AVAILABLE COMMANDS",
        metavar="COMMAND"
    )

    # ENCODE
    encode_parser = subparsers.add_parser(
        "encode",
        help="Hide a secret message inside an image.",
        description="Embed a secret text message into an image."
    )

    encode_parser.add_argument(
        "image",
        help="Path to the original image."
    )

    encode_parser.add_argument(
        "message",
        help="Secret message to hide."
    )

    encode_parser.add_argument(
        "output",
        help="Path for the output PNG image."
    )

    # DECODE
    decode_parser = subparsers.add_parser(
        "decode",
        help="Extract a hidden message from an image.",
        description="Retrieve the hidden text from an encoded image."
    )

    decode_parser.add_argument(
        "image",
        help="Path to the encoded image."
    )

    # IMAGE INFO
    info_parser = subparsers.add_parser(
        "info",
        help="Display image information and capacity.",
        description="View basic image details and estimated capacity."
    )

    info_parser.add_argument(
        "image",
        help="Path to the image."
    )

    args = parser.parse_args()

    try:

        if args.command == "encode":
            print("\n[+] Encoding message...")
            encode(args.image, args.message, args.output)

        elif args.command == "decode":
            print("\n[+] Extracting hidden message...")
            decode(args.image)

        elif args.command == "info":
            image_info(args.image)

        else:
            parser.print_help()

    except Exception as error:
        print(f"\n[ERROR] {error}")


if __name__ == "__main__":
    main()
