# Part 1 — 
#  Fundamentals: Covers outputting text using print(), case sensitivity, storing data in variables,
#  primitive data types (str, int, float, bool) checked via type(), taking user input with input(),
#  string concatenation, and adding single-line comments using 

# print('Hello SaM^');
# print('Age: 30');
# print('Height: 5.5');

# name = input('Enter your super hero name: ');
# print('Superhero name is: ', name);

# =================================================

# Part 2 — Type Conversion & Strings Operations: Explains implicit type conversion versus 
# explicit type casting (int(), float(), str(), bool()), 
# followed by string immutability and essential string operations (.upper(), .lower(), .find(), .replace(), and checking substring presence with the in keyword) 

# num1 = float(input('Enter1: '));
# num2 = float(input('Enter2: '));
# num3 = float(input('Enter3: '));
# total = num1+num2+num3;
# print('total bill amount', total);
# print('avd bill amount', total/3);


# name = input('Enter name: ');
# intial = name[0];
# isSuperhero = 'S' in intial; 
# isHero = 's' in intial;
# if isSuperhero or isHero:
#     print("True");
# else:
#     print("False");

# =================================================

# Part 3 — Operators & Conditionals statements: Covers arithmetic operators (+, -, *, /, floor division //, modulo %, exponentiation **), 
# shorthand assignment operators (+=, -=), operator precedence, comparison operators (>, <, >=, <=, ==, !=),
# logical operators (or, and, not), and decision-making using if, elif, and else blocks with proper indentation

# arithmetic operators
# print (5 + 3)
# print (5 - 3)
# print (5 * 3)
# print (5 / 3)
# print (5 // 3)
# print (5 % 3) # modulo → remainder 
# print (5 ** 3)

# Precedence Order
# The precedence order is described in the table below, starting with the highest precedence at the top:

# Operator	Description	
# ()	        Parentheses	
# **	        Exponentiation	
# +x  -x  ~x	Unary plus, unary minus, and bitwise NOT	
# *  /  //  %	Multiplication, division, floor division, and modulus	
# +  -	    Addition and subtraction	
# <<  >>	    Bitwise left and right shifts	
# &	        Bitwise AND	
# ^	        Bitwise XOR	
# |	        Bitwise OR	
# ==  !=  >  >=  <  <=  is  is not  in  not in 	Comparisons, identity, and membership operators	
# not	        Logical NOT	
# and	        AND	
# or	        OR

# Comparision operators
# >, <, >=, <=, ==, !=
# print(3 > 2) # True
# print(3 > 2) # True

# Logical operators
# or, and, not

# stt1 = 3 > 5
# stt2 = 3 > 12
# print ( (3 < 5) or (3 > 12))
# print ( (3 > 5) and (3 > 12))
# print (not 3 > 4)

# Conditional statements
# age = 17
# if age >= 18:
#     print('adult')
#     print('can drive')
# elif age < 18 and age > 16:
#     print('kiddo') 
# else:
#     print('kid')

# Calculator
# num1 = float(input("Enter first no: "))
# num2 = float(input("Enter second no: "))
# operator = (input("Enter operator (ex. +, -, *, %, **, /): "))

# if operator == '+':
#     print(num1 + num2);
# elif operator == '-':
#     print(num1 - num2);
# elif operator == '*':
#     print(num1 * num2);
# elif operator == '%':
#     print(num1 % num2);
# elif operator == '**':
#     print(num1 ** num2);
# elif operator == '/':
#     print(num1 / num2);
# else:
#     print('Invalid operator')

# =================================================

# Part 4 — Loops & Control Flow: Introduces the range(start, stop, step) function,
# while loops (including avoiding infinite loops and printing star patterns), 
# for loops for iterating over sequences, and loop control keywords (break to exit early, continue to skip iterations) 

# nums = range(5)
# print(nums) # range(0, 5)

# # 1 to 5
# range(1, 6)
# # range(start=0, stop, step=1)

# # while loop, counter: 1, 2
# i = 1
# while i <= 5:
#     print("*" * i)
#     i +=1;

# # for loop
# for i in nums:
#     if i == 2:
#         break;
#     print(i)

# =================================================

# Part 5 — Non-Primitive Data Structures: Explores four core Python collections:

# Lists ([]): Ordered, mutable collections supporting indexing, negative indexing, slicing, .append(), .insert(), and .clear().

# marks = [1, 2, 4, 'A']
# print(marks, len(marks))


# print(marks[1]) # index

# # slicing a list - list[str:end]
# print(marks[1:2]) # [2]
# print(marks[:2]) # [1, 2]

# for score in marks: # loop in list
#     print(score)

# marks.append(30) # [1, 2, 4, 'A', 30]
# marks.insert(0, 6) # [6, 1, 2, 4, 'A', 30]
# print(marks)
# print(3 in marks) # check if 3 exists in marks True/False
# marks.clear() # clear the list


# Tuples (()) Immutable: Ordered, immutable sequences supporting .count() and .index().

# score = (1, 2, 3, 4, 5) # we can also skip parenthesis
# print(score, type(score), score[2])
# print(score.count(2)) # return no to times 2 present
# print(score.index(3)) # return index

# # Sets ({}): Unordered collections that automatically store only unique items.

# marks = {98, 97, 95, 96, 95, 96}
# print(len (marks), marks) # 4, {96, 97, 98, 95} it will not store duplicate items
# for score in marks:
#     print (score)

# # Dictionaries ({key: value}): Mutable collections of unique key-value pairs accessed and modified by keys, keys are unique.

# marks = {"Math": 99, "Physics": 97, "Chemistry": 99}
# print (marks, type(marks)) # {'Math': 99, 'Physics': 97, 'Chemistry': 99} <class 'dict'>
# marks ["English"] = 95
# print (marks["English"]) # 95

# for key in marks:
#     print (key, marks[key])
# Math 99
# Physics 97
# Chemistry 99
# English 95

# Tumples are faster than list as they are treated as ready only because they are Immutable datatypes and have simpler and faster in memory operations

# Test
# Given a list of roll numbers: [101, 105, 102, 101, 108, 105, 110]. Print all unique roll nums in the list.
# roll = [101, 105, 102, 101, 108, 105, 110]
# unique_roll = []
# for no in roll:
#     if no in unique_roll:
#         continue;
#     else:
#         unique_roll.append(no);
# print (unique_roll)



# Given Employee records in the form of a list of tuples where each tuple contains:
# (Employee ID, Employee Name, Salary)
# Example - [
# (101, "Alice", 50000), (102, "Bob", 65000),
# (103, "Charlie", 45000)
# ]
# Ask user to enter Employee ID & search it inside records.

# emp_data = [
#     (101, "Alice", 50000),
#     (102, "Bob", 65000),
#     (103, "Charlie", 45000)
# ]

# searchNo = int(input("Enter emp Id :"))
# for emp in emp_data:
#     if emp[0] == searchNo:
#         print('Emp Id: ', emp[0], 'Name: ', emp[1], 'Salary: ', emp[2])

# =================================================

# Part 6 — Functions & Modules: Teaches how to avoid code repetition by creating user-defined functions with def, parameters, arguments,
#  and return statements.

# def sum(a, b): # user defined functions
#     print(a + b)

# sum(3,4)

# # Function Define
# def calc_gst(price): # parameters
#     new_price = price + price * 0.18
#     return new_price
# # Function Call
# print(calc_gst(100)) # 118

# #  Also covers built-in functions (len(), min(), max()) and importing external modules like math and random 

# print(max([3,6,8,1])) # predefined function 

# # Modules are pre-built collections of functions that can be imported into a script.
# import math

# print(math.sqrt(16))  # 4.0

# lucky number game

# import random

# def play_game():
#     lucky_no = random.randint(1, 50);
#     print(lucky_no);
#     while True:
#         user_no = int(input('Enter your number: '))

#         if lucky_no == user_no:
#             print('You won, you guessed it right!')
#             break;
#         elif user_no > lucky_no :
#             print('Your number is large')
#         else:
#             print('Your number is small')

# play_game();


# from pydantic import BaseModel from google.genai import types
# # This class IS the shape we want back. Note the types: str, int, list of str.
# class Recipe (BaseModel):
#     title: str
#     ingredients: list[str]
#     calories: int
#     prep_time_minutes: int

#     response = client.models.generate_content (
#         model="gemini-2.5-flash"
#         contents="Give me a simple Indian dal recipe.", config=types.GenerateContentConfig(
#         response_mime_type="application/json", # "reply in JSON" response_schema=Recipe,
#         #"...in exactly THIS shape"
#     )
# )


# File handling

# with open ("joke. text", "W") as f:
#     f.write("My memory is so bad. \n")
#     f.write("How bad is it?\n")
#     f.write("How bad is what? \n")

# with open ("joke. text", "'") as f:
# content = f.read()
# print (content)
# # My memory is so bad.
# # How bad is it?
# # How bad is what?

# # read the document
# with open("meeting.txt", "r", encoding="utf-8") as f:
# document = f.read()
# print (document)

# Enforce validations and structured response using pydantic
# backend created using fastAPI
# What Gemini must give back, and what we SEND to the user (the response)
# class Sentiment(BaseModel):
#     label: str  # "positive", "negative", or "neutral"
#     score: int  # 1 (very bad) to 5 (very good)


# @app.post("/sentiment")
# def analyze_sentiment(review: Review):
#     response = client.models.generate_content(
#         model="gemini-3.5-flash",
#         contents=(
#             "Find the sentiment of this customer review. "
#             "Label must be 'positive', 'negative', or 'neutral'. "
#             "Score must be a number from 1 (very bad) to 5 (very good). "
#             f"Review: {review.text}"
#         ),
#         config=types.GenerateContentConfig(
#             response_mime_type="application/json",
#             response_schema=Sentiment,
#         ),
#     )
#     return response.parsed


# DB

import sqlite3;
conn = sqlite3.connect('shop.db')

cursor = conn.cursor()
print('DB is ready!')

cursor.execute('''
CREATE TABLE IF NOT EXISTS reviews ( id INTEGER PRIMARY KEY, text TEXT, label TEXT, score INTEGER
)''')
more_reviews = [
("Delivery was very late and food was cold.", "negative", 1),
("Good taste, fair price.", "positive", 4), 
("It was okay, nothing special.", "neutral", 3),
 ("App kept crashing during payment.", "negative", 2)
 ]
cursor. executemany (
"INSERT INTO reviews (text, label, score) VALUES (?, ?, ?)", more_reviews
)
conn.commit()

results = cursor.execute('SELECT * from reviews');

for row in results:
    print(row)
    
conn.close()