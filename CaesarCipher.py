import random

key = None

def encrypt(es,key):
    #AZ [65,90] -> az [97,122]  32, mnc 65
    islower = ''
    a = [0,25]
    for ele in list(es):
        if ele.islower():
            islower += "1"
        else:
            islower += "0"

    encrnum = 0
    encrstr = ""

    for ind in range(len(es)):
        if islower[ind] == "1":
            encrnum = ((ord(es[ind])-97) + key)%(a[1]+1)
            encrstr += chr(encrnum+97)
        else:
            encrnum = ((ord(es[ind])-65) + key)%(a[1]+1)
            encrstr += chr(encrnum+97)
    final = ""
    for ind in range(len(encrstr)):
        if islower[ind] == "1":
            final += (chr(ord(encrstr[ind])-32)).lower()
        else:
            final += (encrstr[ind]).upper()
    return final

def decrypt(ds,key):
    #AZ [65,90] -> az [97,122]  32, mnc 65
    islower = ''
    a = [0,25]
    for ele in list(ds):
        if ele.islower():
            islower += "1"
        else:
            islower += "0"
    encrnum = 0
    encrstr = ""

    for ind in range(len(ds)):
        if islower[ind] == "1":
            encrnum = ((ord(ds[ind])-97) - key)%(a[1]+1)
            encrstr += chr(encrnum+97)
        else:
            encrnum = ((ord(ds[ind])-65) - key)%(a[1]+1)
            encrstr += chr(encrnum+97)
    final = ""

    for ind in range(len(encrstr)):
        if islower[ind] == "1":
            final += (chr(ord(encrstr[ind])-32)).lower()
        else:
            final += (encrstr[ind]).upper()
    return final

def generateMSG(s):
    var = input(s)
    return var


encrypted = encrypt(generateMSG("Please enter a passcode >"),11)

print(encrypted)

var = int(input("Please enter a valid key"))
print(decrypt(encrypted,var))