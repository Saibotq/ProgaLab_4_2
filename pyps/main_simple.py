import tkinter as tk
from tkinter import ttk, messagebox
from queue_python import Queue as PythonQueue
import ctypes
import os

# Пытаемся загрузить C++ модули
try:
    # Указываем полный путь к DLL
    dll_path_dynamic = os.path.join(os.path.dirname(__file__), "queue_dynamic.dll")
    dll_path_stl = os.path.join(os.path.dirname(__file__), "queue_stl.dll")

    dynamic_dll = ctypes.CDLL(dll_path_dynamic)
    stl_dll = ctypes.CDLL(dll_path_stl)

    # Настраиваем функции для dynamic
    dynamic_dll.init_queue.argtypes = []
    dynamic_dll.is_queue_empty.argtypes = []
    dynamic_dll.is_queue_empty.restype = ctypes.c_bool
    dynamic_dll.push.argtypes = [ctypes.c_long]
    dynamic_dll.pop.argtypes = [ctypes.POINTER(ctypes.c_long)]
    dynamic_dll.pop.restype = ctypes.c_bool
    dynamic_dll.peek.argtypes = [ctypes.POINTER(ctypes.c_long)]
    dynamic_dll.peek.restype = ctypes.c_bool
    dynamic_dll.clear.argtypes = []
    dynamic_dll.get_count.argtypes = []
    dynamic_dll.get_count.restype = ctypes.c_int
    dynamic_dll.get_all_elements.argtypes = [ctypes.POINTER(ctypes.c_long), ctypes.c_int]
    dynamic_dll.get_all_elements.restype = ctypes.c_int

    # Настраиваем функции для STL
    stl_dll.init_queue_stl.argtypes = []
    stl_dll.is_empty_stl.argtypes = []
    stl_dll.is_empty_stl.restype = ctypes.c_bool
    stl_dll.push_stl.argtypes = [ctypes.c_long]
    stl_dll.pop_stl.argtypes = [ctypes.POINTER(ctypes.c_long)]
    stl_dll.pop_stl.restype = ctypes.c_bool
    stl_dll.peek_stl.argtypes = [ctypes.POINTER(ctypes.c_long)]
    stl_dll.peek_stl.restype = ctypes.c_bool
    stl_dll.clear_stl.argtypes = []
    stl_dll.get_count_stl.argtypes = []
    stl_dll.get_count_stl.restype = ctypes.c_int
    stl_dll.get_all_elements_stl.argtypes = [ctypes.POINTER(ctypes.c_long), ctypes.c_int]
    stl_dll.get_all_elements_stl.restype = ctypes.c_int

    # Инициализируем очереди
    dynamic_dll.init_queue()
    stl_dll.init_queue_stl()

    CPP_AVAILABLE = True
    print("C++ модули успешно загружены!")

except Exception as e:
    print(f"Ошибка загрузки C++ модулей: {e}")
    CPP_AVAILABLE = False


class QueueCPP:
    def __init__(self, dll, is_stl=False):
        self.dll = dll
        self.is_stl = is_stl

    def is_empty(self):
        if self.is_stl:
            return self.dll.is_empty_stl()
        else:
            return self.dll.is_queue_empty()

    def push(self, value):
        if self.is_stl:
            self.dll.push_stl(value)
        else:
            self.dll.push(value)
        return True

    def pop(self):
        value = ctypes.c_long()
        if self.is_stl:
            success = self.dll.pop_stl(ctypes.byref(value))
        else:
            success = self.dll.pop(ctypes.byref(value))
        return value.value, success

    def peek(self):
        value = ctypes.c_long()
        if self.is_stl:
            success = self.dll.peek_stl(ctypes.byref(value))
        else:
            success = self.dll.peek(ctypes.byref(value))
        return value.value, success

    def clear(self):
        if self.is_stl:
            self.dll.clear_stl()
        else:
            self.dll.clear()

    def get_all_elements(self):
        buffer = (ctypes.c_long * 100)()
        if self.is_stl:
            count = self.dll.get_all_elements_stl(buffer, 100)
        else:
            count = self.dll.get_all_elements(buffer, 100)
        return [buffer[i] for i in range(count)]

    def __len__(self):
        if self.is_stl:
            return self.dll.get_count_stl()
        else:
            return self.dll.get_count()


class QueueApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Очередь - Визуализация (Python + C++)")
        self.root.geometry("900x650")

        # Текущая реализация
        self.queue = None
        self.current_impl = tk.StringVar(value="python")

        self.setup_ui()
        self.switch_queue()
        self.update_display()

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        title = ttk.Label(main_frame, text="Очередь (Queue) с поддержкой C++", font=('Arial', 16, 'bold'))
        title.pack(pady=10)

        # Выбор реализации
        impl_frame = ttk.LabelFrame(main_frame, text="Выбор реализации", padding="10")
        impl_frame.pack(fill=tk.X, pady=5)

        ttk.Radiobutton(impl_frame, text="Python (динамическая память)",
                        variable=self.current_impl, value="python",
                        command=self.switch_queue).pack(anchor=tk.W)

        if CPP_AVAILABLE:
            ttk.Radiobutton(impl_frame, text="C++ (динамическая память)",
                            variable=self.current_impl, value="cpp_dynamic",
                            command=self.switch_queue).pack(anchor=tk.W)
            ttk.Radiobutton(impl_frame, text="C++ (STL)",
                            variable=self.current_impl, value="cpp_stl",
                            command=self.switch_queue).pack(anchor=tk.W)
        else:
            ttk.Label(impl_frame, text="C++ модули не загружены", foreground="red").pack(anchor=tk.W)

        # Панель операций
        operations = ttk.LabelFrame(main_frame, text="Операции", padding="10")
        operations.pack(fill=tk.X, pady=10)

        ttk.Label(operations, text="Число:").grid(row=0, column=0)
        self.entry_value = ttk.Entry(operations, width=15)
        self.entry_value.grid(row=0, column=1, padx=5)
        ttk.Button(operations, text="Добавить (Push)", command=self.push_element).grid(row=0, column=2)

        ttk.Button(operations, text="Удалить (Pop)", command=self.pop_element).grid(row=1, column=0, columnspan=3,
                                                                                    pady=5)
        ttk.Button(operations, text="Показать первый (Peek)", command=self.peek_element).grid(row=2, column=0,
                                                                                              columnspan=3, pady=5)
        ttk.Button(operations, text="Очистить очередь", command=self.clear_queue).grid(row=3, column=0, columnspan=3,
                                                                                       pady=5)

        self.count_label = ttk.Label(operations, text="Элементов в очереди: 0")
        self.count_label.grid(row=4, column=0, columnspan=3, pady=5)

        # Визуализация
        viz_frame = ttk.LabelFrame(main_frame, text="Визуализация очереди", padding="10")
        viz_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        self.canvas = tk.Canvas(viz_frame, bg='white', height=250)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Лог
        self.log_text = tk.Text(main_frame, height=8, wrap=tk.WORD)
        self.log_text.pack(fill=tk.X, pady=10)

        self.status = ttk.Label(main_frame, text="Готов", relief=tk.SUNKEN, anchor=tk.W)
        self.status.pack(fill=tk.X)

    def switch_queue(self):
        """Переключение реализации очереди"""
        impl = self.current_impl.get()

        if impl == "python":
            self.queue = PythonQueue()
            self.log("Переключено на Python реализацию")
        elif impl == "cpp_dynamic" and CPP_AVAILABLE:
            self.queue = QueueCPP(dynamic_dll, is_stl=False)
            self.log("Переключено на C++ реализацию (динамическая память)")
        elif impl == "cpp_stl" and CPP_AVAILABLE:
            self.queue = QueueCPP(stl_dll, is_stl=True)
            self.log("Переключено на C++ реализацию (STL)")

        self.update_display()

    def push_element(self):
        try:
            value = int(self.entry_value.get())
            self.queue.push(value)
            self.log(f"✓ Добавлен элемент: {value} (реализация: {self.current_impl.get()})")
            self.entry_value.delete(0, tk.END)
            self.update_display()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите целое число!")

    def pop_element(self):
        if self.queue.is_empty():
            messagebox.showwarning("Ошибка", "Невозможно выполнить Pop: очередь пуста!")
            self.log("✗ Ошибка: попытка удаления из пустой очереди")
            return
        value, _ = self.queue.pop()
        self.log(f"✓ Удален элемент: {value}")
        self.update_display()

    def peek_element(self):
        if self.queue.is_empty():
            messagebox.showinfo("Информация", "Очередь пуста")
            return
        value, _ = self.queue.peek()
        messagebox.showinfo("Первый элемент", f"Первый элемент очереди: {value}")

    def clear_queue(self):
        if messagebox.askyesno("Подтверждение", "Очистить всю очередь?"):
            self.queue.clear()
            self.log("✓ Очередь очищена")
            self.update_display()

    def update_display(self):
        self.count_label.config(text=f"Элементов в очереди: {len(self.queue)}")

        self.canvas.delete("all")
        elements = self.queue.get_all_elements()

        if not elements:
            self.canvas.create_text(450, 125, text="Очередь пуста", font=('Arial', 14), fill='gray')
            return

        x = 50
        y = 100
        width = 80
        height = 50

        self.canvas.create_text(x - 20, y + 25, text="Head →", font=('Arial', 10, 'bold'))

        for i, elem in enumerate(elements):
            self.canvas.create_rectangle(x, y, x + width, y + height, fill='lightblue', outline='black', width=2)
            self.canvas.create_text(x + width // 2, y + height // 2, text=str(elem), font=('Arial', 12, 'bold'))

            if i < len(elements) - 1:
                self.canvas.create_line(x + width, y + 25, x + width + 20, y + 25, arrow=tk.LAST)
            x += width + 30

        self.canvas.create_text(x - 15, y + 25, text="← Tail", font=('Arial', 10, 'bold'))

    def log(self, message):
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.status.config(text=message)


if __name__ == "__main__":
    root = tk.Tk()
    app = QueueApp(root)
    root.mainloop()