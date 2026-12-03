# Team

LAB 19 · Dataset từ environment của bạn. Nhóm 1–3 người · 105 phút trong buổi · nộp 12:45–13:00.

Hai phần: **environment** (task + verifier) và **dataset** (sinh → chấm → lọc). Nộp ba thứ: code, dataset, README một trang. Cách chấm: [RUBRIC.md](RUBRIC.md).

## Thông tin nhóm

- Tên nhóm (`TenNhom`, không dấu, không khoảng trắng): `NguyenXuanDuong`
- Lớp: `L3B`
- Nơi nộp: repository này
- Task nhóm chọn: subset-sum có verifier

## Thành viên

Họ tên đầy đủ và MSSV của mọi thành viên. Nhóm một người chỉ điền dòng 1; nhóm hai người để trống dòng 3.

Vai do nhóm tự chia theo hai phần của lab:

- **Environment:** task, `reset` / action / `step`, chỗ model làm việc.
- **Verifier:** code trả PASS hoặc FAIL kèm lý do, và một ca đã thử lừa verifier (kết quả, và cách vá nếu lách được).
- **Dataset và README:** số lượt sinh, số giữ, vài mẫu bị loại kèm lý do, giới hạn còn thiếu.

| STT | Họ và tên | MSSV | Vai |
| --: | --------- | ---- | --- |
|   1 | Nguyễn Xuân Dương | 2A202603955 | Environment, verifier, sinh/lọc dataset và README |
|   2 |           |      |     |
|   3 |           |      |     |

## Cá nhân

Mỗi thành viên tự viết một mục bên dưới (chép mẫu, đổi tiêu đề thành họ tên không dấu và MSSV, ví dụ `## NguyenVanAn-20241234`).

## NguyenXuanDuong-2A202603955

### Phần việc phụ trách

Toàn bộ lab: environment/verifier trong `lab.py`; sinh và lọc dataset vào
`dataset/accepted.jsonl` và `dataset/rejected.jsonl`; hướng dẫn và giới hạn trong
`README.md`; kiểm thử trong `tests/test_lab.py`.

### Đóng góp cụ thể

Task subset-sum yêu cầu các chỉ số khác nhau có tổng đúng target. Verifier kiểm
kiểu dữ liệu, chỉ số trùng/ngoài phạm vi và tổng; thử lừa bằng cách lặp chỉ số
thì bị từ chối. Dataset dùng 24 seed × 6 policy, không gọi LLM: 144 lượt, 42
giữ và 102 loại; mỗi mẫu loại có lý do. Có dùng Copilot để hỗ trợ triển khai.

### Bằng chứng

Chạy `python -m unittest discover -s tests -v` và
`python lab.py --seeds 24 --output-dir dataset` để kiểm tra và tính lại số lượt.
Policy là heuristic tổng hợp, không phải kết quả chạy LLM.
