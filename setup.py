from setuptools import setup, Extension
import pybind11

ext_modules = [
    Extension(
        'deque_stl_pybind',
        ['deque_stl_pybind.cpp'],
        include_dirs=[pybind11.get_include()],
        language='c++',
    ),
]

setup(
    name='deque_stl_pybind',
    ext_modules=ext_modules,
)