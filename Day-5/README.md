Day 5 — Campus Canteen RAG Assistant
Overview
This project builds a read-only Retrieval-Augmented Generation (RAG) assistant for a sample campus canteen. It answers questions using information retrieved from a PDF knowledge document.
Files
- Campus_Canteen_Day5.ipynb — Google Colab notebook.
- Campus_Canteen_Knowledge.pdf — sample canteen knowledge base to upload in the notebook.
- tests.csv — suggested questions and expected evidence for manual testing.
Sample menu (illustrative only)
Menu item	Sample price
Idli	₹30
Dosa	₹40
Veg Sandwich	₹50
Fried Rice	₹80
Veg Meals	₹100
Lemon Juice	₹25
Coffee	₹20


These are demonstration values, not verified canteen prices.
Technologies
- PyMuPDF for PDF text extraction
- Tesseract OCR fallback for scanned pages
- Sentence Transformers (all-MiniLM-L6-v2) for embeddings
- FAISS for vector similarity search
- Groq API for answer generation
- Google Colab for execution
How to run
1. Open Campus_Canteen_Day5.ipynb in Google Colab.
2. Run each cell from top to bottom.
3. When prompted, upload Campus_Canteen_Knowledge.pdf.
4. Enter your Groq API key when prompted. Never paste the key into notebook source code or commit it to GitHub.
5. Run the test questions, then try your own questions.
RAG workflow
PDF → text extraction/OCR → overlapping chunks → embeddings → FAISS index → retrieve top 3 chunks → Groq response grounded in retrieved context.
Expected limitations
- Opening hours and live item availability are not supplied.
- Ingredient, allergen, discount, preparation-time, and delivery information are not supplied.
- The assistant should say that information is unavailable in the PDF rather than guessing.
- This Day 5 assistant is read-only. It does not place orders, confirm payments, check live stock, or write to Google Sheets.
- The Day 4 demo order requests, if any, remain pending admin review and are not confirmed orders.
GitHub upload
Create a Day-5 folder in your existing repository and upload these three files into it. Do not upload your API key.
