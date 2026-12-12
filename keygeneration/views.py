from django.shortcuts import render
import secrets
import json
import base64
from math import gcd
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import dh
import secrets
from cryptography.hazmat.primitives import hashes

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
# Generate 2048-bit DH parameters
import secrets

def keyspage(request):
    return render(request,"keygeneration/keypage.html")
def aes(request):
    
    return render(request,"keygeneration/aes.html")
   

@require_POST
def aes_keygeneration(request):

    key_size = request.POST.get("key_size")
    
    key = secrets.token_bytes(nbytes=int(key_size)//8)
    nonce = secrets.token_bytes(12)
   

    return JsonResponse({
        "key": key.hex(),
        "nonce": nonce.hex()
    })
@require_POST
def aes_encrypt(request):
    
    data=request.POST
    text=data.get("plaintext")
    plaintext=text.encode("utf-8")
    key=data.get("key")
    key=bytes.fromhex(key)
    nonce=data.get("nonce")
    nonce=bytes.fromhex(nonce)
    aes=AESGCM(key)
    cipher=aes.encrypt(nonce,plaintext,None)

    
    return JsonResponse({"ciphertext":cipher.hex()})

@require_POST    
def aes_decrypt(request):
        data=request.POST
        cipher=data.get("ciphertext")
        cipher=bytes.fromhex(cipher)
        key=data.get("key")
        key=bytes.fromhex(key)
        nonce=data.get("nonce")
        nonce=bytes.fromhex(nonce)
        aes=AESGCM(key)
        plaintext=aes.decrypt(nonce,cipher,None)
        return JsonResponse({"plaintext":plaintext.decode("utf-8")})
def diffie_hellman(request):
    if request.method=="GET":
         return render(request,"keygeneration/diffie_hellman.html")
    if request.method=="POST":
                
        secret=secrets.SystemRandom()
        parameters = dh.generate_parameters(
            generator=5,
            key_size=2048
        )

        # Extract public parameters
        p = parameters.parameter_numbers().p
        g = parameters.parameter_numbers().g
        alice_private=secrets.randbelow(p-3)+2

        bob_private=secrets.randbelow(p-3)+2
        alice_public=pow(g,alice_private,p)
        bob_public=pow(g,bob_private,p)
        alice_shared=pow(bob_public,alice_private,p)
        bob_shared=pow(alice_public,bob_private,p)
        salt=secret.randbytes(16)
        alicekey=HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            info=b'AES-256-GCM key'
        )
        bobkey=HKDF(
                    algorithm=hashes.SHA256(),
                    length=32,
                    salt=salt,
                    info=b'AES-256-GCM key'
                )
        alice_shared_bytes = alice_shared.to_bytes(
            length=(alice_shared.bit_length() + 7) // 8,
            byteorder="big"
        )
        bob_shared_bytes = bob_shared.to_bytes(
                    length=(bob_shared.bit_length() + 7) // 8,
                    byteorder="big"
                )
        alice_aes=alicekey.derive(alice_shared_bytes)
        bob_aes=bobkey.derive(bob_shared_bytes)
        return JsonResponse({"alice_key":alice_aes.hex(),"bob_key":bob_aes.hex()})
        print(alice_aes.hex())
        print(bob_aes.hex())
                
def ecdh(request):
    if request.method=="GET":
         return render(request,"keygeneration/ecdh.html")
    if request.method=="POST":
         


        p = 17
        a = -1
        b = 3
        G = (2, 3)

        n = 5


        # STEP 1: Add two points
        def point_add(P, Q):

            if P is None:
                return Q

            if Q is None:
                return P

            x1, y1 = P
            x2, y2 = Q

            if x1 == x2 and (y1 + y2) % p == 0:
                return None

            if P == Q:
                slope = (
                    (3 * x1**2 + a) *
                    pow(2 * y1, -1, p)
                ) % p

            # Point addition
            else:
                slope = (
                    (y2 - y1) *
                    pow((x2 - x1) % p, -1, p)
                ) % p

            x3 = (slope**2 - x1 - x2) % p
            y3 = (slope * (x1 - x3) - y1) % p

            return (x3, y3)


        # STEP 2: Scalar multiplication (Double and Add)
        def scalar_mult(k, P):

            result = None

            while k > 0:

                if k & 1:
                    result = point_add(result, P)

                P = point_add(P, P)
                k >>= 1

            return result


        # STEP 3: Generate private keys securely

        alice_private = secrets.randbelow(n - 1) + 1
        bob_private = secrets.randbelow(n - 1) + 1



        alice_public = scalar_mult(alice_private, G)
        bob_public = scalar_mult(bob_private, G)


        # STEP 5: Calculate shared secrets

        alice_shared = scalar_mult(alice_private, bob_public)
        bob_shared = scalar_mult(bob_private, alice_public)


        # STEP 6: Verify shared secrets

        if alice_shared != bob_shared:
            raise ValueError("Shared secrets do not match!")

        if alice_shared is None:
            raise ValueError("Invalid shared point!")


        # STEP 7: Convert shared point into bytes

        # Use the x-coordinate as the shared secret.
        shared_bytes = alice_shared[0].to_bytes(
            length=(p.bit_length() + 7) // 8,
            byteorder="big"
        )


        # STEP 8: Generate common salt

        salt = secrets.token_bytes(16)



        def derive_aes_key(shared_secret, salt, key_size=256):

            lengths = {
                128: 16,
                192: 24,
                256: 32
            }

            if key_size not in lengths:
                raise ValueError("Invalid AES key size")

            return HKDF(
                algorithm=hashes.SHA256(),
                length=lengths[key_size],
                salt=salt,
                info=b"AES-ECDH-KEY"
            ).derive(shared_secret)


        alice_aes_key = derive_aes_key(shared_bytes, salt, 256)
        bob_aes_key = derive_aes_key(shared_bytes, salt, 256)
        return JsonResponse({"alice_key":alice_aes_key.hex(),"bob_key":bob_aes_key.hex(),"match":alice_aes_key==bob_aes_key})
    




    
def rsa(request):
    return render(request,"keygeneration/rsa.html")
@require_POST
def generate_key(request):
    data=json.loads(request.body)
    key_size=int(data.get("key_size"))

    def is_prime(n, rounds=40):

        if n < 2:
            return False

        if n in (2, 3):
            return True

        if n % 2 == 0:
            return False

        d = n - 1
        s = 0

        while d % 2 == 0:
            d //= 2
            s += 1

        # Miller-Rabin test
        for _ in range(rounds):

            a = secrets.randbelow(n - 3) + 2

            x = pow(a, d, n)

            if x == 1 or x == n - 1:
                continue

            for _ in range(s - 1):
                x = pow(x, 2, n)

                if x == n - 1:
                    break
            else:
                return False

        return True


    def generate_prime(bits):

        while True:
            candidate = secrets.randbits(bits)

            # Ensure exact bit length and odd number
            candidate |= (1 << (bits - 1)) | 1

            if is_prime(candidate):
                return candidate
    def generate_keys(bits=key_size):

        p = generate_prime(bits // 2)
        q = generate_prime(bits // 2)

        while p == q:
            q = generate_prime(bits // 2)

        n = p * q
        phi = (p - 1) * (q - 1)

        e = 65537

        if gcd(e, phi) != 1:
            return generate_keys(bits)

        d = pow(e, -1, phi)

        public_key = n
        private_key = d

        return public_key, private_key


    public, private = generate_keys()
    

    return JsonResponse({"public_key":hex(public),"private_key":hex(private)})


@require_POST
def encrypt_rsa(request):
    data=json.loads(request.body)
    print(data)
    print("hi")
    plaintext=data.get("plaintext")
    plaintext=plaintext.encode("utf-8")
    public_key=int(data.get("public_key"),16)
    integeredtext=int.from_bytes(plaintext, byteorder="big")
    public_exponent=65537
    cipher=pow(integeredtext,public_exponent,public_key)
    cipher=str(cipher).encode("utf-8")
    cipherencoded=base64.b64encode(cipher).decode("utf-8")
    return JsonResponse({"ciphertext":cipherencoded})
   

def decrypt_rsa(request):
    data=json.loads(request.body)
    cipher=data.get("ciphertext")
    ciphertext=base64.b64decode(cipher).decode("utf-8")
    ciphertext=int(ciphertext)
    private_key=int(data.get("private_key"),16)
    public_key=int(data.get("public_key"),16)
    plain=pow(ciphertext,private_key,public_key)
    plain=plain.to_bytes((plain.bit_length() + 7) // 8,"big").decode("utf-8")
    return JsonResponse({"plaintext":plain})

