import hashlib
import bisect

def hash_function(plaintext):
    """Hash the plaintext using SHA256 and return the hexadecimal digest."""
    return hashlib.sha256(plaintext.encode('utf-8')).hexdigest()
        
def reduce_function(hashstring, col, min_length, max_length, charset):
    """Reduce the hash to a plaintext string of a specified length."""
    length = len(charset)
    reduced_value = ""
    pswLength = int(hashstring[1], 16) % (max_length - min_length) + min_length
    plaintextKey = (int(hashstring, 16) ^ col) % (length ** pswLength)
    for _ in range(pswLength):
        reduced_value += charset[plaintextKey % length]
        plaintextKey //= length
    return reduced_value

def readRainbowTable(filename):
    table = {}
    with open(filename, "r") as file:
            # Read the first line as rainbowInfo
            rainbowInfo = file.readline().strip().split()
            table['number_of_chains'] = rainbowInfo[0]
            table['chain_length'] = rainbowInfo[1]
            table['min_length'] = rainbowInfo[2]
            table['max_length'] = rainbowInfo[3]
            table['charset'] = rainbowInfo[4]

            # Read the rest of the file as key-value pairs
            data = {}
            for line in file:
                # Split the line into key and value
                key, value = line.strip().split(maxsplit=1)
                data[key] = value

            table['data'] = data
    return table

def findChain(chain_tails, target):
    # Use bisect to find the insertion point for target
    index = bisect.bisect_left(chain_tails, target)
    # Verify if the chain_tail at the found index matches the target
    if index < len(chain_tails) and chain_tails[index] == target:
        return index  # Return the (random_password, chain_tail) tuple
    
    return None  # Not found

def findReverse(reduced, target, chain_length, min_length, max_length, charset):
    found = False
    for i in range(chain_length):
        print(reduced)
        hashed = hash_function(reduced)
        print(hashed)
        if hashed == target:
            found = True
            break
        reduced = reduce_function(hashed, i, min_length, max_length, charset)
        print(reduced)
        print("--------------------------")
        
    if found:
        print("Mật khẩu tìm được là: "+ reduced)
    else:
        print("Không tìm thấy mật khẩu")

def findPassword(table, target):
    data = table['data']
    keys = list(data.keys())
    chain_length = int(table['chain_length'])
    min_length = int(table['min_length'])
    max_length = int(table['max_length'])
    charset = table['charset']
    CHARSETS_SECTION = {
            "lower_alphanumeric": "abcdefghijklmnopqrstuvwxyz0123456789",
            "alphanumeric": "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
            "ascii": r"!#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~",
            "numeric": "1234567890"
        }
    charset = CHARSETS_SECTION[charset]
     # Extract the chain_tail values as a separate list
    chain_tails = [chain_tail for _, chain_tail in data.items()]
    index = findChain(chain_tails, target)
    print(chain_length, min_length, max_length, charset)
    if index == None:
        for j in range (1, chain_length):
            hashed = target
            for i in range (chain_length-j, chain_length):
                print("hashed: "+ hashed)
                reduced = reduce_function(hashed, i, min_length, max_length, charset)
                print("reduce: "+reduced)
                hashed_tmp = hashed
                hashed = hash_function(reduced)
            print("------------------------------------")
            index = findChain(chain_tails, hashed_tmp)
            if index != None: 
                break
    
        #check index
        if index == None: 
            print("Không tìm thấy mật khẩu")
        else: 
            reduced = keys[index]
            findReverse(reduced, target, chain_length, min_length, max_length, charset)
    else: 
        reduced = keys[index]
        print(reduced)
        findReverse(reduced, target, chain_length, min_length, max_length, charset)

def main():
    #Read rainbowtable
    table = readRainbowTable("rainbowtable.txt")
    hashed = input("Nhập hashString cần bẻ khóa: ")
    findPassword(table, hashed)

main()