
import os, csv, pathlib
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

BASE = pathlib.Path(r"D:\Uni of Birjand\articles\adel\article1")
OUT = BASE / "Article1_Appendices.docx"

def set_style(doc):
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(11)
    pf = style.paragraph_format
    pf.line_spacing = 2
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)

def h1(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(14)
    run.font.name = 'Times New Roman'
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    return p

def h2(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    return p

def para(doc, text="", indent=True, bold=False, italic=False, size=11, align=None, space_before=0, space_after=0, line_spacing=2):
    p = doc.add_paragraph()
    if align:
        p.alignment = align
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)
    run.font.name = 'Times New Roman'
    pf = p.paragraph_format
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    if indent:
        pf.first_line_indent = Inches(0.5)
    return p

def add_table(doc, headers, rows, col_widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Light List Accent 1'
    hdr = t.rows[0].cells
    for i,h in enumerate(headers):
        hdr[i].text = h
        for pr in hdr[i].paragraphs:
            pr.runs[0].bold = True
            pr.runs[0].font.size = Pt(9)
            pr.runs[0].font.name = 'Times New Roman'
            pr.paragraph_format.line_spacing = 1
    for row in rows:
        rc = t.add_row().cells
        for i,v in enumerate(row):
            rc[i].text = str(v)
            for pr in rc[i].paragraphs:
                for run in pr.runs:
                    run.font.size = Pt(9)
                    run.font.name = 'Times New Roman'
                pr.paragraph_format.line_spacing = 1
    doc.add_paragraph() # spacing
    return t

def page_break(doc):
    doc.add_page_break()

doc = Document()
set_style(doc)

# Title
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Appendices")
run.bold = True
run.font.size = Pt(16)
run.font.name = 'Times New Roman'
p.paragraph_format.space_after = Pt(12)

para(doc, "Mapping the Intellectual Structure of High-Performance Sport Ecosystem Research: A Null-Calibrated Co-Word and Thematic-Evolution Analysis of Governance, Innovation and Talent Development, 2013-2025", indent=False, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=12)

# Appendix A
h1(doc, "Appendix A. Scopus search strategy and corpus construction")
para(doc, "Source: Scopus (Elsevier). Search field: TITLE-ABS-KEY. Search date: 30 September 2026. Date range filter: 2013-2025 (inclusive). No language filter applied at the query stage; non-English records were excluded during screening (Step 1).")
para(doc, "Full Boolean query string:", indent=False, bold=True, space_before=6, space_after=2)
para(doc, '( "sport ecosystem" OR "sport system" OR "sport network" OR "sport value chain" OR "innovation ecosystem" OR "entrepreneurial ecosystem" ) AND ( "elite sport" OR "high performance sport" OR "professional sport" OR "athlete*" )', indent=False, line_spacing=1.15, space_after=6)
para(doc, "The asterisk in athlete* captures athlete, athletes, athletic, and athletics. The search returned 623 records. After removing one duplicate and 33 non-English records, 589 English-language records remained for analysis (584 journal articles, 5 reviews). The 33 non-English records comprised Spanish (12), Chinese (6), German (4), Portuguese (4), Russian (3), French (2), and Croatian (2). Per-year record counts for the analysed corpus are reported in Table 1.")

page_break(doc)

# Appendix B
h1(doc, "Appendix B. High-frequency unigram exclusion list (criterion C3f)")
para(doc, "Criterion C3f removes candidate unigrams that appear in a standard high-frequency English word list. The filter is applied to unigrams only; multiword terms are evaluated under the other criteria. The complete excluded-unigram list (N = 1,193 unique tokens; 1,195 entries in the source list) is reproduced below, one token per line, in alphabetical order.")
hf_path = BASE / "tables" / "AppendixB_high_frequency_unigrams.txt"
if hf_path.exists():
    tokens = [ln.strip() for ln in hf_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    para(doc, f"Total tokens: {len(tokens)}", indent=False, bold=True, space_before=6, space_after=6)
    # compact multi-column-like listing as a table for readability
    cols = 6
    rows = []
    for i in range(0, len(tokens), cols):
        row = tokens[i:i+cols]
        row += [""] * (cols - len(row))
        rows.append(row)
    add_table(doc, [f"Col {i+1}" for i in range(cols)], rows)
else:
    para(doc, "[AppendixB_high_frequency_unigrams.txt not found]", indent=False, italic=True)

page_break(doc)

# Appendix E
h1(doc, "Appendix E. Full community partition (Louvain, resolution 1.1)")
para(doc, "The table lists every concept family assigned to each of the ten communities (C0-C9) in the final co-occurrence network (669 nodes, 5,061 edges). Families are listed in descending order of degree within community; degree and weighted degree refer to the full network. Community labels used in the main text are interpretive summaries; the membership below is the complete partition.")
cent_path = BASE / "tables" / "T3_network_centrality.csv"
if cent_path.exists():
    rows_by = {}
    with open(cent_path, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows_by.setdefault(int(r["cluster"]), []).append(r)
    labels = {
        0: "Elite-sport system / performance management",
        1: "Research methods and study design",
        2: "Physical conditioning and training load",
        3: "Talent identification and development",
        4: "Sport governance and policy",
        5: "Innovation and technology adoption",
        6: "Health, wellbeing, and athlete welfare",
        7: "Events, commercialisation, and media",
        8: "Female athletes and gender",
        9: "Parasport and disability",
    }
    for c in range(10):
        members = rows_by.get(c, [])
        members.sort(key=lambda x: (-int(x["degree"]), -float(x.get("strength", x.get("weighted_degree",0))), x["label"]))
        label = labels.get(c, "")
        h2(doc, f"Community C{c}: {label} (n = {len(members)})")
        table_rows = [[m["label"], m["degree"], f'{float(m.get("strength", m.get("weighted_degree",0))):.0f}', f'{float(m["betweenness"]):.4f}', m.get("layer","")] for m in members]
        add_table(doc, ["Concept family", "Degree", "Strength", "Betweenness", "Layer"], table_rows)
else:
    para(doc, "[T3_network_centrality.csv not found]", indent=False, italic=True)

doc.save(OUT)
print(OUT)
print(OUT.exists(), OUT.stat().st_size)
