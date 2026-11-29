#!/usr/bin/env python3
"""Build submission .docx files from submission/src/*.md with pandoc, then post-process for journal norms:
Times New Roman 12 pt, black headings, double-spaced body (manuscript), bordered tables (10 pt), A4 with 2.54 cm margins,
continuous line numbers (manuscript) and page numbers in the footer."""
import re, shutil, subprocess, sys, zipfile
from pathlib import Path
H = Path(__file__).resolve().parent
OUT = H / "build"; OUT.mkdir(exist_ok=True)

FOOTER = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
          '<w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
          '<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
          '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>'
          '</w:p></w:ftr>')
BORDERS = ('<w:tblBorders>' + ''.join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
           for s in ("top", "left", "bottom", "right", "insideH", "insideV")) + '</w:tblBorders>')


def post(docx, line_numbers, double):
    tmp = docx.with_suffix(".tmp")
    zin = zipfile.ZipFile(docx); zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "word/styles.xml":
            s = data.decode()
            s = re.sub(r"<w:rFonts [^>]*/>", "", s)
            s = re.sub(r"<w:color [^>]*/>", "", s)
            s = re.sub(r"<w:rPrDefault>\s*<w:rPr>", '<w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" '
                       'w:cs="Times New Roman" w:eastAsia="Times New Roman"/>', s, count=1)
            s = re.sub(r'<w:sz w:val="\d+"\s*/>\s*<w:szCs w:val="\d+"\s*/>', lambda m: m.group(0), s)
            if double:  # body paragraphs double spaced
                for sid in ("BodyText", "FirstParagraph"):
                    s = re.sub(rf'(<w:style [^>]*w:styleId="{sid}"[^>]*>.*?<w:pPr>)', r'\1<w:spacing w:line="480" w:lineRule="auto"/>', s, count=1, flags=re.S)
            # compact (tables) at 10 pt
            data = s.encode()
        elif item.filename == "word/document.xml":
            s = data.decode()
            s = s.replace('<w:tblStyle w:val="Table" />', '<w:tblStyle w:val="Table" />' + BORDERS)
            def small(m):  # 10 pt text inside tables only
                t = m.group(0)
                t = re.sub(r"<w:r>(?!<w:rPr>)", '<w:r><w:rPr><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>', t)
                t = re.sub(r"<w:r><w:rPr>(?!<w:sz )", '<w:r><w:rPr><w:sz w:val="20"/><w:szCs w:val="20"/>', t)
                t = t.replace('<w:pStyle w:val="Compact" />', '<w:pStyle w:val="Compact" /><w:spacing w:before="20" w:after="20" w:line="240" w:lineRule="auto"/>')
                return t
            s = re.sub(r"<w:tbl>.*?</w:tbl>", small, s, flags=re.S)
            sect = ('<w:sectPr><w:footerReference w:type="default" r:id="rIdFooter1"/>'
                    '<w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" '
                    'w:header="708" w:footer="708" w:gutter="0"/>'
                    + ('<w:lnNumType w:countBy="1" w:restart="continuous"/>' if line_numbers else '') + '</w:sectPr>')
            s = re.sub(r"<w:sectPr\s*/>|<w:sectPr>.*?</w:sectPr>(?=</w:body>)", sect, s, flags=re.S)
            if 'xmlns:r=' not in s[:2000]:
                s = s.replace("<w:document ", '<w:document xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
            data = s.encode()
        elif item.filename == "docProps/core.xml":
            data = data.decode().replace("<dc:creator></dc:creator>", "<dc:creator>P. N. Bhargav Teja; Ragavan K</dc:creator>").encode()
        elif item.filename == "word/_rels/document.xml.rels":
            s = data.decode().replace("</Relationships>", '<Relationship Id="rIdFooter1" Type="http://schemas.openxmlformats.org/'
                                       'officeDocument/2006/relationships/footer" Target="footer1.xml"/></Relationships>')
            data = s.encode()
        elif item.filename == "[Content_Types].xml":
            s = data.decode().replace("</Types>", '<Override PartName="/word/footer1.xml" ContentType="application/'
                                       'vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
            data = s.encode()
        zout.writestr(item, data)
    zout.writestr("word/footer1.xml", FOOTER)
    zout.close(); zin.close(); shutil.move(tmp, docx)


def fix_lists(text):
    """pandoc needs a blank line before a list that follows a paragraph line."""
    out, prev = [], ""
    for line in text.split("\n"):
        is_item = bool(re.match(r"^\s*(- |\d+\. )", line))
        prev_item = bool(re.match(r"^\s*(- |\d+\. )", prev))
        if is_item and prev.strip() and not prev_item and not prev.lstrip().startswith("|"):
            out.append("")
        out.append(line); prev = line
    return "\n".join(out)


def build(src, out, line_numbers, double):
    o = OUT / out
    tmp = OUT / ("_" + src); tmp.write_text(fix_lists((H / "src" / src).read_text()))
    subprocess.run(["pandoc", str(tmp), "-f", "markdown+pipe_tables", "-o", str(o)], check=True); tmp.unlink()
    post(o, line_numbers, double)
    return o


if __name__ == "__main__":
    for f in sys.argv[1:] or ["manuscript", "supplement", "cover_letter"]:
        p = build(f"{f}.md", f"{f}.docx", line_numbers=(f == "manuscript"), double=(f == "manuscript"))
        print(p)
