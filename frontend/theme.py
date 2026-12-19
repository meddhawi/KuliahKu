"""Tema visual KuliahKu V3 — mendukung Light Mode (sesuai PPT) dan Dark Mode penuh."""

LOGO_SVG = (
    "<svg viewBox='0 0 28 28' width='22' height='22' xmlns='http://www.w3.org/2000/svg' aria-hidden='true'>"
    "<rect x='3' y='4' width='16' height='20' rx='3' fill='var(--kk-logo-primary)'/>"
    "<rect x='16' y='6' width='9' height='17' rx='2.5' fill='var(--kk-logo-secondary)' opacity='0.9'/>"
    "<line x1='8' y1='4' x2='8' y2='24' stroke='#EEF4EC' stroke-width='1.6' opacity='0.75'/>"
    "</svg>"
)


def hero_svg(width: int = 235, height: int = 140, align: str = "flex-end") -> str:
    return (
        f"<div style='display:flex; justify-content:{align}; align-items:center;'>"
        f"<svg viewBox='0 0 260 155' width='{width}' height='{height}' style='max-width:100%; height:auto;' xmlns='http://www.w3.org/2000/svg' aria-hidden='true'>"
        "<ellipse cx='132' cy='138' rx='112' ry='10' style='fill:var(--kk-svg-shadow);'/>"
        "<path d='M52 34 L52 46 M46 40 L58 40' stroke-width='2.4' stroke-linecap='round' style='stroke:var(--kk-svg-sparkle);'/>"
        "<path d='M40 53 L40 62 M35.5 57.5 L44.5 57.5' stroke-width='2' stroke-linecap='round' style='stroke:var(--kk-svg-sparkle);'/>"
        "<g transform='rotate(-1.5 110 120)'>"
        "<rect x='44' y='108' width='128' height='26' rx='7' fill='#234F3E' stroke-width='2.4' style='stroke:var(--kk-svg-stroke);'/>"
        "<path d='M58 112 L166 112 C163 118 163 124 166 130 L58 130 Z' style='fill:var(--kk-svg-pages);'/>"
        "<line x1='68' y1='121' x2='152' y2='121' stroke='#BCC7C0' stroke-width='2' stroke-linecap='round'/>"
        "</g>"
        "<g transform='rotate(2.2 104 94)'>"
        "<rect x='34' y='81' width='132' height='25' rx='7' fill='#F2D07D' stroke-width='2.4' style='stroke:var(--kk-svg-stroke);'/>"
        "<path d='M50 85 L159 85 C156 91 156 96 159 102 L50 102 Z' style='fill:var(--kk-svg-pages);'/>"
        "<path d='M72 81 L83 81 L83 116 L77.5 111 L72 116 Z' fill='#C95944' stroke-width='2' stroke-linejoin='round' style='stroke:var(--kk-svg-stroke);'/>"
        "</g>"
        "<g transform='rotate(-5 104 59)'>"
        "<rect x='38' y='42' width='126' height='36' rx='7' fill='#234F3E' stroke-width='2.4' style='stroke:var(--kk-svg-stroke);'/>"
        "<line x1='62' y1='42' x2='62' y2='78' stroke-width='2' style='stroke:var(--kk-svg-stroke);'/>"
        "<line x1='84' y1='54' x2='140' y2='54' stroke='#E8F0EB' stroke-width='2.6' stroke-linecap='round'/>"
        "<line x1='92' y1='64' x2='132' y2='64' stroke='#E8F0EB' stroke-width='2.6' stroke-linecap='round'/>"
        "</g>"
        "<g>"
        "<path d='M198 92 C192 78 182 65 170 61 C184 57 197 66 202 84' fill='#6D9B7E' stroke-width='2.2' stroke-linejoin='round' style='stroke:var(--kk-svg-stroke);'/>"
        "<path d='M204 92 C202 68 205 46 218 36 C220 55 216 74 206 92' fill='#81AE8F' stroke-width='2.2' stroke-linejoin='round' style='stroke:var(--kk-svg-stroke);'/>"
        "<path d='M208 92 C216 74 228 60 242 58 C236 74 225 87 210 94' fill='#5D8C70' stroke-width='2.2' stroke-linejoin='round' style='stroke:var(--kk-svg-stroke);'/>"
        "<path d='M180 92 L228 92 L221 135 L187 135 Z' fill='#F2CF7E' stroke-width='2.4' stroke-linejoin='round' style='stroke:var(--kk-svg-stroke);'/>"
        "<rect x='176' y='88' width='56' height='9' rx='3.5' fill='#F6D993' stroke-width='2.4' style='stroke:var(--kk-svg-stroke);'/>"
        "</g>"
        "</svg>"
        "</div>"
    )


_LIGHT_VARS = """
  --kk-scheme: light;
  --kk-bg: #FFFFFF;
  --st-background-color: #FFFFFF;
  --st-secondary-background-color: #F5F8F4;
  --st-text-color: #1F2924;
  --st-primary-color: #1D4B3B;
  --kk-surface: #FFFFFF;
  --kk-surface-alt: #F5F8F4;
  --kk-surface-hover: #F2F6F1;
  --kk-input-bg: #FFFFFF;
  --kk-input-border: #D5DDD6;
  --kk-focus-ring: rgba(29, 75, 59, 0.14);
  --kk-placeholder: #7D8982;
  --kk-sage: #EEF4EC;
  --kk-sage-border: #DFE8DC;
  --kk-forest: #1D4B3B;
  --kk-forest-hover: #14362A;
  --kk-link: #1D4B3B;
  --kk-logo-primary: #1D4B3B;
  --kk-logo-secondary: #2F6E56;
  --kk-heading: #1B2822;
  --kk-text: #1F2924;
  --kk-muted: #5F6D65;
  --kk-border: #E5E9E4;
  --kk-track: #E8ECE7;
  --kk-pill-active: #EAF1E9;
  --kk-pill-active-text: #1D4B3B;
  --kk-nav-idle: #3D4B44;
  --kk-btn-bg: #FFFFFF;
  --kk-btn-border: #D9DFD8;
  --kk-btn-text: #24332C;
  --kk-btn-hover: #F4F7F3;
  --kk-todo-bg: #F4F5F4;
  --kk-todo-border: #E2E5E2;
  --kk-todo-text: #3B4640;
  --kk-prog-bg: #FCF3E3;
  --kk-prog-border: #EEDCB9;
  --kk-prog-text: #8C5F15;
  --kk-done-bg: #EAF3EE;
  --kk-done-border: #C9DEC9;
  --kk-done-text: #1D5E3C;
  --kk-danger: #B44332;
  --kk-danger-hover-bg: #FDF1EF;
  --kk-danger-hover-text: #932E1F;
  --kk-late-bg: #FDF0ED;
  --kk-late-border: #F0C9C2;
  --kk-late-text: #A63A2B;
  --kk-chip-bg: #F4F6F4;
  --kk-chip-border: #E2E6E2;
  --kk-chip-text: #546159;
  --kk-notice-bg: #F6F9F5;
  --kk-notice-border: #E1E9DE;
  --kk-notice-text: #46574E;
  --kk-note-bg: #FAF9F3;
  --kk-note-border: #EAE6D9;
  --kk-note-text: #2B3831;
  --kk-ref-bg: #F5F8F4;
  --kk-ref-text: #2D3B34;
  --kk-quote-border: #2F7A57;
  --kk-mark-bg: #F8EDB6;
  --kk-mark-text: #1F2823;
  --kk-sheet-bg: #FAF9F3;
  --kk-sheet-border: #E7E3D2;
  --kk-toggle-track: #CFD8D1;
  --kk-shadow: 0 18px 42px rgba(17, 30, 24, 0.14);
  --kk-svg-shadow: #DDE7D9;
  --kk-svg-stroke: #18382B;
  --kk-svg-pages: #FFFFFF;
  --kk-svg-sparkle: #B7832F;
  --kk-github-filter: none;
"""

_DARK_VARS = """
  --kk-scheme: dark;
  --kk-bg: #111815;
  --st-background-color: #111815;
  --st-secondary-background-color: #18221D;
  --st-text-color: #E2ECE6;
  --st-primary-color: #2D6A4F;
  --kk-surface: #18221D;
  --kk-surface-alt: #1E2A24;
  --kk-surface-hover: #213029;
  --kk-input-bg: #141D19;
  --kk-input-border: #33463D;
  --kk-focus-ring: rgba(90, 168, 130, 0.24);
  --kk-placeholder: #8DA397;
  --kk-sage: #1A2B23;
  --kk-sage-border: #284035;
  --kk-forest: #2D6A4F;
  --kk-forest-hover: #388262;
  --kk-link: #8BD0AC;
  --kk-logo-primary: #3D8B68;
  --kk-logo-secondary: #68B48F;
  --kk-heading: #EDF4F0;
  --kk-text: #E2ECE6;
  --kk-muted: #9AB0A3;
  --kk-border: #28362F;
  --kk-track: #26342D;
  --kk-pill-active: #21382D;
  --kk-pill-active-text: #A5DFC0;
  --kk-nav-idle: #B7C8BE;
  --kk-btn-bg: #1C2722;
  --kk-btn-border: #314239;
  --kk-btn-text: #E2ECE6;
  --kk-btn-hover: #25342D;
  --kk-todo-bg: #202B26;
  --kk-todo-border: #324139;
  --kk-todo-text: #CAD7CF;
  --kk-prog-bg: #352A18;
  --kk-prog-border: #5A4420;
  --kk-prog-text: #F2C97D;
  --kk-done-bg: #183126;
  --kk-done-border: #2B5642;
  --kk-done-text: #8ED7B2;
  --kk-danger: #EC8473;
  --kk-danger-hover-bg: #3B211D;
  --kk-danger-hover-text: #FFB0A3;
  --kk-late-bg: #38201C;
  --kk-late-border: #63342C;
  --kk-late-text: #F49D8F;
  --kk-chip-bg: #212E28;
  --kk-chip-border: #33453C;
  --kk-chip-text: #AFC1B7;
  --kk-notice-bg: #182620;
  --kk-notice-border: #2A3F35;
  --kk-notice-text: #B8CBC0;
  --kk-note-bg: #1D2621;
  --kk-note-border: #314038;
  --kk-note-text: #DAE5DE;
  --kk-ref-bg: #1C2822;
  --kk-ref-text: #DAE5DE;
  --kk-quote-border: #5AA882;
  --kk-mark-bg: #5D4D20;
  --kk-mark-text: #FBF1CB;
  --kk-sheet-bg: #1E2520;
  --kk-sheet-border: #344139;
  --kk-toggle-track: #34463D;
  --kk-shadow: 0 20px 50px rgba(0, 0, 0, 0.55);
  --kk-svg-shadow: #263B31;
  --kk-svg-stroke: #0E1713;
  --kk-svg-pages: #E5ECE8;
  --kk-svg-sparkle: #E0B45A;
  --kk-github-filter: invert(0.92);
"""


def build_css(theme_mode: str = "system") -> str:
    if theme_mode == "dark":
        root_block = f":root {{\n{_DARK_VARS}\n}}"
    elif theme_mode == "light":
        root_block = f":root {{\n{_LIGHT_VARS}\n}}"
    else:
        root_block = (
            f":root {{\n{_LIGHT_VARS}\n}}\n"
            f"@media (prefers-color-scheme: dark) {{\n:root {{\n{_DARK_VARS}\n}}\n}}"
        )
    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,500;8..60,600&display=swap');

{root_block}

html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stBidiComponent"], [data-ssui-v2-host] {{
  --st-background-color: var(--kk-bg) !important;
  --st-secondary-background-color: var(--kk-surface-alt) !important;
  --st-text-color: var(--kk-text) !important;
  --st-primary-color: var(--kk-forest) !important;
}}

html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {{
  color-scheme: var(--kk-scheme) !important;
  background-color: var(--kk-bg) !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
  color: var(--kk-text) !important;
}}

.stApp p, .stApp label, .stApp span, .stApp li, .stApp [data-testid="stCaptionContainer"] {{
  color: inherit;
}}

.stApp [data-testid="stCaptionContainer"] p,
.stApp [data-testid="stCaptionContainer"] {{
  color: var(--kk-muted) !important;
}}

header[data-testid="stHeader"],
#MainMenu,
footer,
div[data-testid="stToolbar"],
div[data-testid="stDecoration"],
[data-testid="stHeaderActionElements"] {{
  display: none !important;
}}

.block-container,
[data-testid="stMainBlockContainer"] {{
  max-width: 1100px !important;
  padding-top: 1.55rem !important;
  padding-bottom: 2.2rem !important;
  padding-left: 1.5rem !important;
  padding-right: 1.5rem !important;
}}

/* Typography (high specificity so Streamlit default font never overrides serif headings) */
.stApp .kk-hero-title,
.stApp .kk-page-title,
.stApp .kk-section-title,
.stApp .kk-pct-num,
.stApp .kk-source-title,
[role="dialog"] .kk-page-title,
[role="dialog"] .kk-source-title {{
  font-family: 'Source Serif 4', Georgia, serif !important;
  color: var(--kk-heading) !important;
}}

.kk-brand {{
  display: flex;
  align-items: center;
  gap: 9px;
  font-weight: 700;
  font-size: 1.02rem;
  color: var(--kk-heading);
  white-space: nowrap;
}}

.kk-env-tag {{
  text-align: right;
  font-size: 0.67rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  color: var(--kk-muted);
  text-transform: uppercase;
  white-space: nowrap;
}}

.kk-divider {{
  height: 1px;
  background: var(--kk-border);
  margin: 0.5rem 0 1.35rem 0;
}}

/* Hero Banner */
.st-key-hero_card {{
  background: var(--kk-sage) !important;
  border: 1px solid var(--kk-sage-border) !important;
  border-radius: 16px !important;
  padding: 1.45rem 1.85rem !important;
  margin-bottom: 1.35rem !important;
}}

.kk-hero-eyebrow {{
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  color: var(--kk-muted);
  text-transform: uppercase;
  margin-bottom: 0.35rem;
}}

.stApp .kk-hero-title {{
  font-size: 2.38rem !important;
  font-weight: 500 !important;
  line-height: 1.1 !important;
  margin: 0 0 0.42rem 0 !important;
}}

.kk-hero-sub {{
  font-size: 0.9rem;
  color: var(--kk-muted);
  margin: 0 0 0.5rem 0;
}}

.stApp .kk-page-title,
[role="dialog"] .kk-page-title {{
  font-size: 2.08rem !important;
  font-weight: 500 !important;
  line-height: 1.15 !important;
  margin: 0 0 0.22rem 0 !important;
}}

.kk-page-sub {{
  font-size: 0.88rem;
  color: var(--kk-muted);
  margin: 0 0 0.7rem 0;
}}

.stApp .kk-section-title {{
  font-size: 1.3rem !important;
  font-weight: 500 !important;
  margin: 0 !important;
}}

.kk-course-tag {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 0.75rem;
  color: var(--kk-muted);
  font-weight: 500;
  margin-bottom: 1px;
}}

.kk-item-title {{
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--kk-heading);
  margin-top: 2px;
}}

.kk-muted-text {{
  color: var(--kk-muted);
}}

.kk-dot {{
  width: 7px;
  height: 7px;
  border-radius: 999px;
  display: inline-block;
  flex-shrink: 0;
}}

.kk-task-meta {{
  font-size: 0.78rem;
  color: var(--kk-muted);
  margin-top: 2px;
}}

.kk-task-meta-late {{
  color: var(--kk-late-text);
  font-weight: 500;
}}

.kk-late-chip {{
  display: inline-block;
  margin-left: 6px;
  padding: 0.08rem 0.45rem;
  border-radius: 999px;
  font-size: 0.69rem;
  font-weight: 600;
  background: var(--kk-late-bg);
  border: 1px solid var(--kk-late-border);
  color: var(--kk-late-text);
}}

.kk-meta-chip {{
  display: inline-block;
  padding: 0.08rem 0.45rem;
  border-radius: 999px;
  font-size: 0.69rem;
  font-weight: 500;
  background: var(--kk-chip-bg);
  border: 1px solid var(--kk-chip-border);
  color: var(--kk-chip-text);
  margin-left: 6px;
}}

/* Cards (subtle border matching PPT, works on Streamlit 1.4x–1.68) */
div[data-testid="stVerticalBlockBorderWrapper"],
div[data-testid="stLayoutWrapper"] div[style*="border"],
.stApp [data-testid="stVerticalBlock"][style*="border"] {{
  border-color: var(--kk-border) !important;
  border-radius: 12px !important;
  background-color: var(--kk-surface) !important;
}}

div[data-testid="stVerticalBlockBorderWrapper"] > div {{
  border-color: var(--kk-border) !important;
}}

/* Modal Dialogs & Overlays (Streamlit 1.68 React Aria <section role="dialog"> + BaseWeb fallback) */
div[data-testid="stModal"],
div[data-testid="stDialog"],
div[data-baseweb="modal"] {{
  color-scheme: var(--kk-scheme) !important;
}}

div[data-testid="stDialog"] > div,
div[data-testid="stDialog"] [role="dialog"],
section[role="dialog"],
div[role="dialog"] {{
  color-scheme: var(--kk-scheme) !important;
  background-color: var(--kk-surface) !important;
  color: var(--kk-text) !important;
  border-color: var(--kk-border) !important;
}}

div[data-testid="stDialog"] > div,
div[data-baseweb="modal"] div[role="dialog"] {{
  border: 1px solid var(--kk-border) !important;
  border-radius: 16px !important;
  box-shadow: var(--kk-shadow) !important;
}}

[role="dialog"] h1,
[role="dialog"] h2,
[role="dialog"] h3,
[role="dialog"] [data-testid="stHeadingWithActionElements"],
[role="dialog"] [data-testid="stHeading"],
[role="dialog"] [data-testid="stDialogTitle"],
div[data-testid="stDialog"] header,
div[data-testid="stDialog"] h1,
div[data-testid="stDialog"] h2,
div[data-testid="stDialog"] h3 {{
  font-family: 'Source Serif 4', Georgia, serif !important;
  color: var(--kk-heading) !important;
}}

[role="dialog"] label,
[role="dialog"] p,
[role="dialog"] [data-testid="stWidgetLabel"],
[role="dialog"] [data-testid="stWidgetLabel"] p,
[role="dialog"] [data-testid="stMarkdownContainer"] p,
div[data-testid="stDialog"] label,
div[data-testid="stDialog"] [data-testid="stWidgetLabel"] {{
  color: var(--kk-text) !important;
}}

[role="dialog"] .kk-muted-text {{
  color: var(--kk-muted) !important;
}}

[role="dialog"] .kk-status-todo {{
  color: var(--kk-todo-text) !important;
}}

[role="dialog"] .kk-status-progress {{
  color: var(--kk-prog-text) !important;
}}

[role="dialog"] .kk-status-done {{
  color: var(--kk-done-text) !important;
}}

[role="dialog"] .kk-late-chip {{
  color: var(--kk-late-text) !important;
}}

[role="dialog"] .kk-source-highlight {{
  color: var(--kk-mark-text) !important;
}}

[role="dialog"] [data-testid="stCaptionContainer"],
[role="dialog"] [data-testid="stCaptionContainer"] p,
div[data-testid="stDialog"] [data-testid="stCaptionContainer"],
div[data-testid="stDialog"] [data-testid="stCaptionContainer"] p {{
  color: var(--kk-muted) !important;
}}

[role="dialog"] button[aria-label="Close"],
div[data-testid="stDialog"] button[aria-label="Close"] {{
  background: transparent !important;
  border: none !important;
  color: var(--kk-muted) !important;
}}

[role="dialog"] button[aria-label="Close"]:hover,
div[data-testid="stDialog"] button[aria-label="Close"]:hover {{
  background: var(--kk-surface-hover) !important;
  color: var(--kk-heading) !important;
}}

[role="dialog"] button[aria-label="Close"] svg,
div[data-testid="stDialog"] button[aria-label="Close"] svg {{
  color: var(--kk-muted) !important;
  fill: currentColor !important;
}}

/* Popovers & Dropdown Menus (mounted on body/portal outside .stApp!) */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] > div > div,
ul[data-baseweb="menu"],
ul[role="listbox"],
div[role="listbox"],
div[data-testid="stPopoverBody"],
div[data-testid="stSelectboxVirtualDropdown"],
div[data-testid="stDateInputCalendar"] {{
  color-scheme: var(--kk-scheme) !important;
  background-color: var(--kk-surface) !important;
  color: var(--kk-text) !important;
  border-color: var(--kk-border) !important;
}}

div[data-baseweb="popover"],
div[data-testid="stPopoverBody"],
div[data-testid="stSelectboxVirtualDropdown"],
div[data-testid="stDateInputCalendar"] {{
  border: 1px solid var(--kk-border) !important;
  border-radius: 10px !important;
  box-shadow: var(--kk-shadow) !important;
}}

div[data-testid="stPopoverBody"] p,
div[data-testid="stPopoverBody"] span,
div[data-testid="stPopoverBody"] [data-testid="stCaptionContainer"],
div[data-testid="stPopoverBody"] [data-testid="stCaptionContainer"] p {{
  color: var(--kk-muted) !important;
}}

li[role="option"],
div[role="option"],
div[data-baseweb="menu"] li,
div[data-testid="stSelectboxVirtualDropdown"] [role="option"] {{
  background-color: var(--kk-surface) !important;
  color: var(--kk-text) !important;
}}

div[data-testid="stSelectboxVirtualDropdown"] [data-item-hl] {{
  color: inherit !important;
}}

li[role="option"]:hover,
li[role="option"][aria-selected="true"],
div[role="option"]:hover,
div[role="option"][data-focused="true"],
div[role="option"][aria-selected="true"],
div[role="option"][data-selected="true"],
div[data-baseweb="menu"] li:hover,
div[data-testid="stSelectboxVirtualDropdown"] [role="option"]:hover,
div[data-testid="stSelectboxVirtualDropdown"] [role="option"][data-focused="true"],
div[data-testid="stSelectboxVirtualDropdown"] [role="option"][aria-selected="true"] {{
  background-color: var(--kk-pill-active) !important;
  color: var(--kk-pill-active-text) !important;
}}

/* Hide Streamlit chrome and empty style containers so no top gap appears */
div[data-testid="stElementContainer"]:has(style),
div[data-testid="stMarkdownContainer"]:has(style) {{
  margin: 0 !important;
  padding: 0 !important;
  height: 0 !important;
  min-height: 0 !important;
  overflow: hidden !important;
}}

/* Forms (subtle border on dark & light; login form remains borderless) */
div[data-testid="stForm"] {{
  background-color: var(--kk-surface) !important;
  border-color: var(--kk-border) !important;
  border-radius: 12px !important;
}}

.st-key-login_right_panel div[data-testid="stForm"] {{
  background-color: transparent !important;
  border: none !important;
}}

/* Inputs, Textareas, Selectboxes, NumberInput, Date/Time Pickers (Streamlit 1.68 React Aria + BaseWeb fallback) */
div[data-testid="stTextInputRootElement"],
div[data-testid="stTextAreaRootElement"],
div[data-testid="stNumberInputContainer"],
div[data-testid="stDateInputField"],
div[data-testid="stTimeInputTimeDisplay"],
div[data-testid="stSelectbox"] div[role="group"],
div[data-testid="stSelectbox"] div:has(> input[role="combobox"]),
div[data-baseweb="input"],
div[data-baseweb="input"] > div,
div[data-baseweb="base-input"],
div[data-baseweb="textarea"],
div[data-baseweb="textarea"] > div,
div[data-baseweb="select"] > div {{
  color-scheme: var(--kk-scheme) !important;
  background-color: var(--kk-input-bg) !important;
  border-color: var(--kk-input-border) !important;
  color: var(--kk-text) !important;
  border-radius: 10px !important;
}}

div[data-testid="stTextInputRootElement"] > div,
div[data-testid="stTextAreaRootElement"] > textarea,
div[data-baseweb="base-input"] > input,
div[data-baseweb="input"] > input {{
  background-color: transparent !important;
}}

div[data-testid="stTextInputRootElement"]:focus-within,
div[data-testid="stTextAreaRootElement"]:focus-within,
div[data-testid="stNumberInputContainer"]:focus-within,
div[data-testid="stDateInputField"]:focus-within,
div[data-testid="stTimeInputTimeDisplay"]:focus-within,
div[data-testid="stSelectbox"] div:has(> input[role="combobox"]):focus-within,
div[data-baseweb="input"]:focus-within,
div[data-baseweb="textarea"]:focus-within {{
  border-color: var(--kk-forest) !important;
  box-shadow: 0 0 0 3px var(--kk-focus-ring) !important;
}}

input[data-testid="stTextInputField"],
input[data-testid="stNumberInputField"],
div[data-testid="stTextAreaRootElement"] textarea,
div[data-testid="stSelectbox"] input,
div[data-testid="stDateInputField"] input,
div[data-testid="stDateInputField"] span,
div[data-testid="stTimeInputTimeDisplay"] span,
div[data-testid="stTimeInputTimeDisplay"] input,
div[data-baseweb="input"] input,
div[data-baseweb="base-input"] input,
div[data-baseweb="textarea"] textarea,
div[data-baseweb="select"] input,
div[data-baseweb="select"] span,
div[data-baseweb="select"] div {{
  background-color: transparent !important;
  color: var(--kk-text) !important;
  -webkit-text-fill-color: var(--kk-text) !important;
  caret-color: var(--kk-text) !important;
}}

/* Input action buttons (password eye, clear button, select chevron, number +/-) */
div[data-testid="stTextInputRootElement"] button,
div[data-testid="stSelectbox"] button,
div[data-testid="stNumberInputContainer"] button,
div[data-testid="stDateInputField"] button,
div[data-testid="stTimeInputTimeDisplay"] button,
div[data-baseweb="input"] button {{
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  color: var(--kk-muted) !important;
}}

div[data-testid="stNumberInputContainer"] button:hover,
div[data-testid="stTextInputRootElement"] button:hover,
div[data-testid="stSelectbox"] button:hover,
div[data-testid="stDateInputField"] button:hover {{
  background: var(--kk-surface-hover) !important;
  color: var(--kk-heading) !important;
}}

input[data-testid="stTextInputField"]::placeholder,
input[data-testid="stNumberInputField"]::placeholder,
div[data-testid="stTextAreaRootElement"] textarea::placeholder,
div[data-testid="stSelectbox"] input::placeholder,
div[data-baseweb="input"] input::placeholder,
div[data-baseweb="textarea"] textarea::placeholder {{
  color: var(--kk-placeholder) !important;
  -webkit-text-fill-color: var(--kk-placeholder) !important;
  opacity: 1 !important;
}}

div[data-testid="stSelectbox"] svg,
div[data-testid="stTextInputRootElement"] svg,
div[data-testid="stNumberInputContainer"] svg,
div[data-testid="stDateInputField"] svg,
div[data-testid="stTimeInputTimeDisplay"] svg,
div[data-baseweb="select"] svg,
div[data-baseweb="input"] svg {{
  fill: currentColor !important;
  color: var(--kk-muted) !important;
}}

/* Calendar popover */
div[data-baseweb="calendar"],
div[data-testid="stDateInputCalendar"] {{
  background-color: var(--kk-surface) !important;
  color: var(--kk-text) !important;
}}

div[data-baseweb="calendar"] button,
div[data-testid="stDateInputCalendar"] button,
div[data-testid="stDateInputCalendar"] td,
div[data-testid="stDateInputCalendar"] th,
div[data-testid="stDateInputCalendar"] span {{
  color: var(--kk-text) !important;
}}

div[data-testid="stDateInputCalendar"] [aria-selected="true"],
div[data-testid="stDateInputCalendar"] [data-selected="true"] {{
  background-color: var(--kk-forest) !important;
  color: #FFFFFF !important;
}}

/* Toggle switch & Checkbox (Streamlit 1.68 uses stCheckbox for both) */
div[data-testid="stToggle"] label > div:first-child {{
  background-color: var(--kk-toggle-track) !important;
}}

div[data-testid="stToggle"] input:checked + div,
div[data-testid="stToggle"] [aria-checked="true"] {{
  background-color: var(--kk-forest) !important;
}}

label[data-testid="stCheckbox"] {{
  color: var(--kk-text) !important;
}}

label[data-testid="stCheckbox"][data-selected="true"] > div > div:first-child,
[data-testid="stCheckbox"][data-selected="true"] > span:first-child {{
  background-color: var(--kk-forest) !important;
  border-color: var(--kk-forest) !important;
}}

/* File uploader */
section[data-testid="stFileUploaderDropzone"],
div[data-testid="stFileUploaderDropzone"] {{
  background-color: var(--kk-surface-alt) !important;
  border: 1px dashed var(--kk-input-border) !important;
  color: var(--kk-text) !important;
  border-radius: 10px !important;
}}

section[data-testid="stFileUploaderDropzone"] span,
section[data-testid="stFileUploaderDropzone"] small,
div[data-testid="stFileUploaderDropzoneInstructions"] span,
div[data-testid="stFileUploaderDropzoneInstructions"] small {{
  color: var(--kk-muted) !important;
}}

section[data-testid="stFileUploaderDropzone"] button {{
  background: var(--kk-btn-bg) !important;
  border: 1px solid var(--kk-btn-border) !important;
  color: var(--kk-btn-text) !important;
}}

/* Expander (Streamlit 1.68 summary + stExpanderDetails) */
div[data-testid="stExpander"],
div[data-testid="stExpander"] details,
div[data-testid="stExpander"] summary,
div[data-testid="stExpanderDetails"] {{
  background-color: var(--kk-surface) !important;
  border-color: var(--kk-border) !important;
  color: var(--kk-heading) !important;
  border-radius: 10px !important;
}}

div[data-testid="stExpander"] summary:hover {{
  background-color: var(--kk-surface-hover) !important;
}}

div[data-testid="stExpander"] summary svg {{
  color: var(--kk-muted) !important;
  fill: currentColor !important;
}}

/* Alerts (st.info / st.warning / st.error / st.success) readable in both light & dark */
div[data-testid="stAlert"] {{
  border-radius: 10px !important;
}}

div[data-testid="stAlertContainer"] {{
  background-color: var(--kk-notice-bg) !important;
  border: 1px solid var(--kk-notice-border) !important;
  color: var(--kk-text) !important;
  border-radius: 10px !important;
}}

div[data-testid="stAlertContainer"] p,
div[data-testid="stAlertContainer"] span {{
  color: var(--kk-text) !important;
}}

/* Link button (st.link_button) */
div[data-testid="stLinkButton"] a,
a[data-testid^="stBaseLinkButton-"] {{
  border-radius: 9px !important;
  font-size: 0.84rem !important;
  font-weight: 500 !important;
  border: 1px solid var(--kk-btn-border) !important;
  background: var(--kk-btn-bg) !important;
  color: var(--kk-link) !important;
  text-decoration: none !important;
}}

div[data-testid="stLinkButton"] a:hover,
a[data-testid^="stBaseLinkButton-"]:hover {{
  background: var(--kk-btn-hover) !important;
  border-color: var(--kk-input-border) !important;
}}

div[data-testid="stLinkButton"] a p,
a[data-testid^="stBaseLinkButton-"] p {{
  color: var(--kk-link) !important;
}}

/* Toast notifications (Sonner/shadcn style, anchored bottom-right away from topbar pills) */
div[data-testid="stToastContainer"] {{
  top: auto !important;
  bottom: 22px !important;
  right: 24px !important;
  left: auto !important;
  gap: 8px !important;
  z-index: 90 !important;
}}

div[data-testid="stToast"] {{
  background-color: var(--kk-surface) !important;
  color: var(--kk-heading) !important;
  border: 1px solid var(--kk-border) !important;
  border-radius: 12px !important;
  padding: 10px 14px !important;
  min-height: 44px !important;
  width: auto !important;
  min-width: 220px !important;
  max-width: 340px !important;
  box-shadow: 0 10px 28px rgba(17, 30, 24, 0.12) !important;
  display: flex !important;
  align-items: center !important;
  gap: 10px !important;
}}

div[data-testid="stToastDynamicIcon"],
div[data-testid="stToastDynamicIcon"] span {{
  color: var(--kk-link) !important;
  font-size: 1.05rem !important;
  display: inline-flex !important;
  align-items: center !important;
  line-height: 1 !important;
}}

div[data-testid="stToastText"],
div[data-testid="stToastText"] p {{
  color: var(--kk-heading) !important;
  font-size: 0.83rem !important;
  font-weight: 500 !important;
  line-height: 1.35 !important;
  margin: 0 !important;
}}

div[data-testid="stToast"] button {{
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  color: var(--kk-muted) !important;
  opacity: 0.55 !important;
  width: 22px !important;
  height: 22px !important;
  min-height: 22px !important;
  padding: 0 !important;
  border-radius: 999px !important;
  margin-left: auto !important;
  transition: opacity 0.15s ease, background-color 0.15s ease !important;
}}

div[data-testid="stToast"] button:hover {{
  opacity: 1 !important;
  background: var(--kk-surface-alt) !important;
  color: var(--kk-heading) !important;
}}

div[data-testid="stAlert"] {{
  border-radius: 10px !important;
}}

/* Buttons (use :where() so base rules stay low-specificity and never clobber custom pills/toggles/links) */
div[data-testid="stButton"] > button:where(:not([kind="primary"]):not([kind="tertiary"]):not([data-testid*="primary"]):not([data-testid*="tertiary"])),
div[data-testid="stFormSubmitButton"] > button:where(:not([kind="primary"]):not([kind="tertiary"]):not([data-testid*="primary"]):not([data-testid*="tertiary"])),
div[data-testid="stPopover"] button,
[data-testid="stPopoverButton"],
[role="dialog"] div[data-testid="stButton"] > button:where(:not([kind="primary"]):not([kind="tertiary"]):not([data-testid*="primary"]):not([data-testid*="tertiary"])),
[role="dialog"] div[data-testid="stFormSubmitButton"] > button:where(:not([kind="primary"]):not([kind="tertiary"]):not([data-testid*="primary"]):not([data-testid*="tertiary"])) {{
  border-radius: 9px !important;
  font-size: 0.84rem !important;
  font-weight: 500 !important;
  min-height: 2.15rem !important;
  padding: 0.3rem 0.72rem !important;
  border: 1px solid var(--kk-btn-border) !important;
  background: var(--kk-btn-bg) !important;
  color: var(--kk-btn-text) !important;
  white-space: nowrap !important;
  box-shadow: none !important;
}}

div[data-testid="stPopover"] button p,
div[data-testid="stPopover"] button span,
div[data-testid="stPopover"] button svg,
[data-testid="stPopoverButton"] p,
[data-testid="stPopoverButton"] span,
[data-testid="stPopoverButton"] svg,
div[data-testid="stFormSubmitButton"] > button:where(:not([kind="primary"]):not([kind="tertiary"]):not([data-testid*="primary"]):not([data-testid*="tertiary"])) p {{
  color: var(--kk-btn-text) !important;
  white-space: nowrap !important;
}}

div[data-testid="stButton"] > button:where(:not([kind="primary"]):not([kind="tertiary"]):not([data-testid*="primary"]):not([data-testid*="tertiary"])):hover,
div[data-testid="stFormSubmitButton"] > button:where(:not([kind="primary"]):not([kind="tertiary"]):not([data-testid*="primary"]):not([data-testid*="tertiary"])):hover,
div[data-testid="stPopover"] button:hover,
[data-testid="stPopoverButton"]:hover,
[role="dialog"] div[data-testid="stButton"] > button:where(:not([kind="primary"]):not([kind="tertiary"]):not([data-testid*="primary"]):not([data-testid*="tertiary"])):hover,
[role="dialog"] div[data-testid="stFormSubmitButton"] > button:where(:not([kind="primary"]):not([kind="tertiary"]):not([data-testid*="primary"]):not([data-testid*="tertiary"])):hover {{
  background: var(--kk-btn-hover) !important;
  border-color: var(--kk-input-border) !important;
  color: var(--kk-heading) !important;
}}

div[data-testid="stButton"] > button[kind="primary"],
div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"],
div[data-testid="stFormSubmitButton"] > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button[data-testid="stBaseButton-primaryFormSubmit"],
[role="dialog"] div[data-testid="stButton"] > button[kind="primary"],
[role="dialog"] div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"],
[role="dialog"] div[data-testid="stFormSubmitButton"] > button[kind="primary"],
[role="dialog"] div[data-testid="stFormSubmitButton"] > button[data-testid="stBaseButton-primaryFormSubmit"] {{
  border-radius: 10px !important;
  min-height: 2.25rem !important;
  padding: 0.38rem 0.95rem !important;
  background: var(--kk-forest) !important;
  border: 1px solid var(--kk-forest) !important;
  color: #FFFFFF !important;
  font-weight: 600 !important;
  font-size: 0.86rem !important;
  box-shadow: none !important;
}}

div[data-testid="stButton"] > button[kind="primary"] p,
div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"] p,
div[data-testid="stFormSubmitButton"] > button[kind="primary"] p,
div[data-testid="stFormSubmitButton"] > button[data-testid="stBaseButton-primaryFormSubmit"] p,
[role="dialog"] div[data-testid="stButton"] > button[kind="primary"] p,
[role="dialog"] div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"] p,
[role="dialog"] div[data-testid="stFormSubmitButton"] > button[kind="primary"] p,
[role="dialog"] div[data-testid="stFormSubmitButton"] > button[data-testid="stBaseButton-primaryFormSubmit"] p {{
  color: #FFFFFF !important;
  font-weight: 600 !important;
}}

div[data-testid="stButton"] > button[kind="primary"]:hover,
div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"]:hover,
div[data-testid="stFormSubmitButton"] > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button[data-testid="stBaseButton-primaryFormSubmit"]:hover,
[role="dialog"] div[data-testid="stButton"] > button[kind="primary"]:hover,
[role="dialog"] div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"]:hover,
[role="dialog"] div[data-testid="stFormSubmitButton"] > button[kind="primary"]:hover,
[role="dialog"] div[data-testid="stFormSubmitButton"] > button[data-testid="stBaseButton-primaryFormSubmit"]:hover {{
  background: var(--kk-forest-hover) !important;
  border-color: var(--kk-forest-hover) !important;
  color: #FFFFFF !important;
}}

div[data-testid="stButton"] > button[kind="tertiary"],
div[data-testid="stButton"] > button[data-testid="stBaseButton-tertiary"],
div[data-testid="stFormSubmitButton"] > button[kind="tertiary"],
div[data-testid="stFormSubmitButton"] > button[data-testid="stBaseButton-tertiaryFormSubmit"] {{
  border: none !important;
  background: transparent !important;
  box-shadow: none !important;
  padding: 0.1rem 0.1rem !important;
  min-height: 1.45rem !important;
  color: var(--kk-link) !important;
  font-weight: 600 !important;
  font-size: 0.84rem !important;
}}

div[data-testid="stButton"] > button[kind="tertiary"] p,
div[data-testid="stButton"] > button[data-testid="stBaseButton-tertiary"] p,
div[data-testid="stFormSubmitButton"] > button[kind="tertiary"] p,
div[data-testid="stFormSubmitButton"] > button[data-testid="stBaseButton-tertiaryFormSubmit"] p {{
  color: var(--kk-link) !important;
  margin: 0 !important;
}}

div[data-testid="stButton"] > button[kind="tertiary"]:hover,
div[data-testid="stButton"] > button[data-testid="stBaseButton-tertiary"]:hover,
div[data-testid="stFormSubmitButton"] > button[kind="tertiary"]:hover,
div[data-testid="stFormSubmitButton"] > button[data-testid="stBaseButton-tertiaryFormSubmit"]:hover {{
  background: transparent !important;
  text-decoration: underline !important;
}}

/* Nav Pills */
[class*="st-key-nav_active_"] div[data-testid="stButton"] > button {{
  background: var(--kk-pill-active) !important;
  border-color: transparent !important;
  color: var(--kk-pill-active-text) !important;
  font-weight: 600 !important;
  padding: 0.28rem 0.62rem !important;
}}

[class*="st-key-nav_active_"] div[data-testid="stButton"] > button p {{
  color: var(--kk-pill-active-text) !important;
}}

[class*="st-key-nav_idle_"] div[data-testid="stButton"] > button {{
  background: transparent !important;
  border-color: transparent !important;
  color: var(--kk-nav-idle) !important;
  font-weight: 500 !important;
  padding: 0.28rem 0.62rem !important;
}}

[class*="st-key-nav_idle_"] div[data-testid="stButton"] > button p {{
  color: var(--kk-nav-idle) !important;
}}

[class*="st-key-nav_idle_"] div[data-testid="stButton"] > button:hover {{
  background: var(--kk-btn-hover) !important;
}}

/* Positioning for inline Shadow DOM Moon/Sun + Globe ID/EN pills */
.st-key-topbar_prefs_wrap {{
  display: flex !important;
  justify-content: flex-end !important;
  align-items: center !important;
  width: 100% !important;
}}

.st-key-login_prefs_bar {{
  position: fixed !important;
  top: 20px !important;
  right: 26px !important;
  z-index: 60 !important;
  width: auto !important;
  padding: 0 !important;
  margin: 0 !important;
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}}

/* Task Title Button */
[class*="st-key-task_title_"] div[data-testid="stButton"] > button {{
  border: none !important;
  background: transparent !important;
  box-shadow: none !important;
  padding: 0 !important;
  min-height: 1.35rem !important;
  justify-content: flex-start !important;
  text-align: left !important;
  white-space: normal !important;
}}

[class*="st-key-task_title_"] div[data-testid="stButton"] > button p {{
  font-weight: 600 !important;
  font-size: 0.94rem !important;
  color: var(--kk-heading) !important;
  margin: 0 !important;
}}

[class*="st-key-task_title_"] div[data-testid="stButton"] > button:hover p {{
  color: var(--kk-link) !important;
  text-decoration: underline !important;
}}

/* Danger Text / Popover Button */
[class*="st-key-danger_"] div[data-testid="stButton"] > button,
[class*="st-key-danger_"] div[data-testid="stPopover"] button,
[class*="st-key-danger_"] [data-testid="stPopoverButton"] {{
  border: 1px solid var(--kk-late-border) !important;
  background: transparent !important;
  box-shadow: none !important;
  padding: 0.22rem 0.52rem !important;
  min-height: 2rem !important;
  color: var(--kk-danger) !important;
  font-weight: 500 !important;
  white-space: nowrap !important;
}}

[class*="st-key-danger_"] div[data-testid="stButton"] > button p,
[class*="st-key-danger_"] div[data-testid="stPopover"] button p,
[class*="st-key-danger_"] div[data-testid="stPopover"] button span,
[class*="st-key-danger_"] div[data-testid="stPopover"] button svg,
[class*="st-key-danger_"] [data-testid="stPopoverButton"] p,
[class*="st-key-danger_"] [data-testid="stPopoverButton"] span,
[class*="st-key-danger_"] [data-testid="stPopoverButton"] svg {{
  color: var(--kk-danger) !important;
  white-space: nowrap !important;
}}

[class*="st-key-danger_"] div[data-testid="stButton"] > button:hover,
[class*="st-key-danger_"] div[data-testid="stPopover"] button:hover,
[class*="st-key-danger_"] [data-testid="stPopoverButton"]:hover {{
  background: var(--kk-danger-hover-bg) !important;
  color: var(--kk-danger-hover-text) !important;
}}

/* Status Tinted Selectboxes (Streamlit 1.68 React Aria + BaseWeb fallback) */
[class*="st-key-sel_progress_"] div[data-testid="stSelectbox"] div[role="group"],
[class*="st-key-sel_progress_"] div[data-testid="stSelectbox"] div:has(> input[role="combobox"]),
[class*="st-key-sel_progress_"] div[data-baseweb="select"] > div {{
  background-color: var(--kk-prog-bg) !important;
  border-color: var(--kk-prog-border) !important;
}}
[class*="st-key-sel_progress_"] div[data-testid="stSelectbox"] input,
[class*="st-key-sel_progress_"] div[data-baseweb="select"] span,
[class*="st-key-sel_progress_"] div[data-baseweb="select"] div,
[class*="st-key-sel_progress_"] div[data-baseweb="select"] input {{
  color: var(--kk-prog-text) !important;
  -webkit-text-fill-color: var(--kk-prog-text) !important;
  font-weight: 600 !important;
}}
[class*="st-key-sel_progress_"] div[data-testid="stSelectbox"] svg,
[class*="st-key-sel_progress_"] div[data-baseweb="select"] svg {{
  fill: currentColor !important;
  color: var(--kk-prog-text) !important;
}}

[class*="st-key-sel_todo_"] div[data-testid="stSelectbox"] div[role="group"],
[class*="st-key-sel_todo_"] div[data-testid="stSelectbox"] div:has(> input[role="combobox"]),
[class*="st-key-sel_todo_"] div[data-baseweb="select"] > div {{
  background-color: var(--kk-todo-bg) !important;
  border-color: var(--kk-todo-border) !important;
}}
[class*="st-key-sel_todo_"] div[data-testid="stSelectbox"] input,
[class*="st-key-sel_todo_"] div[data-baseweb="select"] span,
[class*="st-key-sel_todo_"] div[data-baseweb="select"] div,
[class*="st-key-sel_todo_"] div[data-baseweb="select"] input {{
  color: var(--kk-todo-text) !important;
  -webkit-text-fill-color: var(--kk-todo-text) !important;
  font-weight: 500 !important;
}}
[class*="st-key-sel_todo_"] div[data-testid="stSelectbox"] svg,
[class*="st-key-sel_todo_"] div[data-baseweb="select"] svg {{
  fill: currentColor !important;
  color: var(--kk-todo-text) !important;
}}

[class*="st-key-sel_done_"] div[data-testid="stSelectbox"] div[role="group"],
[class*="st-key-sel_done_"] div[data-testid="stSelectbox"] div:has(> input[role="combobox"]),
[class*="st-key-sel_done_"] div[data-baseweb="select"] > div {{
  background-color: var(--kk-done-bg) !important;
  border-color: var(--kk-done-border) !important;
}}
[class*="st-key-sel_done_"] div[data-testid="stSelectbox"] input,
[class*="st-key-sel_done_"] div[data-baseweb="select"] span,
[class*="st-key-sel_done_"] div[data-baseweb="select"] div,
[class*="st-key-sel_done_"] div[data-baseweb="select"] input {{
  color: var(--kk-done-text) !important;
  -webkit-text-fill-color: var(--kk-done-text) !important;
  font-weight: 600 !important;
}}
[class*="st-key-sel_done_"] div[data-testid="stSelectbox"] svg,
[class*="st-key-sel_done_"] div[data-baseweb="select"] svg {{
  fill: currentColor !important;
  color: var(--kk-done-text) !important;
}}

div[data-testid="stSelectbox"] div[role="group"],
div[data-testid="stSelectbox"] div:has(> input[role="combobox"]),
div[data-baseweb="select"] > div {{
  font-size: 0.83rem !important;
  min-height: 2.15rem !important;
}}

/* Progress Card */
.kk-pct-row {{
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  margin-bottom: 0.45rem;
}}

.stApp .kk-pct-num {{
  font-size: 1.85rem !important;
  font-weight: 500 !important;
  line-height: 1 !important;
}}

.kk-pct-meta {{
  font-size: 0.78rem;
  color: var(--kk-muted);
}}

.kk-overdue-note {{
  font-size: 0.75rem;
  color: var(--kk-late-text);
  margin-top: 0.45rem;
  font-weight: 500;
}}

.kk-bar-track {{
  width: 100%;
  height: 6px;
  background: var(--kk-track);
  border-radius: 999px;
  overflow: hidden;
}}

.kk-bar-fill {{
  height: 100%;
  background: var(--kk-forest);
  border-radius: 999px;
}}

.kk-course-prog {{
  border-top: 1px solid var(--kk-border);
  padding-top: 0.72rem;
  margin-top: 0.72rem;
}}

.kk-course-prog-head {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.81rem;
  margin-bottom: 0.35rem;
}}

.kk-course-prog-name {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-weight: 600;
  color: var(--kk-heading);
}}

.kk-course-prog-count {{
  color: var(--kk-muted);
  font-size: 0.76rem;
  font-variant-numeric: tabular-nums;
}}

/* Status Pill */
.kk-status-pill {{
  display: inline-block;
  padding: 0.14rem 0.56rem;
  border-radius: 999px;
  font-size: 0.74rem;
  font-weight: 600;
  border: 1px solid transparent;
}}
.kk-status-todo {{
  background: var(--kk-todo-bg);
  border-color: var(--kk-todo-border);
  color: var(--kk-todo-text);
}}
.kk-status-progress {{
  background: var(--kk-prog-bg);
  border-color: var(--kk-prog-border);
  color: var(--kk-prog-text);
}}
.kk-status-done {{
  background: var(--kk-done-bg);
  border-color: var(--kk-done-border);
  color: var(--kk-done-text);
}}

/* Notice, Note, Ref, Quote, Source Sheet */
.kk-notice {{
  background: var(--kk-notice-bg);
  border: 1px solid var(--kk-notice-border);
  border-radius: 10px;
  padding: 0.65rem 0.9rem;
  font-size: 0.82rem;
  color: var(--kk-notice-text);
  margin: 0.65rem 0 0.95rem 0;
}}

.kk-note-box {{
  background: var(--kk-note-bg);
  border: 1px solid var(--kk-note-border);
  border-radius: 9px;
  padding: 0.65rem 0.85rem;
  font-size: 0.86rem;
  color: var(--kk-note-text);
  margin-bottom: 0.8rem;
}}

.kk-ref-box {{
  font-size: 0.8rem;
  color: var(--kk-ref-text);
  padding: 0.4rem 0.65rem;
  background: var(--kk-ref-bg);
  border: 1px solid var(--kk-border);
  border-radius: 7px;
  margin-bottom: 4px;
}}

.kk-quote-body {{
  border-left: 3px solid var(--kk-quote-border);
  padding: 0.18rem 0 0.18rem 0.85rem;
  margin: 0.45rem 0 0.35rem 0;
  font-size: 0.9rem;
  color: var(--kk-text);
  line-height: 1.55;
}}

mark.kk-mark {{
  background: var(--kk-mark-bg);
  color: var(--kk-mark-text);
  padding: 0.02rem 0.16rem;
  border-radius: 3px;
}}

.kk-source-sheet {{
  background: var(--kk-sheet-bg);
  border: 1px solid var(--kk-sheet-border);
  border-radius: 10px;
  padding: 1.25rem 1.35rem;
  margin: 0.75rem 0 1rem 0;
}}

.kk-source-title {{
  font-size: 1.12rem !important;
  font-weight: 600 !important;
  margin-bottom: 0.5rem !important;
}}

.kk-source-highlight {{
  background: var(--kk-mark-bg);
  color: var(--kk-mark-text);
  padding: 0.08rem 0.22rem;
  border-radius: 3px;
  line-height: 1.72;
  font-size: 0.96rem;
}}

.kk-source-page-foot {{
  text-align: center;
  font-size: 0.78rem;
  color: var(--kk-muted);
  margin-top: 0.95rem;
}}

.kk-footer-text {{
  font-size: 0.75rem;
  color: var(--kk-muted);
  padding-top: 4px;
}}

.kk-footer-text code {{
  background: var(--kk-surface-alt) !important;
  color: var(--kk-link) !important;
  padding: 0.1rem 0.35rem !important;
  border-radius: 5px !important;
}}

/* Full-Screen Split Login Styles */
.st-key-login_split_shell {{
  width: 100% !important;
  min-height: 100vh !important;
  padding: 0 !important;
  margin: 0 !important;
  background: var(--kk-surface) !important;
}}

.st-key-login_split_shell > div[data-testid="stHorizontalBlock"] {{
  gap: 0 !important;
  min-height: 100vh !important;
  align-items: stretch !important;
}}

.st-key-login_split_shell > div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {{
  padding: 0 !important;
  display: flex !important;
  flex-direction: column !important;
}}

.st-key-login_left_panel {{
  background: var(--kk-sage) !important;
  border-right: 1px solid var(--kk-sage-border) !important;
  min-height: 100vh !important;
  height: 100% !important;
  flex: 1 1 auto !important;
  padding: 2rem 3rem !important;
  display: flex !important;
  flex-direction: column !important;
  justify-content: space-between !important;
}}

.st-key-login_left_panel > div[data-testid="stVerticalBlock"],
.st-key-login_right_panel > div[data-testid="stVerticalBlock"] {{
  min-height: 100vh !important;
  gap: 0 !important;
}}

.st-key-login_left_panel > div[data-testid="stVerticalBlock"] {{
  justify-content: space-between !important;
  padding: 0 !important;
}}

.st-key-login_right_panel {{
  background: var(--kk-surface) !important;
  min-height: 100vh !important;
  height: 100% !important;
  flex: 1 1 auto !important;
  padding: 0 3rem !important;
  display: flex !important;
  flex-direction: column !important;
  justify-content: center !important;
  align-items: center !important;
}}

.st-key-login_right_panel > div[data-testid="stVerticalBlock"] {{
  justify-content: center !important;
  align-items: center !important;
  width: 100% !important;
}}

.st-key-login_form_wrap {{
  width: 100% !important;
  max-width: 400px !important;
  margin: 0 auto !important;
  padding: 0 !important;
}}

.st-key-login_switch_row {{
  display: flex !important;
  flex-direction: row !important;
  align-items: center !important;
  gap: 6px !important;
  margin-bottom: 1.15rem !important;
}}

.st-key-login_switch_row > div {{
  width: auto !important;
  flex: 0 0 auto !important;
}}

.st-key-login_switch_row div[data-testid="stButton"] > button {{
  padding: 0 !important;
  min-height: 1.35rem !important;
  margin: 0 !important;
}}

.st-key-login_forgot_wrap,
.st-key-login_forgot_wrap > div,
.st-key-login_forgot_wrap div[data-testid="stFormSubmitButton"] {{
  display: flex !important;
  justify-content: flex-end !important;
  width: 100% !important;
}}

.st-key-login_forgot_wrap div[data-testid="stFormSubmitButton"] > button {{
  margin-left: auto !important;
  display: inline-flex !important;
  justify-content: flex-end !important;
  text-align: right !important;
}}

.kk-login-art-wrap {{
  text-align: center;
  max-width: 460px;
  margin: 0 auto;
}}

.kk-login-art-heading {{
  font-family: 'Source Serif 4', Georgia, serif;
  font-size: 1.48rem;
  font-weight: 500;
  color: var(--kk-heading);
  margin: 1.65rem 0 0.45rem 0;
}}

.kk-login-art-caption {{
  font-size: 0.92rem;
  color: var(--kk-muted);
  line-height: 1.6;
  margin: 0;
}}

.stApp .kk-login-title {{
  font-family: 'Source Serif 4', Georgia, serif !important;
  font-size: 2.15rem !important;
  font-weight: 600 !important;
  line-height: 1.15 !important;
  color: var(--kk-heading) !important;
  margin: 0 0 0.35rem 0 !important;
}}

.kk-login-sub {{
  font-size: 0.9rem;
  color: var(--kk-muted);
  margin: 0;
  line-height: 1.45;
}}

.kk-or-divider {{
  display: flex;
  align-items: center;
  gap: 12px;
  color: var(--kk-muted);
  font-size: 0.78rem;
  margin: 1.15rem 0 0.95rem 0;
}}

.kk-or-divider::before,
.kk-or-divider::after {{
  content: "";
  flex: 1;
  height: 1px;
  background: var(--kk-border);
}}

/* Google & GitHub button icons via inline SVG data URI */
.st-key-oauth_google div[data-testid="stButton"] > button,
.st-key-oauth_github div[data-testid="stButton"] > button {{
  gap: 8px !important;
  min-height: 2.75rem !important;
  padding: 0.35rem 0.65rem !important;
  font-size: 0.82rem !important;
  font-weight: 500 !important;
  line-height: 1.2 !important;
  white-space: normal !important;
  border-radius: 10px !important;
  background: var(--kk-btn-bg) !important;
  border: 1px solid var(--kk-input-border) !important;
}}

.st-key-oauth_google div[data-testid="stButton"] > button::before {{
  content: "";
  display: inline-block;
  width: 17px;
  height: 17px;
  flex-shrink: 0;
  margin-right: 7px;
  background-repeat: no-repeat;
  background-size: contain;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='%234285F4' d='M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z'/%3E%3Cpath fill='%2334A853' d='M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z'/%3E%3Cpath fill='%23FBBC05' d='M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z'/%3E%3Cpath fill='%23EA4335' d='M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z'/%3E%3C/svg%3E");
}}

.st-key-oauth_github div[data-testid="stButton"] > button::before {{
  content: "";
  display: inline-block;
  width: 17px;
  height: 17px;
  flex-shrink: 0;
  margin-right: 7px;
  filter: var(--kk-github-filter);
  background-repeat: no-repeat;
  background-size: contain;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%2324292f'%3E%3Cpath d='M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z'/%3E%3C/svg%3E");
}}

/* Form submit button full height on login */
.st-key-login_right_panel div[data-testid="stFormSubmitButton"] > button[kind="primary"],
.st-key-login_right_panel button[data-testid="stBaseButton-primaryFormSubmit"] {{
  min-height: 2.75rem !important;
  border-radius: 10px !important;
  font-size: 0.92rem !important;
  margin-top: 0.25rem !important;
}}
</style>
"""

FULLSCREEN_LOGIN_CSS = """
<style>
html, body, .stApp, [data-testid="stAppViewContainer"], section[data-testid="stMain"], [data-testid="stMain"] {
  margin: 0 !important;
  padding: 0 !important;
  overflow-x: hidden !important;
}
header[data-testid="stHeader"] {
  display: none !important;
  height: 0 !important;
}
.block-container,
[data-testid="stMainBlockContainer"] {
  max-width: 100% !important;
  width: 100% !important;
  padding: 0 !important;
  margin: 0 !important;
}
[data-testid="stMainBlockContainer"] > div[data-testid="stVerticalBlock"],
.st-key-login_split_shell > div[data-testid="stVerticalBlock"] {
  gap: 0 !important;
  padding: 0 !important;
  margin: 0 !important;
}
</style>
"""
