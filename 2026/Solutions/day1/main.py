"""masterpiece"""

import math

def get_top_prod(data, reverse = True):
    d = {x: data.count(x) for x in data}
    top = map(int, sorted(d, key=d.get, reverse = reverse)[:3])
    return math.prod(top)

def part1(data) -> str:
    """starts masterpiece part 1"""
    return get_top_prod(data)

def part2(data) -> str:
    """starts masterpiece part 2"""
    return get_top_prod(data, False)
