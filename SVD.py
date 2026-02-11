import numpy as np
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
print("Enter matrix elements row-wise:")
A = []
for i in range(rows):
    row = list(map(float, input().split()))
    A.append(row)
A = np.array(A)
ATA = np.dot(A.T, A)
eigenvalues, V = np.linalg.eig(ATA)
idx = eigenvalues.argsort()[::-1]
eigenvalues = eigenvalues[idx]
V = V[:, idx]
singular_values = np.sqrt(np.abs(eigenvalues))
Sigma = np.zeros((rows, cols))
for i in range(min(rows, cols)):
    Sigma[i, i] = singular_values[i]

Sigma_inv = np.zeros((cols, rows))
for i in range(min(rows, cols)):
    if singular_values[i] != 0:
        Sigma_inv[i, i] = 1 / singular_values[i]

U = np.dot(np.dot(A, V), Sigma_inv)

print("\nMatrix A:\n", A)
print("\nMatrix U:\n", U)
print("\nMatrix Sigma:\n", Sigma)
print("\nMatrix V^T:\n", V.T)

A_new  = np.dot(U, np.dot(Sigma, V.T))
print("\nNew A:\n", A_new)



