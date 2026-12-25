# ============================================================
# File: 05_prefix_sum.py
# Topic: Prefix Sum technique
# ============================================================

def prefix_sum(arr):
    n = len(arr)
    prefix = [0] * n
    prefix[0] = arr[0]

    for i in range(1, n):
        prefix[i] = prefix[i-1] + arr[i]

    return prefix

arr = [2, 4, 6, 8, 10]
print("Array:", arr)
print("Prefix:", prefix_sum(arr))

# Now range sum becomes fast
# sum from index 1 to 3 = prefix[3] - prefix[0]


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain the prefix sum technique in very simple language using the code in 05_prefix_sum.py.

Also explain:
1. Why do we create a prefix array?
2. How to find sum of any range using prefix array?
3. Time complexity of building prefix array vs calculating sum every time
4. Give 3 real DSA problems that use prefix sum
5. Common mistakes while implementing prefix sum
"""
