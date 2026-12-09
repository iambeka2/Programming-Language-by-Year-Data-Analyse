# Programming Languages Popularity Analysis (2020–2025)

Exploratory Data Analysis (EDA) of global developer activity on GitHub across **395 programming, markup, data, and prose languages** from **2020 to 2025**, with a special focus on growth trends and the impact of the AI boom (Pre-AI vs. AI Era).

## Dataset Overview
- **Source file:** `languages.csv`
- **Size:** 153,280 records across 6 columns (`year`, `quarter`, `language`, `language_type`, `iso2_code`, `num_pushers`)
- **Timeframe:** 2020 – 2025
- **Metric:** `num_pushers` (number of active contributors pushing code)

## Key Insights & Findings
1. **Top Programming Languages (2020–2025):** **JavaScript** leads globally with ~59.0M total pushers, followed by **Python** (~36.1M), **Shell** (~27.4M), **Java** (~18.2M), and **TypeScript** (~17.2M).
2. **Language Type Distribution:** Programming languages account for **66.2%** of total developer activity, while markup languages (HTML, CSS, Markdown, etc.) represent **33.7%**.
3. **Python Growth Trajectory:** Python saw consistent year-over-year growth from **4.34M** pushers in 2020 to a peak of **8.38M** in 2024 (+93% growth), driven by data science and AI adoption.
4. **Pre-AI (2020–2022) vs. AI Era (2023–2025):** Comparing average annual developer activity before and after 2023 highlights shifts in language adoption following the rise of generative AI tools.

## Project Structure
```text
├── FINAL_PROJECT.py    # Data cleaning, aggregation, and Matplotlib visualizations
├── languages.csv       # Dataset with quarterly GitHub language statistics (2020–2025)
└── README.md           # Project documentation and key findings
