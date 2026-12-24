a=["user writtin prompt","prompt submitted","prompt send to llm","user manual prompt"]
for i in a:
   print(f"prompt Sequence{i}")

## printing numbers

b=[1,2,3,4,5,6,7,8,9,10]
for i in b:
    print(f"Numbers:- {i}")

###finding eben numbers
for i in range(1,51):
    if i%2==0:
        print(i)

####findind odd numbers 
for i in range(1,51):
   if i%2 !=0:
         print(i)

#### multiplication of number by user 
n=int(input("enter a number"))
for i in range (1,11):
    print(n,"x",i,"=",n*i)


##### printing name in single word in single line  
name=input("enter your name:-")
for i in name:
    print(i)

######printing elements of list 
a=[10,20,30,40,50]
for i in a:
    print(i)

#######Range in programm
for i in range(1,10):
   print(i)

########range with 1 argument 
for i in range(5):
    print(i)

######### range with 2 argument
for i in range (1,16):
   print(i)

########## Range with 3 argument 
for i in range(1,16,2):
    print(i) 