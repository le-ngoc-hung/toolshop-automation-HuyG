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
| PR nhóm | #2 UI, #3 API, #4 CI/BDD đã merge có CI; PR tổng hợp hiện chờ review |

## Việc nhóm cần xử lý hoặc xác nhận

1. **URL cố định còn trong test điều hướng:** `tests/ui/test_navigation.py:32` chứa URL GitHub trong regex assertion. Quy định URL lấy từ cấu hình có thể trừ điểm cho trường hợp này. Người 1 và người 2 nên chuyển expected external URL sang cấu hình/fixture rồi chạy lại test và CI. PR tổng hợp tài liệu không thay đổi bộ test nguồn dùng để chứng minh bảy lỗi.
2. **Smoke theo mốc Sprint 1:** hiện smoke có catalogue, search, add-to-cart, contact rỗng và API status. Login sai vẫn là regression, chưa đúng bộ bốn smoke được thông báo cho nghiệm thu Sprint 1. Nhóm cần quyết định gắn thêm smoke cho login sai nếu giảng viên vẫn kiểm đúng bộ đó; không sửa báo cáo thành 4 passed khi thực tế là 5.
3. **Luật bảo vệ main:** GitHub báo main protected, nhưng tài khoản người 3 không đọc được chi tiết protection. Owner kiểm trực tiếp 1 approval và đúng 3 required browser check; không chọn BUGGY.
4. **AI của UI/API:** tác giả hai phần xác nhận công cụ và provenance nếu có. README chỉ ghi điều có bằng chứng trong lịch sử, không tự gán công cụ hoặc cam kết không dùng AI.
5. **Vấn đáp:** mỗi người tự luyện hai đoạn code; người 3 xem [gợi ý](VAN_DAP_NGUOI_3.md). Reviewer tái hiện một lỗi theo BUG_REPORT và kiểm artifact trước khi approve.

Không xem các điểm cần xác nhận là đã hoàn tất chỉ vì workflow tổng màu xanh. Bằng chứng nguồn là run sau tích hợp; PR tài liệu cần chạy CI lại và một người khác review trước khi merge.
