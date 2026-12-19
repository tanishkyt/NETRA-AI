# NETRA AI (नेत्र)
### See the deception. Protect the trust.

NETRA AI is a defensive prototype for analysing simulated conversations and highlighting potential scam warning signs.

## Current prototype features
- Add fictional conversation messages one by one.
- Maintain conversation history during the session.
- Apply transparent rule-based warning indicators.
- Display LOW, MEDIUM, or HIGH risk categories.
- Show evidence behind the assessment.
- Download a JSON incident report.

## Technology
- Python 3.12
- Streamlit
- Regular expressions
- JSON

## Run locally
1. Install Python 3.12.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:

   `python -m pip install -r requirements.txt`

5. Start the app:

   `python -m streamlit run app.py`

6. Open `http://localhost:8501`.

## Important limitations
This is an early rule-based prototype, not a trained or autonomous AI model. Its score is an illustrative indicator, not a calibrated probability. It can produce false positives and false negatives. It does not verify real callers, contact services, block payments, or guarantee scam detection. Use fictional data only.

## Hackathon
Prepared for TECHNEX'26 — Agentic Arena.
