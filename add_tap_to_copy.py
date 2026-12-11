import os
import json
import re
import time

TAP_COPY_CSS = '/* === Tap-to-Copy Contact Pills, Cards & Toast === */\n.quick-copy-strip {\n  display: flex;\n  flex-wrap: wrap;\n  align-items: center;\n  gap: 10px;\n  margin-top: 20px;\n}\n\n.copy-pill {\n  display: inline-flex;\n  align-items: center;\n  gap: 8px;\n  background: var(--surface);\n  border: 1px solid var(--border);\n  border-radius: 999px;\n  padding: 7px 14px;\n  font-size: 0.83rem;\n  font-weight: 600;\n  color: var(--text);\n  cursor: pointer;\n  box-shadow: var(--shadow-sm);\n  transition: border-color 0.16s ease, transform 0.14s ease, background 0.16s ease;\n  user-select: none;\n  -webkit-tap-highlight-color: transparent;\n}\n\n.copy-pill:hover {\n  border-color: var(--accent);\n  transform: translateY(-1px);\n}\n\n.copy-pill:active {\n  transform: scale(0.98);\n}\n\n.copy-pill .copy-icon {\n  font-size: 0.92rem;\n  line-height: 1;\n}\n\n.copy-pill .copy-val {\n  font-family: \'JetBrains Mono\', monospace;\n  font-size: 0.79rem;\n  color: var(--text);\n}\n\n.copy-pill .copy-status {\n  font-family: \'JetBrains Mono\', monospace;\n  font-size: 0.71rem;\n  font-weight: 700;\n  text-transform: uppercase;\n  letter-spacing: 0.03em;\n  padding: 2px 7px;\n  border-radius: 999px;\n  background: var(--surface-alt);\n  color: var(--muted);\n  transition: all 0.16s ease;\n}\n\n.copy-pill.copied {\n  border-color: var(--excel);\n  background: color-mix(in srgb, var(--excel) 8%, var(--surface));\n}\n\n.copy-pill.copied .copy-status {\n  background: var(--excel);\n  color: #ffffff;\n}\n\n.copy-open-link {\n  display: inline-flex;\n  align-items: center;\n  justify-content: center;\n  margin-left: 2px;\n  padding: 1px 6px;\n  border-radius: 999px;\n  font-size: 0.76rem;\n  font-weight: 700;\n  color: var(--accent);\n  text-decoration: none;\n  background: color-mix(in srgb, var(--accent) 10%, transparent);\n}\n\n.copy-open-link:hover {\n  background: var(--accent);\n  color: #ffffff;\n}\n\n/* Contact Section 4-Card Tap-to-Copy Grid */\n.contact-copy-grid {\n  display: grid;\n  grid-template-columns: repeat(auto-fit, minmax(225px, 1fr));\n  gap: 14px;\n  margin-bottom: 28px;\n}\n\n.contact-copy-card {\n  background: var(--surface);\n  border: 1px solid var(--border);\n  border-left: 3px solid var(--accent);\n  border-radius: 10px;\n  padding: 14px 16px;\n  display: flex;\n  flex-direction: column;\n  gap: 6px;\n  cursor: pointer;\n  box-shadow: var(--shadow-sm);\n  transition: border-color 0.16s ease, transform 0.14s ease, box-shadow 0.16s ease;\n  user-select: none;\n  -webkit-tap-highlight-color: transparent;\n}\n\n.contact-copy-card:hover {\n  border-color: var(--accent);\n  transform: translateY(-2px);\n  box-shadow: var(--shadow-md);\n}\n\n.contact-copy-card:active {\n  transform: scale(0.99);\n}\n\n.contact-copy-card.copied {\n  border-color: var(--excel);\n  border-left-color: var(--excel);\n  background: color-mix(in srgb, var(--excel) 7%, var(--surface));\n}\n\n.contact-card-top {\n  display: flex;\n  align-items: center;\n  justify-content: space-between;\n  gap: 8px;\n}\n\n.contact-card-label {\n  font-size: 0.78rem;\n  font-weight: 700;\n  text-transform: uppercase;\n  letter-spacing: 0.05em;\n  color: var(--muted);\n}\n\n.contact-card-badge {\n  font-family: \'JetBrains Mono\', monospace;\n  font-size: 0.7rem;\n  font-weight: 700;\n  padding: 2px 8px;\n  border-radius: 999px;\n  background: var(--surface-alt);\n  color: var(--accent);\n}\n\n.contact-copy-card.copied .contact-card-badge {\n  background: var(--excel);\n  color: #ffffff;\n}\n\n.contact-card-value {\n  font-family: \'JetBrains Mono\', monospace;\n  font-size: 0.82rem;\n  font-weight: 600;\n  color: var(--text);\n  word-break: break-all;\n}\n\n.contact-card-actions {\n  display: flex;\n  align-items: center;\n  justify-content: space-between;\n  margin-top: 2px;\n}\n\n/* Floating Toast Notification */\n.copy-toast {\n  position: fixed;\n  bottom: 24px;\n  left: 50%;\n  transform: translateX(-50%) translateY(20px);\n  background: #141413;\n  color: #ffffff;\n  border: 1px solid rgba(255, 255, 255, 0.14);\n  padding: 10px 18px;\n  border-radius: 999px;\n  font-family: \'JetBrains Mono\', monospace;\n  font-size: 0.82rem;\n  font-weight: 600;\n  box-shadow: 0 10px 28px rgba(0, 0, 0, 0.28);\n  opacity: 0;\n  pointer-events: none;\n  z-index: 999;\n  transition: opacity 0.2s ease, transform 0.2s ease;\n}\n\n[data-theme="dark"] .copy-toast {\n  background: #10B981;\n  color: #0B1120;\n}\n\n.copy-toast.show {\n  opacity: 1;\n  transform: translateX(-50%) translateY(0);\n}\n'
TAP_COPY_JS = "/* === Tap-to-Copy Contact Handler === */\n(function () {\n  let toastEl = document.getElementById('copyToast');\n  if (!toastEl) {\n    toastEl = document.createElement('div');\n    toastEl.id = 'copyToast';\n    toastEl.className = 'copy-toast';\n    toastEl.setAttribute('role', 'status');\n    toastEl.setAttribute('aria-live', 'polite');\n    document.body.appendChild(toastEl);\n  }\n\n  let toastTimer = null;\n  function showToast(label, value) {\n    toastEl.textContent = '✓ Copied ' + label + ': ' + value;\n    toastEl.classList.add('show');\n    clearTimeout(toastTimer);\n    toastTimer = setTimeout(() => toastEl.classList.remove('show'), 2200);\n  }\n\n  function fallbackCopy(text) {\n    const ta = document.createElement('textarea');\n    ta.value = text;\n    ta.setAttribute('readonly', '');\n    ta.style.position = 'fixed';\n    ta.style.opacity = '0';\n    document.body.appendChild(ta);\n    ta.select();\n    ta.setSelectionRange(0, 99999);\n    try {\n      document.execCommand('copy');\n    } catch (e) {}\n    document.body.removeChild(ta);\n  }\n\n  async function copyText(text) {\n    if (navigator.clipboard && window.isSecureContext) {\n      try {\n        await navigator.clipboard.writeText(text);\n        return;\n      } catch (e) {}\n    }\n    fallbackCopy(text);\n  }\n\n  document.querySelectorAll('[data-copy]').forEach(el => {\n    el.addEventListener('click', async (e) => {\n      if (e.target.closest('a.copy-open-link')) return;\n      const val = el.getAttribute('data-copy');\n      const label = el.getAttribute('data-copy-label') || 'Contact';\n      if (!val) return;\n      await copyText(val);\n\n      el.classList.add('copied');\n      const badge = el.querySelector('.copy-status, .contact-card-badge');\n      const origText = badge ? badge.textContent : '';\n      if (badge) badge.textContent = '✓ Copied';\n      showToast(label, val);\n\n      clearTimeout(el._copyTimer);\n      el._copyTimer = setTimeout(() => {\n        el.classList.remove('copied');\n        if (badge && origText) badge.textContent = origText;\n      }, 2000);\n    });\n  });\n})();\n"
HERO_STRIP_SNIPPET = '\n\n      <div class="quick-copy-strip" aria-label="Tap to copy contact details">\n        <button type="button" class="copy-pill" data-copy="{esc(phone)}" data-copy-label="Phone">\n          <span class="copy-icon">📞</span>\n          <span class="copy-val">{esc(phone)}</span>\n          <span class="copy-status">Copy</span>\n        </button>\n        <button type="button" class="copy-pill" data-copy="{esc(p["email"])}" data-copy-label="Gmail">\n          <span class="copy-icon">✉️</span>\n          <span class="copy-val">{esc(p["email"])}</span>\n          <span class="copy-status">Copy</span>\n        </button>\n        <div class="copy-pill" role="button" tabindex="0" data-copy="{esc(p["linkedin"])}" data-copy-label="LinkedIn">\n          <span class="copy-icon">💼</span>\n          <span>LinkedIn</span>\n          <span class="copy-status">Copy</span>\n          <a href="{esc(p["linkedin"])}" target="_blank" rel="noopener" class="copy-open-link" title="Open LinkedIn">↗</a>\n        </div>\n        <div class="copy-pill" role="button" tabindex="0" data-copy="{esc(p["github"])}" data-copy-label="GitHub">\n          <span class="copy-icon">💻</span>\n          <span>GitHub</span>\n          <span class="copy-status">Copy</span>\n          <a href="{esc(p["github"])}" target="_blank" rel="noopener" class="copy-open-link" title="Open GitHub">↗</a>\n        </div>\n      </div>'
CONTACT_GRID_SNIPPET = '      <div class="contact-copy-grid">\n        <div class="contact-copy-card" role="button" tabindex="0" data-copy="{esc(phone)}" data-copy-label="Phone">\n          <div class="contact-card-top">\n            <span class="contact-card-label">📞 Phone</span>\n            <span class="contact-card-badge">Tap to Copy</span>\n          </div>\n          <div class="contact-card-value">{esc(phone)}</div>\n        </div>\n        <div class="contact-copy-card" role="button" tabindex="0" data-copy="{esc(p["email"])}" data-copy-label="Gmail">\n          <div class="contact-card-top">\n            <span class="contact-card-label">✉️ Gmail</span>\n            <span class="contact-card-badge">Tap to Copy</span>\n          </div>\n          <div class="contact-card-value">{esc(p["email"])}</div>\n        </div>\n        <div class="contact-copy-card" role="button" tabindex="0" data-copy="{esc(p["linkedin"])}" data-copy-label="LinkedIn">\n          <div class="contact-card-top">\n            <span class="contact-card-label">💼 LinkedIn</span>\n            <span class="contact-card-badge">Tap to Copy</span>\n          </div>\n          <div class="contact-card-actions">\n            <span class="contact-card-value">ankit-kumar-51733b2b2</span>\n            <a href="{esc(p["linkedin"])}" target="_blank" rel="noopener" class="copy-open-link">Open ↗</a>\n          </div>\n        </div>\n        <div class="contact-copy-card" role="button" tabindex="0" data-copy="{esc(p["github"])}" data-copy-label="GitHub">\n          <div class="contact-card-top">\n            <span class="contact-card-label">💻 GitHub</span>\n            <span class="contact-card-badge">Tap to Copy</span>\n          </div>\n          <div class="contact-card-actions">\n            <span class="contact-card-value">github.com/Neroyadav</span>\n            <a href="{esc(p["github"])}" target="_blank" rel="noopener" class="copy-open-link">Open ↗</a>\n          </div>\n        </div>\n      </div>\n\n      <form id="contactForm" '
RESUME_CONTACT_BAR_NEW = '          <div class="resume-contact-bar">\n            <span>📍 {esc(hdr.get("location", ""))}</span>\n            <span class="copy-pill" style="padding:3px 10px;font-size:0.78rem;" data-copy="{esc(hdr.get("phone", p.get("phone", "+91 6387659412")))}" data-copy-label="Phone">📞 {esc(hdr.get("phone", p.get("phone", "+91 6387659412")))} <span class="copy-status">Copy</span></span>\n            <span class="copy-pill" style="padding:3px 10px;font-size:0.78rem;" data-copy="{esc(hdr.get("email", p["email"]))}" data-copy-label="Gmail">✉️ {esc(hdr.get("email", p["email"]))} <span class="copy-status">Copy</span></span>\n            <span class="copy-pill" style="padding:3px 10px;font-size:0.78rem;" data-copy="{esc(hdr.get("linkedin", p["linkedin"]))}" data-copy-label="LinkedIn">💼 LinkedIn <span class="copy-status">Copy</span> <a href="{esc(hdr.get("linkedin", p["linkedin"]))}" target="_blank" rel="noopener" class="copy-open-link">↗</a></span>\n            <span class="copy-pill" style="padding:3px 10px;font-size:0.78rem;" data-copy="{esc(hdr.get("github", p["github"]))}" data-copy-label="GitHub">💻 GitHub <span class="copy-status">Copy</span> <a href="{esc(hdr.get("github", p["github"]))}" target="_blank" rel="noopener" class="copy-open-link">↗</a></span>\n          </div>'

with open("data/portfolio.json", "r", encoding="utf-8") as f:
    pdata = json.load(f)

pdata["profile"]["phone"] = "+91 6387659412"
roles = pdata["profile"].get("roles", [])
if "Strategic Finance" not in roles:
    roles.append("Strategic Finance")
    pdata["profile"]["roles"] = roles

with open("data/portfolio.json", "w", encoding="utf-8") as f:
    json.dump(pdata, f, indent=2, ensure_ascii=False)

if os.path.exists("data/resume.json"):
    with open("data/resume.json", "r", encoding="utf-8") as f:
        rdata = json.load(f)
    rdata.setdefault("header", {})["phone"] = "+91 6387659412"
    with open("data/resume.json", "w", encoding="utf-8") as f:
        json.dump(rdata, f, indent=2, ensure_ascii=False)

css_existing = open("css/style.css", "r", encoding="utf-8").read() if os.path.exists("css/style.css") else ""
css_existing = re.sub(r"/\* === Tap-to-Copy Contact Pills, Cards & Toast === \*/.*$", "", css_existing, flags=re.DOTALL)
with open("css/style.css", "w", encoding="utf-8") as f:
    f.write(css_existing.rstrip() + "\n\n" + TAP_COPY_CSS + "\n")

js_existing = open("js/main.js", "r", encoding="utf-8").read() if os.path.exists("js/main.js") else ""
js_existing = re.sub(r"/\* === Tap-to-Copy Contact Handler === \*/.*$", "", js_existing, flags=re.DOTALL)
with open("js/main.js", "w", encoding="utf-8") as f:
    f.write(js_existing.rstrip() + "\n\n" + TAP_COPY_JS + "\n")

with open("deploy.py", "r", encoding="utf-8") as f:
    dp = f.read()

dp = re.sub(r'\n\s*<div class="quick-copy-strip".*?</div>\s*</div>', "", dp, flags=re.DOTALL)
dp = re.sub(r'\s*<div class="contact-copy-grid">.*?</div>\s*</div>\n', "\n", dp, flags=re.DOTALL)

if 'phone = p.get("phone"' not in dp:
    dp = dp.replace('    domain = p["domain"].rstrip("/")', '    domain = p["domain"].rstrip("/")\n    phone = p.get("phone", "+91 6387659412")', 1)

dp, n_hero = re.subn(
    r'(<div class="cta-row">\s*\{resume_btn\}.*?</div>)',
    lambda m: m.group(1) + HERO_STRIP_SNIPPET,
    dp,
    count=1,
    flags=re.DOTALL
)
assert n_hero == 1, "Could not inject quick-copy-strip in deploy.py"

assert '<form id="contactForm"' in dp, "Could not locate contactForm in deploy.py"
dp = dp.replace('      <form id="contactForm" ', CONTACT_GRID_SNIPPET, 1)

dp = re.sub(
    r'\s*<div class="resume-contact-bar">.*?</div>',
    "\n" + RESUME_CONTACT_BAR_NEW,
    dp,
    count=1,
    flags=re.DOTALL
)

ver = str(int(time.time()))
dp = re.sub(r'href="css/style\.css(?:\?v=\d+)?"', f'href="css/style.css?v={ver}"', dp)
dp = re.sub(r'href="../css/style\.css(?:\?v=\d+)?"', f'href="../css/style.css?v={ver}"', dp)
dp = re.sub(r'src="js/main\.js(?:\?v=\d+)?"', f'src="js/main.js?v={ver}"', dp)
dp = re.sub(r'src="../js/main\.js(?:\?v=\d+)?"', f'src="../js/main.js?v={ver}"', dp)

with open("deploy.py", "w", encoding="utf-8") as f:
    f.write(dp)

print("Tap-to-copy contact pills (Phone, Gmail, LinkedIn, GitHub) installed cleanly!")
