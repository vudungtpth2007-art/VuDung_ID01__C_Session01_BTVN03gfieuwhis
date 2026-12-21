# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Gemini) | [Điền link/xuất lịch sử cuộc trò chuyện nếu giảng viên yêu cầu] | Hỗ trợ hoàn thiện và kiểm thử `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, phân tích và sửa `ai_thong_ke.py` (FR-05 – FR-11). Lưu ý: sinh viên cần tự đọc hiểu toàn bộ mã Nhóm A (`ctdl.py`, `lich_sac.py`, `test_cua_toi.py`) do quy định AI-0 của môn học. |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"kwh": 10}, {"kwh": 25}, {"kwh": 0}]` → `35`; `[]` → `0` | Đúng yêu cầu tính tổng kWh mọi phiên, không sửa dữ liệu đầu vào, chạy O(n). (Ghi chú: giả định dữ liệu hợp lệ có khoá `"kwh"`.) |
| ai_bo_phien_xong | Sửa (thành `bo_phien_xong`) | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"}]` → bản AI trả `['51K-222.22', '51K-333.33']` (bỏ sót `51K-222.22`) và làm độ dài list gốc giảm còn 2; bản sửa `bo_phien_xong` trả `['51K-333.33']`, giữ nguyên list gốc (dài 3) | Bản AI sửa trực tiếp `ds_phien`, bỏ sót phiên `"xong"` đứng liền kề khi vừa lặp vừa `remove()`, và chạy O(n²). Bản sửa dùng list comprehension tạo list mới, giữ thứ tự, O(n). |
| ai_dem_luot | Loại bỏ | `["51K-111.11", "30A-222.22", "51K-111.11", "51K-333.33"]` → `[('51K-111.11', 2), ('30A-222.22', 1), ('51K-333.33', 1)]` | Dù kết quả đúng, mỗi vòng lặp tạo lại list khoá `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` gây chi phí O(n²), không phù hợp với dữ liệu lớn (khi được phép dùng `dict`/`Counter`, nên thay bằng bản O(n)). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Các trường hợp biên đã được dùng để kiểm chứng mã Phần 2 (FR-05 – FR-11):

1. **Chống bỏ đói xe thường khi hàng thường từng rỗng (`tram_sac.py` – `goi_xe`):** Nếu chỉ kiểm tra `self._lien_tiep == TOI_DA_UU_TIEN_LIEN_TIEP` thay vì `>=`, khi đã gọi liên tiếp 4 xe ưu tiên lúc hàng thường rỗng rồi mới có xe thường đến, xe thường sẽ không được gọi ngay. Đã dùng điều kiện `>=` và kiểm thử kịch bản 4 xe ưu tiên → 1 xe thường mới đến → gọi đúng xe thường trước xe ưu tiên thứ 5.
2. **Định dạng pin biên và đầu vào lạ (`tram_sac.py` – `xe_den`):** Kiểm tra `pin_text` với `"-1"`, `"101"`, `"15.5"`, `"abc"`, `""`, `"1_0"`, `True`, `15.5`, `None` đều báo đúng `ValueError("Pin phải là số nguyên từ 0 đến 100")`; biên `"0"`, `19` vào `uu_tien`, `"20"`, `"100"` vào `thuong`.
3. **Đệ quy bảng giá tuỳ chỉnh (`tien_sac.py` – `tien_sac`):** Kiểm tra AST xác nhận không có vòng lặp, comprehension, `sum`, `map`, `reduce`; kiểm thử `0`, `10`, `11`, `30`, `35` với bảng mặc định và bảng tuỳ chỉnh `[(5, 1000), (None, 2000)]` (`8` → `11000`), bảng 1 bậc `[(None, 5000)]` (`4` → `20000`).
4. **Menu chức năng 5–8 in dòng `Lịch sạc:` có điều kiện (`main.py`):** Kiểm tra với biển số sai ở chức năng 5/6 và đặt trùng ở chức năng 5 đều **không** in `Lịch sạc:`; huỷ biển số không có lịch ở chức năng 6 vẫn in `Lỗi: Không có lịch của xe này` kèm `Lịch sạc:`.
5. **Dữ liệu bẩn và lỗi liên tiếp trong menu:** Chạy kịch bản menu dài gồm `"abc"`, `""`, `"-1"`, `"11"`, biển số sai, pin sai, kWh `"0"`/`"201"`/`"abc"`, gọi xe khi rỗng, hoàn tác/làm lại khi rỗng: không phát sinh `Traceback`, thoát sạch khi nhập `"0"`.
