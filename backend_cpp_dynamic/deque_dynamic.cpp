#include "deque_dynamic.h"
#include <cstdlib>
#include <new>

struct Node {
    int data;
    Node* prev;
    Node* next;
};

struct Deque {
    Node* head;
    Node* tail;
    int count;
};

static Node* create_node(int value) {
    Node* node = (Node*)malloc(sizeof(Node));
    if (node) {
        node->data = value;
        node->prev = nullptr;
        node->next = nullptr;
    }
    return node;
}

EXPORT void* create_deque() {
    Deque* d = (Deque*)malloc(sizeof(Deque));
    if (d) {
        d->head = nullptr;
        d->tail = nullptr;
        d->count = 0;
    }
    return static_cast<void*>(d);
}

EXPORT void destroy_deque(void* deque) {
    if (!deque) return;
    Deque* d = static_cast<Deque*>(deque);
    Node* temp = d->head;
    while (temp) {
        Node* next = temp->next;
        free(temp);
        temp = next;
    }
    free(d);
}

EXPORT void push_left(void* deque, int value) {
    if (!deque) return;
    Deque* d = static_cast<Deque*>(deque);
    Node* new_node = create_node(value);
    if (!new_node) return;

    new_node->next = d->head;
    if (d->head == nullptr) {
        d->tail = new_node;
    } else {
        d->head->prev = new_node;
    }
    d->head = new_node;
    d->count++;
}

EXPORT void push_right(void* deque, int value) {
    if (!deque) return;
    Deque* d = static_cast<Deque*>(deque);
    Node* new_node = create_node(value);
    if (!new_node) return;

    new_node->prev = d->tail;
    if (d->tail == nullptr) {
        d->head = new_node;
    } else {
        d->tail->next = new_node;
    }
    d->tail = new_node;
    d->count++;
}

EXPORT int pop_left(void* deque, int* error_flag) {
    if (error_flag) *error_flag = 0;
    if (!deque) {
        if (error_flag) *error_flag = 1;
        return 0;
    }
    Deque* d = static_cast<Deque*>(deque);
    if (d->head == nullptr) {
        if (error_flag) *error_flag = 1;
        return 0;
    }

    Node* temp = d->head;
    int value = temp->data;
    d->head = d->head->next;
    if (d->head == nullptr) {
        d->tail = nullptr;
    } else {
        d->head->prev = nullptr;
    }
    free(temp);
    d->count--;
    return value;
}

EXPORT int pop_right(void* deque, int* error_flag) {
    if (error_flag) *error_flag = 0;
    if (!deque) {
        if (error_flag) *error_flag = 1;
        return 0;
    }
    Deque* d = static_cast<Deque*>(deque);
    if (d->tail == nullptr) {
        if (error_flag) *error_flag = 1;
        return 0;
    }

    Node* temp = d->tail;
    int value = temp->data;
    d->tail = d->tail->prev;
    if (d->tail == nullptr) {
        d->head = nullptr;
    } else {
        d->tail->next = nullptr;
    }
    free(temp);
    d->count--;
    return value;
}

EXPORT int deque_size(void* deque) {
    if (!deque) return 0;
    Deque* d = static_cast<Deque*>(deque);
    return d->count;
}

EXPORT void get_elements(void* deque, int* buffer) {
    if (!deque || !buffer) return;
    Deque* d = static_cast<Deque*>(deque);
    Node* cur = d->head;
    int idx = 0;
    while (cur) {
        buffer[idx++] = cur->data;
        cur = cur->next;
    }
}

EXPORT void reverse_deque(void* deque) {
    if (!deque) return;
    Deque* d = static_cast<Deque*>(deque);
    if (d->count < 2) return;

    Node* cur = d->head;
    while (cur) {
        Node* temp = cur->prev;
        cur->prev = cur->next;
        cur->next = temp;
        cur = cur->prev;
    }
    Node* temp = d->head;
    d->head = d->tail;
    d->tail = temp;
}

EXPORT int is_empty(void* deque) {
    if (!deque) return 1;
    Deque* d = static_cast<Deque*>(deque);
    return (d->head == nullptr) ? 1 : 0;
}