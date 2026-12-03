# Campus Canteen Order Agent

This project adapts the supplied bakery-order LangGraph example to a campus canteen.

## Folder structure

```text
Campus_Canteen_Project/
├── Data/
│   ├── Data/
│   │   └── tests.csv
│   └── orders.csv
├── __pycache__/          # Python creates cache files when modules are run
├── app.py
├── graph.py
├── requirements.txt
├── tools.py
└── README.md
```

## Setup

1. Install Python 3.10 or newer.
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file in the project root with `GROQ_API_KEY=your_groq_api_key`.
4. Run `python app.py`.
5. Enter an order containing the customer's name, menu item, quantity, pickup date and pickup time.
6. The graph pauses and asks the owner to approve (`yes`) or decline (`no`).

## Demo menu

The prices in `tools.py` are sample values in INR. Change them to match your real campus canteen menu before using the demo.

| Item | Demo price |
|---|---:|
| Veg meal | Rs. 80 |
| Masala dosa | Rs. 40 |
| Idli | Rs. 30 |
| Samosa | Rs. 20 |
| Tea | Rs. 10 |
| Coffee | Rs. 15 |

The order is written to `Data/orders.csv` only after owner approval.

## Important notes

- This is a student demonstration, not a production ordering system.
- `InMemorySaver` stores graph checkpoints only in memory; restarting the app clears paused conversations.
- The owner approval happens in the terminal.
- Do not commit `.env`, API keys, or real customer information to GitHub.
- The `__pycache__` folder is included as an empty folder placeholder. Python will generate `.pyc` files there when the project runs.
