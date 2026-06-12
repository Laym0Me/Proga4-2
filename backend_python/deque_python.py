class DequePython:
    def __init__(self):
        self._data = []

    def push_left(self, value: int):
        self._data.insert(0, value)

    def push_right(self, value: int):
        self._data.append(value)

    def pop_left(self):
        if not self._data:
            raise IndexError("Дек пуст")
        return self._data.pop(0)

    def pop_right(self):
        if not self._data:
            raise IndexError("Дек пуст")
        return self._data.pop()

    def size(self) -> int:
        return len(self._data)

    def get_elements(self):
        return self._data.copy()

    def reverse(self):
        self._data.reverse()

    def is_empty(self) -> bool:
        return len(self._data) == 0