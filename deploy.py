import os
import json
import html
import subprocess
import sys

def esc(text):
    return html.escape(str(text), quote=True)

GOOGLE_FONTS = """  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />"""

def render_simulator(sim_type):
    if sim_type == "upi":
        return """      <div class="excel-sim-box">
        <div class="excel-sim-header">
          <span>Interactive Stress-Test: NPCI Market-Share Cap (%)</span>
          <span class="sim-val" id="val-upi-cap">30%</span>
        </div>
        <input type="range" id="sim-upi-cap" min="25" max="45" step="1" value="30" />
        <div class="excel-sim-outputs">
          <div class="excel-kpi"><div class="excel-kpi-label">Redistributed Volume</div><div class="excel-kpi-num" id="out-upi-txns">4.53 Bn / mo</div></div>
          <div class="excel-kpi"><div class="excel-kpi-label">Redistributed Value</div><div class="excel-kpi-num" id="out-upi-val">₹5.61 Lakh Cr</div></div>
          <div class="excel-kpi"><div class="excel-kpi-label">Challenger App Share</div><div class="excel-kpi-num" id="out-upi-challenger">40.0% Share</div></div>
          <div class="excel-kpi"><div class="excel-kpi-label">HHI Concentration Drop</div><div class="excel-kpi-num" id="out-upi-hhi">-828 pts HHI</div></div>
        </div>
      </div>"""
    if sim_type == "qcom":
        return """      <div class="excel-sim-box">
        <div class="excel-sim-header">
          <span>What-If Simulator: Post-Order Friction Reduction (%)</span>
          <span class="sim-val" id="val-qcom-gmv">20%</span>
        </div>
        <input type="range" id="sim-qcom-gmv" min="5" max="40" step="5" value="20" />
        <div class="excel-sim-outputs">
          <div class="excel-kpi"><div class="excel-kpi-label">Complaint Volume Cut</div><div class="excel-kpi-num" id="out-qcom-cut">-10.1% Friction</div></div>
          <div class="excel-kpi"><div class="excel-kpi-label">Projected CX Rating Lift</div><div class="excel-kpi-num" id="out-qcom-rating">+0.36 ★</div></div>
          <div class="excel-kpi"><div class="excel-kpi-label">Retained Annual GMV</div><div class="excel-kpi-num" id="out-qcom-gmv">₹290 Cr / yr</div></div>
        </div>
      </div>"""
    if sim_type == "rfm":
        return """      <div class="excel-sim-box">
        <div class="excel-sim-header">
          <span>What-If Win-Back Target: 335 At-Risk High-Value Accounts (£650K Base)</span>
          <span class="sim-val" id="val-rfm-winback">15%</span>
        </div>
        <input type="range" id="sim-rfm-winback" min="5" max="35" step="5" value="15" />
        <div class="excel-sim-outputs">
          <div class="excel-kpi"><div class="excel-kpi-label">Reactivated VIP Buyers</div><div class="excel-kpi-num" id="out-rfm-accts">50 Accounts</div></div>
          <div class="excel-kpi"><div class="excel-kpi-label">Recovered Annual Revenue</div><div class="excel-kpi-num" id="out-rfm-rev">£97.5K</div></div>
        </div>
      </div>"""
    return ""

def render_workbook(wb):
    if not wb:
        return ""
    filename = esc(wb.get("filename", "Model.xlsx"))
    sheets = wb.get("sheets", [])
    if not sheets:
        return ""

    panels_html = []
    tabs_html = []
    cols = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    for s_idx, sheet in enumerate(sheets):
        active_cls = " active" if s_idx == 0 else ""
        tabs_html.append(f'        <button type="button" class="excel-tab-btn{active_cls}">{esc(sheet["name"])}</button>')

        sim_html = render_simulator(sheet.get("simulator_type", ""))
        headers = sheet.get("headers", [])
        rows = sheet.get("rows", [])

        th_cells = "".join(f"<th>{esc(h)}</th>" for h in headers)
        body_rows = []
        for r_idx, row in enumerate(rows):
            is_total = (r_idx == len(rows) - 1 and any(k in str(row[0]).lower() for k in ["total", "clean active", "underlying"]))
            tr_cls = ' class="total-row"' if is_total else ""
            tds = []
            for c_idx, val in enumerate(row):
                col_letter = cols[c_idx] if c_idx < len(cols) else "Z"
                cell_ref = f"{col_letter}{r_idx + 2}"
                val_str = str(val)
                if val_str.startswith("="):
                    display_text = "ƒx Formula"
                    formula_attr = esc(val_str)
                else:
                    display_text = esc(val_str)
                    formula_attr = esc(val_str)
                tds.append(f'<td data-ref="{cell_ref}" data-formula="{formula_attr}">{display_text}</td>')
            body_rows.append(f"          <tr{tr_cls}>{''.join(tds)}</tr>")

        panels_html.append(f"""    <div class="excel-sheet-panel{active_cls}">
{sim_html}
      <div class="excel-table-wrap">
        <table class="excel-grid">
          <thead><tr>{th_cells}</tr></thead>
          <tbody>
{chr(10).join(body_rows)}
          </tbody>
        </table>
      </div>
    </div>""")

    return f"""
      <div class="excel-shell" id="workbookViewer" oncontextmenu="return false;">
        <div class="excel-titlebar">
          <span>📊 {filename}</span>
          <span class="excel-badge">🔒 View-Only Interactive Preview · Download Disabled</span>
        </div>
        <div class="excel-fxbar">
          <span class="excel-cell-ref">A1</span>
          <span class="excel-fx-label">fx</span>
          <span class="excel-formula-text">Click any cell to inspect its live Excel formula · Switch worksheet tabs below</span>
        </div>
{chr(10).join(panels_html)}
        <div class="excel-tabs-bar">
{chr(10).join(tabs_html)}
        </div>
      </div>"""

def build_resume_page(p, domain, ver):
    if not os.path.exists("data/resume.json"):
        return False
    with open("data/resume.json", "r", encoding="utf-8") as f:
        r = json.load(f)

    hdr = r.get("header", {})
    pdf_path = hdr.get("pdf_file", "assets/Ankit_Kumar_Resume.pdf")
    if os.path.exists(pdf_path):
        dl_btn_top = f'<a href="../{esc(pdf_path)}" class="btn btn-primary" download>Download Resume (PDF)</a>'
        dl_btn_bottom = f'<a href="../{esc(pdf_path)}" class="btn btn-primary" download>Download Resume (PDF)</a>'
    else:
        dl_btn_top = '<button type="button" class="btn btn-primary" onclick="window.print()">Download Resume (PDF)</button>'
        dl_btn_bottom = '<button type="button" class="btn btn-primary" onclick="window.print()">Download Resume (PDF)</button>'

    edu_blocks = []
    for e in r.get("education", []):
        det = f'<p class="resume-summary" style="margin-top:4px;font-size:0.89rem;color:var(--muted);">{esc(e["details"])}</p>' if e.get("details") else ""
        edu_blocks.append(f"""        <div class="resume-entry">
          <div class="resume-entry-head">
            <span class="resume-entry-title">{esc(e["degree"])}</span>
            <span class="resume-entry-meta">{esc(e["period"])}</span>
          </div>
          <div class="resume-entry-sub">{esc(e["institution"])}</div>
          {det}
        </div>""")

    lead_blocks = []
    for item in r.get("leadership", []):
        bullets = "\n".join(f"            <li>{esc(b)}</li>" for b in item.get("bullets", []))
        lead_blocks.append(f"""        <div class="resume-entry">
          <div class="resume-entry-head">
            <span class="resume-entry-title">{esc(item["role"])}</span>
            <span class="resume-entry-meta">{esc(item["period"])}</span>
          </div>
          <div class="resume-entry-sub">{esc(item["organization"])}</div>
          <ul class="resume-list">
{bullets}
          </ul>
        </div>""")

    proj_blocks = []
    for pr in r.get("projects", []):
        bullets = "\n".join(f"            <li>{esc(b)}</li>" for b in pr.get("bullets", []))
        slug = pr.get("slug", "")
        title_html = f'<a href="{esc(slug)}.html">{esc(pr["title"])} ↗</a>' if slug and os.path.exists(f"pages/{slug}.html") else esc(pr["title"])
        proj_blocks.append(f"""        <div class="resume-entry">
          <div class="resume-entry-head">
            <span class="resume-entry-title">{title_html}</span>
            <span class="resume-entry-meta">{esc(pr.get("tag", ""))}</span>
          </div>
          <ul class="resume-list">
{bullets}
          </ul>
        </div>""")

    comp_items = "\n".join(f"          <li>{esc(c)}</li>" for c in r.get("competitions_and_certs", []))

    skill_rows = []
    for cat, val in r.get("skills", {}).items():
        skill_rows.append(f'        <div class="resume-skill-row"><strong>{esc(cat)}:</strong> {esc(val)}</div>')

    resume_html = f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Resume — {esc(hdr.get("name", p["name"]))}</title>
  <meta name="description" content="Executive Resume of {esc(hdr.get("name", p["name"]))} — DoMS, NIT Trichy." />
{GOOGLE_FONTS}
  <link rel="stylesheet" href="../css/style.css?v={ver}" />
</head>
<body>
  <header>
    <div class="container">
      <nav>
        <a href="../index.html" class="logo">ankitkumar<span>.cv</span></a>
        <div class="nav-links">
          <a href="../index.html#projects">Case Studies</a>
          <a href="../index.html#experience">Leadership</a>
          <a href="resume.html" style="color:var(--accent);font-weight:700;">Resume</a>
          <a href="../index.html#contact">Contact</a>
          <button class="theme-btn" id="themeToggle">🌙 Dark</button>
        </div>
      </nav>
    </div>
  </header>

  <main class="container">
    <div class="resume-wrapper">
      <div class="resume-topbar no-print">
        <a href="../index.html" class="back-link" style="margin-bottom:0;">← Back to Portfolio</a>
        <div class="cta-row">
          {dl_btn_top}
          <button type="button" class="btn btn-secondary" onclick="window.print()">Print Page</button>
        </div>
      </div>

      <article class="resume-sheet">
        <div class="resume-header">
          <h1>{esc(hdr.get("name", p["name"]))}</h1>
          <div class="resume-headline">{esc(hdr.get("headline", ""))}</div>
          <div class="resume-contact-bar">
            <span>📍 {esc(hdr.get("location", ""))}</span>
            <a href="mailto:{esc(hdr.get("email", p["email"]))}">✉️ {esc(hdr.get("email", p["email"]))}</a>
            <a href="{esc(hdr.get("website", domain))}">🌐 ankitkumar.cv</a>
            <a href="{esc(hdr.get("linkedin", p["linkedin"]))}" target="_blank" rel="noopener">LinkedIn ↗</a>
            <a href="{esc(hdr.get("github", p["github"]))}" target="_blank" rel="noopener">GitHub ↗</a>
          </div>
        </div>

        <div class="resume-section">
          <div class="resume-sec-title">Executive Profile</div>
          <p class="resume-summary">{esc(r.get("summary", ""))}</p>
        </div>

        <div class="resume-section">
          <div class="resume-sec-title">Education</div>
{chr(10).join(edu_blocks)}
        </div>

        <div class="resume-section">
          <div class="resume-sec-title">Positions of Responsibility</div>
{chr(10).join(lead_blocks)}
        </div>

        <div class="resume-section">
          <div class="resume-sec-title">Featured Projects &amp; Analytical Models</div>
{chr(10).join(proj_blocks)}
        </div>

        <div class="resume-section">
          <div class="resume-sec-title">Case Competitions &amp; Certifications</div>
          <ul class="resume-list">
{comp_items}
          </ul>
        </div>

        <div class="resume-section">
          <div class="resume-sec-title">Core Skills &amp; Analytical Toolkit</div>
{chr(10).join(skill_rows)}
        </div>
      </article>

      <div class="resume-bottom-bar no-print">
        <div class="resume-bottom-text">
          <strong>Want an offline copy of this resume?</strong>
          Download a clean PDF version or schedule a walkthrough.
        </div>
        <div class="cta-row">
          {dl_btn_bottom}
          <a href="../index.html#contact" class="btn btn-secondary">Get in Touch</a>
        </div>
      </div>
    </div>
  </main>

  <footer>
    <div class="container">
      <div class="contact-links">
        <a href="mailto:{esc(p["email"])}">Email</a>
        <a href="{esc(p["linkedin"])}" target="_blank" rel="noopener">LinkedIn</a>
        <a href="{esc(p["github"])}" target="_blank" rel="noopener">GitHub</a>
      </div>
      <p>© <span id="year"></span> {esc(p["name"])} · DoMS, NIT Trichy</p>
    </div>
  </footer>

  <script src="../js/main.js?v=1796987877"></script>
</body>
</html>
"""
    with open("pages/resume.html", "w", encoding="utf-8") as rf:
        rf.write(resume_html)
    return True

def build_site():
    with open("data/portfolio.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    p = data["profile"]
    projects = data["projects"]
    experience = data["experience"]
    highlights = data.get("highlights", [])
    skills = data["skills"]
    domain = p["domain"].rstrip("/")

    os.makedirs("pages", exist_ok=True)
    os.makedirs("assets", exist_ok=True)

    resume_btn = '<a href="pages/resume.html" class="btn btn-primary">View Resume</a>'

    avatar_path = p.get("avatar_file", "assets/profile.jpg")
    avatar_html = f'<img src="{esc(avatar_path)}" alt="{esc(p["name"])}" class="hero-avatar" />' if os.path.exists(avatar_path) else ""

    roles_html = "\n          ".join(f'<span class="role-pill">{esc(r)}</span>' for r in p.get("roles", []))

    impact_cards = []
    for m in p.get("impact_metrics", []):
        impact_cards.append(f"""        <div class="impact-card">
          <div class="impact-num">{esc(m["value"])}</div>
          <div class="impact-label">{esc(m["label"])}</div>
        </div>""")

    cards_html = []
    sitemap_urls = [f"  <url>\n    <loc>{esc(domain)}/</loc>\n    <priority>1.0</priority>\n  </url>"]

    for proj in projects:
        tags_html = "\n            ".join(f'<span class="tag">{esc(t)}</span>' for t in proj.get("tags", []))
        kpi_html = f'          <div class="card-kpi">{esc(proj["kpi"])}</div>\n' if proj.get("kpi") else ""

        if proj.get("external_url"):
            link_html = f'<a href="{esc(proj["external_url"])}" target="_blank" rel="noopener" class="card-link">{esc(proj.get("external_label", "View Project →"))}</a>'
        else:
            page_rel = f'pages/{proj["slug"]}.html'
            link_html = f'<a href="{esc(page_rel)}" class="card-link">Explore Interactive Brief →</a>'
            sitemap_urls.append(f"  <url>\n    <loc>{esc(domain)}/{esc(page_rel)}</loc>\n    <priority>0.9</priority>\n  </url>")

            wb_html = render_workbook(proj.get("workbook"))
            if wb_html:
                cta_html = (
                    '      <div class="cta-row" style="margin: 24px 0;">\n'
                    '        <a href="#workbookViewer" class="btn btn-primary">Explore Interactive Sheets Below ↓</a>\n'
                    '        <a href="../index.html#contact" class="btn btn-secondary">Request Live Walkthrough</a>\n'
                    '      </div>'
                )
            else:
                cta_html = (
                    '      <div class="cta-row" style="margin: 24px 0;">\n'
                    '        <a href="../index.html#contact" class="btn btn-primary">Request Project Walkthrough</a>\n'
                    '      </div>'
                )

            sec_blocks = []
            for sec in proj.get("sections", []):
                block = f'      <h2>{esc(sec["heading"])}</h2>\n'
                if sec.get("body"):
                    block += f'      <p>{esc(sec["body"])}</p>'
                if sec.get("bullets"):
                    items = "\n".join(f'        <li>{esc(b)}</li>' for b in sec["bullets"])
                    block += f'      <ul>\n{items}\n      </ul>'
                sec_blocks.append(block)

            page_html = f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(proj["title"])} — {esc(p["name"])}</title>
  <meta name="description" content="{esc(proj["summary"])}" />
{GOOGLE_FONTS}
  <link rel="stylesheet" href="../css/style.css?v=1796987877" />
</head>
<body>
  <header>
    <div class="container">
      <nav>
        <a href="../index.html" class="logo">ankitkumar<span>.cv</span></a>
        <div class="nav-links">
          <a href="../index.html#projects">Case Studies</a>
          <a href="../index.html#contact">Contact</a>
          <button class="theme-btn" id="themeToggle">🌙 Dark</button>
        </div>
      </nav>
    </div>
  </header>

  <main class="container">
    <div class="case-content">
      <a href="../index.html#projects" class="back-link">← Back to Executive Portfolio</a>
      <span class="badge">{esc(proj["meta"])}</span>
      <h1>{esc(proj["title"])}</h1>
      <p>{esc(proj["summary"])}</p>
{cta_html}
{wb_html}
{chr(10).join(sec_blocks)}
    </div>
  </main>

  <script src="../js/main.js?v=1796987877"></script>
</body>
</html>
"""
            with open(page_rel, "w", encoding="utf-8") as pf:
                pf.write(page_html)

        cards_html.append(f"""        <article class="card" data-category="{esc(proj["category"])}">
          <div class="card-meta">{esc(proj["meta"])}</div>
          <h3>{esc(proj["title"])}</h3>
{kpi_html}          <p>{esc(proj["summary"])}</p>
          <div class="tags">
            {tags_html}
          </div>
          {link_html}
        </article>""")

    exp_html = []
    for item in experience:
        exp_html.append(f"""      <div class="timeline-item">
        <div class="timeline-header">
          <span class="timeline-role">{esc(item["role"])}</span>
          <span class="timeline-date">{esc(item["date"])}</span>
        </div>
        <div class="timeline-org">{esc(item["org"])}</div>
        <p>{esc(item["description"])}</p>
      </div>""")

    highlights_html = ""
    if highlights:
        hl_cards = []
        for h in highlights:
            hl_cards.append(f"""        <div class="timeline-item">
          <div class="timeline-header">
            <span class="timeline-role">{esc(h["title"])}</span>
            <span class="timeline-date">{esc(h["date"])}</span>
          </div>
          <div class="timeline-org">{esc(h["org"])}</div>
          <p>{esc(h["description"])}</p>
        </div>""")
        highlights_html = f"""
    <section id="credentials">
      <h2 class="section-title">Case Competitions &amp; Credentials</h2>
      <p class="section-sub">National B-school strategy engagements and process excellence certifications.</p>
      <div class="two-col-grid">
{chr(10).join(hl_cards)}
      </div>
    </section>"""

    skills_html = "\n        ".join(f'<span class="skill-pill">{esc(s)}</span>' for s in skills)

    index_html = f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(p["name"])} — Strategy, Marketing &amp; Analytics</title>
  <meta name="description" content="{esc(p["tagline"])}" />
  <link rel="canonical" href="{esc(domain)}/" />

  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='22' fill='%231E3A8A'/%3E%3Ctext x='50%25' y='54%25' dominant-baseline='middle' text-anchor='middle' fill='white' font-family='Georgia,serif' font-weight='700' font-size='44'%3EAK%3C/text%3E%3C/svg%3E" />

  <meta property="og:type" content="website" />
  <meta property="og:url" content="{esc(domain)}/" />
  <meta property="og:title" content="{esc(p["name"])} — Strategy, Marketing &amp; Analytics" />
  <meta property="og:description" content="{esc(p["tagline"])}" />
  <meta name="twitter:card" content="summary_large_image" />

  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "{esc(p["name"])}",
    "url": "{esc(domain)}",
    "alumniOf": {{
      "@type": "CollegeOrUniversity",
      "name": "{esc(p["university"])}"
    }},
    "jobTitle": "MBA Candidate",
    "sameAs": [
      "{esc(p["github"])}",
      "{esc(p["linkedin"])}"
    ]
  }}
  </script>

{GOOGLE_FONTS}
  <link rel="stylesheet" href="css/style.css?v=1796987877" />
</head>
<body>

  <header>
    <div class="container">
      <nav>
        <a href="#" class="logo">ankitkumar<span>.cv</span></a>
        <div class="nav-links">
          <a href="#projects">Case Studies</a>
          <a href="#experience">Leadership</a>
          <a href="#credentials">Credentials</a>
          <a href="#skills">Toolkit</a>
          <a href="#contact">Contact</a>
          <button class="theme-btn" id="themeToggle" aria-label="Toggle theme">🌙 Dark</button>
        </div>
      </nav>
    </div>
  </header>

  <main class="container">
        <section class="hero">
      <div class="hero-identity">
        {avatar_html}
        <div class="hero-identity-text">
          <span class="badge">{esc(p["badge"])}</span>
          <div class="role-pills">
            {roles_html}
          </div>
          <h1>{esc(p["name"])}</h1>
        </div>
      </div>
      <p class="hero-bio">{esc(p["tagline"])}</p>
      <div class="cta-row">
        {resume_btn}
        <a href="#projects" class="btn btn-secondary">Explore Case Studies</a>
        <a href="#contact" class="btn btn-secondary">Get in Touch</a>
      </div>


      <div class="impact-strip">
{chr(10).join(impact_cards)}
      </div>
    </section>

    <section id="projects">
      <div class="section-header">
        <div>
          <h2 class="section-title">Featured Case Studies &amp; Models</h2>
          <p class="section-sub" style="margin-bottom: 0;">Interactive view-only financial &amp; operational models with live formula inspection.</p>
        </div>
        <div class="filter-bar" role="group" aria-label="Filter projects">
          <button class="filter-btn active" data-filter="all">All</button>
          <button class="filter-btn" data-filter="strategy">Strategy</button>
          <button class="filter-btn" data-filter="analytics">Analytics</button>
          <button class="filter-btn" data-filter="automation">Automation</button>
        </div>
      </div>

      <div class="grid" id="projectGrid">
{chr(10).join(cards_html)}
      </div>
    </section>

    <section id="experience">
      <h2 class="section-title">Leadership &amp; Education</h2>
{chr(10).join(exp_html)}
    </section>
{highlights_html}
    <section id="skills">
      <h2 class="section-title">Analytical &amp; Strategic Toolkit</h2>
      <div class="skills-wrap">
        {skills_html}
      </div>
    </section>

    <section id="contact">
      <h2 class="section-title">Get in Touch</h2>
      <p class="section-sub">Open to summer internship opportunities, consulting projects, and live model walkthroughs.</p>

      <div class="copy-grid">
        <div class="copy-card" data-copy="{esc(p.get('phone', '637659412'))}" data-label="Phone">
          <div class="copy-card-top"><span>📞 Phone</span><span class="copy-badge">Tap to copy</span></div>
          <div class="copy-value">{esc(p.get('phone', '637659412'))}</div>
        </div>
        <div class="copy-card" data-copy="{esc(p['email'])}" data-label="Gmail">
          <div class="copy-card-top"><span>✉️ Gmail</span><span class="copy-badge">Tap to copy</span></div>
          <div class="copy-value">{esc(p['email'])}</div>
        </div>
        <div class="copy-card" data-copy="{esc(p['linkedin'])}" data-label="LinkedIn">
          <div class="copy-card-top"><span>💼 LinkedIn</span><span class="copy-badge">Tap to copy</span></div>
          <div class="copy-value">linkedin.com/in/ankit-kumar</div>
          <a href="{esc(p['linkedin'])}" target="_blank" rel="noopener" class="copy-open-link">Open Profile ↗</a>
        </div>
        <div class="copy-card" data-copy="{esc(p['github'])}" data-label="GitHub">
          <div class="copy-card-top"><span>💻 GitHub</span><span class="copy-badge">Tap to copy</span></div>
          <div class="copy-value">github.com/Neroyadav</div>
          <a href="{esc(p['github'])}" target="_blank" rel="noopener" class="copy-open-link">Open GitHub ↗</a>
        </div>
      </div>

      <form id="contactForm" class="contact-form" action="https://api.web3forms.com/submit" method="POST">
        <input type="hidden" name="access_key" value="{esc(p["web3forms_key"])}" />
        <input type="hidden" name="subject" value="New message from ankitkumar.cv" />

        <div class="form-row">
          <input type="text" name="name" placeholder="Your Name" required />
          <input type="email" name="email" placeholder="Your Email" required />
        </div>
        <textarea name="message" rows="4" placeholder="Your message..." required></textarea>
        <button type="submit" class="btn btn-primary">Send Message</button>
        <p id="formStatus" class="form-status"></p>
      </form>
    </section>
  </main>

  <footer>
    <div class="container">
      <div class="contact-links">
        <a href="mailto:{esc(p["email"])}">Email</a>
        <a href="{esc(p["linkedin"])}" target="_blank" rel="noopener">LinkedIn</a>
        <a href="{esc(p["github"])}" target="_blank" rel="noopener">GitHub</a>
      </div>
      <p>© <span id="year"></span> {esc(p["name"])} · DoMS, NIT Trichy</p>
    </div>
  </footer>

  <script src="js/main.js?v=1796987877"></script>
</body>
</html>
"""
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(index_html)

    if build_resume_page(p, domain, str(int(__import__("time").time()))):
        sitemap_urls.append(f"  <url>\n    <loc>{esc(domain)}/pages/resume.html</loc>\n    <priority>0.9</priority>\n  </url>")

    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(sitemap_urls)}
</urlset>
"""
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap_xml)

    robots_txt = f"User-agent: *\nAllow: /\n\nSitemap: {domain}/sitemap.xml\n"
    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(robots_txt)

    print("Rebuilt MBB Executive Brief portfolio, interactive Excel pages, sitemap.xml, and robots.txt!")

def git_push():
    print("\nSyncing with GitHub...")
    subprocess.run(["git", "add", "."], check=True)
    res = subprocess.run(["git", "commit", "-m", "Apply MBB Executive Brief theme & layout"], capture_output=True, text=True)
    subprocess.run(["git", "pull", "origin", "main", "--rebase"], check=False)
    if "nothing to commit" in res.stdout.lower():
        print("No new changes to commit.")
    else:
        subprocess.run(["git", "push", "origin", "main"], check=True)
        print("Pushed live to GitHub! Refresh https://ankitkumar.cv in ~60 seconds.")


# === Executive Resume Page Generator ===
def build_resume_page(*args):
    if not os.path.exists("data/resume.json"):
        return
    with open("data/portfolio.json", "r", encoding="utf-8") as f:
        p = json.load(f)["profile"]
    domain = p["domain"].rstrip("/")
    with open("data/resume.json", "r", encoding="utf-8") as f:
        r = json.load(f)
    hdr = r.get("header", {})
    pdf_path = hdr.get("pdf_file", "assets/Ankit_Kumar_Resume.pdf")
    dl_btn = '<a href="../' + esc(pdf_path) + '" class="btn btn-primary" download>Download Resume (PDF)</a>' if os.path.exists(pdf_path) else '<button type="button" class="btn btn-primary" onclick="window.print()">Download Resume (PDF)</button>'

    edu_blocks = ['<div class="resume-entry"><div class="resume-entry-head"><span class="resume-entry-title">' + esc(e["degree"]) + '</span><span class="resume-entry-meta">' + esc(e["period"]) + '</span></div><div class="resume-entry-sub">' + esc(e["institution"]) + '</div><p class="resume-summary" style="margin-top:4px;font-size:0.89rem;color:var(--muted);">' + esc(e.get("details", "")) + '</p></div>' for e in r.get("education", [])]
    lead_blocks = ['<div class="resume-entry"><div class="resume-entry-head"><span class="resume-entry-title">' + esc(it["role"]) + '</span><span class="resume-entry-meta">' + esc(it["period"]) + '</span></div><div class="resume-entry-sub">' + esc(it["organization"]) + '</div><ul class="resume-list">' + "".join(["<li>" + esc(b) + "</li>" for b in it.get("bullets", [])]) + '</ul></div>' for it in r.get("leadership", [])]
    proj_blocks = []
    for pr in r.get("projects", []):
        slug = pr.get("slug", "")
        t_html = '<a href="' + esc(slug) + '.html">' + esc(pr["title"]) + ' ↗</a>' if slug and os.path.exists("pages/" + slug + ".html") else esc(pr["title"])
        proj_blocks.append('<div class="resume-entry"><div class="resume-entry-head"><span class="resume-entry-title">' + t_html + '</span><span class="resume-entry-meta">' + esc(pr.get("tag", "")) + '</span></div><ul class="resume-list">' + "".join(["<li>" + esc(b) + "</li>" for b in pr.get("bullets", [])]) + '</ul></div>')

    comp_items = "".join(["<li>" + esc(c) + "</li>" for c in r.get("competitions_and_certs", [])])
    skill_rows = "".join(['<div class="resume-skill-row"><strong>' + esc(cat) + ':</strong> ' + esc(val) + '</div>' for cat, val in r.get("skills", {}).items()])
    v = str(int(__import__("time").time()))
    phone_val = hdr.get("phone", p.get("phone", "637659412"))
    email_val = hdr.get("email", p["email"])
    li_val = hdr.get("linkedin", p["linkedin"])
    gh_val = hdr.get("github", p["github"])

    resume_html = (
        '<!DOCTYPE html><html lang="en" data-theme="light"><head><meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1.0" />'
        '<title>Resume — ' + esc(hdr.get("name", p["name"])) + '</title>' + GOOGLE_FONTS + '<link rel="stylesheet" href="../css/style.css?v=' + v + '" /></head><body>'
        '<header><div class="container"><nav><a href="../index.html" class="logo">ankitkumar<span>.cv</span></a>'
        '<div class="nav-links"><a href="../index.html#projects">Case Studies</a><a href="../index.html#experience">Leadership</a>'
        '<a href="resume.html" style="color:var(--accent);font-weight:700;">Resume</a><a href="../index.html#contact">Contact</a>'
        '<button class="theme-btn" id="themeToggle">🌙 Dark</button></div></nav></div></header>'
        '<main class="container"><div class="resume-wrapper">'
        '<div class="resume-topbar no-print"><a href="../index.html" class="back-link" style="margin-bottom:0;">← Back to Portfolio</a>'
        '<div class="cta-row">' + dl_btn + '<button type="button" class="btn btn-secondary" onclick="window.print()">Print Page</button></div></div>'
        '<article class="resume-sheet"><div class="resume-header">'
        '<h1>' + esc(hdr.get("name", p["name"])) + '</h1><div class="resume-headline">' + esc(hdr.get("headline", "")) + '</div>'
        '<div class="resume-contact-bar">'
        '<button type="button" class="resume-copy-pill" data-copy="' + esc(phone_val) + '" data-label="Phone">📞 ' + esc(phone_val) + ' · Tap to copy</button>'
        '<button type="button" class="resume-copy-pill" data-copy="' + esc(email_val) + '" data-label="Gmail">✉️ ' + esc(email_val) + ' · Tap to copy</button>'
        '<button type="button" class="resume-copy-pill" data-copy="' + esc(li_val) + '" data-label="LinkedIn">💼 LinkedIn · Tap to copy</button>'
        '<button type="button" class="resume-copy-pill" data-copy="' + esc(gh_val) + '" data-label="GitHub">💻 GitHub · Tap to copy</button>'
        '</div></div>'
        '<div class="resume-section"><div class="resume-sec-title">Executive Profile</div><p class="resume-summary">' + esc(r.get("summary", "")) + '</p></div>'
        '<div class="resume-section"><div class="resume-sec-title">Education</div>' + "".join(edu_blocks) + '</div>'
        '<div class="resume-section"><div class="resume-sec-title">Positions of Responsibility</div>' + "".join(lead_blocks) + '</div>'
        '<div class="resume-section"><div class="resume-sec-title">Featured Projects &amp; Analytical Models</div>' + "".join(proj_blocks) + '</div>'
        '<div class="resume-section"><div class="resume-sec-title">Case Competitions &amp; Certifications</div><ul class="resume-list">' + comp_items + '</ul></div>'
        '<div class="resume-section"><div class="resume-sec-title">Core Skills &amp; Analytical Toolkit</div>' + skill_rows + '</div>'
        '</article>'
        '<div class="resume-bottom-bar no-print"><div class="resume-bottom-text"><strong>Want an offline copy of this resume?</strong>Download a clean PDF version or schedule a walkthrough.</div>'
        '<div class="cta-row">' + dl_btn + '<a href="../index.html#contact" class="btn btn-secondary">Get in Touch</a></div></div>'
        '</div></main>'
        '<footer><div class="container"><div class="contact-links">'
        '<a href="mailto:' + esc(email_val) + '">Email</a><a href="' + esc(li_val) + '" target="_blank" rel="noopener">LinkedIn</a><a href="' + esc(gh_val) + '" target="_blank" rel="noopener">GitHub</a>'
        '</div><p>© <span id="year"></span> ' + esc(p["name"]) + ' · DoMS, NIT Trichy</p></div></footer>'
        '<script src="../js/main.js?v=' + v + '"></script></body></html>'
    )
    with open("pages/resume.html", "w", encoding="utf-8") as rf:
        rf.write(resume_html)
    if os.path.exists("sitemap.xml"):
        sm = open("sitemap.xml", "r", encoding="utf-8").read()
        if "pages/resume.html" not in sm:
            nl = chr(10)
            sm = sm.replace("</urlset>", "  <url>" + nl + "    <loc>" + esc(domain) + "/pages/resume.html</loc>" + nl + "    <priority>0.9</priority>" + nl + "  </url>" + nl + "</urlset>")
            open("sitemap.xml", "w", encoding="utf-8").write(sm)
    print("Built pages/resume.html successfully!")
    return True

if __name__ == "__main__":
    build_site()
    if "--build-only" not in sys.argv:
        git_push()
