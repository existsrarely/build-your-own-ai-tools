import sys; sys.path.insert(0,"src")
from hooks import hooks
def test_hooks():
    assert len(hooks("salon"))==3
    assert len(hooks(""))==3
