#prices = [10, 15, 20]
#total = sum(prices)
#print(total)


password_file = open("SecretPasswordFile.txt")
secret_password = password_file.read()
print("Enter your password.")
typed_password = input().lower()
if typed_password == secret_password:
    print("Access granted")
    if secret_password == "12345":
        print("Not ideal")
else:
    print("Access denied")
print("Alice " *3)
my_name = input(">")
print(abs(-40))
a = 4
b =5
print(a == b)
