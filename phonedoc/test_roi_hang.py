"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("M1")
    q.enqueue("M2")
    q.enqueue("M3")

    ket_qua = q.roi_hang("M3")
    assert ket_qua is True
    assert q.size() == 2

    # Thêm máy mới để kiểm tra tail được cập nhật đúng
    q.enqueue("M4")
    assert q.size() == 3
    assert q.to_list() == ["M1", "M2", "M4"]

    # Kiểm tra lại thứ tự bằng dequeue để bắt lỗi liên kết
    assert q.dequeue() == "M1"
    assert q.dequeue() == "M2"
    assert q.dequeue() == "M4"
    assert q.size() == 0


def test_roi_may_dau_hang():
    q = LinkedQueue()
    q.enqueue("M1")
    q.enqueue("M2")

    ket_qua = q.roi_hang("M1")
    assert ket_qua is True
    assert q.size() == 1

    may_tiep = q.dequeue()
    assert may_tiep == "M2"
    assert q.size() == 0