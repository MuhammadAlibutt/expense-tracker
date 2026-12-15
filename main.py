

def is_even(numbers: list[int]) -> list:

    return [x for x in numbers if x % 2 == 0]






def main() -> None:

    number_list = [int(x) for x in input("Please enter number separated by space:").split()]
    print(f"The even number are :{is_even(numbers=number_list)}")
    





if __name__ == "__main__":
    main()