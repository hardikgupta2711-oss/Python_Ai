# dictionaries in python 
message={
    "role":"user",
    "content":"explain python list in one snetense"
}

print(message["role"])   # output :user
print(message.get("tokens",0))   # safe lookup : return 0 if tokens dosent exist 
message["tokens"]=12     # add a new key value pair 
print(message) #print the new kwyvalue and value in the dictionary