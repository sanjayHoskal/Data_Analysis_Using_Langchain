

##  README.md

###  Project Title

**CSV Data Analytics Agent with LangChain**

###  Description

An AI-powered data analytics agent that converts natural language queries into insights using a CSV dataset. Powered by LangChain, Streamlit, Pandas, and Together.ai.

###  Folder Structure

```
project_root/
├── app.py
├── agent_executor.py
├── tools/
│   └── csv_tools.py
├── data/
│   └── Global_Superstore.csv
├── requirements.txt
├── .env (optional)
└── README.md
```

###  Getting Started

1. Clone the repository
2. Create virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Add your Together.ai API key:

```bash
# Inside agent_executor.py
os.environ["OPENAI_API_KEY"] = "your_together_api_key"
```

5. Run the Streamlit app:

```bash
streamlit run app.py
```
