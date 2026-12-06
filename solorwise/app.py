"""
app.py - The SolarWise website (Streamlit).

Run it with:   uv run streamlit run app.py

How this file is organised:
  1. Page setup and styling
  2. Small helper functions (cards, charts)
  3. One function per page (home, calculator, education, quiz, about)
  4. Navigation that connects the pages
"""

import plotly.graph_objects as go
import streamlit as st

import content
from calculator import (
    DEFAULT_YEARS,
    calculate_savings,
    cumulative_savings,
    format_payback,
    validate_inputs,
)

# ---------------------------------------------------------------------------
# 1. Page setup and styling
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="SolarWise – Solar Savings & Awareness Tool",
    page_icon="☀️",
    layout="wide",
)

GREEN = "#15803D"
DARK_GREEN = "#14532D"
YELLOW = "#FACC15"
DARK = "#1F2937"

# Simple CSS for cards and the hero banner. No external fonts or images.
st.markdown(
    f"""
    <style>
    .block-container {{ padding-top: 2.5rem; max-width: 1100px; }}
    .hero {{
        background: linear-gradient(135deg, {DARK_GREEN} 0%, {GREEN} 60%, #65A30D 100%);
        color: #FFFFFF; border-radius: 20px; padding: 2.5rem 2rem; margin-bottom: 1.5rem;
    }}
    .hero h1 {{ color: #FFFFFF; font-size: 2.4rem; margin: 0 0 .5rem 0; line-height: 1.2; }}
    .hero p {{ color: #F0FDF4; font-size: 1.1rem; max-width: 680px; margin: 0; }}
    .hero .tag {{
        display: inline-block; background: {YELLOW}; color: {DARK};
        font-weight: 700; padding: .25rem .8rem; border-radius: 999px;
        font-size: .85rem; margin-bottom: 1rem;
    }}
    .card {{
        background: #FFFFFF; border: 1px solid #D1FAE5; border-radius: 16px;
        padding: 1.2rem 1.3rem; height: 100%;
        box-shadow: 0 1px 3px rgba(0,0,0,.05);
    }}
    .card h3 {{ font-size: 1.1rem; margin: .3rem 0 .4rem 0; color: {DARK_GREEN}; }}
    .card p {{ margin: 0; color: #374151; font-size: .95rem; }}
    .card .icon {{ font-size: 1.8rem; }}
    .card .small {{ color: #6B7280; font-size: .85rem; margin-top: .5rem; }}
    .step-num {{
        display: inline-block; width: 2rem; height: 2rem; line-height: 2rem;
        text-align: center; border-radius: 50%; background: {YELLOW};
        color: {DARK}; font-weight: 700; margin-bottom: .4rem;
    }}
    .placeholder {{
        border: 2px dashed #F59E0B; background: #FFFBEB; color: #78350F;
        border-radius: 12px; padding: 1rem; font-weight: 500;
    }}
    .formula {{
        background: {DARK}; color: #F9FAFB; border-radius: 12px;
        padding: 1rem 1.2rem; font-family: monospace; font-size: .95rem; line-height: 1.8;
    }}
    @media (max-width: 640px) {{
        .hero {{ padding: 1.6rem 1.2rem; }}
        .hero h1 {{ font-size: 1.7rem; }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# 2. Helper functions
# ---------------------------------------------------------------------------
def card(icon: str, title: str, text: str, small: str = "") -> None:
    """Draw one rounded information card."""
    small_html = f'<div class="small">{small}</div>' if small else ""
    st.markdown(
        f'<div class="card"><div class="icon">{icon}</div>'
        f"<h3>{title}</h3><p>{text}</p>{small_html}</div>",
        unsafe_allow_html=True,
    )


def rm(value: float) -> str:
    """Format a number as Malaysian Ringgit, e.g. RM1,234.50"""
    return f"RM{value:,.2f}"


def bill_chart(before: float, after: float) -> go.Figure:
    """Bar chart: monthly bill before vs after solar."""
    fig = go.Figure(
        go.Bar(
            x=["Before solar", "After solar (estimate)"],
            y=[before, after],
            marker_color=["#6B7280", GREEN],
            text=[rm(before), rm(after)],
            textposition="outside",
        )
    )
    fig.update_layout(
        title="Monthly bill: before vs after",
        yaxis_title="RM per month",
        yaxis_range=[0, max(before, 1) * 1.25],
        height=360,
        margin=dict(t=50, b=30, l=10, r=10),
        plot_bgcolor="white",
    )
    return fig


def payback_chart(annual_savings: float, cost: float, years: int) -> go.Figure:
    """Line chart: cumulative savings vs the upfront installation cost."""
    year_list = list(range(years + 1))
    savings = cumulative_savings(annual_savings, years)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=year_list, y=savings, mode="lines+markers", name="Cumulative savings",
        line=dict(color=GREEN, width=3),
    ))
    fig.add_trace(go.Scatter(
        x=year_list, y=[cost] * len(year_list), mode="lines", name="Upfront cost",
        line=dict(color="#CA8A04", width=3, dash="dash"),
    ))
    fig.update_layout(
        title=f"Cumulative savings vs installation cost ({years} years)",
        xaxis_title="Year", yaxis_title="RM",
        height=380, margin=dict(t=50, b=30, l=10, r=10),
        plot_bgcolor="white",
        legend=dict(orientation="h", yanchor="bottom", y=-0.35, x=0),
    )
    return fig


def instagram_button() -> None:
    """Show the Instagram link only when a real URL has been added in content.py."""
    if content.INSTAGRAM_URL:
        st.link_button("📸 Visit Our Instagram Campaign", content.INSTAGRAM_URL)
    else:
        st.button("📸 Visit Our Instagram Campaign", disabled=True,
                  help="Link not added yet")
        st.caption("Instagram link coming soon — the team will add the real campaign URL.")


# ---------------------------------------------------------------------------
# 3. Pages
# ---------------------------------------------------------------------------
def home_page() -> None:
    st.markdown(
        """
        <div class="hero">
          <span class="tag">SDG 7 · Affordable and Clean Energy</span>
          <h1>☀️ SolarWise</h1>
          <p>A simple tool to explore how rooftop solar could lower your electricity bill,
          learn about clean energy for remote communities, and pick up everyday
          energy-saving habits.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    with c1:
        st.page_link(calc_pg, label="Try the Solar Calculator →", icon="🧮")
    with c2:
        st.page_link(edu_pg, label="Learn about clean energy →", icon="📘")

    st.subheader("What you can do here")
    cols = st.columns(3)
    with cols[0]:
        card("🧮", "Estimate savings", "Enter your bill and an assumed reduction to see "
             "estimated savings and a simple payback period.")
    with cols[1]:
        card("📘", "Learn the basics", "How solar works, what affects cost, and options "
             "for communities far from the grid.")
    with cols[2]:
        card("❓", "Test yourself", "A quick 5-question quiz on SDG 7, solar power "
             "and saving electricity.")

    st.subheader("Our campaign goals")
    cols = st.columns(3)
    for col, goal in zip(cols, content.CAMPAIGN_GOALS):
        with col:
            card(goal["icon"], goal["title"], goal["text"], f"📍 {goal['where']}")

    st.divider()
    st.subheader("📸 Part of our SDG 7 Instagram awareness campaign")
    st.write(
        "SolarWise is the interactive companion to our Instagram posts. Posts share short "
        "facts and tips; this site lets you try the numbers yourself and learn more."
    )
    st.info("**Share it:** Know someone with a high electricity bill? Send them SolarWise "
            "and ask them to try the calculator. 🌱")
    instagram_button()


def calculator_page() -> None:
    st.title("🧮 Solar Savings Calculator")
    st.write("Explore a **what-if scenario**: if rooftop solar reduced your bill by a certain "
             "percentage, what might you save?")
    st.warning("**Educational estimate only.** This is not a quote, a system design or a "
               "guarantee of savings. See the assumptions below the results.", icon="⚠️")

    st.subheader("1. Your inputs")
    c1, c2 = st.columns(2)
    with c1:
        bill = st.number_input("Monthly electricity bill (RM)", min_value=0.0,
                               max_value=100_000.0, value=200.0, step=10.0,
                               help="Your average monthly bill in Malaysian Ringgit.")
    with c2:
        cost = st.number_input("Estimated solar installation cost (RM)", min_value=0.0,
                               max_value=5_000_000.0, value=12_000.0, step=500.0,
                               help="An estimate or a quote you received. Ask installers for real prices.")
    reduction = st.slider(
        "Assumed reduction in monthly bill (%) — hypothetical assumption you choose",
        min_value=0, max_value=100, value=50, step=1,
        help="This is NOT calculated from real solar output. Change it to test different scenarios.",
    )

    errors = validate_inputs(bill, cost, reduction)
    if errors:
        for e in errors:
            st.error(e)
        return

    r = calculate_savings(bill, cost, reduction)

    st.subheader("2. Estimated results")
    m = st.columns(5)
    m[0].metric("Current bill / month", rm(r.monthly_bill))
    m[1].metric("Bill after solar / month", rm(r.new_monthly_bill))
    m[2].metric("Savings / month", rm(r.monthly_savings))
    m[3].metric("Savings / year", rm(r.annual_savings))
    m[4].metric("Simple payback", format_payback(r.payback_years))

    # Friendly messages for edge cases
    if r.payback_years is None:
        st.info("With 0% reduction there are no savings, so a payback period cannot be "
                "calculated. Try moving the slider.")
    elif cost == 0:
        st.info("You entered RM0 for installation cost, so payback is immediate. "
                "Real systems have an upfront cost — try entering a quote.")
    elif r.payback_years > 25:
        st.warning("In this scenario the payback is longer than 25 years, which may be "
                   "longer than the expected life of the equipment.")

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(bill_chart(r.monthly_bill, r.new_monthly_bill), width="stretch")
    with c2:
        st.plotly_chart(payback_chart(r.annual_savings, r.installation_cost, DEFAULT_YEARS),
                        width="stretch")
    if r.payback_years and r.payback_years <= DEFAULT_YEARS:
        st.caption(f"The green line crosses the dashed cost line at about year "
                   f"{r.payback_years:.1f} — that is the simple payback point.")

    st.subheader("3. Assumptions used")
    a1, a2 = st.columns(2)
    with a1:
        st.markdown(
            f"- Bill reduction: **{reduction}%** (your hypothetical choice)\n"
            f"- Monthly bill: **{rm(bill)}**, same every month\n"
            f"- Installation cost: **{rm(cost)}**, paid upfront\n"
            f"- Savings stay the same every year for {DEFAULT_YEARS} years"
        )
    with a2:
        st.markdown(
            "- No official tariff rates or incentives included\n"
            "- No maintenance, battery, financing or inverter replacement costs\n"
            "- No panel degradation\n"
            "- Simple payback ≠ full financial feasibility analysis"
        )
    with st.expander("What affects real results?"):
        st.write("Malaysian electricity tariff structure, how much and when you use "
                 "electricity, location and shading, system size, actual solar generation, "
                 "self-consumption, installation cost, maintenance, equipment degradation, "
                 "and the rules or incentives that apply at the time. Always get advice and "
                 "quotes from registered installers and check official sources.")

    st.success("🌍 **Link to SDG 7:** Every kWh produced on your roof is renewable "
               "electricity, supporting SDG 7's aim to increase the share of renewables. "
               "Pairing solar with energy-saving habits makes the impact even bigger.")


def education_page() -> None:
    st.title("📘 Clean Energy Education")
    st.write("Short, simple explanations. Pick a topic below.")

    tabs = st.tabs(["SDG 7", "Rooftop solar", "Costs & savings",
                    "Remote communities", "Saving habits", "Myths vs facts", "References"])

    with tabs[0]:
        s = content.SDG7
        st.subheader(f"{s['icon']} {s['title']}")
        st.write(s["intro"])
        for p in s["points"]:
            st.markdown(f"- {p}")

    with tabs[1]:
        s = content.HOW_SOLAR_WORKS
        st.subheader(f"{s['icon']} {s['title']}")
        cols = st.columns(4)
        for i, (col, (title, text)) in enumerate(zip(cols, s["steps"]), start=1):
            with col:
                st.markdown(f'<div class="card"><span class="step-num">{i}</span>'
                            f"<h3>{title}</h3><p>{text}</p></div>", unsafe_allow_html=True)
        st.write("")
        st.info(f"**Simple analogy:** {s['analogy']}")
        b, l = st.columns(2)
        with b:
            st.markdown("#### ✅ Benefits")
            for x in content.BENEFITS:
                st.markdown(f"- {x}")
        with l:
            st.markdown("#### ⚠️ Limitations")
            for x in content.LIMITATIONS:
                st.markdown(f"- {x}")

    with tabs[2]:
        st.subheader("💰 What influences cost and savings?")
        cols = st.columns(2)
        for i, (title, text) in enumerate(content.COST_FACTORS):
            with cols[i % 2]:
                st.markdown(f"**{title}** — {text}")
        st.page_link(calc_pg, label="Try your own scenario in the calculator →", icon="🧮")

    with tabs[3]:
        st.subheader("🏝️ Clean energy for remote communities")
        st.write("Some villages and islands are far from the national grid. Building long "
                 "power lines can be very expensive, so local clean-energy systems can help.")
        cols = st.columns(2)
        for i, item in enumerate(content.REMOTE_SOLUTIONS):
            with cols[i % 2]:
                card(item["icon"], item["title"], item["text"], f"Best for: {item['best_for']}")
                st.write("")

    with tabs[4]:
        st.subheader("💡 Practical electricity-saving habits")
        st.write("The cheapest electricity is the electricity you don't use.")
        cols = st.columns(2)
        for i, (icon, tip) in enumerate(content.SAVING_HABITS):
            with cols[i % 2]:
                st.markdown(f"{icon} {tip}")

    with tabs[5]:
        st.subheader("🤔 Common solar myths vs facts")
        for myth, fact in content.MYTHS:
            with st.container(border=True):
                st.markdown(f"❌ **Myth:** {myth}")
                st.markdown(f"✅ **Fact:** {fact}")

    with tabs[6]:
        st.subheader("📚 References for verification")
        st.write("Check current facts, tariffs and incentives against these official "
                 "sources. Items marked *(verify)* on this site should be confirmed.")
        for name, url in content.REFERENCES:
            st.markdown(f"- **{name}** — {url}")

    st.page_link(quiz_pg, label="Ready? Take the 5-question quiz →", icon="❓")


def quiz_page() -> None:
    st.title("❓ Clean Energy Quiz")
    st.write("Five quick questions. Pick an answer to see instant feedback.")

    score = 0
    answered = 0
    for i, q in enumerate(content.QUIZ):
        with st.container(border=True):
            choice = st.radio(f"**Q{i + 1}. {q['question']}**", q["options"],
                              index=None, key=f"q{i}")
            if choice is not None:
                answered += 1
                if q["options"].index(choice) == q["answer"]:
                    score += 1
                    st.success(f"✅ Correct! {q['explanation']}")
                else:
                    st.error(f"❌ Not quite. The answer is **{q['options'][q['answer']]}**. "
                             f"{q['explanation']}")

    st.progress(answered / len(content.QUIZ), text=f"Answered {answered} of {len(content.QUIZ)}")
    if answered == len(content.QUIZ):
        st.subheader(f"🎉 Your score: {score} / {len(content.QUIZ)}")
        if score == len(content.QUIZ):
            st.balloons()
        st.write("Share your score on Instagram and challenge a friend!")

    if st.button("🔄 Restart quiz"):
        for i in range(len(content.QUIZ)):
            st.session_state.pop(f"q{i}", None)
        st.rerun()


def about_page() -> None:
    st.title("ℹ️ About & Methodology")

    st.subheader("Project")
    st.write("**SolarWise – Solar Savings & Awareness Tool** is a university Project "
             "Management assignment supporting **SDG 7: Affordable and Clean Energy**. "
             "It is the interactive part of our Instagram awareness campaign.")
    st.write("**Intended users:** university students, young adults and households.")

    st.subheader("How SolarWise supports the three campaign goals")
    for g in content.CAMPAIGN_GOALS:
        st.markdown(f"- {g['icon']} **{g['title']}** — {g['text']} *(Section: {g['where']})*")

    st.subheader("How the calculator works")
    st.write("You enter three numbers. The tool applies these simple formulas:")
    st.markdown(
        """
        <div class="formula">
        monthly_savings &nbsp;&nbsp;= monthly_bill × reduction_percentage ÷ 100<br>
        new_monthly_bill &nbsp;= monthly_bill − monthly_savings<br>
        annual_savings &nbsp;&nbsp;&nbsp;= monthly_savings × 12<br>
        payback_years &nbsp;&nbsp;&nbsp;&nbsp;= installation_cost ÷ annual_savings
        &nbsp;(only if annual_savings &gt; 0, otherwise "not applicable")<br>
        cumulative_savings(year n) = annual_savings × n
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    st.markdown("**Worked example (default values):** RM200 bill × 50% = **RM100** saved per "
                "month → RM100 × 12 = **RM1,200** per year → RM12,000 ÷ RM1,200 = "
                "**10 years** simple payback.")

    st.subheader("Assumptions and limitations")
    for x in content.LIMITATIONS_TEXT:
        st.markdown(f"- {x}")

    st.subheader("Expert interview findings")
    st.write(content.EXPERT_INTRO)
    for x in content.EXPERT_FINDINGS:
        st.markdown(f"- {x}")
    st.subheader("Changes made after expert feedback")
    for x in content.EXPERT_CHANGES:
        st.markdown(f"- {x}")

    st.subheader("Instagram campaign")
    if content.INSTAGRAM_URL:
        st.write(f"Follow our campaign on Instagram: @s0larp2026 ({content.INSTAGRAM_URL})")
    else:
        st.write("The link to our Instagram campaign account will appear here.")
    st.write("")
    instagram_button()


# ---------------------------------------------------------------------------
# 4. Navigation (top menu bar, works well on phones)
# ---------------------------------------------------------------------------
home_pg = st.Page(home_page, title="Home", icon="🏠", default=True)
calc_pg = st.Page(calculator_page, title="Solar Calculator", icon="🧮", url_path="calculator")
edu_pg = st.Page(education_page, title="Clean Energy Education", icon="📘", url_path="education")
quiz_pg = st.Page(quiz_page, title="Quiz", icon="❓", url_path="quiz")
about_pg = st.Page(about_page, title="About & Methodology", icon="ℹ️", url_path="about")

nav = st.navigation([home_pg, calc_pg, edu_pg, quiz_pg, about_pg], position="top")
nav.run()

st.markdown("---")
st.caption("SolarWise · Educational tool supporting SDG 7 · Estimates only, not financial "
           "or technical advice · No tracking, no login, no data stored.")
