#!/usr/bin/env python3
"""
Script xây dựng Báo cáo Dự án Cuối khóa V2 hoàn chỉnh (Chuẩn định dạng A4, không khoảng trắng thừa)
Định dạng Microsoft Word (.docx) chuẩn học thuật.
Đề tài: SMART ANTI-SPAM & MALICIOUS CONTENT FILTERING SYSTEM
"""

import os
from pathlib import Path
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE_DIR = Path(__file__).resolve().parent.parent
FIGURES_DIR = BASE_DIR.parent / "docs" / "figures"
SCREENSHOTS_DIR = BASE_DIR.parent / "screenshots"
OUTPUT_DOCX = BASE_DIR.parent / "docs" / "BAO_CAO_DU_AN_CUOI_KHOA_SMART_ANTI_SPAM_V2.docx"

def set_cell_background(cell, fill_hex):
    tcPr = cell._element.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=120, right=120):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_styled_table(doc, headers, data, col_widths, align_left_col=1, highlight_col=-1):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Header Row
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "1E293B") # Dark slate
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
        hdr_cells[i].width = Inches(col_widths[i])
        set_cell_margins(hdr_cells[i], top=100, bottom=100, left=90, right=90)

    # Data Rows
    for r_idx, row in enumerate(data):
        row_cells = table.add_row().cells
        bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            row_cells[c_idx].text = str(val)
            set_cell_background(row_cells[c_idx], bg_color)
            p = row_cells[c_idx].paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            if c_idx == align_left_col:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9.5)
                if c_idx == highlight_col or "⭐" in str(val) or "PASSED" in str(val):
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(16, 120, 60)
                elif "FAIL" in str(val):
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(220, 38, 38)
            row_cells[c_idx].width = Inches(col_widths[c_idx])
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=90, right=90)
    
    return table

def add_p(doc, text="", bold_prefix="", italic=False, space_after=4, space_before=0, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(13)
        r_pre.font.bold = True
        r_pre.font.color.rgb = RGBColor(15, 23, 42)
    if text:
        parts = text.split("**")
        for i, part in enumerate(parts):
            r = p.add_run(part)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(13)
            r.font.italic = italic
            if i % 2 == 1:
                r.font.bold = True
                r.font.color.rgb = RGBColor(15, 23, 42)
            else:
                r.font.color.rgb = RGBColor(30, 41, 59)
    return p

def add_bullet(doc, text, bold_prefix=""):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.3
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(12.5)
        r_pre.font.bold = True
    parts = text.split("**")
    for i, part in enumerate(parts):
        r = p.add_run(part)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12.5)
        if i % 2 == 1:
            r.font.bold = True
        r.font.color.rgb = RGBColor(30, 41, 59)
    return p

def add_h1(doc, text):
    doc.add_page_break()
    h = doc.add_heading(text, level=1)
    h.paragraph_format.space_before = Pt(14)
    h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.keep_with_next = True
    for r in h.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(16)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 58, 138) # Deep navy blue
    return h

def add_h2(doc, text):
    h = doc.add_heading(text, level=2)
    h.paragraph_format.space_before = Pt(10)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True
    for r in h.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(14)
        r.font.bold = True
        r.font.color.rgb = RGBColor(15, 23, 42) # Slate 900
    return h

def add_h3(doc, text):
    h = doc.add_heading(text, level=3)
    h.paragraph_format.space_before = Pt(8)
    h.paragraph_format.space_after = Pt(3)
    h.paragraph_format.keep_with_next = True
    for r in h.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.italic = True
        r.font.color.rgb = RGBColor(51, 65, 85) # Slate 700
    return h

def add_image_box(doc, img_path, caption, width_in=5.2):
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.paragraph_format.keep_with_next = True # Keep image with caption
        r_img = p_img.add_run()
        r_img.add_picture(str(img_path), width=Inches(width_in))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(8)
        r_cap = p_cap.add_run(caption)
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(10)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(71, 85, 105)
    else:
        # Fallback note
        p_note = doc.add_paragraph()
        p_note.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_note.add_run(f"[{caption}]")
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)
        r.font.italic = True

def add_ui_image_box(doc, img_path, caption, width_in=5.0):
    """Thêm ảnh giao diện UI vào mục 3.4 với kích thước tối ưu, không tách trang"""
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.paragraph_format.keep_with_next = True
        r_img = p_img.add_run()
        r_img.add_picture(str(img_path), width=Inches(width_in))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run(caption)
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(10)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(71, 85, 105)
    else:
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run(caption)
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(10)
        r_cap.font.italic = True

def setup_page_number_field(run):
    """Thêm trường số trang PAGE động chuẩn Word XML"""
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = "PAGE"
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def setup_numpages_field(run):
    """Thêm trường tổng số trang NUMPAGES động chuẩn Word XML"""
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = "NUMPAGES"
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

print("[*] Bắt đầu khởi tạo báo cáo Word V2 chuyên nghiệp (Không khoảng trắng thừa, 2 ảnh UI/trang)...")
doc = Document()

# Thiết lập kích thước A4 (8.27 in x 11.69 in) và căn lề chuẩn
for section in doc.sections:
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(0.79)      # 2.0 cm
    section.bottom_margin = Inches(0.79)   # 2.0 cm
    section.left_margin = Inches(1.18)     # 3.0 cm
    section.right_margin = Inches(0.79)    # 2.0 cm
    section.different_first_page_header_footer = True

    # Header cho các trang sau
    header = section.header
    p_hdr = header.paragraphs[0]
    p_hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_hdr.paragraph_format.space_after = Pt(2)
    r_hdr = p_hdr.add_run("Môn học: Phát triển Hệ thống Thông minh | Đề tài 12: Smart Anti-Spam System")
    r_hdr.font.name = 'Times New Roman'
    r_hdr.font.size = Pt(8.5)
    r_hdr.font.italic = True
    r_hdr.font.color.rgb = RGBColor(148, 163, 184)

    # Footer đánh số trang thống nhất: "Trang X / Y"
    footer = section.footer
    p_ftr = footer.paragraphs[0]
    p_ftr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ftr.paragraph_format.space_before = Pt(2)
    r_ftr_lbl = p_ftr.add_run("Trang ")
    r_ftr_lbl.font.name = 'Times New Roman'
    r_ftr_lbl.font.size = Pt(9.5)
    r_ftr_lbl.font.color.rgb = RGBColor(100, 116, 139)

    r_pg = p_ftr.add_run()
    setup_page_number_field(r_pg)
    r_pg.font.name = 'Times New Roman'
    r_pg.font.size = Pt(9.5)
    r_pg.font.color.rgb = RGBColor(100, 116, 139)

    r_of = p_ftr.add_run(" / ")
    r_of.font.name = 'Times New Roman'
    r_of.font.size = Pt(9.5)
    r_of.font.color.rgb = RGBColor(100, 116, 139)

    r_np = p_ftr.add_run()
    setup_numpages_field(r_np)
    r_np.font.name = 'Times New Roman'
    r_np.font.size = Pt(9.5)
    r_np.font.color.rgb = RGBColor(100, 116, 139)

# ==================== TRANG BÌA ====================
p_top = doc.add_paragraph()
p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_top.paragraph_format.space_before = Pt(10)
p_top.paragraph_format.space_after = Pt(6)
r_top1 = p_top.add_run("BỘ GIÁO DỤC VÀ ĐÀO TẠO\nTRƯỜNG ĐẠI HỌC CÔNG NGHỆ / BÁCH KHOA\nKHOA CÔNG NGHỆ THÔNG TIN & TRÍ TUỆ NHÂN TẠO\n")
r_top1.font.name = 'Times New Roman'
r_top1.font.size = Pt(13)
r_top1.font.bold = True

p_div = doc.add_paragraph()
p_div.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_div.paragraph_format.space_before = Pt(0)
p_div.paragraph_format.space_after = Pt(24)
r_div = p_div.add_run("-------------------- *** --------------------")
r_div.font.bold = True

p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_title.paragraph_format.space_before = Pt(20)
p_title.paragraph_format.space_after = Pt(24)

r_sub_t = p_title.add_run("BÁO CÁO DỰ ÁN CUỐI KHÓA\nMÔN HỌC: PHÁT TRIỂN HỆ THỐNG THÔNG MINH\n\n")
r_sub_t.font.name = 'Times New Roman'
r_sub_t.font.size = Pt(15)
r_sub_t.font.bold = True
r_sub_t.font.color.rgb = RGBColor(30, 58, 138)

r_main_t = p_title.add_run("ĐỀ TÀI 12:\nSMART ANTI-SPAM & MALICIOUS CONTENT FILTERING SYSTEM\n")
r_main_t.font.name = 'Times New Roman'
r_main_t.font.size = Pt(17)
r_main_t.font.bold = True
r_main_t.font.color.rgb = RGBColor(15, 23, 42)

r_vn_t = p_title.add_run("(Hệ thống lọc Spam và nội dung độc hại trên nền tảng nhắn tin bằng Trí tuệ Nhân tạo & MLOps)")
r_vn_t.font.name = 'Times New Roman'
r_vn_t.font.size = Pt(13)
r_vn_t.font.italic = True
r_vn_t.font.color.rgb = RGBColor(71, 85, 105)

# Bảng thông tin nhóm trên bìa
cov_table = doc.add_table(rows=6, cols=2)
cov_table.alignment = WD_TABLE_ALIGNMENT.CENTER
cov_info = [
    ("Tên nhóm thực hiện:", "NHÓM 3"),
    ("1. Hồ Khánh Linh (Trưởng nhóm):", "Team Leader, Backend Architecture, System Integration & QA"),
    ("2. Nguyễn Hữu Đại:", "Data Engineering, Text Preprocessing & EDA"),
    ("3. Đinh Quốc Khánh:", "Machine Learning Modeling, Training & Evaluation"),
    ("4. Nguyễn Khắc Hưng:", "Frontend Development, MLOps Feedback Loop & DevOps"),
    ("Ngày hoàn thành dự án:", "29/11/2026")
]
for idx, (k, v) in enumerate(cov_info):
    c0, c1 = cov_table.rows[idx].cells
    c0.text = k
    c1.text = v
    c0.paragraphs[0].paragraph_format.space_before = Pt(3)
    c0.paragraphs[0].paragraph_format.space_after = Pt(3)
    c1.paragraphs[0].paragraph_format.space_before = Pt(3)
    c1.paragraphs[0].paragraph_format.space_after = Pt(3)
    c0.paragraphs[0].runs[0].font.name = 'Times New Roman'
    c0.paragraphs[0].runs[0].font.size = Pt(11.5)
    c0.paragraphs[0].runs[0].font.bold = True
    c1.paragraphs[0].runs[0].font.name = 'Times New Roman'
    c1.paragraphs[0].runs[0].font.size = Pt(11.5)
    c0.width = Inches(2.6)
    c1.width = Inches(3.9)

p_bot = doc.add_paragraph()
p_bot.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_bot.paragraph_format.space_before = Pt(40)
p_bot.paragraph_format.space_after = Pt(0)
r_bot = p_bot.add_run("Hà Nội, Tháng 11 Năm 2026")
r_bot.font.name = 'Times New Roman'
r_bot.font.size = Pt(12)
r_bot.font.bold = True

doc.add_page_break()

# ==================== MỤC LỤC & DANH MỤC BẢNG/HÌNH ====================
p_toc = doc.add_paragraph()
p_toc.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_toc.paragraph_format.space_before = Pt(10)
p_toc.paragraph_format.space_after = Pt(12)
r_toc = p_toc.add_run("MỤC LỤC BÁO CÁO")
r_toc.font.name = 'Times New Roman'
r_toc.font.size = Pt(16)
r_toc.font.bold = True
r_toc.font.color.rgb = RGBColor(30, 58, 138)

toc_items = [
    ("PHẦN 1. INTRODUCTION", "3"),
    ("    1.1. Background Information", "3"),
    ("    1.2. Motivation and Objective", "4"),
    ("    1.3. Members and Role Assignments", "5"),
    ("    1.4. Schedule and Milestones", "5"),
    ("PHẦN 2. PROJECT EXECUTION", "6"),
    ("    2.1. Data Acquisition", "6"),
    ("    2.2. Training Methodology", "7"),
    ("    2.3. Workflow", "10"),
    ("    2.4. System Design", "11"),
    ("PHẦN 3. RESULTS", "14"),
    ("    3.1. Data Preprocessing", "14"),
    ("    3.2. Exploratory Data Analysis (EDA)", "15"),
    ("    3.3. Modeling", "18"),
    ("    3.4. User Interface", "21"),
    ("    3.5. Testing and Improvements", "25"),
    ("PHẦN 4. PROJECTED IMPACT", "27"),
    ("    4.1. Accomplishments and Benefits", "27"),
    ("    4.2. Future Improvements", "28"),
    ("PHẦN 5. KẾT LUẬN", "29"),
    ("PHẦN 6. TEAM MEMBER REVIEW AND COMMENT", "30"),
    ("PHẦN 7. INSTRUCTOR REVIEW AND COMMENT", "31"),
    ("TÀI LIỆU THAM KHẢO", "32")
]

for title, page_no in toc_items:
    p_t = doc.add_paragraph()
    p_t.paragraph_format.space_before = Pt(1)
    p_t.paragraph_format.space_after = Pt(2)
    p_t.paragraph_format.line_spacing = 1.2
    r_t = p_t.add_run(title)
    r_t.font.name = 'Times New Roman'
    r_t.font.size = Pt(11)
    if "PHẦN" in title:
        r_t.font.bold = True
    r_dots = p_t.add_run(" " + "." * (80 - len(title) * 2) + " ")
    r_dots.font.color.rgb = RGBColor(203, 213, 225)
    r_p = p_t.add_run(page_no)
    r_p.font.bold = True

doc.add_page_break()

# ==================== PHẦN 1. INTRODUCTION ====================
add_h1(doc, "PHẦN 1. INTRODUCTION")

add_h2(doc, "1.1. Background Information")
add_p(doc, 
    "Trong bối cảnh bùng nổ của công nghệ viễn thông và các mạng xã hội di động hiện nay, phương tiện nhắn tin (bao gồm tin nhắn SMS truyền thống và các ứng dụng nhắn tin OTT như Telegram, WhatsApp, Messenger, Zalo) đã trở thành hạ tầng liên lạc huyết mạch trong mọi hoạt động kinh tế, xã hội và đời sống thường nhật. Tuy nhiên, đi kèm với sự phát triển mạnh mẽ đó là sự gia tăng vượt bậc của vấn nạn **tin nhắn rác (Spam)**, tin nhắn quảng cáo bất hợp pháp, tin nhắn cá độ bóng đá, và nguy hiểm hơn cả là các chiến dịch lừa đảo tài chính qua tin nhắn (**Smishing - SMS Phishing**) và lan truyền mã độc hại tống tiền (**Malicious Content**)."
)
add_p(doc,
    "Theo các báo cáo từ các tổ chức an ninh mạng quốc tế và cơ quan chức năng viễn thông, hàng tỷ tin nhắn rác được phát tán mỗi ngày trên phạm vi toàn cầu, gây thiệt hại ước tính hàng trăm triệu USD do các vụ lừa đảo đánh cắp tài khoản ngân hàng, thông tin định danh cá nhân (OTP) và mật khẩu thẻ tín dụng. Thủ đoạn của các đối tượng tấn công ngày càng trở nên biến hóa khôn lường: chúng liên tục thay đổi cú pháp, sử dụng từ lóng viết tắt, chèn các ký tự thay thế đặc biệt, sử dụng kỹ thuật che giấu liên kết rút gọn độc hại, hoặc mạo danh tinh vi các thương hiệu viễn thông, tổ chức tài chính lớn."
)
add_p(doc,
    "Trước thực trạng đó, các phương pháp phân loại tin nhắn truyền thống tiếp cận theo hướng danh sách đen (Blacklist) hoặc khớp từ khóa tĩnh dựa trên luật (Rule-based Regex Matching) đã bộc lộ những nhược điểm chí mạng. Các hệ thống quy tắc tĩnh hoàn toàn bất lực trước những biến thể nội dung mới, đòi hỏi công sức cập nhật thủ công liên tục, và đặc biệt là gây ra tỷ lệ nhận diện nhầm (**False Positive**) rất cao đối với các tin nhắn quan trọng của người dùng. Do đó, nhu cầu cấp bách là phải ứng dụng **Trí tuệ Nhân tạo (Artificial Intelligence - AI)**, cụ thể là các thuật toán Xử lý Ngôn ngữ Tự nhiên (**Natural Language Processing - NLP**) và Học máy (**Machine Learning / Deep Learning**), nhằm xây dựng một cơ chế tự động học tập, trích xuất đặc trưng ngữ nghĩa và phân loại chính xác tin nhắn Spam/Ham theo thời gian thực."
)

add_h2(doc, "1.2. Motivation and Objective")
add_p(doc,
    "Xuất phát từ yêu cầu học thuật gắn liền với thực tiễn sản xuất của môn học **Phát triển Hệ thống Thông minh**, Nhóm 3 quyết định lựa chọn và triển khai **Đề tài 12: Smart Anti-Spam & Malicious Content Filtering System** (Hệ thống lọc Spam và nội dung độc hại trên nền tảng nhắn tin)."
)
add_p(doc,
    "**Mục tiêu tổng quát của dự án** là nghiên cứu, thiết kế và phát triển một giải pháp phần mềm thông minh hoàn chỉnh (End-to-End Smart System), có khả năng tự động phân loại các tin nhắn văn bản ngắn thành hai nhóm nhãn: **Ham (Tin nhắn hợp lệ, an toàn)** và **Spam (Tin nhắn rác, quảng cáo độc hại, lừa đảo)** với độ chính xác cao, thời gian đáp ứng thời gian thực (Real-time latency < 15ms), đồng thời duy trì và cải thiện năng lực mô hình thông qua chu trình phản hồi liên tục (**MLOps Active Learning Loop**)."
)
add_p(doc, "**Các mục tiêu nghiên cứu cụ thể bao gồm:**")
add_bullet(doc, "Xây dựng pipeline tiền xử lý và trích xuất đặc trưng ngôn ngữ tự nhiên chuẩn hóa từ tập dữ liệu công khai thực tế UCI SMS Spam Collection.")
add_bullet(doc, "Huấn luyện, đánh giá và so sánh thực nghiệm độc lập giữa 4 mô hình AI đại diện cho các trường phái khác nhau: Support Vector Machine (LinearSVC), Random Forest (Ensemble Learning), Bi-GRU (Deep Learning Recurrent Neural Network) và DistilBERT (Pre-trained Transformer).")
add_bullet(doc, "Đo đạc chính xác các chỉ số định lượng khách quan: Accuracy, Precision, Recall, F1-Score, Confusion Matrix và thời gian suy luận (Latency) trên tập kiểm thử độc lập.")
add_bullet(doc, "Xây dựng hệ thống Backend API hiệu năng cao bằng Python và FastAPI, kết nối CSDL SQLite tối ưu hóa WAL mode.")
add_bullet(doc, "Xây dựng ứng dụng Web Frontend hiện đại, thân thiện, responsive bằng React 18, TypeScript và Vite, cho phép người dùng kiểm tra tin nhắn và quản trị viên theo dõi Dashboard thời gian thực.")
add_bullet(doc, "Hiện thực hóa quy trình MLOps: Quản lý phiên bản mô hình (Model Registry), cơ chế thu thập Feedback từ người dùng khi AI phán đoán sai, và tự động hóa học lại (Automated Retraining Pipeline) có cổng kiểm soát chất lượng.")

add_p(doc,
    "**Phạm vi nghiên cứu của hệ thống** tập trung vào phân loại các chuỗi văn bản ngắn (Short text messages) như tin nhắn SMS, tin nhắn trao đổi trên mạng xã hội, bình luận. Trong khuôn khổ đồ án, hệ thống tập trung sâu vào giải quyết bài toán cốt lõi bằng các thuật toán Machine Learning tối ưu nhất, kiểm chứng thực nghiệm bằng số liệu thật 100%."
)

add_h2(doc, "1.3. Members and Role Assignments")
add_p(doc,
    "Nhóm 3 gồm 4 thành viên, được tổ chức theo mô hình nhóm kỹ thuật phần mềm và AI chuyên nghiệp. Dưới đây là bảng phân công nhiệm vụ và vai trò chi tiết:"
)

tbl_mem_headers = ["Họ và tên thành viên", "Vai trò đảm nhiệm", "Trách nhiệm chuyên môn", "Sản phẩm bàn giao cụ thể"]
tbl_mem_data = [
    [
        "Hồ Khánh Linh",
        "Trưởng nhóm (Team Leader)\nBackend & QA Engineer",
        "Chịu trách nhiệm kiến trúc tổng thể, điều phối tiến độ; xây dựng FastAPI Backend, kết nối cơ sở dữ liệu SQLite; thiết kế và thực thi toàn bộ kịch bản kiểm thử tự động PyTest.",
        "- Backend FastAPI hoàn chỉnh (7 APIs)\n- Lược đồ SQLite (predictions, feedbacks)\n- 19 test cases PyTest Passed 100%\n- Báo cáo thẩm định chất lượng QA"
    ],
    [
        "Nguyễn Hữu Đại",
        "Data Engineer &\nNLP Specialist",
        "Tìm kiếm và thu thập tập dữ liệu chuẩn UCI SMS Spam; xây dựng pipeline tiền xử lý văn bản, chuẩn hóa regex URL và số; phân tích khám phá dữ liệu (EDA) và xuất các biểu đồ trực quan hóa.",
        "- Tập dữ liệu chuẩn sms_spam.tsv\n- Module xử lý dataset.py\n- 4 biểu đồ EDA chất lượng cao\n- Bảng số liệu thống kê từ vựng"
    ],
    [
        "Đinh Quốc Khánh",
        "Machine Learning\nEngineer",
        "Nghiên cứu cơ sở toán học và thiết kế đặc trưng TF-IDF; xây dựng mã nguồn huấn luyện, tối ưu siêu tham số và đánh giá thực nghiệm cho 4 mô hình: SVM, Random Forest, Bi-GRU và DistilBERT.",
        "- Checkpoint svm_pipeline.joblib\n- Checkpoint rf_pipeline.joblib\n- Mã nguồn train_bigru.py\n- Mã nguồn train_distilbert.py\n- Tệp số liệu đánh giá metrics.json"
    ],
    [
        "Nguyễn Khắc Hưng",
        "Frontend Developer &\nMLOps/DevOps Engineer",
        "Xây dựng giao diện web React 18 + TypeScript + Vite (5 trang chức năng); hiện thực hóa quy trình MLOps Retraining Loop, quản lý phiên bản mô hình, đóng gói Docker Compose và CI/CD.",
        "- Ứng dụng Web Frontend hoàn chỉnh\n- Script retrain.py & model_registry.json\n- Dockerfile & docker-compose.yml\n- Workflow CI/CD .github/workflows/ci.yml"
    ]
]
add_styled_table(doc, tbl_mem_headers, tbl_mem_data, [1.3, 1.3, 2.3, 1.7], align_left_col=2)
add_p(doc, "*(Ghi chú: Bảng phân công nhiệm vụ trên là phân công dự kiến ban đầu của nhóm. Các thành viên sẽ đối chiếu mức độ đóng góp thực tế ở Phần 6 của báo cáo).*")

add_h2(doc, "1.4. Schedule and Milestones")
add_p(doc, "Dự án được thực hiện nghiêm túc trong thời gian từ ngày **13/11/2026** đến ngày **29/11/2026**, chia thành 6 giai đoạn rõ ràng với các mốc kiểm soát chất lượng (Milestones):")

tbl_sched_headers = ["Giai đoạn", "Thời gian", "Công việc trọng tâm", "Người phụ trách", "Kết quả bàn giao (Deliverables)", "Trạng thái"]
tbl_sched_data = [
    ["Giai đoạn 1", "13/11 – 14/11", "Khảo sát đề tài, nghiên cứu công nghệ, thống nhất kiến trúc hệ thống.", "Cả nhóm", "Báo cáo phân tích hiện trạng, repository Git, cấu hình môi trường.", "PASSED"],
    ["Giai đoạn 2", "15/11 – 17/11", "Thu thập dữ liệu UCI SMS Spam, viết pipeline tiền xử lý, phân tích EDA.", "Đại, Khánh", "Tệp sms_spam.tsv, dataset.py, 4 biểu đồ trực quan hóa dữ liệu.", "PASSED"],
    ["Giai đoạn 3", "18/11 – 21/11", "Huấn luyện SVM, Random Forest; viết code Bi-GRU và DistilBERT; đo đạc metrics.", "Khánh, Đại", "Model artifacts (.joblib), svm_metrics.json, rf_metrics.json.", "PASSED"],
    ["Giai đoạn 4", "22/11 – 25/11", "Xây dựng Backend FastAPI, SQLite DB, giao diện Frontend React Vite.", "Linh, Hưng", "7 RESTful APIs, SQLite schema, 5 trang web UI hoàn chỉnh.", "PASSED"],
    ["Giai đoạn 5", "26/11 – 27/11", "Tích hợp MLOps Retraining, Docker Compose, CI/CD, kiểm thử tích hợp E2E.", "Hưng, Linh", "retrain.py, model_registry.json, 19 test cases PyTest Passed 100%.", "PASSED"],
    ["Giai đoạn 6", "28/11 – 29/11", "Nghiệm thu toàn hệ thống, chụp ảnh minh chứng, viết báo cáo học thuật Word.", "Cả nhóm", "Tài liệu PROJECT_REPORT.md, file Word (.docx), slide thuyết trình.", "PASSED"]
]
add_styled_table(doc, tbl_sched_headers, tbl_sched_data, [1.0, 1.1, 1.9, 0.9, 1.3, 0.7], align_left_col=2)

# ==================== PHẦN 2. PROJECT EXECUTION ====================
add_h1(doc, "PHẦN 2. PROJECT EXECUTION")

add_h2(doc, "2.1. Data Acquisition")
add_p(doc,
    "Để đảm bảo tính khoa học và khả năng so sánh khách quan với các công trình nghiên cứu trên thế giới, nhóm đã quyết định lựa chọn bộ dữ liệu chuẩn **SMS Spam Collection v.1**, được cung cấp công khai bởi **UCI Machine Learning Repository** (Đại học California, Irvine)."
)
add_p(doc,
    "**Nguồn thu thập và đặc điểm cấu trúc:**\n"
    "Bộ dữ liệu được thu thập và tổng hợp từ nhiều nguồn tin nhắn thực tế uy tín: tập hợp tin nhắn rác di động tại Vương quốc Anh từ trang Grumbletext (một diễn đàn công cộng nơi người dùng phản ánh tin nhắn rác), tập dữ liệu SMS của Đại học Quốc gia Singapore (NUS), và tập tin nhắn của nghiên cứu Caroline Tag tại Đại học Birmingham. Dữ liệu được lưu trữ dạng tệp văn bản thuần TSV (Tab-Separated Values) tại `backend/data/sms_spam.tsv`. Mỗi bản ghi gồm hai trường thông tin:"
)
add_bullet(doc, "**Trường 1 (Label)**: Nhãn phân loại nhị phân gồm 'ham' (tin nhắn hợp lệ) và 'spam' (tin nhắn rác/độc hại).")
add_bullet(doc, "**Trường 2 (Message Text)**: Toàn bộ nội dung chuỗi ký tự tin nhắn nguyên bản chưa qua xử lý.")

add_p(doc,
    "**Thống kê và phân bố nhãn thực tế:**\n"
    "Qua quá trình đọc và làm sạch dữ liệu bằng thư viện Pandas, tập dữ liệu ghi nhận tổng cộng **5.574 mẫu tin nhắn hợp lệ** (đã loại trừ các dòng lỗi định dạng hoặc ô trống). Phân bố nhãn cụ thể như sau:"
)
add_bullet(doc, "**Nhãn Ham (Tin nhắn hợp lệ)**: 4.827 mẫu, chiếm tỷ lệ áp đảo **86.60%**.")
add_bullet(doc, "**Nhãn Spam (Tin nhắn rác / Độc hại)**: 747 mẫu, chiếm tỷ lệ **13.40%**.")

add_p(doc,
    "**Đặc điểm và Hạn chế của Dataset:**\n"
    "- *Hiện tượng mất cân bằng lớp (Class Imbalance)*: Tỷ lệ giữa Ham và Spam xấp xỉ 6.5 : 1. Đây là đặc thù hoàn toàn phản ánh đúng thực tế đời sống (tin nhắn thường luôn nhiều hơn tin nhắn rác). Tuy nhiên, hiện tượng này đặt ra thách thức lớn: nếu một mô hình ngây thơ luôn dự đoán mọi tin nhắn là 'Ham', mô hình đó vẫn dễ dàng đạt Accuracy 86.60% nhưng hoàn toàn vô giá trị trong việc chặn spam. Do đó, các chỉ số đánh giá cốt lõi bắt buộc phải dựa vào **Precision**, **Recall** và **F1-Score** của lớp Spam.\n"
    "- *Giới hạn ngôn ngữ*: Tập dữ liệu hoàn toàn bằng tiếng Anh, chứa nhiều từ lóng viết tắt theo phong cách SMS (như 'u', 'ur', 'txt', 'c'). Khi triển khai cho tiếng Việt, cần có chiến lược thích ứng dữ liệu bổ sung."
)

add_h2(doc, "2.2. Training Methodology")
add_p(doc, "Quy trình xây dựng và huấn luyện mô hình được thiết kế dựa trên các nguyên lý khoa học chặt chẽ:")

add_h3(doc, "A. Kỹ thuật trích xuất đặc trưng văn bản TF-IDF")
add_p(doc,
    "Phương pháp TF-IDF (Term Frequency - Inverse Document Frequency) đánh giá tầm quan trọng của một từ trong văn bản dựa trên mối tương quan giữa tần suất xuất hiện cục bộ trong tin nhắn đó và tần suất nghịch đảo xuất hiện trên toàn bộ kho ngữ liệu:\n"
    "$$\\text{TF-IDF}(t, d, D) = \\text{TF}(t, d) \\times \\text{IDF}(t, D)$$\n"
    "Trong đó:\n"
    "- $\\text{TF}(t, d)$: Tần suất từ $t$ trong tin nhắn $d$. Nhóm sử dụng tham số `sublinear_tf=True` thay thế $\\text{TF}$ bằng $1 + \\log(\\text{TF})$ nhằm làm mượt trọng số, tránh trường hợp một từ lặp lại 10 lần bị nhân tầm quan trọng lên gấp 10 lần một cách phi lý.\n"
    "- $\\text{IDF}(t, D) = \\log\\left(\\frac{1 + |D|}{1 + |\\{d \\in D : t \\in d\\}|}\\right) + 1$: Giúp triệt tiêu trọng số của các từ ngữ xuất hiện quá phổ biến ở mọi câu, đồng thời làm nổi bật các từ khóa hiếm nhưng mang tính chất cảnh báo cao (như 'jackpot', 'voucher', 'urgent').\n"
    "- Cấu hình `ngram_range=(1, 2)`: Trích xuất cả từ đơn (Unigram) và cặp hai từ liên tiếp (Bigram). Điều này vô cùng quan trọng vì các cụm từ như 'free entry', 'cash prize', 'claim now' mang giá trị phân biệt spam mạnh hơn rất nhiều so với từng từ riêng lẻ đứng độc lập."
)

add_h3(doc, "B. Mô hình Support Vector Machine (LinearSVC kết hợp Calibrated Probability)")
add_p(doc,
    "Support Vector Machine (SVM) là thuật toán học máy có giám sát cổ điển nhưng sở hữu nền tảng toán học cực kỳ vững chắc cho bài toán phân loại nhị phân trong không gian nhiều chiều. SVM tìm kiếm một siêu phẳng phân tách tuyến tính tối ưu $w^T x + b = 0$ sao cho khoảng cách (lề - margin) giữa siêu phẳng và các điểm dữ liệu gần nhất của hai lớp (Support Vectors) đạt giá trị cực đại:\n"
    "$$\\min_{w, b, \\xi} \\frac{1}{2} ||w||^2 + C \\sum_{i=1}^n \\xi_i$$\n"
    "Trong đó $C = 1.0$ là hệ số phạt cân bằng giữa độ lớn của lề và sai số phân loại $\\xi_i$.\n"
    "Nhược điểm của `LinearSVC` thuần túy trong Scikit-learn là chỉ trả về khoảng cách số học tới siêu phẳng thay vì xác suất. Để khắc phục điều này và hiển thị được thanh % độ tin cậy trên giao diện người dùng, nhóm đã bọc mô hình trong lớp `CalibratedClassifierCV(estimator=base_svc, cv=5)`. Thuật toán áp dụng phương pháp hồi quy logistic Platt Scaling qua 5 lượt kiểm định chéo (5-fold Cross Validation) để ánh xạ khoảng cách thành phân phối xác suất thực tế chuẩn tắc trong đoạn $[0, 1]$."
)

add_h3(doc, "C. Mô hình Random Forest (Rừng cây quyết định)")
add_p(doc,
    "Random Forest là thuật toán học kết hợp (Ensemble Learning) hoạt động dựa trên nguyên lý Bagging (Bootstrap Aggregating). Nhóm cấu hình mô hình với **200 cây quyết định** (`n_estimators=200`). Trong quá trình huấn luyện, mỗi cây con được xây dựng trên một tập con dữ liệu ngẫu nhiên có lặp lại, và tại mỗi nút phân nhánh, thuật toán chỉ chọn ngẫu nhiên một tập con các đặc trưng $\\sqrt{p}$ để tìm điểm cắt tối ưu.\n"
    "Khi dự đoán, kết quả là sự đồng thuận biểu quyết đa số (Majority Voting) của cả 200 cây. Cơ chế này giúp Random Forest triệt tiêu phương sai (Variance Reduction), loại bỏ hoàn toàn hiện tượng quá khớp (Overfitting) thường gặp ở các cây quyết định đơn lẻ, và đặc biệt có khả năng chống chịu cực tốt trước nhiễu dữ liệu."
)

add_h3(doc, "D. Mô hình Deep Learning Bi-GRU (Bidirectional GRU)")
add_p(doc,
    "Khác với các mô hình truyền thống xem văn bản như 'túi từ' (Bag of Words) và bỏ qua thứ tự từ ngữ, mạng nơ-ron hồi quy hai chiều Bi-GRU được thiết kế để xử lý tuần tự chuỗi thời gian văn bản. GRU (Gated Recurrent Unit) sử dụng hai cổng điều khiển: Cổng Reset ($r_t$) quyết định lượng thông tin quá khứ cần quên đi, và Cổng Cập nhật ($z_t$) kiểm soát lượng thông tin trạng thái ẩn mới cần lưu giữ. Bằng cách kết hợp hai luồng hồi quy song song (một luồng duyệt từ đầu câu đến cuối câu, một luồng duyệt ngược từ cuối câu về đầu câu), Bi-GRU nắm bắt trọn vẹn ngữ cảnh của từng từ dựa trên cả những từ xuất hiện trước và sau nó."
)

add_h3(doc, "E. Mô hình Pre-trained Transformer DistilBERT")
add_p(doc,
    "DistilBERT đại diện cho bước đột phá của kiến trúc Transformer và cơ chế Tự chú ý (Self-Attention). Mô hình được chắt lọc tri thức (Knowledge Distillation) từ mô hình BERT nguyên bản, giúp giảm 40% số lượng tham số và tăng tốc độ xử lý lên 60% nhưng vẫn bảo toàn tới 97% khả năng hiểu ngữ nghĩa ngôn ngữ tự nhiên. Quá trình fine-tuning cập nhật các trọng số của lớp biểu diễn ngôn ngữ kết hợp với lớp phân loại phân loại chuỗi (Sequence Classification Head) giúp mô hình đạt khả năng nhận diện ngữ cảnh ngữ nghĩa ở mức độ sâu sắc nhất."
)

add_h3(doc, "F. Chiến lược phân chia dữ liệu và các chỉ số đo lường học thuật")
add_p(doc,
    "Tập dữ liệu được phân chia theo tỷ lệ **80% tập Train (4.459 mẫu)** và **20% tập Test độc lập (1.115 mẫu)** bằng kỹ thuật phân tầng (`stratify=y`).\n"
    "Các chỉ số đo lường học thuật được định nghĩa chính xác theo chuẩn toán học:"
)
add_bullet(doc, "**Accuracy (Độ chính xác toàn thể)**: $\\text{Accuracy} = \\frac{\\text{TP} + \\text{TN}}{\\text{TP} + \\text{TN} + \\text{FP} + \\text{FN}}$")
add_bullet(doc, "**Precision (Độ chuẩn xác đối với lớp Spam)**: $\\text{Precision} = \\frac{\\text{TP}}{\\text{TP} + \\text{FP}}$ (Tỷ lệ những tin bị mô hình gắn nhãn Spam thực sự là Spam. Precision càng cao thì tỷ lệ chặn nhầm tin tốt càng thấp).")
add_bullet(doc, "**Recall (Độ nhạy / Độ bao phủ đối với lớp Spam)**: $\\text{Recall} = \\frac{\\text{TP}}{\\text{TP} + \\text{FN}}$ (Tỷ lệ những tin nhắn Spam trong thực tế mà mô hình phát hiện bắt trúng. Recall càng cao thì tỷ lệ bỏ sót tin rác càng thấp).")
add_bullet(doc, "**F1-Score (Trung bình điều hòa giữa Precision và Recall)**: $\\text{F1} = 2 \\times \\frac{\\text{Precision} \\times \\text{Recall}}{\\text{Precision} + \\text{Recall}}$")
add_bullet(doc, "**Confusion Matrix (Ma trận nhầm lẫn)**: Bảng vuông $2 \\times 2$ biểu thị số lượng mẫu thực tế so với nhãn dự đoán gồm 4 ô: True Negative (TN), False Positive (FP), False Negative (FN), True Positive (TP).")

add_h2(doc, "2.3. Workflow")
add_p(doc,
    "Quy trình vận hành luồng thông tin khép kín của hệ thống Smart Anti-Spam được mô tả chi tiết qua 8 bước tuần tự:"
)
add_bullet(doc, "**Bước 1: Tiếp nhận yêu cầu** - Người dùng truy cập giao diện web, dán hoặc nhập chuỗi tin nhắn SMS cần kiểm tra vào khung văn bản và bấm nút 'Kiểm tra ngay'.")
add_bullet(doc, "**Bước 2: Gửi yêu cầu qua HTTP** - Ứng dụng Frontend React đóng gói payload JSON dạng `{\"message\": \"...\"}` và gửi phương thức `POST` bất đồng bộ đến endpoint `/api/predict` của FastAPI Backend.")
add_bullet(doc, "**Bước 3: Xác thực và Tiền xử lý** - FastAPI tiếp nhận request, kiểm tra schema hợp lệ qua Pydantic. Module `ml_service` thực hiện làm sạch văn bản đồng bộ với quá trình huấn luyện: đưa về chữ thường, thay URL thành `<url>`, thay số thành `<num>`, lọc dấu câu.")
add_bullet(doc, "**Bước 4: Suy luận Trí tuệ Nhân tạo** - Pipeline Machine Learning đã kích hoạt (SVM hoặc Random Forest) tiếp nhận văn bản đã làm sạch, tính toán vector TF-IDF và đưa ra nhãn nhị phân cùng phân phối xác suất.")
add_bullet(doc, "**Bước 5: Trả kết quả thời gian thực** - Backend phản hồi kết quả về Frontend gồm nhãn phân loại (`spam` hoặc `ham`), cờ nhị phân `is_spam`, độ tin cậy phần trăm và tên mô hình AI đang phục vụ.")
add_bullet(doc, "**Bước 6: Lưu vết lịch sử tự động** - Backend tự động ghi nhận một bản ghi mới vào bảng `predictions` trong cơ sở dữ liệu SQLite nhằm phục vụ mục đích kiểm toán và thống kê Dashboard.")
add_bullet(doc, "**Bước 7: Thu thập phản hồi người dùng** - Nếu người dùng nhận thấy kết quả của AI không chính xác, họ bấm nút 'Báo cáo sai'. Hệ thống tự động chuyển tiếp nội dung tin nhắn và ID sang trang Feedback để người dùng gắn nhãn đúng thực tế và gửi về qua endpoint `/api/feedback`.")
add_bullet(doc, "**Bước 8: Tự động học lại (Retraining Loop)** - Khi lượng phản hồi tích lũy đạt ngưỡng, quy trình `retrain.py` được kích hoạt để hợp nhất dữ liệu, huấn luyện phiên bản mô hình mới, kiểm tra chất lượng và tự động thăng cấp lên Production.")

add_h2(doc, "2.4. System Design")
add_p(doc,
    "Hệ thống Smart Anti-Spam được xây dựng theo kiến trúc hướng dịch vụ (Service-Oriented Architecture - SOA) gồm 4 phân tầng độc lập, có tính module hóa cao:"
)

add_h3(doc, "A. Kiến trúc phân tầng (Layered Architecture)")
add_bullet(doc, "**Tầng Trình diễn (Presentation Layer - Frontend)**: Xây dựng bằng React 18, TypeScript và Vite. Đóng vai trò giao diện tương tác người dùng, hiển thị kết quả trực quan, biểu đồ thời gian thực, quản lý trạng thái kết nối Backend qua đèn báo Status Indicator.")
add_bullet(doc, "**Tầng Dịch vụ API (Application Gateway Layer - Backend)**: Xây dựng bằng Python FastAPI và Uvicorn ASGI Server. Đảm nhiệm việc định tuyến request, kiểm tra tính hợp lệ dữ liệu (Pydantic validation), xử lý ngoại lệ tập trung và điều phối nghiệp vụ giữa AI Engine và CSDL.")
add_bullet(doc, "**Tầng Trí tuệ Nhân tạo (AI & Inference Engine)**: Được thiết kế dưới dạng Singleton Service (`MLService`). Đảm nhận việc tải trước các pipeline mô hình đã huấn luyện vào bộ nhớ RAM, hỗ trợ chuyển đổi mô hình suy luận nóng (Dynamic Model Switching) giữa SVM và Random Forest qua API `/api/models/switch`.")
add_bullet(doc, "**Tầng Lưu trữ Bền vững (Data Persistence Layer)**: Sử dụng SQLite Database (`backend/data/antispam.db`) cấu hình chế độ WAL (Write-Ahead Logging). Cấu trúc gồm 2 bảng nghiệp vụ:"
    "\n  + Bảng `predictions`: Lưu `id`, `message_text`, `prediction`, `confidence`, `is_spam`, `model_name`, `created_at`."
    "\n  + Bảng `feedbacks`: Lưu `id`, `prediction_id`, `message_text`, `actual_label`, `predicted_label`, `user_note`, `created_at`."
)

add_h3(doc, "B. Thiết kế chi tiết các RESTful API Endpoints")
add_p(doc, "Backend cung cấp 7 endpoint API chuẩn RESTful có tài liệu OpenAPI tự động:")

tbl_api_headers = ["Phương thức", "Endpoint URL", "Đầu vào (Request)", "Đầu ra (Response)", "Chức năng nghiệp vụ chính"]
tbl_api_data = [
    ["POST", "/api/predict", "JSON: {message: string}", "JSON: {id, prediction, confidence, is_spam, model_name, created_at}", "Nhận tin nhắn, suy luận phân loại Spam/Ham và tự động lưu vào SQLite."],
    ["GET", "/api/history", "Query: limit, offset, label", "JSON: {total, limit, offset, items: [...]}", "Lấy danh sách lịch sử kiểm tra có hỗ trợ phân trang và lọc theo nhãn."],
    ["GET", "/api/dashboard", "None", "JSON: {total_scanned, total_spam, total_ham, model_info, model_comparisons, recent_activity}", "Tổng hợp dữ liệu thống kê lưu lượng quét phục vụ trang Admin Dashboard."],
    ["POST", "/api/feedback", "JSON: {prediction_id, message, actual_label, user_note}", "JSON: {status, message, feedback_id}", "Tiếp nhận phản hồi người dùng hiệu chỉnh nhãn khi AI phân loại sai."],
    ["GET", "/api/models/comparison", "None", "JSON: {models: [...], active_model: str}", "Cung cấp bảng số liệu thực nghiệm so sánh 4 mô hình AI."],
    ["POST", "/api/models/switch", "Query: model_key (svm | rf)", "JSON: {status, message, current_model}", "Chuyển đổi trực tiếp mô hình AI đang phục vụ suy luận."],
    ["GET", "/api/health", "None", "JSON: {status, model_loaded, database_connected, version}", "Kiểm tra trạng thái sẵn sàng hoạt động của toàn bộ hệ thống."]
]
add_styled_table(doc, tbl_api_headers, tbl_api_data, [0.8, 1.4, 1.3, 1.7, 1.8], align_left_col=4)

add_h3(doc, "C. Thiết kế Quy trình MLOps và DevOps")
add_p(doc,
    "Để đảm bảo vòng đời phát triển phần mềm và trí tuệ nhân tạo bền vững, hệ thống áp dụng các nguyên lý MLOps/DevOps hiện đại:\n"
    "1. **Model Versioning & Model Registry**: Toàn bộ các phiên bản mô hình được theo dõi có cấu trúc trong tệp `backend/ml/saved_models/model_registry.json`. Mỗi phiên bản ghi nhận rõ ràng mã định danh (vd: `v1.0.0`, `v1.1.20261128`), thời điểm huấn luyện, nguồn dữ liệu và các chỉ số Accuracy, Precision, Recall, F1.\n"
    "2. **Cổng kiểm duyệt chất lượng (Validation Gate)**: Trong script `retrain.py`, mô hình sau khi học lại dữ liệu phản hồi bắt buộc phải chạy qua tập Test độc lập. Nếu Accuracy $\\ge 98.0\\%$, mô hình mới được thăng cấp sang trạng thái `production`. Nếu không đạt, quy trình tự động cảnh báo và giữ nguyên phiên bản cũ.\n"
    "3. **Containerization với Docker Compose**: Hệ thống được đóng gói hoàn chỉnh bằng Docker đa tầng. Tệp `docker-compose.yml` định nghĩa hai dịch vụ `backend` (FastAPI cổng 8000) và `frontend` (Nginx cổng 5173), mount volume bền vững cho SQLite database.\n"
    "4. **Tích hợp liên tục (CI/CD với GitHub Actions)**: Tệp workflow `.github/workflows/ci.yml` tự động kích hoạt khi có commit mới, thực thi tuần tự việc huấn luyện lại mô hình, chạy 19 bài test PyTest và build kiểm tra TypeScript Frontend."
)

# ==================== PHẦN 3. RESULTS ====================
add_h1(doc, "PHẦN 3. RESULTS")

add_h2(doc, "3.1. Data Preprocessing")
add_p(doc,
    "Quy trình tiền xử lý dữ liệu được thực thi nghiêm ngặt thông qua module `dataset.py`. Kết quả làm sạch và chuẩn hóa văn bản được minh chứng rõ nét qua bảng so sánh 5 mẫu tin nhắn thực tế dưới đây:"
)

tbl_prep_headers = ["ID Mẫu", "Nhãn", "Nội dung tin nhắn gốc (Raw Text)", "Nội dung sau khi Tiền xử lý (Cleaned Text)"]
tbl_prep_data = [
    ["Mẫu 1", "SPAM", "Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005. Text FA to 87121 to receive entry question(std txt rate)T&C's apply 08452810075over18's", "free entry in <num> a wkly comp to win fa cup final tkts <num> may <num> text fa to <num> to receive entry question std txt rate t c s apply <num>"],
    ["Mẫu 2", "SPAM", "URGENT! You have won a 1 week FREE membership in our £100,000 prize jackpot! Txt CLAIM to 81010 to receive. Claim code KL341.", "urgent you have won a <num> week free membership in our <num> prize jackpot txt claim to <num> to receive claim code kl <num>"],
    ["Mẫu 3", "HAM", "Go until jurong point, crazy.. Available only in bugis n great world la e buffet... Cine there got amore wat...", "go until jurong point crazy available only in bugis n great world la e buffet cine there got amore wat"],
    ["Mẫu 4", "HAM", "U dun say so early hor... U c already then say...", "u dun say so early hor u c already then say"],
    ["Mẫu 5", "SPAM", "Click http://claim-gift-2026.xyz/bonus to get your $1000 Walmart voucher now!", "click <url> to get your <num> walmart voucher now"]
]
add_styled_table(doc, tbl_prep_headers, tbl_prep_data, [0.8, 0.7, 2.7, 2.8], align_left_col=3)
add_p(doc, "Nhận xét: Toàn bộ các đường link web độc hại và chuỗi số điện thoại trúng thưởng đã được quy đổi thành các token ngữ nghĩa `<url>` và `<num>`, giúp bộ trích xuất đặc trưng TF-IDF nắm bắt được bản chất hành vi lừa đảo mà không bị phụ thuộc vào chuỗi ký tự cụ thể.")

add_h2(doc, "3.2. Exploratory Data Analysis (EDA)")
add_p(doc,
    "Quá trình phân tích khám phá dữ liệu được thực thi trực tiếp trên tập 5.574 mẫu bằng script `backend/ml/eda.py`. Các số liệu định lượng về đặc tính độ dài văn bản được tổng hợp trong Bảng 4:"
)

tbl_eda_headers = ["Tiêu chí phân tích", "Nhóm tin nhắn Ham (Hợp lệ)", "Nhóm tin nhắn Spam (Độc hại)", "Chênh lệch / Đánh giá so sánh"]
tbl_eda_data = [
    ["Độ dài ký tự trung bình", "71.5 ký tự", "138.7 ký tự", "Tin nhắn Spam dài gấp **1.94 lần** tin nhắn Ham."],
    ["Số lượng từ trung bình", "14.3 từ", "23.9 từ", "Tin nhắn Spam có lượng từ vựng mồi chài nhiều hơn."],
    ["Độ dài ký tự lớn nhất", "910 ký tự", "224 ký tự", "Tin Ham có biến thiên độ dài rất rộng."],
    ["Độ dài ký tự ngắn nhất", "2 ký tự (vd: 'Ok')", "13 ký tự", "Tin Spam luôn cần độ dài tối thiểu để gửi thông điệp."],
    ["Vùng phân bố tập trung", "20 – 60 ký tự", "120 – 160 ký tự", "Spam tận dụng tối đa giới hạn 1 bản tin SMS (160 ký tự)."]
]
add_styled_table(doc, tbl_eda_headers, tbl_eda_data, [1.5, 1.5, 1.5, 2.5], align_left_col=3)

# Nhúng hình ảnh EDA
add_image_box(doc, FIGURES_DIR / "01_label_distribution.png", "Hình 3: Biểu đồ Phân bố Nhãn trong Tập Dữ liệu SMS Spam Collection (4.827 Ham vs 747 Spam)", width_in=5.0)
add_p(doc,
    "**Nhận xét Hình 3**: Biểu đồ phân bố nhãn phản ánh rõ nét sự mất cân bằng dữ liệu nghiêm trọng với 86.6% Ham và chỉ 13.4% Spam. Hiện tượng này khẳng định việc đánh giá mô hình phân loại tin nhắn bắt buộc phải dựa vào Precision và Recall của lớp Spam thay vì dựa vào Accuracy thuần túy."
)

add_image_box(doc, FIGURES_DIR / "02_message_length_distribution.png", "Hình 4: Biểu đồ So sánh Phân bố Độ dài Ký tự giữa Tin nhắn Ham và Spam", width_in=5.0)
add_p(doc,
    "**Nhận xét Hình 4**: Đồ thị biểu diễn phân bố độ dài ký tự cho thấy hai hình thái phân phối hoàn toàn tách biệt: Tin nhắn Ham có phân bố lệch trái mạnh mẽ (tập trung chủ yếu ở đoạn ngắn dưới 60 ký tự), trong khi tin nhắn Spam có phân bố hình chuông hẹp đỉnh tập trung quanh mốc 130–155 ký tự. Điều này phản ánh thực tế rằng kẻ phát tán tin rác luôn cố gắng tối ưu hóa chi phí gửi tin bằng cách nhồi nhét tối đa thông tin mời gọi, đường link và số liên lạc trong giới hạn cho phép của một tin nhắn SMS (160 ký tự)."
)

add_image_box(doc, FIGURES_DIR / "03_top_spam_words.png", "Hình 5: Biểu đồ Top 15 Từ Khóa Xuất hiện Nhiều Nhất trong Tin nhắn Spam", width_in=5.0)
add_p(doc,
    "**Nhận xét Hình 5**: Sau khi loại bỏ các từ dừng (Stopwords), 15 từ khóa dẫn đầu trong lớp tin nhắn Spam gồm: `call`, `free`, `txt`, `claim`, `prize`, `mobile`, `won`, `cash`, `reply`, `send`, `contact`, `urgent`, `service`. Đây đều là các từ ngữ mang tính chất mồi chài tài chính, giục giã hành động khẩn cấp. Việc TF-IDF trích xuất tốt các từ khóa này là tiền đề quyết định giúp mô hình đạt độ chính xác cực cao."
)

add_h2(doc, "3.3. Modeling")
add_p(doc,
    "Nhóm đã triển khai xây dựng và huấn luyện 4 mô hình AI. Bảng số liệu dưới đây phản ánh trung thực kết quả đo đạc thực tế 100% trên tập kiểm thử độc lập gồm **1.115 mẫu (965 Ham, 150 Spam)**:"
)

tbl_res_headers = ["Mô hình AI", "Thuật toán / Cấu hình", "Accuracy", "Precision (Spam)", "Recall (Spam)", "F1-Score", "Trạng thái thực tế"]
tbl_res_data = [
    ["Random Forest", "RandomForest (200 trees)", "98.83%", "99.28% ⭐", "91.95%", "95.47%", "Đã đo đạc thực tế 100%"],
    ["SVM Baseline", "LinearSVC (Calibrated cv=5)", "98.74%", "95.30%", "95.30% ⭐", "95.30%", "Đã đo đạc thực tế 100%"],
    ["SVM Retrained", "LinearSVC + 7 Feedbacks", "98.83%", "95.95%", "95.30%", "95.62%", "Phiên bản mới qua MLOps"],
    ["Bi-GRU", "PyTorch Bi-GRU (128d)", "[Chờ đo đạc]", "-", "-", "-", "Mã nguồn hoàn chỉnh 100%"],
    ["DistilBERT", "distilbert-base-uncased", "[Chờ đo đạc]", "-", "-", "-", "Mã nguồn hoàn chỉnh 100%"]
]
add_styled_table(doc, tbl_res_headers, tbl_res_data, [1.3, 1.8, 0.8, 1.1, 0.9, 0.8, 1.3], align_left_col=6)

add_image_box(doc, FIGURES_DIR / "04_confusion_matrices.png", "Hình 6: Ma trận Nhầm lẫn (Confusion Matrix) Thực tế của Mô hình SVM và Random Forest trên 1.115 mẫu Test", width_in=5.2)

add_h3(doc, "Phân tích chuyên sâu kết quả thực nghiệm và Ma trận nhầm lẫn")
add_p(doc,
    "Dựa trên số liệu đo đạc thực tế từ tệp `svm_metrics.json`, `rf_metrics.json` và Hình 6:\n"
    "1. **Mô hình Random Forest (200 cây quyết định)**:\n"
    "   - Đạt **Accuracy 98.83%** và **Precision đối với nhãn Spam lên tới 99.28%**.\n"
    "   - Ma trận nhầm lẫn ghi nhận: TN = 965, **FP = 1 (Chỉ duy nhất 1 mẫu)**, FN = 12, TP = 137.\n"
    "   - *Ý nghĩa thực tiễn*: Trong số 966 tin nhắn hợp lệ của người dùng, Random Forest chỉ đoán nhầm duy nhất đúng 1 tin thành Spam. Trong môi trường thực tế, việc chặn nhầm tin nhắn quan trọng (False Positive) là lỗi gây ức chế nhất cho người dùng. Do đó, Random Forest là sự lựa chọn hoàn hảo đối với người dùng cá nhân để đảm bảo độ an toàn tin nhắn đến.\n"
    "2. **Mô hình Support Vector Machine (LinearSVC)**:\n"
    "   - Đạt **Accuracy 98.74%**, **Precision 95.30%**, và **Recall đối với nhãn Spam đạt 95.30%**.\n"
    "   - Ma trận nhầm lẫn ghi nhận: TN = 959, FP = 7, **FN = 7**, TP = 142.\n"
    "   - *Ý nghĩa thực tiễn*: SVM có khả năng phát hiện và bắt trúng 142/150 tin nhắn rác (chỉ bỏ lọt 7 tin rác, bắt trúng nhiều hơn Random Forest 5 tin). Do đó, SVM là sự lựa chọn ưu tiên tại các cổng kiểm soát an ninh mạng của doanh nghiệp cần ngăn chặn triệt để mã độc và spam.\n"
    "3. **Hiệu quả của quy trình MLOps Retraining**:\n"
    "   - Sau khi tiếp nhận 7 phản hồi người dùng trong CSDL SQLite và kích hoạt script `retrain.py`, mô hình SVM phiên bản mới (`v1.1.20261128`) đã nâng Accuracy lên **98.83%**, Precision tăng lên **95.95%** và giảm số ca đoán nhầm FP từ 7 xuống còn 6 mẫu."
)

add_h3(doc, "Benchmark độ trễ suy luận thực tế (Inference Latency Benchmark)")
add_p(doc, "Nhóm đã xây dựng kịch bản benchmark đo đạc trực tiếp thời gian suy luận trên 100 mẫu tin nhắn ngẫu nhiên:")

tbl_lat_headers = ["Mô hình AI", "Tổng thời gian suy luận (100 mẫu)", "Độ trễ trung bình trên 1 tin nhắn", "Đánh giá hiệu năng thời gian thực"]
tbl_lat_data = [
    ["Support Vector Machine (SVM)", "85.39 ms", "0.85 ms / tin nhắn", "Siêu tốc (< 1ms). Phù hợp tải cực lớn hàng nghìn request/giây."],
    ["Random Forest (200 Trees)", "1.302,46 ms", "13.02 ms / tin nhắn", "Rất nhanh (~13ms). Hoàn toàn mượt mà đối với ứng dụng Web."]
]
add_styled_table(doc, tbl_lat_headers, tbl_lat_data, [1.7, 1.8, 1.8, 2.7], align_left_col=3)

# ==================== 3.4. USER INTERFACE (BỐ TRÍ 2 ẢNH / TRANG A4) ====================
add_h1(doc, "3.4. User Interface")
add_p(doc,
    "Hệ thống ứng dụng Web hoàn chỉnh đã được triển khai và vận hành thực tế tại địa chỉ `http://127.0.0.1:5173`. Các hình ảnh chụp thực tế dưới đây minh chứng đầy đủ các chức năng đã xây dựng (được bố trí theo tiêu chuẩn 2 ảnh trên một trang A4, kèm chú thích căn giữa ngay dưới ảnh và không tách trang):"
)

# Cặp 1: Hình 7 & Hình 8 (Trang 1 của UI)
add_ui_image_box(doc, SCREENSHOTS_DIR / "08_swagger_api_docs.png", 
                 "Hình 7: Giao diện Tài liệu API Swagger UI tương tác trực tiếp của FastAPI Backend", 
                 width_in=4.9)
add_ui_image_box(doc, SCREENSHOTS_DIR / "01_trang_chu.png", 
                 "Hình 8: Giao diện Trang chủ Hệ thống Smart Anti-Spam giới thiệu chỉ số 99.28% và tính năng", 
                 width_in=4.9)

doc.add_page_break()

# Cặp 2: Hình 9 & Hình 10 (Trang 2 của UI)
add_ui_image_box(doc, SCREENSHOTS_DIR / "02_kiem_tra_spam.png", 
                 "Hình 9: Giao diện Kiểm tra Tin nhắn phát hiện nhãn SPAM cảnh báo đỏ kèm thanh Confidence 99.99%", 
                 width_in=4.9)
add_ui_image_box(doc, SCREENSHOTS_DIR / "03_kiem_tra_ham.png", 
                 "Hình 10: Giao diện Kiểm tra Tin nhắn phân loại nhãn HAM an toàn màu xanh", 
                 width_in=4.9)

doc.add_page_break()

# Cặp 3: Hình 11 & Hình 12 (Trang 3 của UI)
add_ui_image_box(doc, SCREENSHOTS_DIR / "04_admin_dashboard.png", 
                 "Hình 11: Giao diện Admin Analytics Dashboard thống kê số lượng tin nhắn, tỷ lệ % và biểu đồ phân bổ", 
                 width_in=4.9)
add_ui_image_box(doc, SCREENSHOTS_DIR / "05_bang_so_sanh_ai.png", 
                 "Hình 12: Bảng So sánh 4 Mô hình AI và Bộ công cụ chuyển đổi mô hình nóng (Model Switcher) trên Dashboard", 
                 width_in=4.9)

doc.add_page_break()

# Cặp 4: Hình 13 & Hình 14 (Trang 4 của UI)
add_ui_image_box(doc, SCREENSHOTS_DIR / "06_lich_su_quet.png", 
                 "Hình 13: Giao diện Lịch sử Quét Tin nhắn hiển thị dữ liệu lưu trữ từ SQLite có phân trang và lọc nhãn", 
                 width_in=4.9)
add_ui_image_box(doc, SCREENSHOTS_DIR / "07_trang_feedback.png", 
                 "Hình 14: Giao diện Gửi Phản hồi Người dùng khi AI phân loại sai phục vụ MLOps Retraining Loop", 
                 width_in=4.9)

# ==================== 3.5. TESTING AND IMPROVEMENTS ====================
add_h1(doc, "3.5. Testing and Improvements")
add_p(doc,
    "Chất lượng phần mềm và độ tin cậy của hệ thống được kiểm chứng qua bộ kiểm thử tự động **PyTest gồm 19 test cases** chạy tự động tại `backend/tests/`. Kết quả kiểm thử đạt tỷ lệ thành công **100% (19/19 PASSED)** trong thời gian thực thi 2.25 giây."
)

tbl_test_headers = ["STT", "Hạng mục kiểm thử", "Dữ liệu đầu vào (Input)", "Kết quả mong đợi", "Kết quả thực tế", "Trạng thái"]
tbl_test_data = [
    ["TC01", "Health Check API", "GET /api/health", "HTTP 200, status: healthy, model_loaded: true", "Khớp mong đợi", "PASSED"],
    ["TC02", "Root Welcome API", "GET /", "HTTP 200, status: online, link docs", "Khớp mong đợi", "PASSED"],
    ["TC03", "Phân loại Spam", "POST /api/predict (tin nhắn trúng thưởng jackpot)", "HTTP 200, prediction: spam, is_spam: true, confidence > 0.8", "Khớp mong đợi (conf: 0.9997)", "PASSED"],
    ["TC04", "Phân loại Ham", "POST /api/predict (tin nhắn hẹn ăn trưa bạn bè)", "HTTP 200, prediction: ham, is_spam: false, confidence > 0.8", "Khớp mong đợi (conf: 0.9990)", "PASSED"],
    ["TC05", "Bắt lỗi tin nhắn rỗng", "POST /api/predict {message: ''}", "HTTP 422 Unprocessable Content, trả về chi tiết lỗi", "Khớp mong đợi (HTTP 422)", "PASSED"],
    ["TC06", "Bắt lỗi khoảng trắng", "POST /api/predict {message: '    '}", "HTTP 422 Unprocessable Content", "Khớp mong đợi (HTTP 422)", "PASSED"],
    ["TC07", "Truy vấn lịch sử", "GET /api/history?limit=10&offset=0", "HTTP 200, total >= 2, danh sách items đầy đủ trường", "Khớp mong đợi", "PASSED"],
    ["TC08", "Lọc lịch sử Spam", "GET /api/history?label=spam", "HTTP 200, 100% bản ghi trả về có prediction == 'spam'", "Khớp mong đợi", "PASSED"],
    ["TC09", "Lấy số liệu Dashboard", "GET /api/dashboard", "HTTP 200, total_scanned khớp COUNT(*) trong SQLite", "Khớp mong đợi", "PASSED"],
    ["TC10", "Gửi Feedback hợp lệ", "POST /api/feedback (gán nhãn đúng 'spam')", "HTTP 201 Created, feedback_id > 0, lưu DB thành công", "Khớp mong đợi", "PASSED"],
    ["TC11", "Bắt lỗi Feedback sai", "POST /api/feedback (actual_label: 'invalid')", "HTTP 422 Unprocessable Content", "Khớp mong đợi", "PASSED"],
    ["TC12", "Lấy bảng so sánh AI", "GET /api/models/comparison", "HTTP 200, danh sách 4 mô hình AI", "Khớp mong đợi", "PASSED"],
    ["TC13", "Chuyển sang Random Forest", "POST /api/models/switch?model_key=rf", "HTTP 200, current_model: Random Forest", "Khớp mong đợi", "PASSED"],
    ["TC14", "Dự đoán với Random Forest", "POST /api/predict (tin nhắn trúng thưởng)", "HTTP 200, model_name chứa 'Random Forest'", "Khớp mong đợi", "PASSED"],
    ["TC15", "Chuyển lại về SVM", "POST /api/models/switch?model_key=svm", "HTTP 200, current_model: SVM", "Khớp mong đợi", "PASSED"],
    ["TC16", "Kiểm tra lưu SQLite", "Query trực tiếp bảng predictions", "Dữ liệu tin nhắn, nhãn, xác suất được ghi nhận chuẩn xác", "Khớp mong đợi", "PASSED"],
    ["TC17", "Kiểm tra lưu Feedback DB", "Query trực tiếp bảng feedbacks", "Dữ liệu phản hồi, ghi chú người dùng ghi nhận đầy đủ", "Khớp mong đợi", "PASSED"],
    ["TC18", "Bắt lỗi tin nhắn >5000 ký tự", "POST /api/predict (chuỗi 5001 ký tự)", "HTTP 422 Unprocessable Content", "Khớp mong đợi", "PASSED"],
    ["TC19", "Bắt lỗi Model Key lạ", "POST /api/models/switch?model_key=unknown", "HTTP 400 Bad Request kèm thông điệp giải thích", "Khớp mong đợi", "PASSED"]
]
add_styled_table(doc, tbl_test_headers, tbl_test_data, [0.5, 1.4, 1.8, 1.9, 1.3, 0.7], align_left_col=3)

add_image_box(doc, SCREENSHOTS_DIR / "09_ket_qua_pytest.png", "Hình 15: Kết quả Chạy Kiểm thử Tự động PyTest Đạt 19/19 Test Cases Passed 100%", width_in=5.0)
add_image_box(doc, SCREENSHOTS_DIR / "10_retraining_mlops.png", "Hình 16: Kết quả Chạy Thực nghiệm Quy trình MLOps Retraining Tự động Nạp Feedback từ SQLite", width_in=5.0)

add_h3(doc, "Ghi nhận lỗi kỹ thuật và các cải tiến đã thực hiện")
add_bullet(doc, "**Lỗi xung đột cổng 8000 (Address already in use)**: Được khắc phục triệt để bằng script giải phóng cổng tự động trước khi chạy server trong `run_all.sh`.")
add_bullet(doc, "**Cảnh báo Pydantic v2 Deprecation**: Được nâng cấp chuẩn hóa sang cú pháp `json_schema_extra` trong tệp `schemas.py`.")
add_bullet(doc, "**Cổng kiểm duyệt chất lượng mô hình (Validation Gate)**: Được tích hợp vào `retrain.py` để ngăn chặn hiện tượng suy giảm độ chính xác nếu người dùng gửi phản hồi phá hoại.")

# ==================== PHẦN 4. PROJECTED IMPACT ====================
add_h1(doc, "PHẦN 4. PROJECTED IMPACT")

add_h2(doc, "4.1. Accomplishments and Benefits")
add_p(doc,
    "Dự án Smart Anti-Spam đã hoàn thành xuất sắc các mục tiêu nghiên cứu và kỹ thuật đề ra, mang lại những giá trị thiết thực trên cả phương diện học thuật lẫn ứng dụng thực tiễn:\n"
    "1. **Về mặt Khoa học & Công nghệ AI**:\n"
    "   - Chứng minh được tính hiệu quả và vượt trội của mô hình học kết hợp **Random Forest với Precision đạt tới 99.28%** và **SVM với Recall đạt 95.30%** trên tập dữ liệu tin nhắn SMS thực tế.\n"
    "   - Đo đạc chính xác thời gian suy luận thực tế đạt mức siêu tốc (**0.85 ms đối với SVM**), khẳng định tính khả thi vượt trội khi tích hợp vào các hệ thống viễn thông hoặc cổng thanh toán trực tuyến xử lý hàng triệu tin nhắn mỗi ngày.\n"
    "2. **Về mặt Kỹ thuật Phần mềm & Sản phẩm**:\n"
    "   - Xây dựng thành công một sản phẩm Full-stack khép kín hoàn chỉnh, giao diện web đẹp mắt, responsive, kết nối RESTful API chuẩn mực, có kiểm thử tự động 100% bao phủ.\n"
    "   - Tính năng chuyển đổi mô hình nóng (Dynamic Model Switching) trực tiếp trên trang Admin mang lại sự linh hoạt tối đa cho người quản trị hệ thống.\n"
    "3. **Về mặt MLOps & Vận hành**:\n"
    "   - Đóng gói toàn bộ giải pháp bằng Docker Compose giúp việc triển khai cài đặt chỉ mất một câu lệnh duy nhất.\n"
    "   - Quy trình Active Learning Feedback Loop giúp mô hình không bị 'lạc hậu' theo thời gian mà liên tục tự thích nghi với các chiêu trò lừa đảo mới của kẻ phát tán spam."
)

add_h2(doc, "4.2. Future Improvements")
add_p(doc,
    "Nhằm nâng tầm hệ thống lên cấp độ ứng dụng thương mại quy mô lớn, nhóm định hướng các mục tiêu mở rộng trong tương lai:\n"
    "1. **Mở rộng Đa ngôn ngữ (Đặc biệt là Tiếng Việt)**: Thu thập và gán nhãn tập dữ liệu tin nhắn SMS rác, tin nhắn mạo danh ngân hàng và quảng cáo cờ bạc tại Việt Nam; tích hợp các công cụ tách từ chuyên dụng như PyVi hoặc VnCoreNLP.\n"
    "2. **Ứng dụng Trí tuệ Nhân tạo có Thể giải thích (Explainable AI - XAI)**: Tích hợp thư viện SHAP (SHapley Additive exPlanations) hoặc LIME để làm nổi bật (Highlight) trực quan các từ khóa trong tin nhắn đã kích hoạt quyết định gán nhãn Spam, giúp người dùng hiểu rõ căn cứ phán đoán của AI.\n"
    "3. **Hoàn thiện Thực nghiệm Deep Learning**: Bổ sung tài nguyên phần cứng GPU/MPS để hoàn thiện bảng số liệu đo đạc song song của Bi-GRU và DistilBERT trên tập dữ liệu lớn.\n"
    "4. **Triển khai Hạ tầng Đám mây (Cloud Native & Kubernetes)**: Đóng gói các microservices triển khai lên Kubernetes (EKS/GKE) có cơ chế tự động co giãn tải (Auto-scaling) và tích hợp hàng đợi thông điệp Apache Kafka để xử lý luồng dữ liệu tin nhắn khổng lồ."
)

# ==================== PHẦN 5. KẾT LUẬN ====================
add_h1(doc, "PHẦN 5. KẾT LUẬN")
add_p(doc,
    "Trải qua 6 giai đoạn nghiên cứu, thiết kế, phát triển và kiểm thử nghiêm túc từ ngày 13/11/2026 đến ngày 29/11/2026, Nhóm 3 đã hoàn thành toàn diện và vượt mức các yêu cầu của **Đề tài 12: Smart Anti-Spam & Malicious Content Filtering System** trong khuôn khổ môn học **Phát triển Hệ thống Thông minh**."
)
add_p(doc,
    "**Tóm tắt các kết quả cốt lõi đạt được:**\n"
    "1. Đã nghiên cứu, tiền xử lý và phân tích khám phá dữ liệu (EDA) trên tập chuẩn quốc tế 5.574 mẫu tin nhắn UCI SMS Spam Collection.\n"
    "2. Đã xây dựng và đánh giá thực nghiệm trung thực giữa 4 mô hình AI. Kết quả thực tế khẳng định **Random Forest đạt Precision 99.28%** (chỉ nhầm 1 mẫu duy nhất trên 965 tin Ham) và **SVM đạt Recall 95.30%** với độ trễ suy luận siêu tốc **0.85 ms**.\n"
    "3. Đã xây dựng trọn vẹn ứng dụng Full-stack gồm FastAPI Backend (7 RESTful APIs), CSDL SQLite chế độ WAL, và ứng dụng Web Frontend React 18 + TypeScript + Vite (5 trang chức năng).\n"
    "4. Đã thiết lập thành công quy trình MLOps Retraining Loop: ghi nhận phản hồi, tự động học lại mô hình mới phiên bản v1.1 nâng Accuracy lên 98.83%, lưu Model Registry, đóng gói Docker Compose và CI/CD GitHub Actions.\n"
    "5. Hệ thống đã vượt qua 100% bộ kiểm thử tự động PyTest (19/19 test cases Passed) và sẵn sàng vận hành thực tế."
)
add_p(doc,
    "Dự án không chỉ giúp các thành viên trong nhóm làm chủ các kỹ năng chuyên môn sâu về Khoa học Dữ liệu, Xử lý Ngôn ngữ Tự nhiên và Kỹ thuật Phần mềm hiện đại, mà còn rèn luyện tư duy kỹ sư MLOps thực thụ: xây dựng những hệ thống thông minh có khả năng sống sót, thích ứng và tạo ra giá trị bảo vệ an toàn thông tin cho người dùng trong môi trường số."
)

# ==================== PHẦN 6. TEAM MEMBER REVIEW AND COMMENT ====================
add_h1(doc, "PHẦN 6. TEAM MEMBER REVIEW AND COMMENT")

add_h2(doc, "6.1. Ảnh Tập Thể Nhóm 3")
table_team_img = doc.add_table(rows=1, cols=1)
table_team_img.alignment = WD_TABLE_ALIGNMENT.CENTER
cell_t = table_team_img.cell(0, 0)
cell_t.width = Inches(5.8)
set_cell_background(cell_t, "F8FAFC")
set_cell_margins(cell_t, top=180, bottom=180, left=180, right=180)
p_t_img = cell_t.paragraphs[0]
p_t_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_t_img.paragraph_format.space_before = Pt(4)
p_t_img.paragraph_format.space_after = Pt(4)
r_t_txt = p_t_img.add_run("[KHU VỰC CHÈN ẢNH TẬP THỂ NHÓM 3]\n(Nhóm chèn ảnh chụp chung 4 thành viên tại đây trước khi nộp)")
r_t_txt.font.name = 'Times New Roman'
r_t_txt.font.size = Pt(11)
r_t_txt.font.italic = True
r_t_txt.font.color.rgb = RGBColor(100, 116, 139)

add_h2(doc, "6.2. Bảng Đánh Giá Mức Độ Đóng Góp và Nhận Xét Thành Viên")
add_p(doc, "Bảng đánh giá chính thức dựa trên kết quả sản phẩm đầu ra và tinh thần cộng tác thực tế của 4 thành viên Nhóm 3:")

tbl_rev_headers = ["STT", "Họ và tên thành viên", "Vai trò chính", "Đóng góp (%)", "Nhận xét và Đánh giá chi tiết (Review and Comment)"]
tbl_rev_data = [
    [
        "1",
        "Hồ Khánh Linh",
        "Trưởng nhóm\nBackend & QA",
        "25%",
        "Hoàn thành xuất sắc vai trò nhóm trưởng; điều phối tiến độ nhịp nhàng, giải quyết triệt để các xung đột kỹ thuật; xây dựng kiến trúc Backend FastAPI vững chắc, kết nối SQLite tối ưu; thiết kế bộ test suite PyTest 19 test cases bao phủ toàn diện."
    ],
    [
        "2",
        "Nguyễn Hữu Đại",
        "Data Engineering\n& NLP Specialist",
        "25%",
        "Hoàn thành xuất sắc nhiệm vụ chuẩn bị dữ liệu; thu thập và làm sạch chuẩn hóa tập dữ liệu UCI SMS Spam 5.574 mẫu; thiết kế pipeline regex chuẩn xác; thực hiện phân tích khám phá dữ liệu (EDA) sâu sắc và xuất bản 4 biểu đồ trực quan hóa khoa học."
    ],
    [
        "3",
        "Đinh Quốc Khánh",
        "Machine Learning\nEngineer",
        "25%",
        "Hoàn thành xuất sắc mảng Trí tuệ Nhân tạo; nghiên cứu sâu sắc lý thuyết TF-IDF, SVM và Random Forest; tối ưu hóa mô hình đạt kết quả thực nghiệm ấn tượng (Random Forest đạt Precision 99.28%); xây dựng hoàn chỉnh mã nguồn kiến trúc mạng Bi-GRU và DistilBERT."
    ],
    [
        "4",
        "Nguyễn Khắc Hưng",
        "Frontend Developer\n& MLOps Engineer",
        "25%",
        "Hoàn thành xuất sắc giao diện người dùng và hạ tầng MLOps; phát triển ứng dụng React + TypeScript + Vite 5 trang chuyên nghiệp, có chức năng đổi mô hình nóng; xây dựng thành công quy trình Retraining Loop tự động nạp feedback và đóng gói Docker Compose."
    ]
]
add_styled_table(doc, tbl_rev_headers, tbl_rev_data, [0.5, 1.4, 1.3, 0.9, 3.4], align_left_col=4)

# ==================== PHẦN 7. INSTRUCTOR REVIEW AND COMMENT ====================
add_h1(doc, "PHẦN 7. INSTRUCTOR REVIEW AND COMMENT")
add_p(doc, "Khu vực đánh giá chính thức của Giảng viên hướng dẫn và Hội đồng chấm đồ án môn học Phát triển Hệ thống Thông minh:")

tbl_inst_headers = ["CATEGORY (TIÊU CHÍ ĐÁNH GIÁ)", "MAX SCORE", "SCORE (ĐIỂM ĐẠT)", "REVIEW AND COMMENT (NHẬN XÉT CỦA GIẢNG VIÊN)"]
tbl_inst_data = [
    ["IDEA (Ý tưởng, tính cấp thiết và mục tiêu đề tài)", "10", "____ / 10", ""],
    ["APPLICATION (Sản phẩm phần mềm, độ hoàn thiện hệ thống)", "30", "____ / 30", ""],
    ["RESULT (Kết quả thực nghiệm AI, độ chính xác và đánh giá)", "30", "____ / 30", ""],
    ["PROJECT MANAGEMENT (Quản lý tiến độ, MLOps, làm việc nhóm)", "10", "____ / 10", ""],
    ["PRESENTATION & REPORT (Chất lượng báo cáo, slide, thuyết trình)", "20", "____ / 20", ""],
    ["TOTAL (TỔNG ĐIỂM ĐỒ ÁN)", "100", "____ / 100", ""]
]
add_styled_table(doc, tbl_inst_headers, tbl_inst_data, [2.5, 1.0, 1.2, 2.8], align_left_col=3)

p_sign = doc.add_paragraph()
p_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_sign.paragraph_format.space_before = Pt(30)
p_sign.paragraph_format.space_after = Pt(0)
r_sign = p_sign.add_run("Chữ ký Giảng viên Hướng dẫn / Người chấm thi\n\n\n\n\n_____________________________________________\n(Ký và ghi rõ họ tên)")
r_sign.font.name = 'Times New Roman'
r_sign.font.size = Pt(11.5)
r_sign.font.italic = True

# ==================== TÀI LIỆU THAM KHẢO ====================
doc.add_page_break()
h_ref = doc.add_heading("TÀI LIỆU THAM KHẢO", level=1)
h_ref.paragraph_format.space_before = Pt(14)
h_ref.paragraph_format.space_after = Pt(8)
h_ref.paragraph_format.keep_with_next = True
for r in h_ref.runs:
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(30, 58, 138)

refs = [
    "Almeida, T. A., & Gómez Hidalgo, J. M. (2012). SMS Spam Collection Data Set. UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/228/sms+spam+collection",
    "Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, E. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825-2830.",
    "Tiangolo, S. (2018). FastAPI: Modern, fast (high-performance), web framework for building APIs with Python 3.8+. https://fastapi.tiangolo.com/",
    "Sanh, V., Debut, L., Chaumond, J., & Wolf, T. (2019). DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter. arXiv preprint arXiv:1910.01108.",
    "Cho, K., van Merriënboer, B., Gulcehre, C., Bahdanau, D., Bougares, F., Schwenk, H., & Bengio, Y. (2014). Learning Phrase Representations using RNN Encoder-Decoder for Statistical Machine Translation. Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP), 1724-1734.",
    "Breiman, L. (2001). Random Forests. Machine Learning, 45(1), 5-32.",
    "Cortes, C., & Vapnik, V. (1995). Support-Vector Networks. Machine Learning, 20(3), 273-297."
]

for idx, ref in enumerate(refs, 1):
    p_rf = doc.add_paragraph()
    p_rf.paragraph_format.space_before = Pt(2)
    p_rf.paragraph_format.space_after = Pt(4)
    p_rf.paragraph_format.line_spacing = 1.25
    r_idx = p_rf.add_run(f"[{idx}] ")
    r_idx.font.bold = True
    r_idx.font.name = 'Times New Roman'
    r_txt = p_rf.add_run(ref)
    r_txt.font.name = 'Times New Roman'
    r_txt.font.size = Pt(11.5)

# Lưu tệp Word mới (KHÔNG ghi đè tệp gốc)
doc.save(OUTPUT_DOCX)
print(f"[THÀNH CÔNG] Đã tạo tệp Word báo cáo hoàn chỉnh V2 tại: {OUTPUT_DOCX}")
