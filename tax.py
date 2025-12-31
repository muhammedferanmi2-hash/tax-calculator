#!/usr/bin/env python3
"""
Federal Income Tax Calculator for 2009
- Filing status: 0 Single, 1 Married Jointly/Widow(er), 2 Married Separately, 3 Head of Household
- Progressive tax calculation with input validation and error handling
"""

import sys

# 2009 tax brackets: each status has a list of (upper_limit, rate)
BRACKETS = {
    0: [  # Single
        (8350, 0.10), (33950, 0.15), (82250, 0.25),
        (171550, 0.28), (372950, 0.33), (float('inf'), 0.35)
    ],
    1: [  # Married Filing Jointly or Qualifying Widow(er)
        (16700, 0.10), (67900, 0.15), (137050, 0.25),
        (208850, 0.28), (372950, 0.33), (float('inf'), 0.35)
    ],
    2: [  # Married Filing Separately
        (8350, 0.10), (33950, 0.15), (68525, 0.25),
        (104425, 0.28), (186475, 0.33), (float('inf'), 0.35)
    ],
    3: [  # Head of Household
        (11950, 0.10), (45500, 0.15), (117450, 0.25),
        (190200, 0.28), (372950, 0.33), (float('inf'), 0.35)
    ],
}

STATUS_LABELS = {
    0: "Single",
    1: "Married Filing Jointly or Qualifying Widow(er)",
    2: "Married Filing Separately",
    3: "Head of Household",
}

def compute_tax(status: int, income: float) -> float:
    """Compute progressive tax for given status and taxable income."""
    if status not in BRACKETS:
        raise ValueError("Invalid filing status.")
    if income < 0:
        raise ValueError("Taxable income cannot be negative.")

    tax = 0.0
    prev_limit = 0.0
    for limit, rate in BRACKETS[status]:
        if income > limit:
            tax += (limit - prev_limit) * rate
            prev_limit = limit
        else:
            tax += (income - prev_limit) * rate
            break
    return tax

def prompt_status() -> int:
    """Prompt user for a valid filing status."""
    while True:
        print("Enter filing status:")
        print("0: Single")
        print("1: Married Filing Jointly or Qualifying Widow(er)")
        print("2: Married Filing Separately")
        print("3: Head of Household")
        raw = input("Status (0-3): ").strip()
        try:
            status = int(raw)
            if status in BRACKETS:
                return status
            else:
                print("Error: Status must be 0, 1, 2, or 3.\n")
        except ValueError:
            print("Error: Please enter a whole number (0-3).\n")

def prompt_income() -> float:
    """Prompt user for a valid taxable income."""
    while True:
        raw = input("Enter taxable income (e.g., 10000): ").strip().replace(",", "")
        try:
            income = float(raw)
            if income < 0:
                print("Error: Income cannot be negative.\n")
                continue
            return income
        except ValueError:
            print("Error: Please enter a valid number.\n")

def main():
    try:
        status = prompt_status()
        income = prompt_income()
        tax = compute_tax(status, income)
        print("\n--- Result ---")
        print(f"Filing status: {STATUS_LABELS[status]}")
        print(f"Taxable income: ${income:,.2f}")
        print(f"Federal income tax (2009): ${tax:,.2f}")
    except KeyboardInterrupt:
        print("\nCancelled by user.")
        sys.exit(1)
    except Exception as e:
        # Catch-all to prevent unhandled crashes; prints a helpful message.
        print(f"\nUnexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
