"""Phần 1 (AI-0): bộ test trường hợp biên cho LinkedQueue, LinkedStack và LichSac (FR-04).

Kiểm tra kết quả bằng assert và kiểm tra ngoại lệ bằng try/except.
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_lay_het_them_lai():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0

    # Lấy phần tử ở hàng đợi rỗng phải báo IndexError đúng thông báo
    co_loi = False
    try:
        q.dequeue()
    except IndexError as error:
        assert str(error) == "hàng đợi rỗng"
        co_loi = True
    assert co_loi

    # Một phần tử: lấy ra hết thì head và tail phải về None
    q.enqueue("A")
    assert q.size() == 1 and q.peek() == "A"
    assert q.head is q.tail
    assert q.dequeue() == "A"
    assert q.is_empty() is True and q.size() == 0
    assert q.head is None and q.tail is None

    # Thêm lại sau khi đã lấy hết
    q.enqueue("B")
    q.enqueue("C")
    assert q.to_list() == ["B", "C"]
    assert q.head.value == "B" and q.tail.value == "C" and q.size() == 2


def test_queue_roi_hang_dau_cuoi_duy_nhat():
    # Hàng rỗng
    q_rong = LinkedQueue()
    assert q_rong.roi_hang("X") is False
    assert q_rong.size() == 0 and q_rong.head is None and q_rong.tail is None

    # Rời hàng khi chỉ có 1 phần tử duy nhất
    q1 = LinkedQueue()
    q1.enqueue("A")
    assert q1.roi_hang("A") is True
    assert q1.is_empty() is True and q1.size() == 0
    assert q1.head is None and q1.tail is None
    q1.enqueue("B")
    assert q1.to_list() == ["B"] and q1.head is q1.tail

    # Rời hàng ở đầu và ở cuối, kiểm tra tail cập nhật đúng khi thêm tiếp
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C"] and q.size() == 2 and q.head.value == "B"

    assert q.roi_hang("C") is True
    assert q.to_list() == ["B"] and q.size() == 1 and q.tail.value == "B"
    q.enqueue("D")
    assert q.to_list() == ["B", "D"] and q.tail.value == "D" and q.size() == 2


def test_queue_roi_hang_khong_co_va_trung():
    q = LinkedQueue()
    for x in ["A", "B", "A"]:
        q.enqueue(x)
    assert q.roi_hang("Z") is False
    assert q.to_list() == ["A", "B", "A"] and q.size() == 3

    # Chỉ bỏ node đầu tiên khớp giá trị
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A"] and q.size() == 2


def test_stack_rong_mot_phan_tu_va_clear():
    s = LinkedStack()
    assert s.is_empty() is True and s.size() == 0

    for ham in (s.pop, s.peek):
        co_loi = False
        try:
            ham()
        except IndexError as error:
            assert str(error) == "ngăn xếp rỗng"
            co_loi = True
        assert co_loi

    # Một phần tử: peek không lấy ra, pop lấy ra hết rồi thêm lại
    s.push(10)
    assert s.peek() == 10 and s.size() == 1
    assert s.pop() == 10
    assert s.is_empty() is True and s.size() == 0 and s.head is None

    # clear đưa về rỗng trong O(1)
    s.push(1)
    s.push(2)
    s.clear()
    assert s.is_empty() is True and s.size() == 0 and s.head is None
    s.push(9)
    assert s.peek() == 9 and s.size() == 1


def test_lich_dat_trung_va_huy_khong_co():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    co_loi = False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError as error:
        assert str(error) == "Xe đã có lịch sạc"
        co_loi = True
    assert co_loi
    assert lich.ds_lich == ["51K-111.11"]


def test_lich_hoan_tac_huy_giu_dung_vi_tri():
    lich = LichSac()
    for bs in ["51K-111.11", "51K-222.22", "51K-333.33"]:
        lich.dat_lich(bs)

    # Huỷ phần tử ở giữa rồi hoàn tác phải trả về đúng vị trí cũ
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại việc huỷ phần tử ở giữa
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Huỷ phần tử cuối rồi hoàn tác
    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]


def test_lich_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11"]

    # Thao tác thất bại (huỷ xe không có, đặt trùng) không làm mất nhánh làm lại
    assert lich.huy_lich("51K-999.99") is False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError:
        pass

    # Thao tác mới thành công phải xoá sạch _lam_lai
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]


def test_lich_hoan_tac_va_lam_lai_nhieu_buoc():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.huy_lich("51K-111.11")

    assert lich.hoan_tac() == "51K-111.11"
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.hoan_tac() is None
    assert lich.ds_lich == []

    assert lich.lam_lai() == "51K-111.11"
    assert lich.lam_lai() == "51K-222.22"
    assert lich.lam_lai() == "51K-111.11"
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-222.22"]
