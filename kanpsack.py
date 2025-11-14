Write a program to solve a 0-1 Knapsack problem using dynamic
programming or branch and bound strategy.

def knapSack(W, wt, val, n):
    dp = [0 for i in range(W + 1)]

    for i in range(1, n + 1):
        for w in range(W, 0, -1):
            if wt[i - 1] <= w:
                dp[w] = max(dp[w], dp[w - wt[i - 1]] + val[i - 1])

    return dp[W]


# ----------------------------------
# Taking user input
# ----------------------------------

n = int(input("Enter number of items: "))

val = []
wt = []

print("\nEnter value and weight for each item:")
for i in range(n):
    v = int(input(f"Value of item {i+1}: "))
    w = int(input(f"Weight of item {i+1}: "))
    val.append(v)
    wt.append(w)

W = int(input("\nEnter maximum capacity of knapsack: "))

# ----------------------------------
# Function call + output
# ----------------------------------

result = knapSack(W, wt, val, n)
print("\nMaximum value in Knapsack =", result)
