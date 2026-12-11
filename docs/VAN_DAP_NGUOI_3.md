# Chuẩn bị vấn đáp người 3

Phần phụ trách: CI, BDD và tổng hợp báo cáo lỗi. Dùng hai đoạn dưới để tự luyện giải thích từng dòng trong khoảng hai phút mỗi đoạn; mở file thật và đối chiếu, không học thuộc kết quả không hiểu.

## Đoạn 1 Matrix CI và lưu bằng chứng

Trong `.github/workflows/ci.yml`, bắt đầu từ `strategy` rồi tới bước Run full suite và upload-artifact:

- `matrix.browser` tạo ba job độc lập cho Chromium, Firefox và WebKit. Mỗi job dựng Toolshop Docker và cài browser tương ứng.
- `fail-fast: false` cho hai browser còn lại tiếp tục khi một job thất bại, để biết lỗi chỉ xảy ra trên một engine hay nhiều engine.
- `pytest --browser ...` chọn engine. Không có `-m smoke`, nên chạy toàn bộ suite.
- `-n 2` tạo hai worker, cân bằng thời gian chạy với tài nguyên runner và Docker; không mặc định -n auto.
- `--reruns 1` ở job PROD thử lại một lần nếu test thất bại. Lỗi vẫn có ở cả hai lần phải đọc nguyên nhân; lặp lại không tự chứng minh đó là lỗi ứng dụng.
- `--tracing retain-on-failure` và `--screenshot only-on-failure` giữ bằng chứng lỗi. Các file này nằm trong artifact, không commit test-results vào repo.
- `--html` và `--self-contained-html` tạo báo cáo HTML có thể tải về mở độc lập.
- Upload có `if: always()` để vẫn chạy khi pytest trả exit code 1. Tên artifact riêng tránh đè báo cáo browser khác.
- Job BUGGY đổi SPRINT và ROUTE_PREFIX, giữ cùng suite, bỏ rerun test theo mẫu Sprint 3. `continue-on-error: true` cho phép workflow tổng thành công nhưng bước test vẫn đỏ và cần xem; không coi BUGGY đỏ do setup hỏng là đã đạt yêu cầu phát hiện lỗi.

Câu hỏi tự trả lời: Vì sao job BUGGY không là required check? Vì sao workflow xanh chưa đủ chứng minh bài hoàn tất? Khi setup chết trước pytest thì có chắc có HTML không?

## Đoạn 2 Step BDD tính tiền mong đợi

Trong `tests/bdd/test_shopping_bdd.py`, giải thích step `add_quantity` và `line_amount`:

- Decorator `@when(parsers.parse(...), target_fixture="expected_amount")` nhận quantity kiểu int từ câu trong feature và cho step sau dùng giá trị trả về như fixture.
- `product.price()` đọc giá đang hiển thị qua Page Object. Không cố định giá 14.15 vào test vì dữ liệu giữa môi trường có thể khác nhau.
- `Decimal(str(...))` chuyển giá sang số thập phân để tính tiền; tránh cộng/nhân tiền trực tiếp bằng float.
- `product.add_to_cart(quantity)` thực hiện thao tác qua Page Object, không khai báo locator trong step.
- `expect(product.cart_quantity).to_have_text(...)` chờ badge phản ánh lượng thêm; không sleep và không mở giỏ trước khi ứng dụng cập nhật.
- Trả đơn giá nhân số lượng, giữ expected độc lập với tiền dòng trong giỏ; nếu lấy expected từ chính tiền dòng thì có thể tự so sánh lỗi với lỗi.
- Step `line_amount` chờ đúng một dòng, assertion text tự chờ tới timeout và kiểm toàn bộ số tiền. Dấu chấm được escape trong regex. Sau đó đối chiếu giá trị Decimal.
- `usefixtures("browser_name")` ở module giúp pytest-bdd tham số hóa browser khi chọn nhiều engine; thiếu nó từng khiến BDD không được nhân đủ browser.

## Trình bày một lỗi có bằng chứng

BUG-001: đơn giá 14.15, số lượng 2, mong tiền dòng 28.30; BUGGY hiển thị $00.00 nhưng tổng $28.30. Test cart và hai Examples BDD cùng bắt hiện tượng này nên chỉ tính một lỗi. Mở ảnh và trace của run 48591996363, giải thích bước đã chờ badge và vì sao không hard-code giá.

BUG-005: hàng đã vào giỏ nhưng toast báo Oeps, something went wrong. Chỉ kiểm toast hiển thị sẽ bỏ sót; phải kiểm đúng nội dung thành công. Ảnh cuối test có thể không còn toast, vì vậy dùng trace tab Log và ghi đúng nội dung đã xuất hiện.

Đối chiếu [BUG_REPORT](BUG_REPORT.md) và [CHECKLIST](FINAL_CHECKLIST.md). Không nhận là đã sửa lỗi ứng dụng: nhóm viết test và báo cáo lỗi trên ứng dụng thực hành có sẵn.

Docker Hub 502 xảy ra trước pytest: up.sh retry startup tối đa ba lần với backoff 5/10 giây. Phân biệt retry hạ tầng này với rerun test; không dùng retry để che lỗi nghiệp vụ.
