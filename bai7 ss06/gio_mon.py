"""Giỏ món GrabFood, cài đặt bằng mảng động."""


class Basket:
    
    def __init__(self, items=()):
        self._capacity = max(1, len(items))
        self._size = 0
        self._data = [None] * self._capacity
        self.moves = self.checks = 0
        for item in items:
            self._data[self._size] = item
            self._size += 1

    def __len__(self):
        return self._size

    def items(self):
        return [self._data[j] for j in range(self._size)]

    def _normalize_index(self, index):
        if index < 0:
            index += self._size
        if not 0 <= index < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return index

    def pop(self, index=-1):
       
        pos = self._normalize_index(index)
        picked_item = self._data[pos]

        cursor = pos
        while cursor < self._size - 1:
            self._data[cursor] = self._data[cursor + 1]
            self.moves += 1
            cursor += 1

        self._size -= 1
        self._data[self._size] = None
        return picked_item

    def remove(self, value):
       
        for idx in range(self._size):
            self.checks += 1
            if self._data[idx] == value:
                self.pop(idx)
                return
        raise ValueError("không tìm thấy món")


if __name__ == "__main__":
    gio_hang = Basket(["Phở bò", "Trà đá", "Bánh mì", "Trà đá", "Chè"])
    print("Lấy món cuối:", gio_hang.pop(), "| giỏ:", gio_hang.items())
    print("Lấy món đầu:", gio_hang.pop(0), "| giỏ:", gio_hang.items())
    gio_hang.remove("Trà đá")
    print("Bỏ một Trà đá:", gio_hang.items(), "| số món:", len(gio_hang))
    try:
        gio_hang.remove("Cơm tấm")
    except ValueError as err:
        print("Bỏ Cơm tấm:", err)