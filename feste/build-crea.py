#!/usr/bin/env python3
"""Genera crea-biglietto.html da crea-biglietto.src.html, con tutte le immagini incorporate.

Le immagini incorporate rendono la pagina un file unico: si apre anche da file://,
si pubblica copiando un solo file, e il canvas si può esportare senza errori di sicurezza.
Uso: python3 feste/build-crea.py   (serve ImageMagick)
"""
import base64, json, pathlib, subprocess

qui = pathlib.Path(__file__).resolve().parent
MIME = {"png": "image/png", "jpg": "image/jpeg", "webp": "image/webp", "svg": "image/svg+xml"}

def data_uri(percorso, larghezza=None, formato=None):
    percorso = pathlib.Path(percorso)
    formato = formato or percorso.suffix.lstrip(".").replace("jpeg", "jpg")
    if larghezza:  # ridimensiona per tenere la pagina leggera
        dati = subprocess.run(["magick", str(percorso), "-resize", f"{larghezza}x{larghezza}>", "-quality", "85", f"{formato}:-"],
                              check=True, capture_output=True).stdout
    else:
        dati = percorso.read_bytes()
    return f"data:{MIME[formato]};base64," + base64.b64encode(dati).decode()

img = {
    "logo": data_uri(qui / "img/logo-pulito.png", 200, "png"),
    "copertina": data_uri(qui / "img/copertina-libro.jpg", 600, "jpg"),
    "hector": data_uri(qui / "img/hector-primo-piano.jpg", 900, "jpg"),
    "tray": data_uri(qui / "export/sticker-whatsapp/tray_96x96.png"),
}
for f in sorted((qui / "img/personaggi").glob("*.webp")):
    img["p-" + f.stem] = data_uri(f)
for f in sorted((qui / "img/addobbi").glob("*.svg")):
    img["a-" + f.stem] = data_uri(f)
for f in sorted((qui / "img/oggetti").glob("*.webp")):
    img["o-" + f.stem] = data_uri(f, 360)
for f in sorted((qui / "export/sticker-whatsapp").glob("0*.webp")):
    img["s-" + f.stem] = data_uri(f)

src = (qui / "crea-biglietto.src.html").read_text(encoding="utf-8")
src = src.replace('"__IMMAGINI__"', json.dumps(img))
(qui / "crea-biglietto.html").write_text(src, encoding="utf-8")
print("Scritto", qui / "crea-biglietto.html", f"({len(src)//1024} KB, {len(img)} immagini)")
