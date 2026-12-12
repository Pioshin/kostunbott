#!/usr/bin/env bash
# Esporta in PNG/WebP tutti i biglietti e gli sticker di kit.html.
# Uso: bash feste/render.sh   (serve chromium e ImageMagick)
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
OUT="$DIR/export"
mkdir -p "$OUT/social" "$OUT/sticker-whatsapp"
URL="file://$DIR/kit.html"

shot() { # id larghezza altezza file
  chromium --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --allow-file-access-from-files --default-background-color=00000000 \
    --virtual-time-budget=3000 --window-size="$2,$3" --screenshot="$4" "$URL#$1" >/dev/null 2>&1
}

shot natale-post     1080 1350 "$OUT/social/01_natale_post_instagram_facebook_1080x1350.png"
shot natale-story    1080 1920 "$OUT/social/02_natale_storia_reel_1080x1920.png"
shot capodanno-post  1080 1350 "$OUT/social/03_capodanno_post_instagram_facebook_1080x1350.png"
shot capodanno-story 1080 1920 "$OUT/social/04_capodanno_storia_reel_1080x1920.png"
shot libro-sq        1080 1080 "$OUT/social/05_libro_regalo_quadrato_1080x1080.png"

for id in stk-01-logo-natale stk-02-azghebepnai stk-03-nosce stk-04-error404 stk-05-buon-36536 \
          stk-06-fallo stk-07-hector-babbo stk-08-terzo-tentativo stk-09-karma; do
  png="$OUT/sticker-whatsapp/${id#stk-}.png"
  shot "$id" 512 512 "$png"
  # WhatsApp: 512x512 WebP trasparente, sotto i 100 KB
  magick "$png" -quality 82 -define webp:lossless=false "${png%.png}.webp"
done
# icona del pacchetto (tray) 96x96
magick "$OUT/sticker-whatsapp/01-logo-natale.png" -resize 96x96 "$OUT/sticker-whatsapp/tray_96x96.png"
echo "Fatto: $OUT"
