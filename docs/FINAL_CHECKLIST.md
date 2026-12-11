# Kiểm tra trước khi nộp

Kết quả rà ngày 11/12/2026 trên nhánh tổng hợp từ main `1d1055b`. Đây là bản ghi các phép kiểm thực tế, không phải cam kết đã đủ mọi tiêu chí chấm điểm.

| Kiểm tra | Kết quả và bằng chứng |
| --- | --- |
| PROD Docker ba browser | 36 passed mỗi job trong Actions 48591996363 |
| PROD public local Chromium | 36 passed, 54.36s; `pytest -n 2 --browser chromium` |
| Smoke local | 5 passed, 31 deselected, 15.34s; `pytest -m smoke` |
| Thu thập test | 36 node id với browser Chromium; bảng README có 36 dòng |
| BUGGY Docker cùng suite | 14 failed, 21 passed, 1 error, 15 rerun; artifact report-buggy đã tải |
| Báo cáo | 7 hiện tượng độc lập có ảnh/log; đối chứng tất cả test phát hiện Passed PROD; các ca trùng và chưa đủ kết luận ghi riêng |
| Dữ liệu tham số | Search API đọc JSON 4 keyword; resource 4xx có hai trường hợp; sort có hai thứ tự |
| Test UI | 22 ca gồm 3 route/mocking; có thanh trượt, upload, tab mới |
| BDD | 2 Examples search-to-cart, gọi Page Object; giá Decimal |
| Scope và trạng thái đăng nhập | API/test_user/auth_state session; logged_in_page/new_cart function; storage_state |
| Docstring | Các hàm test viết trực tiếp có Goal/Precondition/Expected; BDD có mô tả ba ý ở module, test được pytest-bdd sinh từ Scenario Outline |
| sleep / wait_for_timeout | Không thấy trong tests/pages/conftest khi rà |
| requests | Không có import requests trong tests/pages/conftest |
| assert trong pages | AST không có assert trong pages |
| File sinh tự động bị track | git ls-files không có .env, .venv, __pycache__, test-results hoặc report HTML |
| Liên kết tài liệu | Kiểm tra mọi liên kết file tương đối sau khi tạo checklist |
| PR nhóm | #2 UI, #3 API, #4 CI/BDD đã merge có CI; PR #5 tổng hợp đã được Hieuoreki approve và merge ngày 11/12/2026 |

## Việc nhóm cần xử lý hoặc xác nhận

1. **URL test điều hướng đã chuyển sang cấu hình:** fixture session `github_repository_url` đọc `GITHUB_REPOSITORY_URL`; .env.example và CI cung cấp giá trị. Regex escape URL và chấp nhận một dấu / cuối. Local footer test đã qua Chromium/Firefox/WebKit (3 passed, 22.01s). Rà tests/pages/conftest không còn URL cố định.
2. **Smoke đã bổ sung login sai:** ca login unknown email có cả smoke và regression. Không xóa các smoke khác để ép số 4; bộ smoke cuối có sáu ca, bao gồm đủ tìm kiếm, thêm giỏ, đăng nhập sai và contact rỗng của Sprint 1. Chạy lại smoke: 6 passed, 30 deselected, 18.67s. Kết quả 5 passed ở bảng trên là số liệu trước thay đổi, giữ nguyên như bằng chứng lịch sử.
3. **Luật bảo vệ main:** GitHub báo main protected, nhưng tài khoản người 3 không đọc được chi tiết protection. Owner kiểm trực tiếp 1 approval và đúng 3 required browser check; không chọn BUGGY.
4. **AI:** người 2 đã bàn giao OpenAI Codex và commit tại PR #7; README đã tổng hợp. Người 1 còn cần xác nhận AI của UI. Không suy diễn AI draft riêng cho lịch sử API gốc vì không có commit lưu bản đó.
5. **Vấn đáp:** mỗi người tự luyện hai đoạn code; người 3 xem [gợi ý](VAN_DAP_NGUOI_3.md). Reviewer tái hiện một lỗi theo BUG_REPORT và kiểm artifact trước khi approve.

Không xem các điểm cần xác nhận là đã hoàn tất chỉ vì workflow tổng màu xanh. Bằng chứng nguồn là run sau tích hợp; PR sửa checklist cuối cần CI ba browser và một người khác review trước khi merge.


## Bổ sung sau PR 7

- PR #6 và #7 đã merge. Fixture auth_state đã dùng LoginPage; thông báo lỗi API nhạy cảm đã giảm payload. Bằng chứng cũ vẫn là kết quả lịch sử, không khẳng định đã được làm sạch hồi tố.
- Main run 48724864427 lỗi Chromium tại bước dựng container do Docker Hub 502, trước pytest. Firefox/WebKit xanh; đây là lỗi hạ tầng, không thêm vào báo cáo lỗi ứng dụng.
- Đã yêu cầu chạy lại riêng Chromium job lỗi. Cấu hình mới dùng up.sh với ba lần thử, backoff 5/10s cho startup; kiểm tra mô phỏng đủ bốn tình huống thành công/lỗi. Shell syntax và YAML được kiểm tra.
- BUGGY bỏ rerun test; PROD vẫn -n 2 --reruns 1. Số 15 rerun trong report nguồn vẫn đúng cho run lịch sử, không thay bằng kết quả mới chưa có.
- PR sửa hạ tầng vẫn phải có ba browser check xanh và một thành viên khác review trước merge. Owner xác nhận protection; người 1 bàn giao AI UI; mỗi người tự luyện vấn đáp.
