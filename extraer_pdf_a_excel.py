"""Extrae nombre, codigo y precio de cada producto de un PDF y los guarda en Excel.

Uso:  python extraer_pdf_a_excel.py catalogo_muestra.pdf productos.xlsx
Hace dos cosas ademas de extraer: valida cada fila (codigo y precio con formato
correcto) y deja una hoja "Revision" con lo que hay que mirar a mano.
"""
import re
import sys

import pdfplumber
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

CODIGO = re.compile(r"^[A-Z]{2}-\d{3,6}$")
PRECIO = re.compile(r"^\$?\s*([\d,]+\.\d{2})$")


def extraer(ruta_pdf):
    """Devuelve (filas_ok, filas_a_revisar) leyendo las tablas de todas las paginas."""
    ok, revisar = [], []
    with pdfplumber.open(ruta_pdf) as pdf:
        for n_pag, pagina in enumerate(pdf.pages, start=1):
            for tabla in pagina.extract_tables():
                for fila in tabla[1:]:  # salta el encabezado
                    nombre, codigo, precio = [(c or "").strip() for c in (fila + [None] * 3)[:3]]
                    m = PRECIO.match(precio)
                    if nombre and CODIGO.match(codigo) and m:
                        ok.append((nombre, codigo, float(m.group(1).replace(",", ""))))
                    else:
                        revisar.append((n_pag, nombre, codigo, precio))
    return ok, revisar


def guardar(ok, revisar, ruta_xlsx):
    wb = Workbook()
    ws = wb.active
    ws.title = "Productos"
    ws.append(["Product name", "Code", "Price (USD)"])
    for celda in ws[1]:
        celda.font = Font(bold=True, color="FFFFFF", name="Arial")
        celda.fill = PatternFill("solid", fgColor="1F3A5F")
        celda.alignment = Alignment(horizontal="center")
    for fila in ok:
        ws.append(fila)
    for fila in ws.iter_rows(min_row=2):
        fila[2].number_format = "$#,##0.00"
    for col, ancho in zip("ABC", (34, 14, 14)):
        ws.column_dimensions[col].width = ancho
    ws.freeze_panes = "A2"
    rev = wb.create_sheet("Revision")
    rev.append(["Page", "Name", "Code", "Price (as read)"])
    for fila in revisar:
        rev.append(fila)
    if not revisar:
        rev.append(["-", "No rows need review", "", ""])
    wb.save(ruta_xlsx)


if __name__ == "__main__":
    pdf_in, xlsx_out = (sys.argv + ["catalogo_muestra.pdf", "productos_extraidos.xlsx"][len(sys.argv) - 1:])[1:3]
    ok, revisar = extraer(pdf_in)
    guardar(ok, revisar, xlsx_out)
    print(f"{len(ok)} productos extraidos, {len(revisar)} filas para revisar -> {xlsx_out}")
