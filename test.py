from rsa import RSA


def main():
    rsa=RSA(bits=32)
    key=rsa.generate_keys()
    print(f"Clés générées : e={key.e}, d={key.d}, n={key.n}")

    message=42
    cipher=rsa.encrypt(message)
    plain=rsa.decrypt(cipher)
    print(f"message:{message}")
    print(f"cipher: {cipher}")
    print(f"reconstructed message: {plain}")



if __name__=="__main__":
    main()

