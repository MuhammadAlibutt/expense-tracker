
from typing import Optional



def add_expense(expense_sheet_list: list[dict],cat:str, name:str, amount:float, note: Optional[str]) -> bool:

    expense_sheet_list.append({
        "category": cat,
        "name": name,
        "amount": amount,
        "note": note
    })
    return True

def check_ammount_type(ammount: str) -> float | None:
    try:
        value = float(ammount)
    except ValueError:
        print("Please Enter a Valid Ammount")
        return None
    return value if value >=0 else None


def new_expense(expense_sheet_list: list[dict]) -> bool:
    while True:
        print('Please enter the following:')
        expense_category = input("What the Expense Category Please:")
        expense_name = input('Please Enter the name of new expense: ')
        expense_ammout = check_ammount_type(input("How much you want to spent in £: "))
        note = input("Any Note you want to put for this Expense (Optional): ")
        if expense_name != "" and expense_category != "" and expense_ammout is not None:
            add = add_expense(expense_sheet_list = expense_sheet_list, cat = expense_category, name = expense_name, amount = expense_ammout, note = note)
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
                for expense in expense_sheet_list:
                    print(f"Category | Expense Name | Amount (£) | Any Note \n {expense['category']} | {expense['name']} | {expense['amount']:.2f} | {expense['note']} \n ")
        else:
            print("Please Enter a Valid Option")

if __name__ == "__main__":
    main()