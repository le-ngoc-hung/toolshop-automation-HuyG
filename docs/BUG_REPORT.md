# Báo cáo lỗi Toolshop

Ngày kiểm tra: 10/12/2026. Phạm vi đã chạy: smoke và hai Examples BDD trên cùng mã nguồn. PROD: 9 passed trên Chromium/Firefox/WebKit. BUGGY Chromium: 1 passed, 2 failed sau 1 rerun. Hai test thất bại dưới đây chứng minh cùng một hiện tượng và chỉ tính một lỗi. Chưa đạt yêu cầu tối thiểu năm lỗi độc lập; cần chạy suite UI/API của nhóm sau khi merge.

## BUG 001 Tiền dòng trong giỏ bằng không

- Chức năng: thêm sản phẩm vào giỏ và tính tiền.
- Môi trường PROD: https://practicesoftwaretesting.com, API https://api.practicesoftwaretesting.com, ROUTE_PREFIX rỗng.
- Môi trường BUGGY: https://with-bugs.practicesoftwaretesting.com, API https://api-with-bugs.practicesoftwaretesting.com, ROUTE_PREFIX=/#.
- Trình duyệt: Chromium, Playwright 1.64.1, Python 3.12.10, Windows 11.
- Tiền điều kiện: context mới, giỏ trống, sản phẩm có sẵn.
- Bước tái hiện: mở catalogue; tìm hammer; mở Claw Hammer; ghi đơn giá 11.48; nhập số lượng 3; thêm vào giỏ; mở giỏ.
- Mong đợi: đúng tên, số lượng 3, tiền dòng 34.44 và tổng tương ứng.
- Thực tế: đúng tên và số lượng nhưng tiền dòng hiển thị `$00.00`, vẫn không đổi sau 15 giây chờ assertion và tái hiện ở lần rerun. Test dừng tại tiền dòng nên chưa kết luận riêng về tổng.
- Ca đối chứng: tìm pliers, Combination Pliers, số lượng 1, đơn giá 14.15; BUGGY cũng hiển thị tiền dòng `$00.00`. Gộp chung BUG-001, chưa khẳng định nguyên nhân mã nguồn bên ứng dụng.
- Test phát hiện: `tests/bdd/test_shopping_bdd.py::test_search_and_add_a_product_computes_correct_cart_amounts` với hai Examples chromium-hammer-Claw Hammer-3 và chromium-pliers-Combination Pliers-1. Cả hai xanh trên PROD.
- HTML local: `report-prod-final.html` và `report-buggy-final.html` (không commit báo cáo tự sinh).
- Trace local: `test-results/buggy-final/tests-bdd-test-shopping-bdd-py-test-search-and-add-a-product-computes-correct-cart-amounts-chromium-hammer-claw-hammer-3-retry1/trace.zip`.
- CI Docker: [run 48549769421](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/runs/48549769421) đã có ba job chính xanh và job BUGGY thất bại, artifact report-buggy 15.5 MB chứa HTML/ảnh/trace. Chi tiết giá bên trên thuộc lượt public local; xem report Docker để đối chiếu.

![Giỏ BUGGY hiển thị tiền dòng bằng không](evidence/BUG-001-cart-line-zero.png)

## Các vấn đề môi trường đã xử lý

- `py -3.12` trỏ sai đường dẫn: tạo venv bằng Python 3.12.10 thực tế. Không phải lỗi Toolshop.
- execnet/xdist lỗi Unicode với đường dẫn tiếng Việt: đặt PYTHONUTF8=1. Không phải lỗi Toolshop.
- pytest-bdd chưa tham số hóa browser nếu chỉ gọi fixture gián tiếp: thêm usefixtures(browser_name), collect đủ 9 lượt và chạy xanh trên PROD. Đây là chỉnh sửa test, không tính vào lỗi ứng dụng.

## Phần cần bổ sung sau tích hợp

Cần ít nhất bốn lỗi khác, mỗi lỗi phải có test xanh PROD/đỏ BUGGY, bước tái hiện và ảnh/trace. Nhờ người 1 xác minh UI, người 2 xác minh API; người 3 tổng hợp và gộp lỗi cùng nguyên nhân. Không tạo sẵn bốn lỗi chưa có bằng chứng.
