# LAB 19 — Dataset subset-sum có verifier

- **Nhóm:** NguyenXuanDuong · **Lớp:** L3B · **MSSV:** 2A202603955
- **Thành viên:** Nguyễn Xuân Dương (environment, verifier, sinh/lọc dataset)
- **Nơi nộp:** repository này

## Task và environment

Mỗi task đưa ra danh sách số nguyên dương và một `target`. Hãy trả về các chỉ số
khác nhau sao cho tổng các số ở những chỉ số đó bằng `target`. `reset(seed)` tạo
task tái lập được và luôn có ít nhất một nghiệm; action là câu trả lời gồm các
chỉ số; `step(task, action)` trả kết quả verifier. `verify(task, answer)` trả
`PASS` hoặc `FAIL` kèm lý do. Task công khai chỉ có số và target, không có nghiệm
tham chiếu.

## Verifier và thử lừa

Verifier yêu cầu câu trả lời là danh sách chỉ số nguyên (không nhận `bool`), mọi
chỉ số phải hợp lệ và không lặp, và tổng phải bằng target. Đã thử exploit gửi
cùng một chỉ số hai lần: verifier trả `FAIL: duplicate indices`, kể cả khi cộng
lặp lại chỉ số đó có thể tạo đúng target. Bản cài đặt kiểm tra trùng trước khi
tính tổng; không phát hiện exploit còn lại trong các ca đã thử. Đây không phải
chứng minh verifier không thể bị lách.

## Sinh, chấm và lọc

```powershell
python lab.py --seeds 24 --output-dir dataset
```

Mỗi seed tạo 6 câu trả lời từ các policy heuristic/đối kháng, không gọi model
LLM. Policy `reference` dùng nghiệm tham chiếu chỉ ở bước sinh; nghiệm này không
có trong task công khai. `dataset/accepted.jsonl` chỉ có kết quả PASS;
`dataset/rejected.jsonl` giữ các kết quả FAIL cùng lý do. Lần chạy thực tế với
cấu hình trên: **144 lượt được chấm; 42 PASS (giữ); 102 FAIL (loại)**.

Ví dụ bị loại: `seed-0-greedy_ascending` có tổng 14 thay vì 18;
`seed-0-greedy_descending` có tổng 17 thay vì 18; `seed-0-duplicate_index_attack`
bị từ chối vì chỉ số trùng. Toàn bộ mẫu và lý do nằm trong file JSONL để kiểm
tra. Lệnh trên tái tạo cả hai file và in số đếm.

## Kiểm tra

```powershell
python -m unittest discover -s tests -v
python lab.py --seeds 24 --output-dir dataset
```

AI coding assistant (Copilot) được dùng để hỗ trợ triển khai và kiểm tra.

## Giới hạn

Đây là bài toán tổng tập con nhỏ, số dương, được sinh nhân tạo; chưa đại diện cho
ngôn ngữ tự nhiên hay tác vụ thực tế, chưa đo hiệu năng của LLM, và số task/tham
số còn ít. Các heuristic minh hoạ sinh câu trả lời chứ không thay thế model.
Dataset chỉ nên dùng để thử pipeline/verifier; không nên coi các mẫu hiện có là
benchmark hay dữ liệu huấn luyện có chất lượng.
