from pathlib import Path
from src.chunking import FixedSizeChunker, RecursiveChunker

def compare_on_document(file_path):
    # 1. Load tài liệu
    path = Path(file_path)
    if not path.exists():
        print(f"Không tìm thấy file {file_path}")
        return
    
    text = path.read_text(encoding="utf-8")
    print(f"--- Đang so sánh trên file: {path.name} ({len(text)} ký tự) ---\n")

    # 2. Khởi tạo 2 chiến lược
    # FixedSize: Cắt cứng 500 ký tự
    fixed_chunker = FixedSizeChunker(chunk_size=500, overlap=50)
    # Recursive: Chia thông minh theo dấu câu (\n\n, \n, . )
    recursive_chunker = RecursiveChunker(chunk_size=500)

    # 3. Thực hiện chia nhỏ
    fixed_chunks = fixed_chunker.chunk(text)
    recursive_chunks = recursive_chunker.chunk(text)

    # 4. Hiển thị thống kê
    print(f"📊 THỐNG KÊ:")
    print(f"  - FixedSizeChunker:   {len(fixed_chunks)} đoạn")
    print(f"  - RecursiveChunker:   {len(recursive_chunks)} đoạn")
    print("-" * 50)

    # 5. So sánh nội dung đoạn đầu tiên
    print(f"📝 SO SÁNH NỘI DUNG (Đoạn 3):")
    
    print("\n[CHIẾN LƯỢC FIXED SIZE] - Dễ bị cắt ngang câu:")
    if len(fixed_chunks) > 2:
        print(f"--- Chunk 3 ---\n{fixed_chunks[2]}")
    
    print("\n" + "="*30)
    
    print("\n[CHIẾN LƯỢC RECURSIVE] - Giữ trọn vẹn ngữ cảnh hơn:")
    if len(recursive_chunks) > 2:
        print(f"--- Chunk 3 ---\n{recursive_chunks[2]}")
    
    print("\n" + "="*50)
    print("💡 Lời khuyên: Bạn hãy nhìn xem tiêu đề hoặc các đoạn liệt kê có bị cắt đôi không.")
    print("Thông thường Recursive sẽ giữ được tiêu đề chương và các ý liệt kê đi liền với nhau tốt hơn.")

if __name__ == "__main__":
    compare_on_document("data/Tomtat.md")
