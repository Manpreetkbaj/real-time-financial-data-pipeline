from src.quality import validate_side, validate_notional

def test_validate_side():
    assert validate_side("BUY")
    assert not validate_side("HOLD")

def test_validate_notional():
    assert validate_notional(100, 25.0)
    assert not validate_notional(0, 25.0)
