from PIL import Image

END = "1111111111111110"


def text_to_bits(text):
    return "".join(format(byte, "08b") for byte in text.encode("utf-8"))


def hide(input_path, message, output_path):
    image = Image.open(input_path).convert("RGB")
    bits = text_to_bits(message) + END
    values = bytearray(image.tobytes())

    if len(bits) > len(values):
        raise ValueError("Message is too long for this image")

    for i, bit in enumerate(bits):
        values[i] = (values[i] & 254) | int(bit)

    Image.frombytes("RGB", image.size, bytes(values)).save(output_path, "PNG")


def reveal(path):
    values = Image.open(path).convert("RGB").tobytes()
    bits = "".join(str(value & 1) for value in values)

    data = bytearray()
    for i in range(0, len(bits) - 15, 8):
        if bits[i:i + 16] == END:
            return data.decode("utf-8", errors="replace")
        data.append(int(bits[i:i + 8], 2))

    return "No hidden message found"


if __name__ == "__main__":
    choice = input("1) Hide  2) Reveal: ").strip()
    try:
        if choice == "1":
            source = input("Image to use: ").strip()
            message = input("Secret message: ")
            output = input("Save as (e.g. secret.png): ").strip()
            if not output.lower().endswith(".png"):
                output += ".png"
            hide(source, message, output)
            print("Done. Saved to", output)
        elif choice == "2":
            print("Message:", reveal(input("Image to read: ").strip()))
        else:
            print("Pick 1 or 2")
    except (OSError, ValueError) as error:
        print("Error:", error)
