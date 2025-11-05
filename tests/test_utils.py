from src.utils import mask_random_token

def test_masking_basic():
    s = "This is a simple test sentence."
    masked, token = mask_random_token(s, mask_token="[MASK]")
    assert "[MASK]" in masked
    assert token != ""
