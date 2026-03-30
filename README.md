# SafeRisk – Calcolo del Fattore di Rischio Aziendale

**Project Work** – Corso di Laurea in Informatica per le Aziende Digitali  
Tema: Privacy e sicurezza aziendale  
Traccia n. 13 – Sviluppo di un software mobile-friendly per il calcolo del fattore di rischio

---

## Descrizione

SafeRisk è un'applicazione web mobile-friendly che fornisce una guida pratica al calcolo del fattore di rischio aziendale ai sensi del **D.Lgs. 81/2008** e delle norme tecniche **UNI ISO 31000:2018** e **UNI EN ISO 12100:2010**.

Il progetto si compone di:
- una **pagina HTML responsive** per l'accesso e il download del documento
- un **generatore PDF** in Python (ReportLab) con formule, tabelle e matrice del rischio
- un **QR code dinamico** per l'accesso rapido da smartphone

---

## Struttura del repository

```
saferisk-pw/
├── index.html                  # Pagina web mobile-friendly con QR code
├── guida_fattore_rischio.pdf   # Documento scaricabile (estratto dal Project Work)
├── genera_pdf.py               # Script Python per la generazione del PDF
└── README.md                   # Questo file
```

---

## Tecnologie utilizzate

| Componente | Tecnologia |
|---|---|
| Pagina web | HTML5, CSS3, JavaScript vanilla |
| Generatore PDF | Python 3, ReportLab |
| QR code | API pubblica QR Server (api.qrserver.com) |
| Versionamento | Git / GitHub |

---

## Come eseguire il generatore PDF

1. Installare la dipendenza:
   ```bash
   pip install reportlab
   ```
2. Eseguire lo script:
   ```bash
   python genera_pdf.py
   ```
3. Il file `guida_fattore_rischio.pdf` verrà generato nella stessa cartella.

---

## Come visualizzare la pagina web

Caricare `index.html` e `guida_fattore_rischio.pdf` nella stessa cartella su un server web (es. GitHub Pages).  
Il QR code viene generato automaticamente in base all'URL della pagina ospitata.

> In locale (file://) il QR code non viene generato per evitare che il percorso del computer venga codificato.

---

## Normativa di riferimento

- D.Lgs. 9 aprile 2008, n. 81 – Testo Unico sulla Salute e Sicurezza sul Lavoro
- D.Lgs. 3 agosto 2009, n. 106 – Disposizioni integrative e correttive
- UNI ISO 31000:2018 – Gestione del rischio: Linee guida
- UNI EN ISO 12100:2010 – Valutazione e riduzione del rischio
- Linee guida INAIL per la valutazione dei rischi nelle PMI

---

## Accesso

Repository pubblico – nessuna password richiesta.
