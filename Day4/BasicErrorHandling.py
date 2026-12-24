# basic error handling 
try:
    max_token=int(input("Enter you max token limmit"))
    print(f"Token limit set tothe max {max_token}")
except ValueError:
    print("Invalid input ! please enter a numeric  number not a text whixh ia string tyoe ")