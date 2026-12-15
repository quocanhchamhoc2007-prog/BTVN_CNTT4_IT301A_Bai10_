# Phân tích và thiết kế: lịch sử Nghe gần đây

## 1. Cấu trúc dữ liệu

Sử dụng danh sách liên kết đôi (Doubly Linked List) để lưu lịch sử nghe nhạc.

Mỗi node gồm ba thuộc tính:

- `value`: Chuỗi chứa mã bài và tên bài.
- `prev`: Tham chiếu đến node đứng trước.
- `next`: Tham chiếu đến node đứng sau.

Lớp `RecentHistory` quản lý ba thuộc tính:

- `head`: Node mới nghe gần nhất.
- `tail`: Node cũ nhất.
- `size`: Số lượng bài hiện có trong lịch sử.
- `limit`: Số bài tối đa được lưu.

Quy ước:

- Thêm bài mới vào đầu danh sách.
- Bài mới nhất nằm ở `head`.
- Bài cũ nhất nằm ở `tail`.
- Duyệt bằng `next` để xem từ mới đến cũ.
- Duyệt bằng `prev` để xem từ cũ đến mới.
- `head.prev` và `tail.next` luôn bằng `None`.

## 2. Phân tích Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `record(code, title)` | `code: str`, `title: str` | `Đã ghi: ZM001 - Bình minh trên phố` | Bài đã ở đầu: `Bài ZM001 đang ở đầu lịch sử.` |
| `record(code, title)` | `code: str`, `title: str` | `Đã đưa lên đầu: ZM001 - Bình minh trên phố` | Bài đã tồn tại nhưng không ở đầu |
| `record(code, title)` | `code: str`, `title: str` | `Đã ghi: ZM004 - Phố cũ` | Vượt limit: thông báo kèm bài cũ nhất bị loại |
| `remove_song(code)` | `code: str` | `Đã xóa khỏi lịch sử: ZM002 - Mưa đêm` | Không tìm thấy: `Không tìm thấy bài ZM999 trong lịch sử.` |
| `to_lines()` | Không có | List các dòng từ mới đến cũ | `["Chưa có lịch sử nghe."]` nếu rỗng |
| `to_lines_oldest_first()` | Không có | List các dòng từ cũ đến mới | `["Chưa có lịch sử nghe."]` nếu rỗng |

### Chuẩn hóa dữ liệu

Trước khi xử lý:

- Mã bài sử dụng `strip()` để bỏ khoảng trắng hai đầu.
- Mã bài sử dụng `upper()` để chuyển thành chữ hoa.
- Tên bài sử dụng `strip()` để bỏ khoảng trắng hai đầu.

Ví dụ:

Đầu vào:

- `code = " zm002 "`
- `title = " Mưa đêm "`

Sau chuẩn hóa:

- `code = "ZM002"`
- `title = "Mưa đêm"`

Chuỗi lưu trong node:

`ZM002 - Mưa đêm`

## 3. Đề xuất giải pháp

### 3.1. Các phương thức phụ

Để tránh lặp lại code sửa liên kết, xây dựng hai phương thức phụ:

**Phương thức `_detach(node)`**

Dùng để gỡ một node khỏi danh sách liên kết đôi.

Phương thức xử lý đủ bốn trường hợp:

- Gỡ node duy nhất.
- Gỡ node đầu.
- Gỡ node giữa.
- Gỡ node cuối.

Sau khi gỡ:
- Cập nhật liên kết giữa các node còn lại.
- Đặt `node.prev = None`.
- Đặt `node.next = None`.
- Giảm `size` đi 1.

**Phương thức `_add_to_head(node)`**

Dùng để đưa một node vào đầu danh sách.

Các bước thực hiện:

1. Đặt `node.prev = None`.
2. Đặt `node.next = head`.
3. Nếu danh sách không rỗng, cập nhật `head.prev = node`.
4. Nếu danh sách rỗng, cập nhật `tail = node`.
5. Cập nhật `head = node`.
6. Tăng `size` lên 1.

Hai phương thức này được sử dụng chung trong `record()` và `remove_song()`.

### 3.2. Bốn trường hợp gỡ node

#### Trường hợp 1: Gỡ node duy nhất

Trước:

head, tail → [A]

Sau:

Danh sách rỗng.

Cần cập nhật:

- `head = None`
- `tail = None`
- `size -= 1`

#### Trường hợp 2: Gỡ node đầu

Trước:

head → [A] ↔ [B] ↔ [C] ← tail

Gỡ node A.

Sau:

head → [B] ↔ [C] ← tail

Cần cập nhật:

- `head = node.next`
- `head.prev = None`
- `size -= 1`

#### Trường hợp 3: Gỡ node giữa

Trước:

head → [A] ↔ [B] ↔ [C] ← tail

Gỡ node B.

Sau:

head → [A] ↔ [C] ← tail

Cần cập nhật:

- `node.prev.next = node.next`
- `node.next.prev = node.prev`
- `size -= 1`

#### Trường hợp 4: Gỡ node cuối

Trước:

head → [A] ↔ [B] ↔ [C] ← tail

Gỡ node C.

Sau:

head → [A] ↔ [B] ← tail

Cần cập nhật:

- `tail = node.prev`
- `tail.next = None`
- `size -= 1`

### 3.3. Bảng tổng hợp liên kết cần sửa

| Trường hợp | Liên kết cần sửa | Cập nhật head/tail |
|---|---|---|
| Node duy nhất | Không có node kề | `head = None`, `tail = None` |
| Node đầu | `head.prev = None` | `head = node.next` |
| Node giữa | `prev.next`, `next.prev` | Không đổi |
| Node cuối | `tail.next = None` | `tail = node.prev` |

**Kết luận:** Sử dụng `_detach(node)` để xử lý tất cả các trường hợp gỡ node. Không cần viết lại logic sửa liên kết trong từng chức năng.

## 4. Thiết kế thuật toán

### 4.1. Thuật toán record(code, title)

**Bước 1: Chuẩn hóa dữ liệu**

- Xóa khoảng trắng hai đầu của mã bài và tên bài.
- Chuyển mã bài thành chữ hoa.
- Tạo chuỗi `value = "MÃ_BÀI - TÊN_BÀI"`.

**Bước 2: Tìm bài trong lịch sử**

- Duyệt từ `head` qua `next`.
- So sánh mã bài của từng node với mã cần tìm.
- Nếu tìm thấy, lưu lại node đó.
- Nếu không tìm thấy, kết quả tìm kiếm là `None`.

**Bước 3: Xử lý các trường hợp**

**Trường hợp 1: Bài đã ở đầu**

- Nếu node tìm được chính là `head`.
- Không thay đổi liên kết.
- Không thay đổi `size`.
- Trả về `Bài ZM003 đang ở đầu lịch sử.`

**Trường hợp 2: Bài đã tồn tại nhưng không ở đầu**

- Gọi `_detach(node)` để gỡ node khỏi vị trí cũ.
- Gọi `_add_to_head(node)` để đưa chính node đó lên đầu.
- Không tạo node mới.
- `size` giảm 1 rồi tăng 1 nên không thay đổi.
- Trả về `Đã đưa lên đầu: ZM001 - Bình minh trên phố`.

**Trường hợp 3: Bài chưa tồn tại**

- Tạo node mới.
- Gọi `_add_to_head(new_node)`.
- Nếu `size` không vượt quá `limit`, trả về thông báo ghi bài bình thường.

**Trường hợp 4: Vượt quá limit**

- Kiểm tra `size > limit`.
- Lưu giá trị của `tail` để tạo thông báo.
- Gọi `_detach(tail)` để loại bài cũ nhất.
- Trả về thông báo ghi bài kèm bài cũ nhất bị loại.

Ví dụ:

Lịch sử trước khi ghi:

ZM003 ↔ ZM002 ↔ ZM001

Ghi thêm ZM004 khi `limit = 3`.

Kết quả:

ZM004 ↔ ZM003 ↔ ZM002

Bài ZM001 bị loại khỏi cuối danh sách.

Thông báo:

`Đã ghi: ZM004 - Phố cũ (bỏ bài cũ nhất: ZM001 - Bình minh trên phố)`

### 4.2. Thuật toán remove_song(code)

**Bước 1:** Chuẩn hóa mã bài bằng `strip().upper()`.

**Bước 2:** Duyệt danh sách từ `head` qua `next` để tìm node có mã trùng khớp.

**Bước 3:** Kiểm tra kết quả:

- Nếu không tìm thấy, trả về `Không tìm thấy bài ZM999 trong lịch sử.`
- Nếu tìm thấy, lưu lại `node.value`.

**Bước 4:** Gọi `_detach(node)` để gỡ node khỏi danh sách.

**Bước 5:** Trả về thông báo:

`Đã xóa khỏi lịch sử: ZM002 - Mưa đêm`

### 4.3. Thuật toán to_lines()

**Bước 1:** Kiểm tra danh sách có rỗng hay không.

- Nếu `head is None`, trả về `["Chưa có lịch sử nghe."]`.

**Bước 2:** Tạo list kết quả rỗng.

**Bước 3:** Bắt đầu từ `head`, duyệt qua `next`.

**Bước 4:** Với mỗi node:

- Đánh số thứ tự bắt đầu từ 1.
- Thêm chuỗi có dạng `1. ZM003 - Đường về nhà` vào list.
- Chuyển sang node tiếp theo.

**Bước 5:** Trả về list kết quả.

### 4.4. Thuật toán to_lines_oldest_first()

**Bước 1:** Kiểm tra danh sách có rỗng hay không.

- Nếu `tail is None`, trả về `["Chưa có lịch sử nghe."]`.

**Bước 2:** Tạo list kết quả rỗng.

**Bước 3:** Bắt đầu từ `tail`, duyệt qua `prev`.

**Bước 4:** Với mỗi node:

- Đánh số thứ tự bắt đầu từ 1.
- Thêm chuỗi có dạng `1. ZM001 - Bình minh trên phố` vào list.
- Chuyển sang node đứng trước.

**Bước 5:** Trả về list kết quả.

## 5. Chi phí thuật toán

Gọi `n` là số bài hiện có trong lịch sử.

| Chức năng | Độ phức tạp thời gian | Giải thích |
|---|---|---|
| `record()` | O(n) | Cần duyệt tìm bài đã tồn tại |
| `remove_song()` | O(n) | Cần duyệt tìm node cần xóa |
| `to_lines()` | O(n) | Duyệt toàn bộ danh sách từ head |
| `to_lines_oldest_first()` | O(n) | Duyệt toàn bộ danh sách từ tail |
| `_detach(node)` | O(1) | Chỉ sửa liên kết của node kề |
| `_add_to_head(node)` | O(1) | Chỉ sửa liên kết ở đầu danh sách |

### Phân tích riêng record()

| Thao tác | Độ phức tạp |
|---|---|
| Chuẩn hóa mã bài và tên bài | O(k), với k là tổng độ dài chuỗi đầu vào |
| Tìm bài đã tồn tại | O(n) |
| Kiểm tra bài có ở đầu không | O(1) |
| Gỡ node cũ | O(1) |
| Đưa node lên đầu | O(1) |
| Tạo node mới | O(1) |
| Kiểm tra vượt limit | O(1) |
| Gỡ bài cũ nhất ở tail | O(1) |

**Kết luận:**

Trong `record()`, bước tìm kiếm bài hát là O(n), các thao tác sửa liên kết và thêm hoặc gỡ node đều là O(1).

Vì vậy, độ phức tạp thời gian tổng thể của `record()` là O(n), nếu coi độ dài chuỗi đầu vào là giới hạn.

## 6. Bộ dữ liệu kiểm thử

### Trường hợp 1: Ghi bài mới

Đầu vào:

- `record("ZM001", "Bình minh trên phố")`

Kết quả:

`Đã ghi: ZM001 - Bình minh trên phố`

Kiểm tra:

- `head` và `tail` cùng trỏ đến node ZM001.
- `size = 1`.

### Trường hợp 2: Chuẩn hóa dữ liệu

Đầu vào:

- `record(" zm002 ", " Mưa đêm ")`

Kết quả:

`Đã ghi: ZM002 - Mưa đêm`

### Trường hợp 3: Nghe lại bài ở giữa

Lịch sử:

ZM003 ↔ ZM002 ↔ ZM001

Đầu vào:

`record("zm002", "Mưa đêm")`

Kết quả:

ZM002 ↔ ZM003 ↔ ZM001

`size` không thay đổi.

### Trường hợp 4: Nghe lại bài ở cuối

Lịch sử:

ZM003 ↔ ZM002 ↔ ZM001

Đầu vào:

`record("ZM001", "Bình minh trên phố")`

Kết quả:

ZM001 ↔ ZM003 ↔ ZM002

`tail` phải chuyển sang ZM002.

### Trường hợp 5: Nghe lại bài ở đầu

Đầu vào:

`record("ZM003", "Đường về nhà")`

Kết quả:

`Bài ZM003 đang ở đầu lịch sử.`

Danh sách giữ nguyên.

### Trường hợp 6: Vượt quá limit

Giả sử `limit = 3`.

Lịch sử:

ZM003 ↔ ZM002 ↔ ZM001

Ghi thêm ZM004.

Kết quả:

ZM004 ↔ ZM003 ↔ ZM002

ZM001 bị loại khỏi lịch sử.

### Trường hợp 7: Xóa bài

- Xóa bài ở đầu.
- Xóa bài ở giữa.
- Xóa bài ở cuối.
- Xóa node duy nhất.
- Xóa mã bài không tồn tại.

Kiểm tra lại `head`, `tail`, `size` sau mỗi thao tác.

### Trường hợp 8: Hiển thị lịch sử

Kiểm tra:

- Hiển thị mới đến cũ bằng `to_lines()`.
- Hiển thị cũ đến mới bằng `to_lines_oldest_first()`.
- Danh sách rỗng trả về `["Chưa có lịch sử nghe."]`.

## 7. Các điều kiện cần đảm bảo

Sau mỗi thao tác, cần đảm bảo:

1. `size` luôn bằng số node thực tế.
2. Danh sách rỗng thì `head` và `tail` đều bằng `None`.
3. Danh sách không rỗng thì `head.prev = None`.
4. Danh sách không rỗng thì `tail.next = None`.
5. Duyệt từ `head` bằng `next` phải đi qua đúng tất cả node.
6. Duyệt từ `tail` bằng `prev` phải đi qua đúng tất cả node theo thứ tự ngược lại.
7. Không có hai bài trùng mã trong lịch sử.
8. `size` không được vượt quá `limit`.
9. Nghe lại bài cũ phải di chuyển node cũ, không tạo node mới.
10. Không sử dụng list Python để lưu trữ lịch sử; list chỉ dùng làm kết quả của hai phương thức hiển thị.