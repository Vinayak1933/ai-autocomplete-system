# def divider():
#     print("-" * 12)
# print("Section A")
# divider()
# print("Section B")
# divider()
 

# def greet_user(name):
#     print("Welcome,", name)
# greet_user("Meera")
# greet_user("Harsh")


# def show_total(a, b):
#     print(a + b)
# def get_total(a, b):
#     return a + b
# show_total(4, 6)
# print(get_total(4, 6))  


# def apply_discount(price, percent):
#     saved = price * percent / 100
#     return price - saved
# final_bill = apply_discount(1800, 15)
# print("Pay:", final_bill)


# city = " Delhi "
# def show_city () :
#   city = " Pune " 
# print (" Inside :", city )
# show_city ()
# print (" Outside :", city )

# def count_even(n):
#     count = 0
#     for i in range(1, n + 1):
#         if i % 2 == 0:
#             count += 1
#     return count
# print (count_even(10))
# print (count_even(7)) 

# def sum_till ( n ) :
#     if n == 1:
#         return 1
#     return n + sum_till ( n - 1)
# print ( sum_till (5) )

# def digit_sum ( n ) :
#     if n < 10:
#         return n
#     return n % 10 + digit_sum ( n // 10)
# print ( digit_sum (4826) )






# def add_tax ( price , rate =18) :
#     return price + price * rate / 100

# final = add_tax (500)
# final = add_tax (500 , 12) 
# def factorial ( n ) :
#     if n <= 1:
#         return 1
#     return n * factorial ( n - 1)

# def digit_sum ( n ) :
#     if n < 10:
#         return n
#     return n % 10 + digit_sum ( n // 10)

# def power (b , e ) :
#     if e == 0:
#         return 1
#     return b * power ( b , e - 1)
# def safe_sqrt ( n ) :
#     if n < 0:
#         return -1 
#     print ( "Square root of", n, "is", n ** 0.5)
# safe_sqrt ( 25 )
# safe_sqrt ( -4 )


# def full_triangle(n):
#     for i in range(1, n + 1):
#         spaces = ' ' * (n - i)
#         stars = '*' * (2 * i - 1)
#         print(spaces + stars)


# n = int(input("Input "))
# full_triangle(n)


def diamond(n):
    
    for i in range(1, n + 1, 2):
        spaces = (n - i) // 2
        print(" " * spaces + "*" * i)

   
    for i in range(n - 2, 0, -2):
        spaces = (n - i) // 2
        print(" " * spaces + "*" * i)


try:
    num = int(input("Enter an odd integer: "))
    if num % 2 == 0:
        print("That's not an odd integer.")
    else:
        diamond(num)
except ValueError:
    print("Please enter a valid number.")
