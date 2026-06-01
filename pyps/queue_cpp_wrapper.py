import ctypes
import os


class QueueCPP:
    """Обертка для C++ очереди (динамическая память)"""

    def __init__(self, dll_path="queue_dynamic.dll"):
        try:
            self.dll = ctypes.CDLL(dll_path)

            # Определяем типы функций (с новыми именами)
            self.dll.init_queue.argtypes = []
            self.dll.is_queue_empty.argtypes = []
            self.dll.is_queue_empty.restype = ctypes.c_bool
            self.dll.push.argtypes = [ctypes.c_long]
            self.dll.pop.argtypes = [ctypes.POINTER(ctypes.c_long)]
            self.dll.pop.restype = ctypes.c_bool
            self.dll.peek.argtypes = [ctypes.POINTER(ctypes.c_long)]
            self.dll.peek.restype = ctypes.c_bool
            self.dll.clear.argtypes = []
            self.dll.get_count.argtypes = []
            self.dll.get_count.restype = ctypes.c_int
            self.dll.get_all_elements.argtypes = [ctypes.POINTER(ctypes.c_long), ctypes.c_int]
            self.dll.get_all_elements.restype = ctypes.c_int

            self.dll.init_queue()
            self.available = True
        except Exception as e:
            print(f"C++ модуль не загружен: {e}")
            self.available = False

    def is_empty(self):
        if not self.available:
            return True
        return self.dll.is_queue_empty()  # Изменено

    def push(self, value):
        if not self.available:
            return False
        self.dll.push(value)
        return True

    def pop(self):
        if not self.available or self.is_empty():
            return None, False
        value = ctypes.c_long()
        success = self.dll.pop(ctypes.byref(value))
        return value.value, success

    def peek(self):
        if not self.available or self.is_empty():
            return None, False
        value = ctypes.c_long()
        success = self.dll.peek(ctypes.byref(value))
        return value.value, success

    def clear(self):
        if self.available:
            self.dll.clear()

    def get_all_elements(self):
        if not self.available:
            return []
        buffer = (ctypes.c_long * 100)()
        count = self.dll.get_all_elements(buffer, 100)
        return [buffer[i] for i in range(count)]

    def __len__(self):
        if not self.available:
            return 0
        return self.dll.get_count()


class QueueSTL:
    """Обертка для C++ очереди (STL)"""

    def __init__(self, dll_path="queue_stl.dll"):
        try:
            self.dll = ctypes.CDLL(dll_path)

            self.dll.init_queue_stl.argtypes = []
            self.dll.is_empty_stl.argtypes = []
            self.dll.is_empty_stl.restype = ctypes.c_bool
            self.dll.push_stl.argtypes = [ctypes.c_long]
            self.dll.pop_stl.argtypes = [ctypes.POINTER(ctypes.c_long)]
            self.dll.pop_stl.restype = ctypes.c_bool
            self.dll.peek_stl.argtypes = [ctypes.POINTER(ctypes.c_long)]
            self.dll.peek_stl.restype = ctypes.c_bool
            self.dll.clear_stl.argtypes = []
            self.dll.get_count_stl.argtypes = []
            self.dll.get_count_stl.restype = ctypes.c_int
            self.dll.get_all_elements_stl.argtypes = [ctypes.POINTER(ctypes.c_long), ctypes.c_int]
            self.dll.get_all_elements_stl.restype = ctypes.c_int

            self.dll.init_queue_stl()
            self.available = True
        except Exception as e:
            print(f"C++ STL модуль не загружен: {e}")
            self.available = False

    def is_empty(self):
        if not self.available:
            return True
        return self.dll.is_empty_stl()

    def push(self, value):
        if not self.available:
            return False
        self.dll.push_stl(value)
        return True

    def pop(self):
        if not self.available or self.is_empty():
            return None, False
        value = ctypes.c_long()
        success = self.dll.pop_stl(ctypes.byref(value))
        return value.value, success

    def peek(self):
        if not self.available or self.is_empty():
            return None, False
        value = ctypes.c_long()
        success = self.dll.peek_stl(ctypes.byref(value))
        return value.value, success

    def clear(self):
        if self.available:
            self.dll.clear_stl()

    def get_all_elements(self):
        if not self.available:
            return []
        buffer = (ctypes.c_long * 100)()
        count = self.dll.get_all_elements_stl(buffer, 100)
        return [buffer[i] for i in range(count)]

    def __len__(self):
        if not self.available:
            return 0
        return self.dll.get_count_stl()