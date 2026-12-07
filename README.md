# Python Week 2: Simple Bill Calculator

An interactive program that asks for the price of one item and how many you want, then works out the total and prints a neat summary.

## How it works

1. `input()` asks for the price and the quantity. It always returns text (a string), so I convert the price with `float()` and the quantity with `int()`.
2. The program calculates `total = price * quantity`.
3. An f-string prints the summary. `:.2f` shows the numbers with two decimal places.

## Example run

```
Enter the price of one item: 50
How many items do you want? 3
3 items at 50.00 each = 150.00
Thank you for shopping with us!
```

## How to run it

1. Install Python 3.
2. Open a terminal in this folder.
3. Run: `python bill_calculator.py` (on some computers: `python3 bill_calculator.py`).

Type numbers only. The program stops with an error if you type letters.
