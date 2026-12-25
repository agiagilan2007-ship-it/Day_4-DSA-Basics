# ============================================================
# File: 06_missing_number.py
# Topic: Find the missing number in an array containing 1 to n
# ============================================================

def find_missing_number(arr):
    """
    Given an array containing numbers from 1 to n with one number missing,
    find the missing number.

    Approach:
    - Calculate the expected sum of numbers from 1 to n using formula n*(n+1)/2
    - Calculate the actual sum of the array
    - Missing number = expected sum - actual sum
    """
    n = len(arr) + 1                    # because one number is missing
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum


# Test cases
arr1 = [1, 2, 4, 5, 6]          # missing 3
arr2 = [1, 2, 3, 4, 5, 6, 8]    # missing 7

print("Missing number:", find_missing_number(arr1))
print("Missing number:", find_missing_number(arr2))


# -------------------- Practice Exercise --------------------
# Try solving the same problem using XOR (very efficient approach)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am learning DSA with Python.
Explain the missing number problem using the code in 06_missing_number.py.

Also cover these points in detail:
1. Why does the formula n*(n+1)/2 work?
2. What is the time and space complexity of this approach?
3. Explain the XOR based solution step by step with example
4. What if there are multiple missing numbers?
5. Common mistakes students make in this problem
6. Give 2 similar problems
"""
