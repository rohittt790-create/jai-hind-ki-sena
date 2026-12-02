// Digital Indian Defence Information System - Core JavaScript

document.addEventListener('DOMContentLoaded', function () {
  // 1. Auto dismiss alerts after 5 seconds
  const alerts = document.querySelectorAll('.alert-dismissible');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      const bsAlert = new bootstrap.Alert(alert);
      bsAlert.close();
    }, 5000);
  });

  // 2. Animated Counter for Homepage Statistics
  const counters = document.querySelectorAll('.counter-val');
  if (counters.length > 0 && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver(function (entries, obs) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          const el = entry.target;
          const target = parseInt(el.getAttribute('data-target'), 10);
          let current = 0;
          const increment = Math.max(1, Math.floor(target / 40));
          const timer = setInterval(function () {
            current += increment;
            if (current >= target) {
              el.textContent = target.toLocaleString('en-IN');
              clearInterval(timer);
            } else {
              el.textContent = current.toLocaleString('en-IN');
            }
          }, 30);
          obs.unobserve(el);
        }
      });
    }, { threshold: 0.3 });

    counters.forEach(function (c) {
      observer.observe(c);
    });
  }
});
