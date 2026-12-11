from demo_51 import *
import pytest
def test_f1():
    assert f1(2,5) == 7
def test_f2():
    assert f2("hello world")=="Hello World"