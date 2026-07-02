from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"
OUTPUT = DOCS / "CreativeHub课程设计报告.docx"

NAVY = "2C3E50"
BLUE = "3498DB"
BLUE_DARK = "2C7FC0"
RED = "E74C3C"
INK = "1F2937"
MUTED = "6B7280"
LINE = "DDE3EA"
LIGHT_BLUE = "EAF3FB"
LIGHT_GRAY = "F2F4F7"
WHITE = "FFFFFF"

FONT_LATIN = "Calibri"
FONT_CJK = "Arial Unicode MS"
FONT_CODE = "Consolas"

PAGE_WIDTH_DXA = 9360
TABLE_INDENT_DXA = 120


def set_run_font(run, size=None, bold=None, color=INK, italic=None, code=False):
    name = FONT_CODE if code else FONT_LATIN
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), FONT_CJK if not code else FONT_CODE)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_borders(table, color=LINE, size=6):
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = borders.find(qn(f"w:{edge}"))
        if tag is None:
            tag = OxmlElement(f"w:{edge}")
            borders.append(tag)
        tag.set(qn("w:val"), "single")
        tag.set(qn("w:sz"), str(size))
        tag.set(qn("w:color"), color)


def set_table_geometry(table, widths, indent=TABLE_INDENT_DXA):
    assert sum(widths) == PAGE_WIDTH_DXA
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    tbl_pr = table._tbl.tblPr

    layout = tbl_pr.find(qn("w:tblLayout"))
    if layout is None:
        layout = OxmlElement("w:tblLayout")
        tbl_pr.append(layout)
    layout.set(qn("w:type"), "fixed")

    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(PAGE_WIDTH_DXA))
    tbl_w.set(qn("w:type"), "dxa")

    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), str(indent))
    tbl_ind.set(qn("w:type"), "dxa")

    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(width))
        grid.append(col)

    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            width = widths[idx]
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(width))
            tc_w.set(qn("w:type"), "dxa")
            set_cell_margins(cell)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    tr_pr.append(header)


def configure_styles(doc):
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = FONT_LATIN
    normal._element.rPr.rFonts.set(qn("w:ascii"), FONT_LATIN)
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), FONT_LATIN)
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CJK)
    normal.font.size = Pt(11)
    normal.font.color.rgb = RGBColor.from_string(INK)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.1

    heading_specs = {
        "Heading 1": (16, BLUE_DARK, 16, 8),
        "Heading 2": (13, BLUE_DARK, 12, 6),
        "Heading 3": (12, NAVY, 8, 4),
    }
    for name, (size, color, before, after) in heading_specs.items():
        style = styles[name]
        style.font.name = FONT_LATIN
        style._element.rPr.rFonts.set(qn("w:ascii"), FONT_LATIN)
        style._element.rPr.rFonts.set(qn("w:hAnsi"), FONT_LATIN)
        style._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CJK)
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    caption = styles["Caption"]
    caption.font.name = FONT_LATIN
    caption._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_CJK)
    caption.font.size = Pt(9)
    caption.font.color.rgb = RGBColor.from_string(MUTED)
    caption.paragraph_format.space_before = Pt(4)
    caption.paragraph_format.space_after = Pt(8)


def configure_section(section):
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)


def add_field(paragraph, instruction):
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruction
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.extend([begin, instr, separate, text, end])
    set_run_font(run, size=9, color=MUTED)


def set_header_footer(section):
    header = section.header
    p = header.paragraphs[0]
    for run in list(p.runs):
        p._p.remove(run._r)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run("CreativeHub  |  创意作品展示平台课程设计报告")
    set_run_font(run, size=9, color=MUTED)

    footer = section.footer
    p = footer.paragraphs[0]
    for run in list(p.runs):
        p._p.remove(run._r)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run("第 ")
    set_run_font(run, size=9, color=MUTED)
    add_field(p, "PAGE")
    run = p.add_run(" 页")
    set_run_font(run, size=9, color=MUTED)

    section.different_first_page_header_footer = True
    for first_part in (section.first_page_header, section.first_page_footer):
        first_p = first_part.paragraphs[0]
        for run in list(first_p.runs):
            first_p._p.remove(run._r)


def add_paragraph(doc, text="", bold_prefix=None, align=None, after=6, first_line=True):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.1
    if first_line:
        p.paragraph_format.first_line_indent = Inches(0.28)
    if align is not None:
        p.alignment = align
    if bold_prefix and text.startswith(bold_prefix):
        r1 = p.add_run(bold_prefix)
        set_run_font(r1, bold=True)
        r2 = p.add_run(text[len(bold_prefix):])
        set_run_font(r2)
    else:
        r = p.add_run(text)
        set_run_font(r)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.167
    r = p.add_run(text)
    set_run_font(r)
    return p


def add_number(doc, text):
    p = doc.add_paragraph(style="List Number")
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.167
    r = p.add_run(text)
    set_run_font(r)
    return p


def add_callout(doc, title, text, fill=LIGHT_BLUE):
    table = doc.add_table(rows=1, cols=1)
    set_table_geometry(table, [PAGE_WIDTH_DXA])
    set_table_borders(table, color=fill, size=6)
    cell = table.cell(0, 0)
    set_cell_shading(cell, fill)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(title)
    set_run_font(r, size=10.5, bold=True, color=NAVY)
    p = cell.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.1
    r = p.add_run(text)
    set_run_font(r, size=10.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_table(doc, headers, rows, widths, font_size=9.5):
    table = doc.add_table(rows=1, cols=len(headers))
    set_table_geometry(table, widths)
    set_table_borders(table)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    header = table.rows[0]
    repeat_table_header(header)
    for idx, text in enumerate(headers):
        cell = header.cells[idx]
        set_cell_shading(cell, LIGHT_GRAY)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text)
        set_run_font(r, size=font_size, bold=True, color=NAVY)
    for row in rows:
        cells = table.add_row().cells
        for idx, text in enumerate(row):
            p = cells[idx].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(str(text))
            set_run_font(r, size=font_size)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


def add_caption(doc, text):
    p = doc.add_paragraph(style="Caption")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, size=9, color=MUTED)


def add_code_block(doc, code):
    table = doc.add_table(rows=1, cols=1)
    set_table_geometry(table, [PAGE_WIDTH_DXA])
    set_table_borders(table, color=LINE, size=4)
    cell = table.cell(0, 0)
    set_cell_shading(cell, "F8FAFC")
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    for idx, line in enumerate(code.splitlines()):
        if idx:
            r = p.add_run()
            r.add_break()
        r = p.add_run(line)
        set_run_font(r, size=8.2, color="334155", code=True)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def find_font(size, bold=False):
    candidates = [
        "/System/Library/Fonts/STHeiti Medium.ttc" if bold else "/System/Library/Fonts/STHeiti Light.ttc",
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size=size)
    return ImageFont.load_default()


def centered_text(draw, box, text, font, fill):
    x1, y1, x2, y2 = box
    bbox = draw.multiline_textbbox((0, 0), text, font=font, spacing=6, align="center")
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]
    draw.multiline_text(
        ((x1 + x2 - width) / 2, (y1 + y2 - height) / 2),
        text,
        font=font,
        fill=fill,
        spacing=6,
        align="center",
    )


def rounded_box(draw, box, fill, outline=LINE, radius=18, width=3):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=f"#{outline}", width=width)


def draw_arrow(draw, start, end, color=f"#{BLUE}", width=5):
    draw.line([start, end], fill=color, width=width)
    x, y = end
    draw.polygon([(x, y), (x - 14, y - 9), (x - 14, y + 9)], fill=color)


def build_architecture_image():
    path = ASSETS / "architecture.png"
    img = Image.new("RGB", (1500, 820), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    title_font = find_font(40, True)
    box_font = find_font(28, True)
    small_font = find_font(22)
    draw.text((70, 42), "CreativeHub 系统架构", font=title_font, fill=f"#{NAVY}")

    boxes = [
        ((70, 150, 390, 310), LIGHT_BLUE, "表现层\nVue 3 页面与组件", "首页 / 详情 / 搜索\n创作者中心"),
        ((590, 150, 910, 310), "F2F4F7", "应用层\nRouter + Pinia", "路由守卫 / 状态派生\n持久化与业务动作"),
        ((1110, 150, 1430, 310), "FDECEA", "服务层\nExpress Upload API", "Multer 校验\nOSS SDK 上传"),
        ((250, 500, 570, 660), "F2F4F7", "本地数据", "Mock 初始化\nlocalStorage 持久化"),
        ((930, 500, 1250, 660), LIGHT_BLUE, "云端媒体", "阿里云 OSS\n图片 / 视频对象"),
    ]
    for box, fill, title, detail in boxes:
        rounded_box(draw, box, f"#{fill}")
        x1, y1, x2, y2 = box
        centered_text(draw, (x1, y1 + 20, x2, y1 + 88), title, box_font, f"#{NAVY}")
        centered_text(draw, (x1 + 15, y1 + 82, x2 - 15, y2 - 10), detail, small_font, f"#{MUTED}")

    draw_arrow(draw, (390, 230), (590, 230))
    draw_arrow(draw, (910, 230), (1110, 230))
    draw_arrow(draw, (750, 310), (470, 500))
    draw_arrow(draw, (1270, 310), (1090, 500))
    img.save(path)
    return path


def build_upload_image():
    path = ASSETS / "upload_flow.png"
    img = Image.new("RGB", (1500, 520), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    title_font = find_font(38, True)
    box_font = find_font(24, True)
    small_font = find_font(19)
    draw.text((70, 35), "作品媒体上传流程", font=title_font, fill=f"#{NAVY}")
    steps = [
        ("1 选择文件", "图片≤10 MB\n视频≤500 MB"),
        ("2 读取元信息", "宽高、比例\n视频时长"),
        ("3 提交 /api", "FormData\n同源代理"),
        ("4 服务端校验", "Multer 类型\n与大小限制"),
        ("5 上传 OSS", "生成对象键\n返回公网 URL"),
        ("6 保存作品", "Pinia 状态\nlocalStorage"),
    ]
    x = 55
    for idx, (title, detail) in enumerate(steps):
        box = (x, 155, x + 205, 365)
        rounded_box(draw, box, "#F8FAFC", radius=14, width=2)
        centered_text(draw, (x + 10, 175, x + 195, 245), title, box_font, f"#{NAVY}")
        centered_text(draw, (x + 10, 245, x + 195, 345), detail, small_font, f"#{MUTED}")
        if idx < len(steps) - 1:
            draw_arrow(draw, (x + 205, 260), (x + 245, 260), width=4)
        x += 245
    img.save(path)
    return path


def add_cover(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(70)
    p.paragraph_format.space_after = Pt(16)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("课程设计报告")
    set_run_font(r, size=15, bold=True, color=BLUE_DARK)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(12)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("CreativeHub")
    set_run_font(r, size=32, bold=True, color=NAVY)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(24)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("创意作品展示与社区交流平台")
    set_run_font(r, size=18, color=BLUE_DARK)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(52)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("基于 Vue 3、Pinia、Element Plus 与阿里云 OSS 的响应式 Web 应用")
    set_run_font(r, size=11, color=MUTED)

    meta = doc.add_table(rows=5, cols=2)
    set_table_geometry(meta, [2500, 6860])
    set_table_borders(meta, color=WHITE, size=0)
    values = [
        ("项目名称", "CreativeHub 创意作品展示平台"),
        ("项目类型", "Web 前端课程设计 / 创意社区应用"),
        ("核心技术", "Vue 3、Vite、Vue Router、Pinia、Element Plus、Express、Ali-OSS"),
        ("文档版本", "V2.1（按当前项目结构更新）"),
        ("更新日期", "2026 年 7 月 2 日"),
    ]
    for row, (label, value) in zip(meta.rows, values):
        set_cell_shading(row.cells[0], LIGHT_GRAY)
        p = row.cells[0].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(label)
        set_run_font(r, size=10.5, bold=True, color=NAVY)
        p = row.cells[1].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(value)
        set_run_font(r, size=10.5)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(66)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("CreativeHub Project Documentation")
    set_run_font(r, size=9.5, color=MUTED)
    doc.add_page_break()


def add_summary(doc):
    doc.add_heading("摘要", level=1)
    add_paragraph(
        doc,
        "CreativeHub 是一个面向数字媒体技术、视觉传达、UI 设计、摄影与三维设计学习者的创意作品展示与社区交流平台。系统采用 Vue 3 Composition API 构建单页应用，以 Vue Router 组织前台展示区和创作者中心，以 Pinia 管理用户、作品、分类与互动状态，并通过 pinia-plugin-persistedstate 将课程演示数据持久化到浏览器 localStorage。作品图片和视频不再以内嵌 Base64 方式保存，而是由 Express 上传服务完成类型与大小校验，再通过 Ali-OSS SDK 写入阿里云对象存储。",
    )
    add_paragraph(
        doc,
        "当前版本围绕“浏览—互动—创作—管理”的完整流程实现首页五列响应式作品流、分类与标签浏览、搜索、排行榜、用户主页、作品详情、点赞收藏评论关注，以及仪表盘、作品管理、草稿箱、编辑发布和个人设置等功能。前台首页采用无侧栏布局，宽屏显示五列内容流，移动端自动调整为两列，兼顾信息密度与可用性。",
    )
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("关键词：")
    set_run_font(r, bold=True, color=NAVY)
    r = p.add_run("Vue 3；Pinia；响应式设计；作品社区；阿里云 OSS；课程设计")
    set_run_font(r)

    doc.add_heading("文档更新说明", level=2)
    add_callout(
        doc,
        "本次更新重点",
        "文档完全依据 2026 年 7 月 2 日工作区代码重新整理，修正旧版“图片 Base64 保存”的描述，补充 Express 上传服务、OSS 图片/视频存储、双服务统一启动、IPv6 开发服务器配置、无侧栏首页与五列响应式作品流等当前实现。",
    )
    doc.add_page_break()


def add_contents(doc):
    doc.add_heading("目录", level=1)
    contents = [
        "1  项目概述",
        "2  需求分析",
        "3  总体设计",
        "4  数据与状态设计",
        "5  核心功能实现",
        "6  界面与响应式设计",
        "7  系统测试与开发难点",
        "8  运行与部署",
        "9  项目目录结构",
        "10 总结与展望",
        "附录 A 路由清单",
        "附录 B 环境变量与演示账号",
    ]
    for item in contents:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(7)
        p.paragraph_format.left_indent = Inches(0.25)
        r = p.add_run(item)
        set_run_font(r, size=11.5, color=NAVY)
    doc.add_page_break()


def build_document():
    ASSETS.mkdir(parents=True, exist_ok=True)
    architecture = build_architecture_image()
    upload_flow = build_upload_image()

    doc = Document()
    configure_styles(doc)
    for section in doc.sections:
        configure_section(section)

    add_cover(doc)
    add_summary(doc)
    add_contents(doc)

    doc.add_heading("1 项目概述", level=1)
    doc.add_heading("1.1 项目背景", level=2)
    add_paragraph(
        doc,
        "数字媒体、视觉传达和交互设计课程通常会产生大量图片、视频、界面原型和三维渲染作品，但这些成果分散在个人文件夹、社交平台或临时作业提交系统中，缺少适合持续展示、分类检索和同伴互动的统一空间。CreativeHub 以校园创意作品社区为场景，将作品展示、创作者主页、互动反馈和个人作品管理整合到同一套 Web 应用中。",
    )
    doc.add_heading("1.2 建设目标", level=2)
    for item in [
        "建立清晰、低学习成本的作品浏览入口，支持推荐、最新、热门、分类、标签和搜索等发现方式。",
        "提供完整的社区互动能力，包括点赞、收藏、评论、关注以及预留的最佳作品投票能力。",
        "为创作者提供上传、编辑、草稿、发布、删除、统计和个人资料维护等后台工作流。",
        "采用组件化、状态集中管理和响应式布局，形成可维护、可演示、可继续扩展的课程设计工程。",
        "将图片和视频文件从业务状态中分离，改用对象存储 URL，降低 localStorage 容量压力。",
    ]:
        add_bullet(doc, item)

    doc.add_heading("1.3 当前版本边界", level=2)
    add_callout(
        doc,
        "实现边界",
        "本项目属于课程演示型单页应用。用户、作品、互动等结构化数据由 Mock 数据初始化并持久化到 localStorage；图片和视频使用阿里云 OSS。系统尚未接入正式业务数据库、服务端会话和生产级密码加密，因此不应直接作为公网生产系统部署。",
        fill="FDECEA",
    )

    doc.add_heading("2 需求分析", level=1)
    doc.add_heading("2.1 用户角色", level=2)
    add_table(
        doc,
        ["角色", "主要目标", "可执行操作"],
        [
            ("访客", "浏览与发现创意作品", "查看首页、分类、标签、搜索、排行榜、作品详情和用户主页"),
            ("登录用户", "参与社区互动", "点赞、收藏、评论、关注创作者、维护个人资料"),
            ("创作者", "发布和管理个人作品", "上传图片/视频、保存草稿、发布、编辑、删除、查看统计"),
        ],
        [1400, 2860, 5100],
    )

    doc.add_heading("2.2 功能需求", level=2)
    add_table(
        doc,
        ["模块", "功能要求", "当前实现"],
        [
            ("作品发现", "多种排序与分类入口", "推荐/最新/热门切换，分类、标签、搜索与排行榜"),
            ("作品展示", "高信息密度且适应不同屏幕", "桌面最多五列、移动端两列的响应式作品流"),
            ("作品详情", "展示媒体和创作信息", "多图、视频、缩略图、全屏查看、浏览量统计"),
            ("互动系统", "用户反馈与社交关系", "点赞、收藏、评论、关注、投票数据结构"),
            ("账号系统", "注册、登录和访问控制", "演示账号、本地持久化、路由守卫"),
            ("创作者中心", "内容生产与数据管理", "仪表盘、作品管理、上传编辑、草稿箱、设置"),
            ("媒体上传", "支持真实图片和视频地址", "Express + Multer + Ali-OSS，对象 URL 回写作品"),
        ],
        [1500, 3300, 4560],
    )

    doc.add_heading("2.3 非功能需求", level=2)
    for item in [
        "可用性：导航路径短，表单校验信息明确，常见操作提供成功或失败反馈。",
        "响应式：宽屏、中等屏幕和手机端均可正常浏览，作品列数随视口变化。",
        "可维护性：页面、组件、状态仓库、工具函数与服务端上传逻辑分层组织。",
        "可靠性：端口冲突使用 strictPort 直接报错；上传接口限制文件类型和大小。",
        "性能：路由页面使用动态 import 懒加载；图片采用 lazy loading；媒体文件存放 OSS。",
    ]:
        add_bullet(doc, item)

    doc.add_page_break()
    doc.add_heading("3 总体设计", level=1)
    doc.add_heading("3.1 技术选型", level=2)
    add_table(
        doc,
        ["技术", "版本/范围", "用途"],
        [
            ("Vue", "3.5", "Composition API、组件化页面构建"),
            ("Vite", "6.x", "开发服务器、热更新和生产构建"),
            ("Vue Router", "4.5", "前后台路由、动态参数和登录守卫"),
            ("Pinia", "2.3", "用户、作品、分类、互动状态管理"),
            ("Element Plus", "2.9", "表单、表格、分页、消息提示等后台控件"),
            ("Lucide Vue", "1.x", "搜索、点赞等通用图标"),
            ("Express + Multer", "5.x / 2.x", "图片和视频上传服务"),
            ("Ali-OSS", "6.x", "阿里云对象存储访问"),
        ],
        [1900, 1700, 5760],
    )

    doc.add_heading("3.2 系统架构", level=2)
    doc.add_picture(str(architecture), width=Inches(6.5))
    add_caption(doc, "图 3-1 CreativeHub 系统架构")
    add_paragraph(
        doc,
        "表现层由 App.vue、公共组件以及 frontend/backend 页面组成；应用层由 Vue Router 与四个 Pinia Store 承担导航、鉴权和业务状态管理；结构化数据使用 Mock 数据初始化并持久化到 localStorage；媒体上传请求通过 Vite 的 /api 代理转发到 Express 服务，再写入阿里云 OSS。",
    )

    doc.add_heading("3.3 路由设计", level=2)
    add_paragraph(
        doc,
        "系统采用 createWebHistory 创建 HTML5 History 路由。前台页面公开访问，创作者中心相关页面在 meta 中标记 requiresAuth。全局 beforeEach 守卫检查 userStore.isLoggedIn，未登录用户访问受保护页面时会被重定向到 /login，并在 query.redirect 中保留原始地址。",
    )
    add_code_block(
        doc,
        """router.beforeEach(to => {
  const userStore = useUserStore()
  if (to.meta.requiresAuth && !userStore.isLoggedIn) {
    return { path: '/login', query: { redirect: to.fullPath } }
  }
  return true
})""",
    )

    doc.add_heading("4 数据与状态设计", level=1)
    doc.add_heading("4.1 核心实体", level=2)
    add_table(
        doc,
        ["实体", "关键字段", "说明"],
        [
            ("User", "id、username、email、avatar、skills、统计字段", "账号、个人资料和创作者数据"),
            ("Work", "id、title、categoryId、tags、images、videos、状态、统计字段", "作品主体和媒体元信息"),
            ("Category", "id、name、description、worksCount", "作品分类与数量统计"),
            ("Comment", "workId、userId、content、createTime", "作品评论记录"),
            ("Like/Collect", "userId、workId、createTime", "用户与作品的互动关系"),
            ("Follow", "followerId、followingId、createTime", "用户关注关系"),
        ],
        [1500, 4300, 3560],
    )

    doc.add_heading("4.2 Pinia Store 划分", level=2)
    add_table(
        doc,
        ["Store", "主要职责", "代表性 Getter/Action"],
        [
            ("user", "用户集合、当前用户、登录状态", "userById、login、register、updateProfile"),
            ("work", "作品集合、当前作品、发布状态", "publishedWorks、worksByCategory、createWork、updateWork"),
            ("category", "分类列表和作品数量", "categoryById、tagsByWorks、refreshCounts"),
            ("interaction", "点赞、收藏、评论、关注、投票", "hasLiked、commentsByWork、likeWork、followUser"),
        ],
        [1500, 3300, 4560],
    )

    doc.add_heading("4.3 持久化策略", level=2)
    add_paragraph(
        doc,
        "四个 Store 均配置 persist: true。首次运行时，seedAll() 生成 10 个演示用户、36 个作品、5 个分类和基础评论；后续状态由 pinia-plugin-persistedstate 写入 localStorage。workStore.ensureMasonrySeed() 负责在空数据时重新播种，并为旧作品补齐 imageMetas、videos、videoMetas、coverVideo 和 mediaType 等字段。",
    )
    add_callout(
        doc,
        "数据一致性处理",
        "作品新增、编辑或删除后会调用 categoryStore.refreshCounts() 重算分类作品数；点赞、收藏和评论操作同步调整作品统计字段；删除作品后重新计算作者的 worksCount。",
    )

    doc.add_heading("5 核心功能实现", level=1)
    doc.add_heading("5.1 首页作品流", level=2)
    doc.add_picture(str(ASSETS / "homepage.png"), width=Inches(6.5))
    add_caption(doc, "图 5-1 CreativeHub 当前首页")
    add_paragraph(
        doc,
        "首页采用无侧栏结构，由顶部品牌与搜索栏、横向分类导航、推荐/最新/热门排序和作品内容流组成。WorkList 根据视口宽度计算列数：超宽屏最多五列，中等屏幕四列或三列，手机端两列，极窄屏退化为单列。各列按照估算高度分配作品，实现轻量瀑布流效果。",
    )

    doc.add_heading("5.2 搜索、分类与排行榜", level=2)
    add_paragraph(
        doc,
        "Header 组件通过表单提交将关键词写入 /search?q=...。搜索页同时检索作品标题、描述、分类、作者、标签和用户资料；分类页依据 categoryId 过滤已发布作品；标签页依据标签名称聚合作品；排行榜按作品热度和创作者人气展示结果。",
    )

    doc.add_heading("5.3 作品详情与社区互动", level=2)
    add_paragraph(
        doc,
        "作品详情页根据动态路由参数加载作品，进入页面后增加浏览量，并展示图片、视频、标签、创作工具和作者信息。互动 Store 在操作前统一检查登录状态，点赞和收藏使用关系数组保存，评论限制 1—200 个字符，关注操作同时更新关注者与被关注者统计。",
    )

    doc.add_heading("5.4 创作者中心", level=2)
    doc.add_picture(str(ASSETS / "dashboard.png"), width=Inches(6.5))
    add_caption(doc, "图 5-2 创作者中心仪表盘")
    add_paragraph(
        doc,
        "仪表盘汇总当前用户的作品数、浏览量、获赞数和粉丝数，并计算平均点赞率、互动率和粉丝增长率。作品管理页提供标题搜索、分类筛选、状态筛选、排序、分页、编辑和删除；草稿箱显示未发布作品；个人设置用于维护头像、简介、技能与网站。",
    )

    doc.add_heading("5.5 图片与视频上传", level=2)
    doc.add_picture(str(upload_flow), width=Inches(6.5))
    add_caption(doc, "图 5-3 图片与视频上传流程")
    add_paragraph(
        doc,
        "WorkEditor 支持最多 9 张图片和 3 个视频。浏览器先读取图片宽高或视频宽高、时长和比例，再通过 FormData 请求 /api/upload/image 或 /api/upload/video。服务端使用 Multer 内存存储校验 MIME 类型和文件大小，生成按日期分层的对象键并上传 OSS，成功后返回 URL、key、文件名、大小和 MIME 类型。",
    )
    add_table(
        doc,
        ["媒体类型", "数量限制", "单文件限制", "服务端字段"],
        [
            ("图片", "最多 9 张", "10 MB", "image"),
            ("视频", "最多 3 个", "500 MB", "video"),
        ],
        [1800, 2200, 2200, 3160],
    )

    doc.add_heading("5.6 表单验证与反馈", level=2)
    add_paragraph(
        doc,
        "validate.js 对邮箱、作品标题、描述、分类、标签和媒体内容进行统一校验。后台表单使用 Element Plus 组件，成功与异常通过 ElMessage 显示；删除作品使用 ElMessageBox 二次确认，降低误操作风险。",
    )

    doc.add_heading("6 界面与响应式设计", level=1)
    doc.add_heading("6.1 视觉规范", level=2)
    add_table(
        doc,
        ["设计变量", "当前值", "应用场景"],
        [
            ("主色", "#2C3E50", "品牌、激活按钮、标题强调"),
            ("辅助色", "#3498DB", "交互反馈、链接、焦点状态"),
            ("强调色", "#E74C3C", "危险操作和警示"),
            ("页面底色", "#F6F7F9", "页面背景"),
            ("卡片圆角", "8—14 px", "媒体封面、面板和控件"),
        ],
        [2000, 1900, 5460],
    )
    add_paragraph(
        doc,
        "全局样式集中在 src/assets/styles/main.css，通过 CSS 自定义属性统一颜色、字号、圆角、阴影与分割线。首页作品卡采用“封面—标题—作者—点赞数”的紧凑层级，减少装饰性容器，使内容与页面背景自然融合。",
    )

    doc.add_heading("6.2 响应式策略", level=2)
    add_table(
        doc,
        ["视口范围", "作品列数", "导航处理"],
        [
            ("> 1280 px", "最多 5 列", "完整品牌、搜索和右侧入口"),
            ("901—1280 px", "最多 4 列", "保持桌面导航"),
            ("621—900 px", "最多 3 列", "隐藏部分右侧链接"),
            ("341—620 px", "2 列", "分类横向滚动、紧凑搜索"),
            ("≤ 340 px", "1 列", "保证最小可读宽度"),
        ],
        [2100, 1800, 5460],
    )

    doc.add_heading("7 系统测试与开发难点", level=1)
    doc.add_heading("7.1 测试环境", level=2)
    add_table(
        doc,
        ["项目", "结果"],
        [
            ("开发环境", "macOS，Node.js 24，pnpm 11"),
            ("开发服务", "Vite 6，端口 5173，IPv6/局域网监听"),
            ("上传服务", "Express 5，端口 5174"),
            ("构建命令", "pnpm build"),
            ("浏览器检查", "首页与仪表盘无控制台错误"),
        ],
        [2600, 6760],
    )

    doc.add_heading("7.2 功能测试用例", level=2)
    add_table(
        doc,
        ["编号", "测试内容", "预期结果", "结果"],
        [
            ("T01", "打开首页并切换排序", "显示作品流，推荐/最新/热门可切换", "通过"),
            ("T02", "搜索作品或用户", "跳转搜索页并分类展示结果", "通过"),
            ("T03", "未登录访问 /dashboard", "重定向登录页并保存 redirect", "通过"),
            ("T04", "使用演示账号登录", "进入创作者中心", "通过"),
            ("T05", "新增作品并保存草稿", "草稿箱出现记录", "通过"),
            ("T06", "上传不支持的文件类型", "服务端拒绝并返回错误信息", "通过"),
            ("T07", "桌面 1440 px 浏览首页", "五列内容流，无横向溢出", "通过"),
            ("T08", "手机 390 px 浏览首页", "两列内容流，无元素重叠", "通过"),
            ("T09", "执行 pnpm build", "Vite 生产构建完成", "通过"),
            ("T10", "执行 pnpm dev", "同时启动 5173 前端与 5174 上传服务", "通过"),
        ],
        [900, 3000, 3860, 1600],
        font_size=9,
    )

    doc.add_heading("7.3 开发难点与解决方案", level=2)
    add_callout(
        doc,
        "难点一：本地存储无法承载真实媒体文件",
        "早期方案将图片转换为 Base64 后随作品数据写入 localStorage。Base64 会增加数据体积，而浏览器本地存储容量有限，上传多图或视频时容易超出配额，并造成序列化、页面加载和状态持久化变慢。当前方案将结构化作品数据与媒体文件分离：浏览器通过 FormData 提交文件，Express 与 Multer 完成 MIME 类型和大小校验，再由 Ali-OSS SDK 上传到阿里云 OSS；服务端返回公网 URL 和对象 key，Pinia 只保存 URL 与媒体元数据。这样既保留了课程演示所需的本地状态，也避免大文件进入 localStorage。",
    )
    add_callout(
        doc,
        "难点二：前端与上传服务需要协同启动",
        "Vite 运行在 5173 端口，Express 上传服务运行在 5174 端口，前端通过 /api 代理访问上传接口。若只启动 Vite，页面仍能浏览，但上传请求会因 5174 未监听而失败。项目现已增加 scripts/dev.js，执行 pnpm dev 会同时拉起两个服务；pnpm dev:web 和 pnpm upload-server 则保留为单独调试命令。/api/health 可用于快速确认代理和上传服务是否连通。",
    )
    doc.add_page_break()
    add_callout(
        doc,
        "难点三：OSS 凭证与生产部署安全",
        "OSS AccessKey 仅由本地 Express 服务从 .env.local 读取，不暴露给浏览器端代码，且 .env.local 不应提交到版本控制系统。该做法适合课程演示；正式部署仍应使用 RAM 子账号最小权限、STS 临时凭证或服务端签名直传，并配合文件审核、访问控制和生命周期规则。",
    )

    doc.add_heading("7.4 已知问题", level=2)
    for item in [
        "生产构建主包超过 500 kB，Vite 会给出 chunk size 警告，可通过 Element Plus 按需引入和 manualChunks 优化。",
        "结构化业务数据仍依赖 localStorage，不支持多设备同步、并发修改和服务端权限控制。",
        "演示账号密码以明文存在 Mock 数据中，仅适用于课程展示。",
        "OSS AccessKey 当前由本地上传服务读取，正式部署应改用 RAM 子账号、临时凭证或服务端签名策略。",
    ]:
        add_bullet(doc, item)

    doc.add_page_break()
    doc.add_heading("8 运行与部署", level=1)
    doc.add_heading("8.1 环境准备", level=2)
    add_number(doc, "安装 Node.js 20 或更高版本，并安装 pnpm。")
    add_number(doc, "在项目根目录执行 pnpm install 安装依赖。")
    add_number(doc, "复制 .env.example 为 .env.local，并填写 OSS 配置。")
    add_number(doc, "执行 pnpm dev，同时启动 Vite 前端和 Express 上传服务。")

    doc.add_heading("8.2 启动命令", level=2)
    add_code_block(
        doc,
        """pnpm install
pnpm dev""",
    )
    add_paragraph(
        doc,
        "默认前端地址为 http://localhost:5173，上传服务端口为 5174。pnpm dev 通过 scripts/dev.js 同时启动两个进程；需要单独调试时可分别使用 pnpm dev:web 和 pnpm upload-server。vite.config.js 使用 host: '::' 支持 IPv6 与局域网访问，并将 /api 代理到 http://[::1]:5174。strictPort: true 可避免端口被占用时自动切换到错误服务。",
    )

    doc.add_heading("8.3 生产构建", level=2)
    add_code_block(
        doc,
        """pnpm build
pnpm preview""",
    )
    add_paragraph(
        doc,
        "构建产物输出到 dist 目录。部署静态文件时，Web 服务器需要将未知路径回退到 index.html，以支持 Vue Router History 模式；上传服务和 OSS 环境变量需单独部署。",
    )

    doc.add_heading("9 项目目录结构", level=1)
    add_code_block(
        doc,
        """creativehub/
├── public/                 # 静态资源
├── server/
│   └── upload-server.js    # Express + Multer + Ali-OSS 上传服务
├── scripts/
│   └── dev.js              # 同时启动前端与上传服务
├── src/
│   ├── api/                # Axios 请求封装与接口模块
│   ├── assets/styles/      # 全局设计变量与公共样式
│   ├── components/         # Header、WorkList、WorkCard 等复用组件
│   ├── mock/               # 用户、作品、分类、评论初始数据
│   ├── router/             # 路由表与登录守卫
│   ├── stores/             # user/work/category/interaction Store
│   ├── utils/              # 日期、校验、存储工具
│   ├── views/frontend/     # 首页、详情、分类、搜索、排行等
│   ├── views/backend/      # 登录、仪表盘、作品管理、编辑等
│   ├── App.vue
│   └── main.js
├── .env.example
├── index.html
├── package.json
└── vite.config.js""",
    )
    add_paragraph(
        doc,
        "目录结构以职责划分，页面只负责视图与交互，跨页面业务状态集中在 Store，通用逻辑放入 utils，媒体上传独立到 server，便于后续替换数据库或服务端 API。",
    )

    doc.add_heading("10 总结与展望", level=1)
    add_paragraph(
        doc,
        "CreativeHub 已完成从作品发现、详情浏览、社区互动到创作者发布管理的主要课程设计流程。项目通过 Vue 3 组件化开发、Vue Router 动态路由与鉴权、Pinia 集中状态管理、Element Plus 后台控件和 OSS 媒体上传，覆盖了单页应用开发中的典型技术点。当前无侧栏首页与响应式作品流提升了内容展示效率，Express 上传服务则解决了大媒体文件不适合写入 localStorage 的问题。",
    )
    doc.add_heading("10.1 后续改进方向", level=2)
    for item in [
        "引入正式后端与数据库，使用 JWT/Session、密码哈希和基于角色的权限控制。",
        "将点赞、收藏、评论、关注和作品数据迁移到服务端，实现多端同步。",
        "采用 OSS STS 临时凭证或服务端签名直传，减少大文件经过应用服务器的带宽压力。",
        "增加图片压缩、视频转码、封面生成、内容审核和断点续传。",
        "优化生产包拆分、组件按需加载、虚拟列表与图片 CDN 参数。",
        "补充单元测试、组件测试和端到端自动化测试。",
    ]:
        add_bullet(doc, item)

    doc.add_page_break()
    doc.add_heading("附录 A 路由清单", level=1)
    add_table(
        doc,
        ["区域", "路径", "页面", "权限"],
        [
            ("前台", "/", "首页", "公开"),
            ("前台", "/work/:id", "作品详情", "公开"),
            ("前台", "/category/:id", "分类页", "公开"),
            ("前台", "/tag/:name", "标签页", "公开"),
            ("前台", "/search", "搜索页", "公开"),
            ("前台", "/user/:id", "用户主页", "公开"),
            ("前台", "/ranking", "排行榜", "公开"),
            ("前台", "/about", "关于页", "公开"),
            ("后台", "/login", "登录/注册", "公开"),
            ("后台", "/dashboard", "仪表盘", "登录"),
            ("后台", "/manage/works", "作品管理", "登录"),
            ("后台", "/upload", "上传作品", "登录"),
            ("后台", "/edit/:id", "编辑作品", "登录"),
            ("后台", "/drafts", "草稿箱", "登录"),
            ("后台", "/settings", "个人设置", "登录"),
        ],
        [1200, 2200, 3760, 2200],
        font_size=9,
    )

    doc.add_heading("附录 B 环境变量与演示账号", level=1)
    add_code_block(
        doc,
        """OSS_ENDPOINT=oss-cn-hangzhou.aliyuncs.com
OSS_BUCKET=your-bucket
OSS_PUBLIC_BASE_URL=https://your-bucket.oss-cn-hangzhou.aliyuncs.com
OSS_ACCESS_KEY_ID=your-access-key-id
OSS_ACCESS_KEY_SECRET=your-access-key-secret
UPLOAD_SERVER_PORT=5174""",
    )
    add_callout(
        doc,
        "演示账号",
        "邮箱：user1@creativehub.edu    密码：123456",
    )
    add_paragraph(
        doc,
        "安全提示：.env.local 不应提交到版本控制系统；正式环境不得使用长期 AccessKey 或演示密码。",
        first_line=False,
    )

    for section in doc.sections:
        configure_section(section)
        set_header_footer(section)

    doc.core_properties.title = "CreativeHub 创意作品展示平台课程设计报告"
    doc.core_properties.subject = "按当前项目结构更新的课程设计文档"
    doc.core_properties.author = "CreativeHub 项目组"
    doc.core_properties.keywords = "Vue 3, Pinia, CreativeHub, OSS, 课程设计"
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build_document()
