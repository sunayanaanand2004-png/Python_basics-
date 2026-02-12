def read_file(filename):
    lines = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                line = line.strip()  
                if line:  
                    for char in line:
                        if char.isdigit():
                            raise Exception("Line contains number: " + line)
                    lines.append(line)
        return lines
    except FileNotFoundError:
        print("File " + filename + " not found")
        return []
    except Exception as e:
        print("Error: " + str(e))
        return []

def check_string(text):
    is_lowercase = text.islower()

    has_special = False
    for c in text:
        if not c.isalnum() and not c.isspace():
            has_special = True
            break
    
    has_alphanumeric = False
    for c in text:
        if c.isalnum():
            has_alphanumeric = True
            break
    
    result = {
        "text": text,
        "is_lowercase": is_lowercase,
        "has_special": has_special,
        "has_alphanumeric": has_alphanumeric
    }
    return result
filename = "sample.txt"
lines = read_file(filename)

for i, line in enumerate(lines):
    result = check_string(line)
    
    print("Is all lowercase? " + ("Yes" if result["is_lowercase"] else "No"))
    print("Has special characters? " + ("Yes" if result["has_special"] else "No"))
    print("Has alphanumeric characters? " + ("Yes" if result["has_alphanumeric"] else "No"))

# wap to sort the string without using sort function

str = input("Enter the string: ")
str1 = ""
for i in str:
    if i.isalpha():
        str1 += i   
        
str1 = list(str1)
str1.sort()
print(str1)