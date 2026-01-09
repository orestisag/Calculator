first_number = int(input("Enter a 1st number: "))
operator = input("Choose an operator (+), (-), (*), (/): ")
second_number = int(input("enter a 2nd number: "))
if operator=="+":
    print (first_number,"+",second_number,"=",first_number+second_number)
elif operator=="-":
    print (first_number,"-",second_number,"=",first_number-second_number)
elif operator=="*":
    print (first_number,"*",second_number,"=",first_number*second_number)
else:
    print (first_number,"/",second_number,"=",first_number/second_number)



