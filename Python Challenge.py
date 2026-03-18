# take input
data = input("Enter transaction amounts separated by space: ")

# convert string to list safely
transactions = []
num = ""

for ch in data:
    if ch != " ":
        num = num + ch
    else:
        if num != "":
            transactions.append(int(num))
        num = ""

if num != "":
    transactions.append(int(num))

# dictionary for classification
categories = {
    "normal": [],
    "large": [],
    "high_risk": [],
    "invalid": []
}

# classification using loop
for t in transactions:
    if t <= 0:
        categories["invalid"].append(t)
    elif t <= 500:
        categories["normal"].append(t)
    elif t <= 2000:
        categories["large"].append(t)
    else:
        categories["high_risk"].append(t)

# list comprehension (mandatory)
high_risk_list = [x for x in transactions if x > 2000]

# manual total calculation
total = 0
for t in transactions:
    total = total + t

count = len(transactions)

# tuple summary
summary = (total, count)

# pattern detection
frequent = False
if count > 5:
    frequent = True

large_spending = False
if total > 5000:
    large_spending = True

suspicious = False
if len(high_risk_list) >= 3:
    suspicious = True

# final risk classification
if suspicious:
    risk = "High Risk"
elif large_spending or frequent:
    risk = "Moderate Risk"
else:
    risk = "Low Risk"

# required outputs
print("Categorized Transactions:", categories)
print("Total Transaction Value:", summary[0])
print("Number of Transactions:", summary[1])
print("Risk Classification:", risk)