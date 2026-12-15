from security import hash_password, verify_password

if __name__ == "__main__":
    plain = "MyTestPassword!456"
    stored = hash_password(plain)

    print("STORED HASH:", stored)

    print("MATCH correct:", verify_password(stored, "MyTestPassword!456"))
    print("MATCH wrong:", verify_password(stored, "NotThePassword"))
