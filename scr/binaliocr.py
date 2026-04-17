from rapidocr import RapidOCR
import fitz
import os

# 初始化 OCR
ocr = RapidOCR()


def pdf2md(pdf_path, md_path):
    try:
        print(f"✅ 开始处理：{pdf_path}")

        doc = fitz.open(pdf_path)
        all_text = []

        for page_num, page in enumerate(doc, 1):
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            img_bytes = pix.tobytes("png")
            result = ocr(img_bytes)

            if result.txts:
                page_text = "\n".join(result.txts)
            else:
                page_text = ""

            all_text.append(f"# 第 {page_num} 页\n{page_text}\n")

        # 写入 MD
        with open(md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(all_text))

        print(f"✅ 已生成：{md_path}\n")

    except Exception as e:
        print(f"❌ 处理失败：{str(e)}\n")


# ======================
# 【你只需要改这一行】
# ======================
if __name__ == "__main__":
    # 👇 改成你放 PDF 的文件夹路径
    pdf_folder = r"C:\Users\huan.zheng\test\final\contract\asset"

    # 自动创建 output 文件夹
    output_folder = os.path.join(pdf_folder, "output")
    os.makedirs(output_folder, exist_ok=True)

    # 遍历所有 PDF
    for filename in os.listdir(pdf_folder):
        if filename.lower().endswith(".pdf"):
            pdf_path = os.path.join(pdf_folder, filename)
            md_name = os.path.splitext(filename)[0] + ".md"
            md_path = os.path.join(output_folder, md_name)

            # 执行转换
            pdf2md(pdf_path, md_path)

    print("🎉 全部处理完成！去 output 文件夹看结果！")