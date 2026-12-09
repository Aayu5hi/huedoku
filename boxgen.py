import numpy as np

def generator():
    #arr=np.random.randint(1,7, size=(6,6)) #placeholder for a real sudoku puzzle values

    #randomising the sol with row/col mixing
    arr = np.array([
        (6,2,4,5,1,3),
        (1,3,5,4,6,2),
        (5,1,2,6,3,4),
        (4,6,3,1,2,5),
        (2,5,1,3,4,6),
        (3,4,6,2,5,1)
    ], dtype=np.int8)

    # Randomize row order within and between 2-row blocks
    rng = np.random.default_rng()

    row_order = np.concatenate([
        rng.permutation(np.arange(block * 2, block * 2 + 2))
        for block in rng.permutation(3)
    ])

    # Randomize column order within and between 3-column blocks
    col_order = np.concatenate([
        rng.permutation(np.arange(block * 3, block * 3 + 3))
        for block in rng.permutation(2)
    ])

    arr = arr[row_order][:, col_order]

    # Randomly remap numbers 1-6
    number_map = np.zeros(7, dtype=np.int8)
    number_map[1:] = rng.permutation(np.arange(1, 7))

    arr = number_map[arr]

    return arr

def newhue(x):
    arr=generator()
    emptyarr=np.zeros((6,6), dtype=np.int8)

    positions = np.random.choice(36, size=x, replace=False)
    rows, cols = np.unravel_index(positions, (6, 6))
    emptyarr[rows, cols] = arr[rows, cols]

    return emptyarr, arr
