"""
content.py - All the text shown on the SolarWise website.

Keeping text here (instead of inside app.py) means the team can edit
wording without touching the app logic.

Wording rule: simple, accurate, no invented statistics.
Anything that needs checking against an official source is marked
"(verify)" and listed in REFERENCES.
"""

# ---------------------------------------------------------------------------
# Placeholders the team must fill in with REAL information
# ---------------------------------------------------------------------------
# Leave as "" until you have the real Instagram URL. The button stays inactive.
INSTAGRAM_URL = "https://www.instagram.com/s0larp2026/"

EXPERT_INTRO = (
    "The team interviewed the owner of a Malaysian solar PV installation company "
    "by video call on 4 December 2026. The main points relevant to SolarWise were:"
)

EXPERT_FINDINGS = [
    "Solar panels still generate electricity on cloudy and rainy days, at lower efficiency, "
    "but not at night. Batteries store daytime energy for night-time use.",
    "Two common beliefs hold people back: that solar needs very strong sunlight, and that it "
    "is too expensive. Costs have fallen a lot over the years, and financing options are available.",
    "Ongoing costs come from preventive maintenance (cleaning panels, checking voltage and current) "
    "and corrective maintenance (replacing faulty panels or inverter parts).",
    "Savings and payback depend on regular maintenance and on shading. In one real case, a taller "
    "building built next door a few years after installation blocked the sunlight.",
    "Homeowners should check an installer's track record of completed projects and the quality tier "
    "of the panels they supply.",
    "The expert said a rebate of up to RM3,000 is available for home systems that are installed and "
    "energised by 31 March 2027 (verify the current scheme with SEDA or TNB).",
]

EXPERT_CHANGES = [
    "Added a myth card: \"Solar is too expensive for ordinary households\".",
    "Added \"Shading from future buildings\" to the cost and savings factors.",
    "Added \"Choosing an installer\" (track record and panel quality) to the cost and savings factors.",
    "Added the expert's rebate information to \"Rules and incentives\", marked for verification.",
    "Replaced the placeholders on this page with the expert's findings.",
]

# ---------------------------------------------------------------------------
# Campaign goals
# ---------------------------------------------------------------------------
CAMPAIGN_GOALS = [
    {
        "icon": "☀️",
        "title": "Promote rooftop solar",
        "text": "Explain how rooftop solar works, what affects its cost, "
                "and how savings and payback periods are estimated.",
        "where": "Solar Calculator + Education",
    },
    {
        "icon": "🏝️",
        "title": "Clean energy for remote communities",
        "text": "Raise awareness of solar home systems, mini-grids and "
                "micro-hydro for places far from the main grid.",
        "where": "Education",
    },
    {
        "icon": "💡",
        "title": "Use electricity responsibly",
        "text": "Encourage everyday energy-saving habits and less "
                "dependence on conventional electricity.",
        "where": "Education + Quiz",
    },
]

# ---------------------------------------------------------------------------
# Education sections. Each section: title, icon, intro, and bullet points.
# ---------------------------------------------------------------------------
SDG7 = {
    "title": "What is SDG 7?",
    "icon": "🌍",
    "intro": (
        "SDG 7 is one of the 17 Sustainable Development Goals agreed by United "
        "Nations member states in 2015. Its aim is to ensure access to "
        "affordable, reliable, sustainable and modern energy for all."
    ),
    "points": [
        "**Access** — everyone should be able to get electricity and clean cooking.",
        "**Renewables** — increase the share of energy from renewable sources such as solar, wind and hydro.",
        "**Efficiency** — get more done with less energy (better appliances, better habits).",
        "**Why it matters** — energy powers schools, clinics, businesses and homes. "
        "Cleaner energy also helps reduce air pollution and greenhouse-gas emissions.",
    ],
}

HOW_SOLAR_WORKS = {
    "title": "How rooftop solar works",
    "icon": "🔆",
    "steps": [
        ("Sunlight hits the panels", "Solar panels (PV modules) on the roof turn sunlight into DC electricity."),
        ("The inverter converts it", "An inverter changes DC electricity into AC electricity, the type used by home appliances."),
        ("Your home uses it first", "Appliances use the solar electricity while the sun is shining."),
        ("The grid fills the gap", "At night or on cloudy days, the home still takes electricity from the grid. "
                                   "Depending on local rules, extra solar electricity may be exported to the grid."),
    ],
    "analogy": (
        "Think of solar like a rain tank on your roof. When it rains (sunny), you use "
        "free water from the tank. When the tank is empty (night), you still use "
        "the main water supply. Solar *reduces* your bill — it usually does not remove it."
    ),
}

BENEFITS = [
    "Can lower monthly electricity bills.",
    "Produces electricity without burning fuel while it operates.",
    "Few moving parts, so maintenance is usually simple (cleaning, inspections).",
    "Uses roof space that is otherwise empty.",
    "Supports national renewable-energy goals and SDG 7.",
]

LIMITATIONS = [
    "High upfront cost compared with doing nothing.",
    "Produces nothing at night and less on cloudy or rainy days.",
    "Needs a suitable roof (direction, shading, strength, space).",
    "Batteries for night-time use add extra cost.",
    "Panels slowly produce less over time (degradation); inverters may need replacing.",
    "Savings depend on tariffs and rules that can change.",
]

COST_FACTORS = [
    ("System size", "Bigger systems (more kWp) cost more but can produce more electricity."),
    ("Equipment quality", "Panel and inverter brands, efficiency and warranties change the price."),
    ("Roof type and access", "Some roofs need extra mounting work or safety equipment."),
    ("Location and sunlight", "More sun hours and less shading means more electricity produced."),
    ("Your electricity use", "Using solar power during the day (self-consumption) usually gives more value."),
    ("Tariff structure", "How your electricity is priced affects how much each kWh of solar saves you."),
    ("Rules and incentives", "Government schemes, export rules and financing options can change over time. "
     "Our expert mentioned a rebate of up to RM3,000 for home systems energised by 31 March 2027 (verify current schemes)."),
    ("Maintenance", "Cleaning, inspections and future inverter replacement are ongoing costs."),
    ("Shading from future buildings", "A new building next door can block sunlight years after installation and reduce savings."),
    ("Choosing an installer", "Check the installer's track record of completed projects and the quality tier of the panels they use."),
]

REMOTE_SOLUTIONS = [
    {
        "icon": "🏠",
        "title": "Solar home systems",
        "text": "A small kit for one house: a solar panel, a battery, a charge "
                "controller and efficient lights. Enough for lighting, phone "
                "charging and small appliances.",
        "best_for": "Scattered homes far from any power line.",
    },
    {
        "icon": "🏘️",
        "title": "Mini-grids",
        "text": "A small local power network that serves a whole village. It "
                "often combines solar panels with batteries, and sometimes a "
                "backup generator.",
        "best_for": "Villages where homes are close together but far from the national grid.",
    },
    {
        "icon": "💧",
        "title": "Micro-hydro",
        "text": "Uses flowing water from a stream or small river to spin a "
                "turbine. Can run day and night if water flow is steady.",
        "best_for": "Hilly areas with a reliable stream all year.",
    },
    {
        "icon": "🌬️",
        "title": "Small wind",
        "text": "Wind turbines turn moving air into electricity. They work well "
                "only where wind is strong and steady, so a site check is needed.",
        "best_for": "Windy coasts, hills or open land.",
    },
]

SAVING_HABITS = [
    ("❄️", "Set the air-conditioner to a moderate temperature and clean its filters regularly."),
    ("🔌", "Switch off appliances at the wall instead of leaving them on standby."),
    ("💡", "Use LED bulbs and turn off lights in empty rooms."),
    ("🏷️", "Check the energy-efficiency label when buying new appliances."),
    ("🧺", "Run washing machines with full loads."),
    ("☀️", "If you have solar, run heavy appliances during sunny daytime hours."),
    ("🚪", "Close doors and windows when the air-conditioner is on."),
    ("🧊", "Keep the fridge door closed and away from heat sources."),
]

MYTHS = [
    ("Solar panels don't work on cloudy days.",
     "They still produce electricity on cloudy days, just less than on sunny days."),
    ("Solar will make my electricity bill zero.",
     "Most homes still use grid electricity at night, so solar usually reduces the bill rather than removing it."),
    ("Solar panels need lots of maintenance.",
     "They have no moving parts. Regular cleaning and periodic checks are usually enough, but inverters may need replacing during the system's life."),
    ("Solar is only useful in very hot places.",
     "Panels need sunlight, not heat. In fact, very high temperatures slightly reduce panel efficiency."),
    ("Solar is too expensive for ordinary households.",
     "Prices have fallen a lot over the years, and incentives and financing options can spread the upfront cost."),
    ("A payback period tells me everything about whether solar is worth it.",
     "Simple payback ignores things like financing costs, tariff changes, degradation and maintenance. It is only a starting point."),
]

# ---------------------------------------------------------------------------
# Quiz: 5 questions. "answer" is the index of the correct option.
# ---------------------------------------------------------------------------
QUIZ = [
    {
        "question": "What is the main aim of SDG 7?",
        "options": [
            "Clean water and sanitation for all",
            "Affordable, reliable, sustainable and modern energy for all",
            "Zero hunger",
            "Quality education",
        ],
        "answer": 1,
        "explanation": "SDG 7 is 'Affordable and Clean Energy'. Clean water is SDG 6, "
                       "zero hunger is SDG 2 and quality education is SDG 4.",
    },
    {
        "question": "What does an inverter do in a rooftop solar system?",
        "options": [
            "Stores electricity for the night",
            "Cleans the solar panels",
            "Converts DC electricity from panels into AC electricity for the home",
            "Measures the weather",
        ],
        "answer": 2,
        "explanation": "Panels make DC electricity. Home appliances use AC, so the "
                       "inverter converts DC into AC. Batteries (not inverters) store electricity.",
    },
    {
        "question": "Do solar panels produce electricity on a cloudy day?",
        "options": [
            "No, nothing at all",
            "Yes, but usually less than on a sunny day",
            "Yes, more than on a sunny day",
            "Only if it is also hot",
        ],
        "answer": 1,
        "explanation": "Clouds reduce sunlight, so output drops — but it does not "
                       "fall to zero. Panels need light, not heat.",
    },
    {
        "question": "Which option is often suitable for a remote village near a steady stream?",
        "options": ["Micro-hydro", "A coal power plant", "A diesel car", "Nothing can help"],
        "answer": 0,
        "explanation": "Micro-hydro uses flowing water to make electricity and can "
                       "run day and night when the stream flows all year.",
    },
    {
        "question": "Which habit helps save electricity at home?",
        "options": [
            "Leaving the TV on standby all night",
            "Opening windows while the air-conditioner runs",
            "Switching to LED bulbs and turning off unused lights",
            "Running the washing machine with one shirt",
        ],
        "answer": 2,
        "explanation": "LED bulbs use less electricity than older bulbs, and "
                       "switching off unused lights avoids waste.",
    },
]

# ---------------------------------------------------------------------------
# References — official sources the team should check facts against.
# Plain URLs, no tracking parameters.
# ---------------------------------------------------------------------------
REFERENCES = [
    ("United Nations — Goal 7: Affordable and Clean Energy", "https://sdgs.un.org/goals/goal7"),
    ("International Energy Agency (IEA) — Renewables", "https://www.iea.org/energy-system/renewables"),
    ("International Renewable Energy Agency (IRENA)", "https://www.irena.org"),
    ("Sustainable Energy Development Authority Malaysia (SEDA)", "https://www.seda.gov.my"),
    ("Energy Commission Malaysia (Suruhanjaya Tenaga)", "https://www.st.gov.my"),
    ("Tenaga Nasional Berhad (TNB) — tariffs and solar schemes", "https://www.tnb.com.my"),
]

LIMITATIONS_TEXT = [
    "This is an **educational scenario tool**, not a quote, design or guarantee.",
    "The bill reduction percentage is a **hypothetical assumption you choose**. It is not calculated from real solar output.",
    "No official Malaysian tariff rates or incentives are built into the tool.",
    "Savings are assumed to be the **same every year** — real tariffs, usage and panel output change over time.",
    "Maintenance, inverter replacement, financing, battery costs and panel degradation are **not included**.",
    "Simple payback is **not** a full financial feasibility analysis (no interest, inflation or net present value).",
    "Real results depend on tariff structure, consumption, location, system size, solar generation, "
    "self-consumption, installation cost, maintenance, degradation and current rules or incentives.",
]
