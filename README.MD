# Toolshop automation nhóm 3

[![CI](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/workflows/ci.yml/badge.svg)](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/workflows/ci.yml)

Bộ kiểm thử Python, Playwright và Pytest của nhóm ba người. UI, API và BDD đã ghép vào main qua PR #2, #3, #4. Kết quả đối chứng Docker tại commit `1d1055b`: **36 passed mỗi job Chromium/Firefox/WebKit**; BUGGY Chromium **14 failed, 21 passed, 1 error, 15 rerun**. Báo cáo tổng hợp **7 lỗi có bằng chứng** và tách các ca trùng/khác môi trường/chưa đủ kết luận.

Nguồn kết quả: [Actions main run 48591996363](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/runs/48591996363), chạy lúc 23:22 ngày 10/12/2026 (GMT+7), tổng hợp ngày 11/12/2026. Kiểm tra thêm trên máy ngày 11/12: PROD public Chromium 36 passed; không trộn số liệu public và Docker khi ghi Actual của lỗi.

## 1 Phân công

| Thành viên | GitHub | Phạm vi |
| --- | --- | --- |
| Người 1 | le-ngoc-hung | Page Object, UI, mocking |
| Người 2 | Hieuoreki | Fixture, data-driven, API |
| Người 3 | huydz252 | CI, BDD, job BUGGY, tổng hợp README và báo cáo |

Các PR đã merge có CI: [#4 CI/BDD](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/pull/4), [#3 API](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/pull/3), [#2 UI](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/pull/2).

## 2 Cài đặt và chạy

### Windows PowerShell

```powershell
git clone https://github.com/le-ngoc-hung/toolshop-automation-HuyG.git
cd toolshop-automation-HuyG
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium firefox webkit
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
$env:PYTHONUTF8 = '1'
.\.venv\Scripts\python.exe -m pytest -m smoke -v
.\.venv\Scripts\python.exe -m pytest tests/bdd -v
.\.venv\Scripts\python.exe -m pytest -n 2 --reruns 1 --browser chromium --browser firefox --browser webkit --tracing retain-on-failure --screenshot only-on-failure --output=test-results/prod --html=report-prod.html --self-contained-html
```

Nếu launcher `py -3.12` trỏ tới Python đã bị di chuyển, dùng đường dẫn Python 3.12 thực tế với `& 'D:\python\3.12.10\python.exe' -m venv .venv`. `PYTHONUTF8=1` khắc phục lỗi execnet/xdist với đường dẫn tiếng Việt trên máy này.

Chạy BUGGY trong terminal khác để giữ riêng cấu hình và bằng chứng:

```powershell
$env:PYTHONUTF8 = '1'
$env:BASE_URL = 'https://with-bugs.practicesoftwaretesting.com'
$env:API_URL = 'https://api-with-bugs.practicesoftwaretesting.com'
$env:ROUTE_PREFIX = '/#'
.\.venv\Scripts\python.exe -m pytest -n 2 --browser chromium --tracing retain-on-failure --screenshot only-on-failure --output=test-results/buggy --html=report-buggy.html --self-contained-html
```

Nếu đã có `.env` từ trước, thêm `GITHUB_REPOSITORY_URL` theo `.env.example`; không ghi đè file đang dùng. CI cung cấp biến này cho cả PROD và BUGGY. Fixture dùng giá trị đó làm URL đích mong đợi của liên kết GitHub ở footer.

### macOS

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium firefox webkit
test -f .env || cp .env.example .env
python -m pytest -n 2 --reruns 1 --browser chromium --browser firefox --browser webkit --tracing retain-on-failure --screenshot only-on-failure --output=test-results/prod --html=report-prod.html --self-contained-html
BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX='/#' python -m pytest -n 2 --browser chromium --tracing retain-on-failure --screenshot only-on-failure --output=test-results/buggy --html=report-buggy.html --self-contained-html
```

### Docker cho CI hoặc máy có Docker

```bash
bash toolshop/start.sh
BASE_URL=http://localhost:4200 API_URL=http://localhost:8091 ROUTE_PREFIX='' python -m pytest -n 2 --reruns 1
# Dừng PROD trước khi chạy BUGGY vì dùng cùng cổng
docker compose -f toolshop/docker-compose.yml down -v
SPRINT=sprint5-with-bugs bash toolshop/start.sh
BASE_URL=http://localhost:4200 API_URL=http://localhost:8091 ROUTE_PREFIX='/#' python -m pytest -n 2
```

Windows dùng Git Bash để chạy start.sh và PowerShell để đặt biến môi trường tương ứng. Script seed lại dữ liệu mỗi lần chạy, chỉ dùng cho môi trường kiểm thử riêng. Máy hiện tại chưa có lệnh Docker nên kết quả local dùng site public; kết quả Docker phải kiểm tra trên Actions. Cấu hình Docker lấy từ nhánh `bai-giai` của repo lớp.

## 3 Bảng test case

Bảng dưới có **36 dòng**, khớp 36 node id trong artifact Chromium: 12 ca API (9 hàm sau tham số hóa), 22 ca UI gồm 3 ca route/mocking, 2 Examples BDD. Mỗi biến thể tham số là một dòng. Trong một lệnh chọn ba browser, 12 ca API chạy một lần và 24 ca UI/BDD chạy ba lần, tổng 84 lượt; CI có ba job độc lập nên mỗi job chạy lại cả 12 API, tổng 108 lượt. Không gọi 108 lượt là 108 test khác nhau.

| ID | Test | Chức năng và mô tả | Tiền điều kiện | Các bước | Input | Mong đợi |
| --- | --- | --- | --- | --- | --- | --- |
| TC-001 | `test_cart_add_product_preserves_quantity` | API cart: verify cart quantity persistence. | a new cart and a product are available. | Tạo giỏ; lấy product id; POST thêm hàng; GET giỏ | Sản phẩm lấy động; quantity=2 | one item with quantity two. |
| TC-002 | `test_invalid_or_protected_resource_returns_4xx[missing-product]` | API error: verify error contracts. | the request targets a protected or missing resource. | GET tài nguyên bảo vệ hoặc không tồn tại; kiểm status | /users/me →401; /products/does-not-exist →404; variant `missing-product` | the documented 4xx status is returned. |
| TC-003 | `test_invalid_or_protected_resource_returns_4xx[protected-profile]` | API error: verify error contracts. | the request targets a protected or missing resource. | GET tài nguyên bảo vệ hoặc không tồn tại; kiểm status | /users/me →401; /products/does-not-exist →404; variant `protected-profile` | the documented 4xx status is returned. |
| TC-004 | `test_product_search_is_data_driven[hammer]` | API search: verify product search filtering. | a keyword case comes from JSON. | Đọc keyword JSON; GET products/search; kiểm tên | data/search_keywords.json; variant `hammer` | every result contains the keyword. |
| TC-005 | `test_product_search_is_data_driven[pliers]` | API search: verify product search filtering. | a keyword case comes from JSON. | Đọc keyword JSON; GET products/search; kiểm tên | data/search_keywords.json; variant `pliers` | every result contains the keyword. |
| TC-006 | `test_product_search_is_data_driven[saw]` | API search: verify product search filtering. | a keyword case comes from JSON. | Đọc keyword JSON; GET products/search; kiểm tên | data/search_keywords.json; variant `saw` | every result contains the keyword. |
| TC-007 | `test_product_search_is_data_driven[wrench]` | API search: verify product search filtering. | a keyword case comes from JSON. | Đọc keyword JSON; GET products/search; kiểm tên | data/search_keywords.json; variant `wrench` | every result contains the keyword. |
| TC-008 | `test_products_response_has_pagination_and_product_shape` | API schema: verify GET /products JSON contract. | the API is reachable. | GET products?page=1; kiểm khóa phân trang và kiểu dữ liệu từng sản phẩm | page=1 | valid pagination and product fields. |
| TC-009 | `test_register_empty_body_returns_validation_errors` | API registration: verify required-field validation. | no registration fields are supplied. | POST users/register với body rỗng; kiểm lỗi field | {} | 422 with email and password errors. |
| TC-010 | `test_register_response_does_not_expose_password` | API privacy: verify registration response privacy. | a unique valid test user is submitted. | Tạo user duy nhất; POST register; kiểm response không có password | Email/mật khẩu test sinh riêng, không dùng tài khoản mẫu | success without password field. |
| TC-011 | `test_status_returns_toolshop` | API availability: verify API availability. | API is reachable. | GET /status | Không có body | Toolshop status. |
| TC-012 | `test_users_me_with_bearer_token_returns_own_profile` | API authentication: verify bearer authentication. | a unique test user has a valid bearer token. | Đăng ký/đăng nhập user riêng; GET users/me kèm bearer token | Token và email từ fixture | profile email matches the created user. |
| TC-013 | `test_search_and_add_a_product_computes_correct_cart_amounts[chromium-hammer-Claw Hammer-3]` | BDD shopping: search-to-cart. | fresh context and seeded products. | Tìm; mở chi tiết; ghi giá; thêm lượng; mở giỏ; kiểm tên/lượng/tiền | Examples: pliers/Combination Pliers/1 hoặc hammer/Claw Hammer/3; variant `chromium-hammer-Claw Hammer-3` | one row, correct name, quantity and monetary amounts. |
| TC-014 | `test_search_and_add_a_product_computes_correct_cart_amounts[chromium-pliers-Combination Pliers-1]` | BDD shopping: search-to-cart. | fresh context and seeded products. | Tìm; mở chi tiết; ghi giá; thêm lượng; mở giỏ; kiểm tên/lượng/tiền | Examples: pliers/Combination Pliers/1 hoặc hammer/Claw Hammer/3; variant `chromium-pliers-Combination Pliers-1` | one row, correct name, quantity and monetary amounts. |
| TC-015 | `test_login_empty_form_shows_required_errors[chromium]` | UI authentication: verify that both login fields are required. | the login form is open and both fields are empty. | Mở Login; để trống; submit | Email và password rỗng; variant `chromium` | the email and password fields each show a required-field error. |
| TC-016 | `test_login_unknown_email_shows_invalid_credentials[chromium]` | UI authentication: verify that login rejects an unknown email address. | the email address has no registered account. | Mở Login; nhập email không tồn tại/mật khẩu sai; submit | nobody-here@example.com; Wrong-Password-123; variant `chromium` | an invalid-credentials message appears and the login page stays open. |
| TC-017 | `test_cart_continue_shopping_returns_to_product_list[chromium]` | UI cart: verify that the shopper can return to the catalogue from the cart. | the cart contains one product. | Thêm 1 sản phẩm; mở giỏ; bấm Continue Shopping | Combination Pliers; quantity=1; variant `chromium` | the product list is visible after clicking Continue Shopping. |
| TC-018 | `test_cart_line_price_equals_unit_price_times_quantity[chromium]` | UI cart: verify that the cart calculates the line price correctly. | the cart is empty and Combination Pliers is available. | Mở sản phẩm; ghi đơn giá; thêm 2; chờ badge; mở giỏ | Combination Pliers; quantity=2; variant `chromium` | the line price equals the unit price times the quantity. |
| TC-019 | `test_catalogue_open_homepage_shows_products[chromium]` | UI catalogue: Verify that the catalogue displays products. | Toolshop is running. | Mở home; chờ danh sách | Giỏ/context mới; variant `chromium` | At least one product name is visible. |
| TC-020 | `test_account_logged_in_user_sees_own_name[chromium]` | UI account: verify that the account page recognizes the signed-in user. | the QA Bot account is signed in using saved browser state. | Nạp storage_state; mở account; kiểm tiêu đề/menu | User QA Bot riêng của session; variant `chromium` | the heading reads 'My account' and the user menu shows 'QA Bot'. |
| TC-021 | `test_contact_attachment_with_content_is_rejected[chromium]` | UI upload: verify that the contact form rejects a non-empty attachment. | the form fields are valid and the attached text file contains data. | Điền form hợp lệ; chọn subject; attach file; submit | webmaster; note.txt có nội dung not empty; variant `chromium` | the form displays exactly one error, 'File should be empty.'. |
| TC-022 | `test_contact_empty_form_shows_subject_required[chromium]` | UI contact: verify that an empty contact form is rejected. | the contact form is open and its fields are empty. | Mở contact; để trống; submit | Form rỗng; variant `chromium` | the form displays the required-subject error. |
| TC-023 | `test_filter_category_hammer_shows_only_hammers[chromium]` | UI filter: verify that selecting Hammer filters the catalogue. | the Hammer category contains products. | Tick Hammer; chờ filter; kiểm tên | Category Hammer; variant `chromium` | the catalogue displays products whose names contain "hammer". |
| TC-024 | `test_price_slider_max_20_shows_only_products_up_to_20[chromium]` | UI slider: verify that lowering the price slider limits displayed prices. | the maximum price starts at 100. | Focus tay nắm max; PageDown ×4; chờ phản hồi/grid; kiểm giá | Max ban đầu 100; max cuối 20; variant `chromium` | after four PageDown presses, the maximum is 20 and all prices are at most 20. |
| TC-025 | `test_footer_github_link_opens_in_new_tab[chromium]` | UI new tab: verify that the footer GitHub link opens in a new tab. | the Toolshop catalogue is open. | Bấm GitHub footer; bắt tab mới; kiểm URL; đóng tab | Link repo Toolshop; variant `chromium` | the new tab opens the Toolshop repository and the catalogue stays visible. |
| TC-026 | `test_header_labels_are_spelled_correctly[chromium]` | UI navigation: verify the displayed labels of key navigation controls. | the Toolshop home page is available. | Mở home; kiểm nhãn Contact và Search | Nhãn chuẩn tiếng Anh; variant `chromium` | the contact link reads "Contact" and the search button reads "Search". |
| TC-027 | `test_home_when_product_api_fails_page_stays_usable[chromium]` | UI mocking: verify that the catalogue remains usable when the product API fails. | the product-list API returns HTTP 500. | Fulfill product list lỗi; mở home; kiểm ô tìm và count | HTTP500; {}; variant `chromium` | the search field remains editable and the catalogue shows zero products. |
| TC-028 | `test_home_with_empty_product_list_shows_no_results[chromium]` | UI mocking: verify that the catalogue shows an empty state. | the product-list API returns an empty page. | Fulfill product list rỗng; mở home; kiểm message/count | HTTP200; data=[]; variant `chromium` | the no-results message is visible and the catalogue shows zero products. |
| TC-029 | `test_home_without_images_still_lists_products[chromium]` | UI route block: verify that the catalogue remains usable when images are blocked. | image requests are interrupted before the catalogue opens. | Route abort ảnh; mở home; kiểm request bị chặn và tên hiện | Ảnh png/jpeg/webp/avif/svg; variant `chromium` | at least one image request is blocked and a product name is visible. |
| TC-030 | `test_product_add_quantity_three_updates_cart_badge[chromium]` | UI product: verify that the selected quantity is added to the cart. | Claw Hammer is available and the cart is empty. | Mở Claw Hammer; thêm lượng3; kiểm badge | Claw Hammer; quantity=3; variant `chromium` | the cart badge displays 3. |
| TC-031 | `test_product_add_to_cart_shows_success_message[chromium]` | UI product: verify the feedback after adding a product to the cart. | Combination Pliers is available. | Mở Combination Pliers; thêm hàng; kiểm toast | quantity=1; variant `chromium` | the success notification confirms that the product was added. |
| TC-032 | `test_catalogue_next_page_shows_other_products[chromium]` | UI pagination: verify that the next page shows other products. | the catalogue has more than one page. | Đọc metadata; ghi tên trang1; bấm Next; kiểm tên đổi | Danh sách có nhiều hơn một trang; variant `chromium` | the first product on the next page differs from the first page. |
| TC-033 | `test_search_keyword_shows_only_matching_products[chromium]` | UI search: search filters the grid. | none. | Tìm pliers; chờ hoàn thành; kiểm caption và mọi tên | pliers; variant `chromium` | the caption shows the keyword and every product name contains it. |
| TC-034 | `test_search_unknown_keyword_shows_no_results_message[chromium]` | UI search: verify the empty search state. | the search keyword matches no products. | Tìm từ không tồn tại; kiểm thông báo và 0 thẻ | zzz-no-such-tool; variant `chromium` | the no-results message appears and no product cards remain. |
| TC-035 | `test_sort_by_price_orders_products[chromium-price,asc]` | UI sort: verify sorting by price in both directions. | the catalogue contains products. | Chọn thứ tự; chờ sort; kiểm dãy giá | price,asc hoặc price,desc; variant `chromium-price,asc` | displayed prices follow the selected order. |
| TC-036 | `test_sort_by_price_orders_products[chromium-price,desc]` | UI sort: verify sorting by price in both directions. | the catalogue contains products. | Chọn thứ tự; chờ sort; kiểm dãy giá | price,asc hoặc price,desc; variant `chromium-price,desc` | displayed prices follow the selected order. |

BDD dùng Scenario Outline và Examples, step chỉ gọi Page Object và assertion. Giá mong đợi lấy từ trang chi tiết để tránh hard-code giá khác nhau giữa PROD và BUGGY; tính bằng Decimal. Khai báo usefixtures(browser_name) để pytest-bdd nhận đủ các trình duyệt khi chọn nhiều browser.

## 4 CI và bằng chứng

Lượt CI đã xác minh sau PR #8: [run 48757813869](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/runs/48757813869) trên commit `204ed77`. Chromium, Firefox và WebKit đều xanh. BUGGY chạy đến bước test và có artifact `report-buggy`. Các số liệu và ảnh lịch sử bên dưới có nguồn lượt chạy riêng.

Workflow `.github/workflows/ci.yml` chạy khi push main, pull_request và workflow_dispatch. Ba check chính: `test (chromium)`, `test (firefox)`, `test (webkit)`; matrix đặt fail-fast false. Mỗi job PROD chạy toàn bộ suite với 2 worker và 1 rerun. Hai worker giới hạn áp lực CPU/RAM cho browser và Docker trên runner; một rerun giúp nhận diện lỗi nhất thời nhưng lỗi lặp lại vẫn làm job thất bại. Không dùng rerun để coi lỗi ứng dụng là đã sửa.

Job `BUGGY (chromium)` chạy cùng bộ test với 2 worker, khác môi trường và ROUTE_PREFIX, **không rerun test**. Những kết quả lịch sử có 15 rerun ở trên thuộc workflow cũ và được giữ nguyên để không sửa bằng chứng. Job được phép thất bại để không chặn PR; phải xem kết quả bước test và artifact thay vì chỉ nhìn màu tổng workflow. Owner đặt đúng ba check chính làm required và giữ 1 approval; không thêm BUGGY vào required checks.

Artifact `report-chromium`, `report-firefox`, `report-webkit`, `report-buggy` được upload kể cả khi lỗi, gồm HTML, test-results và log Docker, lưu 14 ngày. Nếu setup thất bại trước pytest, artifact chỉ có log sẵn có, không có báo cáo test.

Mở [Actions](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/workflows/ci.yml), chọn run của PR, tải artifact và mở report HTML. Với trace đã giải nén:

```powershell
.\.venv\Scripts\python.exe -m playwright show-trace 'duong-dan-den-trace.zip'
```

Đã tải và kiểm tra đủ bốn artifact của [Actions main run 48591996363](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/runs/48591996363). Ba job chính đều có 36 passed. BUGGY thất bại ở bước test, vẫn upload HTML/ảnh/trace. Ảnh CI bên dưới ghi lại lượt chạy lịch sử của suite đã tích hợp; ảnh Trace Viewer thuộc trace Docker BUG-005 và hiển thị nội dung toast sai trong tab Log.

![CI ba trình duyệt xanh và BUGGY có artifact](docs/evidence/CI-full-suite.jpg)

![Trace Viewer của BUG-005](docs/evidence/BUG-005-trace.jpg)

Bằng chứng ứng dụng trong [báo cáo lỗi](docs/BUG_REPORT.md).

## 5 BUGGY và bàn giao

Đọc [BUG_REPORT](docs/BUG_REPORT.md) để xem bảy lỗi, các bước tái hiện, mong đợi/thực tế, ảnh, assertion và vị trí trace. [ci-summary.json](docs/evidence/ci-summary.json) đối chiếu số ca theo artifact. Không tính riêng các Examples BDD trùng lỗi tiền dòng hoặc mock rỗng trùng lỗi thông báo.

[CHECKLIST](docs/FINAL_CHECKLIST.md) ghi kết quả rà soát và việc cần thành viên xác nhận. Cần người khác review PR tổng hợp trước khi merge. Owner cần kiểm tra main yêu cầu 1 approval và đúng ba browser check; BUGGY không là required check. Không tự approve PR của mình.

## 6 Sử dụng AI

Công cụ: OpenAI Codex. Smoke test có commit AI draft `be27414` trong lịch sử main. Phần người 3 được lưu bản đầu nguyên vẹn ở commit `39596d7` có chữ AI draft: workflow, Docker theo mẫu lớp, PR template và BDD.

Sau bản draft đã rà soát và sửa: BDD nhận đúng browser_name để tham số hóa cả ba browser, assertion tiền chờ tự động và so khớp đầy đủ, kiểm tra số lượng giỏ, dùng Decimal, kiểm tra readiness DB/Laravel trước seed, chuẩn hóa LF cho shell script. Commit review kế tiếp `Review person 3 CI and BDD; document verified results` chứa những chỉnh sửa và kết quả kiểm chứng. Tra hash bằng `git log --oneline --grep='Review person 3'`.

AI hỗ trợ viết và kiểm tra mã; thành viên cần tự đọc, giải thích quyết định kỹ thuật và trình bày một lỗi có ảnh/trace khi vấn đáp.


| Phần có AI | Công cụ | Bản đầu / điều cần sửa | Đã sửa hoặc kiểm chứng | Commit |
| --- | --- | --- | --- | --- |
| Catalogue smoke | OpenAI Codex | Soạn smoke test mở catalogue và kiểm tên sản phẩm hiển thị | Giữ test trong khung Playwright/Pytest và kiểm chạy trên Chromium | be27414 (AI draft); fd74e43 (commit tích hợp khung) |
| CI, Docker theo mẫu lớp, BDD | OpenAI Codex | BDD nhận browser gián tiếp nên chưa tham số hóa đúng khi chọn nhiều browser; cần đợi giá | usefixtures(browser_name), Decimal, assertion tự chờ và so khớp đầy đủ; readiness DB/Laravel, LF | 39596d7 (AI draft), b753a51 (review), e38b7a3/205258f (chuẩn hóa/tài liệu) |
| Tổng hợp sau tích hợp | OpenAI Codex | README và báo cáo cũ chỉ có ba ca và một lỗi | Đọc bốn artifact thật, đối chiếu 36 ca; gộp lỗi, lưu ảnh/log nguồn, không sửa test để BUGGY xanh | Xem PR feature/final-report và lịch sử commit tài liệu |
| API/fixture của người 2 | OpenAI Codex, tác giả xác nhận ở PR #7 | Không có AI draft riêng cho API gốc trong lịch sử; không tạo lại lịch sử | LoginPage tái sử dụng trong auth_state, context đóng trong finally, bỏ response body ở lỗi đăng ký/login/token và dùng boolean cho privacy assertion | b5001ed, 360dd87, e17ac8a, 2f1bb26, 667756b; PR #7 |
| UI và Route/Mocking của Người 1 | OpenAI Codex | Hỗ trợ chuyển và chỉnh các kịch bản UI và mocking từ bài giải lớp | Rà chờ badge giỏ, sự kiện mở tab, cập nhật danh sách sau khi dùng slider và nội dung toast | 1a4e0f2, bf96526 (mốc tích hợp), PR #2. Chưa xác nhận bản AI draft riêng cho từng test. |

Chuẩn bị vấn đáp người 3: giải thích từng dòng job matrix/if:always/continue-on-error và BDD expected_amount; trình bày BUG-001 hoặc BUG-005 bằng ảnh và trace. Tự luyện hai đoạn code trong hai phút, giải thích vì sao assertion nội dung bắt được lỗi mà chỉ kiểm hiển thị sẽ bỏ sót.


### Rà cuối sau merge báo cáo

PR #5 đã merge vào main `8d48f7c`. Nhánh sửa cuối chuyển URL đích footer sang `GITHUB_REPOSITORY_URL` và gắn thêm marker smoke cho login sai, giữ nguyên assertion nghiệp vụ. Smoke hiện có 6 ca (có đủ bốn tình huống Sprint 1), số ca toàn suite vẫn 36. Các số liệu 36 passed và BUGGY trong báo cáo là kết quả nguồn trước thay đổi cấu hình; theo dõi Checks của PR sửa cuối để đối chiếu head mới.

| Thay đổi AI bổ sung | Công cụ | Bản đầu | Review và kiểm chứng |
| --- | --- | --- | --- |
| URL từ cấu hình và smoke login sai | OpenAI Codex | 502a4b5 (AI draft) | Regex escape toàn URL, fixture session không có URL mặc định, .env.example/CI cấp cấu hình; footer qua cả ba browser; smoke chạy lại. Không đổi điều kiện Expected của test |


### Ổn định Docker và bàn giao sau PR 7

[PR #7](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/pull/7) đã merge: fixture đăng nhập dùng LoginPage, đóng context bằng finally và giảm dữ liệu nhạy cảm trong lỗi API. [CI PR #7](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/runs/48723761424) có ba browser xanh. Main `ead398f` có lỗi Chromium trước pytest do Docker Hub trả 502 khi tải `yobasystems/alpine-mariadb:10.6.11` ở [run 48724864427](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/runs/48724864427); không tính lỗi này vào BUG_REPORT.

`toolshop/up.sh` thử `docker compose up -d` tối đa ba lần, chờ 5 và 10 giây giữa các lần lỗi. Workflow gọi script để dựng container trong lúc cài Python/browser; start.sh cũng dùng cùng script cho lệnh chạy riêng trên máy. Các lần gọi độc lập đều có giới hạn, lỗi kéo dài vẫn exit 1 và test không chạy. Sleep chỉ phục vụ backoff/readiness hạ tầng, không dùng trong test hoặc Page Object. Cơ chế không bảo đảm vượt qua sự cố registry kéo dài và không retry assertion nghiệp vụ.

Job BUGGY bỏ `--reruns 1` để khớp mẫu Sprint 3; job PROD giữ nguyên. Không đổi suite, assertion, worker count, artifact hoặc continue-on-error.

PR #7 giảm nguy cơ lộ dữ liệu ở **lượt chạy mới**, không chứng minh artifact cũ đã sạch password/hash/token. Ảnh/log chọn lọc trong repo không công bố giá trị credential của test đăng ký. Chỉ chia sẻ bằng chứng đã rà; không tự đưa toàn bộ HTML/trace lịch sử lên repo công khai.

AI cho thay đổi hạ tầng: OpenAI Codex; bản đầu `a74657d` (AI draft), bản review kế tiếp bổ sung kiểm chứng và tài liệu. Đã mô phỏng startup thành công ngay, thất bại 1/2 lần rồi thành công, và thất bại kéo dài (chỉ 3 lần thử, không có lần thứ tư).
