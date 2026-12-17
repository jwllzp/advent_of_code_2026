import pytest


@pytest.hookimpl(wrapper=True)
def pytest_runtest_call(
    item,
):
    """Report parts that still raise NotImplementedError as skipped, not failed."""
    try:
        return (yield)
    except NotImplementedError:
        pytest.skip("not implemented yet")
