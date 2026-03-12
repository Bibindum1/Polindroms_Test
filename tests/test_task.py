def test_multiple_utils(utils_factory):
    utils1 = utils_factory(string="Hello")
    utils2 = utils_factory(string="World", is_done=True)
    utils3 = utils_factory(string="Python")

    string = [u.string for u in (utils1, utils2, utils3)]
    done_flags = [u.is_done for u in (utils1, utils2, utils3)]

    assert string == ["Hello", "World", "Python"]
    assert done_flags == [False, True, False]