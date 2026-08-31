#!/usr/bin/env python3
"""Generate a Goognu consulting invoice matching the July 2026 layout."""

from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

pdfmetrics.registerFont(TTFont("LiberationSans", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LiberationSans-Bold", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("LiberationSans-Italic", "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"))

PAGE_W, PAGE_H = letter  # 612 x 792

NAVY = (46 / 255, 80 / 255, 144 / 255)  # #2E5090
NEAR_BLACK = (26 / 255, 26 / 255, 26 / 255)  # #1A1A1A
GRAY = (85 / 255, 85 / 255, 85 / 255)  # #555555
ITEM = (51 / 255, 51 / 255, 51 / 255)  # #333333
WHITE = (1, 1, 1)
LINE_GRAY = (0.8, 0.8, 0.8)

LEFT = 54.1
RIGHT = 558.1
COL_NO_R = 84.0
COL_DESC_R = 348.0
COL_PRICE_R = 453.1


def top_y(y_from_top: float, font_name: str, size: float) -> float:
    """Convert a pymupdf top-of-glyph y to a reportlab baseline y."""
    face = pdfmetrics.getFont(font_name).face
    ascent = face.ascent / 1000.0 * size
    return PAGE_H - y_from_top - ascent


def set_fill(c, color):
    c.setFillColorRGB(*color)


def set_stroke(c, color):
    c.setStrokeColorRGB(*color)


def draw_text(c, text, x, y_from_top, font, size, color, align="left"):
    c.setFont(font, size)
    set_fill(c, color)
    y = top_y(y_from_top, font, size)
    if align == "right":
        c.drawRightString(x, y, text)
    else:
        c.drawString(x, y, text)


def hline(c, x1, x2, y_from_top, color, width):
    set_stroke(c, color)
    c.setLineWidth(width)
    y = PAGE_H - y_from_top
    c.line(x1, y, x2, y)


def vline(c, x, y1_from_top, y2_from_top, color, width):
    set_stroke(c, color)
    c.setLineWidth(width)
    c.line(x, PAGE_H - y1_from_top, x, PAGE_H - y2_from_top)


def rect_from_top(c, x0, y0_from_top, x1, y1_from_top, color):
    set_fill(c, color)
    c.rect(x0, PAGE_H - y1_from_top, x1 - x0, y1_from_top - y0_from_top, stroke=0, fill=1)


def generate(path: str) -> None:
    c = canvas.Canvas(path, pagesize=letter)
    c.setTitle("Invoice GN-2026-006")
    c.setAuthor("Goognu Pte. Ltd.")

    # Header — company
    draw_text(c, "Goognu Pte. Ltd.", 59.1, 57.6, "LiberationSans-Bold", 16, NEAR_BLACK)
    draw_text(c, "#1008, 193 Meyer Road", 59.1, 77.8, "LiberationSans", 10, GRAY)
    draw_text(c, "Singapore 437981", 59.1, 90.3, "LiberationSans", 10, GRAY)
    draw_text(c, "UEN: 202616418E", 59.1, 102.8, "LiberationSans", 10, GRAY)

    # Header — invoice meta (right-aligned to 553.1)
    draw_text(c, "INVOICE", 553.0, 57.8, "LiberationSans-Bold", 24, NAVY, align="right")
    draw_text(c, "Invoice #: GN-2026-006", 553.1, 88.9, "LiberationSans", 10, GRAY, align="right")
    draw_text(c, "Date: August 31, 2026", 553.1, 101.4, "LiberationSans", 10, GRAY, align="right")

    hline(c, 54.0, 557.95, 140.75, NAVY, 0.25)

    # Bill to
    draw_text(c, "BILL TO:", 59.1, 154.2, "LiberationSans-Bold", 10, NAVY)
    draw_text(c, "Birdeye Inc.", 59.1, 167.7, "LiberationSans-Bold", 11, NEAR_BLACK)
    draw_text(c, "2479 E Bayshore Rd #188, Palo Alto, CA 94303, United States", 59.1, 181.4, "LiberationSans", 10, GRAY)

    # Table header
    header_top, header_bot = 224.2, 240.55
    rect_from_top(c, 54.1, header_top, 83.95, header_bot, NAVY)
    rect_from_top(c, 84.0, header_top, 347.95, header_bot, NAVY)
    rect_from_top(c, 348.0, header_top, 453.05, header_bot, NAVY)
    rect_from_top(c, 453.1, header_top, 558.05, header_bot, NAVY)

    draw_text(c, "NO", 62.4, 227.6, "LiberationSans-Bold", 9, WHITE)
    draw_text(c, "ITEMS AND DESCRIPTION", 89.1, 227.6, "LiberationSans-Bold", 9, WHITE)
    draw_text(c, "UNIT PRICE", 448.1, 227.6, "LiberationSans-Bold", 9, WHITE, align="right")
    draw_text(c, "TOTAL", 553.2, 227.6, "LiberationSans-Bold", 9, WHITE, align="right")

    # Line item (wrapped description, matching original wrap)
    draw_text(c, "1", 66.3, 244.0, "LiberationSans", 10, ITEM)
    draw_text(
        c,
        "AI Strategy & Technology Consulting Services - August 1-",
        89.1,
        244.0,
        "LiberationSans",
        10,
        ITEM,
    )
    draw_text(c, "31, 2026", 89.1, 255.5, "LiberationSans", 10, ITEM)
    draw_text(c, "$ 33,000.00", 448.1, 244.0, "LiberationSans", 10, ITEM, align="right")
    draw_text(c, "$ 33,000.00", 553.1, 244.0, "LiberationSans", 10, ITEM, align="right")

    # Table grid
    row_top, row_mid, row_bot = 224.25, 240.65, 269.75
    hline(c, 54.05, 558.15, row_top, LINE_GRAY, 0.1)
    hline(c, 54.15, 558.05, row_mid, LINE_GRAY, 0.1)
    hline(c, 54.05, 558.15, row_bot, LINE_GRAY, 0.1)
    vline(c, 54.1, 224.2, 269.8, LINE_GRAY, 0.1)
    vline(c, 84.0, 224.3, 269.7, LINE_GRAY, 0.1)
    vline(c, 348.0, 224.3, 269.7, LINE_GRAY, 0.1)
    vline(c, 453.1, 224.3, 269.7, LINE_GRAY, 0.1)
    vline(c, 558.1, 224.2, 269.8, LINE_GRAY, 0.1)

    # Totals
    draw_text(c, "SUBTOTAL", 448.1, 290.8, "LiberationSans-Bold", 10, GRAY, align="right")
    draw_text(c, "$ 33,000.00", 553.1, 290.8, "LiberationSans", 10, ITEM, align="right")
    hline(c, 348.0, 558.0, 306.15, LINE_GRAY, 0.1)
    draw_text(c, "TAX", 448.1, 309.6, "LiberationSans-Bold", 10, GRAY, align="right")
    draw_text(c, "$ 0.00", 553.1, 309.6, "LiberationSans", 10, ITEM, align="right")
    hline(c, 348.0, 558.0, 324.95, LINE_GRAY, 0.1)

    total_top, total_bot = 324.9, 343.55
    rect_from_top(c, 348.0, total_top, 452.95, total_bot, NAVY)
    rect_from_top(c, 453.0, total_top, 557.95, total_bot, NAVY)
    draw_text(c, "TOTAL DUE", 448.1, 328.3, "LiberationSans-Bold", 11, WHITE, align="right")
    draw_text(c, "$ 33,000.00", 553.1, 328.3, "LiberationSans-Bold", 11, WHITE, align="right")

    # Notes
    draw_text(c, "NOTES:", 54.1, 371.6, "LiberationSans-Bold", 10, NAVY)
    draw_text(
        c,
        "Payment for AI Strategy & Technology Consulting services to support Birdeye Inc. for the period of August 1-31, ",
        54.1,
        388.1,
        "LiberationSans",
        10,
        GRAY,
    )
    draw_text(c, "2026.", 54.1, 399.6, "LiberationSans", 10, GRAY)
    draw_text(c, "Thank you for your business!", 54.1, 415.1, "LiberationSans-Italic", 10, GRAY)

    hline(c, 54.0, 557.95, 436.35, LINE_GRAY, 0.1)

    # Bank details
    draw_text(c, "Bank ACH / Wire Details:", 54.1, 454.4, "LiberationSans-Bold", 10, NAVY)
    draw_text(c, "Bank: Standard Chartered Bank (Singapore) Limited", 54.1, 469.9, "LiberationSans-Bold", 10, GRAY)
    draw_text(c, "Account Number: 7897243873", 54.1, 483.4, "LiberationSans-Bold", 10, GRAY)
    draw_text(c, "SWIFT Code: SCBLSG22", 54.1, 496.9, "LiberationSans-Bold", 10, GRAY)
    draw_text(c, "Account Name: Goognu Pte. Ltd.", 54.1, 510.4, "LiberationSans-Bold", 10, GRAY)

    c.showPage()
    c.save()


if __name__ == "__main__":
    generate("/workspace/Invoice_August_2026_Goognu.pdf")
    print("wrote /workspace/Invoice_August_2026_Goognu.pdf")
