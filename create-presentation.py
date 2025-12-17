"""
PowerPoint Präsentation Generator
Erstellt eine Präsentation über den Claude Verwaltungsassistent
mit Fokus auf Knowledge Graph und Graph-Traversierung
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Folie 1: Titelfolie
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # Blank

    # Titel
    title_box = slide1.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = "Claude Verwaltungsassistent"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(25, 118, 210)  # Blau
    title_para.alignment = PP_ALIGN.CENTER

    # Untertitel
    subtitle_box = slide1.shapes.add_textbox(Inches(1), Inches(3.5), Inches(8), Inches(1))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "KI-gestützte Meeting-Verwaltung mit Adaptive Knowledge Graph"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(24)
    subtitle_para.alignment = PP_ALIGN.CENTER

    # Datum
    date_box = slide1.shapes.add_textbox(Inches(1), Inches(6.5), Inches(8), Inches(0.5))
    date_frame = date_box.text_frame
    date_frame.text = "30. November 2025"
    date_para = date_frame.paragraphs[0]
    date_para.font.size = Pt(14)
    date_para.alignment = PP_ALIGN.CENTER

    # Folie 2: Überblick Features
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])

    title2 = slide2.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    title2_frame = title2.text_frame
    title2_frame.text = "System-Überblick"
    title2_para = title2_frame.paragraphs[0]
    title2_para.font.size = Pt(36)
    title2_para.font.bold = True
    title2_para.font.color.rgb = RGBColor(25, 118, 210)

    features_box = slide2.shapes.add_textbox(Inches(1), Inches(1.8), Inches(8), Inches(5))
    tf = features_box.text_frame
    tf.word_wrap = True

    features = [
        ("✅", "Swiss German Transkription", "Präzise Spracherkennung mit Azure Speech SDK"),
        ("✅", "Meeting-Verwaltung", "Dynamische Formulare für alle Meeting-Typen"),
        ("✅", "TypeDB Integration", "Graph-Datenbank für strukturierte Wissensspeicherung"),
        ("✅", "MCP Server", "Remote Integration für PDF-Verarbeitung"),
        ("✅", "Adaptive Knowledge Graph", "Automatische Dokumenten-Organisation"),
        ("✅", "BYOKG-RAG", "Intelligente Graph-basierte Dokumentensuche")
    ]

    for icon, title, desc in features:
        p = tf.add_paragraph()
        p.text = f"{icon} {title}"
        p.font.size = Pt(18)
        p.font.bold = True
        p.space_after = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = f"    {desc}"
        p2.font.size = Pt(14)
        p2.font.color.rgb = RGBColor(100, 100, 100)
        p2.space_after = Pt(12)

    # Folie 3: Adaptive Knowledge Graph
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])

    title3 = slide3.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    title3_frame = title3.text_frame
    title3_frame.text = "Adaptive Knowledge Graph"
    title3_para = title3_frame.paragraphs[0]
    title3_para.font.size = Pt(36)
    title3_para.font.bold = True
    title3_para.font.color.rgb = RGBColor(25, 118, 210)

    # Konzept Box
    concept_box = slide3.shapes.add_textbox(Inches(1), Inches(1.8), Inches(8), Inches(2))
    cf = concept_box.text_frame
    cf.word_wrap = True

    p1 = cf.paragraphs[0]
    p1.text = "Automatische Wissensorganisation"
    p1.font.size = Pt(20)
    p1.font.bold = True
    p1.space_after = Pt(10)

    p2 = cf.add_paragraph()
    p2.text = "Dokumente werden beim Upload automatisch analysiert und in einen Knowledge Graph eingeordnet:"
    p2.font.size = Pt(14)
    p2.space_after = Pt(8)

    benefits = [
        "🎯 Theme Extraction: Identifiziert Hauptthemen (Verkehr, Finanzen, etc.)",
        "🔍 Concept Recognition: Erkennt wichtige Konzepte und Entitäten",
        "📊 Auto-Classification: Ordnet Dokumente automatisch zu",
        "🔗 Relationship Mapping: Verknüpft ähnliche Dokumente"
    ]

    for benefit in benefits:
        p = cf.add_paragraph()
        p.text = benefit
        p.font.size = Pt(14)
        p.level = 0
        p.space_after = Pt(6)

    # Architecture Box
    arch_box = slide3.shapes.add_textbox(Inches(1), Inches(4.2), Inches(8), Inches(2.5))
    af = arch_box.text_frame
    af.word_wrap = True

    pa = af.paragraphs[0]
    pa.text = "Technische Architektur:"
    pa.font.size = Pt(16)
    pa.font.bold = True
    pa.space_after = Pt(8)

    arch_points = [
        "TypeDB Graph Database (Multi-hop Reasoning)",
        "Async Document Upload Hook (Non-blocking)",
        "Claude AI für semantische Analyse",
        "Multi-Strategy Retrieval (Theme, Entity, Meeting, Similarity)"
    ]

    for point in arch_points:
        p = af.add_paragraph()
        p.text = f"• {point}"
        p.font.size = Pt(13)
        p.space_after = Pt(4)

    # Folie 4: Graph-Traversierung (BYOKG-RAG)
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])

    title4 = slide4.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    title4_frame = title4.text_frame
    title4_frame.text = "Graph-Traversierung (BYOKG-RAG)"
    title4_para = title4_frame.paragraphs[0]
    title4_para.font.size = Pt(36)
    title4_para.font.bold = True
    title4_para.font.color.rgb = RGBColor(25, 118, 210)

    # Erklärung
    explain_box = slide4.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(1.2))
    ef = explain_box.text_frame
    ef.word_wrap = True

    ep = ef.paragraphs[0]
    ep.text = "Intelligente Dokumentensuche durch Graph-Navigation"
    ep.font.size = Pt(20)
    ep.font.bold = True
    ep.space_after = Pt(8)

    ep2 = ef.add_paragraph()
    ep2.text = "Statt einfacher Keyword-Suche nutzt das System strukturierte Beziehungen im Knowledge Graph"
    ep2.font.size = Pt(14)

    # Traversierung Steps
    steps_box = slide4.shapes.add_textbox(Inches(1), Inches(3), Inches(8), Inches(3.8))
    sf = steps_box.text_frame
    sf.word_wrap = True

    sp = sf.paragraphs[0]
    sp.text = "Beispiel: Suche nach \"Verkehrsplanung\""
    sp.font.size = Pt(18)
    sp.font.bold = True
    sp.space_after = Pt(12)

    # Step 1
    s1 = sf.add_paragraph()
    s1.text = "🧠 Schritt 1: Theme-basierte Suche"
    s1.font.size = Pt(15)
    s1.font.bold = True
    s1.space_after = Pt(4)

    s1_detail = sf.add_paragraph()
    s1_detail.text = "   → Findet Theme \"Verkehrsplanung\" im Graph"
    s1_detail.font.size = Pt(13)
    s1_detail.space_after = Pt(2)

    s1_detail2 = sf.add_paragraph()
    s1_detail2.text = "   → Traversiert document-classification Relation"
    s1_detail2.font.size = Pt(13)
    s1_detail2.space_after = Pt(2)

    s1_detail3 = sf.add_paragraph()
    s1_detail3.text = "   → Ergebnis: 3 Dokumente mit >0.4 Relevanz"
    s1_detail3.font.size = Pt(13)
    s1_detail3.font.color.rgb = RGBColor(76, 175, 80)  # Grün
    s1_detail3.space_after = Pt(10)

    # Step 2
    s2 = sf.add_paragraph()
    s2.text = "🔍 Schritt 2: Concept-basierte Erweiterung"
    s2.font.size = Pt(15)
    s2.font.bold = True
    s2.space_after = Pt(4)

    s2_detail = sf.add_paragraph()
    s2_detail.text = "   → Findet verwandte Concepts (Verkehr, Mobilität, Straßenbau)"
    s2_detail.font.size = Pt(13)
    s2_detail.space_after = Pt(2)

    s2_detail2 = sf.add_paragraph()
    s2_detail2.text = "   → Traversiert concept-mention Relation"
    s2_detail2.font.size = Pt(13)
    s2_detail2.space_after = Pt(2)

    s2_detail3 = sf.add_paragraph()
    s2_detail3.text = "   → Ergebnis: 2 zusätzliche Dokumente"
    s2_detail3.font.size = Pt(13)
    s2_detail3.font.color.rgb = RGBColor(76, 175, 80)
    s2_detail3.space_after = Pt(10)

    # Step 3
    s3 = sf.add_paragraph()
    s3.text = "✨ Schritt 3: Ergebnis-Aggregation"
    s3.font.size = Pt(15)
    s3.font.bold = True
    s3.space_after = Pt(4)

    s3_detail = sf.add_paragraph()
    s3_detail.text = "   → Sortiert nach Relevanz-Score"
    s3_detail.font.size = Pt(13)
    s3_detail.space_after = Pt(2)

    s3_detail2 = sf.add_paragraph()
    s3_detail2.text = "   → Top 10 Dokumente mit Reasoning für jedes Dokument"
    s3_detail2.font.size = Pt(13)

    # Folie 5: Explainable AI
    slide5 = prs.slides.add_slide(prs.slide_layouts[6])

    title5 = slide5.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    title5_frame = title5.text_frame
    title5_frame.text = "Explainable AI - Transparente Ergebnisse"
    title5_para = title5_frame.paragraphs[0]
    title5_para.font.size = Pt(32)
    title5_para.font.bold = True
    title5_para.font.color.rgb = RGBColor(25, 118, 210)

    # Beispiel Output
    output_box = slide5.shapes.add_textbox(Inches(1), Inches(1.6), Inches(8), Inches(5.2))
    output_box.fill.solid()
    output_box.fill.fore_color.rgb = RGBColor(245, 245, 245)
    output_box.line.color.rgb = RGBColor(200, 200, 200)

    of = output_box.text_frame
    of.word_wrap = True
    of.margin_left = Inches(0.2)
    of.margin_top = Inches(0.2)

    op = of.paragraphs[0]
    op.text = "📄 2 Dokument(e) automatisch zugeordnet"
    op.font.size = Pt(16)
    op.font.bold = True
    op.space_after = Pt(12)

    # Topic
    t1 = of.add_paragraph()
    t1.text = "Verkehrsplanung (2 von 5 verknüpft)"
    t1.font.size = Pt(15)
    t1.font.bold = True
    t1.space_after = Pt(8)

    # Methode
    m1 = of.add_paragraph()
    m1.text = "🧠 Methode: Knowledge Graph"
    m1.font.size = Pt(13)
    m1.font.color.rgb = RGBColor(25, 118, 210)
    m1.space_after = Pt(6)

    # Traversierung
    tr = of.add_paragraph()
    tr.text = "Graph-Traversierung:"
    tr.font.size = Pt(13)
    tr.font.italic = True
    tr.space_after = Pt(4)

    tr1 = of.add_paragraph()
    tr1.text = "   → Theme: Verkehrsplanung: 3 Dokumente"
    tr1.font.size = Pt(12)
    tr1.space_after = Pt(2)

    tr2 = of.add_paragraph()
    tr2.text = "   → Concept: Verkehr: 2 Dokumente"
    tr2.font.size = Pt(12)
    tr2.space_after = Pt(10)

    # Top Docs
    docs = of.add_paragraph()
    docs.text = "Top 3 Dokumente:"
    docs.font.size = Pt(13)
    docs.font.italic = True
    docs.space_after = Pt(6)

    d1 = of.add_paragraph()
    d1.text = "   • Verkehrskonzept_2024.pdf (85% Relevanz)"
    d1.font.size = Pt(12)
    d1.space_after = Pt(2)

    d1r = of.add_paragraph()
    d1r.text = "     ↳ Found via theme: Verkehrsplanung (85% relevant)"
    d1r.font.size = Pt(11)
    d1r.font.color.rgb = RGBColor(100, 100, 100)
    d1r.font.italic = True
    d1r.space_after = Pt(6)

    d2 = of.add_paragraph()
    d2.text = "   • Strassenplanung_Gemeinde.pdf (78% Relevanz)"
    d2.font.size = Pt(12)
    d2.space_after = Pt(2)

    d2r = of.add_paragraph()
    d2r.text = "     ↳ Found via concept: Verkehr"
    d2r.font.size = Pt(11)
    d2r.font.color.rgb = RGBColor(100, 100, 100)
    d2r.font.italic = True
    d2r.space_after = Pt(6)

    d3 = of.add_paragraph()
    d3.text = "   • Mobilitaetsplan_2025.pdf (72% Relevanz)"
    d3.font.size = Pt(12)
    d3.space_after = Pt(2)

    d3r = of.add_paragraph()
    d3r.text = "     ↳ Found via theme: Mobilität"
    d3r.font.size = Pt(11)
    d3r.font.color.rgb = RGBColor(100, 100, 100)
    d3r.font.italic = True

    # Folie 6: Preismodell
    slide6 = prs.slides.add_slide(prs.slide_layouts[6])

    title6 = slide6.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    title6_frame = title6.text_frame
    title6_frame.text = "Preismodell: Fair & Transparent"
    title6_para = title6_frame.paragraphs[0]
    title6_para.font.size = Pt(36)
    title6_para.font.bold = True
    title6_para.font.color.rgb = RGBColor(25, 118, 210)

    # Pricing Philosophy
    phil_box = slide6.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(1))
    pf = phil_box.text_frame
    pf.word_wrap = True

    pp = pf.paragraphs[0]
    pp.text = "💡 Bezahle nur für das, was du nutzt"
    pp.font.size = Pt(20)
    pp.font.bold = True
    pp.space_after = Pt(6)

    pp2 = pf.add_paragraph()
    pp2.text = "Kleiner Basisbetrag für Entwicklung + nutzungsbasierte Abrechnung"
    pp2.font.size = Pt(14)
    pp2.font.color.rgb = RGBColor(100, 100, 100)

    # Pricing Structure
    pricing_box = slide6.shapes.add_textbox(Inches(1), Inches(2.8), Inches(8), Inches(4))
    prf = pricing_box.text_frame
    prf.word_wrap = True

    # Base Fee
    base_p = prf.paragraphs[0]
    base_p.text = "📊 Basisbetrag"
    base_p.font.size = Pt(18)
    base_p.font.bold = True
    base_p.font.color.rgb = RGBColor(76, 175, 80)
    base_p.space_after = Pt(8)

    base_price = prf.add_paragraph()
    base_price.text = "CHF 299.- / Monat"
    base_price.font.size = Pt(24)
    base_price.font.bold = True
    base_price.space_after = Pt(4)

    base_detail = prf.add_paragraph()
    base_detail.text = "Entgelt für Systementwicklung, Wartung und Basisinfrastruktur"
    base_detail.font.size = Pt(12)
    base_detail.font.color.rgb = RGBColor(100, 100, 100)
    base_detail.space_after = Pt(6)

    base_includes = prf.add_paragraph()
    base_includes.text = "Inkludiert:"
    base_includes.font.size = Pt(13)
    base_includes.font.bold = True
    base_includes.space_after = Pt(4)

    includes = [
        "• Hosting und Server-Infrastruktur",
        "• TypeDB Graph-Datenbank",
        "• System-Updates und Bugfixes",
        "• Email-Support"
    ]

    for inc in includes:
        ip = prf.add_paragraph()
        ip.text = inc
        ip.font.size = Pt(12)
        ip.space_after = Pt(2)

    # Usage-based
    usage_p = prf.add_paragraph()
    usage_p.text = "\n💳 Nutzungsbasierte Abrechnung"
    usage_p.font.size = Pt(18)
    usage_p.font.bold = True
    usage_p.font.color.rgb = RGBColor(33, 150, 243)
    usage_p.space_after = Pt(8)

    usage_items = [
        ("Transkription (Swiss German)", "CHF 0.15 / Minute"),
        ("AI Meeting-Zusammenfassung", "CHF 2.50 / Meeting"),
        ("Knowledge Graph Auto-Extraktion", "CHF 0.30 / Dokument"),
        ("BYOKG-RAG Abfrage", "CHF 0.05 / Abfrage"),
        ("PDF-Verarbeitung (OCR)", "CHF 0.20 / Dokument"),
        ("Zusätzlicher Storage", "CHF 5.00 / 10 GB")
    ]

    for service, price in usage_items:
        up = prf.add_paragraph()
        up.text = f"• {service}"
        up.font.size = Pt(12)
        up.space_after = Pt(2)

        up_price = prf.add_paragraph()
        up_price.text = f"  {price}"
        up_price.font.size = Pt(11)
        up_price.font.bold = True
        up_price.font.color.rgb = RGBColor(33, 150, 243)
        up_price.space_after = Pt(4)

    # Folie 7: Preisbeispiel
    slide7 = prs.slides.add_slide(prs.slide_layouts[6])

    title7 = slide7.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    title7_frame = title7.text_frame
    title7_frame.text = "Preisbeispiel: Typische Gemeinde"
    title7_para = title7_frame.paragraphs[0]
    title7_para.font.size = Pt(32)
    title7_para.font.bold = True
    title7_para.font.color.rgb = RGBColor(25, 118, 210)

    # Example Box
    example_box = slide7.shapes.add_textbox(Inches(1), Inches(1.6), Inches(8), Inches(5.2))
    example_box.fill.solid()
    example_box.fill.fore_color.rgb = RGBColor(245, 250, 255)
    example_box.line.color.rgb = RGBColor(25, 118, 210)
    example_box.line.width = Pt(2)

    exf = example_box.text_frame
    exf.word_wrap = True
    exf.margin_left = Inches(0.3)
    exf.margin_top = Inches(0.3)

    # Scenario
    scenario_p = exf.paragraphs[0]
    scenario_p.text = "Gemeinderat mit 4 Sitzungen/Monat"
    scenario_p.font.size = Pt(18)
    scenario_p.font.bold = True
    scenario_p.space_after = Pt(12)

    # Base
    base_calc = exf.add_paragraph()
    base_calc.text = "Basisbetrag:"
    base_calc.font.size = Pt(14)
    base_calc.font.bold = True
    base_calc.space_after = Pt(4)

    base_val = exf.add_paragraph()
    base_val.text = "CHF 299.-"
    base_val.font.size = Pt(16)
    base_val.font.color.rgb = RGBColor(76, 175, 80)
    base_val.space_after = Pt(10)

    # Usage
    usage_calc = exf.add_paragraph()
    usage_calc.text = "Nutzungskosten:"
    usage_calc.font.size = Pt(14)
    usage_calc.font.bold = True
    usage_calc.space_after = Pt(6)

    calc_items = [
        ("4 Meetings à 90 Min. Transkription", "4 × 90 × CHF 0.15", "CHF 54.00"),
        ("4 AI Zusammenfassungen", "4 × CHF 2.50", "CHF 10.00"),
        ("20 Dokumente Auto-Extraktion", "20 × CHF 0.30", "CHF 6.00"),
        ("50 RAG-Abfragen", "50 × CHF 0.05", "CHF 2.50"),
        ("10 PDFs OCR", "10 × CHF 0.20", "CHF 2.00")
    ]

    total_usage = 0
    for desc, calc, amount in calc_items:
        ci_p = exf.add_paragraph()
        ci_p.text = f"• {desc}"
        ci_p.font.size = Pt(12)
        ci_p.space_after = Pt(2)

        ci_calc = exf.add_paragraph()
        ci_calc.text = f"  {calc} = {amount}"
        ci_calc.font.size = Pt(11)
        ci_calc.font.color.rgb = RGBColor(100, 100, 100)
        ci_calc.space_after = Pt(4)

        # Extract amount
        total_usage += float(amount.replace("CHF ", ""))

    # Subtotal
    subtotal_p = exf.add_paragraph()
    subtotal_p.text = f"\nNutzung Total: CHF {total_usage:.2f}"
    subtotal_p.font.size = Pt(14)
    subtotal_p.font.bold = True
    subtotal_p.space_after = Pt(12)

    # Total
    total_line = exf.add_paragraph()
    total_line.text = "─" * 40
    total_line.font.size = Pt(14)
    total_line.space_after = Pt(6)

    total_p = exf.add_paragraph()
    total_p.text = f"Gesamtkosten: CHF {299 + total_usage:.2f} / Monat"
    total_p.font.size = Pt(20)
    total_p.font.bold = True
    total_p.font.color.rgb = RGBColor(25, 118, 210)
    total_p.space_after = Pt(10)

    savings_p = exf.add_paragraph()
    savings_p.text = "💡 Transparente Abrechnung - jede Position nachvollziehbar"
    savings_p.font.size = Pt(12)
    savings_p.font.italic = True
    savings_p.font.color.rgb = RGBColor(76, 175, 80)

    # Folie 8: Vorteile
    slide8 = prs.slides.add_slide(prs.slide_layouts[6])

    title8 = slide8.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    title8_frame = title8.text_frame
    title8_frame.text = "Ihre Vorteile"
    title8_para = title8_frame.paragraphs[0]
    title8_para.font.size = Pt(36)
    title8_para.font.bold = True
    title8_para.font.color.rgb = RGBColor(25, 118, 210)

    benefits_box = slide8.shapes.add_textbox(Inches(1), Inches(1.6), Inches(8), Inches(5.2))
    bf = benefits_box.text_frame
    bf.word_wrap = True

    main_benefits = [
        ("⚡", "Zeitersparnis",
         "Automatische Transkription, Zusammenfassung und Dokumenten-Linking sparen bis zu 80% Nachbereitungszeit"),

        ("🎯", "Höhere Präzision",
         "KI-gestützte Analyse reduziert menschliche Fehler und findet relevante Informationen zuverlässig"),

        ("🧠", "Intelligente Suche",
         "Graph-Traversierung findet Zusammenhänge, die traditionelle Suchen übersehen würden"),

        ("💡", "Explainable AI",
         "Jedes Suchergebnis zeigt transparent, WARUM es relevant ist - keine Black Box"),

        ("💰", "Faire Kosten",
         "Pay-per-Use bedeutet: Kleine Gemeinden zahlen weniger, keine versteckten Kosten"),

        ("🔒", "Datenschutz",
         "Schweizer Hosting, TypeDB on-premise möglich, DSGVO-konform")
    ]

    for icon, title, desc in main_benefits:
        bp = bf.add_paragraph()
        bp.text = f"{icon} {title}"
        bp.font.size = Pt(16)
        bp.font.bold = True
        bp.space_after = Pt(4)

        bd = bf.add_paragraph()
        bd.text = f"   {desc}"
        bd.font.size = Pt(12)
        bd.font.color.rgb = RGBColor(80, 80, 80)
        bd.space_after = Pt(12)

    # Folie 9: Kontakt & Next Steps
    slide9 = prs.slides.add_slide(prs.slide_layouts[6])

    title9 = slide9.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    title9_frame = title9.text_frame
    title9_frame.text = "Nächste Schritte"
    title9_para = title9_frame.paragraphs[0]
    title9_para.font.size = Pt(36)
    title9_para.font.bold = True
    title9_para.font.color.rgb = RGBColor(25, 118, 210)

    steps_final = slide9.shapes.add_textbox(Inches(1.5), Inches(2), Inches(7), Inches(3))
    stf = steps_final.text_frame
    stf.word_wrap = True

    next_steps = [
        ("1️⃣", "Demo-Zugang", "Kostenlos testen für 30 Tage"),
        ("2️⃣", "Schulung", "2h Online-Training für Ihr Team"),
        ("3️⃣", "Pilot-Phase", "3 Monate mit reduziertem Basisbetrag (CHF 199.-)"),
        ("4️⃣", "Go-Live", "Voller Funktionsumfang, volle Transparenz")
    ]

    for num, step, desc in next_steps:
        sp = stf.add_paragraph()
        sp.text = f"{num} {step}"
        sp.font.size = Pt(18)
        sp.font.bold = True
        sp.space_after = Pt(4)

        sd = stf.add_paragraph()
        sd.text = f"   {desc}"
        sd.font.size = Pt(14)
        sd.font.color.rgb = RGBColor(100, 100, 100)
        sd.space_after = Pt(14)

    # Contact
    contact_box = slide9.shapes.add_textbox(Inches(1.5), Inches(5.5), Inches(7), Inches(1.5))
    contact_box.fill.solid()
    contact_box.fill.fore_color.rgb = RGBColor(25, 118, 210)

    ctf = contact_box.text_frame
    ctf.word_wrap = True

    ctp = ctf.paragraphs[0]
    ctp.text = "📧 Kontakt aufnehmen"
    ctp.font.size = Pt(18)
    ctp.font.bold = True
    ctp.font.color.rgb = RGBColor(255, 255, 255)
    ctp.alignment = PP_ALIGN.CENTER
    ctp.space_after = Pt(8)

    email_p = ctf.add_paragraph()
    email_p.text = "info@aals-software.ch"
    email_p.font.size = Pt(16)
    email_p.font.color.rgb = RGBColor(255, 255, 255)
    email_p.alignment = PP_ALIGN.CENTER
    email_p.space_after = Pt(4)

    web_p = ctf.add_paragraph()
    web_p.text = "www.aals-software.ch"
    web_p.font.size = Pt(14)
    web_p.font.color.rgb = RGBColor(200, 230, 255)
    web_p.alignment = PP_ALIGN.CENTER

    # Save
    output_path = r"C:\Users\kae\OneDrive - AALS Software AG\locara\source\repos\Claude-webapp\docs\Claude_Verwaltungsassistent_Praesentation.pptx"
    prs.save(output_path)
    print(f"Praesentation erstellt: {output_path}")
    return output_path

if __name__ == "__main__":
    create_presentation()
