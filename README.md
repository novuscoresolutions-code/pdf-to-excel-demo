# PDF Product Catalog to Excel

Turns a product catalog in PDF into a clean Excel file: one product per row, with separate columns for name, code and price. Every row is checked, and anything unclear goes to a "Revision" sheet instead of being guessed.

![Before and after](antes_despues.png)

> The catalog in this demo uses made-up data created for the portfolio. No real client data is included.

## What it does
- Reads the tables on every page of the PDF.
- Validates each row (code format, price format).
- Saves `productos_extraidos.xlsx` with a **Productos** sheet (formatted, frozen header) and a **Revision** sheet (rows to check by hand).

## How to use
```bash
pip install pdfplumber openpyxl reportlab
python crear_pdf_muestra.py                       # creates the sample catalog
python extraer_pdf_a_excel.py catalogo_muestra.pdf productos_extraidos.xlsx
```

## Files
| File | Purpose |
|---|---|
| `extraer_pdf_a_excel.py` | The extraction script |
| `crear_pdf_muestra.py` | Builds the sample PDF (demo data) |
| `catalogo_muestra.pdf` | Sample input |
| `productos_extraidos.xlsx` | Sample output |

## Notes
Scanned PDFs (images) need OCR first; rows read that way are always listed for review.

---

# De catálogo PDF a Excel (resumen en español)

Convierte un catálogo de productos en PDF en un Excel limpio: un producto por fila, con columnas separadas para nombre, código y precio. Cada fila se valida y lo dudoso va a una hoja "Revision" en lugar de adivinarse. Los datos de la demo son inventados. Los PDF escaneados requieren OCR primero.
