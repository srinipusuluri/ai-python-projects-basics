import re  # Standard-library regular expression module
email = input("Enter an email address: ")  # Read email text
pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"  # Basic email pattern
match = re.match(pattern, email)  # Check whether text matches pattern
if match:  # A match object means the pattern matched
    print("Email format looks valid.")
else:
    print("Email format is invalid.")
