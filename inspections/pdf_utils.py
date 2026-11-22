
from io import BytesIO

from PIL import Image as PILImage

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image as PDFImage,
    PageBreak,
    KeepTogether,
)


def build_normal_images_pdf(inspection):
    """
    Generate a PDF containing every NORMAL image
    belonging to the given inspection.
    """

    normal_images = inspection.images.filter(
        predicted_class="NORMAL"
    ).order_by("id")

    if not normal_images.exists():
        raise ValueError("No NORMAL images are available for this inspection.")

    pdf_buffer = BytesIO()

    document = SimpleDocTemplate(
        pdf_buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=20 * mm,
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "PDFTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=18,
        spaceAfter=12,
    )

    heading_style = ParagraphStyle(
        "ImageHeading",
        parent=styles["Heading2"],
        fontSize=11,
        textColor=colors.HexColor("#2457A7"),
        spaceAfter=6,
    )

    normal_style = styles["Normal"]

    story = []

    # Inspection details
    story.append(
        Paragraph("NORMAL IMAGE REPORT", title_style)
    )

    story.append(
        Paragraph(
            f"<b>Inspection ID:</b> {inspection.id}",
            normal_style,
        )
    )

    story.append(
        Paragraph(
            f"<b>Product:</b> {inspection.product}",
            normal_style,
        )
    )

    story.append(
        Paragraph(
            f"<b>Inspector:</b> {inspection.inspector.username}",
            normal_style,
        )
    )

    story.append(
        Paragraph(
            f"<b>Inspection Date:</b> "
            f"{inspection.created_at.strftime('%d-%m-%Y %H:%M')}",
            normal_style,
        )
    )

    story.append(
        Paragraph(
            f"<b>Total NORMAL images:</b> {normal_images.count()}",
            normal_style,
        )
    )

    story.append(Spacer(1, 12))

    # Add each NORMAL image to the PDF
    for index, image_record in enumerate(normal_images, start=1):

        with PILImage.open(image_record.image.path) as original:
            converted = original.convert("RGB")

            image_buffer = BytesIO()
            converted.save(
                image_buffer,
                format="JPEG",
                quality=90,
            )
            image_buffer.seek(0)

            image_width, image_height = converted.size

        max_width = 170 * mm
        max_height = 105 * mm

        scale = min(
            max_width / image_width,
            max_height / image_height,
        )

        display_width = image_width * scale
        display_height = image_height * scale

        image_heading = Paragraph(
            f"Image {index} — NORMAL",
            heading_style,
        )

        confidence_text = (
            f"Confidence: {image_record.confidence:.2f}%"
            if image_record.confidence is not None
            else "Confidence: Not available"
        )

        probability_text = (
            f"Defect probability: "
            f"{image_record.defect_probability:.2f}%"
            if image_record.defect_probability is not None
            else "Defect probability: Not available"
        )

        image_details = Paragraph(
            f"{confidence_text} &nbsp; | &nbsp; {probability_text}",
            normal_style,
        )

        pdf_image = PDFImage(
            image_buffer,
            width=display_width,
            height=display_height,
        )

        story.append(
            KeepTogether([
                image_heading,
                image_details,
                Spacer(1, 6),
                pdf_image,
                Spacer(1, 16),
            ])
        )

        # Keep the report readable: two images per page.
        if index % 2 == 0 and index != normal_images.count():
            story.append(PageBreak())

    def add_page_number(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 9)
        canvas.drawCentredString(
            A4[0] / 2,
            10 * mm,
            f"Page {doc.page}",
        )
        canvas.restoreState()

    document.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number,
    )

    pdf_buffer.seek(0)
    return pdf_buffer
