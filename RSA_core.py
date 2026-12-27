import random 

def encrypt(text, e, n):
    return [pow(ord(c) , e, n) for c in text]

def decrypt(nums, key, n):
    return "".join(chr(pow(x, key, n)) for x in nums)

def is_prime(n):
    divNum = 2 

    if(n < 2):
        return False
    
    while(divNum < n):
        if(n % divNum == 0):
            return False
        divNum += 1

    return True 

#e, phi
def gcd(a, b):
    if(b == 0):
        return a
    
    return gcd(b , a % b)

def rand_prime():
    primeNum = random.randint(30, 100)
    while(is_prime(primeNum) == False):
        primeNum = random.randint(30,100)
    
    return primeNum

def generate_keys():
    e = 17 
    p = rand_prime()
    q = rand_prime()
    phi = (p - 1) * (q - 1)

    while(p == q or gcd(e, phi) != 1): 
        p = rand_prime()
        q = rand_prime()
        phi = (p - 1) * (q - 1)

    
    n = p * q
    d = pow(e, -1 , phi)

    return n, e, d

for i in range(100):
    n, e, d = generate_keys()
    assert decrypt(encrypt("hi bestie", e, n), d, n) == "hi bestie"
print("all good!")

