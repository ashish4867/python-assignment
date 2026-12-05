full_name=(input("Enter your full name: ")).strip().title()
long=len(full_name)

birth_year=int(input("Enter your birth year: "))
current_year=2026
age=current_year-birth_year


if long>10:
    print(f"Hello, {full_name.upper()}! You are {age} years old and have a long name.")
else:
    print(f"Hello, {full_name}! You are {age} years old and have a short name.")