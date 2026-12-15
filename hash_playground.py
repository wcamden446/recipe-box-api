from werkzeug.security import generate_password_hash, check_password_hash

password = "CorrectHorseBatteryStaple123!"
hash_value = generate_password_hash(password)

print("PASSWORD:", password)
print("HASH:", hash_value)

print("CHECK correct:", check_password_hash(hash_value, "CorrectHorseBatteryStaple123!"))
print("CHECK wrong:", check_password_hash(hash_value, "WrongPassword123"))
