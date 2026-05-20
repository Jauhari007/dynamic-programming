def multiply(a, b):

    c = [[0] * 3 for _ in range(3)]

    for i in range(3):
        for j in range(3):
            for k in range(3):
                c[i][j] += a[i][k] * b[k][j]

    for i in range(3):
        for j in range(3):
            a[i][j] = c[i][j]

def power(m, expo):

    ans = [[1,0,0],
           [0,1,0],
           [0,0,1]]

    while expo:

        if expo & 1:
            multiply(ans, m)

        multiply(m, m)

        expo >>= 1

    return ans

def countWays(n):

    if n == 0 or n == 1:
        return 1

    m = [[1,1,1],
         [1,0,0],
         [0,1,0]]

    f = [[2,0,0],
         [1,0,0],
         [1,0,0]]

    res = power(m, n-2)

    multiply(res, f)

    return res[0][0]

n = 4
print(countWays(n))