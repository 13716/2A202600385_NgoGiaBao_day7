from src.chunking import compute_similarity
from src.embeddings import LocalEmbedder
# Danh sách các cặp câu để test (Bạn có thể thay đổi câu theo ý mình)
embedder = LocalEmbedder()
test_pairs = [
    ("Học máy là một nhánh của trí tuệ nhân tạo.", "AI bao gồm cả lĩnh vực học máy."),
    ("Tôi thích ăn phở bò.", "Món bún chả này rất ngon."),
    ("Hôm nay trời đổ mưa to.", "Thời tiết hôm nay có mưa lớn."),
    ("Quy trình hiệu chỉnh camera pinhole.", "calibration là gì "),
    ("Phần mềm này rất dễ sử dụng.", "Giao diện ứng dụng này thân thiện với người dùng.")
]

print(f"{'Cặp':<5} | {'Dự đoán':<10} | {'Điểm thực tế':<12}")
print("-" * 35)

for i, (a, b) in enumerate(test_pairs, 1):
    sim = compute_similarity(embedder(a), embedder(b))
    # Bạn hãy tự điền dự đoán của mình vào Báo cáo dựa trên kết quả này
    print(f"#{i:<4} | {'High/Low?':<10} | {sim:.4f}")
