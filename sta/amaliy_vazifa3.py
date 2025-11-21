def int_str(integer):
    return f"{integer}"

def str_int(string):
    return int(string)

print(int_str(4))        
print(str_int("4"))      
print(int_str(29348))  

print(type(int_str(4)))        
print(type(str_int("4")) )     
print(type(int_str(29348)))