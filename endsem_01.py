# Wap to create a function to ask the user to enter the value value can be n different 4 Digit number.create another function to check whether these entered no are palindrome or not if a number is a palindrome then store the result in .txt file also use exception handling other than integer in python.


def get_numbers():
    numbers = []
    try:
        n = int(input("Kitne numbers enter karna chahte ho? "))
        for i in range(n):
            while True:
                try:
                    val = input(f"Enter 4-digit number #{i+1}: ")
                    if len(val) != 4 or not val.isdigit():
                        raise ValueError("Sirf 4-digit integer allowed hai.")
                    numbers.append(int(val))
                    break
                except ValueError as e:
                    print("Error:", e)
    except ValueError:
        print("Please enter a valid integer for 'n'.")
    return numbers


def check_palindromes(numbers):
    palindromes = []
    for num in numbers:
        if str(num) == str(num)[::-1]:
            palindromes.append(num)
    
    # Write palindromes to a file
    try:
        with open("palindromes.txt", "w") as f:
            for p in palindromes:
                f.write(str(p) + "\n")
        print(f"{len(palindromes)} palindrome numbers file me store ho gaye hain.")
    except Exception as e:
        print("File write karte waqt error aaya:", e)


# 🔽 Main execution
user_numbers = get_numbers()
if user_numbers:
    check_palindromes(user_numbers)
 






