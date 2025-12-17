"""
SSGI-konforme PowerPoint Präsentation für AMS (Autonomes Meeting System)
Erstellt eine professionelle Präsentation die das AMS als KI-Plattform für die SSGI-Ausschreibung positioniert
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# Alias für Kompatibilität
RgbColor = RGBColor

# Farben (SSGI/Schweiz-konform - Professionell)
DARK_BLUE = RgbColor(0, 51, 102)      # Hauptfarbe
ACCENT_RED = RgbColor(204, 0, 0)       # Schweizer Rot
WHITE = RgbColor(255, 255, 255)
LIGHT_GRAY = RgbColor(240, 240, 240)
DARK_GRAY = RgbColor(64, 64, 64)
GREEN = RgbColor(0, 128, 0)
ORANGE = RgbColor(255, 140, 0)

def add_title_slide(prs, title, subtitle):
    """Titelfolie erstellen"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Hintergrund-Rechteck oben
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(3))
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()

    # Titel
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(12), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Untertitel
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.5), Inches(12), Inches(1))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(24)
    p.font.color.rgb = DARK_GRAY
    p.alignment = PP_ALIGN.CENTER

    return slide

def add_content_slide(prs, title, bullet_points, note=""):
    """Standard-Inhaltsfolie mit Bullet Points"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)

    # Header-Balken
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()

    # Titel
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Bullet Points
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12), Inches(5.5))
    tf = content_box.text_frame
    tf.word_wrap = True

    for i, point in enumerate(bullet_points):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        # Check if it's a sub-point (starts with spaces or -)
        if point.startswith("  "):
            p.text = "    • " + point.strip()
            p.font.size = Pt(18)
            p.level = 1
        else:
            p.text = "● " + point
            p.font.size = Pt(20)
            p.level = 0

        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(12)

    # Notiz unten
    if note:
        note_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.8), Inches(12), Inches(0.5))
        tf = note_box.text_frame
        p = tf.paragraphs[0]
        p.text = note
        p.font.size = Pt(12)
        p.font.italic = True
        p.font.color.rgb = DARK_GRAY

    return slide

def add_two_column_slide(prs, title, left_title, left_points, right_title, right_points):
    """Zwei-Spalten-Folie"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Header
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()

    # Titel
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Linke Spalte - Titel
    left_title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(5.5), Inches(0.5))
    tf = left_title_box.text_frame
    p = tf.paragraphs[0]
    p.text = left_title
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    # Linke Spalte - Content
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.1), Inches(5.5), Inches(4.5))
    tf = left_box.text_frame
    tf.word_wrap = True
    for i, point in enumerate(left_points):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = "● " + point
        p.font.size = Pt(16)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(8)

    # Rechte Spalte - Titel
    right_title_box = slide.shapes.add_textbox(Inches(7), Inches(1.5), Inches(5.5), Inches(0.5))
    tf = right_title_box.text_frame
    p = tf.paragraphs[0]
    p.text = right_title
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = DARK_BLUE

    # Rechte Spalte - Content
    right_box = slide.shapes.add_textbox(Inches(7), Inches(2.1), Inches(5.5), Inches(4.5))
    tf = right_box.text_frame
    tf.word_wrap = True
    for i, point in enumerate(right_points):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = "● " + point
        p.font.size = Pt(16)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(8)

    return slide

def add_table_slide(prs, title, headers, rows):
    """Tabellen-Folie"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Header
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()

    # Titel
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Tabelle
    num_cols = len(headers)
    num_rows = len(rows) + 1

    table = slide.shapes.add_table(num_rows, num_cols, Inches(0.5), Inches(1.5), Inches(12), Inches(0.5 * num_rows)).table

    # Header-Zeile
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        cell.fill.solid()
        cell.fill.fore_color.rgb = DARK_BLUE
        p = cell.text_frame.paragraphs[0]
        p.font.bold = True
        p.font.size = Pt(14)
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

    # Daten-Zeilen
    for row_idx, row in enumerate(rows):
        for col_idx, cell_text in enumerate(row):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = str(cell_text)
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(12)
            p.font.color.rgb = DARK_GRAY
            p.alignment = PP_ALIGN.LEFT

            # Alternating row colors
            if row_idx % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = LIGHT_GRAY

    return slide

def add_architecture_slide(prs, title):
    """Architektur-Diagramm Folie"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Header
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()

    # Titel
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Architektur-Boxen
    # Private LLM Layer (oben)
    box1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2), Inches(1.5), Inches(9), Inches(1))
    box1.fill.solid()
    box1.fill.fore_color.rgb = RgbColor(0, 100, 0)  # Dunkelgrün
    tf = box1.text_frame
    p = tf.paragraphs[0]
    p.text = "PRIVATE LLM LAYER (Llama 3.1 / Mistral) - Schweizer Hosting"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Platform Layer
    box2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2), Inches(2.8), Inches(9), Inches(0.8))
    box2.fill.solid()
    box2.fill.fore_color.rgb = DARK_BLUE
    tf = box2.text_frame
    p = tf.paragraphs[0]
    p.text = "KI-PLATTFORM (API Gateway, Multi-Tenant, RAG Engine)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Use Cases (4 Boxen)
    use_cases = [
        ("Meeting-\nManagement", RgbColor(0, 102, 153)),
        ("Webseiten-\nSuche", RgbColor(153, 76, 0)),
        ("Baurecht-\nBeratung", RgbColor(102, 0, 102)),
        ("Transkription", RgbColor(0, 102, 51))
    ]

    for i, (text, color) in enumerate(use_cases):
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                      Inches(1 + i * 3), Inches(4), Inches(2.8), Inches(1.2))
        box.fill.solid()
        box.fill.fore_color.rgb = color
        tf = box.text_frame
        p = tf.paragraphs[0]
        p.text = text
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

    # Datenbank-Layer
    box3 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2), Inches(5.5), Inches(9), Inches(0.8))
    box3.fill.solid()
    box3.fill.fore_color.rgb = RgbColor(64, 64, 64)
    tf = box3.text_frame
    p = tf.paragraphs[0]
    p.text = "DATEN-LAYER (TypeDB Knowledge Graph, FAISS Vectors, PostgreSQL)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Kantone unten
    kantone_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2), Inches(6.6), Inches(9), Inches(0.6))
    kantone_box.fill.solid()
    kantone_box.fill.fore_color.rgb = ACCENT_RED
    tf = kantone_box.text_frame
    p = tf.paragraphs[0]
    p.text = "KANTONE: AR | OW | NW | SH | ZG | SZ"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    return slide

def create_ssgi_presentation():
    """Erstellt die vollständige SSGI-konforme Präsentation"""

    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    # ===== FOLIE 1: Titelfolie =====
    add_title_slide(
        prs,
        "KI-Plattform für Schweizer Kantone",
        "Autonomes Meeting System (AMS) als SSGI-konforme Lösung\n\nAngebot für Verein SSGI | Dezember 2025"
    )

    # ===== FOLIE 2: Executive Summary =====
    add_content_slide(
        prs,
        "Executive Summary",
        [
            "Bewährtes System: Autonomes Meeting & Protokoll System im produktiven Einsatz",
            "Modulare Architektur: Erweiterbar für alle SSGI-Lieferobjekte",
            "Schweizer Fokus: DSGVO-konform, Schweizer Hosting möglich",
            "Private LLM Ready: Integration von Llama 3.1 / Mistral als On-Premise Option",
            "Transkription: Azure Speech Services + lokale Whisper-Option",
            "RAG-System: TypeDB Knowledge Graph + FAISS Vector Store",
            "Multi-Tenant: Unterstützung mehrerer Kantone auf einer Plattform"
        ],
        "Entwickelt für die öffentliche Verwaltung in der DACH-Region"
    )

    # ===== FOLIE 3: SSGI Lieferobjekte Mapping =====
    add_table_slide(
        prs,
        "Erfüllung der SSGI Lieferobjekte",
        ["Lieferobjekt", "Anforderung", "Unser Angebot", "Status"],
        [
            ["A: Aufbau Private LLM", "LLM-Infrastruktur", "Llama 3.1 70B / Mistral + Schweizer Hosting", "Erweiterung"],
            ["B: Betrieb Private LLM", "1. Jahr Betrieb", "Managed Service mit SLA", "Erweiterung"],
            ["C: Verlängerung", "Optionen", "Flexible Verlängerung", "Erweiterung"],
            ["D: KI-Plattform", "Use Case Plattform", "Modulare AMS-Plattform", "✓ Vorhanden"],
            ["E: Webseiten-Suche", "Kantons-Websuche", "Crawler + Semantic Search", "Erweiterung"],
            ["F: Baurecht-Beratung", "Rechtliche RAG", "Legal RAG Modul", "Erweiterung"],
            ["G: Transkription", "Speech-to-Text", "Azure + Whisper lokal", "✓ Vorhanden"],
            ["H: Ausbau", "Weitere Use Cases", "Plug-in Architektur", "✓ Vorhanden"],
        ]
    )

    # ===== FOLIE 4: Architektur =====
    add_architecture_slide(prs, "System-Architektur: SSGI-konforme KI-Plattform")

    # ===== FOLIE 5: Private LLM Konzept =====
    add_two_column_slide(
        prs,
        "Lieferobjekt A-C: Private LLM Infrastruktur",
        "Technische Lösung",
        [
            "LLM: Llama 3.1 70B oder Mistral Large 2",
            "Hardware: 4x NVIDIA A100/H100 GPU",
            "Inference: vLLM / Text Generation Inference",
            "Hosting: Schweizer Rechenzentrum (Infomaniak, Green.ch)",
            "Embeddings: BGE-M3 (multilingual)",
            "API: OpenAI-kompatibles Interface"
        ],
        "Vorteile für Kantone",
        [
            "100% Datenhoheit in der Schweiz",
            "Keine Abhängigkeit von US-Cloud-Anbietern",
            "DSGVO / DSG vollständig konform",
            "Dedizierte Ressourcen pro Kanton möglich",
            "Kostenvorhersagbarkeit (keine Token-Kosten)",
            "Audit-fähig und zertifizierbar"
        ]
    )

    # ===== FOLIE 6: Meeting Management (Kernkompetenz) =====
    add_content_slide(
        prs,
        "Kernmodul: Autonomes Meeting Management",
        [
            "Intent-Erkennung: Natürliche Spracheingabe → automatische Aktionen",
            "  'Ich muss eine Gemeinderatssitzung für Dienstag organisieren' → Formular + Dokumente",
            "Dynamische Formulare: JSON-Schema-basiert, kontextabhängig, vorausgefüllt",
            "Dokumenten-Integration: OneDrive/SharePoint automatische Suche & Verknüpfung",
            "Protokoll-Generierung: Template-basiert, kundenspezifisch, PDF + Markdown",
            "TypeDB Knowledge Graph: Meetings, Teilnehmer, Beschlüsse, Dokumente vernetzt",
            "Self-Learning: System lernt aus Feedback und verbessert sich kontinuierlich",
            "Zeitersparnis: 75% weniger Aufwand für Meeting-Organisation"
        ]
    )

    # ===== FOLIE 7: Transkription =====
    add_two_column_slide(
        prs,
        "Lieferobjekt G: Transkription",
        "Aktuelle Implementierung",
        [
            "Azure Speech Services Integration",
            "Deutsch (de-DE) + Schweizerdeutsch",
            "Speaker Diarization (Wer sagt was?)",
            "Zeitstempel pro Segment",
            "Echtzeit-Transkription möglich",
            "Konfidenz-Scoring",
            "WebRTC Audio-Aufnahme im Browser"
        ],
        "Private LLM Erweiterung",
        [
            "Whisper Large v3 lokal",
            "Daten bleiben im Rechenzentrum",
            "Fine-tuning für Schweizerdeutsch",
            "Keine Cloud-Abhängigkeit",
            "Unbegrenzte Minuten (keine API-Kosten)",
            "Integration in Protokoll-Workflow",
            "Automatische Zusammenfassung per LLM"
        ]
    )

    # ===== FOLIE 8: Webseiten-Suche (Lieferobjekt E) =====
    add_content_slide(
        prs,
        "Lieferobjekt E: Interaktive Webseiten-Suche",
        [
            "Web-Crawler: Scrapy-basiert, respektiert robots.txt, 1s Delay",
            "Ziel-Domains: ar.ch, ow.ch, nw.ch, sh.ch, sz.ch, zg.ch + Gemeinden",
            "Content-Extraktion: HTML → strukturierter Text, Metadaten, Kategorien",
            "Semantische Suche: BGE-M3 Embeddings + FAISS Vector Store",
            "Kategorisierung: Automatisch (Baurecht, Steuern, Bildung, etc.)",
            "RAG-Antworten: LLM generiert Antworten mit Quellenangaben",
            "Aktualisierung: Inkrementeller Crawl alle 24h",
            "Bürger-Interface: Einfache Frage → fundierte Antwort mit Links"
        ]
    )

    # ===== FOLIE 9: Baurecht-Beratung (Lieferobjekt F) =====
    add_content_slide(
        prs,
        "Lieferobjekt F: KI-unterstützte baurechtliche Beratung",
        [
            "Wissensquellen: Kantonale Baugesetze, Bauverordnungen, Zonenpläne",
            "  PBG, BauV, RPG, USG, NHG + Gerichtsentscheide (BGE, VGE)",
            "Dokumenten-Pipeline: PDF-Extraktion → Struktur → Chunking → Embeddings",
            "TypeDB Schema: Gesetze, Artikel, Absätze mit Verweisbeziehungen",
            "Hybrid-Suche: Vektor-Suche + Graph-Traversal für Verweise",
            "Antwort-Generierung: Strukturiert mit Rechtsgrundlagen-Zitaten",
            "Disclaimer: 'Keine Rechtsberatung - Bauamt kontaktieren'",
            "Kantonsspezifisch: Separate Wissensbasis pro Kanton"
        ]
    )

    # ===== FOLIE 10: RAG-Technologie =====
    add_content_slide(
        prs,
        "RAG-Engine: Retrieval Augmented Generation",
        [
            "TypeDB 3.x Knowledge Graph: Strukturierte Daten + Inferenz-Regeln",
            "FAISS Vector Store: Schnelle Similarity-Suche (>1M Dokumente)",
            "Multi-Strategie Retrieval:",
            "  Theme-basiert: 'Alle Dokumente zum Thema Baurecht'",
            "  Konzept-basiert: 'Dokumente die X erwähnen'",
            "  Graph-Traversal: 'Verknüpfte Gesetze zu Artikel Y'",
            "Hybrid-Ranking: Kombination aus Vektor + Keyword + Graph",
            "Explainable AI: Zeigt WARUM ein Dokument relevant ist",
            "Re-Ranking: Cross-Encoder für Top-10 Präzision"
        ]
    )

    # ===== FOLIE 11: Multi-Tenant für Kantone =====
    add_content_slide(
        prs,
        "Multi-Tenant Architektur für Kantone",
        [
            "Mandantenfähigkeit: Jeder Kanton = separater Tenant",
            "Datenisolation: Separate Datenbanken, keine Datenvermischung",
            "Konfigurierbar: Eigene Templates, Domains, Benutzer pro Kanton",
            "Gemeinsame Infrastruktur: LLM, Vector Store, API Gateway",
            "Skalierbar: Neue Kantone in Stunden onboarden",
            "White-Label: Eigenes Branding pro Kanton möglich",
            "Subdomain-Routing: ar.ki-plattform.ch, ow.ki-plattform.ch, etc.",
            "RBAC: Role-Based Access Control pro Organisation"
        ]
    )

    # ===== FOLIE 12: Sicherheit & Compliance =====
    add_two_column_slide(
        prs,
        "Sicherheit & Compliance",
        "Datenschutz",
        [
            "DSGVO / DSG vollständig konform",
            "EU/CH-Hosting (kein US Cloud Act)",
            "Verschlüsselung: TLS 1.3, AES-256 at rest",
            "Private LLM: Daten verlassen nie die Schweiz",
            "Audit-Logging: Alle Zugriffe protokolliert",
            "Löschkonzept: DSGVO Art. 17 implementiert"
        ],
        "Zertifizierungen (geplant)",
        [
            "ISO 27001 (Informationssicherheit)",
            "ISAE 3402 (Service Organization Controls)",
            "FINMA-konform (optional für Kantone)",
            "Barrierefreiheit: WCAG 2.1 AA / BITV 2.0",
            "GoBD-konform (Archivierung)",
            "Penetration Tests: Jährlich"
        ]
    )

    # ===== FOLIE 13: Technologie-Stack =====
    add_table_slide(
        prs,
        "Technologie-Stack",
        ["Komponente", "Technologie", "Zweck"],
        [
            ["LLM (Cloud)", "Claude 4.5 Sonnet", "Komplexe Analyse, Fallback"],
            ["LLM (Private)", "Llama 3.1 70B / Mistral", "On-Premise, datensouverän"],
            ["Embeddings", "BGE-M3", "Multilingual, 1024 dim"],
            ["Vector Store", "FAISS", "Schnelle Similarity-Suche"],
            ["Knowledge Graph", "TypeDB 3.x", "Strukturierte Daten + Inferenz"],
            ["Backend", "Node.js / Express", "API Server"],
            ["Speech-to-Text", "Azure Speech / Whisper", "Transkription"],
            ["Frontend", "HTML5 / Bootstrap", "Responsive UI"],
            ["Hosting", "DigitalOcean / Schweizer RZ", "Skalierbar, EU-konform"],
        ]
    )

    # ===== FOLIE 14: Implementierungsplan =====
    add_content_slide(
        prs,
        "Implementierungsplan",
        [
            "Phase 1 (Monat 1-2): Private LLM Setup",
            "  Schweizer Hosting-Partner, GPU-Infrastruktur, LLM-Deployment",
            "Phase 2 (Monat 2-3): Plattform-Anpassung",
            "  Multi-Tenant, LLM-Router, API-Anpassungen",
            "Phase 3 (Monat 3-4): Use Case Module",
            "  Webseiten-Crawler, Baurecht-RAG, erweiterte Transkription",
            "Phase 4 (Monat 4-5): Integration & Test",
            "  Kantone onboarden, Pilotbetrieb, Schulungen",
            "Phase 5 (Monat 5-6): Go-Live",
            "  Produktivbetrieb, Support-Prozesse, Monitoring"
        ]
    )

    # ===== FOLIE 15: Preismodell =====
    add_table_slide(
        prs,
        "Preismodell (Vorschlag)",
        ["Lieferobjekt", "Einmalig (CHF)", "Monatlich (CHF)", "Bemerkung"],
        [
            ["A: Aufbau Private LLM", "180'000", "-", "Setup, Hardware, Installation"],
            ["B: Betrieb 1. Jahr", "-", "12'000", "Inkl. Support, Updates, Hosting"],
            ["C: Verlängerung/Jahr", "-", "10'000", "Ab Jahr 2"],
            ["D: KI-Plattform", "80'000", "2'000", "Basis-Plattform"],
            ["E: Webseiten-Suche", "70'000", "1'500", "Crawler + Search"],
            ["F: Baurecht-Beratung", "120'000", "2'500", "Legal RAG"],
            ["G: Transkription", "40'000", "1'000", "Speech-to-Text"],
            ["GESAMT (alle LO)", "490'000", "19'000", "Paketpreis verhandelbar"],
        ]
    )

    # ===== FOLIE 16: Referenzen & Erfahrung =====
    add_content_slide(
        prs,
        "Unsere Erfahrung",
        [
            "10+ Jahre Erfahrung in Enterprise-Software-Entwicklung",
            "Fokus auf öffentliche Verwaltung im DACH-Raum",
            "TypeDB / Knowledge Graph Expertise",
            "KI/ML Integration seit 2020",
            "Microsoft Partner: Azure, Microsoft 365, Graph API",
            "Bestehende Kunden: [Referenzen auf Anfrage]",
            "Team: Erfahrene Entwickler, DevOps, Projektleitung",
            "Standort: Schweiz - kurze Wege, gleiche Zeitzone"
        ],
        "Referenzen und Testimonials auf Anfrage verfügbar"
    )

    # ===== FOLIE 17: Warum uns wählen =====
    add_two_column_slide(
        prs,
        "Warum unser Angebot?",
        "Technische Stärken",
        [
            "Bewährtes System im Einsatz",
            "Modulare, erweiterbare Architektur",
            "TypeDB Knowledge Graph (einzigartig)",
            "Private LLM Expertise",
            "RAG mit Explainability",
            "Multi-Tenant ready"
        ],
        "Strategische Vorteile",
        [
            "Schweizer Anbieter, lokaler Support",
            "Keine Abhängigkeit von US-Clouds",
            "Langfristige Partnerschaft",
            "Flexible Anpassungen",
            "Transparente Preisgestaltung",
            "Schnelle Umsetzung möglich"
        ]
    )

    # ===== FOLIE 18: Nächste Schritte =====
    add_content_slide(
        prs,
        "Nächste Schritte",
        [
            "1. Detailgespräch: Anforderungen und Fragen klären",
            "2. Live-Demo: System-Demonstration für Evaluationsteam",
            "3. Proof of Concept: Pilotprojekt mit einem Kanton",
            "4. Angebotsfinalisierung: Basierend auf Feedback",
            "5. Vertragsverhandlung: Auf Basis AGB Digitale Verwaltung Schweiz",
            "6. Kickoff: Projektstart nach Zuschlag"
        ]
    )

    # ===== FOLIE 19: Kontakt =====
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)

    # Hintergrund
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.33), Inches(7.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()

    # Titel
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12), Inches(1))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Kontakt & Fragen"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Kontaktinfo
    contact_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(12), Inches(3))
    tf = contact_box.text_frame
    tf.word_wrap = True

    contacts = [
        "[Ihr Name]",
        "[Ihre Firma]",
        "",
        "E-Mail: [ihre-email@domain.ch]",
        "Telefon: [+41 XX XXX XX XX]",
        "",
        "Wir freuen uns auf Ihre Rückfragen!"
    ]

    for i, line in enumerate(contacts):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(24) if i < 2 else Pt(20)
        p.font.bold = i < 2
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

    # Speichern - in Claude-webapp/docs Ordner
    output_path = os.path.join(
        r"c:\Users\kae\OneDrive - AALS Software AG\locara\source\repos\Claude-webapp\docs",
        "AMS_SSGI_Praesentation.pptx"
    )
    prs.save(output_path)
    print(f"[OK] Praesentation erstellt: {output_path}")
    return output_path

if __name__ == "__main__":
    create_ssgi_presentation()