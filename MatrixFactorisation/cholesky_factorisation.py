import math
import numpy as np
import solve_linear_equations as sle

def cholesky(A):
    A[0,0] = math.sqrt(A[0,0])
    for i in range(1,A.shape[0]):
        A[i,0:i] = sle.lower_left(A[0:i, 0:i], A[i, 0:i])
        A[i,i] = math.sqrt(A[i,i]-np.sum(A[i,0:i] * A[i,0:i]))
        A[0:i,i] = 0

def solve_cholesky(A,b):
    cholesky(A)
    y = sle.lower_left(A,b)
    return sle.upper_right(A.T,y)