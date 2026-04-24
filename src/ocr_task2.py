from rapidocr import RapidOCR
import fitz
import os
import sys

# 强制解决 PyCharm 刷新问题
sys.stdout.reconfigure(encoding='utf-8')
sys.stdout = open(sys.stdout.fileno(), 'w', encoding='utf-8', buffering=1)

# 初始化 OCR
ocr = RapidOCR()

def pdf2md(pdf_path, md_path):
    try:
        filename = os.path.basename(pdf_path)
        print("\n======================================")
        print(f"Start: {filename}")

        doc = fitz.open(pdf_path)
        all_text = []
        total_pages = doc.page_count

        for page_num in range(total_pages):
            page = doc[page_num]
            current = page_num + 1

            # 进度条
            percent = current / total_pages
            bar = "=" * int(20 * percent) + " " * int(20 * (1 - percent))
            progress = f"Processing: {current}/{total_pages} [{bar}] {percent:.0%}"

            # 单行动态刷新（核心）
            print("\r" + progress.ljust(100), end="", flush=True)

            # 处理页面
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            img_bytes = pix.tobytes("png")
            result = ocr(img_bytes)

            page_text = ""
            try:
                if hasattr(result, 'txts'):
                    if result.txts:
                        page_text = "\n".join(result.txts)
                else:
                    if isinstance(result, list) and len(result) > 0:
                        valid_text = [item[1] for item in result if len(item) > 1]
                        page_text = "\n".join(valid_text)
            except:
                page_text = ""

            all_text.append(f"# Page {current}\n{page_text}\n\n")

        # 保存 MD
        with open(md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(all_text))

        doc.close()

        # 删除原文件
        if os.path.exists(pdf_path):
            os.remove(pdf_path)

        # 完成
        print("\r" + " " * 120, end="\r")
        print(f"Success: {filename} (original file deleted)")
        print("======================================\n")

    except Exception as e:
        print("\r" + " " * 120, end="\r")
        print(f"Failed: {str(e)} (file not deleted)")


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

    print("\nAll done!")