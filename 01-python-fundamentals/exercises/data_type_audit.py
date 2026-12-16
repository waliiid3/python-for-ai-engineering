
"""
====================================================
                 DATA TYPE AUDIT
====================================================

Objective:
Understand how Python identifies and handles
different data types.

Questions & Answers:

1. Why is user_id an integer?
   Because it stores a whole number without decimals.

2. Why is username a string?
   Because it stores text characters.

3. What is the difference between int and float?
   int stores whole numbers, while float stores
   numbers with decimal points.

4. Why is is_verified a boolean?
   Because it represents a True or False value.

====================================================
"""


user_id = 1025
username = "walid"
account_balance = 1500.75
is_verified = True
total_api_requests = 250
model_name = "GPT"



print("========== VARIABLE INFORMATION ==========")

print("User ID:", user_id)
print("Username:", username)
print("Account Balance:", account_balance)
print("Verified:", is_verified)
print("Total API Requests:", total_api_requests)
print("Model Name:", model_name)



print("\n========== DATA TYPE AUDIT ==========")

print("user_id:", type(user_id))
print("username:", type(username))
print("account_balance:", type(account_balance))
print("is_verified:", type(is_verified))
print("total_api_requests:", type(total_api_requests))
print("model_name:", type(model_name))


print("\n========== NUMERIC VALUES ==========")

print("User ID:", user_id)
print("Account Balance:", account_balance)
print("Total API Requests:", total_api_requests)



print("\n========== TEXT VALUES ==========")

print("Username:", username)
print("Model Name:", model_name)



print("\n========== FLOAT VS STRING ==========")

numeric_value = 1500.75
text_value = "1500.75"

print("Numeric Value:", numeric_value)
print("Numeric Data Type:", type(numeric_value))

print("Text Value:", text_value)
print("Text Data Type:", type(text_value))

# 1500.75 is a float (numeric value).
# "1500.75" is a string (text value).



