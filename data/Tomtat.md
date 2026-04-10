
<!-- Page 1 -->
1 
BỘ GIÁO DỤC VÀ ĐÀO TẠO 
ĐẠI HỌC ĐÀ NẴNG 
---  --- 
 
NGUYỄN THỊ THẮM 
 
 
 
 NGHIÊN CỨU CÁC KỸ THUẬT CAMERA 
CALIBRATION VÀ ỨNG DỤNG XÁC ĐỊNH 
KHOẢNG CÁCH GIỮA CÁC ĐỐI TƯỢNG 
TRONG KHÔNG GIAN 3D 
 
 
Chuyên ngành: Khoa học máy tính 
Mã số: 
60.48.01 
 
 
TÓM TẮT LUẬN VĂN THẠC SĨ KỸ THUẬT 
 
 
 
Đà Nẵng - Năm 2012 
 

<!-- Page 2 -->
2 
Công trình được hoàn thành tại 
ĐẠI HỌC ĐÀ NẴNG 
 
 
Người hướng dẫn khoa học:  TS. Huỳnh Hữu Hưng 
 
Phản biện 1: PGS. TSKH. Trần Quốc Chiến 
 
 
 
 
 
Phản biện 2: TS. Nguyễn Mậu Hân 
 
 
 
 
Luận văn sẽ được bảo vệ trước Hội đồng chấm luận văn tốt 
nghiệp thạc sĩ ngành Khoa học máy tính họp tại Đại học Đà Nẵng 
vào ngày 15 tháng 12 năm 2012. 
 
 
 
Có thể tìm hiểu luận văn tại: 
- Trung tâm Thông tin - Học liệu, Đại học Đà Nẵng. 
- Trung tâm Học liệu, Đại học Bách Khoa, Đại học Đà Nẵng. 

<!-- Page 3 -->
3 
MỞ ĐẦU 
1. Tính cấp thiết củađề tài 
Các hệ thống sử dụng camera với mục đích giám sát, nhận 
dạng, an ninh, điều khiển... ngày càng phổ biến và được sử dụng 
rộng rãi. 
Vấn đề xác định đúng khoảng cách giữa các đối tượng trong === Manual File Test ===
Accepted file types: .md, .txt
Input file list:
  - data/python_intro.txt
  - data/vector_store_notes.md
  - data/rag_system_design.md
  - data/customer_support_playbook.txt
  - data/chunking_experiment_report.md
  - data/vi_retrieval_notes.md
  - data/Tomtat.md

Loaded 7 documents
  - python_intro: data\python_intro.txt
  - vector_store_notes: data\vector_store_notes.md
  - rag_system_design: data\rag_system_design.md
  - customer_support_playbook: data\customer_support_playbook.txt
  - chunking_experiment_report: data\chunking_experiment_report.md
  - vi_retrieval_notes: data\vi_retrieval_notes.md
  - Tomtat: data\Tomtat.md
Disabling PyTorch because PyTorch >= 2.4 is required but found 2.2.2
PyTorch was not found. Models won't be available and only tokenizers, configuration and file/data utilities can be used.

Embedding backend: mock embeddings fallback

Stored 7 documents in EmbeddingStore

=== EmbeddingStore Search Test ===
Query: Summarize the key information from the loaded files.
1. score=0.195 source=data\customer_support_playbook.txt
Customer Support Playbook for the AI Knowledge Assistant

The support team uses the knowledge assistant to answer repetitive questions about account setup, billing errors, password recovery, and service limitations. To make retrieval useful, the indexed documents should contain clear issue descriptions, step-by-step resolutions, escalation criteria, and references to the owning team.

When writing support content, authors should avoid vague statements such as "check the settings" or "contact engineering if needed." Instead, each article should specify the exact page, button, or log source that an agent should inspect. Specific language makes chunks more useful because the retriever can match concrete troubleshooting terms found in the user's question.

Metadata should distinguish between customer-facing articles, internal support-only notes, and engineering-only incident documents. If these sources are mixed together without filtering, the assistant may surface internal-only procedures to the wrong audience or retrieve engineering details when the user only needs a short customer-safe explanation.

A high-quality support assistant should also recognize when retrieval is insufficient. For example, if no document explains a newly introduced billing issue, the system should recommend escalation instead of improvising a risky answer. In practice, honest uncertainty is better than a polished but incorrect response.

To maintain reliability, the support operations team should review failed queries every week. Those reviews often reveal missing documents, poor chunk boundaries, or stale articles that still rank highly because their language overlaps with common queries.

2. score=0.034 source=data\chunking_experiment_report.md
# Chunking Experiment Report

## Purpose

This report summarizes a small experiment comparing fixed-size chunking, sentence-based chunking, and recursive chunking on internal documentation. The objective was to understand how chunk boundaries affect retrieval quality, context preservation, and the usefulness of returned passages.

## Fixed-Size Chunking

Fixed-size chunking was simple to implement and produced predictable chunk counts. It worked reasonably well for long technical documents because every chunk stayed below a target size. However, some chunks split explanations in awkward places, especially when a procedure spanned multiple sentences. In those cases, search results sometimes returned a fragment that mentioned the right keyword but omitted the actual instruction.

## Sentence-Based Chunking

Sentence-based chunking improved readability because each chunk aligned with natural language boundaries. This made manual inspection easier and often produced more coherent retrieval results for short policy documents and FAQs. The downside was that chunk sizes became less consistent, and some dense sections still exceeded ideal embedding length when too many long sentences were grouped together.

## Recursive Chunking

Recursive chunking offered the best balance in the experiment. It first tried to split on larger structural boundaries such as paragraphs, then fell back to smaller separators only when needed. As a result, most chunks preserved context while still staying within the target size range. For the tested data, recursive chunking produced the most consistently useful passages for downstream question answering.

## Conclusion

The experiment suggests that there is no universal best strategy, but recursive chunking is a strong default for mixed technical documentation. Teams should still validate this assumption with their own queries, because retrieval quality depends on both the document style and the kinds of questions users actually ask.

3. score=0.004 source=data\vector_store_notes.md
# Vector Store Notes

A vector store is a database or storage layer designed to keep embeddings and retrieve the most similar items to a query vector. In practical AI systems, a vector store is often used to support semantic search, recommendation, clustering workflows, and retrieval-augmented generation.

## Typical Workflow

A common vector search pipeline has four stages:

1. **Chunk documents** into smaller units that preserve meaning.
2. **Embed each chunk** into a dense numerical vector.
3. **Store the vector and metadata** so records can be searched and filtered. 
4. **Embed the query** and rank stored vectors by similarity.

The quality of the retrieval system depends heavily on the quality of the chunks. If chunks are too small, they may lose context and produce incomplete matches. If chunks are too large, they may contain too many unrelated ideas and dilute semantic relevance.

## Metadata Matters

Metadata is often as important as the vector itself. Teams frequently store fields such as document source, language, author, product area, publication date, and access control level. When a user asks a question about a specific domain, metadata filters can narrow the search space and improve precision.        

For example, a support assistant might restrict retrieval to only public troubleshooting guides, while an internal analyst tool might search engineering postmortems and incident documentation. This filtering step reduces noise and can prevent the application from surfacing text from the wrong department or outdated material.

## Common Risks

Vector stores are powerful, but retrieval is not magically correct. Poor chunking, low-quality embeddings, missing metadata, and weak evaluation practices can all cause misleading results. A system may retrieve passages that are semantically adjacent but not actually useful for the user's task.

That is why teams should test retrieval quality with realistic queries, compare filtered versus unfiltered search, and inspect the actual chunks returned by the system. Good retrieval is a product of careful data preparation, not just a database choice.

4. score=-0.097 source=data\rag_system_design.md
# RAG System Design for an Internal Knowledge Assistant

## Background

A product team wants an assistant that can answer questions about onboarding, deployment workflows, service ownership, and troubleshooting steps. The company already has documentation spread across markdown handbooks, engineering runbooks, and support notes, but employees waste time searching across disconnected folders.

## Goal

Build a retrieval-augmented generation system that finds relevant internal documents before producing an answer. The assistant should reduce hallucinations by grounding its responses in retrieved text and should clearly separate retrieved context from generated synthesis.

## Proposed Architecture

The ingestion pipeline reads markdown and text files from trusted directories, chunks them into semantically coherent segments, and stores those segments with metadata. Each stored record includes the source path, document identifier, document type, and department. The retrieval layer embeds user questions, performs similarity search, and optionally applies metadata filters when the question is scoped to a specific team.

The application layer takes the top retrieved chunks and constructs a prompt that instructs the language model to answer only from the supplied evidence. If the retrieval results are weak or contradictory, the assistant should say so explicitly instead of pretending the answer is complete.

## Evaluation Plan

The team should measure retrieval quality with realistic employee questions such as "How do I deploy the billing API?" or "Who owns the checkout service?" Success is not only whether the answer sounds fluent, but whether the retrieved evidence is relevant, traceable, and up to date.

A useful test plan includes comparing chunking strategies, checking whether metadata filters improve relevance, and recording failure cases. Example failure cases might include outdated documents outranking current runbooks, small chunks losing critical caveats, or multilingual content confusing the embedding model.

## Operational Considerations

As the document set grows, the team should track re-indexing behavior, document deletion, and source freshness. The system should also log which chunks were retrieved so reviewers can inspect why a given answer was produced. That feedback loop is essential for improving both the data and the prompting strategy.

5. score=-0.135 source=data\python_intro.txt
Python is a high-level programming language widely used for automation, backend services, data analysis, scientific computing, and machine learning. Teams often choose Python because the language emphasizes readability, has a low barrier to entry for new developers, and offers mature tooling for rapid prototyping.

In production environments, Python is commonly used to build APIs, data pipelines, internal tools, and model-serving layers. Popular frameworks such as FastAPI, Django, and Flask make it practical to expose application logic over HTTP, while libraries like pandas and NumPy support data preparation and numerical workflows. This broad ecosystem allows engineering teams to move from experimentation to deployment without switching languages.

Python is also a major language in artificial intelligence. Data scientists use it to clean data, train models, run evaluation scripts, and integrate models into applications. Libraries such as scikit-learn, PyTorch, and TensorFlow provide reusable building blocks for classical machine learning and deep learning. In retrieval-augmented generation systems, Python often connects embedding models, vector stores, and application logic in a single codebase.

Despite its flexibility, Python has trade-offs. It is usually slower than low-level compiled languages for CPU-intensive workloads, and teams must pay attention to environment management, dependency pinning, and performance bottlenecks. However, for many business applications, the developer productivity benefits outweigh the runtime cost.

A common best practice is to keep Python projects structured and testable. That means separating data models from business logic, writing unit tests for key utilities, and keeping manual demos simple and reproducible. In small educational labs, deterministic mock functions are especially useful because they let students validate behavior without external API keys or paid services.       

6. score=-0.140 source=data\Tomtat.md

<!-- Page 1 -->
1
BỘ GIÁO DỤC VÀ ĐÀO TẠO
ĐẠI HỌC ĐÀ NẴNG
---  ---

NGUYỄN THỊ THẮM



 NGHIÊN CỨU CÁC KỸ THUẬT CAMERA
CALIBRATION VÀ ỨNG DỤNG XÁC ĐỊNH
KHOẢNG CÁCH GIỮA CÁC ĐỐI TƯỢNG
TRONG KHÔNG GIAN 3D


Chuyên ngành: Khoa học máy tính
Mã số:
60.48.01


TÓM TẮT LUẬN VĂN THẠC SĨ KỸ THUẬT



Đà Nẵng - Năm 2012


<!-- Page 2 -->
2
Công trình được hoàn thành tại
ĐẠI HỌC ĐÀ NẴNG


Người hướng dẫn khoa học:  TS. Huỳnh Hữu Hưng

Phản biện 1: PGS. TSKH. Trần Quốc Chiến





Phản biện 2: TS. Nguyễn Mậu Hân




Luận văn sẽ được bảo vệ trước Hội đồng chấm luận văn tốt
nghiệp thạc sĩ ngành Khoa học máy tính họp tại Đại học Đà Nẵng
vào ngày 15 tháng 12 năm 2012.



Có thể tìm hiểu luận văn tại:
- Trung tâm Thông tin - Học liệu, Đại học Đà Nẵng.
- Trung tâm Học liệu, Đại học Bách Khoa, Đại học Đà Nẵng.

<!-- Page 3 -->
3
MỞ ĐẦU
1. Tính cấp thiết củađề tài
Các hệ thống sử dụng camera với mục đích giám sát, nhận
dạng, an ninh, điều khiển... ngày càng phổ biến và được sử dụng
rộng rãi.
Vấn đề xác định đúng khoảng cách giữa các đối tượng trong
không gian 3D góp phần tăng tính chính xác trong việc phát hiện,
điều khiển các hành vi của các hệ thống đó.
Tuy nhiên, một số phương pháp tính khoảng cách giữa các đối
tượng trong không gian 3D ở các hệ thống camera bộc lộ một số hạn
chế nhất định.
Do đó, giải pháp đặt ra là: lựa chọn kỹ thuật phù hợp để tính
chính xác khoảng cách giữa các đối tượng trong không gian 3D.
Hiện nay, có nhiều kỹ thuật được áp dụng để xác định khoảng
cách giữa các đối tượng trong không gian 3D, mỗi kỹ thuật có những
thế mạnh và hạn chế riêng. Hiệu chỉnh camera (camera calibration)
là một kỹ thuật đang được triển khai sử dụng trong các hệ thống lớn
bởi nhiều tính năng ưu việt giúp đẩy nhanh tốc độ và hiệu quả của
việc xácđịnh khoảng cách giữa các đối tượng trong không gian 3D.
Đó là lý do mà tôi chọn nghiên cứu và thực hiệnđề tài
“Nghiên cứu các kỹ thuật camera calibration và ứng dụng xácđịnh
khoảng cách giữa các đối tượng trong không gian 3D” dưới sự
hướng dẫn của TS. Huỳnh Hữu Hưng.


<!-- Page 4 -->
4
2. Mục tiêu nghiên cứu
Đề tài nghiên cứu các thuật toán phát hiện đối tượng, các kỹ
thuật hiệu chỉnh camera từ đó tính khoảng cách giữa các đối tượng
chuyển động từ dữ liệu video, làm cơ sở để xây dựng chương trình
hỗ trợ với các chức năng sau:
- Phát hiện đối tượng đang chuyển động.
- Tính khoảng cách giữa các đối tượng trong không gian 3D.
Bên cạnh đó đề tài cung cấp một cái nhìn toàn diện hơn về vai
trò và khả năng ứng dụng của công nghệ xử lý ảnh vào trong thực tế
củađời sống xã hội.
3. Đối tượng và phạm vi nghiên cứu
Đối tượng nghiên cứu
Trong luận văn này, dữ liệu được xử lý là các đoạn video
được quay từ một camera tĩnh ghi lại với chuẩn AVI (Audio Video
Interleave).
Phạm vi nghiên cứu
Nghiên cứu thuật toán phát hiện đối tượng chuyển động, các
kỹ thuật hiệu chỉnh camera và ứng dụng xác định khoảng cách giữa
các đối tượng trong không gian 3D.
4. Phương pháp nghiên cứu
Phương pháp nghiên cứu lý thuyết
- Tìm hiểu cách lập trình với thư viện OpenCV.
- Tìm hiểu phương pháp phát hiện đối tượng dựa trên màu sắc.

<!-- Page 5 -->
5
- Tìm hiểu phương pháp lọc nhiễu.
- Tìm hiểu kỹ thuật hiệu chỉnh camera và ứng dụng để xác
định khoảng cách giữa các đối tượng chuyển động trong
không gian 3D.
Phương pháp nghiên cứu thực nghiệm
- Tiến hành phân tích và cài đặt: thuật toán phát hiện đối
tượng chuyển động dựa trên màu sắc, kỹ thuật hiệu chỉnh
camera, từ đó xác định khoảng cách giữa các đối tượng
chuyểnđộng.
- Đánh giá kết quảđạtđược.
5. Ý nghĩa khoa học và thực tiễn
Ý nghĩa khoa học
- Kết quả nghiên cứu có thể làm tài liệu tham khảo cho việc
tìm hiểu thuật toán phát hiệnđối tượng dựa trên màu sắc,
ứng dụng kỹ thuật hiệu chỉnh camerađể xácđịnh khoảng
cách giữa cácđối tượng trong không gian 3D.
- Ứng dụng thành công công nghệ xử lý ảnh vào thực tế.
- Tạo tiền đề cho những nghiên cứu tiếp theo trong tương lai.
Ý nghĩa thực tiễn
-
Giao thông vận tải: Dựa vào dữ liệu camera thu được để xác
định lỗi vi phạm khoảng cách tối thiểu cho phép giữa các đối
tượng tham gia giao thông,đặc biệt là trong các hệ thống
đường hầm.

<!-- Page 6 -->
6
-
Y tế: Sử dụng hệ thống camerađể giám sát hoạtđộng uống
thuốc, giám sát hành vi ăn tối của người cao tuổi, từđó có
thông báo kịp thời cho nhân viên y tế.
-
Công nghiệp sản xuất tựđộng: ứng dụngđiều khiển robot
dựa trên công nghệ xử lý ảnh, nhận biết yêu cầu của người
ñiều khiển thông qua màu sắc.
6. Bố cục luận văn
Nội dung của luận vănđược chia thành các phần như sau:
-
Mởđầu
-
Chương 1: Nghiên cứu tổng quan
-
Chương 2: Các kỹ thuật hiệu chỉnh camera trong thị
giác máy tính
-
Chương 3: Ứng dụng kỹ thuật camera calibration xác
ñịnh khoảng cách giữa cácđối tượng trong không gian
3D
-
Kết luận và hướng phát triển
CHƯƠNG 1. NGHIÊN CỨU TỔNG QUAN
1.1. TỔNG QUAN VỀ CAMERA SỐ
1.1.1. Khái niệm về camera số
Camera là một thiết bị ghi hình có thể ghi lại những hình ảnh
trong một khoảng thời gian nàođó và lưu trữ các dữ liệu hình ảnh
này.

<!-- Page 7 -->
7
1.1.2. Phân loại camera
Có 3 cách phân loại camera: kỹ thuật hình ảnh,đường truyền,
tính năng sử dụng.
a. Phân loại theo kỹ thuật hình ảnh
b. Phân loại theo kỹ thuậtđường truyền
c. Phân loại theo tính năng sử dụng
1.1.3. Hệ thống camera quan sát
1.2. TỔNG QUAN VỀ VIDEO
1.2.1. Khái niệm về video
1.2.2. Video số (digital video)
a. Tín hiệu video số
b. Ưu và nhượcđiểm của video số
c. Chuẩn video số AVI
1.3. PHƯƠNG PHÁP PHÁT HIỆN ĐỐI TƯỢNG
1.3.1. Tổng quan về phát hiệnđối tượng
Phát hiệnđối tượng chuyểnđộng trong video là một trong các
bài toánđược nghiên cứu rộng rãi và có nhiều ứng dụng trong cuộc
sống hiện nay. Đó là xácminh sự hiện diện củađối tượng trong chuỗi
ảnh và cũng có thểđịnh vị chính xác. Các hệ thống theo vếtđối
tượng thường bắtđầu bằng quá trình phát hiệnđối tượng.

<!-- Page 8 -->
8
1.3.2. Giới thiệu các mô hình màu
Có nhiều mô hình màu khác nhau dùngđể biểu diễn màu sắc
trong máy tính như: RGB, HSV, HSL, HIS. Trongđó, RGB và HSV
là hai mô hình màu thông dụng.
1.3.3. Mô hình màu RGB
Mô hình màu RGB (red, green, blue) gồm màu đỏ, màu xanh
lá cây, màu xanh biển, ánh sáng được tổ hợp theo nhiều phương thức
khác nhau để tạo ra hàng loạt màu.






Hình 1.1. Mô hình màu RGB.
1.3.4. Mô hình màu HSV




Hình 1.2. Không gian màu HSV.

<!-- Page 9 -->
9
HSV (hue, saturation, value) viết tắt của hue (màu sắc),
saturation (ñộ bão hòa), value (giá trị).








Hình 1.3. Hình nón ngược biễu diễn mô hình màu HSV.
Thực chất của không gian HSV là sự biến đổi của không gian
RGB. Không gian HSV được mô tả bằng lệnh lập phương RGB quay
trên đỉnh Black. H (Hue) là góc quay trục V (value) qua hai đỉnh
Black và White .
1.3.5. Chuyển từ màu RGB sang HSV
1.3.6. Mômen ảnh (image moment)
1.3.7. Thuật toán phát hiện đối tượng dựa vào màu sắc

<!-- Page 10 -->
10
1.3.8. Cài đặt thuật toán phát hiện đối tượng dựa vào màu sắc
Hình 1.4. Quả bóng màu xanh và kết quả phát hiện nó.
1.4. PHƯƠNG PHÁP LỌC NHIỄU
1.4.1. Tổng quan về phương pháp lọc nhiễu
1.4.2. Cải thiện ảnh (Lọc không gian)
a. Các thao tác lân cận
b. Quá trình lọc không gian
c. Lọc không gian làm mịn (Smoothing spatial filters)
1.4.3. Lọc trung vị (Median filter)
a. Giới thiệu
b. Định nghĩa
c. Cách dùng

<!-- Page 11 -->
11






CHƯƠNG 2. CÁC KỸ THUẬT HIỆU CHỈNH CAMERA
TRONG THỊ GIÁC MÁY TÍNH
2.1. GIỚI THIỆU KỸ THUẬT CAMERA CALIBRATION
Camera calibration là phương pháp tính toán và thực nghiệm
nhằm tìm ra các tham số của camerađể tái tạo không gian 3D của
một cảnh, một vật thể nàođó trong thực tế bằng những ảnh mà
camerađó ghi lạiđược.
Để cóđược những tham sốđó, các tính toán chủ yếu dựa vào
mô hình camera thông dụng nhất hiện nay: mô hình Pinhole camera.
2.2. PINHOLE CAMERA
2.2.1. Tổng quan
2.2.2. Mô hình hình học của Pinhole camera
a. Tham số bên ngoài
Hình 1.5. Nhiễu và lọc nhiễu.

<!-- Page 12 -->
12
b. Tham số bên trong
2.2.3. Phép chiếu chuyển đổi của camera Pinhole
2.3. CÁC HỆ THỐNG THU NHẬN TRONG KHÔNG GIAN
BA CHIỀU
2.3.1. Hình học epipolar
2.3.2. Hệ thống thu nhận ba chiều kinh điển (Canonical
Stereoscopic System)
Hình 2.1. Mô hình camera Pinhole thông qua hai hệ tọa độ.

<!-- Page 13 -->
13
Hình 2.2. Hệ thống 2 camera kinh điển.
Hệ thống 2 camera kinh điển với độ dài tiêu cự f, khoảng cách
cơ sở b. Sự khác biệt giữa tọa độ xl và xr được gọi là độ lệch ngang
giữa các điểm pl và pr.
Hình 2.3. Camera stereo kinh điển.
2.3.3. Độ lệch trong trường hợp chung
2.4. Tổng quan về Stereo Vision
2.4.1. Tổng quan
Stereo vision là kỹ thuật sử dụng hai camera để đo khoảng
cách giữa các đối tượng. Cấu hình đơn giản nhất (cấu hình stereo

<!-- Page 14 -->
14
chuẩn) sử dụng hai camera thẳng hàng và cách nhau theo phương
ngang (Hình 2.7).

Hình 2. 4. Cấu hình chuẩn của hệ thống hai camera.
Sử dụng camera stereo này, chúng ta có thể thu được hình ảnh
của đối tượng tại hai vị trí khác nhau: ảnh bên trái và ảnh bên phải
của đối tượng (sự chênh lệch). Các ảnh của các camera được phân
tích để tìm các điểm chung. Sử dụng quy tắc tam giác đồng dạng và
độ lệch của các điểm chung để xác định khoảng cách (độ sâu) so với
camera.
2.4.2. Khoảng cách trên trục Y
2.5. PHƯƠNG PHÁP CALIBRATION CHUẨN

Camera calibration (hiệu chỉnh camera) là quá trình tìm kiếm
các tham số bên trong và tham số bên ngoài của camera.
Các phương pháp calibration kinh điển dựa trên mô hình
calibration đặc biệt, tức là ta biết được kích thước và vị trí đối tượng      
trong một hệ tọa độ nhất định. Các đặc trưng khác (chẳng hạn như
góc, đường...) được tách từ ảnh của mô hình hiệu chỉnh camera.

<!-- Page 15 -->
15
Thông thường, các đối tượng được lựa chọn để hiệu chỉnh camera
phải có các tính năng nổi bật để dễ đo vị trí. Chẳng hạn, một bàn cờ
đơn giản như hình sau:







Hình 2.6. Hệ tọađộ của mô hình camera calibration.
2.6. TỰ HIỆU CHỈNH (SELF- CALIBRATION)
2.7. HIỆU CHỈNH STEREO


Hình 2.5. Bàn cờ làm mô hình camera calibration.

<!-- Page 16 -->
16
CHƯƠNG 3. ỨNG DỤNG KỸ THUẬT CAMERA
CALIBRATION XÁC ĐỊNH KHOẢNG CÁCH GIỮA CÁC
ĐỐI TƯỢNG TRONG KHÔNG GIAN 3D
3.1. TỔNG QUAN VỀ BÀI TOÁN XÁC ĐỊNH KHOẢNG
CÁCH GIỮA CÁC ĐỐI TƯỢNG 3D CHUYỂN ĐỘNG QUA
CAMERA
Xácđịnh khoảng cách giữa cácđối tượng chuyểnđộng qua
camera là bước quan trọng trong phát triển các ứng dụng thị giác
máy tính. Nó có nhiều ứng dụng trong các lĩnh vực như: Giao thông
vận tải, y tế, công nghiệp sản xuất tựđộng.
3.2. CÁC PHƯƠNG PHÁP XÁC ĐỊNH KHOẢNG CÁCH GIỮA
CÁC ĐỐI TƯỢNG TRONG KHÔNG GIAN 3D
Hiện nay có nhiều phương pháp xácđịnh khoảng cách giữa
cácđối tượng trong không gian 3D.
3.2.1. Khoảng cách Euclid
3.2.2. Khoảng cách từ một điểm đến một mặt phẳng
3.3. ỨNG DỤNG KỸ THUẬT CAMERA CALIBRATION
3.3.1. Các ứng dụng cơ bản của camera calibration
Từ việc tính toán được các đặc điểm của vật qua ảnh, ta có thể
tái tạo lại cảnh 3D của vật, nhận dạng vật. Chúng ta ứng dụng kỹ
thuật camera calibration để cài đặt các chương trình tự động xử lý
các công việc yêu cầu phải thông qua hình ảnh.


<!-- Page 17 -->
17
a. Tựđộng nhận dạng biển số xe (Automatic license plate
recognition)





Hình 3.1. Nhận dạng biển số xe.
b. Phát hiện mặt người dựa trên các đặc trưng Haar-Like

Hình 3.2. Phát hiện mặt người dựa vào đặc trưng Haar-Like.

<!-- Page 18 -->
18
c. Xác định tọa độ tĩnh.
Hình 3.3. Xác định tọa độ tĩnh cầu Wanan (Busan, Hàn Quốc).
d. Đo giao động thực







Hình 3.4. Thiết bịđo daođộng cầu.
3.3.2. Ứng dụng kỹ thuật camera calibration tính khoảng cách
Chương trình xác định khoảng cách giữa các đối tượng chuyển
động lấy dữ liệu từ đoạn video quay lại từ một camera tĩnh, ghi lại

<!-- Page 19 -->
19
với chuẩn AVI. Điều kiện ánh sáng bình thường, không quá tối hoặc
quá sáng, nền không thay đổi.

Sau khi có dữ liệu đầu vào chương trình sẽ xử lý đoạn video
để lấy tất cả khung hình (frame). Tiếp đó, từ mỗi khung hình có
được, ta tiến hành phát hiện đối tượng, tìm tọa độ trọng tâm của đối
tượng và quy đổi nó ra tọa độ thực dựa vào kỹ thuật hiệu chỉnh
camera (camera calibration). Cuối cùng, chúng ta tính khoảng cách
giữa các đối tượng 3D.










Hình 3.5.Biểu đồ xử lý bài toán xác định khoảng cách.
3.3.3. Một số chức năng chính
Phát hiện đối tượng theo màu sắc, vẽ hình chữ nhật bao đối
tượng. Tâm đối tượng là tâm hình chữ nhật bao đối tượng.
Xác định khoảng cách giữa các đối tượng
Phát hiện đối tượng
Xác định khung bao và tọa độ tâm đối tượng
Xử lý đoạn video để lấy tất cả các khung ảnh (Frame)
Video đầu vào

<!-- Page 20 -->
20





















Hình 3.6. Phát hiệnđối tượng theo màu sắc.
Load Image
Dùng inRange() xácđịnh khu vực chứađối tượng theo
ngưỡng màu
Chuyển ảnh thu được sang nhị phân
Khử nhiễu bằng lọc trung vị
Dùng cvFindContour() xác định các vùng liên thông
Dùng cvBoundingRect() vẽ hình chữ nhật bao các contour
Khu vực có hình bao lớn nhất chính là đối tượng

<!-- Page 21 -->
21
Khoảng cách giữa hai đối tượng A và B:












3.4. KẾT QUẢ MINH HOẠ
Chương trình phát hiện hai quả bóng ở camera bên trái và camera
bên phải và tính khoảng cách giữa hai quả bóng.
Hình 3.7. Khoảng cách giữa haiđối tượng A và B.
Load Left Image
Phát hiệnđối tượng A, B
Vẽ hình chữ nhật bao A, B
Xácđịnh tọađộ tâm 2D
của A và B
Xácđịnh tọađộ tâm của A và B
trong không gian 3D
Tính khoảng cách Euclid của 2 tâm
A và B trong không gian 3D
Load Right Image
Phát hiệnđối tượng A, B
Vẽ hình chữ nhật bao A, B
Xácđịnh tọađộ tâm 2D của
A và B

<!-- Page 22 -->
22
Hình 3.8. Phát hiện và tính khoảng cáchđối tượng 3D.
3.5. ĐIỀU KIỆN RÀNG BUỘC CỦA CHƯƠNG TRÌNH
3.6. ĐÁNH GIÁ KẾT QUẢ CHƯƠNG TRÌNH
KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN
1. Kết luận
a. Về mặt lý thuyết
-
Tìm hiểu và sử dụng thành thạo thư viện OpenCV trên nền
Microsoft Visual Studio 2008.
-
Nắmđược các khái niệm cơ bản về video và camera số.
-
Tìm hiểu tổng quan về các phương pháp phát hiệnđối tượng
và phương pháp phát hiệnđối tượng dựa trên màu sắc, hệ
màu HSV.
-
Tìm hiểu tổng quan về phương pháp lọc nhiễu,đi sâu nghiên
cứu phương pháp lọc trung vị.
-
Nghiên cứu các kỹ thuật hiệu chỉnh camera trong thị giác
máy tính: phương pháp Pinhole, các hệ thống thu nhận trong
không gian ba chiều, hệ thống thu nhận ba chiều kinhđiển,

<!-- Page 23 -->
23
Stereo Vision, phương pháp hiệu chỉnh camera cơ bản, tự
hiệu chỉnh (Self-Calibration), hiệu chỉnh stereo.
-
Tìm hiểu các phương pháp xácđịnh khoảng cách giữa các
ñối tượng trong không gian 3D, khoảng cách Euclid.
b. Về mặt thực tiễn
-
Phát hiện cácđối tượng dựa trên màu sắc
-
Xácđịnh tọađộ trọng tâm của cácđối tượng
-
Tính khoảng cách giữa cácđối tượng.
-
Sử dụng thành công các công cụ phục vụ cho việc xử lý
video như Motion Video, FLV Converterđể chuyểnđối các
ñịnh dạng video khác nhau vềđịnh dạng AVIđể dễ dàng cho
việc thao tác bằng thư viện OpenCV.
-
Chương trình thời gian thực (real time): tínhđược khoảng
cách giữa cácđối tượng chuyểnđộng qua camera ngay khi
các sự kiện trong thế giới thực xảy ra.
2. Phạm vi ứng dụng
-
Đề tài có phạm vi ứng trong các lĩnh vực:
o Giao thông vận tải: Dựa vào dữ liệu camera thu
ñượcđể xácđịnh lỗi vi phạm khoảng cách tối thiểu
cho phép giữa cácđối tượng tham gia giao thông,
ñặc biệt là trong các hệ thốngđường hầm.
o Y tế: Sử dụng hệ thống camerađể giám sát hoạt
ñộng uống thuốc, giám sát hành vi ăn tối của người

<!-- Page 24 -->
24
cao tuổi, từđó có thông báo kịp thời cho nhân viên y
tế.
o Công nghiệp sản xuất tựđộng: ứng dụngđiều khiển
robot dựa trên công nghệ xử lý ảnh, nhận biết yêu
cầu của ngườiđiều khiển thông qua màu sắc.
-
Bên cạnhđóđề tài còn tạo nền tảng cho những nghiên cứu
về cảm quan máy tính nói riêng và xử lý ảnh nói chung trong
tương lai.
3. Hạn chế
Bên cạnh những kết quảđãđạtđược,đề tài vẫn còn có một số
hạn chế cần phảiđược khắc phục như:
-
Chỉ phát hiệnđược cácđối tượng có ngưỡng màu nằm trong
khoảng xácđịnh.
-
Đối tượng phải ở gần và trong tầm quan sát của camera.
-
Chỉ tínhđược khoảng cách giữa cácđối tượng khi cácđối
tượng không bị che khuất hoàn toàn vì việc phát hiệnđối
tượng dựa trên màu sắc.
4. Hướng phát triển
Chương trìnhđược xây dựng là phần demo của thuật toán
phát hiện cácđối tượng dựa trên màu sắc, lọc trung vị loại bỏ nhiễu,
xácđịnh tâm, tính khoảng cách giữa cácđối tượng. Để triển khai
trong thực tế,đề tài cần phảiđược cải tiến hơn nữa. Hy vọng trong
tương lai, những phát triển dướiđây sẽ giúpđề tài hoàn thiện hơn:

<!-- Page 25 -->
25
-
Xácđịnhđược khoảng cách giữa cácđối tượng bị che khuất
hoàn toàn.
-
Phát hiện và tính khoảng cáchđược nhiềuđối tượng với
nhiều màu sắc khôngđặc trưng.
-
Ứng dụngđểđiều khiển cánh tay robotđược chính xác trong
các trường hợp: gắp cácđối tượng, thực hiện một số thao tác
thay con người trong các dây chuyền sản xuất tựđộng.

7. score=-0.195 source=data\vi_retrieval_notes.md
# Ghi chú về Retrieval cho Trợ lý Tri thức Nội bộ

Trong một hệ thống trợ lý tri thức nội bộ, retrieval đóng vai trò tìm ra những đoạn tài liệu phù hợp nhất trước khi mô hình ngôn ngữ tạo câu trả lời. Mục tiêu không chỉ là trả lời trôi chảy mà còn phải bám sát nguồn dữ liệu đã được lưu trữ.

Một pipeline retrieval điển hình bắt đầu từ việc thu thập tài liệu, làm sạch nội dung, chia nhỏ thành các chunk có ý nghĩa, sau đó tạo embedding cho từng chunk. Khi người dùng đặt câu hỏi, hệ thống sẽ tạo embedding cho câu hỏi đó và so sánh với các vector đã lưu để tìm các đoạn gần nhất về mặt ngữ nghĩa.       

Chất lượng chunking ảnh hưởng trực tiếp đến chất lượng retrieval. Nếu chunk quá ngắn, hệ thống có thể trả về các câu rời rạc thiếu ngữ cảnh. Nếu chunk quá dài, nhiều ý không liên quan sẽ bị gộp lại, làm giảm độ chính xác của kết quả. Vì vậy, nhiều nhóm chọn chiến lược recursive chunking để ưu tiên tách theo đoạn, rồi mới tách nhỏ hơn khi cần.

Metadata cũng rất quan trọng. Ví dụ, một công ty có thể gắn nhãn tài liệu theo phòng ban, ngôn ngữ, độ nhạy cảm, hoặc ngày cập nhật. Khi người dùng hỏi về tài liệu kỹ thuật bằng tiếng Việt, bộ lọc metadata có thể giúp hệ thống tránh lấy nhầm các tài liệu marketing hoặc tài liệu tiếng Anh không liên quan.       

Trong thực tế, retrieval không phải lúc nào cũng đúng. Một số lỗi thường gặp là tài liệu cũ vẫn xếp hạng cao, từ khóa trong câu hỏi không khớp với cách diễn đạt trong tài liệu, hoặc embedding model chưa xử lý tốt nội dung song ngữ. Vì vậy, đội ngũ phát triển nên kiểm thử bằng các truy vấn thực tế, xem trực tiếp các chunk được trả về, và ghi nhận failure cases để cải thiện dữ liệu cũng như chiến lược truy xuất.


=== KnowledgeBaseAgent Test ===
Question: Summarize the key information from the loaded files.
Agent answer:
[DEMO LLM] Generated answer from prompt preview: You are a helpful assistant. Answer the question using ONLY the provided context. If the answer is not in the context, say 'I do not have enough information'.  Context: Customer Support Playbook for the AI Knowledge Assistant  The support team uses the knowledge assistant to answer repetitive questions about account setup, billing errors, password recovery, and service limitations. To make retriev...
không gian 3D góp phần tăng tính chính xác trong việc phát hiện, 
điều khiển các hành vi của các hệ thống đó. 
Tuy nhiên, một số phương pháp tính khoảng cách giữa các đối 
tượng trong không gian 3D ở các hệ thống camera bộc lộ một số hạn 
chế nhất định. 
Do đó, giải pháp đặt ra là: lựa chọn kỹ thuật phù hợp để tính 
chính xác khoảng cách giữa các đối tượng trong không gian 3D. 
Hiện nay, có nhiều kỹ thuật được áp dụng để xác định khoảng 
cách giữa các đối tượng trong không gian 3D, mỗi kỹ thuật có những 
thế mạnh và hạn chế riêng. Hiệu chỉnh camera (camera calibration) 
là một kỹ thuật đang được triển khai sử dụng trong các hệ thống lớn 
bởi nhiều tính năng ưu việt giúp đẩy nhanh tốc độ và hiệu quả của 
việc xácđịnh khoảng cách giữa các đối tượng trong không gian 3D. 
Đó là lý do mà tôi chọn nghiên cứu và thực hiệnđề tài 
“Nghiên cứu các kỹ thuật camera calibration và ứng dụng xácđịnh 
khoảng cách giữa các đối tượng trong không gian 3D” dưới sự 
hướng dẫn của TS. Huỳnh Hữu Hưng. 
 

<!-- Page 4 -->
4 
2. Mục tiêu nghiên cứu 
Đề tài nghiên cứu các thuật toán phát hiện đối tượng, các kỹ 
thuật hiệu chỉnh camera từ đó tính khoảng cách giữa các đối tượng 
chuyển động từ dữ liệu video, làm cơ sở để xây dựng chương trình 
hỗ trợ với các chức năng sau:  
- Phát hiện đối tượng đang chuyển động. 
- Tính khoảng cách giữa các đối tượng trong không gian 3D. 
Bên cạnh đó đề tài cung cấp một cái nhìn toàn diện hơn về vai 
trò và khả năng ứng dụng của công nghệ xử lý ảnh vào trong thực tế 
củađời sống xã hội. 
3. Đối tượng và phạm vi nghiên cứu 
Đối tượng nghiên cứu 
Trong luận văn này, dữ liệu được xử lý là các đoạn video 
được quay từ một camera tĩnh ghi lại với chuẩn AVI (Audio Video 
Interleave). 
Phạm vi nghiên cứu 
Nghiên cứu thuật toán phát hiện đối tượng chuyển động, các 
kỹ thuật hiệu chỉnh camera và ứng dụng xác định khoảng cách giữa 
các đối tượng trong không gian 3D. 
4. Phương pháp nghiên cứu 
Phương pháp nghiên cứu lý thuyết 
- Tìm hiểu cách lập trình với thư viện OpenCV. 
- Tìm hiểu phương pháp phát hiện đối tượng dựa trên màu sắc. 

<!-- Page 5 -->
5 
- Tìm hiểu phương pháp lọc nhiễu. 
- Tìm hiểu kỹ thuật hiệu chỉnh camera và ứng dụng để xác 
định khoảng cách giữa các đối tượng chuyển động trong 
không gian 3D.  
Phương pháp nghiên cứu thực nghiệm 
- Tiến hành phân tích và cài đặt: thuật toán phát hiện đối 
tượng chuyển động dựa trên màu sắc, kỹ thuật hiệu chỉnh 
camera, từ đó xác định khoảng cách giữa các đối tượng 
chuyểnđộng. 
- Đánh giá kết quảđạtđược. 
5. Ý nghĩa khoa học và thực tiễn 
Ý nghĩa khoa học 
- Kết quả nghiên cứu có thể làm tài liệu tham khảo cho việc 
tìm hiểu thuật toán phát hiệnđối tượng dựa trên màu sắc, 
ứng dụng kỹ thuật hiệu chỉnh camerađể xácđịnh khoảng 
cách giữa cácđối tượng trong không gian 3D. 
- Ứng dụng thành công công nghệ xử lý ảnh vào thực tế. 
- Tạo tiền đề cho những nghiên cứu tiếp theo trong tương lai. 
Ý nghĩa thực tiễn 
- 
Giao thông vận tải: Dựa vào dữ liệu camera thu được để xác 
định lỗi vi phạm khoảng cách tối thiểu cho phép giữa các đối 
tượng tham gia giao thông,đặc biệt là trong các hệ thống 
đường hầm. 

<!-- Page 6 -->
6 
- 
Y tế: Sử dụng hệ thống camerađể giám sát hoạtđộng uống 
thuốc, giám sát hành vi ăn tối của người cao tuổi, từđó có 
thông báo kịp thời cho nhân viên y tế. 
- 
Công nghiệp sản xuất tựđộng: ứng dụngđiều khiển robot 
dựa trên công nghệ xử lý ảnh, nhận biết yêu cầu của người 
ñiều khiển thông qua màu sắc. 
6. Bố cục luận văn 
Nội dung của luận vănđược chia thành các phần như sau: 
- 
Mởđầu 
- 
Chương 1: Nghiên cứu tổng quan 
- 
Chương 2: Các kỹ thuật hiệu chỉnh camera trong thị 
giác máy tính 
- 
Chương 3: Ứng dụng kỹ thuật camera calibration xác 
ñịnh khoảng cách giữa cácđối tượng trong không gian 
3D 
- 
Kết luận và hướng phát triển  
CHƯƠNG 1. NGHIÊN CỨU TỔNG QUAN 
1.1. TỔNG QUAN VỀ CAMERA SỐ 
1.1.1. Khái niệm về camera số 
Camera là một thiết bị ghi hình có thể ghi lại những hình ảnh 
trong một khoảng thời gian nàođó và lưu trữ các dữ liệu hình ảnh 
này. 

<!-- Page 7 -->
7 
1.1.2. Phân loại camera 
Có 3 cách phân loại camera: kỹ thuật hình ảnh,đường truyền, 
tính năng sử dụng. 
a. Phân loại theo kỹ thuật hình ảnh 
b. Phân loại theo kỹ thuậtđường truyền 
c. Phân loại theo tính năng sử dụng 
1.1.3. Hệ thống camera quan sát 
1.2. TỔNG QUAN VỀ VIDEO 
1.2.1. Khái niệm về video 
1.2.2. Video số (digital video) 
a. Tín hiệu video số 
b. Ưu và nhượcđiểm của video số 
c. Chuẩn video số AVI 
1.3. PHƯƠNG PHÁP PHÁT HIỆN ĐỐI TƯỢNG 
1.3.1. Tổng quan về phát hiệnđối tượng 
Phát hiệnđối tượng chuyểnđộng trong video là một trong các 
bài toánđược nghiên cứu rộng rãi và có nhiều ứng dụng trong cuộc 
sống hiện nay. Đó là xácminh sự hiện diện củađối tượng trong chuỗi 
ảnh và cũng có thểđịnh vị chính xác. Các hệ thống theo vếtđối 
tượng thường bắtđầu bằng quá trình phát hiệnđối tượng.  

<!-- Page 8 -->
8 
1.3.2. Giới thiệu các mô hình màu 
Có nhiều mô hình màu khác nhau dùngđể biểu diễn màu sắc 
trong máy tính như: RGB, HSV, HSL, HIS. Trongđó, RGB và HSV 
là hai mô hình màu thông dụng. 
1.3.3. Mô hình màu RGB 
Mô hình màu RGB (red, green, blue) gồm màu đỏ, màu xanh 
lá cây, màu xanh biển, ánh sáng được tổ hợp theo nhiều phương thức 
khác nhau để tạo ra hàng loạt màu. 
 
 
 
 
 
 
Hình 1.1. Mô hình màu RGB. 
1.3.4. Mô hình màu HSV 
  
 
 
 
Hình 1.2. Không gian màu HSV. 

<!-- Page 9 -->
9 
HSV (hue, saturation, value) viết tắt của hue (màu sắc), 
saturation (ñộ bão hòa), value (giá trị). 
 
 
 
 
 
 
 
 
Hình 1.3. Hình nón ngược biễu diễn mô hình màu HSV. 
Thực chất của không gian HSV là sự biến đổi của không gian 
RGB. Không gian HSV được mô tả bằng lệnh lập phương RGB quay 
trên đỉnh Black. H (Hue) là góc quay trục V (value) qua hai đỉnh 
Black và White . 
1.3.5. Chuyển từ màu RGB sang HSV 
1.3.6. Mômen ảnh (image moment) 
1.3.7. Thuật toán phát hiện đối tượng dựa vào màu sắc 

<!-- Page 10 -->
10 
1.3.8. Cài đặt thuật toán phát hiện đối tượng dựa vào màu sắc 
Hình 1.4. Quả bóng màu xanh và kết quả phát hiện nó. 
1.4. PHƯƠNG PHÁP LỌC NHIỄU 
1.4.1. Tổng quan về phương pháp lọc nhiễu 
1.4.2. Cải thiện ảnh (Lọc không gian) 
a. Các thao tác lân cận 
b. Quá trình lọc không gian 
c. Lọc không gian làm mịn (Smoothing spatial filters) 
1.4.3. Lọc trung vị (Median filter) 
a. Giới thiệu 
b. Định nghĩa 
c. Cách dùng 

<!-- Page 11 -->
11 
 
 
 
 
 
 
CHƯƠNG 2. CÁC KỸ THUẬT HIỆU CHỈNH CAMERA 
TRONG THỊ GIÁC MÁY TÍNH 
2.1. GIỚI THIỆU KỸ THUẬT CAMERA CALIBRATION 
Camera calibration là phương pháp tính toán và thực nghiệm 
nhằm tìm ra các tham số của camerađể tái tạo không gian 3D của 
một cảnh, một vật thể nàođó trong thực tế bằng những ảnh mà 
camerađó ghi lạiđược. 
Để cóđược những tham sốđó, các tính toán chủ yếu dựa vào 
mô hình camera thông dụng nhất hiện nay: mô hình Pinhole camera. 
2.2. PINHOLE CAMERA 
2.2.1. Tổng quan 
2.2.2. Mô hình hình học của Pinhole camera 
a. Tham số bên ngoài 
Hình 1.5. Nhiễu và lọc nhiễu. 

<!-- Page 12 -->
12 
b. Tham số bên trong 
2.2.3. Phép chiếu chuyển đổi của camera Pinhole 
2.3. CÁC HỆ THỐNG THU NHẬN TRONG KHÔNG GIAN 
BA CHIỀU 
2.3.1. Hình học epipolar 
2.3.2. Hệ thống thu nhận ba chiều kinh điển (Canonical 
Stereoscopic System) 
Hình 2.1. Mô hình camera Pinhole thông qua hai hệ tọa độ. 

<!-- Page 13 -->
13 
Hình 2.2. Hệ thống 2 camera kinh điển. 
Hệ thống 2 camera kinh điển với độ dài tiêu cự f, khoảng cách 
cơ sở b. Sự khác biệt giữa tọa độ xl và xr được gọi là độ lệch ngang 
giữa các điểm pl và pr. 
Hình 2.3. Camera stereo kinh điển. 
2.3.3. Độ lệch trong trường hợp chung 
2.4. Tổng quan về Stereo Vision 
2.4.1. Tổng quan 
Stereo vision là kỹ thuật sử dụng hai camera để đo khoảng 
cách giữa các đối tượng. Cấu hình đơn giản nhất (cấu hình stereo 

<!-- Page 14 -->
14 
chuẩn) sử dụng hai camera thẳng hàng và cách nhau theo phương 
ngang (Hình 2.7).  
 
Hình 2. 4. Cấu hình chuẩn của hệ thống hai camera. 
Sử dụng camera stereo này, chúng ta có thể thu được hình ảnh 
của đối tượng tại hai vị trí khác nhau: ảnh bên trái và ảnh bên phải 
của đối tượng (sự chênh lệch). Các ảnh của các camera được phân 
tích để tìm các điểm chung. Sử dụng quy tắc tam giác đồng dạng và 
độ lệch của các điểm chung để xác định khoảng cách (độ sâu) so với 
camera. 
2.4.2. Khoảng cách trên trục Y 
2.5. PHƯƠNG PHÁP CALIBRATION CHUẨN 
 
Camera calibration (hiệu chỉnh camera) là quá trình tìm kiếm 
các tham số bên trong và tham số bên ngoài của camera. 
Các phương pháp calibration kinh điển dựa trên mô hình 
calibration đặc biệt, tức là ta biết được kích thước và vị trí đối tượng 
trong một hệ tọa độ nhất định. Các đặc trưng khác (chẳng hạn như 
góc, đường...) được tách từ ảnh của mô hình hiệu chỉnh camera. 

<!-- Page 15 -->
15 
Thông thường, các đối tượng được lựa chọn để hiệu chỉnh camera 
phải có các tính năng nổi bật để dễ đo vị trí. Chẳng hạn, một bàn cờ 
đơn giản như hình sau: 
 
 
 
 
 
 
 
Hình 2.6. Hệ tọađộ của mô hình camera calibration. 
2.6. TỰ HIỆU CHỈNH (SELF- CALIBRATION) 
2.7. HIỆU CHỈNH STEREO 
 
 
Hình 2.5. Bàn cờ làm mô hình camera calibration. 

<!-- Page 16 -->
16 
CHƯƠNG 3. ỨNG DỤNG KỸ THUẬT CAMERA 
CALIBRATION XÁC ĐỊNH KHOẢNG CÁCH GIỮA CÁC 
ĐỐI TƯỢNG TRONG KHÔNG GIAN 3D 
3.1. TỔNG QUAN VỀ BÀI TOÁN XÁC ĐỊNH KHOẢNG 
CÁCH GIỮA CÁC ĐỐI TƯỢNG 3D CHUYỂN ĐỘNG QUA 
CAMERA 
Xácđịnh khoảng cách giữa cácđối tượng chuyểnđộng qua 
camera là bước quan trọng trong phát triển các ứng dụng thị giác 
máy tính. Nó có nhiều ứng dụng trong các lĩnh vực như: Giao thông 
vận tải, y tế, công nghiệp sản xuất tựđộng. 
3.2. CÁC PHƯƠNG PHÁP XÁC ĐỊNH KHOẢNG CÁCH GIỮA 
CÁC ĐỐI TƯỢNG TRONG KHÔNG GIAN 3D 
Hiện nay có nhiều phương pháp xácđịnh khoảng cách giữa 
cácđối tượng trong không gian 3D. 
3.2.1. Khoảng cách Euclid  
3.2.2. Khoảng cách từ một điểm đến một mặt phẳng 
3.3. ỨNG DỤNG KỸ THUẬT CAMERA CALIBRATION 
3.3.1. Các ứng dụng cơ bản của camera calibration 
Từ việc tính toán được các đặc điểm của vật qua ảnh, ta có thể 
tái tạo lại cảnh 3D của vật, nhận dạng vật. Chúng ta ứng dụng kỹ 
thuật camera calibration để cài đặt các chương trình tự động xử lý 
các công việc yêu cầu phải thông qua hình ảnh. 
 

<!-- Page 17 -->
17 
a. Tựđộng nhận dạng biển số xe (Automatic license plate 
recognition) 
 
 
 
 
 
Hình 3.1. Nhận dạng biển số xe. 
b. Phát hiện mặt người dựa trên các đặc trưng Haar-Like 
 
Hình 3.2. Phát hiện mặt người dựa vào đặc trưng Haar-Like. 

<!-- Page 18 -->
18 
c. Xác định tọa độ tĩnh. 
Hình 3.3. Xác định tọa độ tĩnh cầu Wanan (Busan, Hàn Quốc). 
d. Đo giao động thực 
 
 
 
 
 
 
 
Hình 3.4. Thiết bịđo daođộng cầu. 
3.3.2. Ứng dụng kỹ thuật camera calibration tính khoảng cách 
Chương trình xác định khoảng cách giữa các đối tượng chuyển 
động lấy dữ liệu từ đoạn video quay lại từ một camera tĩnh, ghi lại 

<!-- Page 19 -->
19 
với chuẩn AVI. Điều kiện ánh sáng bình thường, không quá tối hoặc 
quá sáng, nền không thay đổi. 
 
Sau khi có dữ liệu đầu vào chương trình sẽ xử lý đoạn video 
để lấy tất cả khung hình (frame). Tiếp đó, từ mỗi khung hình có 
được, ta tiến hành phát hiện đối tượng, tìm tọa độ trọng tâm của đối 
tượng và quy đổi nó ra tọa độ thực dựa vào kỹ thuật hiệu chỉnh 
camera (camera calibration). Cuối cùng, chúng ta tính khoảng cách 
giữa các đối tượng 3D. 
 
 
 
 
 
 
 
 
 
 
Hình 3.5.Biểu đồ xử lý bài toán xác định khoảng cách. 
3.3.3. Một số chức năng chính 
Phát hiện đối tượng theo màu sắc, vẽ hình chữ nhật bao đối 
tượng. Tâm đối tượng là tâm hình chữ nhật bao đối tượng. 
Xác định khoảng cách giữa các đối tượng  
Phát hiện đối tượng 
Xác định khung bao và tọa độ tâm đối tượng 
Xử lý đoạn video để lấy tất cả các khung ảnh (Frame) 
Video đầu vào 

<!-- Page 20 -->
20 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
Hình 3.6. Phát hiệnđối tượng theo màu sắc. 
Load Image
Dùng inRange() xácđịnh khu vực chứađối tượng theo 
ngưỡng màu 
Chuyển ảnh thu được sang nhị phân 
Khử nhiễu bằng lọc trung vị 
Dùng cvFindContour() xác định các vùng liên thông 
Dùng cvBoundingRect() vẽ hình chữ nhật bao các contour 
Khu vực có hình bao lớn nhất chính là đối tượng 

<!-- Page 21 -->
21 
Khoảng cách giữa hai đối tượng A và B: 
 
 
 
 
 
 
 
 
 
 
 
 
3.4. KẾT QUẢ MINH HOẠ 
Chương trình phát hiện hai quả bóng ở camera bên trái và camera 
bên phải và tính khoảng cách giữa hai quả bóng. 
Hình 3.7. Khoảng cách giữa haiđối tượng A và B. 
Load Left Image 
Phát hiệnđối tượng A, B 
Vẽ hình chữ nhật bao A, B 
Xácđịnh tọađộ tâm 2D 
của A và B
Xácđịnh tọađộ tâm của A và B 
trong không gian 3D 
Tính khoảng cách Euclid của 2 tâm 
A và B trong không gian 3D
Load Right Image 
Phát hiệnđối tượng A, B 
Vẽ hình chữ nhật bao A, B 
Xácđịnh tọađộ tâm 2D của 
A và B

<!-- Page 22 -->
22 
Hình 3.8. Phát hiện và tính khoảng cáchđối tượng 3D. 
3.5. ĐIỀU KIỆN RÀNG BUỘC CỦA CHƯƠNG TRÌNH 
3.6. ĐÁNH GIÁ KẾT QUẢ CHƯƠNG TRÌNH 
KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN 
1. Kết luận 
a. Về mặt lý thuyết 
- 
Tìm hiểu và sử dụng thành thạo thư viện OpenCV trên nền 
Microsoft Visual Studio 2008. 
- 
Nắmđược các khái niệm cơ bản về video và camera số. 
- 
Tìm hiểu tổng quan về các phương pháp phát hiệnđối tượng 
và phương pháp phát hiệnđối tượng dựa trên màu sắc, hệ 
màu HSV. 
- 
Tìm hiểu tổng quan về phương pháp lọc nhiễu,đi sâu nghiên 
cứu phương pháp lọc trung vị. 
- 
Nghiên cứu các kỹ thuật hiệu chỉnh camera trong thị giác 
máy tính: phương pháp Pinhole, các hệ thống thu nhận trong 
không gian ba chiều, hệ thống thu nhận ba chiều kinhđiển, 

<!-- Page 23 -->
23 
Stereo Vision, phương pháp hiệu chỉnh camera cơ bản, tự 
hiệu chỉnh (Self-Calibration), hiệu chỉnh stereo. 
- 
Tìm hiểu các phương pháp xácđịnh khoảng cách giữa các 
ñối tượng trong không gian 3D, khoảng cách Euclid. 
b. Về mặt thực tiễn 
- 
Phát hiện cácđối tượng dựa trên màu sắc 
- 
Xácđịnh tọađộ trọng tâm của cácđối tượng 
- 
Tính khoảng cách giữa cácđối tượng. 
- 
Sử dụng thành công các công cụ phục vụ cho việc xử lý 
video như Motion Video, FLV Converterđể chuyểnđối các 
ñịnh dạng video khác nhau vềđịnh dạng AVIđể dễ dàng cho 
việc thao tác bằng thư viện OpenCV. 
- 
Chương trình thời gian thực (real time): tínhđược khoảng 
cách giữa cácđối tượng chuyểnđộng qua camera ngay khi 
các sự kiện trong thế giới thực xảy ra. 
2. Phạm vi ứng dụng 
- 
Đề tài có phạm vi ứng trong các lĩnh vực: 
o Giao thông vận tải: Dựa vào dữ liệu camera thu 
ñượcđể xácđịnh lỗi vi phạm khoảng cách tối thiểu 
cho phép giữa cácđối tượng tham gia giao thông, 
ñặc biệt là trong các hệ thốngđường hầm. 
o Y tế: Sử dụng hệ thống camerađể giám sát hoạt 
ñộng uống thuốc, giám sát hành vi ăn tối của người 

<!-- Page 24 -->
24 
cao tuổi, từđó có thông báo kịp thời cho nhân viên y 
tế. 
o Công nghiệp sản xuất tựđộng: ứng dụngđiều khiển 
robot dựa trên công nghệ xử lý ảnh, nhận biết yêu 
cầu của ngườiđiều khiển thông qua màu sắc. 
- 
Bên cạnhđóđề tài còn tạo nền tảng cho những nghiên cứu 
về cảm quan máy tính nói riêng và xử lý ảnh nói chung trong 
tương lai. 
3. Hạn chế 
Bên cạnh những kết quảđãđạtđược,đề tài vẫn còn có một số 
hạn chế cần phảiđược khắc phục như: 
- 
Chỉ phát hiệnđược cácđối tượng có ngưỡng màu nằm trong 
khoảng xácđịnh. 
- 
Đối tượng phải ở gần và trong tầm quan sát của camera. 
- 
Chỉ tínhđược khoảng cách giữa cácđối tượng khi cácđối 
tượng không bị che khuất hoàn toàn vì việc phát hiệnđối 
tượng dựa trên màu sắc. 
4. Hướng phát triển 
Chương trìnhđược xây dựng là phần demo của thuật toán 
phát hiện cácđối tượng dựa trên màu sắc, lọc trung vị loại bỏ nhiễu, 
xácđịnh tâm, tính khoảng cách giữa cácđối tượng. Để triển khai 
trong thực tế,đề tài cần phảiđược cải tiến hơn nữa. Hy vọng trong 
tương lai, những phát triển dướiđây sẽ giúpđề tài hoàn thiện hơn: 

<!-- Page 25 -->
25 
- 
Xácđịnhđược khoảng cách giữa cácđối tượng bị che khuất 
hoàn toàn.  
- 
Phát hiện và tính khoảng cáchđược nhiềuđối tượng với 
nhiều màu sắc khôngđặc trưng. 
- 
Ứng dụngđểđiều khiển cánh tay robotđược chính xác trong 
các trường hợp: gắp cácđối tượng, thực hiện một số thao tác 
thay con người trong các dây chuyền sản xuất tựđộng. 
