import numpy as np

python_list = [1, 2, 3]
np_array = np.array([1, 2, 3])

# repeats the list
print(python_list * 2)
#  performs element wise multiplication
print(np_array * 2)

scalar = np.array(5)
vector = np.array([1, 2, 3])
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(scalar.ndim)
print(vector.ndim)
print(matrix.ndim)

print(matrix.shape)   # number of rows and cols
print(matrix.size)    # number of elements
print(matrix.dtype)

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[0])               # print from front
print(arr[-1])              # print from back
print(arr[2:5])             # print to and from

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(matrix[1])            # print row
print(matrix[:, 1])         # print col
print(matrix[1, 2])         # print exact element


# all the operations are going to be performed element wise

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a + b)
print(a - b)
print(a * b)
print(a / b)

scores = np.array([0.90, 0.85, 0.70, 0.95, 0.80, 0.92])

print("avg: ", np.mean(scores))
print("max: ", np.max(scores))
print("min: ", np.min(scores))
print("standard deviation: ", np.std(scores))

high_scores = scores[scores>=0.90]      # add a condition over the elements
print("high scores: ", high_scores)

mscore = scores.reshape(3,2)            # change the number of rows and cols
print(mscore)

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

vector = np.array([10, 20, 30])

print(matrix + vector)                  # only applicable for compitable shapes

