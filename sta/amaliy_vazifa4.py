def check_pet(items, pet_name):

    pname = pet_name.capitalize()

    if pet_name in items:
        return f"{pname} is gone..."
    else:
        return f"{pname} is here!"

pet_name = "timmy"

items1 = {
    "tv": 30,
    "timmy": 20
}

print(check_pet(items1, pet_name))  

items2 = {
    "tv": 30
}

print(check_pet(items2, pet_name))