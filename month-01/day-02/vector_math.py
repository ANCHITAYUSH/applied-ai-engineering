import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

"""
    Dot product
    A.B = (1*4)+(2*5)+(3*6)
        = 4+10+18 
        = 32
"""
print(np.dot(a, b))

"""
    magnitude = length of a vector
    ||A|| = sq.root(3^2+4^2+5^2)
          = 7.07
"""
a = np.array([3, 4, 5])
mag = np.linalg.norm(a)
print(mag)

"""
    Euclidean distance = straight line distance between 2 points
    d(A,B) = sq.root(sum((Ai - Bi)^2))
    smaller distance means closer vectors
"""
a = np.array([1,2])
b = np.array([4,6])

distance = np.linalg.norm(a-b)
print(distance)


"""
    cosine similarity = (A.B)/(||A|| ||B||)
    measures vector alignment
     1 -> same direction
     0 -> perpendicular
    -1 -> opposite direction 
"""
def cosine_similarity(a: np.array,
                      b: np.array) -> float:
    
    numerator = np.dot(a, b)
    maga = np.linalg.norm(a)
    magb = np.linalg.norm(b)
    denominator = maga*magb

    if denominator == 0:
        return 0.0

    return numerator/denominator

a = np.array([1, 0])
b = np.array([1, 1])
c = np.array([0, 1])
d = np.array([-1, 0])

print(cosine_similarity(a, b))
print(cosine_similarity(a, c))
print(cosine_similarity(a, d))
