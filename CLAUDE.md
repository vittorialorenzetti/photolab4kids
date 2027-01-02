# PhotoLab4Kids — istruzioni per Claude

Sito del laboratorio di fotografia di Vittoria Lorenzetti (cugina di Alberto). Concept, struttura e immagini sono
nel `README.md`; punti aperti e cose da non pubblicare in `NOTE-INTERNE.md` (fuori da git).

- Sito statico in `docs/`, senza build. Anteprima: `node tools/serve.mjs` (porta 4321).
- Il materiale sorgente (PDF del libro, foto WhatsApp, `immagini-pdf/` con tutte le immagini estratte) sta nella
  cartella sopra il repo e non va committato.
- 🔒 Ritratti degli alunni: ok dal 03/11/2026 (Vittoria ha confermato liberatorie e contratto con la scuola), solo
  quelli del PDF del laboratorio. Nomi dei bambini: non pubblicarli. Il repo è pubblico: anche un file non linkato è
  pubblicato.
- 🔒 I volti dei bambini del laboratorio vanno sempre sfocati leggermente, nel file e non via CSS, prima di
  aggiungere una foto (richiesta di Vittoria del 02/01/2027). Le fotografie dei suoi reportage restano intatte.
- Testi: solo dal PDF e da quanto detto da Vittoria. Niente numeri, prezzi, scuole o partner inventati: se manca
  un dato si lascia un `<span class="da-completare">`.
- Il sito è in italiano e in inglese: a ogni modifica dei testi in italiano aggiorna la traduzione in
  `tools/versione-inglese.py` e rilancialo (`python3 -I tools/versione-inglese.py`). `docs/en/` non si tocca a mano.
- Design: concept «L'altra metà», colori dei capitoli presi dal libro. Niente look da template.
