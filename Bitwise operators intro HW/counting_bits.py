num = int(input("Enter an integer :"))
org_num = num
count = 0
while(num>0):
    count += 1
    num >>= 1
    
print(f"{org_num} has {count} amount of bits")