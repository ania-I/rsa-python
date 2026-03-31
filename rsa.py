import sympy
import math

class RSAKey:
    """Classe pour stocker les clés RSA"""
    def __init__(self, n, e, d):
        self.n = n
        self.e = e
        self.d = d

class RSA:
    """Classe principale pour RSA"""
    def __init__(self, bits=1024):
        self.bits = bits
        self.key = None

    def _generate_prime(self):
        """Génère un nombre premier aléatoire de taille bits//2"""
        start = 2**(self.bits//2 - 1)
        end = 2**(self.bits//2) - 1
        return sympy.randprime(start, end)

    def _choose_e(self, phi):
        """Choisit un exposant e premier avec phi"""
        e = 65537  # standard pour RSA
        if math.gcd(e, phi) == 1:
            return e
        # fallback : chercher un autre e
        for candidate in range(3, phi, 2):
            if math.gcd(candidate, phi) == 1:
                return candidate
        raise ValueError("Impossible de trouver e")

    def generate_keys(self):
        """Génère les clés RSA"""
        p = self._generate_prime()
        q = self._generate_prime()
        while q == p:
            q = self._generate_prime()

        n = p * q
        phi = (p - 1) * (q - 1)
        e = self._choose_e(phi)
        d = pow(e, -1, phi)

        self.key = RSAKey(n, e, d)
        return self.key

    def encrypt(self, plaintext):
        """Chiffrement d'un entier"""
        if not self.key:
            raise ValueError("Clés non générées")
        return pow(plaintext, self.key.e, self.key.n)

    def decrypt(self, ciphertext):
        """Déchiffrement d'un entier"""
        if not self.key:
            raise ValueError("Clés non générées")
        return pow(ciphertext, self.key.d, self.key.n)

rsa = RSA(bits=32)  
key = rsa.generate_keys()
print(f"e={key.e}, d={key.d}, n={key.n}")

msg = 42
cipher = rsa.encrypt(msg)
plain = rsa.decrypt(cipher)
print(f"Message original: {msg}, Chiffré: {cipher}, Déchiffré: {plain}")