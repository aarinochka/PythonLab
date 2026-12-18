import pytest

def flatten_list(no_plosk_list):
    plosk = True
    for i in no_plosk_list:
        if type(i)== list:
            plosk = False
            for j in i:
                if j != []:
                    no_plosk_list.insert(no_plosk_list.index(i),j)
            no_plosk_list.remove(i)
    if  not plosk:
        flatten_list(no_plosk_list)
    return no_plosk_list
@pytest.mark.parametrize(
    "no_plosk_list, expected",
    [
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        ([1, [2, 3, 4], [5, [6, [7], 8]], [9]], [1, 2, 3, 4, 5, 6, 7, 8, 9]),
        ([1, [], [[2], [], [3, 4, [], 5, [[]], 6]], 7, [[[8, []]]], [9,[]]], [1, 2, 3, 4, 5, 6, 7, 8, 9]),
        ([], []),
    ]
)
def test_flatten_list(no_plosk_list, expected):
    assert flatten_list(no_plosk_list) == expected
