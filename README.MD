# Toolshop automation nhóm 3

[![CI](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/workflows/ci.yml/badge.svg)](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/workflows/ci.yml)

Bộ kiểm thử Python, Playwright và Pytest cho Toolshop. Nhánh này bổ sung phần người 3: CI, BDD, chạy BUGGY và tài liệu bàn giao. Kết quả kiểm tra ngày 10/12/2026: PROD có 9 lượt test qua trên ba trình duyệt; BUGGY Chromium có 1 qua và 2 thất bại do cùng lỗi tiền dòng. Chưa đủ 5 lỗi độc lập để hoàn tất báo cáo nhóm.

## 1 Phân công

| Thành viên | GitHub | Phạm vi |
| --- | --- | --- |
| Người 1 | le-ngoc-hung (chủ repo, cần nhóm xác nhận phân công) | Page Object, UI, mocking |
| Người 2 | Hieuoreki (từ commit nhánh API) | Fixture, data-driven, API |
| Người 3 | huydz252 | CI, BDD, job BUGGY, tổng hợp README và báo cáo |

Nhánh UI và API của nhóm đang tồn tại trên origin nhưng chưa có trong main tại thời điểm triển khai. Chỉ tổng hợp thêm test case sau khi nhóm review và merge; không tính test chưa có vào số test đã chạy trên nhánh này.

## 2 Cài đặt và chạy

### Windows PowerShell

```powershell
git clone https://github.com/le-ngoc-hung/toolshop-automation-HuyG.git
cd toolshop-automation-HuyG
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium firefox webkit
Copy-Item .env.example .env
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
.\.venv\Scripts\python.exe -m pytest -n 2 --reruns 1 --browser chromium --tracing retain-on-failure --screenshot only-on-failure --output=test-results/buggy --html=report-buggy.html --self-contained-html
```

### macOS

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium firefox webkit
cp .env.example .env
python -m pytest -n 2 --reruns 1 --browser chromium --browser firefox --browser webkit --tracing retain-on-failure --screenshot only-on-failure --output=test-results/prod --html=report-prod.html --self-contained-html
BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX='/#' python -m pytest -n 2 --reruns 1 --browser chromium --tracing retain-on-failure --screenshot only-on-failure --output=test-results/buggy --html=report-buggy.html --self-contained-html
```

### Docker cho CI hoặc máy có Docker

```bash
bash toolshop/start.sh
BASE_URL=http://localhost:4200 API_URL=http://localhost:8091 ROUTE_PREFIX='' python -m pytest -n 2 --reruns 1
# Dừng PROD trước khi chạy BUGGY vì dùng cùng cổng
 docker compose -f toolshop/docker-compose.yml down -v
SPRINT=sprint5-with-bugs bash toolshop/start.sh
BASE_URL=http://localhost:4200 API_URL=http://localhost:8091 ROUTE_PREFIX='/#' python -m pytest -n 2 --reruns 1
```

Windows dùng Git Bash để chạy start.sh và PowerShell để đặt biến môi trường tương ứng. Script seed lại dữ liệu mỗi lần chạy, chỉ dùng cho môi trường kiểm thử riêng. Máy hiện tại chưa có lệnh Docker nên kết quả local dùng site public; kết quả Docker phải kiểm tra trên Actions. Cấu hình Docker lấy từ nhánh `bai-giai` của repo lớp.

## 3 Bảng test case

Mỗi dòng là một ca logic; khi chọn ba trình duyệt, mỗi dòng tạo ba lượt chạy. Tiền điều kiện: môi trường có dữ liệu seed và browser context mới.

| ID | Test / chức năng | Mô tả và bước | Input | Mong đợi |
| --- | --- | --- | --- | --- |
| UI-001 | test_catalogue_open_homepage_shows_products | Mở trang chủ, đọc danh sách | BASE_URL từ môi trường | Có ít nhất một tên sản phẩm hiển thị |
| BDD-001 | test_search_and_add_a_product_computes_correct_cart_amounts / giỏ hàng | Tìm, mở chi tiết, ghi giá, thêm hàng, mở giỏ | pliers / Combination Pliers / 1 | Một dòng đúng tên và số lượng; tiền dòng và tổng = đơn giá × 1 |
| BDD-002 | test_search_and_add_a_product_computes_correct_cart_amounts / giỏ hàng | Tìm, mở chi tiết, ghi giá, thêm hàng, mở giỏ | hammer / Claw Hammer / 3 | Một dòng đúng tên và số lượng; tiền dòng và tổng = đơn giá × 3 |

BDD dùng Scenario Outline và Examples, step chỉ gọi Page Object và assertion. Giá mong đợi lấy từ trang chi tiết để tránh hard-code giá khác nhau giữa PROD và BUGGY; tính bằng Decimal. Khai báo usefixtures(browser_name) để pytest-bdd nhận đủ các trình duyệt khi chọn nhiều browser.

## 4 CI và bằng chứng

Workflow `.github/workflows/ci.yml` chạy khi push main, pull_request và workflow_dispatch. Ba check chính: `test (chromium)`, `test (firefox)`, `test (webkit)`; matrix đặt fail-fast false. Mỗi job chạy toàn bộ suite với 2 worker và 1 rerun. Hai worker giới hạn áp lực CPU/RAM cho browser và Docker trên runner; một rerun giúp nhận diện lỗi nhất thời nhưng lỗi lặp lại vẫn làm job thất bại. Không dùng rerun để coi lỗi ứng dụng là đã sửa.

Job `BUGGY (chromium)` chạy cùng lệnh chọn suite, khác môi trường và ROUTE_PREFIX. Job được phép thất bại để không chặn PR; phải xem kết quả bước test và artifact thay vì chỉ nhìn màu tổng workflow. Owner đặt đúng ba check chính làm required và giữ 1 approval; không thêm BUGGY vào required checks.

Artifact `report-chromium`, `report-firefox`, `report-webkit`, `report-buggy` được upload kể cả khi lỗi, gồm HTML, test-results và log Docker, lưu 14 ngày. Nếu setup thất bại trước pytest, artifact chỉ có log sẵn có, không có báo cáo test.

Mở [Actions](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/workflows/ci.yml), chọn run của PR, tải artifact và mở report HTML. Với trace đã giải nén:

```powershell
.\.venv\Scripts\python.exe -m playwright show-trace 'duong-dan-den-trace.zip'
```

Đã xác minh [Actions run 48549769421](https://github.com/le-ngoc-hung/toolshop-automation-HuyG/actions/runs/48549769421): ba job chính xanh, BUGGY thất bại ở bước chạy suite và vẫn upload đủ artifact. Đây là lượt kiểm chứng Docker trên GitHub, khác lượt public local. Ảnh Trace Viewer bên dưới lấy từ trace public local BUG-001.

![CI ba trình duyệt xanh và BUGGY có artifact](docs/evidence/CI-three-browsers.jpg)

![Trace Viewer của BUG-001](docs/evidence/Trace-Viewer-BUG-001.jpg)

Bằng chứng ứng dụng trong [báo cáo lỗi](docs/BUG_REPORT.md).

## 5 BUGGY và bàn giao

Đọc [BUG_REPORT](docs/BUG_REPORT.md) để xem lỗi đã tái hiện và ảnh. Hai Examples cùng gặp tiền dòng bằng 0 được gộp thành một lỗi. Sau khi UI/API merge, chạy lại cùng suite trên PROD và BUGGY, xác minh tối thiểu 5 lỗi khác nguyên nhân, bổ sung bước tái hiện và trace. Timeout hạ tầng, dữ liệu khác nhau và lỗi test phải tách riêng.

Trước khi nộp nhóm cần xác nhận phân công, review từ thành viên khác, bảo vệ main, ít nhất ba PR đã merge có CI, đủ số test UI/API và năm lỗi độc lập. Ba check Actions và ảnh CI/Trace Viewer đã có cho phần hiện tại. Không tự approve PR của chính mình.

## 6 Sử dụng AI

Công cụ: OpenAI Codex. Smoke test có commit AI draft `be27414` trong lịch sử main. Phần người 3 được lưu bản đầu nguyên vẹn ở commit `39596d7` có chữ AI draft: workflow, Docker theo mẫu lớp, PR template và BDD.

Sau bản draft đã rà soát và sửa: BDD nhận đúng browser_name để tham số hóa cả ba browser, assertion tiền chờ tự động và so khớp đầy đủ, kiểm tra số lượng giỏ, dùng Decimal, kiểm tra readiness DB/Laravel trước seed, chuẩn hóa LF cho shell script. Commit review kế tiếp `Review person 3 CI and BDD; document verified results` chứa những chỉnh sửa và kết quả kiểm chứng. Tra hash bằng `git log --oneline --grep='Review person 3'`.

AI hỗ trợ viết và kiểm tra mã; thành viên cần tự đọc, giải thích quyết định kỹ thuật và trình bày một lỗi có ảnh/trace khi vấn đáp.
