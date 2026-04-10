import fitz # PyMuPDF
import pathlib
import sys

def convert_pdf_to_md(pdf_path, output_name=None):
    # Kiểm tra file tồn tại
    if not pathlib.Path(pdf_path).exists():
        print(f"Lỗi: Không tìm thấy file {pdf_path}")
        return

    print(f"Đang chuyển đổi {pdf_path} (Sử dụng phương thức chuẩn)...")
    
    try:
        # Mở document bằng PyMuPDF
        doc = fitz.open(pdf_path)
        full_text = ""
        
        for page in doc:
            # Lấy text theo từng trang
            full_text += f"\n<!-- Page {page.number + 1} -->\n"
            full_text += page.get_text("text") # Lấy text trơn
            
        # Đặt tên file đầu ra
        if output_name is None:
            output_name = pathlib.Path(pdf_path).stem + ".md"
        
        output_path = pathlib.Path("data") / output_name
        
        # Lưu file
        output_path.write_text(full_text, encoding="utf-8")
        print(f"✅ Hoàn thành! File đã được lưu tại: {output_path}")
        
    except Exception as e:
        print(f"❌ Có lỗi xảy ra: {str(e)}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        convert_pdf_to_md(sys.argv[1])
    else:
        print("Sử dụng: python convert.py <đường_dẫn_file_pdf>")
