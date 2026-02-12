def getPermutation(n: int, k: int) -> str:
    # Create the list of numbers [1, 2, ..., n]
    numbers = list(range(1, n + 1))
    k = k - 1  # Convert to 0-based index
    result = []
    
    # Compute the k-th permutation
    for i in range(n, 0, -1):
        if i == 1:
            result.append(str(numbers[0]))
            break
        # Compute (i-1)!
        factorial = 1
        for j in range(1, i):
            factorial *= j
        # Find the index of the current digit
        index = k // factorial
        k = k % factorial
        # Add the digit to the result and remove it from numbers
        result.append(str(numbers[index]))
        numbers.pop(index)
    
    return "".join(result)

# Test cases
print(getPermutation(3, 3))  # Should output "213"
print(getPermutation(4, 9))  # Should output "2314"
print(getPermutation(3, 1))  # Should output "123"