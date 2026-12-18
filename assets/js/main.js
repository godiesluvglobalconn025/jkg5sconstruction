/* ==========================================================================
   JKG5S Construction Company Ltd — Interactive Scripts
   ========================================================================== */

(function () {
  'use strict';

  // 1. Sticky Header Scroll Shadow
  const header = document.querySelector('.site-header');
  if (header) {
    const onScroll = () => {
      header.classList.toggle('is-scrolled', window.scrollY > 12);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // 2. Mobile Navigation Drawer
  const navToggle = document.querySelector('[data-nav-open]');
  const mobileNav = document.querySelector('[data-mobile-nav]');
  const navClose = document.querySelector('[data-nav-close]');

  function openMobileNav() {
    if (!mobileNav) return;
    mobileNav.classList.add('is-open');
    mobileNav.setAttribute('aria-hidden', 'false');
    if (navToggle) navToggle.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
  }

  function closeMobileNav() {
    if (!mobileNav) return;
    mobileNav.classList.remove('is-open');
    mobileNav.setAttribute('aria-hidden', 'true');
    if (navToggle) navToggle.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  }

  if (navToggle && mobileNav) {
    navToggle.addEventListener('click', openMobileNav);
    if (navClose) navClose.addEventListener('click', closeMobileNav);
    mobileNav.addEventListener('click', (e) => {
      if (e.target === mobileNav) closeMobileNav();
    });
    mobileNav.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', closeMobileNav);
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && mobileNav.classList.contains('is-open')) {
        closeMobileNav();
      }
    });
  }

  // 3. Scroll Reveal Animations
  const revealEls = document.querySelectorAll('.reveal');
  if (revealEls.length > 0) {
    if ('IntersectionObserver' in window) {
      const observer = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              entry.target.classList.add('is-visible');
              observer.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.12, rootMargin: '0px 0px -32px 0px' }
      );
      revealEls.forEach((el) => observer.observe(el));
    } else {
      revealEls.forEach((el) => el.classList.add('is-visible'));
    }
  }

  // 4. Footer Dynamic Year
  document.querySelectorAll('[data-current-year]').forEach((el) => {
    el.textContent = String(new Date().getFullYear());
  });

  // 5. Contact Page: Pre-select Service from URL ?service=...
  const serviceSelect = document.getElementById('service');
  if (serviceSelect) {
    const params = new URLSearchParams(window.location.search);
    const requestedService = params.get('service');
    if (requestedService) {
      const match = Array.from(serviceSelect.options).find(
        (opt) => opt.value.toLowerCase() === requestedService.toLowerCase()
      );
      if (match) {
        serviceSelect.value = match.value;
      }
    }
  }

  // 6. Contact Page: Office Location Tabs
  const officeTabs = document.querySelectorAll('[data-office-tab]');
  const officePanels = document.querySelectorAll('[data-office-panel]');
  if (officeTabs.length > 0 && officePanels.length > 0) {
    officeTabs.forEach((tab) => {
      tab.addEventListener('click', () => {
        const target = tab.getAttribute('data-office-tab');
        officeTabs.forEach((t) => {
          const active = t === tab;
          t.classList.toggle('is-active', active);
          t.setAttribute('aria-selected', String(active));
        });
        officePanels.forEach((panel) => {
          panel.classList.toggle(
            'is-active',
            panel.getAttribute('data-office-panel') === target
          );
        });
      });
    });
  }

  // 7. Contact Page: Quotation & Site Visit Form Validation + Direct Dispatch
  const quoteForm = document.getElementById('quoteForm');
  const formStatus = document.getElementById('formStatus');
  const statusWaBtn = document.getElementById('statusWaBtn');
  const statusMailBtn = document.getElementById('statusMailBtn');

  if (quoteForm) {
    const requiredFields = ['fullName', 'phone', 'location', 'service', 'message'];

    function validateField(id) {
      const input = document.getElementById(id);
      if (!input) return true;
      const wrapper = input.closest('.form-field');
      const value = input.value.trim();
      let isValid = value.length > 0;

      if (id === 'phone' && isValid) {
        const digits = value.replace(/\D/g, '');
        isValid = digits.length >= 7;
      }

      if (wrapper) {
        wrapper.classList.toggle('has-error', !isValid);
      }
      return isValid;
    }

    requiredFields.forEach((id) => {
      const el = document.getElementById(id);
      if (el) {
        el.addEventListener('input', () => validateField(id));
        el.addEventListener('change', () => validateField(id));
      }
    });

    quoteForm.addEventListener('submit', (e) => {
      e.preventDefault();

      let allValid = true;
      requiredFields.forEach((id) => {
        if (!validateField(id)) allValid = false;
      });

      const emailInput = document.getElementById('email');
      if (emailInput && emailInput.value.trim() !== '') {
        const emailValid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailInput.value.trim());
        const emailWrapper = emailInput.closest('.form-field');
        if (emailWrapper) emailWrapper.classList.toggle('has-error', !emailValid);
        if (!emailValid) allValid = false;
      }

      if (!allValid) {
        const firstInvalid = quoteForm.querySelector('.has-error input, .has-error select, .has-error textarea');
        if (firstInvalid) firstInvalid.focus();
        return;
      }

      const fullName = document.getElementById('fullName').value.trim();
      const phone = document.getElementById('phone').value.trim();
      const email = emailInput ? emailInput.value.trim() : '';
      const location = document.getElementById('location').value.trim();
      const service = document.getElementById('service').value;
      const message = document.getElementById('message').value.trim();

      const summaryLines = [
        'Hello JKG5S Construction Company Ltd,',
        'I would like to request a free site visit and quotation:',
        '',
        `Name: ${fullName}`,
        `Phone/WhatsApp: ${phone}`,
        email ? `Email: ${email}` : null,
        `Project Location: ${location}`,
        `Service Required: ${service}`,
        `Project Details: ${message}`
      ]
        .filter(Boolean)
        .join('\n');

      if (statusWaBtn) {
        statusWaBtn.href = `https://wa.me/2348050939972?text=${encodeURIComponent(summaryLines)}`;
      }
      if (statusMailBtn) {
        const subject = `Free Site Visit & Quote Request - ${service} (${location})`;
        statusMailBtn.href = `mailto:jkg5sconstruction@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(summaryLines)}`;
      }

      if (formStatus) {
        formStatus.classList.add('is-visible');
        formStatus.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
    });
  }
})();
