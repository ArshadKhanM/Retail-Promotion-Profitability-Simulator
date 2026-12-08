# Retail Promotion Profitability Simulator

A beginner-friendly web application that estimates whether a retail discount may increase or reduce a shop's profit.

The user enters a product's regular price, unit cost, normal sales quantity, promotion expense, and discount percentage. The application estimates the promotional selling price, sales increase, expected units sold, revenue change, profit or loss, return on investment (ROI), and break-even sales increase. It also displays a graph comparing estimated profit at different discount percentages.

> **Important:** This is an educational simulation, not a guarantee of actual sales or profit. The estimated sales increase is based on a simple fixed assumption described below. Real customer demand may be different.

## Features

- Simple form with five inputs.
- Calculates the discounted selling price.
- Estimates sales increase and promotional units.
- Compares normal profit with promotional profit.
- Displays extra profit or loss, revenue change, ROI, and break-even sales increase.
- Draws a graph of estimated profit for discounts from 1% to 40%.
- Highlights the discount with the highest estimated profit in that range.
- Validates inputs and displays an error when an entered value is invalid.
- Includes a small command-line version and automated tests.

## How the estimate works

To keep this beginner version easy to understand, it uses one fixed assumption:

**Every 1% discount is assumed to increase sales by 4%.**

For example, a 15% discount is estimated to increase sales by 60% (15 × 4). This is a demonstration assumption; it is not learned from customer data or historical sales.

### Example input

| Input | Example value |
|---|---:|
| Regular price | ₹200 |
| Product cost per unit | ₹100 |
| Normal sales | 1,000 units |
| Promotion expense | ₹3,000 |
| Discount | 15% |

### Example calculation

1. **Discounted price** = ₹200 − (₹200 × 15 ÷ 100) = **₹170**.
2. **Estimated sales increase** = 15 × 4 = **60%**.
3. **Estimated promotional units** = 1,000 × (1 + 0.60) = **1,600 units**.
4. **Normal profit** = (₹200 − ₹100) × 1,000 = **₹100,000**.
5. **Promotional profit** = (₹170 − ₹100) × 1,600 = **₹112,000**.
6. **Extra profit** = ₹112,000 − ₹100,000 − ₹3,000 = **₹9,000**.

With these example inputs, the application estimates an extra profit of **₹9,000** compared with making no promotion.

### Other results

- **Revenue change:** Promotional revenue minus normal revenue.
- **ROI:** Extra profit divided by the application's estimated promotion investment, multiplied by 100. The promotion investment includes the discount amount across estimated promotional units plus the fixed promotion expense.
- **Break-even sales increase:** The estimated minimum sales increase needed for promotional profit to cover normal profit and the fixed promotion expense. If the promotional price is not above unit cost, the application reports that break-even is not possible under this model.
- **Best estimated discount:** The application tests whole-number discounts from 1% through 40% and highlights the one with the highest estimated extra profit. This is only the best result within that tested range and model.

## Project structure

```text
retail_promotion_simulator/
├── app/
│   ├── __init__.py
│   ├── simulator.py           # Input checks and all profit calculations
│   ├── main.py                # FastAPI web server and API endpoints
│   └── static/
│       └── index.html         # Page layout, styling, browser logic and graph
├── tests/
│   ├── __init__.py
│   └── test_simulator.py      # Automated tests for the calculations
├── cli.py                     # Optional command-line calculator
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
└── .gitignore                 # Files Git should ignore
```

## Requirements

- Python 3.9 or newer
- pip (Python package installer)
- A modern web browser

## How to install and run

### 1. Download the project

Download the ZIP from GitHub and extract it, or clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

If you downloaded the ZIP, extract it and open the `retail_promotion_simulator` folder in VS Code or a terminal.

### 2. Open a terminal in the project folder

Make sure the terminal's current folder is the one containing `requirements.txt` and `cli.py`.

### 3. (Recommended) Create a virtual environment

**Windows:**

```powershell
py -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start the web application

```bash
uvicorn app.main:app --reload
```

When the server starts, open this address in your browser:

**http://127.0.0.1:8000**

Keep the terminal running while you use the website. To stop the server, press `Ctrl + C` in the terminal.

## How to use the website

1. Enter the product's **regular price**.
2. Enter the **product cost** for one unit.
3. Enter the **normal sales** quantity (units sold without a promotion).
4. Enter the **promotion cost** (for example, advertising or campaign expenses). Enter `0` if there is no fixed promotion expense.
5. Enter the **discount percentage** as a number, such as `15` for 15%.
6. The results and graph update automatically when the inputs change.
7. Read the profit/loss result, then compare the selected discount with the best estimated discount shown by the graph.

Use non-negative values for product cost and promotion cost. Regular price and normal sales must be greater than zero. Discount must be at least 0 and less than 100.

## Optional: Run from the command line

From the project folder, run this example:

```bash
python cli.py --price 200 --cost 100 --units 1000 --discount 15 --fixed 3000
```

The command prints the discounted price, estimated units, sales increase, extra profit or loss, result, and best estimated discount.

## Run automated tests

From the project folder, run:

```bash
python -m unittest discover -s tests -v
```

The tests check the example calculations, a loss-making discount, best-discount selection, and invalid input handling.

## How the application is organised

- **`index.html` (frontend):** Displays the form, sends input values to the backend, and displays the returned results and graph.
- **`main.py` (backend):** Uses FastAPI to serve the webpage and receive calculation requests.
- **`simulator.py` (calculation logic):** Validates input and calculates the estimated sales, profit, ROI, break-even result, and best discount.
- **`test_simulator.py` (testing):** Checks that important calculations behave as expected.

### API endpoints

The frontend communicates with these backend endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Opens the web application. |
| `POST` | `/api/simulate` | Calculates the result for the selected discount. |
| `POST` | `/api/sweep` | Calculates estimated profit for discounts from 1% to 40%. |

## Limitations

- The 4%-per-1%-discount sales assumption is simplified and may not reflect real customer behaviour.
- The application does not use machine learning, historical sales data, or live retail data.
- Results depend on the values entered by the user.
- The graph only checks whole-number discounts from 1% to 40%.
- This tool is intended for learning and demonstration, not as a substitute for a retailer's actual financial analysis.

## License

No license has been specified for this project. Add a license file if you want others to reuse, modify, or distribute the code under stated terms.
