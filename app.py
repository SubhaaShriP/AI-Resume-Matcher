"""
AI-Based Resume Screening & Candidate Matching System
Main Streamlit entry point with pastel-blue corporate HR SaaS theme,
brand logo, icons, and 12 dedicated modular pages.

Run locally with:
    streamlit run app.py
"""

from __future__ import annotations

import streamlit as st

from src.database import get_database

st.set_page_config(
    page_title="AI Resume Screening & Candidate Matching System",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Premium Pastel Blue & White HR SaaS Theme
st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

      html, body, [class*="css"] {
        font-family: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        color: #202B3C;
      }
      .stApp {
        background-color: #F4F8FF;
        color: #202B3C;
      }
      section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #FFFFFF 0%, #F4F8FF 100%);
        border-right: 1px solid #DCEBFF;
      }
      .brand-box {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 10px 8px 14px 8px;
        border-bottom: 1px solid #DCEBFF;
        margin-bottom: 12px;
      }
      .brand-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.02rem;
        font-weight: 700;
        color: #202B3C;
        line-height: 1.2;
      }
      .brand-sub {
        font-size: 0.74rem;
        color: #65758B;
      }
      .welcome-hero {
        background: linear-gradient(135deg, #DCEBFF 0%, #FFFFFF 65%, #F4F8FF 100%);
        border: 1px solid #B9D5FA;
        border-radius: 16px;
        padding: 24px 28px;
        margin-bottom: 18px;
        box-shadow: 0 8px 24px rgba(79, 131, 204, 0.08);
      }
      .welcome-hero h1 {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.75rem;
        font-weight: 700;
        color: #202B3C;
        margin: 0 0 6px 0;
      }
      .welcome-hero p {
        font-size: 0.96rem;
        color: #65758B;
        margin: 0;
      }
      .pastel-card {
        background: #FFFFFF;
        border: 1px solid #DCEBFF;
        border-radius: 14px;
        padding: 18px 20px;
        box-shadow: 0 4px 16px rgba(79, 131, 204, 0.06);
        transition: transform 0.16s ease, box-shadow 0.16s ease;
      }
      .pastel-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 22px rgba(79, 131, 204, 0.12);
      }
      .page-heading {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.45rem;
        font-weight: 700;
        color: #202B3C;
        margin-bottom: 4px;
      }
      .page-desc {
        font-size: 0.92rem;
        color: #65758B;
        margin-bottom: 18px;
      }
      div[data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #DCEBFF;
        border-radius: 14px;
        padding: 14px 16px;
        box-shadow: 0 4px 14px rgba(79, 131, 204, 0.06);
      }
      div[data-testid="stMetricLabel"] {
        color: #65758B;
        font-weight: 500;
      }
      div[data-testid="stMetricValue"] {
        color: #202B3C;
        font-weight: 700;
      }
      .stButton > button[kind="primary"] {
        background-color: #4F83CC;
        border-color: #4F83CC;
        color: #FFFFFF;
        border-radius: 10px;
        font-weight: 600;
        transition: background-color 0.15s ease, transform 0.15s ease;
      }
      .stButton > button[kind="primary"]:hover {
        background-color: #3D6EB4;
        border-color: #3D6EB4;
        transform: translateY(-1px);
      }
      .stButton > button[kind="secondary"] {
        background-color: #FFFFFF;
        border: 1px solid #B9D5FA;
        color: #202B3C;
        border-radius: 10px;
        font-weight: 500;
      }
      .stButton > button[kind="secondary"]:hover {
        background-color: #DCEBFF;
        border-color: #7FADEB;
      }
      div[data-testid="stFileUploader"] {
        background: linear-gradient(180deg, #F4F8FF 0%, #FFFFFF 100%);
        border: 2px dashed #7FADEB;
        border-radius: 14px;
        padding: 14px;
      }
      .skill-chip-match {
        display: inline-block;
        background: #DCEBFF;
        color: #202B3C;
        padding: 3px 10px;
        border-radius: 999px;
        font-size: 0.78rem;
        margin: 2px 4px 2px 0;
        font-weight: 500;
      }
      .skill-chip-miss {
        display: inline-block;
        background: #FEE2E2;
        color: #991B1B;
        padding: 3px 10px;
        border-radius: 999px;
        font-size: 0.78rem;
        margin: 2px 4px 2px 0;
        font-weight: 500;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

BRAND_SVG = """
<div class="brand-box">
  <svg width="38" height="38" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
    <rect width="40" height="40" rx="11" fill="url(#lg)" />
    <rect x="11" y="10" width="14" height="19" rx="2.5" fill="#FFFFFF" />
    <rect x="14" y="14" width="8" height="2" rx="1" fill="#7FADEB" />
    <rect x="14" y="18" width="6" height="2" rx="1" fill="#B9D5FA" />
    <circle cx="26" cy="24" r="5.5" fill="#DCEBFF" stroke="#FFFFFF" stroke-width="2" />
    <path d="M29.8 27.8L33 31" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" />
    <defs>
      <linearGradient id="lg" x1="0" y1="0" x2="40" y2="40" gradientUnits="userSpaceOnUse">
        <stop stop-color="#4F83CC" />
        <stop offset="1" stop-color="#7FADEB" />
      </linearGradient>
    </defs>
  </svg>
  <div>
    <div class="brand-title">TalentMatch AI</div>
    <div class="brand-sub">Recruitment Intelligence</div>
  </div>
</div>
"""


def main() -> None:
    """Initialize database and render the selected page among 12 modular views."""
    db = get_database()

    from pages import (
        analytics,
        candidate_comparison,
        candidate_ranking,
        dashboard,
        explainability,
        interview_generator,
        job_management,
        reports,
        resume_parsing,
        resume_screening,
        resume_upload,
        skill_gap,
    )

    pages = {
        "🏠  Dashboard": dashboard.render,
        "💼  Job Description Management": job_management.render,
        "📤  Resume Upload": resume_upload.render,
        "🧹  Resume Parsing & Preprocessing": resume_parsing.render,
        "⚙️  AI Resume Screening": resume_screening.render,
        "🏆  Candidate Ranking": candidate_ranking.render,
        "🔍  Explainable AI": explainability.render,
        "🎯  Skill Gap Analysis": skill_gap.render,
        "⚖️  Candidate Comparison": candidate_comparison.render,
        "💬  AI Interview Questions": interview_generator.render,
        "📊  Recruitment Analytics": analytics.render,
        "📥  Reports & Downloads": reports.render,
    }

    with st.sidebar:
        st.markdown(BRAND_SVG, unsafe_allow_html=True)

        default_idx = 0
        if "nav_target" in st.session_state and st.session_state["nav_target"] in pages:
            default_idx = list(pages.keys()).index(st.session_state["nav_target"])

        selection = st.radio(
            "Navigation",
            list(pages.keys()),
            index=default_idx,
            label_visibility="collapsed",
        )
        st.session_state["nav_target"] = selection

        st.divider()
        st.caption(f"Database Engine: **{db.backend_name.upper()}**")
        st.caption("Fairness: Job-related features only. Decisions remain with human recruiters.")

    pages[selection](db)


if __name__ == "__main__":
    main()
