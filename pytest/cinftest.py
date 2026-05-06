import pytest


@pytest.fixture (scope= "session")
def preSetupwork():
    print("i setup a browser instance")
    return "pass"