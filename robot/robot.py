from typing import Generator

from PIL import Image
import numpy


def loader(script_file: str) -> Generator[str]:
    with open(script_file, 'rt') as f:
        for line in f:
            yield line.rstrip('\n')


class Robot:
    def __init__(self):
        self._grid_width = 30
        self._grid_height = 30
        self._grid = []
        self._move_grid = []
        self._move_n = 0

        self._yx = [0, 0]
        self._direction = ['E', 'S', 'W', 'N']
        self._pen = 255

    def _init_grid(self, width: int, height: int):
        self._grid_width = width
        self._grid_height = height
        # [y][x]
        self._grid = [[255 for _ in range(self._grid_width)]
                      for _ in range(self._grid_height)]
        self._move_grid = [[0 for _ in range(self._grid_width)]
                           for _ in range(self._grid_height)]

    def _init_position(self, x: int, y: int):
        self._yx = [y, x]

    def _set_direction(self, direction: str):
        match direction:  # Always clockwise
            case 'N':
                self._direction = ['N', 'E', 'S', 'W']
            case 'E':
                self._direction = ['E', 'S', 'W', 'N']
            case 'S':
                self._direction = ['S', 'W', 'N', 'E']
            case 'W':
                self._direction = ['W', 'N', 'E', 'S']
            case _:
                print(f'Unknown direction: {direction}')

    def _pen_write(self, action: str):
        match action:
            case 'UP':
                self._pen = 255
            case 'DOWN':
                self._pen = 0
            case _:
                print(f'Unknown pen action: {action}')

    def _turn(self, where: str):
        match where:
            case 'LEFT':
                self._direction.insert(0, self._direction.pop(-1))
            case 'RIGHT':
                self._direction.append(self._direction.pop(0))
            case _:
                print(f'Don\'t understand how to TURN {where}')

    def _move(self, steps: int):
        _steps = steps
        while _steps > 0:
            match self._direction:
                case ['N', *_]:
                    increment = [-1, 0] \
                        if self._yx[0] > 0 else [0, 0]
                case ['E', *_]:
                    increment = [0, 1] \
                        if self._yx[1] < self._grid_width-1 else [0, 0]
                case ['S',*_]:
                    increment = [1, 0] \
                        if self._yx[0] < self._grid_height-1 else [0, 0]
                case ['W', *_]:
                    increment = [0, -1] \
                        if self._yx[1] > 0 else [0, 0]
                case _:
                    increment = [0, 0]
            self._yx = list(map(lambda a, b: a + b, self._yx, increment))
            self._grid[self._yx[0]][self._yx[1]] = self._pen
            _steps -= 1
            # Debug moves
            self._move_n += 1
            self._move_grid[self._yx[0]][self._yx[1]] = self._move_n

    def command(self, raw: str):
        cmd = raw.split(' ')
        match cmd:
            case ['GRID', width, height]:
                self._init_grid(int(width), int(height))
            case ['START', x, y]:
                self._init_position(int(x), int(y))
            case ['FACE', direction]:
                self._set_direction(direction)
            case ['PEN', action]:
                self._pen_write(action)
            case ['TURN', where]:
                self._turn(where)
            case ['MOVE', steps]:
                self._move(int(steps))
            case _:
                print(f'Unknown command: {cmd[0]}')

    def __repr__(self) -> str:
        result = []
        for row in self._grid:
            result.append(' '.join(['#' if r == 0 else '.' for r in row]))
        return '\n'.join(result)

    def print_moves(self):
        result = []
        for row in self._move_grid:
            result.append(' '.join([f'{str(r):>3}' for r in row]))
        print('\n'.join(result))

    def save_grid_as_png(self):
        filename = 'result.png'
        image = Image.fromarray(numpy.array(self._grid, dtype=numpy.uint8))
        image.save(filename)
        print(f'Saved as {filename}')


script = loader('robot.txt')
robot = Robot()
for line in script:
    robot.command(line)
print(robot)
robot.save_grid_as_png()
