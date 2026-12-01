# S-DES Cryptanalysis: Meet-in-the-Middle Attack

A Python implementation of the Simplified Data Encryption Standard (S-DES) and a meet-in-the-middle attack that recovers the 20-bit key of Double S-DES. Built for CMSC 487 at the University of Maryland, Baltimore County (UMBC).supervised by Prof. Edward Zieglar 

## Overview

S-DES is a small Feistel cipher modeled on DES, with an 8-bit block and a 10-bit key. Encrypting twice with two keys (Double S-DES) gives a 20-bit key, which looks like it should take about a million tries to brute force. The meet-in-the-middle attack shows why it doesn't: by encrypting forward from the plaintext and decrypting backward from the ciphertext, then matching in the middle, the search drops to roughly two sets of 1,024 operations.

This project:

- Implements S-DES from scratch (permutations, key schedule, S-boxes, Feistel rounds)
- Recovers the Double S-DES key from five known plaintext/ciphertext pairs using meet-in-the-middle
- Compares the attack's runtime against a brute-force key search
- Uses the recovered key to decrypt a message encrypted in CBC mode
- Finds the S-DES weak keys

## Results

| Task | Result |
| --- | --- |
| Recovered key `(k1, k2)` | `('1011100110', '1101000011')` |
| Meet-in-the-middle runtime | about 0.9 seconds (average of 5 runs) |
| Brute-force runtime | about 2.9 minutes (average of 5 runs) |
| Speedup | roughly 190x |

**Weak keys** (keys whose subkeys are all identical, so encryption and decryption are the same operation):

| Key | Subkey |
| --- | --- |
| `0000000000` | `00000000` |
| `0001001111` | `00110110` |
| `1110110000` | `11001001` |
| `1111111111` | `11111111` |

## Project Structure

```
Meet-in-Middle/
├── s_des.py          # S-DES cipher: key schedule, f-function, encrypt/decrypt
├── known_attack.py   # Meet-in-the-middle attack on Double S-DES
├── brute_force.py    # Brute-force key search for comparison
├── CBC_mode.py       # Decrypts the CBC-mode ciphertext with the recovered key
├── weak_keys.py      # Searches all 1,024 keys for S-DES weak keys
└── answers.txt       # Written answers for the assignment
```

## How It Works

**S-DES** (`s_des.py`) runs an initial permutation, four Feistel rounds, and an inverse permutation. Each round expands the right half, XORs it with a round subkey, passes it through two S-boxes, and permutes the result. Subkeys come from permuting the 10-bit key, splitting it into halves, and rotating each half.

**Meet-in-the-middle** (`known_attack.py`):

1. Encrypt the first known plaintext under all 1,024 possible `k1` values and store the results in a lookup table.
2. Decrypt the matching ciphertext under all 1,024 possible `k2` values and check each result against the table.
3. Every match is a candidate `(k1, k2)` pair. Test each candidate against all five plaintext/ciphertext pairs to find the true key.

**Brute force** (`brute_force.py`) tries every `(k1, k2)` pair, up to about one million combinations, until one fits all five pairs.

## Usage

Requires Python 3. No external packages are needed.

Run each script from inside the `Meet-in-Middle/` folder:

```bash
cd Meet-in-Middle

python known_attack.py   # Meet-in-the-middle attack (prints key and runtime)
python brute_force.py    # Brute-force search (prints key and runtime)
python CBC_mode.py       # Decrypts the CBC message
python weak_keys.py      # Lists the weak keys
```

`CBC_mode.py` imports the key from `known_attack.py`, so it runs the attack first before decrypting.

## Author

DeMarko Fulcher

> This was a course project. If you are currently taking this course, please follow your instructor's academic integrity policy.
