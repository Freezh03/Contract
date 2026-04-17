from rapidocr import RapidOCR
import fitz

# 初始化新版 OCR
ocr = RapidOCR()


def pdf2text(pdf_path, output_txt="识别结果.txt"):
    doc = fitz.open(pdf_path)
    all_text = []

    print(f"✅ PDF 总页数：{len(doc)}")

    for page_num, page in enumerate(doc, 1):
        print(f"🔄 正在识别第 {page_num} 页...")

        # PDF 页转图片（保持高清）
        pix = page.get_pixmap()
        img_bytes = pix.tobytes("png")

        # 执行识别
        result = ocr(img_bytes)

        # ======================================
        # 🔥 关键修复：处理识别结果为空/None的情况
        # ======================================
        # 确保 txts 是一个可迭代对象（列表）
        if result.txts is not None:
            page_text = "\n".join(result.txts)
        else:
            page_text = ""  # 识别为空时，文本置为空字符串

        all_text.append(f"=== 第 {page_num} 页 ===\n{page_text}\n")

    # 保存为 UTF-8 编码的 TXT
    with open(output_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(all_text))

    print(f"\n🎉 识别完成！结果已保存到：{output_txt}")
    return "\n".join(all_text)


# ======================
# 在这里改你的 PDF 路径
# ======================
if __name__ == "__main__":
    pdf_file = r"/asset/10260130SHFC子站接入甘肃生产运营中心主站服务项目.pdf"  # 改成你的PDF文件名/路径
    text = pdf2text(pdf_file)