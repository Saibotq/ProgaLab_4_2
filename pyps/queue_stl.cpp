#include <iostream>
#include <queue>
#include <vector>
using namespace std;

// Глобальная STL очередь
static queue<long> q;

extern "C" {

    // Инициализация
    void init_queue_stl() {
        while (!q.empty()) {
            q.pop();
        }
    }

    // Проверка на пустоту
    bool is_empty_stl() {
        return q.empty();
    }

    // Добавление элемента
    void push_stl(long value) {
        q.push(value);
    }

    // Удаление элемента
    bool pop_stl(long* value) {
        if (q.empty()) {
            return false;
        }
        *value = q.front();
        q.pop();
        return true;
    }

    // Просмотр первого элемента
    bool peek_stl(long* value) {
        if (q.empty()) {
            return false;
        }
        *value = q.front();
        return true;
    }

    // Очистка
    void clear_stl() {
        while (!q.empty()) {
            q.pop();
        }
    }

    // Количество элементов
    int get_count_stl() {
        return q.size();
    }

    // Получить все элементы
    int get_all_elements_stl(long* buffer, int buffer_size) {
        queue<long> temp = q;
        int i = 0;
        while (!temp.empty() && i < buffer_size) {
            buffer[i] = temp.front();
            temp.pop();
            i++;
        }
        return i;
    }
}