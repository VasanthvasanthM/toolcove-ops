# -*- coding: utf-8 -*-
"""Shared page furniture for the operations handbooks.

One house style in one place, so the three documents look like a set rather
than three documents that happen to be about the same estate.
"""
import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
)

INK = colors.HexColor('#1b1f24')
MUTED = colors.HexColor('#5b6572')
RULE = colors.HexColor('#d6dbe2')
ACCENT = colors.HexColor('#1f5fa8')
WARN = colors.HexColor('#b4541a')
WARN_BG = colors.HexColor('#fdf1e7')
OK = colors.HexColor('#2f6d50')
OK_BG = colors.HexColor('#eef5f0')
COST = colors.HexColor('#6b3fa0')
COST_BG = colors.HexColor('#f3eefa')

CONTENT_W = 170 * mm

_s = getSampleStyleSheet()

H1 = ParagraphStyle('H1', parent=_s['Title'], fontName='Helvetica-Bold',
                    fontSize=20, leading=24, textColor=INK, alignment=TA_LEFT,
                    spaceAfter=2)
SUB = ParagraphStyle('SUB', parent=_s['Normal'], fontName='Helvetica',
                     fontSize=9.5, leading=13.5, textColor=MUTED, spaceAfter=15)
H2 = ParagraphStyle('H2', parent=_s['Heading2'], fontName='Helvetica-Bold',
                    fontSize=12, leading=15, textColor=INK,
                    spaceBefore=16, spaceAfter=5)
H3 = ParagraphStyle('H3', parent=_s['Heading3'], fontName='Helvetica-Bold',
                    fontSize=10, leading=13.5, textColor=ACCENT,
                    spaceBefore=11, spaceAfter=3)
BODY = ParagraphStyle('BODY', parent=_s['Normal'], fontName='Helvetica',
                      fontSize=9.5, leading=14, textColor=INK, spaceAfter=6)
SMALL = ParagraphStyle('SMALL', parent=BODY, fontSize=8.5, leading=12,
                       textColor=MUTED, spaceAfter=4)
CELL = ParagraphStyle('CELL', parent=BODY, fontSize=8.8, leading=12.2,
                      spaceAfter=0)
CELLB = ParagraphStyle('CELLB', parent=CELL, fontName='Helvetica-Bold')
MONO = ParagraphStyle('MONO', parent=CELL, fontName='Courier', fontSize=8.4)


def doc(path, title, subject):
    return SimpleDocTemplate(
        path, pagesize=A4,
        leftMargin=20 * mm, rightMargin=20 * mm,
        topMargin=18 * mm, bottomMargin=20 * mm,
        title=title, author='Vasanth M', subject=subject,
    )


def footer(canvas, document):
    canvas.saveState()
    canvas.setFont('Helvetica', 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(20 * mm, 12 * mm, document.title)
    canvas.drawRightString(190 * mm, 12 * mm, 'Page %d' % canvas.getPageNumber())
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.4)
    canvas.line(20 * mm, 15 * mm, 190 * mm, 15 * mm)
    canvas.restoreState()


def table(rows, widths, header=True, zebra=True):
    t = Table(rows, colWidths=widths, hAlign='LEFT', repeatRows=1 if header else 0)
    style = [
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
        ('LINEBELOW', (0, 0), (-1, -2), 0.4, RULE),
        ('BOX', (0, 0), (-1, -1), 0.6, RULE),
    ]
    if header:
        style += [('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#f2f4f7')),
                  ('LINEBELOW', (0, 0), (-1, 0), 0.8, RULE)]
    if zebra:
        for i in range(1 if header else 0, len(rows)):
            if i % 2 == 0:
                style.append(('BACKGROUND', (0, i), (-1, i), colors.HexColor('#fafbfc')))
    t.setStyle(TableStyle(style))
    return t


def note(text, kind='warn'):
    bg, bar = {'warn': (WARN_BG, WARN), 'ok': (OK_BG, OK), 'cost': (COST_BG, COST)}[kind]
    t = Table([[Paragraph(text, CELL)]], colWidths=[CONTENT_W - 6 * mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), bg),
        ('LINEBEFORE', (0, 0), (0, -1), 2.2, bar),
        ('LEFTPADDING', (0, 0), (-1, -1), 9),
        ('RIGHTPADDING', (0, 0), (-1, -1), 9),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
    ]))
    return t


def steps(items):
    """A numbered list where the numbers mean sequence, because these do."""
    rows = [[Paragraph(str(i + 1), CELLB), Paragraph(text, CELL)]
            for i, text in enumerate(items)]
    t = Table(rows, colWidths=[9 * mm, CONTENT_W - 15 * mm], hAlign='LEFT')
    t.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TEXTCOLOR', (0, 0), (0, -1), ACCENT),
    ]))
    return t


def today():
    return datetime.date.today().isoformat()


SITES = [
    ('qr-barcode-generator-hub', 'qr', 119),
    ('pdf-compress-merge', 'pdf', 91),
    ('image-converter-suite', 'image', 91),
    ('wasm-audio-video-studio', 'media', 175),
    ('client-side-background-remover', 'bgremover', 399),
    ('copywriter-text-toolkit', 'text', 175),
    ('time-date-age-suite', 'time', 553),
    ('loan-emi-prepayment-suite', 'emi', 308),
    ('gst-sales-tax-margin-calculator', 'gst', 161),
    ('ecommerce-margin-fba-calculator', 'fba', 343),
    ('property-rental-yield-roi-calculator', 'rental', 161),
    ('privacy-terms-compliance-generator', 'legal', 147),
    ('social-character-aspect-ratio-master', 'social', 147),
    ('css-svg-wave-blob-generator', 'waves', 287),
    ('whatsapp-link-widget-builder', 'walink', 161),
    ('endless-runner-jump-game', 'runner', 224),
    ('price-guessr', 'guess', 98),
    ('higher-or-lower', 'higherlower', 77),
]

__all__ = [
    'INK', 'MUTED', 'RULE', 'ACCENT', 'WARN', 'OK', 'CONTENT_W',
    'H1', 'SUB', 'H2', 'H3', 'BODY', 'SMALL', 'CELL', 'CELLB', 'MONO',
    'doc', 'footer', 'table', 'note', 'steps', 'today', 'SITES',
    'Paragraph', 'Spacer', 'PageBreak', 'mm',
]
