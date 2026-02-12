class Solution(object):
    def nextPermutation(self, nums):
        # Step 1: Find the first pair from the right where nums[i] < nums[i+1]
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        
        # Step 2: If such a pair exists, find the smallest number greater than nums[i] on the right
        if i >= 0:
            j = len(nums) - 1
            while j > i and nums[j] <= nums[i]:
                j -= 1
            # Swap nums[i] and nums[j]
            nums[i], nums[j] = nums[j], nums[i]
        
        # Step 3: Reverse the subarray to the right of i
        left = i + 1
        right = len(nums) - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
        
        return nums

# User input section
def main():
    # Create an instance of the Solution class
    solution = Solution()
    
    # Prompt the user for input
    print("Enter the array of integers (space-separated, e.g., 1 2 3):")
    try:
        # Read input as a string, split it, and convert to a list of integers
        user_input = input().strip().split()
        nums = [int(x) for x in user_input]
        
        # Validate the input
        if not nums:
            print("Error: Input array cannot be empty.")
            return
        
        # Print the original array
        print("Input array:", nums)
        
        # Compute the next permutation
        result = solution.nextPermutation(nums)
        
        # Print the result
        print("Next permutation:", result)
        
    except ValueError:
        print("Error: Please enter valid integers separated by spaces.")

if __name__ == "__main__":
    main()