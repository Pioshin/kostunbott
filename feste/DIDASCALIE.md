# Kit Feste Kostunbott · 36535 → 36536

Il marchio Kostunbott (Terrax) augura buone feste ai suoi clienti e follower. Voce in-world nei testi principali; il libro compare come "il romanzo di Hector" in coda.
Link da usare: https://kostunbott.com (nelle storie: adesivo Link; nei post Instagram: "link in bio").

File in `export/social/` (PNG) e `export/sticker-whatsapp/` (WebP 512×512 + PNG). Per rigenerare: `bash feste/render.sh`. Per modificare i testi: `feste/kit.html` (aperto senza `#` mostra tutto in galleria).

## Calendario suggerito
| Data | File | Dove |
|---|---|---|
| 15–20 dic | 05_libro_regalo_quadrato | Post IG + FB (idea regalo) |
| 18–23 dic | 02_natale_storia | Storia IG/FB, adesivo Link a kostunbott.com |
| 24–25 dic | 01_natale_post | Post IG + FB |
| 28–30 dic | 04_capodanno_storia | Storia IG/FB (propositi) |
| 31 dic | 03_capodanno_post | Post IG + FB, poi storia a mezzanotte |
| Tutto il periodo | sticker | WhatsApp, gruppi lettori |

## Didascalie

**01 · Natale (post)**
Il Torneo Mondiale di Disappunto si vince con 72 ore di espressione immutabile. Il Natale, per fortuna, ne richiede meno.
Da tutto lo staff Kostunbott: buone feste, Terrax. Controllate le tasche, qualcosa c'è.
🎄 Come ha vinto il suo KK1 Hector Starborne lo racconta *Galactic Powder Ephemera* (link in bio).
#Kostunbott #NosceTeIpsumBaby #GalacticPowder #BuonNatale #Fantascienza #LibriDaRegalare

**02 · Natale (storia)** — testo sull'adesivo Link: `IL REGALO PER LE TASCHE`

**03 · Capodanno (post)**
36535 → 36536. Un altro anno dalla Secessione Spaziale.
Istruzioni per la mezzanotte: giubbotto in mano, tutti insieme, AZGHEBEPNAI!
Se sentite un *pop* idraulico e un fischio da merlo stonato, è tutto regolare.
Chi ha letto *Galactic Powder Ephemera* sa perché. Chi non l'ha letto: link in bio.
#Kostunbott #Capodanno #GalacticPowder #Azghebepnai

**04 · Capodanno (storia)** — sondaggio IG sopra il modulo: «Quale proposito manterrai?» · `L'EULA` / `Il libro`

**05 · Libro regalo (quadrato)**
Il KK1 «Disappunto» è esaurito. Non si vende: si vince.
La storia di come l'ha vinto, invece, entra sotto qualsiasi albero.
📦 *Galactic Powder Ephemera* di Angelo Raffaele Vita, su kostunbott.com.
#LibriDaRegalare #Fantascienza #RomanzoItaliano #Kostunbott

*Nota per Facebook:* lì i link nel testo funzionano, quindi al posto di "link in bio" incollare https://kostunbott.com.

## Sticker WhatsApp
9 sticker: logo con cappello, AZGHEBEPNAI!, Nosce te ipsum baby!, ERROR 404 REGALO NOT FOUND, BUON 36536, SE NON LO SAI FALLO!, Hector «HO-HO… NO.», AUGURI INVIATI al terzo tentativo, REGALO PAGATO in crediti karmici. Icona pacchetto: `tray_96x96.png`.

Come usarli:
- **Il modo più rapido (WhatsApp Web/Desktop):** in una chat, icona emoji → Sticker → "Crea" → carica il PNG. Diventa subito uno sticker, e chi lo riceve può salvarlo nei preferiti.
- **Pacchetto da distribuire:** app gratuita "Sticker Maker" (Android/iOS): nuovo pacchetto "Kostunbott Feste", importare i 9 WebP e `tray_96x96.png`, "Aggiungi a WhatsApp". Da lì si può condividere il link del pacchetto ai follower.

## «La tua foto qui»: crea il tuo biglietto
`crea-biglietto.html` è una pagina unica (tutte le immagini incorporate, ~1,3 MB). Ogni follower:
1. sceglie uno dei 5 modelli (Buon Natale, Il regalo è nelle tasche, Buon 36536, Propositi 36536, Sotto l'albero), in post 4:5 o storia 9:16;
2. carica la sua foto (resta sul dispositivo, nessun invio), la sposta e la ingrandisce;
3. aggiunge personaggi del libro accanto a sé, dalle foto dei post Instagram: Hector, Sheila Mornin, Sheila col libro, Cynthia, Joyl Cond-Horr, Kenla Quilah, Hal Seldon, Ripley Foster, Asimov Kress, Nikola Galilei, Vespera Valmont, Krell, PenJokEn, Hector nei cavi. Si spostano, ingrandiscono, specchiano; «dentro la foto» li taglia sul bordo della cornice. Per toglierli: la ✕ rossa sul personaggio selezionato, il pulsante «Togli», o la ✕ nell'elenco «Nel biglietto» sotto l'anteprima;
4. aggiunge addobbi (18: cappello di Babbo Natale, cappello da elfo, corna e naso da renna, barba, occhiali «36536», cappellino e stelle filanti, calici, regalo, albero, pallina K, stella, campanelle, agrifoglio, fiocco di neve, bastoncino, pupazzo di neve), oggetti del catalogo Kostunbott (giubbotti KK2/KK3, PEARWatch, badge Omni-Corp, multiutensile e fondina Nexus, cavetto, pendolo, maglietta e toppe) e i 9 sticker. Ogni elemento si specchia con il pulsante turchese ⇄ sulla foto o con «⇄ Specchia»;
5. firma («Auguri da …») e scarica il PNG, o lo condivide dal telefono.

In fondo alla pagina c'è la sezione **Sticker WhatsApp**: ogni sticker si scarica in PNG o WebP (o si condivide dal telefono), e «Scarica tutti (.zip)» dà il pacchetto completo con PNG, WebP, icona e istruzioni.

Si può mettere sul sito come pagina nascosta (es. kostunbott.com/biglietto) e lanciarla con un post: «Fatti una foto con Cynthia. Tagga #Kostunbott: i più disappuntati finiscono nelle nostre storie.»
Per cambiarla: modificare `crea-biglietto.src.html` e rigenerare con `python3 feste/build-crea.py`. I personaggi scontornati sono in `img/personaggi/` (originali nelle cartelle `media/originali` dei post in `P_AUTHOR_PLATFORM/instagram/posts/`, più Cynthia, Joyl e PenJokEn da ~/Downloads/Ephemera e ~/Downloads/GPE): per aggiungerne uno basta un WebP trasparente lì e una riga in `PERSONAGGI` nel sorgente. Gli addobbi sono SVG in `img/addobbi/` (lista `ADDOBBI`, con la posizione iniziale); gli oggetti sono i prodotti di `assets/` scontornati in `img/oggetti/` (lista `OGGETTI`).

## Lancio del generatore su Instagram
Indirizzo corto: **https://kostunbott.com/biglietto** (porta a `feste/crea-biglietto.html`). Hashtag della campagna: **#KostunbottFeste**.

**Carosello** (file in `export/carosello/`, 1080×1350): 01 esempio Natale con Cynthia · 02 esempio Capodanno con Sheila · 03 «Crea il tuo biglietto» con la schermata · 04 sticker WhatsApp.

Didascalia:
Quest'anno gli auguri li fate con noi.
Caricate una foto, chiamate accanto a voi Hector, Sheila, Cynthia o Krell, mettetevi corna da renna, barba e occhiali 36536. Scaricate il biglietto e mandatelo a chi volete.
Taggate @kostunbott con #KostunbottFeste: i biglietti più disappuntati finiscono nelle nostre storie.
🎄 Il generatore è gratis: link in bio (kostunbott.com/biglietto).
#Kostunbott #KostunbottFeste #GalacticPowder #BuonNatale #Fantascienza

**Storia** dello stesso giorno: slide 03 con adesivo Link a kostunbott.com/biglietto, testo `CREA IL TUO BIGLIETTO`.
**Reel** (15 s, registrazione dello schermo del telefono): scegli foto → aggiungi Sheila → cappello → ⇄ specchia → scarica.
**Poi, ogni giorno:** ricondividere nelle storie i biglietti dei follower che taggano. Nei post del calendario aggiungere «Fai il tuo biglietto: link in bio».
Nota: niente premi in oggetti o denaro per il «biglietto più bello» senza le formalità dei concorsi a premi; la ricondivisione nelle storie va bene.
