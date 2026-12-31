"""Genera un catalogo PDF de MUESTRA con datos inventados (para la demo)."""
import random
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak

random.seed(7)
RANGOS = {"Hand Tools": (4, 45), "Power Tools": (35, 189), "Fasteners": (3, 19), "Safety Gear": (4, 32)}
CATEGORIAS = {
    "Hand Tools": ["Claw Hammer", "Adjustable Wrench", "Screwdriver Set", "Pliers", "Hacksaw", "Tape Measure", "Utility Knife", "Spirit Level"],
    "Power Tools": ["Cordless Drill", "Circular Saw", "Angle Grinder", "Jigsaw", "Orbital Sander", "Heat Gun"],
    "Fasteners": ["Wood Screws 100pk", "Machine Bolts 50pk", "Hex Nuts 200pk", "Wall Anchors 60pk", "Cable Ties 100pk", "Washers 150pk"],
    "Safety Gear": ["Safety Glasses", "Work Gloves", "Hard Hat", "Ear Defenders", "Dust Mask 10pk", "Knee Pads"],
}
estilo = getSampleStyleSheet()
doc = SimpleDocTemplate("catalogo_muestra.pdf", pagesize=A4, title="Sample Product Catalog (demo data)")
historia = []
n = 1
for i, (cat, items) in enumerate(CATEGORIAS.items()):
    historia.append(Paragraph(f"Demo Hardware Co. - Catalog 2026 - {cat}", estilo["Heading2"]))
    historia.append(Spacer(1, 8))
    filas = [["Product name", "Code", "Price (USD)"]]
    for nombre in items:
        codigo = f"{cat[:2].upper()}-{1000 + n * 7}"
        precio = round(random.uniform(*RANGOS[cat]), 2)
        filas.append([nombre, codigo, f"${precio:,.2f}"])
        n += 1
    t = Table(filas, colWidths=[260, 100, 90])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f3a5f")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("ALIGN", (2, 1), (2, -1), "RIGHT"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef2f7")]),
    ]))
    historia.append(t)
    historia.append(Spacer(1, 14))
    historia.append(Paragraph("Prices exclude tax. Sample data created for a portfolio demo.", estilo["Italic"]))
    if i < len(CATEGORIAS) - 1:
        historia.append(PageBreak())
doc.build(historia)
print("catalogo_muestra.pdf creado,", n - 1, "productos")
