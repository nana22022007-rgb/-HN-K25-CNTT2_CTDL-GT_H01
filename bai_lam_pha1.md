# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:** Phạm Thị Na Na
- **Lớp:** HN-K25-CNTT1
- **Link repository:** https://github.com/nana22022007-rgb/-HN-K25-CNTT2_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):**windows
- **Phiên bản Python (gõ `python --version`):** python 3.14

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_may |O(n) |for i in range(len(ds_may)) chạy 1 vòng hết chiều dài của ds_may |
| loc_trung |O(n^2) |for may in ds_may từng cái may được duyệt sẽ phải chạy 1 vòng duyệt danh sách kết quả  |
| goi_het |O(n^2) |Duyệt danh sách ds_cho sau đó xóa ở vị trí đầu tiên thì phải dời hết các phần tử còn lại sang bên trái |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X] huy_bao_hanh
- [X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân
if len(ma) == 1: là sai. đúng phải là len(ma) <=1 vì giảm dần khi mà xuống 0 thì nó lại nhảy xuống trường hợp còn lại.
