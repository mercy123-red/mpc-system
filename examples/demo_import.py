import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from kyber import Kyber512
from AES_CBC import AES_CBC_enc, AES_CBC_dec
from gen_shares import generate_shares, reconstruct_secret

pk, sk = Kyber512.keygen()
ciphertext, shared_key_1 = Kyber512.enc(pk)
shared_key_2 = Kyber512.dec(ciphertext, sk)

print("Kyber shared key match:", shared_key_1 == shared_key_2)

key = "000102030405060708090a0b0c0d0e0f"
plaintext = "00000000000000000000000000000666"
cipher = AES_CBC_enc(plaintext, key)
plain = AES_CBC_dec(cipher, key)

print("AES ciphertext:", cipher)
print("AES decrypt result:", plain)
print("AES roundtrip match:", plain == plaintext)

shares, verify = generate_shares(101, 3, 3, 1009, 17)
secret = reconstruct_secret(shares[:3], 1009)

print("Secret shares:", shares)
print("Feldman commitments:", verify)
print("Recovered secret:", secret)
print("Secret recovery match:", secret == 101)
