
p,q = 61, 53 
n = p * q 
phi = (p - 1) * (q - 1)
e = 17 
d = pow(e, -1 , phi)

def encrypt(text):
    return [pow(ord(c) , e, n) for c in text]

def decrypt(nums, key):
    return "".join(chr(pow(x, key, n)) for x in nums)

secret = encrypt("hi bestie")
print(secret)
key = int(input("Enter in your key to unlock! : "))
print(decrypt(secret, key))
print(decrypt(secret, 1234))