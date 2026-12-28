# Steganography Tool

A small Python program that hides a secret text message inside an ordinary picture, and reads it back later.

## What is steganography?
Steganography is hiding the fact that a message exists. Encryption scrambles a message so it can't be read, but people can still see there's something there. Here, the picture looks normal, so there's little reason to suspect it.

## Features
- Hide a text message (including emojis) in an image
- Reveal the hidden message
- Errors for missing files or messages too long for the image

## Requirements
- Python 3
- Pillow, the library used to open and save images

```bash
pip install pillow
```

## Usage
Keep `stego.py` and your picture in the same folder, then run:

```bash
python stego.py
```

**To hide:** choose `1`, enter the picture's name (e.g. `dog.jpg`), type your message, then name the output (e.g. `family.png`).

**To reveal:** choose `2` and enter the output picture's name.

## How it works
Each pixel has three colour values (red, green, blue) from 0 to 255, and each is stored as 8 bits.

1. **Text to bits:** the message is encoded with UTF-8, and each byte becomes 8 bits. `A` becomes `01000001`.
2. **End marker:** `1111111111111110` is added so the program knows where to stop. Valid UTF-8 never contains this pattern's `11111111` byte, so your text can't trigger it early.
3. **Hiding:** each message bit replaces the last bit of one colour value. This changes the value by at most 1, which the eye won't notice.
4. **Revealing:** the program collects the last bit of every value, groups them into bytes, and stops at the marker.

## Functions
| Function | What it does |
|---|---|
| `text_to_bits` | Converts text to a string of 0s and 1s |
| `hide` | Writes those bits into the image and saves a PNG |
| `reveal` | Reads the bits back and decodes the message |

## Capacity
A picture holds about `width × height × 3 ÷ 8` bytes. A 500×500 image holds roughly 93,000 English characters.

## Limitations
- The output must be PNG. JPG compression destroys the hidden bits.
- Apps that compress photos also destroy them, so send the image as a file.
- Transparency is removed, because the image is converted to RGB.
- The message is **not encrypted**. Anyone who extracts the bits can read it.

## Future improvements
- Password encryption before hiding
- Command-line arguments
- A web version with Django

## Disclaimer
For learning and lawful use only.
