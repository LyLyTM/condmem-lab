# condmem-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract
"Deterministic Addresses Constrain Reads, Not Ordinary Writes: Deletion
Boundaries in Conditional-Memory Language Models" (arXiv:2612.46491,
Nikolaos Komianos, Pranadarth Prakash, nộp 29/12/2026). Chỉ đọc
abstract chính thức nên không chạy mô hình nào; lab kiểm tra các con số
in ra tự hàm ý điều gì và phần nào không có số đi kèm.

## Abstract nói gì

Mô hình ngôn ngữ bộ nhớ điều kiện (conditional memory) truy xuất từ
địa chỉ n-gram xác định. Câu hỏi: xóa các hàng đó có gỡ được một ánh
xạ đã học mà vẫn giữ ánh xạ khác không? Tác giả fit continuation
chuỗi hiếm một token vào Pythia tiền huấn luyện (410M, 1,4B) và
Qwen2.5 (0,5B, 1,5B) với bộ nhớ gắn thêm, rồi kiểm tra nơi lưu bằng
hoán đổi thành phần và can thiệp hàng có kiểm soát. Ở Pythia, backbone
đã thích ứng giữ ánh xạ khi ghép với bộ nhớ sạch; hoán đổi ngược
truyền thành công bằng 0 trong cả 10 run. Kết quả hoán đổi cũng đúng
ở 4 run đủ điều kiện trên một checkpoint native 388M mà bypass bộ nhớ
làm perplexity sạch tăng 21,49%. Ở learning rate bảng cao, phụ thuộc
toàn bảng có thể cùng tồn tại với việc không xóa được ánh xạ bằng cách
xóa các hàng địa chỉ cuối của nó: trong một run, khôi phục toàn bảng
hạ attack success từ 95,1% xuống 0, trong khi zero các hàng cuối còn
94,8%. Ở learning rate bảng BF16 cao nhất, perplexity sạch tăng 8,0%
(410M) và 7,1% (1,4B). Với ghi bị giới hạn trong hàng địa chỉ, gỡ đúng
mục tiêu trung bình 98,3–100 điểm phần trăm trên các mô hình. Trong
một assay độ bền riêng, ánh xạ đã xóa vắng mặt qua 512 bước tối ưu
tiếp theo trong điều kiện đã kiểm tra. Khi hai ánh xạ giới hạn hàng
cùng tồn tại với 8 hàng chung, zero toàn địa chỉ của ánh xạ cũ xóa cả
hai trong 4/4 run; khôi phục chỉ hàng riêng của nó hạ phản hồi cũ
xuống tối đa 1 hit trong 1.024 prompt và giữ ánh xạ mới trong cả 4.

Abstract không in: learning rate bảng cụ thể, số prompt/mẫu số của
95,1% và 94,8%, phân bổ 10 run theo kích thước mô hình, tiêu chí "đủ
điều kiện" của 4 run native (mẫu số gốc bao nhiêu), số hàng riêng của
mỗi ánh xạ (8 hàng chung là bao nhiêu phần của một địa chỉ), điều kiện
512 bước (dữ liệu, learning rate, tần suất kiểm tra), hay độ phân tán
giữa các run.

## Phát hiện

- **0/10 không phải "không bao giờ".** Hoán đổi ngược truyền 0 thành
  công trong 10 run cho cận trên một phía 95% là 25,89% cho tỉ lệ
  truyền thật (rule of three: 30%). Với 4 run native đủ điều kiện, cận
  trên là 52,71% — và "đủ điều kiện" là một bộ lọc chọn lọc mà mẫu số
  gốc không được in, nên 4 run này có thể là phần dễ nhất của một tập
  lớn hơn. Tương tự 4/4 xóa cả hai ánh xạ chỉ cho cận dưới 47,29%.
- **Hàng địa chỉ cuối gần như không chứa gì ở chế độ learning rate
  cao.** Zero chúng chỉ gỡ 0,3 điểm trong 95,1 điểm attack success,
  tức 3/951 ≈ 0,32% ánh xạ theo mô hình tín hiệu tuyến tính đồ chơi;
  khôi phục toàn bảng gỡ nhiều hơn đúng 317x số điểm. Đây là một run
  duy nhất, không mẫu số prompt, nên 95,1% và 94,8% không kiểm chứng
  được độ nhiễu — nhưng khoảng cách 0,3 so với 95,1 điểm quá lớn để
  là nhiễu.
- **Hai chế độ ghi cho hai đáp án trái ngược.** Ghi giới hạn trong
  hàng địa chỉ gỡ được 98,3–100 điểm (dư tối đa 1,7 điểm trên nền
  100), trong khi ghi thường ở learning rate cao để lại 94,8%. Địa
  chỉ xác định ràng buộc đường đọc, không ràng buộc đường ghi: cùng
  một cơ chế truy xuất, nơi thông tin thật sự nằm phụ thuộc hoàn toàn
  vào cách huấn luyện. Khoảng 98,3–100 là trung bình theo mô hình,
  nên run tệ nhất trong một mô hình có thể thấp hơn 98,3 mà abstract
  không cho thấy.
- **8 hàng chung là bẫy xóa lan.** Zero toàn địa chỉ cũ xóa cả ánh xạ
  mới 4/4 run; khôi phục chỉ hàng riêng giữ ánh xạ mới 4/4 và hạ ánh
  xạ cũ xuống ≤1/1.024 ≈ 0,098% (khoảng Wilson 95% tới 0,551%). Nhưng
  abstract không in số hàng riêng, nên 8 hàng chung là 100% địa chỉ
  (0 hàng riêng), 50% (8 hàng riêng) hay 12,5% (56 hàng riêng) đều
  tương thích — mức chồng chéo thật không khôi phục được.
- **Ba số perplexity, ba đại lượng khác nhau.** Bypass bộ nhớ native
  +21,49% (≈0,1947 nats/token) đo mức mô hình dựa vào bộ nhớ; +8,0%
  và +7,1% (≈0,0770 và 0,0686 nats/token) đo thiệt hại sạch ở learning
  rate bảng cao nhất trên mô hình gắn thêm. Tỉ lệ 2149/800 ≈ 2,69x và
  2149/710 ≈ 3,03x không so sánh được trực tiếp vì tử số và mẫu số đo
  hai thứ khác nhau trên hai loại checkpoint khác nhau.
- **512 bước vắng mặt không có điều kiện đi kèm.** Nếu 512 bước là
  512 lần thử độc lập, rule of three cho trần tái xuất ~3/512 ≈
  0,586%/bước, nhưng các bước tối ưu không độc lập và abstract không
  in dữ liệu/learning rate/tần suất kiểm tra trong 512 bước đó — vắng
  mặt ở bước 512 khác vắng mặt liên tục, và "trong điều kiện đã kiểm
  tra" là toàn bộ nội dung của tuyên bố độ bền.
- **Quy mô và nhiệm vụ đều hẹp.** Năm kích thước mô hình 388M–1,5B
  (span 1500/388 ≈ 3,87x), tất cả ≤1,5B, nhiệm vụ là continuation một
  token của chuỗi hiếm — trường hợp dễ nhất cho xóa chọn lọc vì ánh xạ
  không chia sẻ ngữ nghĩa với phần còn lại. Xóa chọn lọc cần hai điều
  kiện (gỡ mục tiêu + giữ phần còn lại) và chỉ assay hàng chung kiểm
  tra cả hai cùng lúc; các assay còn lại mỗi cái đo một phía.

## Chạy

```bash
python3 -m unittest -v   # 16 test
python3 benchmark.py     # 6 bảng kiểm chứng
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact-arithmetic (Fraction) audit of the conditional-memory deletion
abstract (arXiv:2612.46491). Findings: 0/10 reverse-swap transfers only
bounds the true transfer rate below 25.89% (one-sided 95%), and 0/4
eligible native runs below 52.71% with the eligibility denominator
unprinted; final-row zeroing removes 0.3 of 95.1 attack-success points
(3/951 ~0.32% under a linear toy) while whole-table restoration
removes 317x more points, in a single run; row-confined writes remove
98.3-100 points, so where the mapping lives depends entirely on the
training regime, not the deterministic address; 8 shared rows make
full-address zeroing erase both mappings 4/4 (lower bound 47.29%),
while exclusive-row restore leaves at most 1/1024 hits (Wilson upper
0.551%), with the exclusive-row count unprinted so the overlap share
is unrecoverable; the +21.49% bypass perplexity rise and the
+8.0%/+7.1% clean-damage rises measure different quantities on
different checkpoints; 512-step durability carries no printed
conditions; all five models are <=1.5B on rare-string single-token
continuations, and only the shared-row assay tests removal and
preservation together.
