"""Komponen toggle tema (Moon/Sun) & bahasa (Globe ID/EN) berbasis st.components.v2 inline."""

from functools import lru_cache

import streamlit as st

from frontend import state

_PREFS_HTML = """
<div class="kk-prefs" id="kk-prefs">
  <button type="button" class="kk-pill kk-theme" id="kk-theme-btn" aria-label="Toggle theme">
    <span class="kk-theme-knob"></span>
    <span class="kk-theme-slot kk-slot-moon">
      <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"></path>
      </svg>
    </span>
    <span class="kk-theme-slot kk-slot-sun">
      <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <circle cx="12" cy="12" r="4"></circle>
        <path d="M12 2v2"></path><path d="M12 20v2"></path>
        <path d="m4.93 4.93 1.41 1.41"></path><path d="m17.66 17.66 1.41 1.41"></path>
        <path d="M2 12h2"></path><path d="M20 12h2"></path>
        <path d="m6.34 17.66-1.41 1.41"></path><path d="m19.07 4.93-1.41 1.41"></path>
      </svg>
    </span>
  </button>

  <button type="button" class="kk-pill kk-lang" id="kk-lang-btn" aria-label="Toggle language">
    <span class="kk-lang-icon">
      <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <circle cx="12" cy="12" r="10"></circle>
        <path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"></path>
        <path d="M2 12h20"></path>
      </svg>
    </span>
    <span class="kk-lang-track">
      <span class="kk-lang-knob"></span>
      <span class="kk-lang-slot kk-slot-id">ID</span>
      <span class="kk-lang-slot kk-slot-en">EN</span>
    </span>
  </button>
</div>
"""

_PREFS_CSS = """
:host {
  display: inline-block;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.kk-prefs {
  --bg: #ffffff;
  --border: #e4e4e7;
  --knob: #e5e7eb;
  --active-fg: #1f2937;
  --inactive-fg: #111827;
  --muted-fg: #6b7280;
  --hover-border: #d4d4d8;
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.kk-prefs[data-theme="dark"] {
  --bg: #09090b;
  --border: #27272a;
  --knob: #27272a;
  --active-fg: #ffffff;
  --inactive-fg: #71717a;
  --muted-fg: #a1a1aa;
  --hover-border: #3f3f46;
}

@media (prefers-color-scheme: dark) {
  .kk-prefs[data-theme="system"] {
    --bg: #09090b;
    --border: #27272a;
    --knob: #27272a;
    --active-fg: #ffffff;
    --inactive-fg: #71717a;
    --muted-fg: #a1a1aa;
    --hover-border: #3f3f46;
  }
}

.kk-pill {
  position: relative;
  display: inline-flex;
  align-items: center;
  height: 32px;
  padding: 3px;
  border-radius: 9999px;
  background: var(--bg);
  border: 1px solid var(--border);
  cursor: pointer;
  outline: none;
  box-sizing: border-box;
  transition: background-color 280ms ease, border-color 200ms ease;
}

.kk-pill:hover {
  border-color: var(--hover-border);
}

.kk-pill:focus-visible {
  box-shadow: 0 0 0 2px rgba(29, 75, 59, 0.35);
}

/* Theme pill (64 x 32 exact) */
.kk-theme {
  width: 64px;
  justify-content: space-between;
}

.kk-theme-knob {
  position: absolute;
  top: 3px;
  left: 3px;
  width: 24px;
  height: 24px;
  border-radius: 9999px;
  background: var(--knob);
  transform: translateX(32px);
  transition: transform 280ms cubic-bezier(0.4, 0, 0.2, 1), background-color 280ms ease;
  pointer-events: none;
}

.kk-prefs[data-theme="dark"] .kk-theme-knob {
  transform: translateX(0px);
}

@media (prefers-color-scheme: dark) {
  .kk-prefs[data-theme="system"] .kk-theme-knob {
    transform: translateX(0px);
  }
}

.kk-theme-slot {
  position: relative;
  z-index: 1;
  width: 24px;
  height: 24px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  transition: color 250ms ease;
}

.kk-slot-moon {
  color: var(--inactive-fg);
}

.kk-slot-sun {
  color: var(--active-fg);
}

.kk-prefs[data-theme="dark"] .kk-slot-moon {
  color: var(--active-fg);
}

.kk-prefs[data-theme="dark"] .kk-slot-sun {
  color: var(--inactive-fg);
}

@media (prefers-color-scheme: dark) {
  .kk-prefs[data-theme="system"] .kk-slot-moon {
    color: var(--active-fg);
  }
  .kk-prefs[data-theme="system"] .kk-slot-sun {
    color: var(--inactive-fg);
  }
}

/* Language pill (same 32px height, Globe icon + sliding ID/EN knob) */
.kk-lang {
  padding: 3px 3px 3px 9px;
  gap: 5px;
}

.kk-lang-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  color: var(--muted-fg);
  flex-shrink: 0;
}

.kk-lang-track {
  position: relative;
  display: inline-flex;
  align-items: center;
  width: 60px;
  height: 24px;
}

.kk-lang-knob {
  position: absolute;
  top: 0;
  left: 0;
  width: 30px;
  height: 24px;
  border-radius: 9999px;
  background: var(--knob);
  transform: translateX(0px);
  transition: transform 280ms cubic-bezier(0.4, 0, 0.2, 1), background-color 280ms ease;
  pointer-events: none;
}

.kk-prefs[data-lang="en"] .kk-lang-knob {
  transform: translateX(30px);
}

.kk-lang-slot {
  position: relative;
  z-index: 1;
  width: 30px;
  height: 24px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.02em;
  line-height: 1;
  transition: color 250ms ease;
}

.kk-slot-id {
  color: var(--active-fg);
}

.kk-slot-en {
  color: var(--muted-fg);
}

.kk-prefs[data-lang="en"] .kk-slot-id {
  color: var(--muted-fg);
}

.kk-prefs[data-lang="en"] .kk-slot-en {
  color: var(--active-fg);
}
"""

_PREFS_JS = """
function resolveIsDark(mode) {
  if (mode === "dark") return true;
  if (mode === "light") return false;
  return !!(window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches);
}

function applyShadcnTheme(mode) {
  const isDark = resolveIsDark(mode);
  const target = isDark ? "dark" : "light";
  const stBg = isDark ? "#111815" : "#FFFFFF";
  window.__kkResolvedTheme = target;
  window.__kkThemeMode = mode;
  if (document.documentElement) {
    document.documentElement.style.colorScheme = target;
    document.documentElement.style.setProperty("--st-background-color", stBg, "important");
  }
  document.querySelectorAll("[data-ssui-v2-host]").forEach((host) => {
    if (host.style.getPropertyValue("--st-background-color").trim() !== stBg) {
      host.style.setProperty("--st-background-color", stBg, "important");
    }
    if (host.getAttribute("data-theme") !== target) {
      host.setAttribute("data-theme", target);
    }
    if (host.style.colorScheme !== target) {
      host.style.colorScheme = target;
    }
  });
}

function ensureThemeObserver() {
  if (window.__kkThemeObserverV3Bound) return;
  window.__kkThemeObserverV3Bound = true;
  const obs = new MutationObserver(() => {
    const mode = window.__kkThemeMode || "light";
    applyShadcnTheme(mode);
  });
  if (document.body) {
    obs.observe(document.body, {
      childList: true,
      subtree: true,
      attributes: true,
      attributeFilter: ["data-theme"],
    });
  }
  if (window.matchMedia) {
    const mq = window.matchMedia("(prefers-color-scheme: dark)");
    if (mq.addEventListener) {
      mq.addEventListener("change", () => {
        if ((window.__kkThemeMode || "light") === "system") {
          applyShadcnTheme("system");
        }
      });
    }
  }
}

export default function(component) {
  const { data, setTriggerValue, parentElement } = component;
  const root = parentElement.querySelector("#kk-prefs");
  const themeBtn = parentElement.querySelector("#kk-theme-btn");
  const langBtn = parentElement.querySelector("#kk-lang-btn");
  if (!root || !themeBtn || !langBtn) return;

  const themeMode = (data && data.theme_mode) || "light";
  const langMode = (data && data.lang_mode) || "id";

  root.setAttribute("data-theme", themeMode);
  root.setAttribute("data-lang", langMode);
  themeBtn.title = (data && data.theme_title) || "Toggle theme";
  langBtn.title = (data && data.lang_title) || "Switch language";

  applyShadcnTheme(themeMode);
  ensureThemeObserver();
  requestAnimationFrame(() => applyShadcnTheme(themeMode));
  setTimeout(() => applyShadcnTheme(themeMode), 120);
  setTimeout(() => applyShadcnTheme(themeMode), 360);

  themeBtn.onclick = () => {
    const nextTheme = resolveIsDark(themeMode) ? "light" : "dark";
    root.setAttribute("data-theme", nextTheme);
    applyShadcnTheme(nextTheme);
    setTriggerValue("theme_action", nextTheme);
  };

  langBtn.onclick = () => {
    const nextLang = langMode === "id" ? "en" : "id";
    root.setAttribute("data-lang", nextLang);
    setTriggerValue("lang_action", nextLang);
  };
}
"""


@lru_cache(maxsize=1)
def _get_prefs_component():
    return st.components.v2.component(
        "kuliahku.prefs_toggle_v3",
        html=_PREFS_HTML,
        css=_PREFS_CSS,
        js=_PREFS_JS,
        isolate_styles=True,
    )


def render_prefs_toggle(key_prefix: str = "topbar") -> None:
    mode = state.get_theme_mode()
    lang = state.get_lang()
    is_dark = mode == "dark"
    theme_title = state.tr("chrome.toggle_to_light" if is_dark else "chrome.toggle_to_dark")
    lang_title = "Switch to English" if lang == "id" else "Ganti ke Bahasa Indonesia"

    comp = _get_prefs_component()
    result = comp(
        key=f"kk_prefs_v2_{key_prefix}",
        data={
            "theme_mode": mode,
            "lang_mode": lang,
            "theme_title": theme_title,
            "lang_title": lang_title,
        },
        on_theme_action_change=lambda: None,
        on_lang_action_change=lambda: None,
        width="content",
    )

    if result is None:
        return
    next_theme = getattr(result, "theme_action", None)
    if next_theme in ("light", "dark") and next_theme != mode:
        state.set_theme_mode(next_theme)
        st.rerun()

    next_lang = getattr(result, "lang_action", None)
    if next_lang in ("id", "en") and next_lang != lang:
        state.set_lang(next_lang)
        st.rerun()


def render_theme_toggle(key_prefix: str = "topbar") -> None:
    render_prefs_toggle(key_prefix=key_prefix)
