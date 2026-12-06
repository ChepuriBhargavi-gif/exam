# 1. Write a function that returns a dictionary mapping each skill to the list of students
# who have it. Ignore differences in case and extra spaces.

students = [
{"name": "Anil",   "skills": "python, sql, git",  "score": 78},
{"name": "Bhavya", "skills": "Python,Django",  "score": 91},
{"name": "Charan", "skills": "html, css, python", "score": 55},
{"name": "Divya",  "skills": "SQL, pandas",       
"score": 84},
]


# def mapping(student_list):
#     skill_map = {}

#     for student in student_list:
#         name = student["name"]
#         # Split by comma and clean each skill
#         raw_skills = student["skills"].split(",")

#         for skill in raw_skills:
#             clean_skill = skill.strip().lower()
#             if clean_skill not in skill_map:
#                 skill_map[clean_skill] = []
#             skill_map[clean_skill].append(name)

#     return skill_map


# print(mapping(students))


# 2. Using a list comprehension, get the names of students who scored 75 or more. (6)

# students_score_greater_than_75 = [s["name"] for s in students if s["score"] >= 75]
# print(students_score_greater_than_75)



# 3. Using 
# sorted() with a 
# lambda , print the students ranked from highest to lowest
# score. (6)



# ranked_students = sorted(students, key=lambda s: s["score"], reverse=True)

# for rank, student in enumerate(ranked_students, start=1):
#     print(f"{rank}. {student['name']} - {student['score']}")

# Q2. OOP, exceptions and file handling (20 marks)

# class InsufficientBalanceError(Exception):
#     """Raised when withdrawal violates available or minimum balance rules."""

#     pass


# # 1. Base BankAccount Class
# class BankAccount:

#     def __init__(self, initial_balance=0):
#         if initial_balance < 0:
#             raise ValueError("Initial balance cannot be negative.")
#         self.__balance = initial_balance  # Private attribute
#         if initial_balance > 0:
#             self._log_transaction("INITIAL DEPOSIT", initial_balance)

#     def get_balance(self):
#         return self.__balance

#     def _set_balance(self, new_balance):
#         self.__balance = new_balance

#     # 4. Append successful transactions to file
#     def _log_transaction(self, txn_type, amount):
#         with open("transactions.txt", "a", encoding="utf-8") as file:
#             file.write(
#                 f"{txn_type}: ₹{amount:,.2f} | New Balance:"
#                 f" ₹{self.__balance:,.2f}\n"
#             )

#     def deposit(self, amount):
#         if amount <= 0:
#             raise ValueError("Deposit amount must be greater than zero.")
#         self.__balance += amount
#         self._log_transaction("DEPOSIT", amount)
#         print(
#             f"Deposited ₹{amount:,.2f}. Current balance:"
#             f" ₹{self.__balance:,.2f}"
#         )

#     def withdraw(self, amount):
#         if amount <= 0:
#             raise ValueError("Withdrawal amount must be greater than zero.")
#         if amount > self.__balance:
#             raise InsufficientBalanceError(
#                 f"Insufficient funds. Available balance is ₹{self.__balance:,.2f}."
#             )
#         self.__balance -= amount
#         self._log_transaction("WITHDRAW", amount)
#         print(
#             f"Withdrew ₹{amount:,.2f}. Current balance: ₹{self.__balance:,.2f}"
#         )


# # 3. SavingsAccount Subclass (Minimum balance of ₹1,000)
# class SavingsAccount(BankAccount):
#     MIN_BALANCE = 1000

#     def __init__(self, initial_balance=1000):
#         if initial_balance < self.MIN_BALANCE:
#             raise ValueError(
#                 f"Opening balance must be at least ₹{self.MIN_BALANCE:,.2f}."
#             )
#         super().__init__(initial_balance)

#     def withdraw(self, amount):
#         if amount <= 0:
#             raise ValueError("Withdrawal amount must be greater than zero.")
#         if (self.get_balance() - amount) < self.MIN_BALANCE:
#             raise InsufficientBalanceError(
#                 f"Withdrawal denied: Minimum balance of ₹{self.MIN_BALANCE:,.2f} "
#                 f"must be maintained. Available to withdraw: ₹{self.get_balance() - self.MIN_BALANCE:,.2f}."
#             )
#         # Call parent withdraw() to update private balance and log transaction
#         super().withdraw(amount)


# # --- Test Case Execution ---
# if __name__ == "__main__":
#     # Clear old log file for a clean test run
#     open("transactions.txt", "w").close()

#     print("Opening Savings Account with ₹5,000...")
#     account = SavingsAccount(5000)

#     # Test 1: Deposit -100 (Must fail)
#     try:
#         account.deposit(-100)
#     except ValueError as e:
#         print(f"Error: {e}")

#     # Test 2: Withdraw 4,500 (Must fail because 5000 - 4500 = 500 < 1000)
#     try:
#         account.withdraw(4500)
#     except InsufficientBalanceError as e:
#         print(f"Error: {e}")

#     # Test 3: Withdraw 2,000 (Must succeed -> 5000 - 2000 = 3000)
#     try:
#         account.withdraw(2000)
#     except (ValueError, InsufficientBalanceError) as e:
#         print(f"Error: {e}")

#     print(f"\nFinal Balance: ₹{account.get_balance():,.2f}")





