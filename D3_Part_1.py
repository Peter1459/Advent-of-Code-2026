#initialise 2D array
rows, cols = 141, 141
array = [[0 for _ in range(cols)] for _ in range(rows)]

pos = 0
data = []
#width & height changes manualy based on input
width = 141
height = 141
with open('input.txt', 'r') as f:
    for line in f:
        for char in line:
            data.append(char)
    for i in range(140):
        data.remove("\n")
    for line in range(0, height):
        for char in range(0, width):
            array[char][line] = data[pos]
            pos += 1
            
#this function finds the next tree in the 2D array and returns the coordinates
def nextTree(x, y): 
    while y < height:
        if array[x][y] == '#':
            return x, y
        else:
            if x == (width-1):
                x = 0
                y += 1
            else:
                x += 1
    return None, None

def xcheck(x, y):
    x,y = nextTree(x,y)
    if x is None:
        return [], None, None
    xarray = []
    for xaxis in range(1, width - x):
        if array[xaxis + x][y] == '#':
            xarray.append(xaxis)
    return xarray, x, y

def ycheck(x, y):
    xarray, x, y = xcheck(x, y)
    rowSquares = 0
    for yaxis in xarray:
        if (y + yaxis) < height:
            if array[x][y+yaxis] == '#':
                if array[x+yaxis][y+yaxis] == '#':
                    rowSquares += 1
    return rowSquares, x, y

x = 0
y = 0
squares = 0
while y is not None and y < height:
    rowSquares, x, y = ycheck(x, y)
    if x is None:
        break
    squares += rowSquares

    if x == (width - 1):
        x = 0
        y += 1
    else:
        x += 1

print(squares)
