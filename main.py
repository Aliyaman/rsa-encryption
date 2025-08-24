from math import gcd
from random import choice,randint
def generate_keys(p,q):
    n = p * q
    totient = (p-1)*(q-1)
    e = randint(3,totient-1)
    while gcd(e,totient) != 1:
        e = randint(2,totient-1)
    d = pow(e,-1,totient)
    public_key_pair = [e,n]
    private_key_pair = [d,n]
    print(e,d,n,totient)
    return public_key_pair,private_key_pair

pub,priv=generate_keys(2027,2957)

def encrypt(public_key,message):
    chars = [ord(i) for i in message] 
    encrypted_text = []
    print(chars)
    e,n = public_key
    for i in chars:
        encrypted_text.append((pow(i,e,n)))
    return encrypted_text

asd = encrypt(pub,"Hello World")

def decrypt(private_key,ciphertext):
    #chars = [ord(i) for i in ciphertext] 
    decrypted_text = []
    d,n = private_key
    for i in ciphertext:
        decrypted_text.append(pow(i,d,n))
    print("".join(chr(i) for i in decrypted_text))
    return decrypted_text

print(f"decrypt{decrypt(priv,asd)}")