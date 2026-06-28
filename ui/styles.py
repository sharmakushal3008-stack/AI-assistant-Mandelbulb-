from __future__ import annotations


def get_css(dark_mode: bool = False) -> str:
    if dark_mode:
        primary = "#3B82F6"
        accent = "#60A5FA"
        success = "#4ADE80"
        warning = "#FBBF24"
        error = "#F87171"
        background = "#0F172A"
        card = "#1E293B"
        text = "#F8FAFC"
        muted = "#94A3B8"
        border = "#334155"
        suggestion_bg = "#1E293B"
        suggestion_border = "#3B82F6"
        suggestion_text = "#60A5FA"
        suggestion_hover = "#2D3748"
    else:
        primary = "#2563EB"
        accent = "#3B82F6"
        success = "#22C55E"
        warning = "#F59E0B"
        error = "#EF4444"
        background = "#F8FAFC"
        card = "#FFFFFF"
        text = "#111827"
        muted = "#6B7280"
        border = "#E5E7EB"
        suggestion_bg = "#EFF6FF"
        suggestion_border = "#BFDBFE"
        suggestion_text = "#1D4ED8"
        suggestion_hover = "#DBEAFE"

    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root {{
  --primary: {primary};
  --accent: {accent};
  --success: {success};
  --warning: {warning};
  --error: {error};
  --background: {background};
  --card: {card};
  --text: {text};
  --muted: {muted};
  --border: {border};
  --suggestion-bg: {suggestion_bg};
  --suggestion-border: {suggestion_border};
  --suggestion-text: {suggestion_text};
  --suggestion-hover: {suggestion_hover};
}}

.stApp {{
  background: var(--background);
  color: var(--text);
  font-family: Inter, sans-serif;
}}

.main .block-container {{
  max-width: 920px;
  padding-top: 1.6rem;
  padding-bottom: 2rem;
}}

.app-header {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding-bottom: 1rem;
  border-bottom: 1px solid var(--border);
}}

.brand-title {{
  font-size: 28px;
  font-weight: 700;
  letter-spacing: 0;
  margin: 0;
}}

.brand-subtitle {{
  color: var(--muted);
  font-size: 14px;
  margin: .2rem 0 0;
}}

/* Styled prompt chips (buttons in columns on landing page) */
div[data-testid="stColumn"] button {{
  background: var(--card) !important;
  background-color: var(--card) !important;
  border: 1px solid var(--border) !important;
  border-radius: 8px !important;
  padding: 0.75rem 0.85rem !important;
  color: var(--text) !important;
  font-size: 14px !important;
  text-align: left !important;
  white-space: normal !important;
  word-wrap: break-word !important;
  display: flex !important;
  align-items: center !important;
  min-height: 54px !important;
  box-shadow: 0 1px 2px rgba(17,24,39,.05) !important;
  transition: all 0.2s ease !important;
}}

div[data-testid="stColumn"] button p {{
  color: var(--text) !important;
  font-size: 14px !important;
  margin: 0 !important;
  text-align: left !important;
}}

div[data-testid="stColumn"] button:hover {{
  border-color: var(--accent) !important;
  color: var(--accent) !important;
  background-color: var(--background) !important;
  transform: translateY(-1px) !important;
  box-shadow: 0 4px 12px rgba(17,24,39,.05) !important;
}}

div[data-testid="stColumn"] button:hover p {{
  color: var(--accent) !important;
}}

.message-row {{
  display: flex;
  margin: .75rem 0;
}}

.message-row.user {{
  justify-content: flex-end;
}}

.message-bubble {{
  max-width: min(680px, 86%);
  border-radius: 8px;
  padding: .85rem 1rem;
  line-height: 1.5;
  box-shadow: 0 1px 2px rgba(17,24,39,.05);
}}

.message-bubble.user {{
  background: var(--primary);
  color: white;
}}

.message-bubble.assistant {{
  background: var(--card);
  color: var(--text);
  border: 1px solid var(--border);
}}

.rich-card {{
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 1rem;
  margin: .65rem 0;
  transition: transform .15s ease, box-shadow .15s ease;
}}

.rich-card:hover {{
  transform: translateY(-1px);
  box-shadow: 0 10px 24px rgba(17,24,39,.08);
}}

.product-card {{
  display: grid;
  grid-template-columns: 112px 1fr;
  gap: 1rem;
  align-items: center;
}}

.product-image {{
  width: 112px;
  height: 112px;
  object-fit: cover;
  border-radius: 8px;
  border: 1px solid var(--border);
}}

.card-title {{
  font-size: 18px;
  font-weight: 700;
  margin: 0 0 .25rem;
}}

.meta {{
  color: var(--muted);
  font-size: 14px;
}}

.price {{
  font-size: 20px;
  font-weight: 700;
  margin-top: .4rem;
}}

.badge {{
  display: inline-flex;
  align-items: center;
  border-radius: 999px;
  padding: .2rem .55rem;
  font-size: 13px;
  font-weight: 600;
  border: 1px solid transparent;
}}

.badge.success {{ color: #166534; background: #DCFCE7; }}
.badge.warning {{ color: #92400E; background: #FEF3C7; }}
.badge.error {{ color: #991B1B; background: #FEE2E2; }}
.badge.info {{ color: #1D4ED8; background: #DBEAFE; }}

.timeline {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(110px, 1fr));
  gap: .5rem;
  margin-top: .75rem;
}}

.timeline-step {{
  border-left: 3px solid var(--border);
  padding: .2rem .6rem;
  color: var(--muted);
  font-size: 14px;
}}

.timeline-step.done {{
  border-color: var(--success);
  color: var(--text);
  font-weight: 600;
}}

.comparison-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: .75rem;
}}

.comparison-image {{
  width: 100%;
  height: 130px;
  object-fit: cover;
  border-radius: 6px;
  border: 1px solid var(--border);
  margin-bottom: 0.55rem;
}}

.suggestions {{
  display: flex;
  flex-wrap: wrap;
  gap: .45rem;
  margin-top: .75rem;
}}

/* Styled suggestion chips (buttons in columns under responses) */
.suggestions div[data-testid="stColumn"] button {{
  border: 1px solid var(--suggestion-border) !important;
  background-color: var(--suggestion-bg) !important;
  color: var(--suggestion-text) !important;
  border-radius: 999px !important;
  padding: 0.35rem 0.7rem !important;
  font-size: 13px !important;
  min-height: auto !important;
  height: auto !important;
  box-shadow: none !important;
  text-align: center !important;
  display: inline-block !important;
}}

.suggestions div[data-testid="stColumn"] button p {{
  color: var(--suggestion-text) !important;
  font-size: 13px !important;
  text-align: center !important;
}}

.suggestions div[data-testid="stColumn"] button:hover {{
  background-color: var(--suggestion-hover) !important;
  border-color: var(--accent) !important;
  transform: none !important;
  box-shadow: none !important;
}}

.suggestions div[data-testid="stColumn"] button:hover p {{
  color: var(--suggestion-text) !important;
}}

@media (max-width: 640px) {{
  .main .block-container {{ padding-left: .9rem; padding-right: .9rem; }}
  .product-card {{ grid-template-columns: 1fr; }}
  .product-image {{ width: 100%; height: 170px; }}
  .message-bubble {{ max-width: 94%; }}

  /* Stack columns vertically on mobile */
  div[data-testid="stColumn"] {{
    min-width: 100% !important;
    margin-bottom: 0.2rem !important;
  }}

  header[data-testid="stHeader"]::before {{
    font-size: 1.25rem !important;
    left: 1rem !important;
  }}
}}

/* Popover menu button styling */
div[data-testid="stPopover"] button {{
  background: var(--card) !important;
  background-color: var(--card) !important;
  color: var(--text) !important;
  border: 1px solid var(--border) !important;
  border-radius: 8px !important;
  box-shadow: none !important;
  transition: all 0.2s ease !important;
}}

div[data-testid="stPopover"] button p {{
  color: var(--text) !important;
}}

div[data-testid="stPopover"] button:hover {{
  border-color: var(--accent) !important;
  background-color: var(--background) !important;
}}

div[data-testid="stPopover"] button:hover p {{
  color: var(--accent) !important;
}}

/* Header bar background and branding */
header[data-testid="stHeader"] {{
  background-color: #0F172A !important;
  border-bottom: 1px solid #1E293B !important;
}}

header[data-testid="stHeader"]::before {{
  content: "AI Shopping Assistant";
  position: absolute;
  left: 1.5rem;
  font-weight: 700;
  font-size: 1.4rem;
  line-height: 3.75rem;
  color: #F8FAFC !important;
  font-family: Inter, sans-serif;
}}

/* Chat input bottom container spacing and background theme alignment */
div[data-testid="stBottom"],
div[data-testid="stBottom"] > div {{
  padding-bottom: 0px !important;
  background: var(--background) !important;
  background-color: var(--background) !important;
}}
</style>
"""


APP_CSS = get_css(False)
