The code encrypts and protects sensitive messages or files using Fernet, a symmetric encryption AES. Users that obtain the correct key can accessthe data for their use. The encryption of the data
was completed using SHA-256 hashing and the key is stored in a file for data access anytime. Entropy creates compressed or shortened data that represents the data without losing it and I beleive that was shown 
with Fernet generating a key at random and is resistant to attacks. Once the key is generated it is saved to a file. 
