#!/usr/bin/env python3
"""
Script tự động chuyển đổi và định dạng Báo cáo học thuật thành tệp Microsoft Word (.docx).
- Định dạng chuẩn bài tập lớn đại học: Trang bìa, Mục lục, Danh mục bảng/ảnh, Bảng biểu chuyên nghiệp, Nhúng ảnh EDA trực tiếp.
- Đầu ra: docs/BAO_CAO_BAI_TAP_LON_NHOM_3.docx
"""

import os
from pathlib import Path
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE_DIR = Path(__file__).resolve().parent.parent
FIGURES_DIR = BASE_DIR.parent / "docs" / "figures"
OUTPUT_DOCX = BASE_DIR.parent / "docs" / "BAO_CAO_BAI_TAP_LON_NHOM_3.docx"

def set_cell_background(cell, fill_hex):
    """Đặt màu nền cho ô trong bảng docx."""
    tcPr = cell._element.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Đặt lề trong cho ô bảng."""
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def style_table(table, col_widths, headers, data_rows, highlight_col=-1):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "1E293B") # Dark slate
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
            run.font.size = Pt(9.5)
            run.font.name = 'Times New Roman'
        hdr_cells[i].width = Inches(col_widths[i])
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=120, right=120)

    # Data Rows
    for r_idx, row in enumerate(data_rows):
        row_cells = table.add_row().cells
        bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            row_cells[c_idx].text = str(val)
            set_cell_background(row_cells[c_idx], bg_color)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 1 and len(str(val)) > 15 else WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.size = Pt(9)
                run.font.name = 'Times New Roman'
                if c_idx == highlight_col or "⭐" in str(val) or "98." in str(val) or "99." in str(val):
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(16, 120, 60)
            row_cells[c_idx].width = Inches(col_widths[c_idx])
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=100, right=100)

def generate_docx():
    print("[*] Đang khởi tạo tài liệu Word...")
    doc = Document()

    # Cấu hình lề trang chuẩn A4 (Lề trái 3cm, phải 2cm, trên/dưới 2cm)
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(0.8)

    # Cấu hình Style mặc định
    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    font.color.rgb = RGBColor(30, 41, 59)

    # ==================== TRANG BÌA ====================
    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_uni = p_uni.add_run("BỘ GIÁO DỤC VÀ ĐÀO TẠO\nTRƯỜNG ĐẠI HỌC BÁCH KHOA / CÔNG NGHỆ\nKHOA HỆ THỐNG THÔNG MINH & TRÍ TUỆ NHÂN TẠO\n")
    r_uni.font.size = Pt(13)
    r_uni.font.bold = True

    p_line = doc.add_paragraph()
    p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_line = p_line.add_run("-------------------- *** --------------------")
    r_line.font.bold = True

    for _ in range(3):
        doc.add_paragraph()

    p_title_main = doc.add_paragraph()
    p_title_main.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_title_main.add_run("BÁO CÁO BÀI TẬP LỚN\nMÔN HỌC: PHÁT TRIỂN HỆ THỐNG THÔNG MINH\n\n")
    r_sub.font.size = Pt(14)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(37, 99, 235)

    r_topic = p_title_main.add_run("ĐỀ TÀI 12:\nSMART ANTI-SPAM & MALICIOUS CONTENT FILTERING SYSTEM\n")
    r_topic.font.size = Pt(17)
    r_topic.font.bold = True
    r_topic.font.color.rgb = RGBColor(15, 23, 42)

    r_desc = p_title_main.add_run("(Hệ thống lọc Spam và nội dung độc hại trên nền tảng nhắn tin bằng Trí tuệ Nhân tạo & MLOps)")
    r_desc.font.size = Pt(12)
    r_desc.font.italic = True

    for _ in range(4):
        doc.add_paragraph()

    # Bảng thông tin sinh viên & Giảng viên trên bìa
    info_table = doc.add_table(rows=6, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_data = [
        ("Giảng viên hướng dẫn:", "Thầy / Cô phụ trách môn học"),
        ("Nhóm sinh viên thực hiện:", "NHÓM 3"),
        ("1. Hồ Khánh Linh (Trưởng nhóm):", "Backend Architecture, System Integration & Testing"),
        ("2. Nguyễn Hữu Đại:", "Data Engineering, Preprocessing & EDA"),
        ("3. Đinh Quốc Khánh:", "Machine Learning Modeling & Evaluation"),
        ("4. Nguyễn Khắc Hưng:", "Frontend Development, MLOps Loop & DevOps")
    ]
    for i, (k, v) in enumerate(info_data):
        c0, c1 = info_table.rows[i].cells
        c0.text = k
        c1.text = v
        c0.paragraphs[0].runs[0].font.bold = True
        c0.paragraphs[0].runs[0].font.size = Pt(11)
        c1.paragraphs[0].runs[0].font.size = Pt(11)
        c0.width = Inches(2.5)
        c1.width = Inches(4.0)

    for _ in range(3):
        doc.add_paragraph()

    p_year = doc.add_paragraph()
    p_year.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_year = p_year.add_run("Hà Nội, Tháng 11 Năm 2026")
    r_year.font.size = Pt(12)
    r_year.font.bold = True

    doc.add_page_break()

    # ==================== NỘI DUNG CHÍNH ====================
    # Đọc nội dung Markdown từ docs/BAO_CAO_BAI_TAP_LON_NHOM_3.md
    md_path = BASE_DIR.parent / "docs" / "BAO_CAO_BAI_TAP_LON_NHOM_3.md"
    print(f"[*] Đọc nội dung từ {md_path}...")
    with open(md_path, "r", encoding="utf-8") as f:
        md_content = f.read()

    lines = md_content.splitlines()
    in_cover = True

    for line in lines:
        line_str = line.strip()

        # Bỏ qua phần bìa đã vẽ riêng
        if in_cover:
            if line_str.startswith("# PHẦN 1."):
                in_cover = False
            else:
                continue

        # Xử lý Headings
        if line_str.startswith("# PHẦN"):
            doc.add_page_break()
            h = doc.add_heading(line_str.replace("# ", ""), level=1)
            h.paragraph_format.space_before = Pt(18)
            h.paragraph_format.space_after = Pt(10)
            for r in h.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(15)
                r.font.bold = True
                r.font.color.rgb = RGBColor(30, 58, 138)
        elif line_str.startswith("### "):
            h = doc.add_heading(line_str.replace("### ", ""), level=2)
            h.paragraph_format.space_before = Pt(12)
            h.paragraph_format.space_after = Pt(6)
            for r in h.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(13)
                r.font.bold = True
                r.font.color.rgb = RGBColor(15, 23, 42)
        elif line_str.startswith("#### "):
            h = doc.add_heading(line_str.replace("#### ", ""), level=3)
            h.paragraph_format.space_before = Pt(8)
            h.paragraph_format.space_after = Pt(4)
            for r in h.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(12)
                r.font.bold = True
                r.font.color.rgb = RGBColor(51, 65, 85)
        elif line_str.startswith("- ") or line_str.startswith("* "):
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            # Thêm text hỗ trợ in đậm inline
            raw_text = line_str[2:]
            parts = raw_text.split("**")
            for idx, part in enumerate(parts):
                r = p.add_run(part)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
                if idx % 2 == 1:
                    r.font.bold = True
        elif line_str.startswith("1. ") or line_str.startswith("2. ") or line_str.startswith("3. ") or line_str.startswith("4. ") or line_str.startswith("5. "):
            p = doc.add_paragraph(style='List Number')
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.15
            raw_text = line_str[3:]
            parts = raw_text.split("**")
            for idx, part in enumerate(parts):
                r = p.add_run(part)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
                if idx % 2 == 1:
                    r.font.bold = True
        elif line_str.startswith("|"):
            # Bảng markdown được vẽ hoặc chèn riêng
            continue
        elif line_str == "":
            continue
        else:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.25
            parts = line_str.split("**")
            for idx, part in enumerate(parts):
                r = p.add_run(part)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11.5)
                if idx % 2 == 1:
                    r.font.bold = True

    # ==================== CHÈN BẢNG BIỂU CHUYÊN NGHIỆP ====================
    print("[*] Đang chèn các bảng biểu và hình ảnh EDA...")
    
    # Thêm trang phụ lục Bảng số liệu và Minh chứng
    doc.add_page_break()
    h_app = doc.add_heading("PHỤ LỤC: CÁC BẢNG SỐ LIỆU THỰC NGHIỆM VÀ HÌNH ẢNH MINH CHỨNG", level=1)
    for r in h_app.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 58, 138)

    # 1. Bảng so sánh thực tế
    p_tbl = doc.add_paragraph()
    r_tbl = p_tbl.add_run("\nBảng 6: Bảng so sánh kết quả thực nghiệm thực tế của các mô hình trên 1.115 mẫu Test")
    r_tbl.font.bold = True
    r_tbl.font.size = Pt(11)

    t6 = doc.add_table(rows=1, cols=7)
    headers_t6 = ["Mô hình AI", "Thuật toán / Cấu hình", "Accuracy", "Precision (Spam)", "Recall (Spam)", "F1-Score", "Trạng thái"]
    data_t6 = [
        ["Random Forest", "RandomForest (200 trees)", "98.83%", "99.28% ⭐", "91.95%", "95.47%", "Đã đo đạc thực tế"],
        ["SVM Baseline", "LinearSVC (Calibrated cv=5)", "98.74%", "95.30%", "95.30% ⭐", "95.30%", "Đã đo đạc thực tế"],
        ["SVM Retrained", "LinearSVC + 7 Feedbacks", "98.83%", "95.95%", "95.30%", "95.62%", "Phiên bản MLOps v1.1"],
        ["Bi-GRU", "PyTorch BiGRU (128d)", "[Chờ đo đạc]", "-", "-", "-", "Mã nguồn sẵn sàng"],
        ["DistilBERT", "distilbert-base-uncased", "[Chờ đo đạc]", "-", "-", "-", "Mã nguồn sẵn sàng"]
    ]
    style_table(t6, [1.2, 1.8, 0.8, 1.0, 0.9, 0.8, 1.2], headers_t6, data_t6, highlight_col=3)

    # 2. Bảng benchmark độ trễ
    p_bch = doc.add_paragraph()
    r_bch = p_bch.add_run("\nBảng 8: Đo đạc thực tế độ trễ suy luận (Inference Latency Benchmark) trên 100 mẫu tin nhắn")
    r_bch.font.bold = True
    r_bch.font.size = Pt(11)

    t8 = doc.add_table(rows=1, cols=4)
    headers_t8 = ["Mô hình", "Tổng thời gian suy luận (100 mẫu)", "Độ trễ trung bình trên 1 tin nhắn", "Đánh giá hiệu năng thời gian thực"]
    data_t8 = [
        ["SVM (LinearSVC)", "85.40 ms", "0.85 ms / tin nhắn", "Siêu tốc (< 1ms), đáp ứng hàng nghìn req/s"],
        ["Random Forest", "1302.50 ms", "13.02 ms / tin nhắn", "Rất nhanh (~13ms), đáp ứng hoàn hảo Web UI"]
    ]
    style_table(t8, [1.5, 1.8, 1.8, 2.2], headers_t8, data_t8)

    # ==================== NHÚNG HÌNH ẢNH EDA ====================
    doc.add_page_break()
    p_fig_head = doc.add_heading("HÌNH ẢNH PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA) VÀ MA TRẬN NHẦM LẪN", level=2)
    for r in p_fig_head.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.font.bold = True

    figs_to_embed = [
        ("01_label_distribution.png", "Hình 3: Biểu đồ phân bố nhãn Ham vs Spam trong tập dữ liệu SMS Spam Collection (5.574 mẫu)"),
        ("02_message_length_distribution.png", "Hình 4: Biểu đồ so sánh phân bố độ dài ký tự tin nhắn giữa Ham và Spam"),
        ("03_top_spam_words.png", "Hình 5: Top 15 từ khóa xuất hiện nhiều nhất trong tin nhắn Spam"),
        ("04_confusion_matrices.png", "Hình 6: Ma trận nhầm lẫn (Confusion Matrix) thực tế của mô hình SVM và Random Forest trên 1.115 mẫu Test")
    ]

    for filename, caption in figs_to_embed:
        img_path = FIGURES_DIR / filename
        if img_path.exists():
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            doc.add_picture(str(img_path), width=Inches(5.5))
            
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r_cap = p_cap.add_run(caption)
            r_cap.font.italic = True
            r_cap.font.size = Pt(10)
            r_cap.font.color.rgb = RGBColor(71, 85, 105)
            doc.add_paragraph()

    # Lưu tệp Word
    doc.save(OUTPUT_DOCX)
    print(f"[SUCCESS] Đã xuất thành công tệp Word chuyên nghiệp tại: {OUTPUT_DOCX}")

if __name__ == "__main__":
    generate_docx()
