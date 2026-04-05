// ============================================
// CLCF CHALLENGER — JS
// ============================================

// --- NAV SCROLL ---
const nav = document.getElementById('nav');
if (nav) {
  window.addEventListener('scroll', () => {
    nav.classList.toggle('scrolled', window.scrollY > 40);
  }, { passive: true });
}

// --- BURGER MENU ---
const burger = document.getElementById('navBurger');
const menu   = document.getElementById('navMenu');
if (burger && menu) {
  burger.addEventListener('click', () => {
    const open = menu.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
  });
  document.addEventListener('click', (e) => {
    if (!nav.contains(e.target)) menu.classList.remove('open');
  });
}

// --- FORMULAIRE MULTI-ÉTAPES ---
function goToStep(n) {
  const steps    = document.querySelectorAll('.form-section');
  const inds     = document.querySelectorAll('.form-step-indicator');

  // Validation étape 1 avant de passer à 2
  if (n === 2) {
    const nom   = document.getElementById('nom');
    const email = document.getElementById('email');
    let ok = true;
    if (nom && !nom.value.trim()) {
      nom.classList.add('error'); nom.focus(); ok = false;
    } else if (nom) { nom.classList.remove('error'); }
    if (email && (!email.value.trim() || !email.value.includes('@'))) {
      email.classList.add('error'); if (ok) email.focus(); ok = false;
    } else if (email) { email.classList.remove('error'); }
    if (!ok) return;
  }

  // Validation étape 2 avant de passer à 3
  if (n === 3) {
    const formation = document.getElementById('formation');
    if (formation && !formation.value) {
      formation.classList.add('error'); formation.focus(); return;
    } else if (formation) { formation.classList.remove('error'); }
  }

  steps.forEach((s, i) => s.classList.toggle('active', i === n - 1));
  inds.forEach((ind, i) => {
    ind.classList.remove('active', 'done');
    if (i === n - 1) ind.classList.add('active');
    if (i < n - 1)  ind.classList.add('done');
  });

  // Scroll vers le haut du formulaire
  const form = document.getElementById('contactForm');
  if (form) form.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Remettre l'étape active si erreur serveur (form_data présent)
(function restoreStep() {
  const formation = document.getElementById('formation');
  if (formation && formation.value) goToStep(2);
})();

// --- ANIMATE ON SCROLL (Intersection Observer) ---
const observerOpts = { threshold: 0.12, rootMargin: '0px 0px -40px 0px' };
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.style.opacity = '1';
      entry.target.style.transform = 'translateY(0)';
      observer.unobserve(entry.target);
    }
  });
}, observerOpts);

document.querySelectorAll(
  '.card-formation, .card-alumni, .pillier, .card-evenement, .card-formation-full'
).forEach(el => {
  el.style.opacity = '0';
  el.style.transform = 'translateY(20px)';
  el.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
  observer.observe(el);
});

// --- COUNTER ANIMATION (chiffres clés) ---
function animateCounter(el) {
  const raw    = el.textContent.trim();
  const prefix = raw.startsWith('+') ? '+' : '';
  const suffix = raw.endsWith('%') ? '%' : '';
  const num    = parseInt(raw.replace(/[^0-9]/g, ''), 10);
  if (isNaN(num) || num > 10000) return;

  let start = 0;
  const dur  = 1200;
  const step = 16;
  const inc  = num / (dur / step);
  const timer = setInterval(() => {
    start = Math.min(start + inc, num);
    el.textContent = prefix + Math.floor(start).toLocaleString('fr-FR') + suffix;
    if (start >= num) { el.textContent = prefix + num.toLocaleString('fr-FR') + suffix; clearInterval(timer); }
  }, step);
}

const counterObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      animateCounter(entry.target);
      counterObserver.unobserve(entry.target);
    }
  });
}, { threshold: 0.5 });

document.querySelectorAll('.numbers__value').forEach(el => counterObserver.observe(el));
