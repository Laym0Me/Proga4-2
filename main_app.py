import tkinter as tk
from tkinter import messagebox, ttk
import ctypes
import os
import sys
from backend_python.deque_python import DequePython

try:
    import deque_stl_pybind
    PYSTL_AVAILABLE = True
except ImportError:
    PYSTL_AVAILABLE = False
    print("Предупреждение: модуль deque_stl_pybind не найден. Бэкенд C++ STL будет недоступен.")

class DequeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Дек — графическое приложение")
        self.root.geometry("650x550")
        self.root.resizable(False, False)
        self.backend_var = tk.StringVar(value="C++ Dynamic")
        self.deque_obj = None
        self.dll = None
        self.current_backend = "C++ Dynamic"
        self.create_widgets()
        self.init_backend()

    def create_widgets(self):
        frame_top = tk.Frame(self.root)
        frame_top.pack(pady=10)

        tk.Label(frame_top, text="Выберите реализацию дека:").pack(side=tk.LEFT, padx=5)
        backends = ["C++ Dynamic", "C++ STL", "Python"]
        if not PYSTL_AVAILABLE:
            backends.remove("C++ STL")
            self.backend_var.set("C++ Dynamic")

        backend_combobox = ttk.Combobox(frame_top, textvariable=self.backend_var,values=backends,state="readonly", width=20)
        backend_combobox.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_top, text="Применить", command=self.switch_backend).pack(side=tk.LEFT, padx=5)

        frame_display = tk.LabelFrame(self.root, text="Содержимое дека (голова ←→ хвост)", padx=10, pady=10)
        frame_display.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        text_frame = tk.Frame(frame_display)
        text_frame.pack(fill=tk.BOTH, expand=True)
        h_scroll = tk.Scrollbar(text_frame, orient=tk.HORIZONTAL)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        v_scroll = tk.Scrollbar(text_frame, orient=tk.VERTICAL)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.text_display = tk.Text(
            text_frame,
            height=8,
            font=("Courier", 12),
            wrap=tk.NONE,
            xscrollcommand=h_scroll.set,
            yscrollcommand=v_scroll.set,
            state=tk.DISABLED
        )
        self.text_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        h_scroll.config(command=self.text_display.xview)
        v_scroll.config(command=self.text_display.yview)

        frame_ops = tk.LabelFrame(self.root, text="Операции", padx=10, pady=10)
        frame_ops.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(frame_ops, text="Значение:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_value = tk.Entry(frame_ops, width=8)
        self.entry_value.grid(row=0, column=1, padx=5, pady=5)

        btn_left_add = tk.Button(frame_ops, text="Добавить в начало", command=self.push_left, width=18)
        btn_left_add.grid(row=0, column=2, padx=5, pady=5)

        btn_right_add = tk.Button(frame_ops, text="Добавить в конец", command=self.push_right, width=18)
        btn_right_add.grid(row=0, column=3, padx=5, pady=5)

        btn_left_pop = tk.Button(frame_ops, text="Удалить из начала", command=self.pop_left, width=18)
        btn_left_pop.grid(row=1, column=2, padx=5, pady=5)

        btn_right_pop = tk.Button(frame_ops, text="Удалить из конца", command=self.pop_right, width=18)
        btn_right_pop.grid(row=1, column=3, padx=5, pady=5)

        tk.Label(frame_ops, text="n = ").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.entry_n = tk.Entry(frame_ops, width=8)
        self.entry_n.grid(row=2, column=1, padx=5, pady=5)

        btn_pop_n_right = tk.Button(frame_ops, text="Удалить n из конца", command=self.pop_n_right, width=18)
        btn_pop_n_right.grid(row=2, column=2, padx=5, pady=5)

        btn_reverse = tk.Button(frame_ops, text="Развернуть дек", command=self.reverse_deque, width=18)
        btn_reverse.grid(row=3, column=2, padx=5, pady=5)

        btn_clear = tk.Button(frame_ops, text="Удалить дек (очистить)", command=self.clear_deque, width=18)
        btn_clear.grid(row=3, column=3, padx=5, pady=5)

        self.info_label = tk.Label(self.root, text="Количество элементов: 0", font=("Arial", 10))
        self.info_label.pack(pady=5)

        tk.Button(self.root, text="Выход", command=self.root.destroy, bg="#f0f0f0").pack(pady=10)

    def init_backend(self):
        if self.deque_obj is not None:
            self.destroy_current_deque()

        backend = self.backend_var.get()
        self.current_backend = backend

        try:
            if backend == "C++ Dynamic":
                self.load_cpp_library("dynamic")
                self.deque_obj = self.dll.create_deque()
            elif backend == "C++ STL":
                if not PYSTL_AVAILABLE:
                    raise Exception("Модуль deque_stl_pybind не найден")
                self.deque_obj = deque_stl_pybind.DequeSTL()
                self.dll = None
            else:
                self.deque_obj = DequePython()
            self.update_display()
        except Exception as e:
            messagebox.showerror("Ошибка инициализации", f"Не удалось загрузить бэкенд {backend}\n{str(e)}")
            self.deque_obj = None

    def load_cpp_library(self, variant):
        if sys.platform == "win32":
            lib_name = f"deque_{variant}.dll"
        elif sys.platform == "darwin":
            lib_name = f"libdeque_{variant}.dylib"
        else:
            lib_name = f"libdeque_{variant}.so"

        lib_path = os.path.join(os.path.dirname(__file__), "lib", lib_name)
        if not os.path.exists(lib_path):
            lib_path = lib_name

        try:
            self.dll = ctypes.CDLL(lib_path)
        except OSError as e:
            raise Exception(f"Не удалось загрузить {lib_path}\n{e}")

        self.dll.create_deque.restype = ctypes.c_void_p
        self.dll.destroy_deque.argtypes = [ctypes.c_void_p]
        self.dll.push_left.argtypes = [ctypes.c_void_p, ctypes.c_int]
        self.dll.push_right.argtypes = [ctypes.c_void_p, ctypes.c_int]
        self.dll.pop_left.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int)]
        self.dll.pop_left.restype = ctypes.c_int
        self.dll.pop_right.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int)]
        self.dll.pop_right.restype = ctypes.c_int
        self.dll.deque_size.argtypes = [ctypes.c_void_p]
        self.dll.deque_size.restype = ctypes.c_int
        self.dll.get_elements.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int)]
        self.dll.reverse_deque.argtypes = [ctypes.c_void_p]
        self.dll.is_empty.argtypes = [ctypes.c_void_p]
        self.dll.is_empty.restype = ctypes.c_int

    def destroy_current_deque(self):
        if self.deque_obj is None:
            return
        if self.current_backend == "C++ Dynamic" and self.dll:
            self.dll.destroy_deque(self.deque_obj)
        self.deque_obj = None

    def switch_backend(self):
        self.init_backend()
        self.update_display()

    def get_current_elements(self):
        if self.deque_obj is None:
            return []
        if self.current_backend == "C++ Dynamic":
            sz = self.dll.deque_size(self.deque_obj)
            if sz == 0:
                return []
            buf = (ctypes.c_int * sz)()
            self.dll.get_elements(self.deque_obj, buf)
            return list(buf)
        else:
            return self.deque_obj.get_elements()

    def update_display(self):
        self.text_display.config(state=tk.NORMAL)
        self.text_display.delete(1.0, tk.END)
        elems = self.get_current_elements()
        if elems:
            display_str = " ↔ ".join(str(x) for x in elems)
            self.text_display.insert(tk.END, display_str)
        else:
            self.text_display.insert(tk.END, "(дек пуст)")
        self.text_display.config(state=tk.DISABLED)

        if self.deque_obj is None:
            cnt = 0
        elif self.current_backend == "C++ Dynamic":
            cnt = self.dll.deque_size(self.deque_obj)
        else:
            cnt = self.deque_obj.size()
        self.info_label.config(text=f"Количество элементов: {cnt}")

    def handle_error(self, func_name):
        messagebox.showerror("Ошибка", f"Операция '{func_name}' невозможна: дек пуст или не инициализирован.")

    def push_left(self):
        if self.deque_obj is None:
            self.handle_error("Добавление в начало")
            return
        try:
            val = int(self.entry_value.get())
        except ValueError:
            messagebox.showerror("Ошибка", "Введите целое число")
            return
        if self.current_backend == "C++ Dynamic":
            self.dll.push_left(self.deque_obj, val)
        else:
            self.deque_obj.push_left(val)
        self.update_display()
        self.entry_value.delete(0, tk.END)

    def push_right(self):
        if self.deque_obj is None:
            self.handle_error("Добавление в конец")
            return
        try:
            val = int(self.entry_value.get())
        except ValueError:
            messagebox.showerror("Ошибка", "Введите целое число")
            return
        if self.current_backend == "C++ Dynamic":
            self.dll.push_right(self.deque_obj, val)
        else:
            self.deque_obj.push_right(val)
        self.update_display()
        self.entry_value.delete(0, tk.END)

    def pop_left(self):
        if self.deque_obj is None:
            self.handle_error("Удаление из начала")
            return
        try:
            if self.current_backend == "C++ Dynamic":
                error_flag = ctypes.c_int(0)
                val = self.dll.pop_left(self.deque_obj, ctypes.byref(error_flag))
                if error_flag.value:
                    self.handle_error("Удаление из начала")
                    return
            else:
                val = self.deque_obj.pop_left()
        except Exception as e:
            self.handle_error("Удаление из начала")
            return
        messagebox.showinfo("Удалено", f"Удалён элемент: {val}")
        self.update_display()

    def pop_right(self):
        if self.deque_obj is None:
            self.handle_error("Удаление из конца")
            return
        try:
            if self.current_backend == "C++ Dynamic":
                error_flag = ctypes.c_int(0)
                val = self.dll.pop_right(self.deque_obj, ctypes.byref(error_flag))
                if error_flag.value:
                    self.handle_error("Удаление из конца")
                    return
            else:
                val = self.deque_obj.pop_right()
        except Exception as e:
            self.handle_error("Удаление из конца")
            return
        messagebox.showinfo("Удалено", f"Удалён элемент: {val}")
        self.update_display()

    def pop_n_right(self):
        """Удаляет n элементов с конца дека."""
        if self.deque_obj is None:
            self.handle_error("Удаление n элементов из конца")
            return

        try:
            n = int(self.entry_n.get())
            if n <= 0:
                messagebox.showerror("Ошибка", "n должно быть положительным целым числом")
                return
        except ValueError:
            messagebox.showerror("Ошибка", "Введите целое положительное число n")
            return

        if self.current_backend == "C++ Dynamic":
            size = self.dll.deque_size(self.deque_obj)
        else:
            size = self.deque_obj.size()

        if size == 0:
            messagebox.showerror("Ошибка", "Дек пуст, нечего удалять")
            return

        if n > size:
            answer = messagebox.askyesno(
                "Предупреждение",
                f"В деке всего {size} элементов, а запрошено удалить {n}. Удалить все {size} элементов?"
            )
            if not answer:
                return
            n = size

        removed = []
        error_occurred = False
        for _ in range(n):
            try:
                if self.current_backend == "C++ Dynamic":
                    error_flag = ctypes.c_int(0)
                    val = self.dll.pop_right(self.deque_obj, ctypes.byref(error_flag))
                    if error_flag.value:
                        error_occurred = True
                        break
                    removed.append(val)
                else:
                    val = self.deque_obj.pop_right()
                    removed.append(val)
            except Exception:
                error_occurred = True
                break

        if error_occurred:
            messagebox.showerror("Ошибка", "Неожиданная ошибка при удалении (возможно, дек опустел раньше времени)")
        else:
            self.update_display()
            messagebox.showinfo("Удаление", f"Удалено {len(removed)} элементов с конца: {', '.join(map(str, removed))}")

        self.entry_n.delete(0, tk.END)

    def reverse_deque(self):
        if self.deque_obj is None:
            self.handle_error("Разворот")
            return
        if self.current_backend == "C++ Dynamic":
            self.dll.reverse_deque(self.deque_obj)
        else:
            self.deque_obj.reverse()
        self.update_display()
        messagebox.showinfo("Готово", "Дек развёрнут")

    def clear_deque(self):
        if self.deque_obj is None:
            self.handle_error("Очистка")
            return
        if self.current_backend == "C++ Dynamic":
            self.dll.destroy_deque(self.deque_obj)
            self.deque_obj = self.dll.create_deque()
        else:
            self.deque_obj.clear()
        self.update_display()
        messagebox.showinfo("Очистка", "Дек очищен")

if __name__ == "__main__":
    root = tk.Tk()
    app = DequeApp(root)
    root.mainloop()