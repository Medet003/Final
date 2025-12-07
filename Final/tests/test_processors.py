from smart_analyzer.processors import average, filter_by_min_score, map_to_scores

def test_average():
    assert average([1, 2, 3]) == 2

def test_filter_and_map():
    rows = [{"score": 10}, {"score": 50}, {"score": 70}]
    f = filter_by_min_score(50)
    filtered = list(f(rows))
    assert len(filtered) == 2
    scores = map_to_scores(filtered)
    assert scores == [50.0, 70.0]
