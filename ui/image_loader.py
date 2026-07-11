from PIL import Image, ImageTk, ImageDraw


def load_logo(path, size=(70, 70)):
    image = Image.open(path).convert("RGBA")
    image = image.resize(size)
    return ImageTk.PhotoImage(image)


def load_profile(path, size=(45, 45)):
    image = Image.open(path).convert("RGBA")
    image = image.resize(size)

    mask = Image.new("L", size, 0)

    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, size[0], size[1]), fill=255)

    image.putalpha(mask)

    return ImageTk.PhotoImage(image)