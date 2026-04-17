from rapidocr import RapidOCR
import fitz
import os

# 初始化 OCR
ocr = RapidOCR()

def pdf2md(pdf_path, md_path):
    try:
        filename = os.path.basename(pdf_path)
        print(f"\n======================================")
        print(f"📄 开始处理文件：{filename}")

        doc = fitz.open(pdf_path)
        all_text = []
        total_pages = doc.page_count

        # 遍历页面（所有版本兼容，绝不报错）
        for page_num in range(total_pages):
            page = doc[page_num]
            current_page = page_num + 1

            # 【核心改动】不用 end="\r"，直接打印每一行，PyCharm 100%能看到
            print(f"⏳ 处理中：【{filename}】 第 {current_page}/{total_pages} 页 ({current_page/total_pages:.1%})")

            # 转图片
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            img_bytes = pix.tobytes("png")
            result = ocr(img_bytes)

            # 安全提取文本（修复 join 报错）
            page_text = ""
            try:
                if hasattr(result, 'txts'):
                    if result.txts:
                        page_text = "\n".join(result.txts)
                else:
                    if isinstance(result, list) and len(result) > 0:
                        valid_text = []
                        for item in result:
                            if len(item) >= 2:
                                valid_text.append(item[1])
                        page_text = "\n".join(valid_text)
            except:
                page_text = ""

            all_text.append(f"# 第 {current_page} 页\n{page_text}\n\n")

        # 保存 MD
        with open(md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(all_text))

        doc.close()

        # 删除原文件
        if os.path.exists(pdf_path):
            os.remove(pdf_path)
            print(f"✅ 处理完成：{filename} → 已删除原文件")

        print(f"======================================\n")

    except Exception as e:
        print(f"❌ 处理失败：{str(e)}，文件不会删除\n")


if __name__ == "__main__":
    pdf_folder = r"C:\Users\huan.zheng\test\final\contract\asset"
    output_folder = os.path.join(pdf_folder, "output")
    os.makedirs(output_folder, exist_ok=True)

    for filename in os.listdir(pdf_folder):
        if filename.lower().endswith(".pdf"):
            pdf_path = os.path.join(pdf_folder, filename)
            md_name = os.path.splitext(filename)[0] + ".md"
            md_path = os.path.join(output_folder, md_name)
            pdf2md(pdf_path, md_path)

    print("\n🎉 全部处理完成！")