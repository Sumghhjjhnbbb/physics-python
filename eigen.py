# Finding Eigenvalues and Eigenvectors of a Matrix

import ast
import sympy as sp


#input a Matrix
B = ast.literal_eval(input("Matrix: "))
A = sp.Matrix(B)
sp.pprint(A)
#Eigenvalues and Eigenvectors


print("Eigenvalues: ")

sp.pprint(A.eigenvals())

print("Eigenvectors: ") 

for val, mult, vecs in A.eigenvects():
    print(f"λ = {val} (multiplicity {mult})")
    for v in vecs:
        sp.pprint(v.T)