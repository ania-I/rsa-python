# RSA Python Object-Oriented Implementation

This project implements an **object-oriented RSA system** in Python.  
It allows you to generate RSA keys, encrypt integers, and decrypt them.

## Features

- Generate RSA key pairs (`n`, `e`, `d`)
- Encrypt and decrypt integers
- Clean object-oriented design
- Easily extensible for text encryption, padding, or key file storage

## Usage

```python
from rsa import RSA

# Create an RSA instance with key size (32 bits for quick testing)
rsa = RSA(bits=32)

# Generate keys
key = rsa.generate_keys()
print(f"Generated keys: e={key.e}, d={key.d}, n={key.n}")

# Encrypt and decrypt an integer
