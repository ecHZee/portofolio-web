"""Asset pipeline untuk web-portoo.
Trim margin putih gambar PDF, resize web-friendly, copy screenshot WA + portrait.
"""
import os, shutil
from PIL import Image, ImageChops

AUD = r"C:\Users\Hanif Zhafran\Downloads\Download Documents & Article & PPT\_audit_work"
WA  = r"C:\Users\Hanif Zhafran\Documents\Tugas2_Kuliah\Semester 8\Skripsi\assets"
FOTO = r"C:\Users\Hanif Zhafran\Documents\Tugas2_Kuliah\Dokumen Penting\Foto-Formal-Hanif"
OUT = r"C:\Users\Hanif Zhafran\Documents\Tugas2_Kuliah\VSCode\Web\web-portoo\src\assets"

def trim_white(img, pad=6, thresh=244):
    """Crop area putih di sekeliling konten."""
    rgb = img.convert("RGB")
    bg = Image.new("RGB", rgb.size, (255, 255, 255))
    diff = ImageChops.difference(rgb, bg)
    # anggap 'putih' jika semua channel >= thresh
    mask = diff.convert("L").point(lambda p: 0 if p < (255 - thresh) else 255, "1")
    bbox = mask.getbbox()
    if not bbox:
        return rgb
    x1, y1, x2, y2 = bbox
    x1, y1 = max(0, x1 - pad), max(0, y1 - pad)
    x2, y2 = min(rgb.width, x2 + pad), min(rgb.height, y2 + pad)
    return rgb.crop((x1, y1, x2, y2))

def process(src, dst, max_w=1600):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    img = Image.open(src)
    if img.mode == "RGBA":
        # flatten di atas putih agar trim bekerja
        bg = Image.new("RGB", img.size, (255, 255, 255))
        bg.paste(img, mask=img.split()[3])
        img = bg
    else:
        img = img.convert("RGB")
    img = trim_white(img)
    if img.width > max_w:
        ratio = max_w / img.width
        img = img.resize((max_w, int(img.height * ratio)), Image.LANCZOS)
    img.save(dst, "PNG", optimize=True)
    print(f"OK  {os.path.basename(dst):38s} {img.width}x{img.height}")

# --- 1. Gambar dari PDF (trim + resize) ---
pdf_assets = [
    (f"{AUD}/tl_images/p059_img018.png", "images/tadabburlens/confusion-matrix.png"),
    (f"{AUD}/tl_images/p056_img016.png", "images/tadabburlens/validation-curves.png"),
    (f"{AUD}/tl_images/p100_img112.png", "images/tadabburlens/detection-result.png"),
    (f"{AUD}/yy_images/p044_img008.png", "images/yoliyo/architecture.png"),
    (f"{AUD}/yy_images/p108_img074.png", "images/yoliyo/chatbot-workflow.png"),
    (f"{AUD}/yy_images/p126_img085.png", "images/yoliyo/admin-dashboard.png"),
    (f"{AUD}/tf_images/p089_img012.png", "images/tashkiflow/architecture.png"),
    (f"{AUD}/tf_images/p184_img049.png", "images/tashkiflow/ocr-bounding-box.png"),
    (f"{AUD}/tf_images/p189_img052.png", "images/tashkiflow/arbitration-engine.png"),
    (f"{AUD}/tf_images/p241_img094.png", "images/tashkiflow/result-screen.png"),
]
print("=== PDF images (trim+resize) ===")
for src, rel in pdf_assets:
    process(src, os.path.join(OUT, rel))

# --- 2. Screenshot WhatsApp TashkiFlow (copy as-is, jpg kecil) ---
wa_assets = [
    ("WhatsApp Image 2026-07-18 at 04.46.43.jpeg",        "images/tashkiflow/app-home.jpg"),
    ("WhatsApp Image 2026-07-18 at 04.46.44 (1).jpeg",    "images/tashkiflow/app-perspective.jpg"),
    ("WhatsApp Image 2026-07-18 at 04.46.45 (2).jpeg",    "images/tashkiflow/app-result-harakat.jpg"),
    ("WhatsApp Image 2026-07-18 at 04.46.45 (4).jpeg",    "images/tashkiflow/app-line-detail.jpg"),
    ("WhatsApp Image 2026-07-18 at 04.46.46 (1).jpeg",    "images/tashkiflow/app-history.jpg"),
    ("WhatsApp Image 2026-07-18 at 05.59.12.jpeg",        "images/tashkiflow/app-branding.jpg"),
]
print("=== WhatsApp screenshots ===")
for src, rel in wa_assets:
    dst = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(os.path.join(WA, src), dst)
    with Image.open(dst) as im:
        print(f"OK  {os.path.basename(rel):38s} {im.width}x{im.height}")

# --- 3. Portraits ---
portraits = [
    (os.path.join(FOTO, "foto_formal.jpg"),   "portraits/portrait-formal.jpg"),
    (os.path.join(FOTO, "DSC0466227.jpg"),    "portraits/portrait-seated.jpg"),
]
print("=== Portraits ===")
for src, rel in portraits:
    dst = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    img = Image.open(src).convert("RGB")
    if img.width > 1400:
        ratio = 1400 / img.width
        img = img.resize((1400, int(img.height * ratio)), Image.LANCZOS)
    img.save(dst, "JPEG", quality=85, optimize=True)
    print(f"OK  {os.path.basename(rel):38s} {img.width}x{img.height}")

print("\nDONE — semua asset siap di src/assets/")
