#include <iostream>
#include <vector>
using namespace std;

// Структура узла
struct Node {
    long data;
    Node* next;
};

// Глобальные переменные для очереди
static Node* head = nullptr;
static Node* tail = nullptr;
static int count = 0;

extern "C" {

    // Инициализация (очистка)
    void init_queue() {
        while (head != nullptr) {
            Node* temp = head;
            head = head->next;
            delete temp;
        }
        tail = nullptr;
        count = 0;
    }

    // Проверка на пустоту (НОВОЕ ИМЯ - is_queue_empty)
    bool is_queue_empty() {
        return head == nullptr;
    }

    // Добавление элемента
    void push(long value) {
        Node* newNode = new Node();
        newNode->data = value;
        newNode->next = nullptr;
        
        if (is_queue_empty()) {  // ИЗМЕНЕНО
            head = newNode;
        } else {
            tail->next = newNode;
        }
        tail = newNode;
        count++;
    }

    // Удаление элемента
    bool pop(long* value) {
        if (is_queue_empty()) {  // ИЗМЕНЕНО
            return false;
        }
        
        Node* temp = head;
        *value = temp->data;
        head = head->next;
        
        if (head == nullptr) {
            tail = nullptr;
        }
        
        delete temp;
        count--;
        return true;
    }

    // Просмотр первого элемента
    bool peek(long* value) {
        if (is_queue_empty()) {  // ИЗМЕНЕНО
            return false;
        }
        *value = head->data;
        return true;
    }

    // Очистка очереди
    void clear() {
        init_queue();
    }

    // Получить количество элементов
    int get_count() {
        return count;
    }

    // Получить все элементы
    int get_all_elements(long* buffer, int buffer_size) {
        Node* current = head;
        int i = 0;
        while (current != nullptr && i < buffer_size) {
            buffer[i] = current->data;
            current = current->next;
            i++;
        }
        return i;
    }
}