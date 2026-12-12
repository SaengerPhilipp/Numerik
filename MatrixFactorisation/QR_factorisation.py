import math
import numpy as np
import solve_linear_equations as sle

class QR:
    def __init__(self, A):
        self.shape = A.shape
        self.R = A.copy()
        self.vs = []

        self._calculate_R()

    def _calculate_R(self):
        for i in range(min(self.shape[1],self.shape[0]-1)):
            v = self.R[i:,i].copy()
            v[0] = math.copysign(1.0,v[0])*np.linalg.norm(v)+v[0]
            norm = np.linalg.norm(v)
            if norm == 0:
                continue
            v = v/norm
            self.vs.append((i,v))
            self.R[i:,i:] -= 2*np.outer(v, v@self.R[i:,i:])
        self.R = np.triu(self.R)

    def Q_transposed_b(self, b):
        d = b.copy()
        for (i,v) in self.vs:
            d[i:] -= 2*v*np.inner(v,d[i:])
        return d

    def Qb(self,b):
        d = b.copy()
        for (i,v) in reversed(self.vs):
            d[i:] -= 2*v*np.inner(v,d[i:])
        return d

    def bQ(self,b):
        return self.Q_transposed_b(b)

    def b_Q_tranposed(self,b):
        return self.Qb(b)

    def QA(self,A):
        B = A.copy()
        for (i,v) in reversed(self.vs):
            B[i:,:] -= 2*np.outer(v, v@B[i:,:])
        return B

    def Q_transposed_A(self,A):
        B = A.copy()
        for (i,v) in self.vs:
            B[i:,:] -= 2*np.outer(v, v@B[i:,:])
        return B

    def AQ(self,A):
        return self.Q_transposed_A(A.T).T

    def A_Q_transposed(self,A):
        return self.QA(A.T).T

    def solve_QR(self,b):
        d = self.Q_transposed_b(b)
        return sle.upper_right(self.R,d)


