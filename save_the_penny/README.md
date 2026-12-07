# Save the Penny – Personal Expense Tracker

A simple Python college mini project that tracks monthly expenses and lets a virtual pet, **Piggy**, react to the amount spent.

## Features

- Records an amount, category, note, and the automatic current date.
- Loads previous data from `expenses.csv` and saves it with Pandas.
- Uses the categories: Food, Travel, Study, Fun, and Other.
- Shows an expense table, total spent, balance, and budget percentage.
- Changes Piggy's mood based on the monthly budget.
- Awards First Step, Record Keeper, and Smart Saver badges.
- Creates a Matplotlib pie chart of expenses by category.
- Handles invalid amounts, invalid categories, and a missing CSV file safely.

## Project files

```
save_the_penny/
├── main.py              # Menu and user interface
├── expense_tracker.py   # ExpenseTracker class, CSV, reports, chart
├── utils.py             # Categories and reusable helper functions
├── expenses.csv         # Sample saved expenses
├── requirements.txt     # Required libraries
├── README.md            # This guide
└── screenshots/         # Example output images
```

The `screenshots` folder contains `menu.png`, `expense_summary.png`,
`piggy_mood.png`, `badges.png`, and `pie_chart.png`.

## Setup and run

1. Open a terminal inside this folder.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the program:

   ```bash
   python main.py
   ```

4. Enter a budget greater than zero and choose a menu option.

## Testing checklist

- Add a valid expense, then choose **2** to see it and **7** to save it.
- Try amount `0`, `-5`, or text to confirm validation.
- Try category `Shopping` to confirm category validation.
- Temporarily rename `expenses.csv` and start the program to test missing-file handling.
- Use a small budget so total spending exceeds 100% and check Piggy's Broke mood.
- With 10 expenses and a budget of Rs. 1000, open **My Badges** to see all badges.
- Select **Pie Chart** to generate the category chart.
- Exit and restart to confirm the saved expenses load again.

## Piggy mood rules

| Budget used | Mood | Message |
|---|---|---|
| Below 50% | Happy | Great going! |
| 50% to below 80% | Okay | Keep an eye on it. |
| 80% to 100% | Worried | Slow down! |
| Above 100% | Broke | Piggy is empty! |
