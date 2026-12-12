import numpy as np
import solve_linear_equations as sle

def LR(A):
    p = []
    for i in range(0,A.shape[0]):
        maxRow=i
        for j in range(i,A.shape[0]):
            if A[j,i] > A[maxRow,i]:
                maxRow = j
        p += [maxRow]
        if maxRow != i:
            A[[i,maxRow]] = A[[maxRow,i]]
        A[i+1:,i] /= A[i,i]
        A[i+1:,i+1:] -= np.outer(A[i+1:,i],A[i,i+1:])
    return p

def solve_LR(A,b):
    y = sle.lower_left_unipotent(A, b)
    return sle.upper_right(A, y)

def LR_complete(A,b):
    p= LR(A)
    for i in range(0,len(b)):
        if i != p[i]:
            b[i], b[p[i]] = b[p[i]], b[i]
    return solve_LR(A, b)

