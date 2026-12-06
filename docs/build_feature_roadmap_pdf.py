"""Render the feature roadmap HTML as a searchable PDF using ReportLab."""
from pathlib import Path

from bs4 import BeautifulSoup
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "Safe_Sector_Feature_Roadmap.html"
OUTPUT = HERE / "Safe_Sector_30_Feature_Roadmap.pdf"
soup = BeautifulSoup(SOURCE.read_text(encoding="utf-8"), "html.parser")

navy = colors.HexColor("#101624")
gold = colors.HexColor("#BA9057")
muted = colors.HexColor("#526177")
line = colors.HexColor("#C5CBD4")
blue = colors.HexColor("#E9EEF4")
base = getSampleStyleSheet()
styles = {
    "eyebrow": ParagraphStyle("eyebrow", parent=base["Normal"], fontName="Helvetica-Bold",
                              fontSize=9, leading=12, textColor=gold, spaceAfter=10),
    "title": ParagraphStyle("title", parent=base["Title"], fontName="Helvetica-Bold",
                            fontSize=30, leading=35, textColor=navy, spaceAfter=12),
    "lead": ParagraphStyle("lead", parent=base["Normal"], fontSize=12, leading=17,
                           textColor=muted, spaceAfter=14),
    "h2": ParagraphStyle("h2", parent=base["Heading2"], fontSize=17, leading=22,
                         textColor=navy, spaceBefore=15, spaceAfter=8),
    "h3": ParagraphStyle("h3", parent=base["Heading3"], fontSize=11.5, leading=14,
                         textColor=navy, spaceAfter=5),
    "body": ParagraphStyle("body", parent=base["BodyText"], fontSize=9.6, leading=13.4,
                           textColor=navy, spaceAfter=5),
    "small": ParagraphStyle("small", parent=base["BodyText"], fontSize=9,
                            leading=12.4, textColor=muted, spaceAfter=5),
    "table": ParagraphStyle("table", parent=base["BodyText"], fontSize=8.3,
                            leading=11, textColor=navy),
}


def para(text, style="body"):
    return Paragraph(text, styles[style])


def feature_block(node):
    title = node.find("h3").get_text(" ", strip=True)
    parts = [para(title, "h3")]
    for item in node.find_all("p", recursive=False):
        # ReportLab accepts b tags and plain text. Convert code to a monospace font.
        markup = item.decode_contents().replace("<code>", '<font face="Courier">').replace(
            "</code>", "</font>")
        parts.append(para(markup))
    table = Table([[parts]], colWidths=[178 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
        ("LINEBEFORE", (0, 0), (0, -1), 3, gold),
        ("BOX", (0, 0), (-1, -1), .4, line),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return [table, Spacer(1, 7)]


story = [Spacer(1, 25 * mm), para("SAFE SECTOR / IMPLEMENTATION PLAN", "eyebrow"),
         para("30-feature roadmap", "title"),
         para("Build the essential map workflow first, then add confidence, comparison, operational checks, and polished outputs.", "lead"),
         HRFlowable(width="100%", thickness=2, color=gold), Spacer(1, 10 * mm),
         para("10 essential features  |  10 practical extensions  |  10 advanced features", "h3"),
         Spacer(1, 11 * mm),
         para("Designed for the current Streamlit app: Overview, Risk Map, Predict a Cell, Patrol Allocation, Simulation, Model Evaluation, and How It Works."),
         Spacer(1, 20 * mm),
         para("Prepared 27 November 2026", "small"), PageBreak()]

lead = soup.select_one("p.lead")
story.append(para(lead.get_text(" ", strip=True), "lead"))
story.append(para("How to use this plan", "h2"))
for i, item in enumerate(soup.select_one("ol.steps").find_all("li"), 1):
    story.append(para(f"<b>{i}.</b> {item.get_text(' ', strip=True)}"))
story.append(Spacer(1, 5 * mm))
story.append(para(soup.select_one("div.banner").get_text(" ", strip=True), "small"))

for heading in soup.find_all("h2"):
    heading_text = heading.get_text(strip=True)
    if heading_text in ("How to use this plan",):
        continue
    if heading_text == "Implementation order and files" or heading_text.startswith(
        ("Practical extensions", "Advanced features")
    ):
        story.append(PageBreak())
    story.extend([para(heading.get_text(" ", strip=True), "h2"), HRFlowable(
        width="100%", thickness=1, color=gold), Spacer(1, 5)])
    sibling = heading.find_next_sibling()
    while sibling and sibling.name != "h2":
        if sibling.name == "p" and "phaseintro" in sibling.get("class", []):
            story.append(para(sibling.get_text(" ", strip=True), "small"))
        elif sibling.name == "div" and "feature" in sibling.get("class", []):
            story.extend(feature_block(sibling))
        elif sibling.name == "table":
            rows = []
            for tr in sibling.find_all("tr"):
                rows.append([para(td.get_text(" ", strip=True), "table") for td in tr.find_all(["th", "td"])])
            table = Table(rows, colWidths=[39 * mm, 66 * mm, 73 * mm], repeatRows=1)
            table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .4, line),
                                       ("BACKGROUND", (0, 0), (-1, 0), blue),
                                       ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                       ("LEFTPADDING", (0, 0), (-1, -1), 6),
                                       ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                                       ("TOPPADDING", (0, 0), (-1, -1), 6),
                                       ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
            story.append(table)
        elif sibling.name == "ol" and "checklist" in sibling.get("class", []):
            for i, item in enumerate(sibling.find_all("li"), 1):
                story.append(para(f"<b>{i}.</b> {item.get_text(' ', strip=True)}"))
        elif sibling.name == "div" and "banner" in sibling.get("class", []):
            story.append(para(sibling.get_text(" ", strip=True), "small"))
        sibling = sibling.find_next_sibling()


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(line)
    canvas.line(16 * mm, 16 * mm, 194 * mm, 16 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(muted)
    canvas.drawString(16 * mm, 11 * mm, "Safe Sector | 30-feature roadmap")
    canvas.drawRightString(194 * mm, 11 * mm, str(doc.page))
    canvas.restoreState()


doc = SimpleDocTemplate(str(OUTPUT), pagesize=A4, rightMargin=16 * mm, leftMargin=16 * mm,
                        topMargin=18 * mm, bottomMargin=21 * mm, title="Safe Sector - 30 Feature Roadmap",
                        author="Safe Sector")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUTPUT)
