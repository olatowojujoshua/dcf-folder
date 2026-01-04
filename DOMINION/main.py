from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
import os


def write_text_on_image(
    image_path,
    output_image_path,
    text,
    position,
    font_path,
    font_size,
    text_color,
    date_text,
    date_position,
    sign_path,
    name,
    name_path,
    name_font_size,
):
    # Open an image file
    with Image.open(image_path) as image:
        # Initialize the drawing context
        draw = ImageDraw.Draw(image)

        # Load fonts
        name_font = ImageFont.truetype(name_path, name_font_size)
        font = ImageFont.truetype(font_path, font_size)
        sign_font = ImageFont.truetype(sign_path, font_size)

        # Draw the signature text and date text
        draw.text(position, text, font=sign_font, fill=text_color)
        draw.text(date_position, date_text, font=font, fill=text_color)

        # Calculate text size and position for centering the NAME
        text_bbox = name_font.getbbox(name)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        image_width, image_height = image.size

        # Center the name horizontally, fixed y-position
        text_position = ((image_width - text_width) / 2, 1480)

        draw.text(text_position, name, font=name_font, fill=text_color)

        # Save the edited image
        image.save(output_image_path)


def convert_image_to_pdf(image_paths, pdf_path):
    pdf = FPDF(unit="mm")

    for index, image_path in enumerate(image_paths):
        with Image.open(image_path) as img:
            width, height = img.size

        # Convert pixels to mm (assuming 72 DPI for the image)
        width_mm = width * 25.4 / 72
        height_mm = height * 25.4 / 72

        if index == 0:
            # Create the PDF with the same size as the first image
            pdf = FPDF(unit="mm", format=(width_mm, height_mm))

        # Add a page and put the image on it
        pdf.add_page()
        pdf.image(image_path, x=0, y=0, w=width_mm, h=height_mm)

    # Output the PDF to a file
    pdf.output(pdf_path)
    print(f"PDF saved as {pdf_path}")


if __name__ == "__main__":
    # Folder label for this batch
    folder = "London"

    # These files should be in the SAME folder as main.py
    input_image_path = "dca_cert.jpg"
    font_path = "DancingScript-SemiBold.ttf"
    sign_path = "DancingScript-SemiBold.ttf"
    name_path = "NotoSans-SemiBold.ttf"

    # Text parameters
    text = "Ivie Ibodje"                 # signature text
    date_text = "Dec 28th, 2025"
    position = (2485, 1965)          # signature position
    date_position = (665, 1965)      # date position
    font_size = 65
    text_color = "rgb(45, 74, 138)"
    name_font_size = 100

    names = [
        "Martins Okpako",

    ]

    # Create output folders if they don't exist
    jpeg_folder = f"DCA CERTS/{folder}/jpeg"
    pdf_folder = f"DCA CERTS/{folder}/pdf"
    os.makedirs(jpeg_folder, exist_ok=True)
    os.makedirs(pdf_folder, exist_ok=True)

    image_paths = []

    # Output PDF path
    output_pdf_path = f"{pdf_folder}/{folder}.pdf"

    # Write text on image for each name
    for name in names:
        output_image_path = f"{jpeg_folder}/{name}.jpg"
        write_text_on_image(
            input_image_path,
            output_image_path,
            text,
            position,
            font_path,
            font_size,
            text_color,
            date_text,
            date_position,
            sign_path,
            name,
            name_path,
            name_font_size,
        )
        image_paths.append(output_image_path)

    # Convert all edited images to a single PDF
    convert_image_to_pdf(image_paths, output_pdf_path)
