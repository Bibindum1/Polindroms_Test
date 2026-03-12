import pytest
from src.tasks import StringUtils
from conftest import utils_factory

def test_multiple_utils(utils_factory):
    utils1 = utils_factory(string="Hello")
    utils2 = utils_factory(string="World", is_done=True)
    utils3 = utils_factory(string="Python")

    string = [u.string for u in (utils1, utils2, utils3)]
    done_flags = [u.is_done for u in (utils1, utils2, utils3)]

    assert string == ["Hello", "World", "Python"]
    assert done_flags == [False, True, False]

def test_is_palindrome(utils_factory):
    utils = utils_factory(string="А роза упала на лапу Азора")
    result = StringUtils.is_palindrome(utils.string)
    assert result == True

def test_count_vowels(utils_factory):
    utils = utils_factory(string="hello")
    result = utils.count_vowels(utils.string)
    assert result == 2

def test_reverse(utils_factory):
    utils = utils_factory(string="abc")
    result = StringUtils.reverse(utils.string)
    assert result == "cba"

def test_complete(utils_factory):
    utils = utils_factory()
    utils.complete()
    assert utils.is_done == True

def test_reopen(utils_factory):
    utils = utils_factory(is_done=True)
    utils.reopen()
    assert utils.is_done == False