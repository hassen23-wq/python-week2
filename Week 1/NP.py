name = input("What is your name? ")
age = int(input("What is your age? "))
email = input("Enter your email: ")


print(f"Welcome {name}!")

if age < 18:
    print("You are a Minor")
elif age > 18:
    print("You are an Adult")
else:
    print("You are 18 years old")

if "@" not in email or "." not in email:
    print("❌ Error: Invalid email! Please try again.")
    exit()

print("✅ Email accepted!")
