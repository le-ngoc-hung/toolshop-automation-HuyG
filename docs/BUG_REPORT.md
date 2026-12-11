# Báo cáo lỗi Toolshop sau tích hợp

Báo cáo xác minh ngày 11/12/2026 từ [CI main run 48591996363](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/runs/48591996363), commit `1d1055b`. Cùng mã kiểm thử chạy trên hai cấu hình Docker: PROD (`SPRINT=sprint5`, ROUTE_PREFIX rỗng) và BUGGY (`SPRINT=sprint5-with-bugs`, ROUTE_PREFIX=/#). UI `http://localhost:4200`, API `http://localhost:8091`; image tag 2.5. Không suy rộng kết quả Docker thành kết quả site public.

| Môi trường | Kết quả |
| --- | --- |
| PROD Chromium | 36 passed |
| PROD Firefox | 36 passed |
| PROD WebKit | 36 passed |
| BUGGY Chromium | 14 failed, 21 passed, 1 error, 15 rerun |

Các kết quả trên là số ca sau tham số hóa của từng job. Báo cáo tổng hợp **7 hiện tượng lỗi độc lập theo nghiệp vụ và giao diện**, không xem 15 ca đỏ là 15 lỗi và không khẳng định nguyên nhân mã nguồn. Tất cả test phát hiện bảy lỗi đều có ca đối chứng Passed trong ba artifact PROD. Rerun không tự chứng minh lỗi thật; phân loại dựa thêm vào nội dung sai, ảnh và trace.

Bằng chứng ảnh sao chép từ artifact `report-buggy`; ngoại lệ BUG-005 dùng ảnh cửa sổ Trace Viewer và BUG-007 dùng ảnh JSON trích từ assertion. [Tóm tắt máy đọc được](evidence/ci-summary.json). Artifact lưu 14 ngày nên cần tải về trước khi hết hạn; ảnh và log chọn lọc được lưu lâu dài trong repo, HTML/trace tự sinh không commit.

## BUG-001 Tiền dòng trong giỏ bằng không

- **Feature:** Giỏ hàng.
- **Environment:** BUGGY Docker; đối chứng cùng test xanh PROD trong run nguồn.
- **Steps:** Mở catalogue; chọn Combination Pliers; ghi đơn giá; nhập số lượng 2; thêm vào giỏ; chờ badge 2; mở giỏ.
- **Expected:** Đơn giá 14.15 × 2 = 28.30; tiền dòng và tổng phải phản ánh số lượng.
- **Actual:** Tiền dòng $00.00 trong khi đơn giá $14.15, số lượng 2 và tổng $28.30. Assertion [0.0] khác [28.3].
- **Detected by:** `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity`.
- **Evidence:** [Ảnh](evidence/BUG-001.png), [assertion thật](evidence/BUG-001-assertion.txt), trace trong `report-buggy/test-results/tests-ui-test-cart-py-test-cart-line-price-equals-unit-price-times-quantity-chromium-retry1/trace.zip`.
- **Notes:** Hai Examples BDD có cùng hiện tượng, gộp vào BUG-001; không tính thêm lỗi tổng vì tổng trên ảnh đúng.

![BUG-001 bằng chứng](evidence/BUG-001.png)

## BUG-002 Đăng nhập rỗng báo sai loại lỗi

- **Feature:** Đăng nhập.
- **Environment:** BUGGY Docker; đối chứng cùng test xanh PROD trong run nguồn.
- **Steps:** Mở /auth/login theo route của môi trường; để trống email và mật khẩu; bấm Login.
- **Expected:** Hiển thị Email is required và Password is required tại các trường bắt buộc.
- **Actual:** Không tìm thấy email-error; giao diện hiển thị Invalid email or password khi hai trường đều trống.
- **Detected by:** `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors`.
- **Evidence:** [Ảnh](evidence/BUG-002.png), [assertion thật](evidence/BUG-002-assertion.txt), trace trong `report-buggy/test-results/tests-ui-test-auth-py-test-login-empty-form-shows-required-errors-chromium-retry1/trace.zip`.
- **Notes:** Ảnh và ARIA snapshot xác nhận thông báo sai loại; không chỉ dựa vào việc thiếu test id.

![BUG-002 bằng chứng](evidence/BUG-002.png)

## BUG-003 Lọc giá vẫn hiển thị sản phẩm vượt giới hạn

- **Feature:** Bộ lọc giá.
- **Environment:** BUGGY Docker; đối chứng cùng test xanh PROD trong run nguồn.
- **Steps:** Mở catalogue; focus tay nắm giá tối đa; bấm PageDown bốn lần; đợi phản hồi cuối và tên sản phẩm khớp dữ liệu phản hồi.
- **Expected:** aria-valuenow là 20 và mọi giá hiển thị không quá 20.
- **Actual:** Tay nắm đã về 20 nhưng danh sách giá chứa 48.41, lớn hơn giới hạn; ví dụ trong output [14.15, 12.01, 48.41, 14.24, 9.17, 13.41, ...].
- **Detected by:** `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20`.
- **Evidence:** [Ảnh](evidence/BUG-003.png), [assertion thật](evidence/BUG-003-assertion.txt), trace trong `report-buggy/test-results/tests-ui-test-filter-py-test-price-slider-max-20-shows-only-products-up-to-20-chromium-retry1/trace.zip`.
- **Notes:** Test đã chờ danh sách khớp phản hồi cuối trước khi đọc giá. Ảnh cho thấy tay nắm 20; log assertion chứng minh giá vượt 20.

![BUG-003 bằng chứng](evidence/BUG-003.png)

## BUG-004 Nhãn Contact sai chính tả

- **Feature:** Điều hướng.
- **Environment:** BUGGY Docker; đối chứng cùng test xanh PROD trong run nguồn.
- **Steps:** Mở catalogue; đọc nhãn liên kết Contact ở thanh điều hướng.
- **Expected:** Nhãn Contact đúng nội dung quy định trong test đối chứng PROD.
- **Actual:** Nhãn thực tế Contakt. Assertion mong Contact nhưng nhận Contakt.
- **Detected by:** `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly`.
- **Evidence:** [Ảnh](evidence/BUG-004.png), [assertion thật](evidence/BUG-004-assertion.txt), trace trong `report-buggy/test-results/tests-ui-test-navigation-py-test-header-labels-are-spelled-correctly-chromium-retry1/trace.zip`.
- **Notes:** Test dừng ở Contact nên chưa kết luận riêng về assertion nhãn Search; các lỗi chính tả khác trên cùng trang không tách thêm điểm.

![BUG-004 bằng chứng](evidence/BUG-004.png)

## BUG-005 Thêm hàng thành công nhưng báo thất bại

- **Feature:** Chi tiết sản phẩm.
- **Environment:** BUGGY Docker; đối chứng cùng test xanh PROD trong run nguồn.
- **Steps:** Mở Combination Pliers; bấm Add to cart một lần; quan sát toast và badge giỏ.
- **Expected:** Thông báo Product added to shopping cart. sau thao tác thêm hàng hợp lệ.
- **Actual:** Badge giỏ thành 1 nhưng toast là Oeps, something went wrong. Log ghi nhận toast khoảng 10 lần trước khi nó biến mất.
- **Detected by:** `tests/ui/test_product.py::test_product_add_to_cart_shows_success_message`.
- **Evidence:** [Ảnh](evidence/BUG-005-trace.jpg), [assertion thật](evidence/BUG-005-assertion.txt), trace trong `report-buggy/test-results/tests-ui-test-product-py-test-product-add-to-cart-shows-success-message-chromium-retry1/trace.zip`.
- **Notes:** Ảnh cuối test không còn toast vì toast tự tắt. Ảnh Trace Viewer tab Log và assertion.txt lưu đúng thông báo đã xuất hiện, không kết luận từ Actual value None cuối cùng.

![BUG-005 bằng chứng](evidence/BUG-005-trace.jpg)

## BUG-006 Thiếu thông báo không có kết quả tìm kiếm

- **Feature:** Tìm kiếm.
- **Environment:** BUGGY Docker; đối chứng cùng test xanh PROD trong run nguồn.
- **Steps:** Mở catalogue; tìm zzz-no-such-tool; đợi trạng thái sau tìm kiếm.
- **Expected:** Hiển thị There are no products found. và không còn thẻ sản phẩm.
- **Actual:** Không có thông báo no-results; ARIA snapshot có Searched for: zzz-no-such-tool và 0 products found for zzz-no-such-tool nhưng thiếu thông báo được quy định.
- **Detected by:** `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message`.
- **Evidence:** [Ảnh](evidence/BUG-006.png), [assertion thật](evidence/BUG-006-assertion.txt), trace trong `report-buggy/test-results/tests-ui-test-search-py-test-search-unknown-keyword-shows-no-results-message-chromium-retry1/trace.zip`.
- **Notes:** Mock danh sách rỗng cũng thiếu cùng thông báo nên gộp với BUG-006. Đây là sai khác thông báo/trải nghiệm theo yêu cầu đối chứng, không khẳng định việc trả 0 sản phẩm là sai.

![BUG-006 bằng chứng](evidence/BUG-006.png)

## BUG-007 API tìm wrench trả sản phẩm không liên quan

- **Feature:** API products/search.
- **Environment:** BUGGY Docker; đối chứng cùng test xanh PROD trong run nguồn.
- **Steps:** Gửi GET /products/search?q=wrench tới API của môi trường; đọc data và kiểm từng name sau khi chuẩn hóa chữ thường.
- **Expected:** Mọi tên trả về chứa wrench như cùng ca test xanh trên PROD.
- **Actual:** Tên trả về gồm Adjustable Wrench, Angled Spanner, Phillips Screwdriver, Circular Saw. Phillips Screwdriver và Circular Saw không phải kết quả phù hợp truy vấn.
- **Detected by:** `tests/api/test_toolshop_api.py::test_product_search_is_data_driven[wrench]`.
- **Evidence:** [Ảnh](evidence/BUG-007-api.jpg), [assertion thật](evidence/BUG-007-assertion.txt), [JSON trích xuất](evidence/BUG-007-api-search.json).
- **Notes:** Không chỉ dựa vào từ đồng nghĩa spanner: screwdriver và circular saw là bằng chứng không liên quan. Ảnh JSON là bản trích tên sản phẩm từ AssertionError thật; log đầy đủ ở BUG-007-assertion.txt. API test không có ảnh trang hoặc trace riêng.

![BUG-007 bằng chứng](evidence/BUG-007-api.jpg)

## Những ca đỏ không cộng thành lỗi mới

| Test / nhóm | Phân loại | Bằng chứng và quyết định |
| --- | --- | --- |
| Hai Examples BDD và test cart line price | Trùng BUG-001 | Cùng tiền dòng $00.00; tính một lần |
| Mock danh sách rỗng | Trùng BUG-006 | Cùng thiếu no-results; không cộng thêm |
| API cart add product | Khác môi trường | Fixture POST /carts nhận 404 Resource not found trước khi test thực thi; không tính lỗi giỏ thứ hai |
| Account logged in | Khác môi trường, cần kiểm tra fixture | Trang quay về Login; BUGGY có cách lưu phiên khác, storage_state không lưu sessionStorage. Không tính là lỗi tài khoản từ kết quả này |
| Continue shopping | Chưa đủ kết luận | Locator continue-shopping timeout 30s. Cần tìm nút tương đương/đối chiếu hành vi thủ công, không tính timeout là lỗi nghiệp vụ |
| Contact attachment | Chưa đủ kết luận | Đã chọn webmaster nhưng nhận Subject is required; cần đối chiếu giá trị subject/model và payload trước khi kết luận lỗi upload; không tính vào bảy lỗi |
| Register response privacy | Phát hiện bổ sung chưa cộng | Assertion xác nhận response có trường password. Chưa phân tích định dạng và mức độ lộ thông tin; không công bố giá trị credential/hash trong báo cáo, không tính vào bảy lỗi |

Các trường hợp chưa đủ kết luận vẫn giữ test và kết quả thật; không skip/xfail hoặc đổi assertion để làm BUGGY xanh. Người review cần tái hiện theo Steps và xem trace, đặc biệt BUG-006 là yêu cầu về thông báo chứ không phải lỗi số lượng kết quả.
