import pytest

def group_by_length(list):
    count_str = {}
    for i in list:
        if not len(i) in count_str:
            count_str[len(i)] = [i]
        else:
            count_str[len(i)].append(i)
    return count_str
@pytest.mark.parametrize(
        "list, expected",
        [
            (["a", "aa", "aaa", "b", "c", "bb"], {1: ["a", "b", "c"], 2: ["aa", "bb"], 3: ["aaa"]}),
            (["a", "bbb", "aaa", "b", "u", "bb"], {1: ["a", "b", "u"], 2: ["bb"], 3: ["bbb", "aaa"]}),

            (["aa", "bb", "vv", "nn", "mm", "bb"], {2: ["aa", "bb", "vv", "nn", "mm", "bb"]}),
            (["a", "b", "v", "n", "m", "b", "a", "m", "b"], {1: ["a", "b", "v", "n", "m", "b", "a", "m", "b"]}),

            ([],{}),

            (["", "a", "", "bb", "", "", "ccc"], {0: ["", "", "", ""], 1: ["a"], 2: ["bb"], 3: ["ccc"]}),
        ])
def test_group_by_length(list, expected):
    assert group_by_length(list) == expected