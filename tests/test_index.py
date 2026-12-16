def test_empty():
    from custody.index import list_keys
    assert list_keys() == []
