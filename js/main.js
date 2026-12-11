// === Theme Toggle (Defaults to MBB Executive Light Mode) ===
const themeToggle = document.getElementById('themeToggle');
const savedTheme = localStorage.getItem('theme') || 'light';
document.documentElement.setAttribute('data-theme', savedTheme);
if (themeToggle) {
  themeToggle.textContent = savedTheme === 'dark' ? 'Light' : 'Dark';
  themeToggle.addEventListener('click', () => {
    const current = document.documentElement.getAttribute('data-theme');
    const next = current === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    localStorage.setItem('theme', next);
    themeToggle.textContent = next === 'dark' ? 'Light' : 'Dark';
  });
}

// === Footer Year ===
const yearSpan = document.getElementById('year');
if (yearSpan) yearSpan.textContent = new Date().getFullYear();

// === Project Category Filter ===
const filterBtns = document.querySelectorAll('.filter-btn');
const projectCards = document.querySelectorAll('#projectGrid .card');
filterBtns.forEach(btn => {
  btn.addEventListener('click', () => {
    filterBtns.forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const filter = btn.dataset.filter;
    projectCards.forEach(card => {
      card.style.display = (filter === 'all' || card.dataset.category === filter) ? 'flex' : 'none';
    });
  });
});

// === Contact Form (Web3Forms) ===
const contactForm = document.getElementById('contactForm');
const formStatus = document.getElementById('formStatus');
if (contactForm) {
  contactForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (formStatus) formStatus.textContent = 'Sending...';
    try {
      const res = await fetch(contactForm.action, {
        method: 'POST',
        body: new FormData(contactForm),
        headers: { 'Accept': 'application/json' }
      });
      if (res.ok) {
        if (formStatus) formStatus.textContent = 'Thank you! Your message has been sent.';
        contactForm.reset();
      } else {
        if (formStatus) formStatus.textContent = 'Something went wrong. Please email ankityadav927588@gmail.com directly.';
      }
    } catch {
      if (formStatus) formStatus.textContent = 'Network error. Please email ankityadav927588@gmail.com directly.';
    }
  });
}

// === Interactive Excel Sheet Tabs, Formula Bar & Live Simulators ===
document.querySelectorAll('.excel-shell').forEach(shell => {
  const tabs = shell.querySelectorAll('.excel-tab-btn');
  const panels = shell.querySelectorAll('.excel-sheet-panel');
  const refBox = shell.querySelector('.excel-cell-ref');
  const fxBox = shell.querySelector('.excel-formula-text');

  tabs.forEach((tab, idx) => {
    tab.addEventListener('click', () => {
      tabs.forEach(t => t.classList.remove('active'));
      panels.forEach(p => p.classList.remove('active'));
      tab.classList.add('active');
      if (panels[idx]) panels[idx].classList.add('active');
      if (refBox) refBox.textContent = 'A1';
      if (fxBox) fxBox.textContent = 'Click any cell below to inspect its underlying Excel formula or value';
    });
  });

  shell.querySelectorAll('.excel-grid td').forEach(cell => {
    cell.addEventListener('click', () => {
      shell.querySelectorAll('.excel-grid td').forEach(c => c.classList.remove('selected-cell'));
      cell.classList.add('selected-cell');
      if (refBox) refBox.textContent = cell.dataset.ref || 'B2';
      if (fxBox) fxBox.textContent = cell.dataset.formula || cell.textContent.trim();
    });
  });
});

// Simulator 1: UPI 30% Cap Stress-Test
const upiSlider = document.getElementById('sim-upi-cap');
if (upiSlider) {
  const updateUpi = () => {
    const cap = parseFloat(upiSlider.value);
    document.getElementById('val-upi-cap').textContent = cap + '%';
    const totalTxns = 25.47;
    const totalVal = 31.53;
    const phonePeShed = Math.max(0, 45.6 - cap);
    const gpayShed = Math.max(0, 32.2 - cap);
    const totalShedPct = phonePeShed + gpayShed;
    const shedTxns = (totalTxns * totalShedPct / 100).toFixed(2);
    const shedVal = (totalVal * totalShedPct / 100).toFixed(2);
    const newChallenger = (22.2 + totalShedPct).toFixed(1);
    const hhiDrop = Math.round(totalShedPct * 46.5);
    document.getElementById('out-upi-txns').textContent = shedTxns + ' Bn / mo';
    document.getElementById('out-upi-val').textContent = '₹' + shedVal + ' Lakh Cr';
    document.getElementById('out-upi-challenger').textContent = newChallenger + '% Share';
    document.getElementById('out-upi-hhi').textContent = '-' + hhiDrop + ' pts HHI';
  };
  upiSlider.addEventListener('input', updateUpi);
  updateUpi();
}

// Simulator 2: Quick-Commerce GMV Retention
const qcomSlider = document.getElementById('sim-qcom-gmv');
if (qcomSlider) {
  const updateQcom = () => {
    const red = parseFloat(qcomSlider.value);
    document.getElementById('val-qcom-gmv').textContent = red + '%';
    const complaintsCut = (50.7 * (red / 100)).toFixed(1);
    const ratingLift = '+' + (0.018 * red).toFixed(2) + ' ★';
    const gmvSaved = '₹' + Math.round(red * 14.5) + ' Cr / yr';
    document.getElementById('out-qcom-cut').textContent = '-' + complaintsCut + '% Friction';
    document.getElementById('out-qcom-rating').textContent = ratingLift;
    document.getElementById('out-qcom-gmv').textContent = gmvSaved;
  };
  qcomSlider.addEventListener('input', updateQcom);
  updateQcom();
}

// Simulator 3: E-Commerce RFM At-Risk Win-Back
const rfmSlider = document.getElementById('sim-rfm-winback');
if (rfmSlider) {
  const updateRfm = () => {
    const conv = parseFloat(rfmSlider.value);
    document.getElementById('val-rfm-winback').textContent = conv + '%';
    const accounts = Math.round(335 * (conv / 100));
    const recovered = '£' + (650 * (conv / 100)).toFixed(1) + 'K';
    document.getElementById('out-rfm-accts').textContent = accounts + ' Accounts';
    document.getElementById('out-rfm-rev').textContent = recovered;
  };
  rfmSlider.addEventListener('input', updateRfm);
  updateRfm();
}

// === Tap-to-Copy Contact Cards & Pills ===
function showCopyToast(msg) {
  let toast = document.getElementById('copyToast');
  if (!toast) {
    toast = document.createElement('div');
    toast.id = 'copyToast';
    toast.className = 'copy-toast';
    document.body.appendChild(toast);
  }
  toast.textContent = msg;
  toast.classList.add('show');
  clearTimeout(window._copyToastTimer);
  window._copyToastTimer = setTimeout(() => toast.classList.remove('show'), 2200);
}

async function copyTextValue(val, el, label) {
  try {
    await navigator.clipboard.writeText(val);
  } catch {
    const ta = document.createElement('textarea');
    ta.value = val;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand('copy');
    document.body.removeChild(ta);
  }
  el.classList.add('copied');
  const badge = el.querySelector('.copy-badge');
  const origBadge = badge ? badge.textContent : '';
  if (badge) badge.textContent = '✓ Copied!';
  showCopyToast('Copied ' + label + ': ' + val);
  setTimeout(() => {
    el.classList.remove('copied');
    if (badge && origBadge) badge.textContent = origBadge;
  }, 2000);
}

document.querySelectorAll('[data-copy]').forEach(el => {
  el.addEventListener('click', (e) => {
    if (e.target.closest('a')) return;
    copyTextValue(el.dataset.copy, el, el.dataset.label || 'Contact');
  });
});

/* === Tap-to-Copy Contact Handler === */
(function () {
  let toastEl = document.getElementById('copyToast');
  if (!toastEl) {
    toastEl = document.createElement('div');
    toastEl.id = 'copyToast';
    toastEl.className = 'copy-toast';
    toastEl.setAttribute('role', 'status');
    toastEl.setAttribute('aria-live', 'polite');
    document.body.appendChild(toastEl);
  }

  let toastTimer = null;
  function showToast(label, value) {
    toastEl.textContent = 'Copied ' + label + ': ' + value;
    toastEl.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('show'), 2200);
  }

  function fallbackCopy(text) {
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    ta.setSelectionRange(0, 99999);
    try {
      document.execCommand('copy');
    } catch (e) {}
    document.body.removeChild(ta);
  }

  async function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      try {
        await navigator.clipboard.writeText(text);
        return;
      } catch (e) {}
    }
    fallbackCopy(text);
  }

  document.querySelectorAll('[data-copy]').forEach(el => {
    el.addEventListener('click', async (e) => {
      if (e.target.closest('a.copy-open-link')) return;
      const val = el.getAttribute('data-copy');
      const label = el.getAttribute('data-copy-label') || 'Contact';
      if (!val) return;
      await copyText(val);

      el.classList.add('copied');
      const badge = el.querySelector('.copy-status, .contact-card-badge');
      const origText = badge ? badge.textContent : '';
      if (badge) badge.textContent = 'Copied';
      showToast(label, val);

      clearTimeout(el._copyTimer);
      el._copyTimer = setTimeout(() => {
        el.classList.remove('copied');
        if (badge && origText) badge.textContent = origText;
      }, 2000);
    });
  });
})();

/* === Interactive Indian Stocks Sector Screener === */
(function () {
  const sectorBtns = document.querySelectorAll('.sector-pill');
  const stockRows = document.querySelectorAll('#stockScreenerBody tr');
  if (!sectorBtns.length || !stockRows.length) return;

  function updateScreener(sector) {
    let visibleCount = 0;
    let peSum = 0;
    let growthSum = 0;
    let roeSum = 0;

    stockRows.forEach(row => {
      const match = (sector === 'all' || row.dataset.sector === sector);
      row.style.display = match ? '' : 'none';
      if (match) {
        visibleCount++;
        peSum += parseFloat(row.dataset.pe || '0');
        growthSum += parseFloat(row.dataset.growth || '0');
        roeSum += parseFloat(row.dataset.roe || '0');
      }
    });

    const countEl = document.getElementById('scr-count');
    const peEl = document.getElementById('scr-pe');
    const grEl = document.getElementById('scr-growth');
    const roeEl = document.getElementById('scr-roe');

    if (countEl) countEl.textContent = visibleCount + ' Leaders';
    if (peEl && visibleCount) peEl.textContent = (peSum / visibleCount).toFixed(1) + 'x';
    if (grEl && visibleCount) grEl.textContent = '+' + (growthSum / visibleCount).toFixed(1) + '%';
    if (roeEl && visibleCount) roeEl.textContent = (roeSum / visibleCount).toFixed(1) + '%';
  }

  sectorBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      sectorBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      updateScreener(btn.dataset.sector);
    });
  });

  updateScreener('all');
})();

