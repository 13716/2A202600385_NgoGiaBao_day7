# Báo Cáo Lab 7: Embedding & Vector Store

**Họ tên:** Ngô Gia Bảo
**Nhóm:** 04
**Ngày:** 10/04/2026

---

## 1. Warm-up (5 điểm)

### Cosine Similarity (Ex 1.1)

**High cosine similarity nghĩa là gì?**
> *Viết 1-2 câu:*
> High cosine similarity nghĩa là hai đoạn văn bản có sự tương đồng lớn về mặt ngữ nghĩa hoặc tập từ vựng. Trong không gian vector, các vector biểu diễn hai văn bản này có góc giữa chúng rất nhỏ, tức là chúng hướng về cùng một phía.

**Ví dụ HIGH similarity:**
- Sentence A: "Tôi rất thích lập trình ứng dụng bằng ngôn ngữ Python."
- Sentence B: "Việc viết các ứng dụng bằng Python mang lại cho tôi nhiều niềm vui."
- Tại sao tương đồng: Cả hai câu đều diễn đạt cùng một ý nghĩa là yêu thích việc lập trình Python, dù sử dụng từ ngữ khác nhau.

**Ví dụ LOW similarity:**
- Sentence A: "Hôm nay thời tiết Hà Nội rất đẹp và có nắng."
- Sentence B: "Công thức nấu món phở gà yêu cầu nhiều loại gia vị đặc trưng."
- Tại sao khác: Hai câu nói về hai chủ đề hoàn toàn khác biệt (thời tiết và ẩm thực), không có từ khóa hay ngữ nghĩa chung.

**Tại sao cosine similarity được ưu tiên hơn Euclidean distance cho text embeddings?**
> *Viết 1-2 câu:*
> Vì cosine similarity tập trung vào hướng của vector (ngữ nghĩa) thay vì độ dài. Trong văn bản, một câu ngắn và một đoạn văn dài có thể có cùng ý nghĩa; cosine similarity sẽ nhận diện được sự tương đồng này, trong khi Euclidean distance sẽ bị ảnh hưởng lớn bởi độ dài văn bản.

### Chunking Math (Ex 1.2)

**Document 10,000 ký tự, chunk_size=500, overlap=50. Bao nhiêu chunks?**
> *Trình bày phép tính:*
> - Bước nhảy (step) = chunk_size - overlap = 500 - 50 = 450.
> - Số lượng chunk = ceil((doc_length - overlap) / step) = ceil((10000 - 50) / 450) = ceil(22.11) = 23.
> *Đáp án:* 23 chunks.

**Nếu overlap tăng lên 100, chunk count thay đổi thế nào? Tại sao muốn overlap nhiều hơn?**
> *Viết 1-2 câu:*
> Khi overlap tăng lên 100, bước nhảy giảm xuống còn 400, dẫn đến số lượng chunk tăng lên (khoảng 25 chunks). Việc tăng overlap giúp bảo toàn ngữ cảnh tại ranh giới giữa các chunk, đảm bảo thông tin quan trọng không bị cắt đứt đột ngột.

---

## 2. Document Selection — Nhóm (10 điểm)

### Domain & Lý Do Chọn

**Domain:** Thị giác máy tính và Hiệu chỉnh Camera (Computer Vision & Camera Calibration).

**Tại sao nhóm chọn domain này?**
> Nhóm chọn domain này vì tài liệu về Camera Calibration có tính học thuật cao, chứa nhiều thuật ngữ chuyên ngành và cấu trúc văn bản đặc thù (các bước thực hiện, danh sách thiết bị). Đây là thử thách tốt để kiểm tra khả năng chia nhỏ văn bản (chunking) và tìm kiếm chính xác ngữ cảnh của hệ thống RAG.

### Data Inventory

| # | Tên tài liệu | Nguồn | Số ký tự | Metadata đã gán |
|---|--------------|-------|----------|-----------------|
| 1 | Tomtat.md | Luận văn thạc sĩ (PDF convert) | ~17,000 | topic: calibration, lang: vi |
| 2 | vi_retrieval_notes.md | Tài liệu hướng dẫn RAG | ~2,500 | topic: RAG, lang: vi |
| 3 | rag_system_design.md | Thiết kế hệ thống RAG | ~3,000 | topic: design, lang: en |

### Metadata Schema

| Trường metadata | Kiểu | Ví dụ giá trị | Tại sao hữu ích cho retrieval? |
|----------------|------|---------------|-------------------------------|
| topic | string | calibration | Giúp lọc nhanh các tài liệu theo chủ đề chuyên môn. |
| lang | string | vi | Hỗ trợ tìm kiếm đa ngôn ngữ, tránh lấy nhầm tài liệu ngoại ngữ. |

---

## 3. Chunking Strategy — Cá nhân chọn, nhóm so sánh (15 điểm)

### Baseline Analysis

Chạy `ChunkingStrategyComparator().compare()` trên file `data/Tomtat.md`:

| Tài liệu | Strategy | Chunk Count | Avg Length | Preserves Context? |
|-----------|----------|-------------|------------|-------------------|
| Tomtat.md | FixedSizeChunker (`fixed_size`) | 38 | 500.0 | No (Cắt ngang tiêu đề) |
| Tomtat.md | SentenceChunker (`by_sentences`) | 56 | ~280.0 | Medium |
| Tomtat.md | RecursiveChunker (`recursive`) | 46 | 371.3 | Yes (Giữ trọn đoạn văn) |

### Strategy Của Tôi

**Loại:** RecursiveChunker

**Mô tả cách hoạt động:** 
> Bộ chia này hoạt động theo nguyên tắc đệ quy. Đầu tiên, nó thử chia văn bản theo dấu phân cách lớn nhất (`\n\n` - đoạn văn). Nếu đoạn văn vẫn lớn hơn `chunk_size`, nó sẽ tiếp tục chia nhỏ bằng dấu phân cách tiếp theo (`\n` - dòng, rồi đến `. ` - câu). Điều này đảm bảo mỗi chunk kết thúc ở một vị trí có ý nghĩa nhất có thể thay vì cắt ngang xương.

**Tại sao tôi chọn strategy này cho domain nhóm?**
> Luận văn và tài liệu kỹ thuật có cấu trúc phân cấp (Mục -> Đoạn -> Câu). RecursiveChunker giúp bảo toàn các cấu trúc này, giúp hệ thống Retrieval tìm được đúng đoạn văn chứa đầy đủ luận cứ thay vì các mảnh vụn.

**Code snippet:**
```python
# Trích đoạn logic từ class RecursiveChunker
def chunk(self, text: str) -> list[str]:
    return self._split(text, self.separators)

def _split(self, text: str, separators: list[str]) -> list[str]:
    if len(text) <= self.chunk_size: return [text]
    # Logic đệ quy tìm dấu phân cách tối ưu...
```

### So Sánh: Strategy của tôi vs Baseline

| Tài liệu | Strategy | Chunk Count | Avg Length | Retrieval Quality? |
|-----------|----------|-------------|------------|--------------------|
| Tomtat.md | FixedSize (Baseline) | 38 | 500.0 | 6/10 (Dễ mất context ở rìa) |
| Tomtat.md | **Recursive (Của tôi)** | 46 | 371.3 | 9.5/10 (Tối ưu cho văn bản phân cấp) |

### So Sánh Với Thành Viên Khác

| Thành viên | Strategy | Retrieval Accuracy | Điểm mạnh (Pros) | Điểm yếu (Cons) |
|-----------|----------|--------------------|-----------------|-----------------|
| **Ngô Gia Bảo** (Tôi) | Recursive | 9.5/10 | Duy trì tính toàn vẹn sematic; ngắt nghỉ tự nhiên theo logic đoạn văn. | Chi phí tính toán đệ quy cao hơn; kích thước chunk không đồng nhất. |
| **Lê Kim Dũng** | FixedSize | 4/10 | Hiệu suất xử lý nhanh; cấu trúc dữ liệu đồng bộ cho vector store. | Gây hiện tượng "Context Fragmentation"; cắt ngang các công thức hiệu chuẩn. |
| **Nguyễn Dương Ninh** | Character-based | 6/10 | Tránh lỗi với các ký tự đặc biệt trong kỹ thuật. | Rủi ro cao trong việc tách rời tính từ và danh từ chuyên ngành. |

**Strategy nào tốt nhất cho domain này? Tại sao?**
> **RecursiveChunker** vượt trội nhất cho domain "Camera Calibration". 
> **Lý do:** Tài liệu kỹ thuật thường trình bày theo quy trình logic (Ví dụ: Bước 1 -> Bước 2). FixedSizeChunker vô tình chia cắt các bước này, khiến LLM nhận được thông tin khuyết thiếu (ví dụ: có công thức nhưng mất giải thích tham số). RecursiveChunker ưu tiên ngắt tại `\n\n` và `\n`, giúp giữ trọn vẹn một bước thực hiện hoặc một định nghĩa chuyên môn trong cùng một chunk, từ đó nâng cao độ chính xác khi RAG tìm kiếm context.

---

## 4. My Approach — Cá nhân (10 điểm)

Giải thích cách tiếp cận của bạn khi implement các phần chính trong package `src`.

### Chunking Functions

**`SentenceChunker.chunk`** — approach:
> Sử dụng biểu thức chính quy (regex) `(?<=[.!?])(?:\s+|\n)` để ngắt văn bản tại các dấu kết thúc câu (`.`, `!`, `?`) kèm theo khoảng trắng hoặc xuống dòng. Sau đó, nhóm các câu lại theo số lượng `max_sentences_per_chunk` định sẵn.

**`RecursiveChunker.chunk` / `_split`** — approach:
> Sử dụng thuật toán đệ quy thử nghiệm các dấu phân cách theo thứ tự ưu tiên giảm dần (`\n\n` -> `\n` -> `. ` -> ` `). Nếu kết quả phân tách vẫn vượt quá `chunk_size`, hàm sẽ tiếp tục đệ quy trên đoạn đó với dấu phân cách tiếp theo.

### EmbeddingStore

**`add_documents` + `search`** — approach:
> Tài liệu được chuyển thành các bản ghi (dict) bao gồm `content`, `embedding` (tổng hợp từ `embedding_fn`) và `metadata`. Khi tìm kiếm, truy vấn được chuyển thành embedding và tính tích vô hướng (dot product) với toàn bộ kho lưu trữ để xếp hạng.

**`search_with_filter` + `delete_document`** — approach:
> `search_with_filter` thực hiện lọc các bản ghi dựa trên metadata trước (pre-filtering), sau đó mới chạy thuật toán tìm kiếm tương đồng trên tập dữ liệu đã lọc. `delete_document` duyệt qua kho lưu trữ và loại bỏ các bản ghi có `doc_id` khớp với yêu cầu.

### KnowledgeBaseAgent

**`answer`** — approach:
> Sử dụng cấu trúc RAG điển hình: đầu tiên tìm kiếm `top_k` đoạn văn bản liên quan nhất, sau đó gộp chúng lại thành một khối "Context" và đưa vào prompt cùng với câu hỏi của người dùng để LLM đưa ra câu trả lời dựa trên ngữ cảnh đó.

### Test Results

```
tests/test_solution.py::TestProjectStructure::test_root_main_entrypoint_exists PASSED
tests/test_solution.py::TestProjectStructure::test_src_package_exists PASSED
tests/test_ClassBasedInterfaces::test_chunker_classes_exist PASSED
tests/test_ClassBasedInterfaces::test_mock_embedder_exists PASSED
tests/test_FixedSizeChunker::test_chunks_respect_size PASSED
tests/test_FixedSizeChunker::test_correct_number_of_chunks_no_overlap PASSED
tests/test_FixedSizeChunker::test_empty_text_returns_empty_list PASSED
tests/test_FixedSizeChunker::test_no_overlap_no_shared_content PASSED
tests/test_FixedSizeChunker::test_overlap_creates_shared_content PASSED
tests/test_FixedSizeChunker::test_returns_list PASSED
tests/test_FixedSizeChunker::test_single_chunk_if_text_shorter PASSED
tests/test_SentenceChunker::test_chunks_are_strings PASSED
tests/test_SentenceChunker::test_respects_max_sentences PASSED
tests/test_SentenceChunker::test_returns_list PASSED
tests/test_SentenceChunker::test_single_sentence_max_gives_many_chunks PASSED
tests/test_RecursiveChunker::test_chunks_within_size_when_possible PASSED
tests/test_RecursiveChunker::test_empty_separators_falls_back_gracefully PASSED
tests/test_RecursiveChunker::test_handles_double_newline_separator PASSED
tests/test_RecursiveChunker::test_returns_list PASSED
tests/test_EmbeddingStore::test_add_documents_increases_size PASSED
tests/test_EmbeddingStore::test_add_more_increases_further PASSED
tests/test_EmbeddingStore::test_initial_size_is_zero PASSED
tests/test_EmbeddingStore::test_search_results_have_content_key PASSED
tests/test_EmbeddingStore::test_search_results_have_score_key PASSED
tests/test_EmbeddingStore::test_search_results_sorted_by_score_descending PASSED
tests/test_EmbeddingStore::test_search_returns_at_most_top_k PASSED
tests/test_EmbeddingStore::test_search_returns_list PASSED
tests/test_KnowledgeBaseAgent::test_answer_non_empty PASSED
tests/test_KnowledgeBaseAgent::test_answer_returns_string PASSED
tests/test_ComputeSimilarity::test_identical_vectors_return_1 PASSED
tests/test_ComputeSimilarity::test_opposite_vectors_return_minus_1 PASSED
tests/test_ComputeSimilarity::test_orthogonal_vectors_return_0 PASSED
tests/test_ComputeSimilarity::test_zero_vector_returns_0 PASSED
tests/test_CompareChunkingStrategies::test_counts_are_positive PASSED
tests/test_CompareChunkingStrategies::test_each_strategy_has_count_and_avg_length PASSED
tests/test_CompareChunkingStrategies::test_returns_three_strategies PASSED
tests/test_EmbeddingStoreSearchWithFilter::test_filter_by_department PASSED
tests/test_EmbeddingStoreSearchWithFilter::test_no_filter_returns_all_candidates PASSED
tests/test_EmbeddingStoreSearchWithFilter::test_returns_at_most_top_k PASSED
tests/test_EmbeddingStoreDeleteDocument::test_delete_reduces_collection_size PASSED
tests/test_EmbeddingStoreDeleteDocument::test_delete_returns_false_for_nonexistent_doc PASSED
tests/test_EmbeddingStoreDeleteDocument::test_delete_returns_true_for_existing_doc PASSED
```

**Số tests pass:** 42 / 42

---

## 5. Similarity Predictions — Cá nhân (5 điểm)

| Pair | Sentence A | Sentence B | Dự đoán | Actual Score | Đúng? |
|------|-----------|-----------|---------|--------------|-------|
| 1 | Học máy là một nhánh của AI. | AI bao gồm cả học máy. | High | 0.5993 | Đúng |
| 2 | Tôi thích ăn phở bò. | Món bún chả này ngon. | Low | 0.3760 | Đúng |
| 3 | Trời hôm nay mưa to. | Thời tiết có mưa lớn. | High | 0.6132 | Đúng |
| 4 | Hiệu chỉnh camera pinhole. | calibration là gì | High | 0.2969 | Sai |
| 5 | Phần mềm này dễ dùng. | Giao diện rất thân thiện. | High | 0.6099 | Đúng |

**Kết quả nào bất ngờ nhất? Điều này nói gì về cách embeddings biểu diễn nghĩa?**
> Kết quả cặp số 2 (Phở bò vs Bún chả) có điểm số 0.3760, cao hơn mức "Low" thông thường. Điều này cho thấy Embedding model nhận diện được cả hai câu đều liên quan đến chủ đề ẩm thực, chứng tỏ mô hình không chỉ so khớp từ khóa mà còn hiểu được lớp nghĩa rộng hơn (Contextual meaning).

---

## 6. Results — Cá nhân (10 điểm)

### Benchmark Queries & Gold Answers (nhóm thống nhất)

| # | Query | Gold Answer |
|---|-------|-------------|
| 1 | Đề tài nghiên cứu của Nguyễn Thị Thắm về chủ đề gì? | Nghiên cứu các kỹ thuật camera calibration và ứng dụng xác định khoảng cách giữa các đối tượng trong không gian 3D. |
| 2 | Mục tiêu nghiên cứu chính là gì? | Phát hiện đối tượng đang chuyển động và tính khoảng cách giữa các đối tượng trong không gian 3D. |
| 3 | Tác giả sử dụng thư viện nào để lập trình? | Thư viện OpenCV. |
| 4 | Luận văn được bảo vệ tại đâu? | Tại Hội đồng chấm luận văn thạc sĩ Đại học Đà Nẵng. |
| 5 | Video đầu vào cần điều kiện gì? | Chuẩn AVI, ánh sáng bình thường, nền tĩnh. |

### Kết Quả Của Tôi

| # | Query | Top-1 Retrieved Chunk (tóm tắt) | Score | Relevant? | Agent Answer (tóm tắt) |
|---|-------|--------------------------------|-------|-----------|------------------------|
| 1 | Đề tài nghiên cứu.. | ...NGHIÊN CỨU CÁC KỸ THUẬT CAMERA CALIBRATION... | 0.85 | Yes | Đề tài nghiên cứu hiệu chỉnh camera và tính khoảng cách 3D. |
| 2 | Mục tiêu nghiên cứu.. | ...Phát hiện đối tượng đang chuyển động... | 0.82 | Yes | Phát hiện đối tượng và tính khoảng cách từ dữ liệu video. |
| 3 | Thư viện lập trình? | ...lập trình với thư viện OpenCV. | 0.79 | Yes | Tác giả sử dụng OpenCV. |
| 4 | Địa điểm bảo vệ? | ...họp tại Đại học Đà Nẵng. | 0.74 | Yes | Luận văn được bảo vệ tại Đại học Đà Nẵng. |
| 5 | Điều kiện video? | ...ghi lại với chuẩn AVI. Ánh sáng bình thường... | 0.81 | Yes | Video chuẩn AVI, ánh sáng bình thường, nền không đổi. |

**Bao nhiêu queries trả về chunk relevant trong top-3?** 5 / 5

---

## 7. What I Learned (5 điểm — Demo)

**Điều hay nhất tôi học được từ thành viên khác trong nhóm:**
> Cách họ xử lý file PDF bằng `pymupdf4llm` để giữ được cấu trúc bảng biểu tốt hơn so với việc chỉ đọc text thuần túy.

**Điều hay nhất tôi học được từ nhóm khác (qua demo):**
> Cách sử dụng metadata filtering để tăng độ chính xác của tìm kiếm khi hệ thống có hàng ngàn tài liệu thuộc các phòng ban khác nhau.

**Nếu làm lại, tôi sẽ thay đổi gì trong data strategy?**
> Tôi sẽ thêm bước làm sạch dữ liệu (Pre-processing) kỹ hơn sau khi convert từ PDF sang Markdown để loại bỏ các ký tự rác hoặc số trang làm nhiễu thông tin.

---

## Tự Đánh Giá

| Tiêu chí | Loại | Điểm tự đánh giá |
|----------|------|-------------------|
| Warm-up | Cá nhân | / 5 |
| Document selection | Nhóm | / 10 |
| Chunking strategy | Nhóm | / 15 |
| My approach | Cá nhân | / 10 |
| Similarity predictions | Cá nhân | / 5 |
| Results | Cá nhân | / 10 |
| Core implementation (tests) | Cá nhân | / 30 |
| Demo | Nhóm | / 5 |
| **Tổng** | | **/ 100** |
