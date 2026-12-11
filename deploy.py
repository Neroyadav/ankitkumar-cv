import os
import re
import json
import html
import time
import subprocess
import sys


def esc(text):
    return html.escape(str(text), quote=True)


GOOGLE_FONTS = """  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />"""

COPY_SVG = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>'


def sanitize_assets():
    if os.path.exists("js/main.js"):
        js = open("js/main.js", "r", encoding="utf-8").read()
        js = js.replace("'☀️ Light'", "'Light'").replace("'🌙 Dark'", "'Dark'")
        js = js.replace("'✓ Copied '", "'Copied '").replace("'✓ Copied'", "'Copied'")
        with open("js/main.js", "w", encoding="utf-8") as f:
            f.write(js)

    if os.path.exists("css/style.css"):
        css = open("css/style.css", "r", encoding="utf-8").read()
        marker = "/* === Executive Contact Card Polish === */"
        polish_css = f"""{marker}
.contact-card-badge {{
  display: inline-flex;
  align-items: center;
  gap: 5px;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}}
.resume-contact-sep {{
  color: var(--border);
  user-select: none;
}}
"""
        if marker not in css:
            with open("css/style.css", "w", encoding="utf-8") as f:
                f.write(css.rstrip() + "\n\n" + polish_css)


def render_executive_brief(brief):
    if not brief:
        return ""
    return f"""
      <div class="exec-brief-box">
        <div class="exec-brief-header">
          <span class="exec-brief-title">Executive Brief · Consulting Synthesis</span>
          <span class="exec-brief-tag">SCQA / Pyramid Summary</span>
        </div>
        <div class="exec-brief-grid">
          <div class="exec-brief-cell">
            <div class="exec-brief-label">01 · Business Problem</div>
            <p class="exec-brief-text">{esc(brief.get("problem", ""))}</p>
          </div>
          <div class="exec-brief-cell">
            <div class="exec-brief-label">02 · Dataset &amp; Methodology</div>
            <p class="exec-brief-text">{esc(brief.get("dataset", ""))}</p>
          </div>
          <div class="exec-brief-cell highlight-cell">
            <div class="exec-brief-label">03 · Core Analytical Finding</div>
            <p class="exec-brief-text">{esc(brief.get("finding", ""))}</p>
          </div>
          <div class="exec-brief-cell highlight-cell">
            <div class="exec-brief-label">04 · Strategic Recommendation</div>
            <p class="exec-brief-text">{esc(brief.get("recommendation", ""))}</p>
          </div>
        </div>
      </div>"""


def render_action_chart(chart_type):
    if chart_type == "upi-cap":
        return """
      <figure class="action-chart-card">
        <div class="action-chart-kicker">Exhibit 1 · Market Concentration &amp; Regulatory Stress-Test</div>
        <h3 class="action-chart-headline">Enforcing a 30% Market-Share Cap Shifts 4.53 Bn Monthly Txns to Challengers and Cuts HHI by &gt;1,000 Points</h3>
        <p class="action-chart-sub">UPI Ecosystem Volume Share (% of 25.47 Bn Monthly Transactions) — Pre-Cap Baseline vs. Post-30% Cap Redistribution</p>
        <div class="action-chart-legend">
          <span class="legend-item"><span class="legend-swatch" style="background: var(--accent);"></span>Pre-Cap Actual Share</span>
          <span class="legend-item"><span class="legend-swatch" style="background: var(--gold);"></span>Post-30% Cap Projected Share</span>
        </div>
        <div class="action-svg-wrap">
          <svg viewBox="0 0 760 235" role="img" aria-label="Grouped horizontal bar chart showing UPI market share pre-cap versus post-30% cap">
            <!-- Vertical Gridlines (0% to 50%, scale: x = 190 + pct * 9.6) -->
            <line x1="190" y1="16" x2="190" y2="195" stroke="var(--border)" stroke-width="1" />
            <line x1="286" y1="16" x2="286" y2="195" stroke="var(--border)" stroke-dasharray="3,3" stroke-width="1" />
            <line x1="382" y1="16" x2="382" y2="195" stroke="var(--border)" stroke-dasharray="3,3" stroke-width="1" />
            <line x1="478" y1="16" x2="478" y2="195" stroke="var(--excel)" stroke-dasharray="5,4" stroke-width="1.5" />
            <line x1="574" y1="16" x2="574" y2="195" stroke="var(--border)" stroke-dasharray="3,3" stroke-width="1" />
            <line x1="670" y1="16" x2="670" y2="195" stroke="var(--border)" stroke-dasharray="3,3" stroke-width="1" />

            <!-- 30% Regulatory Cap Callout -->
            <text x="478" y="11" text-anchor="middle" fill="var(--excel)" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700">30% NPCI CAP</text>

            <!-- Row 1: PhonePe (45.6% -> 30.0%) -->
            <text x="178" y="44" text-anchor="end" fill="var(--text)" font-family="Plus Jakarta Sans, sans-serif" font-size="13" font-weight="700">PhonePe</text>
            <text x="178" y="60" text-anchor="end" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="11">11.61 Bn → 7.64 Bn</text>
            <rect x="190" y="28" width="437.8" height="17" rx="3" fill="var(--accent)" />
            <text x="635" y="41" fill="var(--text)" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">45.6%</text>
            <rect x="190" y="48" width="288.0" height="17" rx="3" fill="var(--gold)" />
            <text x="486" y="61" fill="var(--gold)" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">30.0% (-15.6 pp)</text>

            <!-- Row 2: Google Pay (32.2% -> 30.0%) -->
            <text x="178" y="104" text-anchor="end" fill="var(--text)" font-family="Plus Jakarta Sans, sans-serif" font-size="13" font-weight="700">Google Pay</text>
            <text x="178" y="120" text-anchor="end" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="11">8.20 Bn → 7.64 Bn</text>
            <rect x="190" y="88" width="309.1" height="17" rx="3" fill="var(--accent)" />
            <text x="507" y="101" fill="var(--text)" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">32.2%</text>
            <rect x="190" y="108" width="288.0" height="17" rx="3" fill="var(--gold)" />
            <text x="486" y="121" fill="var(--gold)" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">30.0% (-2.2 pp)</text>

            <!-- Row 3: Paytm & Challengers (22.2% -> 40.0%) -->
            <text x="178" y="164" text-anchor="end" fill="var(--text)" font-family="Plus Jakarta Sans, sans-serif" font-size="13" font-weight="700">Paytm &amp; Challengers</text>
            <text x="178" y="180" text-anchor="end" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="11">5.66 Bn → 10.19 Bn</text>
            <rect x="190" y="148" width="213.1" height="17" rx="3" fill="var(--accent)" />
            <text x="411" y="161" fill="var(--text)" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">22.2%</text>
            <rect x="190" y="168" width="384.0" height="17" rx="3" fill="var(--excel)" />
            <text x="582" y="181" fill="var(--excel)" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">40.0% (+17.8 pp)</text>

            <!-- X-Axis Labels -->
            <text x="190" y="214" text-anchor="middle" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">0%</text>
            <text x="286" y="214" text-anchor="middle" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">10%</text>
            <text x="382" y="214" text-anchor="middle" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">20%</text>
            <text x="478" y="214" text-anchor="middle" fill="var(--excel)" font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700">30%</text>
            <text x="574" y="214" text-anchor="middle" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">40%</text>
            <text x="670" y="214" text-anchor="middle" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">50%</text>
          </svg>
        </div>
        <div class="action-chart-footnote">
          <span>Source: NPCI &amp; RBI 103-Month Payment Series (Oct–Nov 2026 Run-Rate)</span>
          <span>HHI Impact: ~3,450 → ~2,420 (-1,030 pts) · ₹5.61 Lakh Cr/mo Redistributed</span>
        </div>
      </figure>"""

    if chart_type == "qcom-friction":
        return """
      <figure class="action-chart-card">
        <div class="action-chart-kicker">Exhibit 1 · NLP Root-Cause Decomposition (n = 4,620 Reviews)</div>
        <h3 class="action-chart-headline">Post-Order Friction (50.7%) Outweighs 10-Minute Delivery Delays (7.4%) by ~7x as the Primary Churn Driver</h3>
        <p class="action-chart-sub">Share of Negative Customer Complaints Across Blinkit, Zepto &amp; JioMart (H2 Date-Window Normalized)</p>
        <div class="action-chart-legend">
          <span class="legend-item"><span class="legend-swatch" style="background: var(--gold);"></span>Post-Order Friction (50.7% Combined)</span>
          <span class="legend-item"><span class="legend-swatch" style="background: var(--accent);"></span>Order &amp; App Experience</span>
          <span class="legend-item"><span class="legend-swatch" style="background: var(--muted);"></span>Last-Mile Delivery SLA</span>
        </div>
        <div class="action-svg-wrap">
          <svg viewBox="0 0 760 245" role="img" aria-label="Horizontal bar chart showing NLP complaint drivers in quick-commerce">
            <!-- Gridlines (0% to 40%, scale: x = 225 + pct * 11.5) -->
            <line x1="225" y1="12" x2="225" y2="205" stroke="var(--border)" stroke-width="1" />
            <line x1="340" y1="12" x2="340" y2="205" stroke="var(--border)" stroke-dasharray="3,3" stroke-width="1" />
            <line x1="455" y1="12" x2="455" y2="205" stroke="var(--border)" stroke-dasharray="3,3" stroke-width="1" />
            <line x1="570" y1="12" x2="570" y2="205" stroke="var(--border)" stroke-dasharray="3,3" stroke-width="1" />
            <line x1="685" y1="12" x2="685" y2="205" stroke="var(--border)" stroke-dasharray="3,3" stroke-width="1" />

            <!-- Bar 1: Refunds & Cancellations (32.9%) -->
            <text x="213" y="36" text-anchor="end" fill="var(--text)" font-family="Plus Jakarta Sans, sans-serif" font-size="12.5" font-weight="700">Refunds &amp; Cancellations</text>
            <rect x="225" y="20" width="378.4" height="22" rx="4" fill="var(--gold)" />
            <text x="612" y="35" fill="var(--gold)" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700">32.9% (#1 Driver)</text>

            <!-- Bar 2: Product Quality & Missing Items (24.1%) -->
            <text x="213" y="74" text-anchor="end" fill="var(--text)" font-family="Plus Jakarta Sans, sans-serif" font-size="12.5" font-weight="600">Product Quality &amp; Missing SKUs</text>
            <rect x="225" y="58" width="277.2" height="22" rx="4" fill="var(--accent)" />
            <text x="510" y="73" fill="var(--text)" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700">24.1%</text>

            <!-- Bar 3: Customer Support Breakdown (17.8%) -->
            <text x="213" y="112" text-anchor="end" fill="var(--text)" font-family="Plus Jakarta Sans, sans-serif" font-size="12.5" font-weight="700">Customer Support Breakdown</text>
            <rect x="225" y="96" width="204.7" height="22" rx="4" fill="var(--gold)" />
            <text x="438" y="111" fill="var(--gold)" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700">17.8% (Post-Order)</text>

            <!-- Bar 4: Pricing, Fees & App UX (17.8%) -->
            <text x="213" y="150" text-anchor="end" fill="var(--text)" font-family="Plus Jakarta Sans, sans-serif" font-size="12.5" font-weight="600">Pricing, Fees &amp; App UX</text>
            <rect x="225" y="134" width="204.7" height="22" rx="4" fill="var(--accent)" />
            <text x="438" y="149" fill="var(--text)" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700">17.8%</text>

            <!-- Bar 5: Delivery Delay (7.4%) -->
            <text x="213" y="188" text-anchor="end" fill="var(--muted)" font-family="Plus Jakarta Sans, sans-serif" font-size="12.5" font-weight="600">Delivery Delay (10-Min SLA)</text>
            <rect x="225" y="172" width="85.1" height="22" rx="4" fill="var(--muted)" />
            <text x="318" y="187" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700">7.4% (Lowest)</text>

            <!-- X-Axis -->
            <text x="225" y="224" text-anchor="middle" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">0%</text>
            <text x="340" y="224" text-anchor="middle" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">10%</text>
            <text x="455" y="224" text-anchor="middle" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">20%</text>
            <text x="570" y="224" text-anchor="middle" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">30%</text>
            <text x="685" y="224" text-anchor="middle" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">40%</text>
          </svg>
        </div>
        <div class="action-chart-footnote">
          <span>Source: Multi-Label NLP Audit of 4,620 App Reviews (1,540 per Platform)</span>
          <span>CX Benchmark: Blinkit 2.55★ vs. Zepto 1.53★ &amp; JioMart 1.50★</span>
        </div>
      </figure>"""

    if chart_type == "rfm-pareto":
        return """
      <figure class="action-chart-card">
        <div class="action-chart-kicker">Exhibit 1 · RFM Value Concentration &amp; Return Leakage Audit</div>
        <h3 class="action-chart-headline">335 At-Risk VIPs Hold £650K in Prior Spend, While 2 Outlier SKUs Drive 52.1% (£246K) of Return Leakage</h3>
        <p class="action-chart-sub">Reconciled Revenue Across 4,334 Active Wholesale Buyers (£7.74M Net) and £471.8K Total Returns Across 3,659 SKUs</p>
        <div class="action-svg-wrap">
          <svg viewBox="0 0 760 245" role="img" aria-label="Chart showing RFM segment revenue and 2-SKU return leakage concentration">
            <!-- Section A Header -->
            <text x="195" y="18" fill="var(--accent)" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700">A. NET REVENUE BY RFM SEGMENT (4,334 BUYERS)</text>

            <!-- RFM Bars (scale: £4.12M -> 360px, ~87.4px per £1M) -->
            <text x="183" y="48" text-anchor="end" fill="var(--text)" font-family="Plus Jakarta Sans, sans-serif" font-size="12" font-weight="700">Champions (862)</text>
            <rect x="195" y="34" width="360.0" height="19" rx="3" fill="var(--accent)" />
            <text x="563" y="48" fill="var(--text)" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">£4.12M (53.2%)</text>

            <text x="183" y="76" text-anchor="end" fill="var(--text)" font-family="Plus Jakarta Sans, sans-serif" font-size="12" font-weight="600">Loyalists (1,740)</text>
            <rect x="195" y="62" width="216.7" height="19" rx="3" fill="var(--accent)" opacity="0.78" />
            <text x="420" y="76" fill="var(--text)" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">£2.48M (32.0%)</text>

            <text x="183" y="104" text-anchor="end" fill="var(--gold)" font-family="Plus Jakarta Sans, sans-serif" font-size="12" font-weight="700">At-Risk VIPs (335)</text>
            <rect x="195" y="90" width="56.8" height="19" rx="3" fill="var(--gold)" />
            <text x="260" y="104" fill="var(--gold)" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">£650.0K (8.4% — Win-Back Target)</text>

            <text x="183" y="132" text-anchor="end" fill="var(--muted)" font-family="Plus Jakarta Sans, sans-serif" font-size="12" font-weight="600">Hibernating (1,397)</text>
            <rect x="195" y="118" width="42.8" height="19" rx="3" fill="var(--muted)" />
            <text x="246" y="132" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">£490.0K (6.3%)</text>

            <!-- Divider -->
            <line x1="20" y1="154" x2="740" y2="154" stroke="var(--border)" stroke-width="1" />

            <!-- Section B Header -->
            <text x="195" y="176" fill="var(--gold)" font-family="JetBrains Mono, monospace" font-size="11" font-weight="700">B. RETURN LEAKAGE CONCENTRATION (£471.8K TOTAL RETURNS)</text>

            <!-- Stacked 100% Bar (x=195, total width=510px) -->
            <rect x="195" y="188" width="265.7" height="26" rx="4" fill="var(--gold)" />
            <text x="328" y="205" text-anchor="middle" fill="#FFFFFF" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">2 Outlier SKUs: £246.0K (52.1%)</text>

            <rect x="464" y="188" width="241.0" height="26" rx="4" fill="var(--excel)" />
            <text x="584" y="205" text-anchor="middle" fill="#FFFFFF" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="700">Other 3,657 SKUs: £225.8K (47.9%)</text>

            <text x="195" y="232" fill="var(--muted)" font-family="JetBrains Mono, monospace" font-size="10.5">0.05% of SKUs drive &gt;50% of return losses · Excluding 2 anomalies reveals a 2.6% clean return rate</text>
          </svg>
        </div>
        <div class="action-chart-footnote">
          <span>Source: 541,909 UK Wholesale Records Reconciled via Data Hygiene Waterfall</span>
          <span>80/20 Pareto: Top 732 SKUs (20%) Generate 80.4% of Net Revenue</span>
        </div>
      </figure>"""

    return ""


def render_stock_screener(screener_rows):
    if not screener_rows:
        return ""
    sectors = []
    for r in screener_rows:
        if r["sector"] not in sectors:
            sectors.append(r["sector"])

    pills = ['<button type="button" class="sector-pill active" data-sector="all">All Sectors (100-Stock Sample)</button>']
    for s in sectors:
        pills.append(f'<button type="button" class="sector-pill" data-sector="{esc(s)}">{esc(s)}</button>')

    trs = []
    for r in screener_rows:
        badge_cls = "garp-badge strong" if "Strong" in r["signal"] else "garp-badge"
        trs.append(
            f'<tr data-sector="{esc(r["sector"])}" data-pe="{esc(r["pe"])}" data-growth="{esc(r["eps_growth"])}" data-roe="{esc(r["roe"])}">'
            f'<td><strong>{esc(r["company"])}</strong></td>'
            f'<td>{esc(r["sector"])}</td>'
            f'<td class="mono">{esc(r["pe"])}x</td>'
            f'<td class="mono">{esc(r["pb"])}x</td>'
            f'<td class="mono">+{esc(r["eps_growth"])}%</td>'
            f'<td class="mono">{esc(r["roe"])}%</td>'
            f'<td><span class="{badge_cls}">{esc(r["signal"])}</span></td>'
            f'</tr>'
        )

    return f"""
      <div class="screener-shell" id="stockScreener">
        <div class="screener-topbar">
          <h3 class="screener-title">Interactive Equity Screening Matrix (AskMarkets 100-Stock Dataset)</h3>
          <span class="exec-brief-tag">Click Sector Pills to Recalculate Multiples</span>
        </div>
        <div class="screener-controls">
          {"".join(pills)}
        </div>
        <div class="screener-kpis">
          <div class="screener-kpi-card"><div class="screener-kpi-label">Filtered Cohort</div><div class="screener-kpi-val" id="scr-count">12 Leaders</div></div>
          <div class="screener-kpi-card"><div class="screener-kpi-label">Cohort Avg P/E</div><div class="screener-kpi-val" id="scr-pe">24.8x</div></div>
          <div class="screener-kpi-card"><div class="screener-kpi-label">Avg Earnings Growth</div><div class="screener-kpi-val" id="scr-growth">+19.4%</div></div>
          <div class="screener-kpi-card"><div class="screener-kpi-label">Avg Return on Equity</div><div class="screener-kpi-val" id="scr-roe">21.6%</div></div>
        </div>
        <div class="screener-table-wrap">
          <table class="screener-table">
            <thead>
              <tr>
                <th>Company</th>
                <th>Sector</th>
                <th>P/E</th>
                <th>P/B</th>
                <th>3Y EPS CAGR</th>
                <th>ROE</th>
                <th>GARP Screen</th>
              </tr>
            </thead>
            <tbody id="stockScreenerBody">
              {"".join(trs)}
            </tbody>
          </table>
        </div>
      </div>"""


def render_pipeline_diagram(pipeline):
    if not pipeline:
        return ""
    steps_html = []
    steps = pipeline.get("steps", [])
    for idx, st in enumerate(steps):
        cls = "pipeline-step final-step" if idx == len(steps) - 1 else "pipeline-step"
        steps_html.append(f"""          <div class="{cls}">
            <div class="pipeline-step-num">{esc(st["stage"])}</div>
            <div class="pipeline-step-title">{esc(st["title"])}</div>
            <p class="pipeline-step-desc">{esc(st["desc"])}</p>
          </div>""")

    metrics_html = []
    for m in pipeline.get("metrics", []):
        metrics_html.append(f"""          <div class="screener-kpi-card">
            <div class="screener-kpi-label">{esc(m["label"])}</div>
            <div class="screener-kpi-val">{esc(m["value"])}</div>
          </div>""")

    return f"""
      <div class="pipeline-card" id="pipelineArchitecture">
        <div class="action-chart-kicker">System Architecture · End-to-End Automated Workflow</div>
        <h3 class="action-chart-headline">{esc(pipeline.get("headline", "Automated Competition Intelligence Pipeline"))}</h3>
        <p class="action-chart-sub">{esc(pipeline.get("subhead", ""))}</p>
        <div class="pipeline-grid">
{chr(10).join(steps_html)}
        </div>
        <div class="pipeline-metrics">
{chr(10).join(metrics_html)}
        </div>
      </div>"""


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
          <span>WORKBOOK · {filename}</span>
          <span class="excel-badge">View-Only Interactive Preview · Download Disabled</span>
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
    phone_val = hdr.get("phone", p.get("phone", "+91 6387659412"))
    email_val = hdr.get("email", p["email"])
    linkedin_val = hdr.get("linkedin", p["linkedin"])
    github_val = hdr.get("github", p["github"])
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
          <button class="theme-btn" id="themeToggle">Dark</button>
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
            <span>{esc(hdr.get("location", ""))}</span>
            <span class="resume-contact-sep">·</span>
            <span class="copy-pill" style="padding:3px 10px;font-size:0.78rem;" data-copy="{esc(phone_val)}" data-copy-label="Phone">{esc(phone_val)} <span class="copy-status">Copy</span></span>
            <span class="copy-pill" style="padding:3px 10px;font-size:0.78rem;" data-copy="{esc(email_val)}" data-copy-label="Email">{esc(email_val)} <span class="copy-status">Copy</span></span>
            <span class="copy-pill" style="padding:3px 10px;font-size:0.78rem;" data-copy="{esc(linkedin_val)}" data-copy-label="LinkedIn">LinkedIn <span class="copy-status">Copy</span> <a href="{esc(linkedin_val)}" target="_blank" rel="noopener" class="copy-open-link" title="Open LinkedIn">↗</a></span>
            <span class="copy-pill" style="padding:3px 10px;font-size:0.78rem;" data-copy="{esc(github_val)}" data-copy-label="GitHub">GitHub <span class="copy-status">Copy</span> <a href="{esc(github_val)}" target="_blank" rel="noopener" class="copy-open-link" title="Open GitHub">↗</a></span>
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
        <a href="mailto:{esc(email_val)}">Email</a>
        <a href="{esc(linkedin_val)}" target="_blank" rel="noopener">LinkedIn</a>
        <a href="{esc(github_val)}" target="_blank" rel="noopener">GitHub</a>
      </div>
      <p>© <span id="year"></span> {esc(p["name"])} · DoMS, NIT Trichy</p>
    </div>
  </footer>

  <script src="../js/main.js?v={ver}"></script>
</body>
</html>
"""
    with open("pages/resume.html", "w", encoding="utf-8") as rf:
        rf.write(resume_html)
    return True


def build_site():
    sanitize_assets()

    with open("data/portfolio.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    p = data["profile"]
    projects = data["projects"]
    experience = data["experience"]
    highlights = data.get("highlights", [])
    skills = data["skills"]
    domain = p["domain"].rstrip("/")
    phone = p.get("phone", "+91 6387659412")
    ver = str(int(time.time()))

    os.makedirs("pages", exist_ok=True)
    os.makedirs("assets", exist_ok=True)

    resume_btn = '<a href="pages/resume.html" class="btn btn-primary">View Resume</a>'

    avatar_path = p.get("avatar_file", "assets/profile.jpg")
    avatar_html = f'<img src="{esc(avatar_path)}" alt="{esc(p["name"])}" class="hero-avatar" />' if os.path.exists(avatar_path) else ""

    roles_html = "\n            ".join(f'<span class="role-pill">{esc(r)}</span>' for r in p.get("roles", []))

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

            brief_html = render_executive_brief(proj.get("executive_brief"))
            chart_html = render_action_chart(proj.get("chart_type", ""))
            screener_html = render_stock_screener(proj.get("screener_rows"))
            pipeline_html = render_pipeline_diagram(proj.get("pipeline"))
            wb_html = render_workbook(proj.get("workbook"))

            if wb_html:
                cta_html = (
                    '      <div class="cta-row" style="margin: 24px 0;">\n'
                    '        <a href="#workbookViewer" class="btn btn-primary">Explore Interactive Sheets Below ↓</a>\n'
                    '        <a href="../index.html#contact" class="btn btn-secondary">Request Live Walkthrough</a>\n'
                    '      </div>'
                )
            elif screener_html:
                cta_html = (
                    '      <div class="cta-row" style="margin: 24px 0;">\n'
                    '        <a href="#stockScreener" class="btn btn-primary">Open Interactive Screener Below ↓</a>\n'
                    '        <a href="../index.html#contact" class="btn btn-secondary">Request Dashboard Walkthrough</a>\n'
                    '      </div>'
                )
            elif proj.get("repo_url"):
                cta_html = (
                    f'      <div class="cta-row" style="margin: 24px 0;">\n'
                    f'        <a href="{esc(proj["repo_url"])}" target="_blank" rel="noopener" class="btn btn-primary">View Source Repository on GitHub ↗</a>\n'
                    f'        <a href="../index.html#contact" class="btn btn-secondary">Request Architecture Demo</a>\n'
                    f'      </div>'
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
  <link rel="stylesheet" href="../css/style.css?v={ver}" />
</head>
<body>
  <header>
    <div class="container">
      <nav>
        <a href="../index.html" class="logo">ankitkumar<span>.cv</span></a>
        <div class="nav-links">
          <a href="../index.html#projects">Case Studies</a>
          <a href="resume.html">Resume</a>
          <a href="../index.html#contact">Contact</a>
          <button class="theme-btn" id="themeToggle">Dark</button>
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
{brief_html}
{chart_html}
{screener_html}
{pipeline_html}
{wb_html}
{chr(10).join(sec_blocks)}
    </div>
  </main>

  <script src="../js/main.js?v={ver}"></script>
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
  <link rel="stylesheet" href="css/style.css?v={ver}" />
</head>
<body>

  <header>
    <div class="container">
      <nav>
        <a href="#" class="logo">ankitkumar<span>.cv</span></a>
        <div class="nav-links">
          <a href="#projects">Case Studies</a>
          <a href="#experience">Leadership</a>
          <a href="pages/resume.html">Resume</a>
          <a href="#credentials">Credentials</a>
          <a href="#skills">Toolkit</a>
          <a href="#contact">Contact</a>
          <button class="theme-btn" id="themeToggle" aria-label="Toggle theme">Dark</button>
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
      <p class="section-sub">Click any card below to copy direct contact details, or send a message.</p>

      <div class="contact-copy-grid">
        <div class="contact-copy-card" role="button" tabindex="0" data-copy="{esc(phone)}" data-copy-label="Phone">
          <div class="contact-card-top">
            <span class="contact-card-label">Phone</span>
            <span class="contact-card-badge">{COPY_SVG} Copy</span>
          </div>
          <div class="contact-card-value">{esc(phone)}</div>
        </div>
        <div class="contact-copy-card" role="button" tabindex="0" data-copy="{esc(p["email"])}" data-copy-label="Email">
          <div class="contact-card-top">
            <span class="contact-card-label">Email</span>
            <span class="contact-card-badge">{COPY_SVG} Copy</span>
          </div>
          <div class="contact-card-value">{esc(p["email"])}</div>
        </div>
        <div class="contact-copy-card" role="button" tabindex="0" data-copy="{esc(p["linkedin"])}" data-copy-label="LinkedIn">
          <div class="contact-card-top">
            <span class="contact-card-label">LinkedIn</span>
            <span class="contact-card-badge">{COPY_SVG} Copy</span>
          </div>
          <div class="contact-card-actions">
            <span class="contact-card-value">ankit-kumar-51733b2b2</span>
            <a href="{esc(p["linkedin"])}" target="_blank" rel="noopener" class="copy-open-link">Open ↗</a>
          </div>
        </div>
        <div class="contact-copy-card" role="button" tabindex="0" data-copy="{esc(p["github"])}" data-copy-label="GitHub">
          <div class="contact-card-top">
            <span class="contact-card-label">GitHub</span>
            <span class="contact-card-badge">{COPY_SVG} Copy</span>
          </div>
          <div class="contact-card-actions">
            <span class="contact-card-value">github.com/Neroyadav</span>
            <a href="{esc(p["github"])}" target="_blank" rel="noopener" class="copy-open-link">Open ↗</a>
          </div>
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

  <script src="js/main.js?v={ver}"></script>
</body>
</html>
"""
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(index_html)

    if build_resume_page(p, domain, ver):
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

    print("Rebuilt portfolio with Executive Brief boxes, Action Charts, Resume viewer, and Excel sheets!")


def git_push():
    print("\nSyncing with GitHub...")
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(["git", "commit", "-m", "Add Executive Brief callouts and consulting action charts to case pages"], capture_output=True, text=True)
    pull_res = subprocess.run(["git", "pull", "origin", "main", "--rebase"], capture_output=True, text=True)
    if pull_res.returncode != 0:
        subprocess.run(["git", "rebase", "--abort"], check=False)
        subprocess.run(["git", "pull", "origin", "main", "-X", "ours", "--no-edit"], check=False)
        build_site()
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "--amend", "--no-edit"], check=False)
    subprocess.run(["git", "push", "origin", "main"], check=True)
    print("Pushed live to GitHub! Refresh https://ankitkumar.cv in ~60 seconds.")


if __name__ == "__main__":
    build_site()
    if "--build-only" not in sys.argv:
        git_push()
