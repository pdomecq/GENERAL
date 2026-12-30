"""Versión en A4 para copisterías e imprentas rápidas.

Uso: python3 version_a4.py   (después de generar_libro.py)

El libro mide 168 × 240 mm, casi la misma proporción que un A4. Este script
amplía cada página hasta llenar el A4 (210 × 297 mm), sin rehacer nada.
Produce:
  De-donde-venimos-A4.pdf          → interior.
  De-donde-venimos-portada-A4.pdf  → la portada en color, para tapas impresas.
  De-donde-venimos-grabado-portada.pdf (200 × 300 mm) y
  De-donde-venimos-grabado-lomo.pdf (255 × 15 mm) → arte para el grabado en
      oro, con las medidas y la letra (Arial) de las plantillas de BachelorPrint.
"""
import subprocess
from pathlib import Path

import pymupdf

from cubierta import escudo_grabado
from generar_libro import CHROMIUM

AQUI = Path(__file__).resolve().parent
MM = 72 / 25.4
A4 = (210 * MM, 297 * MM)


def ampliar(origen, salida, recorte):
    """recorte(pagina) -> rectángulo de la página que llena el alto del A4."""
    src, out = pymupdf.open(origen), pymupdf.open()
    for i, pag in enumerate(src):
        r = recorte(pag)
        escala = A4[1] / r.height
        # se toma de la sangre lo poco que falta para llenar el ancho
        extra = (A4[0] / escala - r.width) / 2
        clip = pymupdf.Rect(r.x0 - extra, r.y0, r.x1 + extra, r.y1)
        nueva = out.new_page(width=A4[0], height=A4[1])
        nueva.show_pdf_page(nueva.rect, src, i, clip=clip, keep_proportion=False)
    out.set_metadata({"title": "De dónde venimos", "author": "Hermanos Domecq Vergara"})
    out.save(salida, garbage=4, deflate=True)
    print(f"{salida.name}: {out.page_count} páginas, 210 × 297 mm, ampliado al {escala * 100:.0f} %")


def grabar(nombre, ancho, alto, cuerpo):
    h, pdf = AQUI / f"grabado-{nombre}.html", AQUI / f"De-donde-venimos-grabado-{nombre}.pdf"
    h.write_text(f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
@page{{size:{ancho}mm {alto}mm;margin:0}}
html,body{{margin:0;background:#fff;color:#000}}
body{{width:{ancho}mm;height:{alto}mm;position:relative;overflow:hidden;text-align:center;
font-family:Arial,"Liberation Sans",sans-serif}}
p{{position:absolute;left:0;width:100%;margin:0;line-height:1;white-space:nowrap}}
.es{{position:absolute;left:0;width:100%}}.es svg{{width:72mm;height:auto;display:block;margin:0 auto}}
</style></head><body>{cuerpo}</body></html>""", encoding="utf-8")
    subprocess.run([CHROMIUM, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=5000", f"--print-to-pdf={pdf}", h.as_uri()],
                   check=True, capture_output=True, timeout=60)
    h.unlink()
    print(f"{pdf.name}: {ancho} × {alto} mm, {pymupdf.open(pdf).page_count} página")


def main():
    ampliar(AQUI / "De-donde-venimos-imprenta.pdf", AQUI / "De-donde-venimos-A4.pdf", lambda p: p.trimbox)
    # portada: a la derecha del pliego, con 20 mm de vuelta por fuera
    ampliar(AQUI / "De-donde-venimos-cubierta-impresa.pdf", AQUI / "De-donde-venimos-portada-A4.pdf",
            lambda p: pymupdf.Rect(p.rect.x1 - 188 * MM, 20 * MM, p.rect.x1 - 20 * MM, 260 * MM))
    grabar("portada", 200, 300, f"""
<p style="top:58mm;font-size:27pt;letter-spacing:.16em;text-indent:.16em">DE DÓNDE VENIMOS</p>
<p style="top:75mm;font-size:13pt;letter-spacing:.06em">Linaje y armas de los Domecq Vergara</p>
<div class="es" style="top:108mm">{escudo_grabado()}</div>
<p style="top:240mm;font-size:14pt;letter-spacing:.3em;text-indent:.3em">1264 · 2026</p>""")
    grabar("lomo", 255, 15, """
<p style="top:5.2mm;font-size:13pt;letter-spacing:.14em">DE DÓNDE VENIMOS &nbsp;&nbsp;·&nbsp;&nbsp; DOMECQ VERGARA</p>""")


if __name__ == "__main__":
    main()
