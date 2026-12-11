import math
import numpy as np
import solve_linear_equations as lgs

def cholesky(A):
    A[0,0] = math.sqrt(A[0,0])
    for i in range(1,A.shape[0]):
        A[i,0:i] = lgs.lower_left(A[0:i, 0:i], A[i, 0:i])
        A[i,i] = math.sqrt(A[i,i]-np.sum(A[i,0:i] * A[i,0:i]))
        A[0:i,i] = 0
