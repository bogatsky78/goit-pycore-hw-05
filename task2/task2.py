from typing import Callable

def generator_numbers(text: str):
    for word in text.split():
        if word.isdigit():
            yield int(word)
    
    return None

def sum_profit(text: str, func: Callable) -> int:
    total_profit = 0
    for number in func(text):
        total_profit += number
    return total_profit

if __name__ == "__main__":
    text = input("Enter a string containing numbers to calculate the total profit: ")
    total_profit = sum_profit(text, generator_numbers)
    print(f"The total profit is: {total_profit}")