###Q1
a = input("Enter first number ")
b = input("Enter second number ")
operators = input("Select an operator \n1 +\n2 -\n3 * \n4 \ \n ")
if operators =="1":
    def sum(a,b):
        return a + b
    print(int(a)+int(b))
elif operators =="2":
    def subtract(a,b):
        return a - b
    print(int(a)-int(b))
elif operators =="3":
    def multiply(a,b):
        return a * b
    print(int(a)*int(b))
elif operators =="4":
    def division(a,b):
        return a / b
    print(int(a)/int(b))
    # def sum(a,b):
    #     a = int(a)
    #     b = int(b)
    #     return a+b
# if operators =="2":
#     def subtraction(a,b):
#         return a-b
# if operators =="1":
#     def division(a,b):
#         return a+b
# if operators =="1":
#     def multiplication(a,b):
#         return a*b   
# operators 

###Q2
# while True:
#     user_input = int(input("Enter a number (or type 'exit' to quit): "))
#     if user_input == "exit":
#         print("Goodbye!")
#         break       # break out of loop
#     num = int(user_input)   # convert to integer
#     if num % 2 == 0:
#         print("The number is even ")
#     else:
#         print("The number is odd ")



###Q3
# while True:
#     age = input("Enter your age (or type exit to quit): ")
#     if age == "exit":
#         print("Goodbye!")
#         break
#     try:
#         if int(age) >= 18:
#             print("You can vote")
#         else:
#             print("You cannot vote")
#     except:
#         print("Invalid input")