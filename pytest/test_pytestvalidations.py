#fixers
import pytest




@pytest.fixture (scope= "function")
def setup():
    print("i setup a fun instance")
    yield
    print("tear down validation ")



@pytest.mark.smoke
def test_seccheck(preSetupwork,setup):
    print("this is a  sec test ")
    assert preSetupwork == "pass"
