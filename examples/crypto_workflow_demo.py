import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from kyber import Kyber512
from gen_shares import generate_shares, reconstruct_secret

pk, sk = Kyber512.keygen()
ciphertext, key_1 = Kyber512.enc(pk)
key_2 = Kyber512.dec(ciphertext, sk)

print("Kyber workflow:", key_1 == key_2)

shares, verify = generate_shares(256, 5, 3, 1009, 17)
secret = reconstruct_secret(shares[:3], 1009)

print("Shares:", shares)
print("Commitments:", verify)
print("Recovered:", secret)
print("Workflow result:", secret == 256)
