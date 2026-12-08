firstName = input("Enter your first name: ").strip().title()
lastName = input("Enter your last name: ").strip().capitalize()
emailAddress = input("Enter your email address: ").strip().lower()
phoneNumber = input("Enter your phone number: ").strip()
city = input("Enter your city: ").strip().title()

fullName = firstName + " "+ lastName
emailSpliting = []
if "@" in emailAddress:
    emailSpliting = emailAddress.split("@")
else:
    print("Invalid Email Address")
    exit()

emailDomain = emailSpliting[-1]
emailUsername = emailSpliting[0]


usernameGenerator = firstName.replace(" ", "").lower()+"."+lastName.lower()
print("=" * 35)
print("\t\t CUSTOMER PROFILE ")
print("=" * 35)

print(f"Full Name: {fullName}")

print(f"Email Address: {emailAddress}")
print(f"Email Username: {emailUsername}")
print(f"Email Domain: {emailDomain}")
print(f"Phone Number: {phoneNumber}")
print(f"City: {city}\n")
print(f"Generated Username: \t---{usernameGenerator}---")
print("=" * 35)