# Phân tích và thiết kế: đỉnh số đơn theo khung

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| window_max_v1(orders, k) | orders: list[int], k: int | List đỉnh từng khung k phút (list[int]) | k <= 0, k > len(orders), rỗng: []; k = 1: chính orders; giữ nguyên orders |
| window_max_v2(orders, k) | orders: list[int], k: int | List đỉnh từng khung k phút (list[int]) | Giống hệt window_max_v1 trên mọi bẫy, 43.200 phút dưới 2 giây |
| peak_message(orders, k) | orders: list[int], k: int | Chuỗi báo đỉnh cao nhất, phút bắt đầu, đỉnh thấp nhất (str) | k <= 0: Độ dài khung phải lớn hơn 0.; k > len(orders): Chưa đủ dữ liệu cho khung k phút. |

## 2. Giải pháp 1

Ý tưởng: Với mỗi vị trí bắt đầu khung i, dùng vòng lặp bên trong duyệt hết k phần tử của khung để tìm giá trị lớn nhất. Cách này đơn giản nhưng phải so sánh lặp lại nhiều phần tử trùng giữa các khung nên tốn O(n * k).

Minh họa trên ví dụ ở mục 1 ([12, 30, 25, 8, 41, 19, 7, 33, 33, 10], k = 3):
Khung 0..2 max 30, khung 1..3 max 30, khung 2..4 max 41, ..., thu được [30, 30, 41, 41, 41, 33, 33, 33].

Mã giả:

    HÀM window_max_v1(orders, k):
        NẾU k <= 0 HOẶC k > len(orders): TRẢ VỀ []
        result = []
        VỚI i TỪ 0 ĐẾN len(orders) - k:
            max_val = orders[i]
            VỚI j TỪ i + 1 ĐẾN i + k - 1:
                NẾU orders[j] > max_val: max_val = orders[j]
            thêm max_val vào result
        TRẢ VỀ result

## 3. Giải pháp 2

Ý tưởng: Dùng một deque lưu chỉ số các phút có số đơn giảm dần. Trước khi thêm phút mới i, loại bỏ chỉ số ở đầu nếu đã trôi ra ngoài khung và xóa các chỉ số ở cuối có số đơn nhỏ hơn hoặc bằng orders[i]; khi đó đầu deque luôn là chỉ số của giá trị lớn nhất trong khung.

Minh họa trên ví dụ ở mục 1:
Phút 0 vào 12; phút 1 vào 30 đẩy 12 ra; phút 2 vào 25 xếp sau 30 -> khung đầu lấy đầu deque là 30. Phút 4 vào 41 đẩy hết 8, 25, 30 ra -> khung tiếp theo lấy 41.

Mã giả:

    HÀM window_max_v2(orders, k):
        NẾU k <= 0 HOẶC k > len(orders): TRẢ VỀ []
        dq = deque()
        result = []
        VỚI i TỪ 0 ĐẾN len(orders) - 1:
            NẾU dq còn VÀ dq[0] <= i - k: lấy đầu dq ra
            TRONG KHI dq còn VÀ orders[dq[-1]] <= orders[i]: lấy cuối dq ra
            thêm i vào cuối dq
            NẾU i >= k - 1: thêm orders[dq[0]] vào result
        TRẢ VỀ result

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| n = 43.200, k = 60 | 0.0655 | 0.0116 | 2.545.319 | 129.382 |
| n = 43.200, k = 300 | 0.2941 | 0.0108 | 12.827.399 | 129.381 |
| n = 43.200, k = 600 | 0.5674 | 0.0108 | 25.517.999 | 129.381 |

Phiên bản Python và máy đo: Python 3.15.2, MSI GF65

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n * k) | O(n) |
| Bộ nhớ phụ (Big-O) | O(1) (ngoài list kết quả) | O(k) cho deque |
| Kết quả đo | 0.5674 giây ở k = 600 | 0.0108 giây ở k = 600 |
| Dễ đọc, dễ bảo trì | Rất dễ hiểu | Cần hiểu quy tắc giữ giảm dần trong deque |
| Phù hợp với bối cảnh | Chậm dần theo k | Ổn định theo n, rất nhanh cho báo cáo tháng |

Giải pháp được chọn và lý do: Chọn giải pháp 2 vì có độ phức tạp O(n), thời gian chạy hầu như không tăng khi k tăng (chỉ 0.0108 giây với 43.200 phút và k = 600), đáp ứng tốt yêu cầu dưới 2 giây.

## 6. Chạy tay

| Phút | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 0 (12) | Chờ đủ 3 phút | dq = [0(12)] |
| 1 (30) | Chờ đủ 3 phút | dq = [1(30)] |
| 2 (25) | Khung 0..2: max 30 | dq = [1(30), 2(25)], ra 30 |
| 3 (8) | Khung 1..3: max 30 | dq = [1(30), 2(25), 3(8)], ra 30 |
| 4 (41) | Khung 2..4: max 41 | dq = [4(41)], ra 41 |
| 5 (19) | Khung 3..5: max 41 | dq = [4(41), 5(19)], ra 41 |
| 6 (7) | Khung 4..6: max 41 | dq = [4(41), 5(19), 6(7)], ra 41 |
| 7 (33) | Khung 5..7: max 33 | dq = [7(33)], ra 33 |
| 8 (33) | Khung 6..8: max 33 | dq = [8(33)], ra 33 |
| 9 (10) | Khung 7..9: max 33 | dq = [8(33), 9(10)], ra 33 |

Số phép so sánh: giải pháp 1 là 16 phép so sánh, giải pháp 2 là 12 phép so sánh giá trị.
