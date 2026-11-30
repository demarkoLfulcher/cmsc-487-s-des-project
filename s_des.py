import itertools

# Initial and Inverse Initial Permutations
IP = [4, 8, 2, 7, 1, 5, 6, 3]
IP_inverse = [5, 3, 8, 1, 6, 7, 4, 2]

# Expansion permutation
E = [4, 1, 2, 3, 2, 3, 4, 1]

# Permutation P
P = [2, 4, 3, 1]

# Key schedule permutations
PC1 = [8, 5, 4, 6, 10, 3, 9, 1, 7, 2]
PC2 = [9, 3, 8, 4, 7, 2, 10, 1]

# S-boxes
S1 = [[3, 2, 1, 0],
      [1, 0, 3, 2],
      [1, 3, 0, 2],
      [3, 2, 3, 1]]

S2 = [[2, 0, 1, 3],
      [2, 1, 0, 3],
      [0, 1, 2, 3],
      [3, 0, 1, 0]]

# Permute function will be used 
# for the previously stated 
# permutation

def permute(bits, permutation):
    return ''.join(bits[i-1] for i in permutation)

# Will be called in the generate_keys function
def shift_left(bits, shifts=1):
    return bits[shifts % len(bits):] + bits[:shifts % len(bits)]

# Generate subkeys based on the number of rounds and key
def generate_keys(key, num_rounds=4):
    key = permute(key, PC1)
    left, right = key[:5], key[5:]
    subkeys = []
    shift_schedule = [1] + [2] * (num_rounds - 1)
    for shifts in shift_schedule:
        left, right = shift_left(left, shifts), shift_left(right, shifts)
        subkeys.append(permute(left + right, PC2))
    return subkeys[:num_rounds]  
    for shifts in shift_schedule:
        left, right = shift_left(left, shifts), shift_left(right, shifts)
        subkeys.append(permute(left + right, PC2))
    return subkeys

# Will be used in f_function and feistel_round
def xor(bits1, bits2):
    return ''.join('1' if b1 != b2 else '0' for b1, b2 in zip(bits1, bits2))

# Will be used in f_function
def sbox_lookup(bits, sbox):
    row = int(bits[0] + bits[3], 2)
    col = int(bits[1] + bits[2], 2)
    return f"{sbox[row][col]:02b}"

# Will be used in feistel_round
def f_function(bits, key):
    bits = permute(bits, E)
    bits = xor(bits, key)
    left, right = bits[:4], bits[4:]
    s1_out = sbox_lookup(left, S1)
    s2_out = sbox_lookup(right, S2)
    bits = s1_out + s2_out
    return permute(bits, P)

# Will be used in encrypt 
def feistel_round(left, right, key):
    return right, xor(left, f_function(right, key))

# Will encrypt some 8 bit string
def encrypt(plaintext, key, num_rounds=4):
    subkeys = generate_keys(key, num_rounds)
    bits = permute(plaintext, IP)
    left, right = bits[:4], bits[4:]
    for i in range(num_rounds):
        left, right = feistel_round(left, right, subkeys[i])
    return permute(right + left, IP_inverse)

# Will decrypt some 8 bit string
def decrypt(ciphertext, key, num_rounds=4):
    subkeys = generate_keys(key, num_rounds)
    bits = permute(ciphertext, IP)
    left, right = bits[:4], bits[4:]
    for i in reversed(range(num_rounds)):
        left, right = feistel_round(left, right, subkeys[i])
    return permute(right + left, IP_inverse)
