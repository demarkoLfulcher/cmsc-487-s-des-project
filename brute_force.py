# from known_attack import DS_DES_key
from s_des import encrypt,decrypt
import time 

start = time.time()

kplain  = ["0x42", "0x72", "0x75", "0x74", "0x65"]
kcipher = ["0xf", "0x85", "0x3b", "0x2e", "0xed"]

def brute_force():
    for i in range(2**10):
        k1 = bin(i)[2:].zfill(10)
        for j in range(2**10):
            k2 = bin(j)[2:].zfill(10);
            # print(DS_DES_key)

            pt1 = bin(int(kplain[0],16))[2:].zfill(8)
            pt2 = bin(int(kplain[1],16))[2:].zfill(8)
            pt3 = bin(int(kplain[2],16))[2:].zfill(8)
            pt4 = bin(int(kplain[3],16))[2:].zfill(8)
            pt5 = bin(int(kplain[4],16))[2:].zfill(8)

            ct1 = encrypt(encrypt(pt1,k1), k2)
            ct2 = encrypt(encrypt(pt2,k1), k2)
            ct3 = encrypt(encrypt(pt3,k1), k2)
            ct4 = encrypt(encrypt(pt4,k1), k2)
            ct5 = encrypt(encrypt(pt5,k1), k2)
        
            kct1 = bin(int(kcipher[0],16))[2:].zfill(8)
            kct2 = bin(int(kcipher[1],16))[2:].zfill(8)
            kct3 = bin(int(kcipher[2],16))[2:].zfill(8)
            kct4 = bin(int(kcipher[3],16))[2:].zfill(8)
            kct5 = bin(int(kcipher[4],16))[2:].zfill(8)

            if ( ct1 == kct1 and ct2 == kct2 and ct3 == kct3 and ct4 == kct4 and ct5 == kct5 ):
                return (k1,k2)
def main(): 
    print(brute_force())

main()

end = time.time()
print("The time of execution of above program is: " , (end-start)/60 , "minutes")


