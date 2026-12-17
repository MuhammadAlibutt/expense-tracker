
from typing import Optional



def add_expense(expense_sheet_list: list[dict],cat:str, name:str, amount:float, note: Optional[str]) -> bool:

    expense_sheet_list.append({
        "category": cat,
        "name": name,
        "amount": amount,
        "note": note
    })
    return True

def check_amount_type(amount: str) -> float | None:
    try:
        value = float(amount)
    except ValueError:
        print("Please Enter a Valid Amount")
        return None
    return value if value > 0 else None


def new_expense(expense_sheet_list: list[dict]) -> bool:
    while True:
        print('Please enter the following:')
        expense_category = input("What the Expense Category Please:").strip()
        expense_name = input('Please Enter the name of new expense: ').strip()
        expense_amount = check_amount_type(input("How much you want to spent in £: "))

        while  not expense_amount:
            expense_amount = check_amount_type(input("How much you want to spent in £: "))

        note = input("Any Note you want to put for this Expense (Optional): ").strip()

        if expense_name and expense_category and expense_amount is not None:
            add = add_expense(expense_sheet_list = expense_sheet_list, cat = expense_category, name = expense_name, amount = expense_amount, note = note)
            if add:
                return True
        else:
            print("\nPlease Fill all the Value\n")
            continue

def main():
    expense_sheet_list:list[dict] = []
    print(" WELCOME TO \n EXPENSE SHEET TRACKER \n Please chosse a option:")
    while True:
        user_input = int(input( "\n -> 1. Add New Expense \n -> 2. Show Saved Expense \n -> 3. Exit \n Your Choice:"))
        if user_input == 3:
            break
        elif user_input == 1:
            if new_expense(expense_sheet_list):
                print("Expense Added Successfully")
        elif user_input == 2:
            if expense_sheet_list == []:
                print("No Expense Found")
            else:
                print (f"Category | Expense Name | Amount (£) | Any Note \n")
                for expense in expense_sheet_list:
                    print(f"{expense['category']:>8} | {expense['name']:<12} | {expense['amount']:.2f}{' £':<5} | {expense['note'] or '-'} \n ")
        else:
            print("Please Enter a Valid Option")

if __name__ == "__main__":
    main()