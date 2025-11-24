import types
from main_1 import logger

@logger
def flat_generator(list_of_lists):
    cursor = -1
    flat_list = []
    if cursor >= len(flat_list):
        raise StopIteration
    for my_list in list_of_lists:
        for my_item in my_list:
            cursor += 1
            if cursor >= len(flat_list):
                cursor = 0
            yield my_item

def test_2():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)


if __name__ == '__main__':
    test_2()