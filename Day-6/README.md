Campus Canteen — Day 6 AI Agent
Overview
This project extends the Day 5 Campus Canteen PDF RAG assistant into a LangGraph workflow with three intent branches: FAQ, order request, and other messages.
Files
- Campus_Canteen_Day6.ipynb — Google Colab notebook.
- tests.csv — sample test messages and expected intents.
- README.md — setup and project notes.
Upload your own Day 5 Campus Canteen knowledge PDF when the notebook asks for it. The PDF is not included in this package.
Run in Google Colab
1. Upload Campus_Canteen_Day6.ipynb to Google Colab.
2. Run cells from top to bottom.
3. Upload your Day 5 canteen knowledge PDF when prompted.
4. Add GROQ_API_KEY in Colab Secrets and enable notebook access, or enter it when prompted.
5. Run the diagram and test cells.
6. The notebook saves streamed test results to day6_test_outputs.txt.
7. The optional chatbot cell can be run separately; type exit to stop.
Workflow
START → classify → (faq | order | other) → END

The classifier uses structured output with Literal intents. LangGraph routes the state to one of three response nodes.
Technologies
- all-MiniLM-L6-v2 sentence embeddings
- FAISS vector search
- PyMuPDF text extraction
- Tesseract OCR fallback for image-based PDF pages
- Groq openai/gpt-oss-20b
- LangChain tools and agents
- LangGraph state, nodes and conditional edges
Demo order logging
The order agent asks for customer name, food item, quantity and preferred pickup time. A complete request can be written to demo_canteen_orders.jsonl in the Colab runtime. This is only a local demonstration: it does not contact the canteen, process payment, or confirm a real order.
Important limitations
- The actual Day 5 knowledge PDF must be supplied separately.
- Menu information and prices are answered only from the uploaded PDF.
- No conversation memory or owner approval is implemented in Day 6.
- Groq API calls and online graph rendering require internet.
- Do not commit API keys or real customer data to GitHub.
