with open('3-input') as i:
    grid = i.read()
    rows = grid.splitlines()
    cols = len(rows[0])
    # print(len(rows), cols)

    max_sq = min(len(rows), cols)
    # print(max_sq)
    all_squares = []
    # a square would have coords (x,y), (x+size, y), (x, y+size), (x+size, y+size)
    # but x+size, y+size should not exceed max_sq
    # squares can have size from 1 to max_sq
    for size in range(1, max_sq + 1):
        for i in range(max_sq - size + 1):
            for j in range(max_sq - size + 1):
                all_squares.append(((i, j), (i + size, j), (i, j + size), (i + size, j + size)))

    # print(all_squares)
    # convert # coords into list of tuples
    trees = []
    for i in range(len(rows)):
        for j in range(len(rows[i])):
            if rows[i][j] == '#':
                trees.append((i, j))
    # print(trees)
    # for every possible square, brute force check if all 4 coords exist in trees

    count = 0
    for square in all_squares:
        if all(coord in trees for coord in square):
            count += 1
    print('pt 1 squares count', count)

    # we also want to count squares that are not strictly aligned horizontally and vertically 
    # e.g. (0, 1), (1, 4), (3, 0), (4,3) would be a square 
    all_square_not_aligned = []
    # take any 2 points from trees and find the other 2 points that would complete the square
    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            x1, y1, = trees[i]
            x2, y2 = trees[j]
            # these two points form an edge, there are 2 squares that can exist
            # create vectors for each
            vx, vy = x2 - x1, y2 - y1
            # orthogonal vector would be (-vy, vx) or (vy, -vx)
            ox, oy = -vy, vx
            for sign in [-1, 1]:
                x3, y3 = x1 + sign * ox, y1 + sign * oy
                x4, y4 = x2 + sign * ox, y2 + sign * oy

                if (0 <= x4 < max_sq and 
                    0 <= y4 < max_sq and
                    0 <= x3 < max_sq and 
                    0 <= y3 < max_sq and
                    (x4, y4) in trees and 
                    (x3, y3) in trees): 
                    square = tuple(sorted([(x1, y1), (x2, y2), (x3, y3), (x4, y4)]))
                    if square not in all_square_not_aligned:
                        all_square_not_aligned.append(square)

    # print('all_square_not_aligned', len(all_square_not_aligned), all_square_not_aligned)
    count2 = 0
    for square in all_square_not_aligned:
        if all(coord in trees for coord in square):
            count2 += 1
    
    print('pt2 squares' ,count2)