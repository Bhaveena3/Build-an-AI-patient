AI Patient Avatar - Groq Version

1) Open this folder in VS Code.
2) Create a new Groq key and paste it in .env:
   GROQ_API_KEY=your_new_key_here
   GROQ_MODEL=llama-3.3-70b-versatile

3) Install packages:
   pip install -r requirements.txt

4) Run:
   streamlit run app.py

Important:
- Do not share your .env file publicly.
- Rotate/delete any Groq key that was previously exposed.
- After asking one patient question, Groq dashboard should show API usage.
