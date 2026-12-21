"""Phần 1 (AI-0): bộ kiểm thử đơn vị cho ctdl.py và lich_sac.py.
Chỉ dùng assert và try/except (không dùng pytest.raises).
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_loi():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None
    assert q.to_list() == []
    assert q.roi_hang("A") is False

    # dequeue trên hàng rỗng phải báo đúng IndexError
    da_bao_loi = False
    try:
        q.dequeue()
    except IndexError as err:
        da_bao_loi = str(err) == "hàng đợi rỗng"
    assert da_bao_loi is True

    # peek trên hàng rỗng phải báo đúng IndexError
    da_bao_loi = False
    try:
        q.peek()
    except IndexError as err:
        da_bao_loi = str(err) == "hàng đợi rỗng"
    assert da_bao_loi is True


def test_queue_mot_phan_tu_va_them_lai():
    q = LinkedQueue()
    q.enqueue("X")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "X"
    assert q.head is q.tail

    assert q.dequeue() == "X"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None

    # Lấy hết rồi thêm lại phải hoạt động đúng cả head, tail, size
    q.enqueue("Y")
    q.enqueue("Z")
    assert q.size() == 2
    assert q.to_list() == ["Y", "Z"]
    assert q.head.value == "Y"
    assert q.tail.value == "Z"
    assert q.dequeue() == "Y"
    assert q.dequeue() == "Z"
    assert q.head is None and q.tail is None and q.size() == 0


def test_queue_roi_hang_cac_vi_tri():
    # Xoá phần tử duy nhất
    q1 = LinkedQueue()
    q1.enqueue("A")
    assert q1.roi_hang("A") is True
    assert q1.is_empty() is True
    assert q1.size() == 0
    assert q1.head is None and q1.tail is None
    q1.enqueue("B")
    assert q1.to_list() == ["B"]
    assert q1.tail.value == "B" and q1.size() == 1

    # Xoá ở đầu hàng
    q2 = LinkedQueue()
    for x in ["A", "B", "C"]:
        q2.enqueue(x)
    assert q2.roi_hang("A") is True
    assert q2.to_list() == ["B", "C"]
    assert q2.size() == 2
    assert q2.head.value == "B" and q2.tail.value == "C"

    # Xoá ở giữa hàng
    q3 = LinkedQueue()
    for x in ["A", "B", "C"]:
        q3.enqueue(x)
    assert q3.roi_hang("B") is True
    assert q3.to_list() == ["A", "C"]
    assert q3.size() == 2
    assert q3.head.value == "A" and q3.tail.value == "C"

    # Xoá ở cuối hàng rồi thêm tiếp để kiểm tra cập nhật tail
    q4 = LinkedQueue()
    for x in ["A", "B", "C"]:
        q4.enqueue(x)
    assert q4.roi_hang("C") is True
    assert q4.to_list() == ["A", "B"]
    assert q4.size() == 2
    assert q4.head.value == "A" and q4.tail.value == "B"
    q4.enqueue("D")
    assert q4.to_list() == ["A", "B", "D"]
    assert q4.size() == 3
    assert q4.tail.value == "D"

    # Không tìm thấy và chỉ xoá lần xuất hiện đầu tiên
    assert q4.roi_hang("KHONG_CO") is False
    assert q4.to_list() == ["A", "B", "D"]
    assert q4.size() == 3

    q5 = LinkedQueue()
    for x in ["A", "B", "A", "C"]:
        q5.enqueue(x)
    assert q5.roi_hang("A") is True
    assert q5.to_list() == ["B", "A", "C"]
    assert q5.size() == 3


def test_stack_rong_va_loi():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    da_bao_loi = False
    try:
        s.pop()
    except IndexError as err:
        da_bao_loi = str(err) == "ngăn xếp rỗng"
    assert da_bao_loi is True

    da_bao_loi = False
    try:
        s.peek()
    except IndexError as err:
        da_bao_loi = str(err) == "ngăn xếp rỗng"
    assert da_bao_loi is True


def test_stack_lifo_va_clear():
    s = LinkedStack()
    s.push(10)
    assert s.size() == 1
    assert s.peek() == 10
    assert s.size() == 1  # peek không được lấy phần tử ra

    s.push(20)
    s.push(30)
    assert s.size() == 3
    assert s.pop() == 30
    assert s.peek() == 20
    assert s.size() == 2

    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    assert s.head is None

    # Sau clear vẫn push/pop bình thường và pop khi rỗng báo lỗi
    da_bao_loi = False
    try:
        s.pop()
    except IndexError:
        da_bao_loi = True
    assert da_bao_loi is True

    s.push(99)
    assert s.size() == 1
    assert s.pop() == 99
    assert s.is_empty() is True


def test_lich_sac_rong_va_trung_bien_so():
    lich = LichSac()
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-000.00") is False

    lich.dat_lich("51K-111.11")
    da_bao_loi = False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError as err:
        da_bao_loi = str(err) == "Xe đã có lịch sạc"
    assert da_bao_loi is True
    assert lich.ds_lich == ["51K-111.11"]

    # Thao tác đặt trùng bị lỗi không được ghi vào lịch sử hoàn tác
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None


def test_lich_sac_hoan_tac_huy_dung_vi_tri():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    # Huỷ ở đầu
    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == ["51K-222.22", "51K-333.33"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Huỷ ở giữa
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Huỷ ở cuối rồi làm lại
    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]
    assert lich.lam_lai() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại (huỷ xe không có / đặt xe trùng) không làm mất _lam_lai
    assert lich.huy_lich("99Z-999.99") is False
    da_bao_loi = False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError:
        da_bao_loi = True
    assert da_bao_loi is True

    # Làm lại vẫn còn sau các thao tác lỗi
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]

    # Hoàn tác rồi đặt lịch mới thành công -> mất khả năng làm lại
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác rồi huỷ lịch thành công -> mất khả năng làm lại
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []


def test_lich_sac_chuoi_hoan_tac_va_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.huy_lich("51K-111.11") is True

    # Hoàn tác toàn bộ 3 thao tác
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None

    # Làm lại toàn bộ 3 thao tác
    assert lich.lam_lai() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.lam_lai() == "51K-111.11"
    assert lich.ds_lich == ["51K-222.22"]
    assert lich.lam_lai() is None
