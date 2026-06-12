#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <deque>
#include <stdexcept>

namespace py = pybind11;

class DequeSTL {
private:
    std::deque<int> data;

public:
    DequeSTL() = default;

    void push_left(int value) {
        data.push_front(value);
    }

    void push_right(int value) {
        data.push_back(value);
    }

    int pop_left() {
        if (data.empty())
            throw std::runtime_error("Дек пуст");
        int val = data.front();
        data.pop_front();
        return val;
    }

    int pop_right() {
        if (data.empty())
            throw std::runtime_error("Дек пуст");
        int val = data.back();
        data.pop_back();
        return val;
    }

    int size() const {
        return static_cast<int>(data.size());
    }

    std::vector<int> get_elements() const {
        return std::vector<int>(data.begin(), data.end());
    }

    void reverse() {
        std::reverse(data.begin(), data.end());
    }

    bool is_empty() const {
        return data.empty();
    }

    void clear() {
        data.clear();
    }
};

PYBIND11_MODULE(deque_stl_pybind, m) {
    m.doc() = "Дек на основе std::deque (pybind11)";

    py::class_<DequeSTL>(m, "DequeSTL")
        .def(py::init<>())
        .def("push_left", &DequeSTL::push_left)
        .def("push_right", &DequeSTL::push_right)
        .def("pop_left", &DequeSTL::pop_left)
        .def("pop_right", &DequeSTL::pop_right)
        .def("size", &DequeSTL::size)
        .def("get_elements", &DequeSTL::get_elements)
        .def("reverse", &DequeSTL::reverse)
        .def("is_empty", &DequeSTL::is_empty)
        .def("clear", &DequeSTL::clear);
}