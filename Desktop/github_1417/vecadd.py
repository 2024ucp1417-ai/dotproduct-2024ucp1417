# Dot product of two vectors

# Take size of vectors
n = int(input("Enter number of elements in vectors: "))

# Input first vector
print("Enter elements of first vector:")
a = [int(input()) for i in range(n)]

# Input second vector
print("Enter elements of second vector:")
b = [int(input()) for i in range(n)]

# Compute dot product
dot_product = 0
for i in range(n):
    dot_product += a[i] * b[i]

# Display result
print("Dot product of the two vectors is:", dot_product)

