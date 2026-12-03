Campus Canteen — Day 4 AI Agent
An educational customer-support agent for a fictional campus canteen. It demonstrates LangChain tools, Pydantic validation, structured extraction, conversation memory, execution traces, and Google Sheets logging.
Features
- Sample menu and exact price calculations.
- Opening-hours tool that refers unknown timings to the canteen admin.
- Pydantic validation for one-item demo order requests.
- Google Sheets logging for requests pending admin review.
- Conversation memory and error handling.
- Execution trace with model-message and tool-call counts.
- Five structured-output extraction examples (no sheet writes).
- Test cases exported to tests.csv.
- Vague vs descriptive tool-name experiment.
Files
- Campus_Canteen_Day4.ipynb — Google Colab notebook.
- tests.csv — planned test cases; actual results are generated when the test cell runs.
- README.md — project guide.
Run in Google Colab
1. Open https://colab.research.google.com/.
2. Upload Campus_Canteen_Day4.ipynb.
3. Run the setup cell and enter your private Groq API key in the masked prompt.
4. Approve Google authentication when prompted.
5. Open the printed demo Google Sheet link.
6. Run the remaining cells in order.
7. The test cell may save one fictional demo request. Avoid rerunning it unless you want another demo row.
8. Download the generated tests.csv after reviewing the responses.
Sample menu
Item	Sample price
Idli	₹30
Dosa	₹40
Veg Sandwich	₹50
Fried Rice	₹80
Veg Meals	₹100
Lemon Juice	₹25
Coffee	₹20


These are fictional sample values, not verified prices from a real canteen.
Architecture
Student → LangChain agent (Groq openai/gpt-oss-20b) → get_price / is_open / log_order → Pydantic validation → Google Sheets → response.
Day 4 assignment coverage
Price and timing tools, structured extraction of five messages, validated sheet logging, invalid-input tests, conversation memory, execution trace, and the vague-tool-name experiment.
Demo limitations and safety
- Use fictional names and a demo spreadsheet.
- Actual canteen opening hours, stock, and availability are not supplied.
- Requests are pending admin review, not confirmed food orders or payments.
- Each saved request covers one menu item.
- Never commit API keys, tokens, or private notebook outputs to GitHub.
- Live Groq and Google Sheets calls require your own accounts and have not been executed during file creation.
GitHub
Create a Day-4 folder in your training repository and upload these three files. In Colab, use File → Save a copy in GitHub and select the option to include a Colaboratory link. Avoid adding a duplicate manual badge.
