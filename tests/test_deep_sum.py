from deep_sum import deep_sum, deep_sum_pure, depth_weighted_sum


def test_deep_sum_edge_cases():
    assert deep_sum([]) == 0
    assert deep_sum([[], [[]], []]) == 0
    assert deep_sum([1, 2, 3]) == 6
    assert deep_sum([1, [2, 3], [4, [5]]]) == 15
    assert deep_sum([[], [1, []], [[[-2]]]]) == -1
    assert deep_sum([-5, [0, [5]]]) == 0
    assert deep_sum([[[[42]]]]) == 42


def test_input_is_not_mutated():
    original = [1, [2, 3], [4, [5]]]
    deep_sum(original)
    assert original == [1, [2, 3], [4, [5]]]


def test_variants():
    values = [1, [2, [3]]]
    assert deep_sum_pure(values) == 6
    assert depth_weighted_sum(values) == 14
    assert values == [1, [2, [3]]]
