# from PIL import Image

# def encode_text_in_image(image_path, message, output_path):
#     img = Image.open(image_path)
#     img = img.convert('RGB')
#     pixels = img.load()
#     width, height = img.size

#     # Add delimiter and convert to binary
#     message += "#####"  # End marker
#     binary_message = ''.join(format(ord(char), '08b') for char in message)
#     if len(binary_message) > width * height * 3:
#         raise ValueError("Message too large for this image!")

#     msg_index = 0
#     for y in range(height):
#         for x in range(width):
#             r, g, b = pixels[x, y]
#             if msg_index < len(binary_message):
#                 r = (r & 0xFE) | int(binary_message[msg_index])
#                 msg_index += 1
#             if msg_index < len(binary_message):
#                 g = (g & 0xFE) | int(binary_message[msg_index])
#                 msg_index += 1
#             if msg_index < len(binary_message):
#                 b = (b & 0xFE) | int(binary_message[msg_index])
#                 msg_index += 1
#             pixels[x, y] = (r, g, b)
#             if msg_index >= len(binary_message):
#                 break
#         if msg_index >= len(binary_message):
#             break

#     img.save(output_path)
#     return output_path

# def decode_text_from_image(image_path):
#     img = Image.open(image_path)
#     img = img.convert('RGB')
#     pixels = img.load()
#     width, height = img.size

#     # Extract binary data
#     binary_message = ""
#     for y in range(height):
#         for x in range(width):
#             r, g, b = pixels[x, y]
#             binary_message += str(r & 1)
#             binary_message += str(g & 1)
#             binary_message += str(b & 1)

#     # Convert binary to text, stopping at delimiter
#     message = ""
#     delimiter = "00100011" * 5  # Binary for "#####"
#     for i in range(0, len(binary_message) - 40, 8):  # Step by 8, check ahead for delimiter
#         byte = binary_message[i:i+8]
#         if i + 40 <= len(binary_message) and binary_message[i:i+40] == delimiter:
#             break
#         message += chr(int(byte, 2))

#     return message.rstrip('#')  # Remove trailing delimiter characters




from PIL import Image

def encode_text_in_image(image_path, message, output_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    pixels = img.load()
    width, height = img.size

    # Append delimiter and convert message to binary
    message += "#####"
    binary_message = ''.join(format(ord(char), '08b') for char in message)

    if len(binary_message) > width * height * 3:
        raise ValueError("Message too large to encode in the provided image.")

    msg_index = 0
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            if msg_index < len(binary_message):
                r = (r & ~1) | int(binary_message[msg_index])
                msg_index += 1
            if msg_index < len(binary_message):
                g = (g & ~1) | int(binary_message[msg_index])
                msg_index += 1
            if msg_index < len(binary_message):
                b = (b & ~1) | int(binary_message[msg_index])
                msg_index += 1
            pixels[x, y] = (r, g, b)
            if msg_index >= len(binary_message):
                break
        if msg_index >= len(binary_message):
            break

    img.save(output_path)
    return output_path


def decode_text_from_image(image_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    pixels = img.load()
    width, height = img.size

    binary_message = ""
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            binary_message += str(r & 1)
            binary_message += str(g & 1)
            binary_message += str(b & 1)

    delimiter = "00100011" * 5  # binary for "#####"
    message = ""

    for i in range(0, len(binary_message) - 40, 8):
        byte = binary_message[i:i+8]
        if binary_message[i:i+40] == delimiter:
            break
        message += chr(int(byte, 2))

    return message
