import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

def generate_report(pdf_save_path, data):
    styles = getSampleStyleSheet()

    # Custom Cyber-Forensic Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=colors.HexColor('#0F172A')
    )

    sub_title_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#2563EB')
    )

    section_heading = ParagraphStyle(
        'SecHeading',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=8
    )

    body_style = ParagraphStyle(
        'ReportBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#334155')
    )

    doc = SimpleDocTemplate(
        pdf_save_path,
        pagesize=A4,
        rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36
    )

    story = []

    # 1. Official Header Banner
    logo_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "static", "logo.png")

    header_data = []
    if os.path.exists(logo_path):
        logo_img = RLImage(logo_path, width=0.8*inch, height=0.8*inch)
        header_text = [
            Paragraph("DEEPFORENSIC AI — DIGITAL FORENSIC REPORT", title_style),
            Paragraph("Automated Multi-Modal Evidence Screening & Deepfake Verification System", sub_title_style)
        ]
        header_table = Table([[logo_img, header_text]], colWidths=[1.0*inch, 6.0*inch])
        header_table.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ]))
        story.append(header_table)
    else:
        story.append(Paragraph("DEEPFORENSIC AI — DIGITAL FORENSIC REPORT", title_style))
        story.append(Paragraph("Automated Multi-Modal Evidence Screening System", sub_title_style))

    story.append(Spacer(1, 12))

    # 2. Evidence Classification & Integrity Block
    is_ai = data.get("is_ai", False)
    verdict_str = data.get("verdict", "Authentic / Real Image")
    conf_val = data.get("confidence", 0.0)

    verdict_color = colors.HexColor('#DC2626') if is_ai else colors.HexColor('#059669')
    verdict_bg = colors.HexColor('#FEE2E2') if is_ai else colors.HexColor('#DCFCE7')

    verdict_style = ParagraphStyle(
        'VerdictBadgeText',
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=verdict_color
    )

    evidence_rows = [
        ["Evidence ID:", data.get("evidence_id", "N/A")],
        ["Filename:", data.get("filename", "N/A")],
        ["MIME File Type:", data.get("file_type", "N/A")],
        ["SHA-256 Fingerprint:", Paragraph(data.get("sha256", "N/A"), body_style)],
        ["Upload Timestamp:", data.get("uploaded", "N/A")],
        ["Classification Verdict:", Paragraph(f"<b>{verdict_str}</b>", verdict_style)],
        ["AI Probability / Confidence:", f"{data.get('score', 0)}% (Confidence: {conf_val}%)"],
        ["Assessment Status:", data.get("status", "N/A")]
    ]

    t_evidence = Table(evidence_rows, colWidths=[2.2 * inch, 4.8 * inch])
    t_evidence.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#F8FAFC')),
        ('BACKGROUND', (0,5), (1,5), verdict_bg),
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_evidence)
    story.append(Spacer(1, 16))

    # 3. Forensic Anomaly & Indicators Table
    story.append(Paragraph("Forensic Anomaly & Indicator Analysis", section_heading))

    indicators = data.get("indicators", [])
    if indicators:
        for ind in indicators:
            story.append(Paragraph(f"• {ind}", body_style))
            story.append(Spacer(1, 3))
    else:
        story.append(Paragraph("• No significant synthetic anomalies or manipulation signatures were detected.", body_style))

    story.append(Spacer(1, 16))

    # 4. Embedded Visual Artifact Maps (ELA Map & 2D FFT Spectrum Map)
    story.append(Paragraph("Multi-Modal Visual Artifact Maps", section_heading))

    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ela_rel = data.get("ela")
    fft_rel = data.get("fft")

    ela_full = os.path.join(base_dir, ela_rel.lstrip("/")) if ela_rel else None
    fft_full = os.path.join(base_dir, fft_rel.lstrip("/")) if fft_rel else None

    map_cells = []
    if ela_full and os.path.exists(ela_full):
        ela_img = RLImage(ela_full, width=3.2*inch, height=2.2*inch)
        map_cells.append([Paragraph("<b>JPEG Error Level Analysis (ELA) Map</b>", body_style), ela_img])
    if fft_full and os.path.exists(fft_full):
        fft_img = RLImage(fft_full, width=3.2*inch, height=2.2*inch)
        map_cells.append([Paragraph("<b>2D FFT Frequency Spectrum Grid Map</b>", body_style), fft_img])

    if map_cells:
        t_maps = Table(map_cells, colWidths=[3.5 * inch, 3.5 * inch])
        t_maps.setStyle(TableStyle([
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(t_maps)

    story.append(Spacer(1, 20))

    # 5. Courtroom Chain-of-Custody & Legal Disclaimer Block
    story.append(Paragraph("Chain of Custody & Legal Disclaimer Notice", section_heading))
    notice_text = (
        "<b>Chain of Custody Notice:</b> This automated forensic report was generated by DeepForensic AI Enterprise System. "
        "The cryptographic SHA-256 fingerprint recorded above guarantees file-level tamper verification. "
        "This screening report combines PyTorch deep learning, 2D Fast Fourier Transform (FFT) grid analysis, and JPEG ELA residuals "
        "to assist human forensic investigators in court proceedings."
    )
    story.append(Paragraph(notice_text, body_style))
    story.append(Spacer(1, 15))

    # Digital Signature Line
    sig_data = [
        ["Examined By:", "DeepForensic AI Engine v2.0"],
        ["Investigator Signature:", "___________________________"],
        ["Verification Timestamp:", data.get("uploaded", "N/A")]
    ]
    t_sig = Table(sig_data, colWidths=[2.2*inch, 4.8*inch])
    t_sig.setStyle(TableStyle([
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('TEXTCOLOR', (0,0), (-1,-1), colors.HexColor('#475569')),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_sig)

    doc.build(story)
