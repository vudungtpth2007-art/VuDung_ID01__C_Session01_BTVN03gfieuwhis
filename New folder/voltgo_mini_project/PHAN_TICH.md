# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** [Điền họ tên sinh viên]
- **Lớp:** [Điền tên lớp]
- **Link repository:** [Điền link GitHub repository]
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** AMD Ryzen 5 8540U w/ Radeon 740M Graphics, Windows 11 (10.0.26300), Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue` O(1), `dequeue` O(1), `size` O(1), kiểm tra trùng O(n) | Giữ đúng thứ tự vào trước ra trước (FIFO), thêm cuối và lấy đầu đều O(1), đáp ứng ràng buộc tự cài bằng `Node` | `list` với `pop(0)` vì phải dịch toàn bộ phần tử còn lại mất O(n); `dict`/`set` vì bị cấm theo C-03 |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe` O(1) | Tách riêng hai hàng FIFO giúp lấy xe đầu mỗi mức và chống bỏ đói xe thường chỉ bằng so sánh biến đếm | Một danh sách gộp hoặc heap vì phải sắp xếp/duyệt lại hoặc khó giữ quy tắc gọi 3 ưu tiên – 1 thường đơn giản trong O(1) |
| Xe rời hàng chờ (FR-07) | Duyệt liên kết trên `LinkedQueue` (`roi_hang`) | `roi_hang` O(n) | Tìm node đầu tiên khớp biển số và gỡ khỏi chuỗi liên kết tại chỗ, đảm bảo cập nhật đúng `head`, `tail`, `_size` | Tạo lại hàng mới cho mọi lần rời hàng vì tốn thêm bộ nhớ O(n) và dư thừa; `dict`/`set` vì bị cấm theo C-03 |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich` O(n) (kiểm tra trùng), `huy_lich` O(n), `hoan_tac`/`lam_lai` thao tác đỉnh O(1) (`insert`/`pop` trên `ds_lich` O(n)) | Ngăn xếp phù hợp tự nhiên với LIFO của Undo/Redo; lưu `(huy, bien_so, vi_tri)` giúp khôi phục đúng vị trí ban đầu | Một `list` dùng làm lịch sử mà không tách rõ hai ngăn xếp dễ rối logic khi hoàn tác/làm lại nhiều bước; `dict` không giữ thứ tự thao tác LIFO trực tiếp |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` O(1), tự loại xe cũ nhất khi đầy O(1) | Giới hạn cố định 5 phần tử, tự giữ thứ tự cũ trước – mới sau mà không cần code cắt mảng thủ công | `list` cắt `[-5:]` hoặc `pop(0)` mỗi lần thêm vì phải dịch phần tử hoặc cấp phát list mới |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc giá `[(dinh_muc, don_gia), ...]` | O(k) với k là số bậc giá (tối đa 3–vài bậc) | Đáp ứng đúng yêu cầu FR-08, mã ngắn gọn, tổng quát với mọi bảng giá kết thúc bằng `(None, don_gia)` | Vòng lặp `for`/`while`, comprehension, `sum`/`map`/`reduce` vì đề bài cấm trực tiếp |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo một `Node` mới và cập nhật trực tiếp con trỏ `tail` (hoặc cả `head` khi rỗng). |
| LinkedQueue.dequeue | O(1) | Chỉ đọc và dịch con trỏ `head` sang node kế tiếp (và đặt `tail = None` nếu hết node). |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất phải duyệt qua toàn bộ n node từ `head` đến `tail` để tìm giá trị cần bỏ. |
| LichSac.huy_lich | O(n) | `ds_lich.index()` và `ds_lich.pop(vi_tri)` đều phải duyệt/dịch tối đa n phần tử trong `list`. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | `push`/`pop` trên hai ngăn xếp là O(1), nhưng `ds_lich.insert(vi_tri, bien_so)` phải dịch tối đa n phần tử về sau. |
| TramSac.xe_den | O(n) | Bước kiểm tra biển số trùng phải duyệt qua các xe hiện có trong hai hàng chờ. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, so sánh biến đếm `_lien_tiep`, gọi `dequeue()` và `deque.append()`, tất cả đều O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
       n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
   20000 |             35.4 |              6.1 |        1.7
   40000 |            143.0 |             11.5 |        2.9
   80000 |            571.7 |             16.8 |        4.7
```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi `n` tăng gấp đôi (20.000 → 40.000 → 80.000), `list.pop(0)` tăng khoảng **4 lần** mỗi bước (35,4 → 143,0 → 571,7 ms) vì mỗi lần `pop(0)` phải dịch toàn bộ phần tử còn lại mất O(n), nên lấy hết `n` phần tử có tổng chi phí **O(n²)**. Trong khi đó, `LinkedQueue.dequeue()` tăng gần tuyến tính (**1,89×** rồi **1,46×**: 6,1 → 11,5 → 16,8 ms) và `collections.deque.popleft()` cũng tăng gần tuyến tính (**1,71×** rồi **1,62×**: 1,7 → 2,9 → 4,7 ms), vì mỗi thao tác lấy đầu của cả hai đều là **O(1)** nên tổng chi phí là **O(n)**. `deque` nhanh hơn `LinkedQueue` khoảng 3,5–4 lần do được cài bằng C theo khối bộ nhớ liên tiếp (ít chi phí tạo đối tượng Python và thân thiện bộ nhớ đệm CPU hơn). Với VoltGo trong bài học/mô phỏng cấu trúc dữ liệu, `LinkedQueue` đáp ứng đúng yêu cầu tự cài O(1) và ràng buộc không dùng `list`/`deque`; còn trong sản phẩm thực tế không bị ràng buộc tự cài, nên dùng `collections.deque`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt một lượt cộng dồn `phien["kwh"]`, không sửa danh sách đầu vào; trả `0` khi rỗng (`[{"kwh": 10}, {"kwh": 25}, {"kwh": 0}]` → `35`). |
| ai_bo_phien_xong | Sai | O(n²) | Vừa duyệt vừa gọi `ds_phien.remove(phien)` nên (1) làm biến đổi trực tiếp danh sách đầu vào, (2) bỏ sót phần tử khi có hai phiên `"xong"` liền kề (dịch chỉ số khi đang lặp), và (3) tốn O(n²) do `remove()` tìm/dịch phần tử mỗi lần. |
| ai_dem_luot | Đúng về kết quả nhưng kém hiệu năng | O(n²) | Trả đúng thứ tự xuất hiện đầu tiên và số lượt, nhưng mỗi vòng lặp lại dựng list `[cap[0] for cap in ket_qua]`, kiểm tra `in`, và gọi `ds_bien_so.count(bs)` mất O(n), làm tổng chi phí thành O(n²) khi nhiều biển số khác nhau. |
