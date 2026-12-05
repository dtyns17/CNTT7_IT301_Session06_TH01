import re


class DrugArray:
    """Mảng động chứa thuốc trên quầy: capacity ban đầu 1, gấp đôi khi đầy, không thu gọn."""

    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0
        self.checks = 0

    def size(self):
        """Có sẵn. Số thuốc đang lưu."""
        return self._size

    def capacity(self):
        """Có sẵn. Số ô của vùng lưu trữ hiện tại."""
        return self._capacity

    def get(self, i):
        """Có sẵn. Phần tử tại chỉ số i (0 đến size() - 1); sai báo IndexError("Chỉ số ngoài phạm vi phần tử")."""
        if type(i) is not int or not 0 <= i < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return self._data[i]

    def _resize(self):
        new_capacity = self._capacity * 2
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
            self.copies += 1
        self._data = new_data
        self._capacity = new_capacity

    def append(self, item):
        """Thêm item vào cuối; mở rộng khi đầy."""
        if self._size == self._capacity:
            self._resize()
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        """Tìm mã, trả chỉ số hoặc None; checks tích lũy."""
        code = code.strip().upper()
        for i in range(self._size):
            self.checks += 1
            if self._data[i][0].strip().upper() == code:
                return i
        return None

    def items(self):
        """Trả danh sách các ô đang sử dụng."""
        return [self._data[i] for i in range(self._size)]


SAMPLE = [["LC101", "Panadol Extra", 24], ["LC102", "Berberin", 15], ["LC103", "Vitamin C 500mg", 40]]


def make_shelf():
    """Có sẵn. DrugArray chứa 3 thuốc mẫu (đã đặt lại copies, checks về 0)."""
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = shelf.checks = 0
    return shelf


def _quantity(qty_text):
    try:
        qty = int(qty_text)
    except (ValueError, TypeError):
        raise ValueError("Số hộp phải là số nguyên dương") from None
    if qty <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    return qty


def receive(shelf, code, name, qty_text):
    """Nhập thuốc mới hoặc cộng dồn số hộp cho mã đã tồn tại."""
    code = code.strip().upper()
    if not re.fullmatch(r"LC[0-9]{3}", code):
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")
    qty = _quantity(qty_text)
    i = shelf.find(code)
    if i is not None:
        drug = shelf.get(i)
        drug[2] += qty
        return "cộng", drug
    name = name.strip()
    if not name:
        raise ValueError("Tên thuốc không được để trống")
    drug = [code, name, qty]
    shelf.append(drug)
    return "thêm", drug


def sell(shelf, code, qty_text):
    """Bán thuốc nếu mã tồn tại và số hộp đủ."""
    code = code.strip().upper()
    qty = _quantity(qty_text)
    i = shelf.find(code)
    if i is None:
        raise ValueError(f"Không có thuốc {code}")
    drug = shelf.get(i)
    if qty > drug[2]:
        raise ValueError(f"Không đủ hàng: còn {drug[2]} hộp")
    drug[2] -= qty
    return drug
