from werkzeug.security import generate_password_hash, check_password_hash


def hash_password(plain_password: str) -> str:
    # return a one-way hash suitable for storing in users.password_hash
    return generate_password_hash(plain_password)


def verify_password(stored_hash: str, candidate_password: str) -> bool:
    # return True if candidate_password matches the stored_hash, False otherwise
    return check_password_hash(stored_hash, candidate_password)
