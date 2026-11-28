# CRC-CCITT (16-bit) Error Detection Program

def crc_division(data, generator):
    data = list(data)
    generator = list(generator)
    n = len(generator)

    for i in range(len(data) - n + 1):
        if data[i] == '1':
            for j in range(n):
                data[i + j] = str(int(data[i + j]) ^ int(generator[j]))

    return ''.join(data[-(n - 1):])


# Step 1: Read generator polynomial
generator = input("Enter generator polynomial (binary): ")

# Step 2: Read original message
message = input("Enter binary message: ")

# Step 3: Append zeros
appended_message = message + '0' * (len(generator) - 1)

# Step 4: Perform CRC division
remainder = crc_division(appended_message, generator)

# Step 5: Append CRC checksum
transmitted_message = message + remainder

print("\n--- Sender Side ---")
print("Original Message:", message)
print("CRC Checksum:", remainder)
print("Transmitted Message:", transmitted_message)

# Step 6: Receiver side
received_message = input("\nEnter received message: ")

# Step 7: Check for errors
check_remainder = crc_division(received_message, generator)

print("\n--- Receiver Side ---")
print("Received Message:", received_message)
print("Remainder:", check_remainder)

if int(check_remainder, 2) == 0:
    print("No error detected. Message received successfully.")
else:
    print("Error detected in received message!")
