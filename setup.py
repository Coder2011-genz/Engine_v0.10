from setuptools import setup as setuptools_setup, Extension
import pybind11


def create_extension(ext_name: str, source: str, include_dir: str = "./Include", language: str = 'c++'):

    pybind11_include = pybind11.get_include()

    extension = Extension(
        name=ext_name,
        sources=[source],
        include_dirs=[pybind11_include, include_dir],
        language=language
    )

    setuptools_setup(
        name=ext_name,
        version='0.1',
        ext_modules=[extension],
        zip_safe=False,
    )


create_extension('noise', 'C++ source/noise.cpp')
