#ifndef DEQUE_DYNAMIC_H
#define DEQUE_DYNAMIC_H

#ifdef _WIN32
    #ifdef BUILD_DLL
        #define EXPORT __declspec(dllexport)
    #else
        #define EXPORT __declspec(dllimport)
    #endif
#else
    #define EXPORT __attribute__((visibility("default")))
#endif

#ifdef __cplusplus
extern "C" {
#endif
    EXPORT void* create_deque();

    EXPORT void destroy_deque(void* deque);

    EXPORT void push_left(void* deque, int value);

    EXPORT void push_right(void* deque, int value);

    EXPORT int pop_left(void* deque, int* error_flag);

    EXPORT int pop_right(void* deque, int* error_flag);

    EXPORT int deque_size(void* deque);

    EXPORT void get_elements(void* deque, int* buffer);

    EXPORT void reverse_deque(void* deque);

    EXPORT int is_empty(void* deque);

#ifdef __cplusplus
}
#endif

#endif