import numpy as np



def generator():
    #arr=np.random.randint(1,7, size=(6,6)) #placeholder for a real sudoku puzzle values

    arr=np.array([(6,2,4,5,1,3),(1,3,5,4,6,2),
              (5,1,2,6,3,4),(4,6,3,1,2,5),
              (2,5,1,3,4,6),(3,4,6,2,5,1)], dtype=np.int8)
    return arr

def newhue(x):
    arr=generator()
    emptyarr=np.zeros((6,6), dtype=np.int8)

    positions = np.random.choice(36, size=x, replace=False)
    rows, cols = np.unravel_index(positions, (6, 6))
    emptyarr[rows, cols] = arr[rows, cols]

    return emptyarr, arr
