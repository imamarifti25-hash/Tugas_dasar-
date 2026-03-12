data_list = ["Python", "Java", "C++"]

# Tuple
data_tuple = ("Laptop", "Mouse", "Keyboard")

# Dictionary
data_dict = {
    "nama": "Imam",
    "umur": 20,
    "jurusan": "Informatika"
}

# List of Dictionary
list_of_dict = [
    {"nama": "Ali", "umur": 19},
    {"nama": "Budi", "umur": 21},
    {"nama": "Citra", "umur": 20}
]
print ("=== list ===")
print ()
print("List:", data_list)
print ()
print ("tuple")
print ()
print("Tuple:", data_tuple)
print ()
print ("=== list of dictionary ===")
print ()
print("List of Dictionary:", list_of_dict)
print ()
print("=== data dict ===")
print ()
for kunci,nilai in data_dict.items():
    print (f"{kunci}: {nilai}")
    
    print (".......SELESAI........")
