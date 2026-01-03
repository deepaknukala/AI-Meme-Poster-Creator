from PIL import Image, ImageDraw, ImageFont


def generate_meme(image_path, top_text, bottom_text):
    img = Image.open(image_path)
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("impact",     105)
    except:
        font = ImageFont.load_default()

    width, height = img.size

    # Top Text
    draw.text((130, 10), top_text.upper(), fill="white", font=font)

    # Bottom Text
    draw.text((150,  height - 110), bottom_text.upper(), fill="white", font=font)

    img.save(image_path)
