/**
 * Executive Portfolio — main.js
 * Preloader, header scroll, scroll animations (data-animate),
 * mobile nav, active-link tracking, smooth scroll, scroll-top,
 * subtle parallax on hero decoration, form focus states.
 */

document.addEventListener('DOMContentLoaded', () => {

  /* Year in footer */
  const yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* Preloader */
  const preloader = document.getElementById('preloader');
  if (preloader) {
    const hide = () => {
      preloader.classList.add('loaded');
      setTimeout(() => preloader.remove(), 700);
    };
    if (document.readyState === 'complete') hide();
    else window.addEventListener('load', hide);
  }

  /* Header scroll */
  const header = document.getElementById('header');
  const onHeaderScroll = () => {
    if (!header) return;
    header.classList.toggle('scrolled', window.scrollY > 50);
  };
  window.addEventListener('scroll', onHeaderScroll, { passive: true });
  onHeaderScroll();

  /* Scroll animations — supports [data-animate] */
  const animated = document.querySelectorAll('[data-animate]');
  if ('IntersectionObserver' in window && animated.length) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const el = entry.target;
          const delay = parseInt(el.getAttribute('data-animate-delay') || '0', 10);
          setTimeout(() => el.classList.add('is-visible'), delay);
          io.unobserve(el);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -60px 0px' });
    animated.forEach((el) => io.observe(el));
  } else {
    animated.forEach((el) => el.classList.add('is-visible'));
  }

  /* Mobile navigation */
  const mobileToggle = document.querySelector('.mobile-nav-toggle');
  const navList = document.querySelector('.navmenu ul');
  if (mobileToggle && navList) {
    const setIcon = (open) => {
      const icon = mobileToggle.querySelector('i');
      if (!icon) return;
      icon.classList.toggle('bi-list', !open);
      icon.classList.toggle('bi-x', open);
    };
    mobileToggle.addEventListener('click', () => {
      const isOpen = navList.classList.toggle('active');
      setIcon(isOpen);
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });
    navList.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        navList.classList.remove('active');
        setIcon(false);
        document.body.style.overflow = '';
      });
    });
  }

  /* Active nav link on scroll */
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-link');
  const updateActive = () => {
    const y = window.scrollY + 140;
    sections.forEach((section) => {
      const top = section.offsetTop;
      const h = section.offsetHeight;
      const id = section.getAttribute('id');
      if (y >= top && y < top + h) {
        navLinks.forEach((link) => {
          link.classList.toggle('active', link.getAttribute('href')?.endsWith(`#${id}`));
        });
      }
    });
  };
  window.addEventListener('scroll', updateActive, { passive: true });
  updateActive();

  /* Scroll-to-top */
  const scrollBtn = document.getElementById('scroll-top');
  if (scrollBtn) {
    window.addEventListener('scroll', () => {
      scrollBtn.classList.toggle('active', window.scrollY > 400);
    }, { passive: true });
    scrollBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  /* Smooth anchor scroll (with header offset) */
  document.querySelectorAll('a[href*="#"]').forEach((anchor) => {
    anchor.addEventListener('click', function (e) {
      const href = this.getAttribute('href');
      if (!href) return;
      const hashIndex = href.indexOf('#');
      if (hashIndex === -1) return;
      const id = href.substring(hashIndex + 1);
      if (!id) return;

      const isSamePagePath = hashIndex === 0
        || href.startsWith(window.location.pathname + '#')
        || href.startsWith(window.location.pathname + '/');

      const target = document.getElementById(id);
      if (target && isSamePagePath) {
        e.preventDefault();
        const headerH = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--header-h')) || 78;
        const y = target.getBoundingClientRect().top + window.scrollY - headerH - 10;
        window.scrollTo({ top: y, behavior: 'smooth' });
      }
    });
  });

  /* Subtle hero parallax on background decoration */
  const heroDeco = document.querySelector('.hero-bg-decoration');
  if (heroDeco) {
    window.addEventListener('scroll', () => {
      const y = window.scrollY;
      if (y < window.innerHeight) {
        heroDeco.style.transform = `translateY(${y * 0.15}px)`;
      }
    }, { passive: true });
  }

  /* Contact form focus states */
  document.querySelectorAll('.contact-form input, .contact-form textarea').forEach((input) => {
    input.addEventListener('focus', () => input.parentElement?.classList.add('focused'));
    input.addEventListener('blur', () => {
      input.parentElement?.classList.remove('focused');
      input.parentElement?.classList.toggle('filled', !!input.value);
    });
  });

  /* Auto-dismiss alerts */
  document.querySelectorAll('.alert').forEach((alert) => {
    setTimeout(() => {
      alert.style.opacity = '0';
      alert.style.transform = 'translateY(-10px)';
      setTimeout(() => alert.remove(), 400);
    }, 5000);
  });

  /* 3D tilt on hero image (mouse parallax) */
  const tiltTarget = document.querySelector('.hero-img-wrapper');
  const tiltZone = document.querySelector('.hero-image');
  if (tiltTarget && tiltZone && !window.matchMedia('(hover: none)').matches) {
    let rafId = null;
    const applyTilt = (rx, ry) => {
      tiltTarget.style.transform =
        `perspective(1000px) rotateX(${rx}deg) rotateY(${ry}deg) translateZ(20px)`;
    };
    tiltZone.addEventListener('mouseenter', () => tiltTarget.classList.add('tilt-hover'));
    tiltZone.addEventListener('mousemove', (e) => {
      const rect = tiltZone.getBoundingClientRect();
      const px = (e.clientX - rect.left) / rect.width - 0.5;
      const py = (e.clientY - rect.top) / rect.height - 0.5;
      const rx = (-py * 10).toFixed(2);
      const ry = (px * 10).toFixed(2);
      if (rafId) cancelAnimationFrame(rafId);
      rafId = requestAnimationFrame(() => applyTilt(rx, ry));
    });
    tiltZone.addEventListener('mouseleave', () => {
      if (rafId) cancelAnimationFrame(rafId);
      tiltTarget.style.transform = '';
      setTimeout(() => tiltTarget.classList.remove('tilt-hover'), 500);
    });
  }

  /* Magnetic buttons — subtle pull toward cursor */
  if (!window.matchMedia('(hover: none)').matches) {
    document.querySelectorAll('.btn').forEach((btn) => {
      btn.addEventListener('mousemove', (e) => {
        const rect = btn.getBoundingClientRect();
        const x = e.clientX - rect.left - rect.width / 2;
        const y = e.clientY - rect.top - rect.height / 2;
        btn.style.transform = `translate(${x * 0.15}px, ${y * 0.25}px)`;
      });
      btn.addEventListener('mouseleave', () => {
        btn.style.transform = '';
      });
    });
  }

  /* Staggered reveal for skills */
  const skillsList = document.querySelector('.skills-list');
  if (skillsList && 'IntersectionObserver' in window) {
    const tags = skillsList.querySelectorAll('.skill-tag');
    tags.forEach((tag, i) => {
      tag.style.opacity = '0';
      tag.style.transform = 'translateY(14px)';
      tag.style.transition = `opacity .5s var(--ease-out) ${i * 60}ms, transform .5s var(--ease-out) ${i * 60}ms, background var(--transition), color var(--transition)`;
    });
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          tags.forEach((tag) => {
            tag.style.opacity = '1';
            tag.style.transform = 'none';
          });
          io.disconnect();
        }
      });
    }, { threshold: 0.2 });
    io.observe(skillsList);
  }

  /* Cursor-follow spotlight on hero */
  const heroEl = document.getElementById('hero');
  if (heroEl && !window.matchMedia('(hover: none)').matches) {
    heroEl.addEventListener('mousemove', (e) => {
      const rect = heroEl.getBoundingClientRect();
      const x = ((e.clientX - rect.left) / rect.width) * 100;
      const y = ((e.clientY - rect.top) / rect.height) * 100;
      heroEl.style.setProperty('--spot-x', `${x}%`);
      heroEl.style.setProperty('--spot-y', `${y}%`);
    });
  }
});
