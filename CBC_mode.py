from s_des import decrypt,xor
from known_attack import DS_DES_key

KEY = DS_DES_key
PLAINTEXT = "aa7a211c558bc0cedb51887f5e98de4d315b8b78cb39cb598c6b54cd6b54d5ef25a464c24e55dde1e4b3c477723c406d37fc6e0599e9d24d907849cd391267b6e3fe25f516accfbe297b4540078563fc25d0dbefc6e04fee3818d60aeec460798ad78d"
IV = bin(int("0xa6",16))[2:].zfill(8)
MESSAGE = []

def CBC_decrypt(pt,k,iv):
    k1 = k[0]
    k2 = k[1]
    blocks = [pt[i:i+2] for i in range(0, len(pt), 2)]


    for i in range(len(blocks)):
        blocks[i] = bin(int(blocks[i],16))[2:].zfill(8)
 
    for block in blocks:
        block = block.zfill(8)
        ct = decrypt(decrypt(block,k2), k1)
        ct = xor(ct,iv)
        iv = block
        MESSAGE.append(chr(int(ct,2)))
    
    blocks = ''.join(MESSAGE)
    return blocks

def main():
    print("Message: " , CBC_decrypt(PLAINTEXT, KEY, IV))

main()
