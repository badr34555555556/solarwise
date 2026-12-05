# ☀️ SolarWise – Solar Savings & Awareness Tool

An educational Streamlit website for a university Project Management assignment on
**SDG 7: Affordable and Clean Energy**. It supports our Instagram awareness campaign.

> ⚠️ The calculator gives **scenario-based educational estimates only**. It is not a quote,
> a system design, or a guarantee of savings.

---

## What is in the website?

| Page | What it does | Campaign goal |
|------|--------------|---------------|
| 🏠 Home | Introduction, campaign goals, Instagram call to action | All |
| 🧮 Solar Calculator | Bill, cost and assumed % reduction → savings, payback, 2 charts | 1. Rooftop solar |
| 📘 Clean Energy Education | SDG 7, how solar works, costs, remote communities, habits, myths, references | 1, 2, 3 |
| ❓ Quiz | 5 questions with instant feedback and a final score | 1, 3 |
| ℹ️ About & Methodology | Formulas, assumptions, limitations, placeholders for expert input | All |

---

## Project structure

```
SolarWise/
├── app.py                 # The website (pages, layout, charts)
├── calculator.py          # The maths only (no website code) – easy to test
├── content.py             # All text, quiz questions, references, placeholders
├── take_screenshots.py    # Optional: saves screenshots of every page
├── requirements.txt       # Used by Streamlit Community Cloud
├── pyproject.toml         # Used by uv
├── uv.lock                # Exact versions installed by uv
├── tests/
│   └── test_calculator.py # Unit tests for the formulas
├── screenshots/           # Screenshots of each page
└── .streamlit/
    └── config.toml        # Colours/theme, turns off usage statistics
```

**Why split into three files?** Think of a restaurant: `calculator.py` is the kitchen (does the work),
`content.py` is the menu (the words), and `app.py` is the dining room (what visitors see).
You can change the menu without rebuilding the kitchen.

---

## How the calculator works

```
monthly_savings      = monthly_bill × reduction_percentage ÷ 100
new_monthly_bill     = monthly_bill − monthly_savings
annual_savings       = monthly_savings × 12
simple_payback_years = installation_cost ÷ annual_savings   (if annual_savings > 0, else "not applicable")
```

**Example with default values:** RM200 × 50% = RM100/month → RM1,200/year → RM12,000 ÷ RM1,200 = **10 years**.

---

## Running on Windows with VS Code and uv

**Step 1 – Install the tools (once only)**
1. Install [VS Code](https://code.visualstudio.com/).
2. Open **PowerShell** and install uv:
   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```
3. Close and reopen PowerShell, then check: `uv --version`

**Step 2 – Open the project**
1. In VS Code: **File → Open Folder…** → choose the `SolarWise` folder.
2. Open the terminal: **Terminal → New Terminal**.

**Step 3 – Install dependencies**
```powershell
uv sync
```
uv reads `pyproject.toml`, downloads Python 3.12+ if needed, and creates a `.venv` folder.

**Step 4 – Run the website**
```powershell
uv run streamlit run app.py
```
Your browser opens at **http://localhost:8501**. Press `Ctrl + C` in the terminal to stop.

**Step 5 – Run the tests**
```powershell
uv run pytest
```
You should see `15 passed`.

*No uv?* You can use plain pip instead:
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt pytest
streamlit run app.py
```

---

## Taking screenshots (optional)

With the app running in one terminal, open a second terminal:
```powershell
uv run playwright install chromium
uv run python take_screenshots.py
```
Images are saved in `screenshots/`.

---

## Deploying to Streamlit Community Cloud (free)

1. Create a **GitHub** account and a new **public** repository.
2. Upload all project files (you can skip `.venv/`).
3. Go to **https://share.streamlit.io** and sign in with GitHub.
4. Click **Create app** → choose your repository, branch `main`, and main file `app.py`.
5. Click **Deploy**. After a few minutes you get a public link like `https://your-app-name.streamlit.app`.
6. Put that link in your Instagram bio, or turn it into a QR code for posts.

Streamlit Cloud installs packages from `requirements.txt`.

---

## Adding your real information

Open `content.py` and edit:

| Item | Variable |
|------|----------|
| Instagram campaign link | `INSTAGRAM_URL = "https://www.instagram.com/your_account"` |
| Expert interview findings | `EXPERT_FINDINGS_PLACEHOLDER` |
| Changes after expert feedback | `EXPERT_CHANGES_PLACEHOLDER` |

When `INSTAGRAM_URL` is empty, the "Visit Our Instagram Campaign" button stays greyed out.

---

## Limitations

- The bill reduction % is a **hypothetical user assumption**, not calculated from real solar output.
- No official Malaysian tariff rates, incentives or schemes are built in.
- Savings are treated as constant every year (no tariff changes, no panel degradation).
- Maintenance, inverter replacement, batteries, financing and interest are not included.
- Simple payback is **not** a full financial feasibility analysis.
- Education content is general and should be checked against the references listed on the site.
- No data is stored; there is no login, database, analytics or tracking.
