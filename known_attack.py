from s_des import encrypt, decrypt
import time

start = time.time()

def known_attack():
    # Example usage
    kplain  = ["0x42", "0x72", "0x75", "0x74", "0x65"]
    kcipher = ["0xf", "0x85", "0x3b", "0x2e", "0xed"]

    pt1 = bin(int(kplain[0],16))[2:].zfill(8)
    keys = {}
    for i in range(2**10):
        key = bin(i)[2:].zfill(10)
        ct1 = encrypt(pt1,key)
        keys.setdefault(ct1, []).append(key)

    key_pair = []
    ct2 = bin(int(kcipher[0],16))[2:].zfill(8)
    for i in range(2**10):
        key = bin(i)[2:].zfill(10)
        pt2 = decrypt(ct2, key)
        if ( pt2 in keys ):
            for k in keys[pt2]:
                key_pair.append((k,key))



    DS_DES_key = ""
    for key in key_pair:
        #print("----", key ,"----")
        tmp = []
        for (kpt,kct) in zip(kplain,kcipher):
            kpt = bin(int(kpt,16))[2:].zfill(8)
            double_des_e = encrypt(kpt,key[0])
            double_des_e = encrypt(double_des_e,key[1])
            double_des_e = hex(int('0b'+double_des_e,2))
            #print(double_des_e)
            if (double_des_e == kct):
                #print(hex(int('0b'+kpt,2)),double_des_e)
                tmp.append((hex(int('0b'+kpt,2)), kct))
        if(len(tmp) == 5):
            print("----", key ,"----")
            print(tmp)
            DS_DES_key = key
    return DS_DES_key



DS_DES_key = known_attack()

end = time.time()
print("The time of execution of above program is: " , (end-start) , "s")

