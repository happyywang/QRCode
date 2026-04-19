"""
QR-Code Generator mit Emoji-Logo in der Mitte.
Zeigt auf die GitHub Pages URL der Präsentationsseite.

Verwendung:
    1. GITHUB_PAGES_URL unten eintragen (nach GitHub Pages Setup)
    2. python generate_qr.py
    3. qrcode.png öffnen und in Präsentation einbinden
"""

from PIL import Image, ImageDraw, ImageFont
import qrcode
from qrcode.image.styledpil import StyledPilImage
import os
import sys

# ============================================================
#  URL HIER EINTRAGEN (nach GitHub Pages Aktivierung)
# ============================================================
GITHUB_PAGES_URL = "https://DEIN-USERNAME.github.io/DEIN-REPO/"
# ============================================================

EMOJI = "🎓"
OUTPUT_FILE = "qrcode.png"
EMOJI_FONT_PATH = r"C:\Windows\Fonts\seguiemj.ttf"


def render_emoji_image(emoji_char: str, size: int = 120) -> Image.Image:
    """Rendert ein Emoji als transparentes PIL RGBA-Bild."""
    canvas_size = size + 30
    img = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    if not os.path.exists(EMOJI_FONT_PATH):
        print(f"[!] Emoji-Font nicht gefunden: {EMOJI_FONT_PATH}")
        print("[!] Erstelle farbigen Fallback-Kreis...")
        return render_fallback_logo(canvas_size)

    font = ImageFont.truetype(EMOJI_FONT_PATH, size=size)

    # Exaktes Zentrieren per textbbox (Pillow 9.2+)
    bbox = draw.textbbox((0, 0), emoji_char, font=font, embedded_color=True)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]
    x = (canvas_size - text_w) / 2 - bbox[0]
    y = (canvas_size - text_h) / 2 - bbox[1]

    draw.text((x, y), emoji_char, font=font, embedded_color=True)

    # Transparente Ränder abschneiden
    bbox_crop = img.getbbox()
    if bbox_crop:
        img = img.crop(bbox_crop)

    return img


def render_fallback_logo(size: int) -> Image.Image:
    """Fallback: gelber Kreis mit schwarzem Rahmen."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    margin = 4
    draw.ellipse(
        [margin, margin, size - margin, size - margin],
        fill=(255, 215, 0, 255),
        outline=(50, 50, 50, 255),
        width=4,
    )
    return img


def generate_qr(url: str, logo: Image.Image, output_path: str) -> None:
    """Erstellt QR-Code mit eingebettetem Logo und speichert ihn."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # 30% Fehlerkorrektur für Logo
        box_size=12,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(
        image_factory=StyledPilImage,
        embedded_image=logo,
        embedded_image_ratio=0.28,  # 28% der QR-Breite — gut sichtbar, sicher scanbar
    )
    img.save(output_path)


def main() -> None:
    if "DEIN-USERNAME" in GITHUB_PAGES_URL:
        print("=" * 55)
        print("  BITTE URL EINTRAGEN!")
        print()
        print("  Oeffne generate_qr.py und trage deine")
        print("  GitHub Pages URL bei GITHUB_PAGES_URL ein.")
        print()
        print("  Beispiel:")
        print("  https://max-mustermann.github.io/praesentation/")
        print("=" * 55)
        sys.exit(1)

    url = GITHUB_PAGES_URL.rstrip("/") + "/"
    print(f"[*] Ziel-URL:       {url}")
    print(f"[*] Emoji:          {EMOJI}")
    print(f"[*] Rendere Logo ...")

    logo = render_emoji_image(EMOJI, size=120)

    print(f"[*] Erstelle QR-Code ...")
    generate_qr(url, logo, OUTPUT_FILE)

    print(f"[OK] Gespeichert:   {OUTPUT_FILE}")
    print()
    print("=" * 55)
    print(f"  QR-Code zeigt auf: {url}")
    print(f"  Binde '{OUTPUT_FILE}' in deine Praesentation ein.")
    print("=" * 55)


if __name__ == "__main__":
    main()
