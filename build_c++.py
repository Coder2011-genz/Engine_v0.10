import os

def run_build():
    os.system('python setup.py build_ext --inplace')

run_build()
