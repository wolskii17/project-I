"""
Formatting helpers for the final report, following the college template
(presentation/BCE497J_PROJECT_REPORT_TEMPLATE.docx):

    A4; margins left 3.81 cm, right / top / bottom 2.54 cm
    Times New Roman 12 pt, 1.5 line spacing
    chapter heading 16 pt bold; section heading 14 pt, capitals; subsection heading 12 pt, capitals
    page numbers at the bottom centre: roman for the preliminary pages, arabic from Chapter 1
    captions not smaller than 10 pt

The table of contents and the lists of figures and tables are real Word fields, so their page
numbers are filled in by Word (build_report.py asks Word to update them after saving).
"""

import os

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Times New Roman"
MONO = "Courier New"
TEXT_WIDTH_CM = 21.0 - 3.81 - 2.54
CENTER, LEFT, JUSTIFY, RIGHT = (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
                                WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.RIGHT)


def _set_font(style_or_run, size, bold=None, italic=None, name=FONT):
    f = style_or_run.font
    f.name, f.size = name, Pt(size)
    f.color.rgb = RGBColor(0, 0, 0)
    if bold is not None:
        f.bold = bold
    if italic is not None:
        f.italic = italic
    rpr = style_or_run.element.get_or_add_rPr() if hasattr(style_or_run.element, "get_or_add_rPr") else style_or_run._r.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.append(fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        fonts.set(qn(attr), name)


def _field(paragraph, instruction, placeholder=""):
    """Inserts a Word field (PAGE, TOC ...) into the paragraph."""
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    begin.set(qn("w:dirty"), "true")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruction
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = placeholder
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for el in (begin, instr, separate, text, end):
        run._r.append(el)
    return run


class Report:
    def __init__(self):
        self.doc = Document()
        self._styles()
        s = self.doc.sections[0]
        self._page(s)
        self.figure_no = {}
        self.table_no = {}
        self.chapter = 0

    # ------------------------------------------------------------------ page and styles
    def _page(self, section):
        section.page_width, section.page_height = Cm(21.0), Cm(29.7)
        section.left_margin, section.right_margin = Cm(3.81), Cm(2.54)
        section.top_margin, section.bottom_margin = Cm(2.54), Cm(2.54)

    def _styles(self):
        st = self.doc.styles
        normal = st["Normal"]
        _set_font(normal, 12)
        pf = normal.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        pf.space_after, pf.space_before = Pt(8), Pt(0)
        pf.widow_control = True
        for name, size, before, after in (("Heading 1", 16, 0, 18), ("Heading 2", 14, 14, 8), ("Heading 3", 12, 10, 6)):
            h = st[name]
            _set_font(h, size, bold=True, italic=False)
            h.paragraph_format.space_before, h.paragraph_format.space_after = Pt(before), Pt(after)
            h.paragraph_format.keep_with_next = True
            h.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
            h.paragraph_format.alignment = CENTER if name == "Heading 1" else LEFT
        st["Heading 1"].paragraph_format.page_break_before = True      # every chapter starts a page
        for name in ("Figure Caption", "Table Caption"):
            c = st.add_style(name, 1)       # 1 = paragraph style
            c.base_style = normal
            _set_font(c, 11, bold=True)
            c.paragraph_format.alignment = CENTER
            c.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            c.paragraph_format.space_before = Pt(6)
            c.paragraph_format.space_after = Pt(12 if name == "Figure Caption" else 6)
            if name == "Table Caption":
                c.paragraph_format.keep_with_next = True
        for name in ("List Bullet", "List Number"):
            _set_font(st[name], 12)
        # Entries of the contents pages: single spaced, page number at the right margin after a dotted leader.
        for level, indent in ((1, 0.0), (2, 0.6)):
            t = st.add_style(f"TOC {level}", WD_STYLE_TYPE.PARAGRAPH, builtin=True)
            t.base_style = normal
            _set_font(t, 12)
            pf = t.paragraph_format
            pf.line_spacing_rule, pf.space_after, pf.left_indent = WD_LINE_SPACING.SINGLE, Pt(5), Cm(indent)
            pf.tab_stops.add_tab_stop(Cm(TEXT_WIDTH_CM), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)

    def footer_numbers(self, section, fmt, start=None, show=True):
        section.footer.is_linked_to_previous = False
        p = section.footer.paragraphs[0]
        for r in list(p.runs):
            r._r.getparent().remove(r._r)
        p.alignment = CENTER
        if show:
            _set_font(_field(p, "PAGE", "1"), 12)
        sect = section._sectPr
        num = sect.find(qn("w:pgNumType"))
        if num is None:
            num = OxmlElement("w:pgNumType")
            sect.append(num)
        num.set(qn("w:fmt"), fmt)
        if start is not None:
            num.set(qn("w:start"), str(start))

    def new_section(self):
        s = self.doc.add_section(WD_SECTION.NEW_PAGE)
        self._page(s)
        return s

    # ------------------------------------------------------------------ text
    def para(self, text="", size=12, bold=False, italic=False, align=JUSTIFY, after=8, before=0,
             spacing=1.5, keep_next=False, indent_cm=None):
        p = self.doc.add_paragraph()
        p.alignment = align
        pf = p.paragraph_format
        pf.space_after, pf.space_before = Pt(after), Pt(before)
        pf.line_spacing = spacing
        pf.keep_with_next = keep_next
        if indent_cm is not None:
            pf.left_indent = Cm(indent_cm)
        if text:
            _set_font(p.add_run(text), size, bold=bold, italic=italic)
        return p

    def runs(self, parts, align=JUSTIFY, after=8, size=12, spacing=1.5):
        """A paragraph built from (text, bold, italic) parts."""
        p = self.para(align=align, after=after, spacing=spacing)
        for text, bold, italic in parts:
            _set_font(p.add_run(text), size, bold=bold, italic=italic)
        return p

    def blank(self, n=1, size=12):
        for _ in range(n):
            self.para("", size=size, after=0)

    def page_break(self):
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def front_heading(self, text, toc=True, underline=False):
        """Centred heading of a preliminary page (DECLARATION, ABSTRACT ...). With toc=False the
        heading is an ordinary paragraph, so it is left out of the table of contents and the
        caller starts the page."""
        if toc:
            p = self.doc.add_paragraph(style="Heading 1")
            _set_font(p.add_run(text), 14, bold=True)
        else:
            p = self.para(text, size=14, bold=True, align=CENTER, after=18)
        p.runs[0].font.underline = underline
        p.alignment = CENTER
        return p

    def chapter_heading(self, title, numbered=True):
        if numbered:
            self.chapter += 1
        p = self.doc.add_paragraph(style="Heading 1")
        if numbered:
            _set_font(p.add_run(f"CHAPTER {self.chapter}"), 12, bold=True)
            p.add_run().add_break(WD_BREAK.LINE)
        _set_font(p.add_run(title.upper()), 16, bold=True)
        self.section_no = 0
        return p

    def h2(self, title):
        self.section_no += 1
        self.sub_no = 0
        p = self.doc.add_paragraph(style="Heading 2")
        _set_font(p.add_run(f"{self.chapter}.{self.section_no} {title.upper()}"), 14, bold=True)
        return p

    def h3(self, title):
        self.sub_no += 1
        p = self.doc.add_paragraph(style="Heading 3")
        _set_font(p.add_run(f"{self.chapter}.{self.section_no}.{self.sub_no} {title.upper()}"), 12, bold=True)
        return p

    def appendix_heading(self, title):
        p = self.doc.add_paragraph(style="Heading 2")
        _set_font(p.add_run(title.upper()), 14, bold=True)
        return p

    def body(self, text):
        return self.para(text)

    def bullets(self, items, style="List Bullet"):
        for item in items:
            p = self.doc.add_paragraph(style=style)
            p.alignment = JUSTIFY
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(4)
            if isinstance(item, tuple):          # (bold lead, rest)
                _set_font(p.add_run(item[0]), 12, bold=True)
                _set_font(p.add_run(item[1]), 12)
            else:
                _set_font(p.add_run(item), 12)

    def numbered(self, items):
        # A fresh numbering instance per list, so each list starts again at 1.
        numbering = self.doc.part.numbering_part.numbering_definitions._numbering
        style_num = self.doc.styles["List Number"].element.pPr.numPr.numId.val
        abstract_id = [n for n in numbering.findall(qn("w:num")) if n.numId == style_num][0].abstractNumId.val
        num = numbering.add_num(abstract_id)
        override = num.add_lvlOverride(ilvl=0)
        override.add_startOverride(1)
        for item in items:
            p = self.doc.add_paragraph(style="List Number")
            p.alignment = JUSTIFY
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(4)
            numPr = p._p.get_or_add_pPr().get_or_add_numPr()
            numPr.get_or_add_numId().val = num.numId
            numPr.get_or_add_ilvl().val = 0
            _set_font(p.add_run(item), 12)

    def equation(self, text):
        return self.para(text, italic=True, align=CENTER, before=4, after=10)

    def code(self, text, size=8.5):
        """A source listing: monospace, single spaced, one paragraph per line."""
        for line in text.rstrip("\n").split("\n"):
            p = self.doc.add_paragraph()
            p.alignment = LEFT
            pf = p.paragraph_format
            pf.line_spacing, pf.space_after, pf.space_before = 1.0, Pt(0), Pt(0)
            _set_font(p.add_run(line if line else " "), size, name=MONO)
        self.para("", size=6, after=4, spacing=1.0)

    # ------------------------------------------------------------------ figures and tables
    def figure(self, path, caption, width_cm=14.4):
        p = self.doc.add_paragraph()
        p.alignment = CENTER
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.space_after, p.paragraph_format.line_spacing = Pt(2), 1.0
        p.add_run().add_picture(path, width=Cm(min(width_cm, TEXT_WIDTH_CM)))
        n = self.figure_no[self.chapter] = self.figure_no.get(self.chapter, 0) + 1
        c = self.doc.add_paragraph(style="Figure Caption")
        _set_font(c.add_run(f"Figure {self.chapter}.{n} {caption}"), 11, bold=True)
        return f"Figure {self.chapter}.{n}"

    def next_figure(self):
        return f"Figure {self.chapter}.{self.figure_no.get(self.chapter, 0) + 1}"

    def next_table(self, prefix=None):
        key = prefix or self.chapter
        return f"Table {key}.{self.table_no.get(key, 0) + 1}"

    def table(self, headers, rows, caption, widths_cm=None, size=10.5, prefix=None, bold_rows=(), align_right_from=None):
        key = prefix or self.chapter
        n = self.table_no[key] = self.table_no.get(key, 0) + 1
        c = self.doc.add_paragraph(style="Table Caption")
        _set_font(c.add_run(f"Table {key}.{n} {caption}"), 11, bold=True)
        t = self.doc.add_table(rows=1, cols=len(headers))
        t.style = "Table Grid"
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        if widths_cm is None:
            widths_cm = [TEXT_WIDTH_CM / len(headers)] * len(headers)

        def fill(cell, text, bold=False, shade=None, right=False):
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = RIGHT if right else LEFT
            pf = p.paragraph_format
            pf.line_spacing, pf.space_after, pf.space_before = 1.0, Pt(2), Pt(2)
            _set_font(p.add_run(str(text)), size, bold=bold)
            if shade:
                tcPr = cell._tc.get_or_add_tcPr()
                shd = OxmlElement("w:shd")
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:color"), "auto")
                shd.set(qn("w:fill"), shade)
                tcPr.append(shd)

        for i, h in enumerate(headers):
            fill(t.rows[0].cells[i], h, bold=True, shade="E7E6E6")
        trPr = t.rows[0]._tr.get_or_add_trPr()        # repeat the header row on each page
        hdr = OxmlElement("w:tblHeader")
        hdr.set(qn("w:val"), "true")
        trPr.append(hdr)
        for r_i, row in enumerate(rows):
            cells = t.add_row().cells
            for i, v in enumerate(row):
                fill(cells[i], v, bold=r_i in bold_rows, right=align_right_from is not None and i >= align_right_from)
        if len(rows) <= 14:                             # a short table stays on one page
            for row in t.rows[:-1]:
                for cell in row.cells:
                    cell.paragraphs[0].paragraph_format.keep_with_next = True
        for row in t.rows:
            cant = OxmlElement("w:cantSplit")          # a row never breaks across pages
            row._tr.get_or_add_trPr().append(cant)
            for i, w in enumerate(widths_cm):
                row.cells[i].width = Cm(w)
        self.para("", size=6, after=6, spacing=1.0)
        return f"Table {key}.{n}"

    # ------------------------------------------------------------------ fields
    def toc(self, instruction):
        p = self.doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        _field(p, instruction, "Right-click and choose Update Field to build this list.")
        return p

    def update_fields_on_open(self):
        settings = self.doc.settings.element
        el = OxmlElement("w:updateFields")
        el.set(qn("w:val"), "true")
        settings.append(el)

    def save(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.doc.save(path)
