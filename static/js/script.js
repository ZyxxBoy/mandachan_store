/* Mandachan — Landing Page Scripts (Flask API version) */
(function () {
  'use strict';

  const STATIC = window.STATIC_URL || '/static/';

  /* ==========================================================================
   *  API Helpers
   * ======================================================================= */

  async function apiFetch(url) {
    const res = await fetch(url);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  }

  async function apiPost(url, body) {
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    const data = await res.json();
    return { ok: res.ok, data };
  }

  /* ==========================================================================
   *  Render Products (from /api/products)
   * ======================================================================= */

  async function loadProducts() {
    const grid = document.getElementById('product-grid');
    if (!grid) return;

    try {
      const products = await apiFetch('/api/products');
      grid.innerHTML = products.map(p => `
        <article class="product-card reveal" id="product-${p.slug}">
          <div class="product-image-wrap">
            <img src="${STATIC}${p.image}" alt="${p.name}" class="product-image" loading="lazy">
            ${p.badge ? `<div class="product-badge${p.badgeClass ? ' ' + p.badgeClass : ''}">${p.badge}</div>` : ''}
          </div>
          <div class="product-info">
            <h3 class="product-name">${p.name}</h3>
            <p class="product-detail">${p.detail}</p>
            <div class="product-bottom">
              <span class="product-price">${p.priceFormatted}</span>
              <button class="btn-add" data-id="${p.id}" aria-label="Add ${p.name} to cart">+</button>
            </div>
          </div>
        </article>
      `).join('');
    } catch (err) {
      console.error('Failed to load products:', err);
      grid.innerHTML = '<p style="text-align:center;color:var(--clr-text-muted)">Could not load products.</p>';
    }

    // Re-init reveal for dynamically added elements
    initReveal();
  }

  /* ==========================================================================
   *  Render Testimonials (from /api/testimonials)
   * ======================================================================= */

  async function loadTestimonials() {
    const grid = document.getElementById('testimonial-grid');
    if (!grid) return;

    try {
      const testimonials = await apiFetch('/api/testimonials');
      grid.innerHTML = testimonials.map(t => `
        <div class="testimonial-card reveal">
          <p class="testimonial-text">${t.text}</p>
          <div class="testimonial-author">
            <div class="author-avatar">${t.initial}</div>
            <div>
              <p class="author-name">${t.name}</p>
              <p class="author-title">${t.title}</p>
            </div>
          </div>
        </div>
      `).join('');
    } catch (err) {
      console.error('Failed to load testimonials:', err);
      grid.innerHTML = '';
    }

    initReveal();
  }

  /* ==========================================================================
   *  Navbar Scroll
   * ======================================================================= */

  const navbar = document.getElementById('navbar');
  function handleScroll() {
    if (window.scrollY > 60) {
      navbar.classList.add('scrolled');
    } else {
      navbar.classList.remove('scrolled');
    }
  }
  window.addEventListener('scroll', handleScroll, { passive: true });
  handleScroll();

  /* ==========================================================================
   *  Mobile Menu
   * ======================================================================= */

  const toggle = document.getElementById('nav-toggle');
  const menu = document.getElementById('nav-menu');
  if (toggle && menu) {
    toggle.addEventListener('click', () => menu.classList.toggle('open'));
    menu.querySelectorAll('.nav-link').forEach(link => {
      link.addEventListener('click', () => menu.classList.remove('open'));
    });
  }

  /* ==========================================================================
   *  Smooth Scroll
   * ======================================================================= */

  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
      e.preventDefault();
      const target = document.querySelector(this.getAttribute('href'));
      if (target) {
        const offset = 80;
        const top = target.getBoundingClientRect().top + window.scrollY - offset;
        window.scrollTo({ top, behavior: 'smooth' });
      }
    });
  });

  /* ==========================================================================
   *  Reveal on Scroll (IntersectionObserver)
   * ======================================================================= */

  function initReveal() {
    const reveals = document.querySelectorAll('.reveal:not(.active)');
    if (!reveals.length) return;
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('active');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(el => observer.observe(el));
  }
  initReveal();

  /* ==========================================================================
   *  Newsletter Form → POST /api/subscribe
   * ======================================================================= */

  const nlForm = document.getElementById('newsletter-form');
  if (nlForm) {
    nlForm.addEventListener('submit', async function (e) {
      e.preventDefault();
      const btn = document.getElementById('newsletter-submit');
      const input = document.getElementById('newsletter-email');
      const msg = document.getElementById('newsletter-msg');

      btn.disabled = true;
      btn.textContent = 'Sending...';

      try {
        const { ok, data } = await apiPost('/api/subscribe', { email: input.value });
        if (ok || data.success) {
          btn.textContent = 'Subscribed ✓';
          btn.style.background = '#7dba6a';
          input.value = '';
          if (msg) { msg.textContent = data.message; msg.className = 'newsletter-msg success'; }
        } else {
          btn.textContent = 'Try Again';
          btn.style.background = '#d9534f';
          if (msg) { msg.textContent = data.message; msg.className = 'newsletter-msg error'; }
        }
      } catch {
        btn.textContent = 'Error';
        btn.style.background = '#d9534f';
      }

      setTimeout(() => {
        btn.textContent = 'Subscribe';
        btn.style.background = '';
        btn.disabled = false;
        if (msg) setTimeout(() => { msg.textContent = ''; msg.className = 'newsletter-msg'; }, 2000);
      }, 3000);
    });
  }

  /* ==========================================================================
   *  Contact Form → POST /api/contact
   * ======================================================================= */

  const ctForm = document.getElementById('contact-form');
  if (ctForm) {
    ctForm.addEventListener('submit', async function (e) {
      e.preventDefault();
      const btn = document.getElementById('contact-submit');
      const msg = document.getElementById('contact-msg');
      const nameInput = document.getElementById('contact-name');
      const emailInput = document.getElementById('contact-email');
      const messageInput = document.getElementById('contact-message');

      btn.disabled = true;
      btn.textContent = 'Sending...';

      try {
        const { ok, data } = await apiPost('/api/contact', {
          name: nameInput.value,
          email: emailInput.value,
          message: messageInput.value,
        });
        if (ok || data.success) {
          btn.textContent = 'Sent ✓';
          btn.style.background = '#7dba6a';
          nameInput.value = '';
          emailInput.value = '';
          messageInput.value = '';
          if (msg) { msg.textContent = data.message; msg.className = 'contact-msg success'; }
        } else {
          btn.textContent = 'Try Again';
          btn.style.background = '#d9534f';
          if (msg) { msg.textContent = data.message; msg.className = 'contact-msg error'; }
        }
      } catch {
        btn.textContent = 'Error';
        btn.style.background = '#d9534f';
      }

      setTimeout(() => {
        btn.textContent = 'Send Message';
        btn.style.background = '';
        btn.disabled = false;
        if (msg) setTimeout(() => { msg.textContent = ''; msg.className = 'contact-msg'; }, 2000);
      }, 3000);
    });
  }

  /* ==========================================================================
   *  Add-to-cart micro-interaction
   * ======================================================================= */

  document.addEventListener('click', function (e) {
    const btn = e.target.closest('.btn-add');
    if (!btn) return;
    btn.textContent = '✓';
    btn.style.background = 'var(--clr-accent)';
    btn.style.color = '#fff';
    btn.style.borderColor = 'var(--clr-accent)';
    setTimeout(() => {
      btn.textContent = '+';
      btn.style.background = '';
      btn.style.color = '';
      btn.style.borderColor = '';
    }, 1500);
  });

  /* ==========================================================================
   *  Init: Load data from API
   * ======================================================================= */

  loadProducts();
  loadTestimonials();

})();
