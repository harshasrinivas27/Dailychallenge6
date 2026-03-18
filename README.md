# Smart Transaction Risk Detector

## Challenge Understanding
This program analyse the transaction amounts of a user and detect risk level. 
Each transaction is checked and classified into normal, large, high risk or invalid category.
After classification, some patterns are checked and final risk is decided.

## Logic Explanation
First input of transaction amounts is taken and converted into list using basic loop logic.
Then each transaction is checked using if-else conditions and stored in a dictionary.
A list comprehension is used to find all high risk transactions separately.

Total transaction value is calculated using loop and number of transactions is found.
Both are stored in a tuple as summary.

Then patterns are detected.
If more than 5 transactions → frequent.
If total spending more than 5000 → large spending.
If 3 or more high risk transactions → suspicious.

Based on this, final risk is decided as Low Risk, Moderate Risk or High Risk.

## Learning Outcome
I learned how to use list, loop, dictionary and list comprehension together.
Also understood how conditional logic can be used to detect patterns.
