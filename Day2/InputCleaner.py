#input cleaner

raw_prompt=input("Enter your prompt:")

# 1.clean extra whitespace and normalise  casting for checks
cleaned= raw_prompt.strip()
normalized= cleaned.lower()

# 2.Validate before processing 
if not cleaned:
    print("Error: prompt cannott be empty.")
elif len(cleaned)<5:
    print("Error: prompt too short for answering the output please provide more")
elif "password" in normalized or "api_key" in normalized:
 print("Warning: do not share sensitive credential in prompt.")
else:
   print("\n propt acceptd!")
   print(f"Cleaned promt: '{cleaned}'")
   print(f"chracter count:{len(cleaned)}")