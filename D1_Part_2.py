array = []
with open('input.txt', 'r') as f:
    for line in f:
        Line = line.strip()
        array.append(Line)

n = len(array)
for i in range(n-1):
  swapped = False
  for j in range(n-i-1):
    if array[j] > array[j+1]:
      array[j], array[j+1] = array[j+1], array[j]
      swapped = True
  if not swapped:
    break


count = 0
i = 0
for item in range(len(array)-1):
    checking = array[i]
    compare = array[i+1]
    if checking == compare:
        count += 1
    else:
        if count == 0 or count == 1:
            print(checking, count)
        count = 0
    i += 1




