"""
SafeRisk - Generatore PDF
Calcolo del Fattore di Rischio ai sensi del D.Lgs. 81/2008
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether
)

C_PRIMARY   = colors.HexColor('#4f46e5')
C_SECONDARY = colors.HexColor('#7c3aed')
C_ACCENT    = colors.HexColor('#06b6d4')
C_SUCCESS   = colors.HexColor('#16a34a')
C_WARNING   = colors.HexColor('#f59e0b')
C_DANGER    = colors.HexColor('#dc2626')
C_DARK      = colors.HexColor('#1e293b')
C_MUTED     = colors.HexColor('#64748b')
C_LIGHT_BG  = colors.HexColor('#f8fafc')
C_BORDER    = colors.HexColor('#e2e8f0')
C_P1 = colors.HexColor('#dbeafe'); C_P2 = colors.HexColor('#93c5fd')
C_P3 = colors.HexColor('#3b82f6'); C_P4 = colors.HexColor('#1d4ed8')
C_M1 = colors.HexColor('#fee2e2'); C_M2 = colors.HexColor('#fca5a5')
C_M3 = colors.HexColor('#ef4444'); C_M4 = colors.HexColor('#991b1b')
C_E1 = colors.HexColor('#ffedd5'); C_E2 = colors.HexColor('#fed7aa')
C_E3 = colors.HexColor('#f97316'); C_E4 = colors.HexColor('#c2410c')
C_R_LOW  = colors.HexColor('#dcfce7')
C_R_MED  = colors.HexColor('#fef9c3')
C_R_HIGH = colors.HexColor('#fee2e2')
C_R_CRIT = colors.HexColor('#7f1d1d')

def build_styles():
    base = getSampleStyleSheet()
    s = {}
    s['cover_title'] = ParagraphStyle('cover_title', parent=base['Normal'],
        fontSize=28, fontName='Helvetica-Bold', textColor=colors.white,
        alignment=TA_CENTER, spaceAfter=8, leading=34)
    s['cover_subtitle'] = ParagraphStyle('cover_subtitle', parent=base['Normal'],
        fontSize=13, fontName='Helvetica', textColor=colors.HexColor('#c7d2fe'),
        alignment=TA_CENTER, spaceAfter=4, leading=18)
    s['cover_badge'] = ParagraphStyle('cover_badge', parent=base['Normal'],
        fontSize=10, fontName='Helvetica-Bold', textColor=colors.white,
        alignment=TA_CENTER)
    s['h1'] = ParagraphStyle('h1', parent=base['Normal'],
        fontSize=16, fontName='Helvetica-Bold', textColor=C_PRIMARY,
        spaceBefore=20, spaceAfter=8, leading=20)
    s['h2'] = ParagraphStyle('h2', parent=base['Normal'],
        fontSize=12, fontName='Helvetica-Bold', textColor=C_DARK,
        spaceBefore=14, spaceAfter=6, leading=16)
    s['body'] = ParagraphStyle('body', parent=base['Normal'],
        fontSize=10, fontName='Helvetica', textColor=C_DARK,
        alignment=TA_JUSTIFY, spaceAfter=8, leading=15)
    s['body_muted'] = ParagraphStyle('body_muted', parent=s['body'],
        textColor=C_MUTED, fontSize=9)
    s['formula'] = ParagraphStyle('formula', parent=base['Normal'],
        fontSize=13, fontName='Helvetica-Bold', textColor=C_PRIMARY,
        alignment=TA_CENTER, spaceAfter=4, leading=18)
    s['formula_label'] = ParagraphStyle('formula_label', parent=base['Normal'],
        fontSize=9, fontName='Helvetica', textColor=C_MUTED,
        alignment=TA_CENTER, spaceAfter=10, leading=13)
    s['tbl_header'] = ParagraphStyle('tbl_header', parent=base['Normal'],
        fontSize=9, fontName='Helvetica-Bold', textColor=colors.white,
        alignment=TA_CENTER, leading=12)
    s['tbl_cell'] = ParagraphStyle('tbl_cell', parent=base['Normal'],
        fontSize=9, fontName='Helvetica', textColor=C_DARK,
        alignment=TA_CENTER, leading=12)
    s['tbl_cell_l'] = ParagraphStyle('tbl_cell_l', parent=s['tbl_cell'],
        alignment=TA_LEFT)
    s['example_title'] = ParagraphStyle('example_title', parent=base['Normal'],
        fontSize=11, fontName='Helvetica-Bold', textColor=C_ACCENT,
        spaceBefore=10, spaceAfter=4, leading=15)
    s['note'] = ParagraphStyle('note', parent=s['body_muted'],
        fontSize=8.5, leftIndent=10)
    return s

def hr(color=None, thickness=0.5):
    if color is None: color = C_BORDER
    return [Spacer(1, 0.1*cm),
            HRFlowable(width='100%', thickness=thickness, color=color),
            Spacer(1, 0.3*cm)]

def risk_level(val):
    if val <= 3:  return 'Basso',   C_R_LOW,  C_SUCCESS
    if val <= 6:  return 'Medio',   C_R_MED,  C_WARNING
    if val <= 9:  return 'Alto',    C_R_HIGH, C_DANGER
    return 'Critico', C_R_CRIT, colors.white

def build_pdf(output_path):
    doc = SimpleDocTemplate(output_path, pagesize=A4,
        topMargin=1.5*cm, bottomMargin=1.8*cm,
        leftMargin=2*cm, rightMargin=2*cm,
        title='Guida al Calcolo del Fattore di Rischio - D.Lgs. 81/2008')
    W = 16.5*cm
    s = build_styles()
    story = []

    # === COPERTINA ===
    story.append(Spacer(1, 1.5*cm))
    story.append(Table([[Paragraph('SafeRisk', s['cover_title'])]],
        colWidths=[W], style=TableStyle([
            ('BACKGROUND',(0,0),(-1,-1),C_PRIMARY),
            ('ROWPADDING',(0,0),(-1,-1),(20,30,20,20))])))
    story.append(Spacer(1,0.3*cm))
    sub_items = [
        Paragraph('Guida al Calcolo del Fattore di Rischio Aziendale', s['cover_subtitle']),
        Paragraph('ai sensi del D.Lgs. 81/2008 e delle Norme UNI ISO', s['cover_subtitle']),
        Spacer(1,0.2*cm),
        Paragraph('Conforme al D.Lgs. 81/2008 | UNI ISO 31000:2018 | UNI EN ISO 12100:2010', s['cover_badge']),
    ]
    for item in sub_items:
        story.append(Table([[item]], colWidths=[W], style=TableStyle([
            ('BACKGROUND',(0,0),(-1,-1),C_SECONDARY),
            ('ROWPADDING',(0,0),(-1,-1),(16,4,16,4))])))
    story.append(Spacer(1,0.8*cm))
    info_rows = [
        ['Documento:', 'Guida pratica alla valutazione del rischio'],
        ['Versione:', '1.0 - 2024'],
        ['Normativa:', 'D.Lgs. 81/2008; UNI ISO 31000:2018; UNI EN ISO 12100:2010'],
        ['Metodi:', 'P x M  e  P x M x E'],
    ]
    story.append(Table(info_rows, colWidths=[3.5*cm,13*cm], style=TableStyle([
        ('FONTNAME',(0,0),(0,-1),'Helvetica-Bold'),('FONTNAME',(1,0),(1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),9),('TEXTCOLOR',(0,0),(0,-1),C_PRIMARY),
        ('TEXTCOLOR',(1,0),(1,-1),C_DARK),('BACKGROUND',(0,0),(-1,-1),C_LIGHT_BG),
        ('GRID',(0,0),(-1,-1),0.5,C_BORDER),('ROWPADDING',(0,0),(-1,-1),(10,6,10,6))])))
    story.append(PageBreak())

    # === 1. QUADRO NORMATIVO ===
    story.append(Paragraph('1. Quadro Normativo di Riferimento', s['h1']))
    story += hr(C_PRIMARY, 1.5)
    txt1a = ("La valutazione del rischio nei luoghi di lavoro e' un obbligo inderogabile stabilito dal "
             "<b>Decreto Legislativo 9 aprile 2008, n. 81</b> (Testo Unico sulla Salute e Sicurezza sul Lavoro). "
             "Gli articoli 17, 28 e 29 impongono a tutti i datori di lavoro, indipendentemente dal settore "
             "e dalle dimensioni aziendali, di effettuare la valutazione di tutti i rischi e di redigere "
             "il <b>Documento di Valutazione dei Rischi (DVR)</b>.")
    story.append(Paragraph(txt1a, s['body']))
    txt1b = ("Il quadro normativo si articola su piu' livelli: la normativa primaria italiana rappresentata "
             "dal D.Lgs. 81/2008 (modificato dal D.Lgs. 106/2009), gli standard tecnici internazionali "
             "della famiglia ISO e le linee guida operative dell'INAIL.")
    story.append(Paragraph(txt1b, s['body']))

    norm_hdr = [Paragraph(x, s['tbl_header']) for x in ['Fonte','Contenuto','Rilevanza']]
    norm_data = [norm_hdr,
        ['D.Lgs. 81/2008', 'Testo Unico SSL - obbligo valutazione rischi e redazione DVR', 'Obbligatoria'],
        ['D.Lgs. 106/2009', 'Disposizioni correttive e integrative al D.Lgs. 81/2008', 'Obbligatoria'],
        ['UNI ISO 31000:2018', 'Principi e linee guida per la gestione del rischio (framework generale)', 'Framework'],
        ['UNI EN ISO 12100:2010', 'Principi generali di progettazione - Valutazione e riduzione del rischio', 'Metodologica'],
        ['Linee guida INAIL', 'Indicazioni operative settoriali per la valutazione dei rischi', 'Operativa'],
    ]
    story.append(Table(norm_data, colWidths=[3.8*cm,9.2*cm,3.5*cm], style=TableStyle([
        ('BACKGROUND',(0,0),(-1,0),C_DARK),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[C_LIGHT_BG,colors.white]),
        ('GRID',(0,0),(-1,-1),0.5,C_BORDER),
        ('FONTSIZE',(0,0),(-1,-1),9),('ROWPADDING',(0,0),(-1,-1),(8,6,8,6)),
        ('TEXTCOLOR',(0,0),(-1,0),colors.white),('VALIGN',(0,0),(-1,-1),'MIDDLE')])))
    story.append(Spacer(1,0.4*cm))

    # === 2. DEFINIZIONI ===
    story.append(Paragraph('2. Definizioni Fondamentali', s['h1']))
    story += hr(C_PRIMARY, 1.5)
    defs = [
        ('Pericolo (Hazard)',
         "Proprieta' o qualita' intrinseca di un agente, di un processo lavorativo o di una situazione "
         "avente il potenziale di causare danni. Il pericolo esiste indipendentemente dalla probabilita' "
         "di accadimento."),
        ('Rischio (Risk)',
         "Probabilita' che si raggiunga il potenziale di danno nelle condizioni di utilizzo o esposizione. "
         "R = f(Probabilita', Danno). Il rischio e' sempre una funzione di almeno due variabili."),
        ('Valutazione del Rischio',
         "Processo di identificazione dei pericoli, analisi e ponderazione dei rischi. "
         "E' il fondamento del DVR ai sensi dell'art. 28 del D.Lgs. 81/2008."),
        ('DVR - Documento di Valutazione dei Rischi',
         "Documento obbligatorio che contiene la relazione sulla valutazione di tutti i rischi, "
         "il programma delle misure di prevenzione, i ruoli e le responsabilita' del sistema di prevenzione."),
        ('Fattore di Rischio (R)',
         "Valore numerico ottenuto dal prodotto dei parametri di valutazione (P, M, E). "
         "Consente di ordinare i rischi per priorita' di intervento in modo oggettivo e verificabile."),
        ('Misure di Mitigazione',
         "Interventi tecnici, organizzativi e procedurali volti a ridurre la probabilita' di accadimento "
         "e/o la magnitudo del danno, secondo la gerarchia stabilita dall'art. 15 del D.Lgs. 81/2008."),
    ]
    for term, defi in defs:
        story.append(KeepTogether([
            Paragraph('<b>' + term + '</b>', s['h2']),
            Paragraph(defi, s['body']),
        ]))
    story.append(PageBreak())

    # === 3. PARAMETRI ===
    story.append(Paragraph('3. Parametri di Valutazione', s['h1']))
    story += hr(C_PRIMARY, 1.5)
    story.append(Paragraph(
        "I metodi di calcolo si basano su parametri quantitativi a scala ordinale (1-4). "
        "I descrittori precisi riducono la soggettivita' del processo di valutazione.", s['body']))

    # 3.1 Probabilita'
    story.append(Paragraph("3.1 Probabilita' di Accadimento (P)", s['h2']))
    p_data = [
        [Paragraph(x, s['tbl_header']) for x in ['Valore','Livello','Descrizione','Riferimento']],
        ['1','Improbabile',"Evento non atteso nella vita lavorativa dell'operatore",'Casi isolati nel settore'],
        ['2','Poco probabile','Evento raro ma gia\' verificatosi nel settore','Noto in letteratura tecnica'],
        ['3','Probabile',"Evento gia' verificatosi nell'azienda",'Precedenti documentati in azienda'],
        ['4','Molto probabile',"Evento atteso, piu' volte l'anno",'Alta frequenza, noto all\'operatore'],
    ]
    bg_p = [C_P1,C_P2,C_P3,C_P4]; tc_p = [C_DARK,C_DARK,colors.white,colors.white]
    p_style = TableStyle([
        ('BACKGROUND',(0,0),(-1,0),C_DARK),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
        ('FONTSIZE',(0,0),(-1,-1),9),('TEXTCOLOR',(0,0),(-1,0),colors.white),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),('ALIGN',(2,1),(3,-1),'LEFT'),
        ('GRID',(0,0),(-1,-1),0.5,C_BORDER),('ROWPADDING',(0,0),(-1,-1),(8,5,8,5)),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE')])
    for i,(bg,tc) in enumerate(zip(bg_p,tc_p),1):
        p_style.add('BACKGROUND',(0,i),(-1,i),bg); p_style.add('TEXTCOLOR',(0,i),(1,i),tc)
    story.append(Table(p_data, colWidths=[1.8*cm,3.5*cm,6.5*cm,4.7*cm], style=p_style))
    story.append(Spacer(1,0.4*cm))

    # 3.2 Magnitudo
    story.append(Paragraph('3.2 Magnitudo del Danno (M)', s['h2']))
    m_data = [
        [Paragraph(x, s['tbl_header']) for x in ['Valore','Livello','Descrizione','Prognosi']],
        ['1','Lieve','Lesione reversibile senza perdita lavorativa significativa','Guarigione completa senza postumi'],
        ['2','Moderato','Lesione reversibile con incapacita\' temporanea al lavoro','Guarigione con possibili postumi lievi'],
        ['3','Grave','Lesione irreversibile parziale: menomazione permanente','Invalidita\' permanente parziale'],
        ['4','Gravissimo','Lesione irreversibile totale o esito letale','Invalidita\' totale o morte'],
    ]
    m_style = TableStyle([
        ('BACKGROUND',(0,0),(-1,0),C_DARK),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
        ('FONTSIZE',(0,0),(-1,-1),9),('TEXTCOLOR',(0,0),(-1,0),colors.white),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),('ALIGN',(2,1),(3,-1),'LEFT'),
        ('GRID',(0,0),(-1,-1),0.5,C_BORDER),('ROWPADDING',(0,0),(-1,-1),(8,5,8,5)),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE')])
    for i,bg in enumerate([C_M1,C_M2,C_M3,C_M4],1):
        tc = colors.white if i>=3 else C_DARK
        m_style.add('BACKGROUND',(0,i),(-1,i),bg); m_style.add('TEXTCOLOR',(0,i),(1,i),tc)
    story.append(Table(m_data, colWidths=[1.8*cm,3*cm,7*cm,4.7*cm], style=m_style))
    story.append(Spacer(1,0.4*cm))

    # 3.3 Esposizione
    story.append(Paragraph('3.3 Esposizione al Rischio (E) - usata nel metodo P x M x E', s['h2']))
    e_data = [
        [Paragraph(x, s['tbl_header']) for x in ['Valore','Livello','Frequenza di esposizione']],
        ['1','Sporadica','Meno di 1 ora/settimana o alcune volte l\'anno'],
        ['2','Occasionale','Alcune ore/settimana o mensilmente'],
        ['3','Frequente','Piu\' ore al giorno o settimanalmente'],
        ['4','Continua','Per tutto o quasi tutto il turno lavorativo'],
    ]
    e_style = TableStyle([
        ('BACKGROUND',(0,0),(-1,0),C_DARK),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
        ('FONTSIZE',(0,0),(-1,-1),9),('TEXTCOLOR',(0,0),(-1,0),colors.white),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),('ALIGN',(2,1),(2,-1),'LEFT'),
        ('GRID',(0,0),(-1,-1),0.5,C_BORDER),('ROWPADDING',(0,0),(-1,-1),(8,5,8,5)),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE')])
    for i,bg in enumerate([C_E1,C_E2,C_E3,C_E4],1):
        tc = colors.white if i>=3 else C_DARK
        e_style.add('BACKGROUND',(0,i),(-1,i),bg); e_style.add('TEXTCOLOR',(0,i),(1,i),tc)
    story.append(Table(e_data, colWidths=[1.8*cm,3.5*cm,11.2*cm], style=e_style))
    story.append(PageBreak())

    # === 4. FORMULE ===
    story.append(Paragraph('4. Formule di Calcolo del Fattore di Rischio', s['h1']))
    story += hr(C_PRIMARY, 1.5)
    story.append(KeepTogether([
        Paragraph('4.1 Metodo P x M (Base)', s['h2']),
        Table([[Paragraph('R  =  P  x  M', s['formula'])]], colWidths=[W], style=TableStyle([
            ('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#eef2ff')),
            ('ROWPADDING',(0,0),(-1,-1),(10,12,10,12)),
            ('BOX',(0,0),(-1,-1),1.5,C_PRIMARY)])),
        Spacer(1,0.2*cm),
        Paragraph('P = Probabilita\' (1-4)  |  M = Magnitudo del danno (1-4)', s['formula_label']),
        Paragraph("Il metodo P x M e' il piu' diffuso nella pratica italiana e nella prassi INAIL. "
            "Produce valori da 1 a 16, consentendo una classificazione in quattro livelli. "
            "E' adatto a contesti dove l'esposizione e' omogenea o gia' inclusa nella stima della probabilita'.",
            s['body']),
    ]))
    story.append(KeepTogether([
        Paragraph('4.2 Metodo P x M x E (Esteso)', s['h2']),
        Table([[Paragraph('R  =  P  x  M  x  E', s['formula'])]], colWidths=[W], style=TableStyle([
            ('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#fdf4ff')),
            ('ROWPADDING',(0,0),(-1,-1),(10,12,10,12)),
            ('BOX',(0,0),(-1,-1),1.5,C_SECONDARY)])),
        Spacer(1,0.2*cm),
        Paragraph('P = Probabilita\'  |  M = Magnitudo  |  E = Esposizione (1-4)', s['formula_label']),
        Paragraph("Il metodo P x M x E aggiunge il parametro di esposizione, particolarmente utile quando i "
            "lavoratori sono a contatto con il pericolo per durate molto diverse. "
            "Produce valori da 1 a 64. Consigliato per rischi fisici (rumore, vibrazioni, agenti chimici).",
            s['body']),
    ]))

    # === 5. MATRICE ===
    story.append(Paragraph('5. Matrice del Rischio e Soglie di Intervento', s['h1']))
    story += hr(C_PRIMARY, 1.5)
    story.append(Paragraph('5.1 Matrice P x M', s['h2']))
    story.append(Paragraph(
        'La matrice riporta il valore di R = P x M per ogni combinazione, con codifica cromatica dei livelli.',
        s['body']))
    header_row = [Paragraph('P \\ M', s['tbl_header'])] + \
                 [Paragraph('M=%d'%m, s['tbl_header']) for m in range(1,5)]
    mat_rows = [header_row]
    mat_style = TableStyle([
        ('BACKGROUND',(0,0),(-1,0),C_DARK),('BACKGROUND',(0,1),(0,-1),colors.HexColor('#334155')),
        ('TEXTCOLOR',(0,0),(0,-1),colors.white),('ALIGN',(0,0),(-1,-1),'CENTER'),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
        ('FONTSIZE',(0,0),(-1,-1),9),('GRID',(0,0),(-1,-1),0.5,C_BORDER),
        ('ROWPADDING',(0,0),(-1,-1),(10,8,10,8))])
    for p in range(1,5):
        row = [Paragraph('P=%d'%p, s['tbl_header'])]
        for m in range(1,5):
            val = p*m; lev, bg, tc = risk_level(val)
            cell_style = ParagraphStyle('mc', parent=s['tbl_cell'], textColor=tc)
            row.append(Paragraph('<b>%d</b><br/><font size=7>%s</font>'%(val,lev), cell_style))
            mat_style.add('BACKGROUND',(m,p),(m,p),bg)
        mat_rows.append(row)
    story.append(Table(mat_rows, colWidths=[2.5*cm,3.5*cm,3.5*cm,3.5*cm,3.5*cm], style=mat_style))
    story.append(Spacer(1,0.4*cm))
    legend = [
        [Paragraph(x, s['tbl_header']) for x in ['Livello','Valore R (PxM)','Azione richiesta']],
        ['Basso',   '1 - 3',   'Rischio accettabile. Monitoraggio periodico.'],
        ['Medio',   '4 - 6',   'Rischio da ridurre. Pianificare misure nel breve termine.'],
        ['Alto',    '8 - 9',   'Rischio elevato. Intervento urgente entro 30 giorni.'],
        ['Critico', '12 - 16', "Rischio inaccettabile. Sospendere l'attivita' se necessario."],
    ]
    leg_bgs = [C_R_LOW,C_R_MED,C_R_HIGH,C_R_CRIT]
    leg_tcs = [C_DARK,C_DARK,C_DARK,colors.white]
    leg_style = TableStyle([
        ('BACKGROUND',(0,0),(-1,0),C_DARK),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
        ('FONTSIZE',(0,0),(-1,-1),9),('TEXTCOLOR',(0,0),(-1,0),colors.white),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),('ALIGN',(2,1),(2,-1),'LEFT'),
        ('GRID',(0,0),(-1,-1),0.5,C_BORDER),('ROWPADDING',(0,0),(-1,-1),(8,6,8,6)),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE')])
    for i,(bg,tc) in enumerate(zip(leg_bgs,leg_tcs),1):
        leg_style.add('BACKGROUND',(0,i),(-1,i),bg)
        leg_style.add('TEXTCOLOR',(0,i),(0,i),tc)
        leg_style.add('FONTNAME',(0,i),(0,i),'Helvetica-Bold')
    story.append(Table(legend, colWidths=[3*cm,4*cm,9.5*cm], style=leg_style))
    story.append(PageBreak())

    # === 6. ESEMPI ===
    story.append(Paragraph('6. Esempi Pratici di Calcolo', s['h1']))
    story += hr(C_PRIMARY, 1.5)
    story.append(Paragraph(
        "I seguenti esempi applicano il metodo P x M a situazioni concrete. "
        "Per ogni scenario sono specificati il pericolo, la giustificazione dei valori e il piano di mitigazione.",
        s['body']))
    examples = [
        dict(num='6.1', title='Movimentazione Manuale di Carichi (MMC)',
             desc='Un operaio di magazzino solleva ripetutamente colli da 25 kg per 4 ore al giorno.',
             P=3, P_why='Casi di lombalgia gia\' verificatisi nel reparto',
             M=3, M_why='Ernia del disco con possibile invalidita\' permanente parziale',
             mit="Introdurre ausili meccanici (transpallet, sollevatori). Formare il personale alla tecnica corretta. "
                 "Ridurre il peso massimo a 15 kg. Rotazione dei lavoratori esposti."),
        dict(num='6.2', title='Utilizzo di Scale Portatili',
             desc='Un tecnico di manutenzione utilizza una scala doppia in alluminio (2-3 volte/settimana, fino a 2 m).',
             P=2, P_why='Evento raro ma documentato nel settore',
             M=2, M_why='Caduta da 2 m: contusioni o fratture, guarigione prevedibile',
             mit="Verificare l'integrita' della scala prima di ogni utilizzo (D.Lgs. 81/2008, all. XX). "
                 "Assicurare la base con stabilizzatori. Fornire DPI anticaduta per altezze > 2 m."),
        dict(num='6.3', title='Lavoro al Videoterminale (VDT)',
             desc='Un impiegato lavora al computer per 8 ore al giorno, 5 giorni/settimana.',
             P=3, P_why='Alta frequenza di esposizione, disturbi visivi/muscolo-scheletrici frequenti',
             M=2, M_why='Disturbi a colonna, occhi, arti superiori - reversibili con cura',
             mit="Garantire pause di 15 min ogni 2 ore (art. 175 D.Lgs. 81/2008). "
                 "Visita oculistica periodica. Postazione ergonomica conforme. Formazione sulla postura corretta."),
    ]
    for ex in examples:
        R = ex['P']*ex['M']
        lev, bg_r, tc_r = risk_level(R)
        story.append(KeepTogether([
            Paragraph('%s  %s'%(ex['num'],ex['title']), s['example_title']),
            Table([[Paragraph(ex['desc'], s['body_muted'])]], colWidths=[W], style=TableStyle([
                ('BACKGROUND',(0,0),(-1,-1),C_LIGHT_BG),('ROWPADDING',(0,0),(-1,-1),(10,6,10,6))])),
            Spacer(1,0.25*cm),
            Table([
                [Paragraph(x, s['tbl_header']) for x in ['Parametro','Valore','Giustificazione tecnica']],
                ['P - Probabilita\'', str(ex['P']), ex['P_why']],
                ['M - Magnitudo',     str(ex['M']), ex['M_why']],
                ['R = P x M', str(R), 'Livello: ' + lev],
            ], colWidths=[3.5*cm,1.5*cm,11.5*cm], style=TableStyle([
                ('BACKGROUND',(0,0),(-1,0),C_DARK),('TEXTCOLOR',(0,0),(-1,0),colors.white),
                ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),9),
                ('BACKGROUND',(0,3),(-1,3),bg_r),('TEXTCOLOR',(0,3),(-1,3),tc_r),
                ('FONTNAME',(0,3),(-1,3),'Helvetica-Bold'),
                ('ALIGN',(0,0),(-1,-1),'CENTER'),('ALIGN',(2,1),(2,-1),'LEFT'),
                ('GRID',(0,0),(-1,-1),0.5,C_BORDER),('ROWPADDING',(0,0),(-1,-1),(8,6,8,6)),
                ('VALIGN',(0,0),(-1,-1),'MIDDLE')])),
            Spacer(1,0.2*cm),
            Table([[Paragraph('<b>Piano di mitigazione:</b> '+ex['mit'], s['note'])]], colWidths=[W],
                  style=TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#f0fdf4')),
                      ('ROWPADDING',(0,0),(-1,-1),(10,8,10,8)),
                      ('BOX',(0,0),(-1,-1),1,C_SUCCESS)])),
            Spacer(1,0.5*cm),
        ]))
    story.append(PageBreak())

    # === 7. GERARCHIA MISURE ===
    story.append(Paragraph('7. Gerarchia delle Misure di Mitigazione', s['h1']))
    story += hr(C_PRIMARY, 1.5)
    story.append(Paragraph(
        "L'art. 15 del D.Lgs. 81/2008 stabilisce una gerarchia obbligatoria degli interventi. "
        "Il datore di lavoro deve privilegiare sempre l'eliminazione del rischio alla fonte.",
        s['body']))
    hier = [
        ("1 - Eliminazione", "Rimuovere completamente il pericolo dal ciclo produttivo (priorita' massima).", C_PRIMARY),
        ("2 - Sostituzione", "Sostituire il materiale, il processo o l'attrezzatura pericolosa con uno meno rischioso.", C_SECONDARY),
        ("3 - Protezione collettiva", "Installare ripari fissi, sistemi di aspirazione, recinzioni.", C_ACCENT),
        ("4 - Protezione individuale", "Fornire DPI adeguati quando le misure collettive non sono sufficienti.", C_WARNING),
        ("5 - Formazione e informazione", "Addestrare i lavoratori ai rischi specifici e alle procedure di sicurezza.", C_SUCCESS),
    ]
    for step, desc, col in hier:
        h2_white = ParagraphStyle('sh', parent=s['h2'], textColor=colors.white, spaceBefore=0, spaceAfter=0)
        story.append(KeepTogether([
            Table([[Paragraph(step, h2_white)]], colWidths=[W], style=TableStyle([
                ('BACKGROUND',(0,0),(-1,-1),col),('ROWPADDING',(0,0),(-1,-1),(12,6,12,6))])),
            Table([[Paragraph(desc, s['body'])]], colWidths=[W], style=TableStyle([
                ('BACKGROUND',(0,0),(-1,-1),C_LIGHT_BG),('ROWPADDING',(0,0),(-1,-1),(12,6,12,10)),
                ('BOX',(0,0),(-1,-1),0.5,col)])),
            Spacer(1,0.3*cm),
        ]))

    # === 8. BIBLIOGRAFIA ===
    story.append(PageBreak())
    story.append(Paragraph('8. Riferimenti Bibliografici e Normativi', s['h1']))
    story += hr(C_PRIMARY, 1.5)
    refs = [
        "D.Lgs. 9 aprile 2008, n. 81 - Testo Unico in materia di tutela della salute e della sicurezza nei luoghi di lavoro e successive modificazioni.",
        "D.Lgs. 3 agosto 2009, n. 106 - Disposizioni integrative e correttive del decreto legislativo 9 aprile 2008, n. 81.",
        "UNI ISO 31000:2018 - Gestione del rischio: Linee guida. Ente Italiano di Normazione, Milano.",
        "UNI EN ISO 12100:2010 - Sicurezza del macchinario - Principi generali di progettazione - Valutazione del rischio e riduzione del rischio. Ente Italiano di Normazione, Milano.",
        "INAIL - Dipartimento di medicina, epidemiologia, igiene del lavoro e ambientale. Valutazione del rischio: guida operativa per le piccole e medie imprese. Roma, 2022.",
        "Direttiva 89/391/CEE del Consiglio, 12 giugno 1989, concernente l'attuazione di misure volte a promuovere il miglioramento della sicurezza e della salute dei lavoratori durante il lavoro.",
        "INAIL. Check list per la valutazione dei rischi. Disponibile su: www.inail.it.",
        "Agenzia europea per la sicurezza e la salute sul lavoro (EU-OSHA). Valutazione dei rischi sul luogo di lavoro. Disponibile su: osha.europa.eu.",
    ]
    for i, ref in enumerate(refs, 1):
        story.append(Paragraph('[%d]  %s'%(i, ref), s['body']))

    def on_page(canvas, doc):
        canvas.saveState()
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(C_MUTED)
        canvas.drawString(2*cm, 1*cm, 'SafeRisk - Guida al Calcolo del Fattore di Rischio  |  D.Lgs. 81/2008')
        canvas.drawRightString(A4[0]-2*cm, 1*cm, 'Pagina %d'%doc.page)
        canvas.restoreState()

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print('PDF generato: ' + output_path)

if __name__ == '__main__':
    build_pdf('guida_fattore_rischio.pdf')
