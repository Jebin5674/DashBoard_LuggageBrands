# 🧳 Luggage Market Intelligence Dashboard
**Moonshot AI Agent Internship Assignment Submission**

### 📊 Project Overview
This project is an interactive competitive intelligence dashboard that analyzes the luggage market on Amazon India. It scrapes product data, cleans messy marketplace signals, and uses NLP (Natural Language Processing) to synthesize customer sentiment.

### 🏗️ Project Architecture
1. **Data Collection:** Scraped 140+ products and 100+ reviews across 4 brands (Safari, Aristocrat, Skybags, American Tourister).
2. **Preprocessing (`cleaning.py`):** 
   - Merged 3 inconsistent datasets.
   - Handled encoding errors (`latin1`) and cleaned price formatting.
   - Standardized brand names across all entries.
3. **AI Agent Logic (`sentiment_agent.py`):** 
   - Used `TextBlob` for sentiment polarity scoring.
   - Built a pattern-matching agent to detect anomalies in "wheels," "handles," and "sturdiness."
4. **Dashboard UI (`dashboard.py`):** 
   - Built with Streamlit for interactive filtering and visual data exploration.

### 🚀 How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run the cleaning script: `python cleaning.py`
3. Launch the dashboard: `streamlit run dashboard.py`

### 💡 Key Insights
- **Safari** dominates the budget segment with the highest volume of products.
- **Sentiment Analysis** reveals that 87% of customers are positive, but "wheel" durability is a recurring theme in negative reviews across all brands.