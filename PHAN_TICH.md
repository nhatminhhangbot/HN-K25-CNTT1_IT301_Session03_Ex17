# Phân tích và thiết kế: sinh mã quà tặng

## 1. Input / Output

| Hàm              | Đầu vào (kiểu dữ liệu)                                          | Trả về khi hợp lệ                                                                                                                   | Trả về trong các bẫy                                                                                                                                                                                                                                                                                                              |
| ---------------- | --------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `clean_chars`    | `chars`: chuỗi ký tự (`str`)                                    | `list[str]`: danh sách ký tự in hoa, bỏ khoảng trắng, không trùng, sắp xếp tăng dần theo bảng mã ASCII/Unicode                      | - Bẫy 1 (bộ ký tự bẩn `" b a 1 a "`): trả về `['1', 'A', 'B']`<br>- Bộ ký tự rỗng `""` hoặc chỉ toàn khoảng trắng `"   "`: trả về `[]`                                                                                                                                                                                            |
| `count_codes`    | `chars` (`str`) hoặc `list[str]`<br>`length`: độ dài mã (`int`) | `int`: số mã hợp lệ dài `length` sao cho hai ký tự liền kề khác nhau (ví dụ: `("AB12", 3)` -> `36`)                                 | - Bẫy 1 (`" b a 1 a "`, `2`): tự làm sạch trước khi đếm, trả về `6`<br>- Bẫy 2 (`length == 0`, `chars` khác rỗng): trả về `1` (ứng với chuỗi rỗng `""`); nếu `chars` rỗng hoặc `length < 0`: trả về `0`<br>- Bẫy 3 (`"7"`, `3`): trả về `0`<br>- Bẫy 4 (`"0123456789"`, `12`): trả về `313810596090` ngay lập tức                 |
| `generate_codes` | `chars` (`str`) hoặc `list[str]`<br>`length`: độ dài mã (`int`) | `list[str]`: danh sách mã hợp lệ dài `length`, xếp tăng dần theo thứ tự từ điển (ví dụ: `("AB12", 2)` -> `['12', '1A', ..., 'BA']`) | - Bẫy 1 (`" b a 1 a "`, `2`): trả về `['1A', '1B', 'A1', 'AB', 'B1', 'BA']`<br>- Bẫy 2 (`length == 0`, `chars` khác rỗng): trả về `[""]`; nếu `chars` rỗng hoặc `length < 0`: trả về `[]`<br>- Bẫy 3 (`"7"`, `3`): trả về `[]`                                                                                                    |
| `codes_message`  | `chars` (`str`) hoặc `list[str]`<br>`length`: độ dài mã (`int`) | `str`: `"Đã sinh <số> mã, ví dụ: <mã_1>, <mã_2>, <mã_3>"` (nếu có ít hơn 3 mã thì liệt kê hết các mã hiện có)                       | - Bẫy 1 (`" b a 1 a "`, `2`): `"Đã sinh 6 mã, ví dụ: 1A, 1B, A1"`<br>- Bẫy 2 (`chars` sau làm sạch rỗng hoặc `length <= 0`): `"Cấu hình mã không hợp lệ."`<br>- Bẫy 3 (`"7"`, `3`): `"Không sinh được mã nào với cấu hình này."`<br>- Bẫy 4 (`"0123456789"`, `12`): `"Có 313810596090 mã, vượt giới hạn 100000 mã mỗi lần sinh."` |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

| Hàm                                | Cơ sở                                                                                 | Phần ghép                                                                                                                                                 | Tiến về cơ sở                                                                        | Độ sâu lớn nhất                                                                                                     |
| ---------------------------------- | ------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------- |
| `count_codes` (qua `_count`)       | Khi `length == 0` trả về `1`; khi `length == 1` trả về `n` (số ký tự sạch)            | Lấy kết quả của `_count(n, length - 1)` nhân với `(n - 1)`                                                                                                | Mỗi bước đệ quy giảm `length` đi `1` (`length - 1`), luôn tiến dần về `1` (hoặc `0`) | `length` khung gọi hàm (ví dụ với `length = 12`, độ sâu tối đa là `12` tầng)                                        |
| `generate_codes` (qua `_generate`) | Khi `length == 0` trả về `[""]`; khi `length == 1` trả về bản sao danh sách `cleaned` | Nhận danh sách `shorter_codes` từ `_generate(cleaned, length - 1)`, với mỗi `code` và mỗi `ch` trong `cleaned`, nếu `ch != code[-1]` thì ghép `code + ch` | Mỗi bước đệ quy giảm `length` đi `1` (`length - 1`), luôn tiến dần về `1` (hoặc `0`) | `length` khung gọi hàm (trong thực tế khi qua `codes_message` với giới hạn `100000` mã và `n >= 2`, `length <= 17`) |

Hàm viết bằng vòng lặp và lý do không dùng đệ quy:

- `clean_chars(chars)`: Sử dụng set comprehension và hàm `sorted()` (vòng lặp duyệt qua chuỗi đầu vào) vì thao tác lọc khoảng trắng và khử trùng lặp là xử lý tuyến tính trên tập dữ liệu phẳng. Dùng đệ quy cắt chuỗi từng ký tự sẽ tốn `O(len(chars))` bộ nhớ call stack, dễ chạm giới hạn đệ quy của Python (`RecursionError`) nếu nhân viên dán nhầm một chuỗi cấu hình rất dài, đồng thời chậm hơn nhiều so với vòng lặp.
- `codes_message(chars, length)`: Là hàm điều phối nghiệp vụ tuần tự (kiểm tra tính hợp lệ -> gọi `count_codes` -> kiểm tra ngưỡng `LIMIT` -> gọi `generate_codes` -> định dạng chuỗi thông báo), không có bài toán con đồng dạng để chia nhỏ bằng đệ quy.
- Trong `generate_codes`, phần duyệt qua danh sách `shorter_codes` và danh sách `cleaned` ở mỗi tầng đệ quy dùng vòng lặp `for` lồng nhau để ghép ký tự, giúp mã nguồn rõ ràng và tránh tạo thêm các tầng đệ quy phụ không cần thiết.

## 3. Công thức đệ quy cho số mã; liệt kê tay độ dài 2

Gọi `n` là số ký tự phân biệt sau khi làm sạch (`n = len(clean_chars(chars))`), `C(n, L)` là số mã hợp lệ có độ dài `L`:

- Với `L = 0`: `C(n, 0) = 1` (có đúng 1 chuỗi rỗng `""`).
- Với `L = 1`: `C(n, 1) = n` (vị trí đầu tiên có `n` cách chọn ký tự).
- Với `L >= 2`: Mỗi mã hợp lệ độ dài `L - 1` có ký tự cuối cùng xác định. Để mở rộng thành mã độ dài `L`, vị trí thứ `L` chỉ được phép chọn từ `n - 1` ký tự còn lại trong bộ ký tự (trừ đi đúng 1 ký tự trùng với ký tự cuối của mã độ dài `L - 1`). Do đó:
  `C(n, L) = C(n, L - 1) * (n - 1)`

Kiểm tra công thức với bộ ký tự `"AB12"` (sau khi làm sạch thành `['1', '2', 'A', 'B']`, tức `n = 4`):

- Độ dài 1: `C(4, 1) = 4` (gồm: `1`, `2`, `A`, `B`).
- Độ dài 2 theo công thức: `C(4, 2) = C(4, 1) * (4 - 1) = 4 * 3 = 12`.
  Liệt kê tay toàn bộ các mã độ dài 2 từ `['1', '2', 'A', 'B']`:
  1. Bắt đầu bằng `'1'`: `12`, `1A`, `1B` (3 mã)
  2. Bắt đầu bằng `'2'`: `21`, `2A`, `2B` (3 mã)
  3. Bắt đầu bằng `'A'`: `A1`, `A2`, `AB` (3 mã)
  4. Bắt đầu bằng `'B'`: `B1`, `B2`, `BA` (3 mã)
     Tổng cộng liệt kê tay được `3 + 3 + 3 + 3 = 12` mã, khớp hoàn toàn với công thức.
- Độ dài 3 theo công thức: `C(4, 3) = C(4, 2) * (4 - 1) = 12 * 3 = 36` mã.

## 4. Quá trình generate_codes("AB1", 2); vì sao thứ tự tăng dần

Quá trình thực thi `generate_codes("AB1", 2)`:

1. `clean_chars("AB1")` chuẩn hóa đầu vào thành danh sách tăng dần: `cleaned = ['1', 'A', 'B']`.
2. Gọi đệ quy `_generate(['1', 'A', 'B'], 2)`:
   - Vì `length = 2 > 1`, hàm gọi tiếp xuống bài toán nhỏ hơn `_generate(['1', 'A', 'B'], 1)`.
   - Tại tầng `length = 1` (trường hợp cơ sở), hàm trả về danh sách: `shorter_codes = ['1', 'A', 'B']`.
3. Quay lui về tầng `length = 2`, hàm duyệt lần lượt từng `code` trong `['1', 'A', 'B']` và ghép với từng `ch` trong `['1', 'A', 'B']` nếu `ch != code[-1]`:
   - Với `code = '1'`:
     - `ch = '1'`: trùng `'1'` -> bỏ qua
     - `ch = 'A'`: khác `'1'` -> thêm `'1A'`
     - `ch = 'B'`: khác `'1'` -> thêm `'1B'`
   - Với `code = 'A'`:
     - `ch = '1'`: khác `'A'` -> thêm `'A1'`
     - `ch = 'A'`: trùng `'A'` -> bỏ qua
     - `ch = 'B'`: khác `'A'` -> thêm `'AB'`
   - Với `code = 'B'`:
     - `ch = '1'`: khác `'B'` -> thêm `'B1'`
     - `ch = 'A'`: khác `'B'` -> thêm `'BA'`
     - `ch = 'B'`: trùng `'B'` -> bỏ qua
4. Kết quả cuối cùng trả về: `['1A', '1B', 'A1', 'AB', 'B1', 'BA']`.

Lý do thứ tự kết quả tự động tăng dần:

- Ở độ dài `1`, danh sách trả về chính là `cleaned` đã được `clean_chars` xếp tăng dần.
- Ở độ dài `L`, vòng lặp ngoài duyệt các tiền tố độ dài `L - 1` theo thứ tự tăng dần có sẵn, vòng lặp trong duyệt ký tự nối thêm cũng theo thứ tự tăng dần của `cleaned`. Vì tiền tố nhỏ hơn luôn đứng trước (và với cùng tiền tố, ký tự nối thêm nhỏ hơn được ghép trước), kết quả sinh ra tự động tăng dần một cách tự nhiên.

## 5. Độ phức tạp

Gọi `n` là số ký tự phân biệt sau khi làm sạch (`n <= 36` với chữ cái và chữ số), `L` là độ dài mã cần sinh (`L >= 1`):

| Hàm              | Thời gian                                                                                                                        | Bộ nhớ                                                                                                            |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `count_codes`    | `O(k + n log n + L)` (trong đó `k` là độ dài chuỗi `chars` gốc; phần đệ quy `_count` chạy đúng `L` bước nhân nên chỉ mất `O(L)`) | `O(n + L)` (lưu danh sách `cleaned` kích thước `n` và độ sâu ngăn xếp đệ quy `L` khung gọi hàm)                   |
| `generate_codes` | `O(k + n log n + L * n * (n - 1)^(L - 1))` (tổng số mã sinh ra là `M = n * (n - 1)^(L - 1)`, mỗi mã mất `O(L)` để tạo chuỗi mới) | `O(L * n * (n - 1)^(L - 1))` (lưu danh sách kết quả gồm `M` chuỗi độ dài `L`, cộng thêm `O(L)` bộ nhớ call stack) |

Vì sao đếm trước khi sinh:

- Số lượng mã hợp lệ tăng theo cấp số nhân `n * (n - 1)^(L - 1)`. Ví dụ với bộ 10 chữ số `"0123456789"` và độ dài `L = 12`, số mã lên tới `313.810.596.090` mã; mỗi chuỗi 12 ký tự trong Python tốn khoảng 60 byte bộ nhớ, nên việc sinh toàn bộ danh sách sẽ ngốn hàng chục Terabyte RAM, gây tràn bộ nhớ (`MemoryError`) hoặc treo máy chủ ngay lập tức.
- Hàm `count_codes` chỉ thực hiện phép tính số học qua `L` bước đệ quy (`O(L)` thời gian và bộ nhớ), cho kết quả trong chưa đầy 1 mili-giây. Nhờ gọi `count_codes` trước trong `codes_message`, hệ thống phát hiện ngay cấu hình vượt ngưỡng `100.000` mã và từ chối an toàn mà không tốn tài nguyên sinh danh sách.

## Nghiên cứu mở rộng

itertools.product:

- `itertools.product(iterable, repeat=L)` là hàm thuộc thư viện chuẩn `itertools` của Python, dùng để sinh tích Đề-các của `iterable` lặp lại `L` lần — tương đương với `L` vòng lặp `for` lồng nhau, cho ra mọi bộ `L` phần tử (có lặp lại phần tử liền kề), tổng cộng `n^L` bộ.
- Thứ tự sinh: theo thứ tự từ điển dựa trên thứ tự phần tử trong `iterable` đầu vào (phần tử bên phải thay đổi nhanh nhất, giống như bộ đếm số).
- Lý do trả về từng bộ một thay vì cả `list`: để tiết kiệm bộ nhớ theo cơ chế đánh giá lười. Tại mỗi bước lặp, Python chỉ giữ trạng thái chỉ số hiện tại và tạo ra đúng một `tuple` độ dài `L` (`O(L)` bộ nhớ), giúp chương trình có thể duyệt qua không gian tổ hợp hàng tỷ phần tử hoặc dừng sớm giữa chừng mà không bị tràn RAM như khi cấp phát một `list` chứa toàn bộ `n^L` phần tử cùng lúc.

| Độ dài | Số mã | Giống nhau? | generate_codes (giây) | product + lọc (giây) | Số bộ product xét |
| ------ | ----- | ----------- | --------------------- | -------------------- | ----------------- |
| 3      | 810   | True        | 0.000408              | 0.000838             | 1000              |
| 4      | 7290  | True        | 0.002996              | 0.009563             | 10000             |
| 5      | 65610 | True        | 0.019294              | 0.082469             | 100000            |

Phiên bản Python và máy đo: Python 3.14.4, Windows 10

Cách chọn cho hệ thống và lý do:

- Chọn cách viết đệ quy có cắt tỉa nhánh (`generate_codes`) cho hệ thống thay vì dùng `itertools.product` rồi lọc hậu kiểm.
- Lý do:
  1. Hiệu năng và mức độ lãng phí: `itertools.product` phải sinh toàn bộ `n^L` tổ hợp rồi mới kiểm tra điều kiện. Khi `L` tăng, tỷ lệ mã hợp lệ `(n - 1)^(L - 1) / n^(L - 1)` giảm dần, nghĩa là `product` tốn phần lớn thời gian để tạo ra các bộ không hợp lệ rồi vứt bỏ (ví dụ ở `L = 5` với 10 chữ số, `product` phải xét 100.000 bộ nhưng chỉ giữ lại 65.610 bộ, chậm hơn gấp 3,5 lần so với `generate_codes`). Ngoài ra, `product` còn tốn chi phí chuyển đổi từng `tuple` sang `str` bằng `"".join()`.
  2. Tuân thủ yêu cầu thiết kế: `generate_codes` loại bỏ ký tự trùng ngay tại thời điểm ghép chuỗi (`if ch != code[-1]`), tránh sinh nhánh thừa và không phụ thuộc vào thư viện ngoài.

Nguồn đã đọc:

1. Python Software Foundation — Tài liệu chính thức thư viện chuẩn Python 3, mục `itertools.product`: https://docs.python.org/3/library/itertools.html#itertools.product
2. Python Software Foundation — Tài liệu chính thức thư viện chuẩn Python 3, mục `timeit` (Measure execution time of small code snippets): https://docs.python.org/3/library/timeit.html
