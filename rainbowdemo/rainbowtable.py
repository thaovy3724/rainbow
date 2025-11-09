import hashlib
import random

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

def generate_chain(password, chain_length, min_length, max_length, charset):
    """Generate a hash chain starting from the given password."""
    reduced = password
    chain = ""
    for i in range(chain_length):
        hashed = hash_function(reduced)
        chain += f"{reduced} -> {hashed}->"  # Append the current reduced value and hash to the chain
        reduced = reduce_function(hashed, i, min_length, max_length, charset)
    print(chain+"\n")
    return hashed  

def generate_table(number_of_chains, chain_length, min_length, max_length, charset):
    """Generate a table of random passwords and their corresponding chain tails."""
    table = {}
    for _ in range(number_of_chains):
        """assign the desired length to k because random.choices requires it to determine how many random characters to generate"""
        random_password = ''.join(random.choices(
            charset,
            k=random.randint(min_length, max_length))
        )
        chain_tail = generate_chain(random_password, chain_length, min_length, max_length, charset)
        table[random_password] = chain_tail
    table = dict(sorted(table.items(), key=lambda item: item[1]))
    return table

def save_to_file(table, filename, number_of_chains, chain_length, min_length, max_length, charset):
    """Save the generated table to a file."""
    with open(filename, "w") as file:
        file.write(f"{number_of_chains} {chain_length} {min_length} {max_length} {charset}\n")
        for random_password, chain_tail in table.items():
            file.write(f"{random_password} {chain_tail}\n")

def main():
    CHARSETS_SECTION = {
        "lower_alphanumeric": "abcdefghijklmnopqrstuvwxyz0123456789",
        "alphanumeric": "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
        "ascii": r"!#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~",
        "numeric": "1234567890"
    }
    #Choose charset 
    print("MENU CHARSET:")
    print("1. lower_alphanumeric")
    print("2. alphanumeric")
    print("3. ascii")
    print("4. numeric")

    while True:
        charset_name = input("Vui lòng chọn tổ hợp kí tự để tạo bảng rainbow (lower_alphanumeric, alphanumeric, ascii, numeric): ")
        if charset_name in CHARSETS_SECTION:  
            break  
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")
    charset = CHARSETS_SECTION[charset_name]

    #(number_of_chains, chain_length, min_length, max_length)
    number_of_chains = int(input("Vui lòng chọn số chuỗi muốn tạo: "))
    chain_length = int(input("Vui lòng chọn độ dài chuỗi muốn tạo: "))
    min_length = int(input("Vui lòng chọn độ dài mật khẩu tối thiểu: "))
    max_length = int(input("Vui lòng chọn độ dài mật khẩu tối đa: "))

    # Generate a table and save it to a file
    chains_table = generate_table(number_of_chains, chain_length, min_length, max_length, charset)
    save_to_file(chains_table, "rainbowtable.txt", number_of_chains, chain_length, min_length, max_length, charset_name)

main()