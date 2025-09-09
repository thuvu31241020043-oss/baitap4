# 1.Write python program:
# a)Convert two lists into a dictionary
keys = ["VietNam","Japan"]
values = ["HoCHiMinh","Osaka"]
print(dict(zip(keys,values)))
# b)Merge two Python dictionaries into one
dict_1 = {"t":3,"n":6}
dict_2 = {"tn":25,"nt":5}
print ("Merged_dictionary:",{**dict_1, **dict_2})

# c)Print the value of key ‘history’ from the below dict
#    {‘id’:4, ’history’:’sample’, ’price’:73}
data_dict = {"id":4, "history":"sample", "price":73}
print("Value of history:", data_dict["history"])
# a)Initialize dictionary with default values
keys_a = ["x","y","z"]
default_dict = dict.fromkeys(keys_a, 0)
print("Initialize dictionary:", default_dict)
# b)Create a dictionary by extracting the keys from a given dictionary
dict_original = {"a":10, "b":20, "c":30, "d":40}
extract_keys = ["c","d"]
new_dict ={k: dict_original[k] for k in extract_keys}
print(new_dict)
# c)Delete a list of keys from a dictionary
dict_c = {"a":1,"b":2,"c":3,"d":4}
keys_remove = ["a","d"]
for k in keys_remove:
    dict_c.pop(k,None)
print(dict_c)
# d)Check if a value exists in a dictionary
my_dict = {"oct":12,"tobi":16}
print(16 in my_dict.values())
# e)Rename key of a dictionary
student = {"id":123,"name":"thuvu"}
student["student_id"] = student.pop("id")
# f)Get the key of a minimum value from the following dictionary
#   {‘a’:4, ’b’:18, ’c’:73}
num_keys = {"a":4,"b":18,"c":73}
min_num = min(num_keys, key=num_keys.get)
print(min_num)
# a)Change value of a key in a nested dictionary
uehers = {"name":"Ton","marks":{"math":9,"python":8}}
uehers["marks"]["python"] = 9
print(uehers)
# 2.Write a Python program that counts the number of times characters appear in a text paragraph and its appearing positions.
s= ("Keys views are set-like since their entries are unique and hashable")
stats = {}
for ch in s:
    dem = 1
    if stats.get(ch) is not None:
        dem = int(stats[ch]) + 1
    stats[ch] = dem
for key in stats.keys():
    print(f"Ky tu {key} xuar hien {stats[key]} lan")
# 3.Write a program using a dictionary containing keys starting from 1 and valuescontaining prime numbers less than a value N.
def is_prime(num):
    """
    Checks if a given number is prime.
    """
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def generate_prime_dictionary(N):
    """
    Generates a dictionary with keys starting from 1 and values as prime numbers less than N.
    """
    prime_dict = {}
    key_counter = 1
    num = 2  
    while num < N:
        if is_prime(num):
            prime_dict[key_counter] = num
            key_counter += 1
        num += 1
    return prime_dict
try:
    N_value = int(input("Enter a value N: "))
    if N_value <= 2:
        print("Please enter a value N greater than 2 to find prime numbers.")
    else:
        primes_dictionary = generate_prime_dictionary(N_value)
        print(f"Prime numbers less than {N_value} (in a dictionary):")
        print(primes_dictionary)
except ValueError:
    print("Invalid input. Please enter an integer.")
