# 1) Take three integer inputs from the user and store them in `a`, `b`, and `c`.
a=int(input("enter a value :"))
b=int(input("enter a value :"))
c=int(input("enter a value :"))
# 2) Calculate the average of `a`, `b`, and `c`:
avg=(a+b+c)/3

# - Add them and divide by 3

# - Store the result in `avg`
print("average=",avg)

# - Print `avg`

# 3) Compare `avg` with `a`, `b`, and `c` using if–elif:




# - If `avg` is greater than all three numbers, print that it is higher than `a`, `b`, and `c`.
if avg>a and avg>b and avg>c:
    print("average is higher")
# - Else if `avg` is greater than `a` and `b`, print that it is higher than `a` and `b`.
elif avg>a and avg>b:
    print("%d is greater than,%d ,%d"%(avg,a,b))

# - Else if `avg` is greater than `a` and `c`, print that it is higher than `a` and `c`.
elif avg>a and avg>c:
    print("%d is greater than,%d ,%d"%(avg,a,c))

# - Else if `avg` is greater than `b` and `c`, print that it is higher than `b` and `c`.
elif avg>c and avg>b:
    print("%d is greater than,%d ,%d"%(avg,c,b))
# - Else if `avg` is greater than only `a`, print that it is just higher than `a`.
elif avg>a:
    print("%d is greater than %d"%(avg,a))

# - Else if `avg` is greater than only `b`, print that it is just higher than `b`.
elif avg>b:
    print("%d is greater than %d"%(avg,b))

# - Else if `avg` is greater than only `c`, print that it is just higher than `c`.
elif avg>c:
    print("%d is greater than %d"%(avg,c))
# 4) If none of the above conditions match, print "invalid input".
else:
    print("invalid input")