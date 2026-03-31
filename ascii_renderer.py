ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", " "]


def resize_image(image_frame, target_width=280):
    width, height = image_frame.size
    aspect_ratio = (height / float(width * 2.2))
    new_height = int(aspect_ratio * target_width)
    resized_image = image_frame.resize((target_width, new_height))
    return resized_image


def greyscale(image_frame):
    return image_frame.convert("L")


def pixels_to_ascii(image_frame):
    pixels = image_frame.getdata()
    characters = "".join([ASCII_CHARS[pixel // 25] for pixel in pixels])
    return characters


def frame_to_ascii(frame_array, target_width=280):
    from PIL import Image
    image = Image.fromarray(frame_array)
    ascii_chars = pixels_to_ascii(greyscale(resize_image(image, target_width)))
    pixel_count = len(ascii_chars)
    ascii_image = "\n".join(
        [ascii_chars[index:(index + target_width)] for index in range(0, pixel_count, target_width)]
    )
    return ascii_image
