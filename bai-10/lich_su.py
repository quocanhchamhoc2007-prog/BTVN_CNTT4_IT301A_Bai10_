
"""Lịch sử nghe gần đây: danh sách liên kết đôi, bài vừa nghe nằm ở đầu. Mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class RecentHistory:
    def __init__(self, limit=4):
        self.head = None      # bài vừa nghe gần nhất
        self.tail = None      # bài nghe lâu nhất
        self.size = 0         # số bài trong lịch sử
        self.limit = limit    # số bài tối đa được giữ

    def _find_node(self, code):
        """Tìm node theo mã bài."""
        current = self.head

        while current is not None:
            song_code = current.value.split(" - ", 1)[0]

            if song_code == code:
                return current

            current = current.next

        return None

    def _detach(self, node):
        """Gỡ một node khỏi danh sách liên kết đôi."""

        if node.prev is not None:
            # Nối node trước với node sau.
            node.prev.next = node.next
        else:
            # Node đầu: chuyển head sang node kế tiếp.
            self.head = node.next

        if node.next is not None:
            # Nối node sau với node trước.
            node.next.prev = node.prev
        else:
            # Node cuối: chuyển tail về node trước.
            self.tail = node.prev

        # Tách node khỏi danh sách.
        node.prev = None
        node.next = None
        self.size -= 1

    def _add_to_head(self, node):
        """Đưa một node vào đầu danh sách."""

        node.prev = None
        node.next = self.head

        if self.head is not None:
            # Node đầu cũ liên kết ngược với node mới.
            self.head.prev = node
        else:
            # Danh sách rỗng: node mới cũng là node cuối.
            self.tail = node

        self.head = node
        self.size += 1

    def record(self, code, title):
        """Ghi nhận một lượt nghe."""

        code = code.strip().upper()
        title = title.strip()
        value = f"{code} - {title}"

        # Tìm bài đã tồn tại.
        node = self._find_node(code)

        if node is not None:
            # Bài đã ở đầu thì không cần thay đổi.
            if node is self.head:
                return f"Bài {code} đang ở đầu lịch sử."

            # Gỡ node cũ và đưa chính node đó lên đầu.
            self._detach(node)
            self._add_to_head(node)

            return f"Đã đưa lên đầu: {node.value}"

        # Bài chưa có: tạo node mới và thêm vào đầu.
        new_node = Node(value)
        self._add_to_head(new_node)

        # Nếu vượt giới hạn thì loại bài cũ nhất.
        if self.size > self.limit:
            oldest_value = self.tail.value
            self._detach(self.tail)

            return (
                f"Đã ghi: {value} "
                f"(bỏ bài cũ nhất: {oldest_value})"
            )

        return f"Đã ghi: {value}"

    def remove_song(self, code):
        """Xóa một bài khỏi lịch sử."""

        code = code.strip().upper()

        node = self._find_node(code)

        if node is None:
            return f"Không tìm thấy bài {code} trong lịch sử."

        value = node.value
        self._detach(node)

        return f"Đã xóa khỏi lịch sử: {value}"

    def to_lines(self):
        """Trả về list các dòng, bài vừa nghe gần nhất đứng trước."""

        if self.head is None:
            return ["Chưa có lịch sử nghe."]

        result = []
        current = self.head
        index = 1

        while current is not None:
            result.append(f"{index}. {current.value}")
            current = current.next
            index += 1

        return result

    def to_lines_oldest_first(self):
        """Trả về list các dòng, bài nghe lâu nhất đứng trước."""

        if self.tail is None:
            return ["Chưa có lịch sử nghe."]

        result = []
        current = self.tail
        index = 1

        while current is not None:
            result.append(f"{index}. {current.value}")
            current = current.prev
            index += 1

        return result


if __name__ == "__main__":
    history = RecentHistory(limit=4)
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("  zm002 ", " Mưa đêm "))
    print(history.record("ZM003", "Đường về nhà"))
    print(history.record("zm001", "Bình minh trên phố"))
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("ZM004", "Phố cũ"))
    print(history.record("ZM005", "Gió qua thềm"))

    for line in history.to_lines():
        print(line)

    print("Từ cũ đến mới:")

    for line in history.to_lines_oldest_first():
        print(line)

    print("Số bài trong lịch sử:", history.size)
    print(history.remove_song("ZM999"))
    print(history.remove_song("zm003"))
    print(history.remove_song("ZM005"))

    for line in history.to_lines():
        print(line)

    print("Bài cũ nhất:", history.tail.value)
