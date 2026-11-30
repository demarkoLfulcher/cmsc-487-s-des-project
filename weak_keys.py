
from s_des import permute, shift_left, PC1, PC2 

def weak_keys():
    for i in range(2**10):
        bits = bin(i)[2:].zfill(10)
        perm = permute(bits,PC1)
        perm = shift_left(perm)
        k1 = permute(perm, PC2)
        
        perm = shift_left(perm,2)
        k2 = permute(perm, PC2)
        
        perm = shift_left(perm,2)
        k3 = permute(perm, PC2)
        
        perm = shift_left(perm,2)
        k4 = permute(perm, PC2)
        if ( k1 == k2 == k3 == k4  ):
            print(f"key: {bits}")
            print(f"subkeys: \n\t -> {k1}\n\t -> {k2}\n\t -> {k3}\n\t -> {k4}\n")


weak_keys()
