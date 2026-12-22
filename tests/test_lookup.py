from lookup import search 

sample = "data/sample.csv"

def test_one_source() -> None:
    results = search("Aach", "restaure", sample)

    assert len(results) == 1

def test_all_sources() -> None:
    results = search("Aach", "all", sample)
    
    assert len(results) == 2 

def test_unknown_word() -> None:
    results = search("Katz", "all", sample)

    assert len(results) == 0

def test_word_another_source() -> None:
    results = search("Aach", "copadial", sample)

    assert len(results) == 0