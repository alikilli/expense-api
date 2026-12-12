from pwdlib import PasswordHash

# sets up the hasher, it uses argon2 by default
password_hasher = PasswordHash.recommended()


# turns a normal password into a hash we can store
def hash_password(password):
    return password_hasher.hash(password)


# checks a typed password against the stored hash, gives True or False
def verify_password(password, hashed):
    return password_hasher.verify(password, hashed)
