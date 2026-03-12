import pytest
from src.tasks import StringUtils


@pytest.fixture
def utils_factory():
    def _make_utils(string="Default string", is_done=False):
        utils = StringUtils()
        utils.string = string
        if is_done:
            utils.complete()
        return utils

    return _make_utils
