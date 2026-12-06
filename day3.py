from inputs import INPUT_STR

class Day3:
    def solve(self):
        grid = INPUT_STR.strip().splitlines()
        rows = len(grid)
        cols = len(grid[0])

        points = {
            (r,c)
            for r in range(rows)
            for c in range(cols)
            if grid[r][c] == "#"
        }

        squares = set()
        for r1, c1 in points:
            for r2, c2 in points:
                if (r1, c1) == (r2, c2):
                    continue

                dr = r2 - r1
                dc = c2 - c1

                c3 = (r1 - dc, c1 + dr)
                c4 = (r2 - dc, c2 + dr)

                if c3 in points and c4 in points:
                    # ngl s/o boots for this didnt know about frozen set b4 this
                    square = frozenset([
                        (r1, c1),
                        (r2, c2),
                        c3,
                        c4
                    ])
                    squares.add(square)

        return len(squares)

 """  for row in range(rows):
            for col in range(cols):
                if grid[row][col] != "#":
                    continue
        
                max_side = min(rows - row, cols - col)

                for side in range(1, max_side):
                    if (
                        grid[row][col] == "#"
                        and grid[row][col + side] == "#"
                        and grid[row + side][col] == "#"
                        and grid[row + side][col + side] == "#"
                    ):
                        count += 1


        return count """      


if __name__ == "__main__":
    problem = Day3()
    solution = problem.solve()
    print(solution)