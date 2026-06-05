/* BankPredict AI — main.js */

let currentStep = 1;

// ── STEP NAVIGATION ──────────────────────
function nextStep(step) {
  const currentPanel = document.querySelector(`.form-panel[data-panel="${currentStep}"]`);
  const nextPanel = document.querySelector(`.form-panel[data-panel="${step}"]`);
  const currentStepEl = document.querySelector(`.step[data-step="${currentStep}"]`);
  const nextStepEl = document.querySelector(`.step[data-step="${step}"]`);

  if (currentPanel) {
    currentPanel.classList.remove('active');
  }
  if (currentStepEl) {
    currentStepEl.classList.remove('active');
    currentStepEl.classList.add('done');
  }
  if (nextPanel) {
    nextPanel.classList.add('active');
  }
  if (nextStepEl) {
    nextStepEl.classList.remove('done');
    nextStepEl.classList.add('active');
  }

  currentStep = step;
}

function prevStep(step) {
  const currentPanel = document.querySelector(`.form-panel[data-panel="${currentStep}"]`);
  const prevPanel = document.querySelector(`.form-panel[data-panel="${step}"]`);
  const currentStepEl = document.querySelector(`.step[data-step="${currentStep}"]`);
  const prevStepEl = document.querySelector(`.step[data-step="${step}"]`);

  if (currentPanel) currentPanel.classList.remove('active');
  if (currentStepEl) currentStepEl.classList.remove('active');
  if (prevPanel) prevPanel.classList.add('active');
  if (prevStepEl) {
    prevStepEl.classList.remove('done');
    prevStepEl.classList.add('active');
  }
  currentStep = step;
}

// ── PREDICTION FORM ──────────────────────
document.getElementById('predictForm').addEventListener('submit', async function (e) {
  e.preventDefault();

  const form = e.target;
  const formData = new FormData(form);
  const payload = {};
  for (const [key, val] of formData.entries()) {
    payload[key] = isNaN(val) || val === '' ? val : parseFloat(val);
  }

  // Show loading
  showState('loading');

  try {
    const res = await fetch('/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });

    if (!res.ok) throw new Error('Prediction failed');

    const data = await res.json();
    displayResult(data);
  } catch (err) {
    console.error(err);
    showState('idle');
    alert('Prediction error. Please check your inputs.');
  }
});

function showState(state) {
  document.querySelector('.result-idle').style.display = state === 'idle' ? '' : 'none';
  document.getElementById('resultOutput').style.display = state === 'result' ? '' : 'none';
  document.getElementById('resultLoading').style.display = state === 'loading' ? '' : 'none';

  const panel = document.getElementById('resultPanel');
  panel.style.alignItems = state === 'result' ? 'flex-start' : 'center';
  panel.style.justifyContent = state === 'result' ? 'flex-start' : 'center';
}

function displayResult(data) {
  const isYes = data.prediction === 1;

  // Verdict
  const verdict = document.getElementById('resultVerdict');
  verdict.className = 'result-verdict ' + (isYes ? 'yes' : 'no');

  document.getElementById('verdictIcon').textContent = isYes ? '✅' : '❌';
  document.getElementById('verdictLabel').textContent = data.label;
  document.getElementById('verdictConf').textContent = `Confidence: ${data.confidence}%`;

  // Bars — reset first
  const barSub = document.getElementById('barSubscribe');
  const barNo = document.getElementById('barNoSubscribe');

  barSub.style.width = '0%';
  barNo.style.width = '0%';

  document.getElementById('valSubscribe').textContent = data.subscribe_prob + '%';
  document.getElementById('valNoSubscribe').textContent = data.no_subscribe_prob + '%';

  showState('result');

  // Animate bars after paint
  requestAnimationFrame(() => {
    requestAnimationFrame(() => {
      barSub.style.width = data.subscribe_prob + '%';
      barNo.style.width = data.no_subscribe_prob + '%';
    });
  });

  // Scroll to result on mobile
  if (window.innerWidth < 960) {
    document.getElementById('resultPanel').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}

function resetForm() {
  document.getElementById('predictForm').reset();
  showState('idle');
  // Go back to step 1
  document.querySelectorAll('.form-panel').forEach(p => p.classList.remove('active'));
  document.querySelector('.form-panel[data-panel="1"]').classList.add('active');
  document.querySelectorAll('.step').forEach(s => { s.classList.remove('active', 'done'); });
  document.querySelector('.step[data-step="1"]').classList.add('active');
  currentStep = 1;
}

// ── FEATURE IMPORTANCE BARS ──────────────
function animateFeatureBars() {
  const fills = document.querySelectorAll('.fi-fill');
  fills.forEach(fill => {
    const target = fill.style.getPropertyValue('--target');
    fill.style.width = target;
  });
}

// ── NAVBAR ACTIVE ON SCROLL ──────────────
const sections = document.querySelectorAll('section[id]');
const navLinks = document.querySelectorAll('.nav-link');

const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === '#' + entry.target.id) {
          link.classList.add('active');
        }
      });
    }
  });
}, { threshold: 0.3 });

sections.forEach(s => observer.observe(s));

// ── INIT ─────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  // Animate feature bars when insights section is in view
  const insightsSection = document.getElementById('insights');

  const barObserver = new IntersectionObserver((entries) => {
    if (entries[0].isIntersecting) {
      setTimeout(animateFeatureBars, 150);
      barObserver.disconnect();
    }
  }, { threshold: 0.3 });

  if (insightsSection) barObserver.observe(insightsSection);
});
