import hashlib

def generate_hash(value):

    return hashlib.sha256(value.encode()).hexdigest()