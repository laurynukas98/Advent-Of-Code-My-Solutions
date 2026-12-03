"""masterpiece"""

from Helpers.coordz import Coord

def convert_data(data):
    result = []
    for (yi, y) in enumerate(data):
        for (xi, x) in enumerate(y):
            if x == '#':
                result.append(Coord(xi,yi))
    return (result, len(data[0]), len(data))

def part1(data) -> str:
    """starts masterpiece part 1 aka brain fart"""
    (_data, sx, sy) = convert_data(data)
    result = 0
    for point in _data:
        point_move = point.transform(Coord(1,1))
        while point_move.in_distance(sx, sy):
            if point_move in _data:
                if Coord(point.x, point_move.y) in _data and Coord(point_move.x, point.y) in _data:
                    result += 1
            point_move = point_move.transform(Coord(1,1))
    return result

def part2(data) -> str:
    """starts masterpiece part 2"""
    return 'Not Implemented'
