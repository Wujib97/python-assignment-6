# assignment 
# ======================
# FUNCTIONS & SCOPE TASKS
# ======================

# 1
def sum_of_two_numbers(a, b):
    return print(f"sum of {a} and {b} =", a + b)

sum_of_two_numbers(10, 90)

"""
    Task 1:
    Write a function that accepts two numbers (a and b) as parameters
    and returns their sum.
    Test the function by calling it with different numbers.
    """
    
pass

# 2
def square_number(n):
    return print(f"square number {n} =", n * n)

square_number(4) 

"""
    Task 2:
    Write a function that accepts a number and returns its square.
    Example: square_number(5) → 25
    """
pass    


# 3
def greet_user(name):
    greet = "what's good"
    return print(greet, name)

greet_user("wick")
"""
    Task 3:
    Write a function that accepts a person's name as a parameter
    and prints a greeting message like: "Hello, John!"
    """
pass


# 4
def area_of_rectangle(length, width):
    result = length * width 
    return print(f"area = {length} x {width} =", result)   

area_of_rectangle(12, 8)

"""
    Task 4:
    Write a function that accepts the length and width of a rectangle
    and returns its area.
    Formula: area = length * width
    """
pass


# 5
def perimeter_of_square(side):
    return print(f"perimeter ({side}) =", side * 4)     

perimeter_of_square(20)

"""
    Task 5:
    Write a function that accepts the side length of a square
    and returns its perimeter.
    Formula: perimeter = 4 * side
    """
pass


# 6
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return print("fahrenheit =", fahrenheit)


celsius_to_fahrenheit(160)

"""
    Task 6:
    Write a function that converts a temperature from Celsius to Fahrenheit.
    Formula: (celsius * 9/5) + 32
    """
pass


# 7
def find_max(a, b, c):
    if a >= b and a >= c:
        print("the largest numnber is:", a)
        return a
    elif b >= a and b >= c:
        print("the largest numnber is:", b)
        return b
    else:
        print("the largest numnber is:", c)
        return c    
    

find_max(4, 9, 40)

"""
    Task 7:
    Write a function that accepts three numbers as parameters
    and returns the largest number.
    """
pass


# 8
def even_or_odd(n):
    if n % 2 == 1:
        return print("odd")    
    else:
        return print("even")

even_or_odd(10)

"""
    Task 8:
    Write a function that accepts a number and returns
    "Even" if the number is even, and "Odd" if the number is odd.
    """
pass


# 9
def count_vowels(word):
    count = 0
    vowels = ["a", "e", "u", "i", "o"]
    for x in word.lower().split():
        if x in vowels:
            count += 1     
    return count

print(count_vowels("blockfuse"))

"""
    Task 9:
    Write a function that accepts a word as a parameter
    and returns the number of vowels (a, e, i, o, u) in the word.
    Example: count_vowels("apple") → 2
    """
pass


# 10
def multiply_list(numbers):
    number = 1   
    for num in numbers:
        number *= num
    return number


print(multiply_list([2,4,9,5,2,7]))

"""
    Task 10:
    Write a function that accepts a list of numbers as a parameter
    and returns the product of all the numbers in the list.
    Example: multiply_list([1, 2, 3, 4]) → 24
    """
pass


# 11
def reverse_string(text):
    return print(text[::-1])    


reverse_string("block")

"""
    Task 11:
    Write a function that accepts a string as a parameter
    and returns the string reversed.
    Example: reverse_string("hello") → "olleh"
    """
pass


# 12
def is_prime(n):
    if n < 1:
        return False
    elif n % 2 == 0:
        return False    
    else:
        return True

print(is_prime(5))

"""
    Task 12:
    Write a function that accepts a number as a parameter
    and returns True if the number is prime, otherwise False.
    """
pass


# 13

mail = "the first"
def scope_demo():
    mail = "the second"
    return print(mail)


scope_demo()
print(mail)

"""
    Task 13:
    Demonstrate local and global scope.
    Create a global variable, and then inside a function,
    create a local variable with the same name. Print both
    to show how local and global scope works.
    """
pass


# 14
def sum_list(numbers):
     number = 1
     for num in numbers:
         number += num
     return number    

print(sum_list([2,3,4,6,7,]))

"""
    Task 14:
    Write a function that accepts a list of numbers
    and returns the sum of all the elements in the list.
    Do not use Python's built-in sum() function.
    """
pass


# 15
def average_of_list(numbers):
    count_of_num = len(numbers)    
    number = 1
    for num in numbers:
        number += num
        result = number / count_of_num
    return print(result)

average_of_list([3,90,94,23,43,])

"""
    Task 15:
    Write a function that accepts a list of numbers
    and returns the average.
    Formula: average = sum of numbers / count of numbers
    """
pass


# 16
def factorial(n):
    factor = 1    
    for i in range(1, n + 1):
        if n < 0:
            print("must be positive int")
        else:
            factor *= i
    return factor

print(factorial(7))

"""
    Task 16:
    Write a function that accepts a number and returns its factorial
    using a loop (not recursion).
    Example: factorial(5) → 120
    """
pass


# 17
def palindrome_check(word):
    words = word
    return words == words[::-1]

print(palindrome_check("momo"))

"""
    Task 17:
    Write a function that checks if a word is a palindrome.
    A palindrome reads the same forwards and backwards.
    Example: palindrome_check("madam") → True
    """
pass


# 18
def minutes_to_hours(minutes):
    hours = minutes // 60
    some_minutes = minutes % 60
    return hours, some_minutes    


print(minutes_to_hours(250))

"""
    Task 18:
    Write a function that accepts minutes as input
    and converts it into hours and minutes.
    Example: 130 minutes → "2 hour(s) 10 minute(s)"
    """
pass


# 19
def find_min(numbers):
    min_num = numbers[0]    
    for num in numbers[1::]:
        if num < min_num:
            min_num = num
    return min_num

print("smallest number:", find_min([2,9,5,0]))

"""
    Task 19:
    Write a function that accepts a list of numbers
    and returns the smallest number.
    Do not use Python's built-in min() function.
    """
pass


# 20
def simple_interest(principal, rate, time):
    interest = float(principal) * float(rate) * float(time)   
    main_interest = interest / 100
    return main_interest

print("interest:", simple_interest(100, 14, 10))

"""
    Task 20:
    Write a function that calculates simple interest.
    Formula: (principal * rate * time) / 100
    """
pass


# 21
def calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            return ("Cannot divide by zero")
        return num1 / num2
    else:
        return ("unsupported operation") 
   

print(f"calculator: ", calculator(50, 70, "+"))

"""
    Task 21:
    Write a function that works like a simple calculator.
    It should accept two numbers and an operation (+, -, *, /)
    and return the result.
    Example: calculator(4, 2, "+") → 6
    """
pass


# 22
def string_length(text):
    count = 0
    for i in text:
        count += 1
    return count    

print("length:", string_length("blockfuse"))

"""
    Task 22:
    Write a function that accepts a string
    and returns its length without using len().
    """
pass


# 23
def grade_student(score):
    if score >= 70:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    elif score >= 40:
        return "D"
    elif score >= 30:
        return "E"
    else:
        return "F"    

print("student grade:", grade_student(80))

"""
    Task 23:
    Write a function that accepts a score (0–100)
    and returns the grade based on this scale:
    A: 70–100
    B: 60–69
    C: 50–59
    D: 40–49
    E: 30–39
    F: 0–29
    """
pass


# 24
def swap_values(a, b):
    return b, a


print("values:", swap_values(3, 9))

"""
    Task 24:
    Write a function that accepts two values
    and returns them swapped.
    Example: swap_values(3, 7) → (7, 3)
    """
pass


# 25
counter = 0
def scope_counter():
    global counter
    counter += 1
    return counter



print(f"Current count:", scope_counter())    

"""
    Task 25:
    Create a counter function that uses a global variable.
    Each time the function is called, it should increase
    the counter by 1 and print the current count.
    This demonstrates modifying global variables inside functions.
    """
pass


# ================================
# ADDITIONAL 25 FUNCTION TASKS
# ================================

# 26
def bmi(weight, height):
    bmi = weight / (height ** 2)
    return print(f"bmi ={bmi:.2f}")    

bmi(70, 5.11)

"""
    Task 26:
    Write a function that accepts weight (kg) and height (m),
    and returns the Body Mass Index (BMI).
    Formula: BMI = weight / (height^2)
    Round the result to 2 decimal places.
    """
pass


# 27
def discounted_price(price, discount_percent):
    discount_price = discount_percent / 100 * price   
    return print("discount:", price - discount_price)

discounted_price(4000, 13)

"""
    Task 27:
    Write a function that accepts an item's price and discount percentage,
    and returns the final price after discount.
    Example: discounted_price(1000, 20) → 800
    """
pass


# 28
def ticket_price(age):
    if age < 12:
        return 500
    elif age < 18:
        return 700
    elif age < 60:
        return 1000
    else:  # age >= 60
        return 600    

print("ticket price:", ticket_price(30))

"""
    Task 28:
    Write a function that determines ticket price based on age:
    - Age < 12: 500
    - 12 <= Age < 18: 700
    - 18 <= Age < 60: 1000
    - Age >= 60: 600
    Return the ticket price.
    """
pass


# 29
def shopping_total(prices):
    return print(sum(prices))   

shopping_total([4040, 495, 23, 696])

"""
    Task 29:
    Write a function that accepts a list of item prices
    and returns the total cost of all items.
    """
pass


# 30
def to_seconds(hours, minutes, seconds):
    total_seconds = hours * 3600 + minutes * 60 + seconds
    return total_seconds    

print("total seconds:", to_seconds(2, 20, 40))

"""
    Task 30:
    Write a function that accepts hours, minutes, and seconds
    and converts the entire time to total seconds.
    Example: 1h 1m 1s → 3661 seconds
    """
pass


# 31
def find_median(numbers):
    if not numbers:
        return ("Cannot find median of empty list")
    
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
   
    if n % 2 == 1:
        return sorted_numbers[n // 2]
    
    else:
        mid1 = sorted_numbers[n // 2 - 1]
        mid2 = sorted_numbers[n // 2]
        return (mid1 + mid2) / 2    

print("median:", find_median([4, 5, 95, ]))

"""
    Task 31:
    Write a function that accepts a list of numbers
    and returns the median value.
    (Hint: Sort the list first, then handle odd/even length cases.)
    """
pass


# 32
def parking_fee(hours):
    if hours <= 2:
        return 200
    else:
        additional_hours = hours - 2
        return 200 + (additional_hours * 100)    

print("packing fee:", parking_fee(5))

"""
    Task 32:
    Write a function that calculates parking fees:
    - First 2 hours: 200 Naira flat
    - Every additional hour: 100 Naira
    Example: parking_fee(5) → 200 + 3*100 = 500
    """
pass


# 33
def word_count(sentence):
    if not sentence or not sentence.strip():
        return 0
    
    words = sentence.strip().split()
    return len(words)

print("number of words:", word_count("today is another day to day"))

"""
    Task 33:
    Write a function that accepts a sentence
    and returns the number of words in it.
    Example: "I love Python" → 3
    """
pass


# 34
def capitalize_names(names):
    return [name.capitalize() for name in names]    

print(f"names:", capitalize_names(["jon", "wick", "weak", "week"]))

"""
    Task 34:
    Write a function that accepts a list of names in lowercase
    and returns a new list with each name capitalized.
    Example: ["john", "mary"] → ["John", "Mary"]
    """
pass


# 35
def student_pass_fail(score):
    if score >= 50:
        return "Pass"
    else:
        return "Fail"

print("student grade:", student_pass_fail(64))

"""
    Task 35:
    Write a function that accepts a student's score
    and returns "Pass" if score >= 50, otherwise "Fail".
    """
pass


# 36
def calculate_fine(days_late):
    if days_late <= 0:
        return 0
    
    fine = 0
   
    if days_late <= 5:
        fine = days_late * 20
    else:
        fine += 5 * 20 
        
        # Days 6-10 at 50 per day
        if days_late <= 10:
            fine += (days_late - 5) * 50
        else:
            fine += 5 * 50
            
            fine += (days_late - 10) * 100
    
    return fine    

print("fine:", calculate_fine(7))

"""
    Task 36:
    Write a function that calculates library book fine:
    - First 5 days: 20 per day
    - 6–10 days: 50 per day
    - Beyond 10 days: 100 per day
    Example: calculate_fine(7) → 5*20 + 2*50 = 200
    """ 
pass


# 37
def convert_currency(amount, rate):
    return amount * rate   

print("conveted amount:", convert_currency(10000, 2000)) 

"""
    Task 37:
    Write a function that converts money from one currency to another
    using a given conversion rate.
    Example: convert_currency(100, 1500) → 150000
    """
pass


# 38
def gas_station_bill(liters, price_per_liter):
    return liters * price_per_liter
    
print("total gas bill:", gas_station_bill(40, 930)) 

"""
    Task 38:
    Write a function that accepts the number of liters purchased
    and the price per liter, then returns the total cost.
    """
pass


# 39
def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False    

print("is a leap year:", is_leap_year(2026))

"""
    Task 39:
    Write a function that accepts a year and returns True if it is a leap year,
    otherwise False.
    Rule: Year divisible by 4 → leap year, but divisible by 100 → not leap,
    unless divisible by 400.
    """
pass


# 40
def password_strength(password):
    if len(password) < 8:
        return "Weak"
    
    has_digit = any(x.isdigit() for x in password)
    if not has_digit:
        return "Weak"
    
    
    has_uppercase = any(x.isupper() for x in password)
    if not has_uppercase:
        return "Weak"
    
    return "Strong" 

print("password is:", password_strength(3"jjfinG"))

"""
    Task 40:
    Write a function that checks password strength:
    - Length >= 8
    - Contains at least one digit
    - Contains at least one uppercase letter
    Return "Strong" if all conditions are met, otherwise "Weak".
    """
pass


# 41
def task41_shirt_order(quantity, price_per_shirt, discount_threshold=10, discount_rate=0.1):
    """
    Task 41:
    Write a function to calculate the total price of a shirt order.
    - If quantity >= discount_threshold, apply discount_rate.
    Example: shirt_order(12, 2000) → discounted price
    """
    pass


# 42
def task42_find_mode(numbers):
    """
    Task 42:
    Write a function that finds the mode (most frequent number) in a list.
    If there are multiple modes, return any one of them.
    """
    pass


# 43
def task43_student_average(scores):
    """
    Task 43:
    Write a function that accepts a dictionary of subject:score
    and returns the student's average score.
    Example: {"math": 80, "english": 70} → 75.0
    """
    pass


# 44
def task44_calculate_age(current_year, birth_year):
    """
    Task 44:
    Write a function that accepts current year and birth year,
    and returns the age.
    Example: calculate_age(2025, 2000) → 25
    """
    pass


# 45
def task45_salary_after_tax(salary, tax_rate=0.15):
    """
    Task 45:
    Write a function that calculates net salary after deducting tax.
    Example: salary_after_tax(100000) → 85000
    """
    pass


# 46
def task46_water_bill(units):
    """
    Task 46:
    Write a function to calculate water bill based on units:
    - First 30 units → 50 per unit
    - Next 20 units → 75 per unit
    - Beyond 50 units → 100 per unit
    """
    pass


# 47
def task47_find_longest_word(sentence):
    """
    Task 47:
    Write a function that accepts a sentence
    and returns the longest word in it.
    Example: "I love programming" → "programming"
    """
    pass


# 48
def task48_banking_withdraw(balance, withdraw_amount):
    """
    Task 48:
    Write a function to simulate ATM withdrawal.
    - If withdraw_amount <= balance, return new balance
    - Otherwise return "Insufficient funds"
    """
    pass


# 49
def task49_calculate_grade_point(score):
    """
    Task 49:
    Write a function that converts score (0–100) into grade points:
    - 70–100 → 5
    - 60–69 → 4
    - 50–59 → 3
    - 45–49 → 2
    - 40–44 → 1
    - <40 → 0
    """
    pass


# 50
def task50_weather_advice(temperature, raining):
    """
    Task 50:
    Write a function that gives advice based on weather:
    - If raining → "Take an umbrella"
    - Else if temperature > 30 → "Wear light clothes"
    - Else if temperature < 15 → "Wear a jacket"
    - Else → "Weather is fine"
    """
    pass
