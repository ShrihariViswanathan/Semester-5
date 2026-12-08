def crc(data, poly):
    data = list(data + '0' * 16)

    for i in range(len(data) - 16):
        if data[i] == '1':
            for j in range(17):
                data[i+j] = str(int(data[i+j]) ^ int(poly[j]))

    return ''.join(data[-16:])


data = input("Enter data bits: ")
poly = input("Enter 17-bit generator polynomial: ")

checksum = crc(data, poly)
codeword = data + checksum

print("CRC Checksum:", checksum)
print("Transmitted Data:", codeword)

received = input("Enter received data: ")

if crc(received, poly) == '0' * 16:
    print("No Error Detected")
else:
    print("Error Detected")