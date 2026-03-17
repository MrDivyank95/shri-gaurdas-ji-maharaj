/* ============================================
   Shri Gaurdas Ji Maharaj — Main JavaScript
   ============================================ */

(function () {
    'use strict';

    /* ---------- DOM Ready ---------- */
    document.addEventListener('DOMContentLoaded', init);

    function init() {
        mobileNav();
        smoothScroll();
        backToTop();
        navbarScrollEffect();
        scrollAnimations();
        lazyLoadYouTube();
        searchFormValidation();
        contactFormValidation();
        donationFormValidation();
        galleryLightbox();
        copyToClipboard();
        autoCloseAlerts();
    }

    /* ============================================
       1. Mobile Navigation Toggle
       ============================================ */
    function mobileNav() {
        const hamburger = document.querySelector('.hamburger');
        const navLinks = document.querySelector('.nav-links');
        const overlay = document.querySelector('.nav-overlay');

        if (!hamburger || !navLinks) return;

        hamburger.addEventListener('click', function () {
            this.classList.toggle('active');
            navLinks.classList.toggle('open');
            if (overlay) overlay.classList.toggle('active');
            document.body.style.overflow = navLinks.classList.contains('open') ? 'hidden' : '';
        });

        if (overlay) {
            overlay.addEventListener('click', function () {
                hamburger.classList.remove('active');
                navLinks.classList.remove('open');
                overlay.classList.remove('active');
                document.body.style.overflow = '';
            });
        }

        /* Mobile dropdown toggles */
        navLinks.querySelectorAll('.has-dropdown > a').forEach(function (link) {
            link.addEventListener('click', function (e) {
                if (window.innerWidth <= 768) {
                    e.preventDefault();
                    const dropdown = this.nextElementSibling;
                    if (dropdown) dropdown.classList.toggle('open');
                }
            });
        });

        /* Close nav on link click (mobile) */
        navLinks.querySelectorAll('a').forEach(function (link) {
            link.addEventListener('click', function () {
                if (window.innerWidth <= 768 && !this.parentElement.classList.contains('has-dropdown')) {
                    hamburger.classList.remove('active');
                    navLinks.classList.remove('open');
                    if (overlay) overlay.classList.remove('active');
                    document.body.style.overflow = '';
                }
            });
        });
    }

    /* ============================================
       2. Smooth Scroll for Anchor Links
       ============================================ */
    function smoothScroll() {
        document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
            anchor.addEventListener('click', function (e) {
                var targetId = this.getAttribute('href');
                if (targetId === '#' || targetId.length <= 1) return;

                var target = document.querySelector(targetId);
                if (!target) return;

                e.preventDefault();
                var navHeight = document.querySelector('.navbar') ? document.querySelector('.navbar').offsetHeight : 0;
                var top = target.getBoundingClientRect().top + window.pageYOffset - navHeight - 10;

                window.scrollTo({ top: top, behavior: 'smooth' });
            });
        });
    }

    /* ============================================
       3. Back to Top Button
       ============================================ */
    function backToTop() {
        var btn = document.querySelector('.back-to-top');
        if (!btn) return;

        window.addEventListener('scroll', function () {
            if (window.pageYOffset > 300) {
                btn.classList.add('visible');
            } else {
                btn.classList.remove('visible');
            }
        });

        btn.addEventListener('click', function () {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    /* ============================================
       4. Navbar Scroll Effect
       ============================================ */
    function navbarScrollEffect() {
        var navbar = document.querySelector('.navbar');
        if (!navbar) return;

        window.addEventListener('scroll', function () {
            if (window.pageYOffset > 50) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        });
    }

    /* ============================================
       5. Fade-in Animation on Scroll
       ============================================ */
    function scrollAnimations() {
        var elements = document.querySelectorAll('.fade-in, .fade-in-left, .fade-in-right');
        if (!elements.length) return;

        if (!('IntersectionObserver' in window)) {
            elements.forEach(function (el) { el.classList.add('visible'); });
            return;
        }

        var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    observer.unobserve(entry.target);
                }
            });
        }, {
            threshold: 0.12,
            rootMargin: '0px 0px -40px 0px'
        });

        elements.forEach(function (el) { observer.observe(el); });
    }

    /* ============================================
       6. YouTube Lazy Loading
       ============================================ */
    function lazyLoadYouTube() {
        document.querySelectorAll('.video-placeholder[data-video-id]').forEach(function (placeholder) {
            placeholder.addEventListener('click', function () {
                var videoId = this.getAttribute('data-video-id');
                if (!videoId) return;

                var container = this.closest('.video-container');
                if (!container) return;

                var iframe = document.createElement('iframe');
                iframe.src = 'https://www.youtube.com/embed/' + videoId + '?autoplay=1&rel=0';
                iframe.setAttribute('allow', 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture');
                iframe.setAttribute('allowfullscreen', '');

                this.remove();
                container.appendChild(iframe);
            });
        });
    }

    /* ============================================
       7. Search Form Validation
       ============================================ */
    function searchFormValidation() {
        document.querySelectorAll('.search-form').forEach(function (form) {
            form.addEventListener('submit', function (e) {
                var input = this.querySelector('input[type="search"], input[type="text"]');
                if (input && input.value.trim().length < 2) {
                    e.preventDefault();
                    input.classList.add('error');
                    showFormError(input, 'Please enter at least 2 characters.');
                } else if (input) {
                    input.classList.remove('error');
                    clearFormError(input);
                }
            });
        });
    }

    /* ============================================
       8. Contact Form Validation
       ============================================ */
    function contactFormValidation() {
        var form = document.querySelector('.contact-form');
        if (!form) return;

        form.addEventListener('submit', function (e) {
            var valid = true;

            var name = form.querySelector('[name="name"]');
            var email = form.querySelector('[name="email"]');
            var message = form.querySelector('[name="message"]');

            if (name && name.value.trim().length < 2) {
                setFieldError(name, 'Name must be at least 2 characters.');
                valid = false;
            } else if (name) {
                clearFieldError(name);
            }

            if (email && !isValidEmail(email.value)) {
                setFieldError(email, 'Please enter a valid email address.');
                valid = false;
            } else if (email) {
                clearFieldError(email);
            }

            if (message && message.value.trim().length < 10) {
                setFieldError(message, 'Message must be at least 10 characters.');
                valid = false;
            } else if (message) {
                clearFieldError(message);
            }

            if (!valid) e.preventDefault();
        });
    }

    /* ============================================
       9. Donation Form Validation
       ============================================ */
    function donationFormValidation() {
        var form = document.querySelector('.donate-form');
        if (!form) return;

        /* Amount option selection */
        form.querySelectorAll('.amount-option').forEach(function (opt) {
            opt.addEventListener('click', function () {
                form.querySelectorAll('.amount-option').forEach(function (o) { o.classList.remove('selected'); });
                this.classList.add('selected');

                var amountInput = form.querySelector('[name="amount"]');
                if (amountInput) amountInput.value = this.getAttribute('data-amount') || this.textContent.replace(/[^\d.]/g, '');
            });
        });

        form.addEventListener('submit', function (e) {
            var valid = true;

            var amount = form.querySelector('[name="amount"]');
            var name = form.querySelector('[name="donor_name"], [name="name"]');
            var email = form.querySelector('[name="email"]');

            if (amount && (!amount.value || parseFloat(amount.value) <= 0)) {
                setFieldError(amount, 'Please enter a valid donation amount.');
                valid = false;
            } else if (amount) {
                clearFieldError(amount);
            }

            if (name && name.value.trim().length < 2) {
                setFieldError(name, 'Please enter your name.');
                valid = false;
            } else if (name) {
                clearFieldError(name);
            }

            if (email && email.value.trim() && !isValidEmail(email.value)) {
                setFieldError(email, 'Please enter a valid email address.');
                valid = false;
            } else if (email) {
                clearFieldError(email);
            }

            if (!valid) e.preventDefault();
        });
    }

    /* ============================================
       10. Gallery Lightbox
       ============================================ */
    function galleryLightbox() {
        var lightbox = document.querySelector('.lightbox');
        var lightboxImg = lightbox ? lightbox.querySelector('img') : null;
        var closeBtn = lightbox ? lightbox.querySelector('.lightbox-close') : null;

        if (!lightbox || !lightboxImg) return;

        document.querySelectorAll('.gallery-item').forEach(function (item) {
            item.addEventListener('click', function () {
                var img = this.querySelector('img');
                if (!img) return;

                lightboxImg.src = img.getAttribute('data-full') || img.src;
                lightboxImg.alt = img.alt || '';
                lightbox.classList.add('active');
                document.body.style.overflow = 'hidden';
            });
        });

        function closeLightbox() {
            lightbox.classList.remove('active');
            document.body.style.overflow = '';
            lightboxImg.src = '';
        }

        if (closeBtn) closeBtn.addEventListener('click', closeLightbox);

        lightbox.addEventListener('click', function (e) {
            if (e.target === lightbox) closeLightbox();
        });

        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape' && lightbox.classList.contains('active')) {
                closeLightbox();
            }
        });
    }

    /* ============================================
       11. Copy to Clipboard
       ============================================ */
    function copyToClipboard() {
        document.querySelectorAll('[data-copy]').forEach(function (btn) {
            btn.addEventListener('click', function () {
                var text = this.getAttribute('data-copy') || window.location.href;
                var button = this;

                if (navigator.clipboard && navigator.clipboard.writeText) {
                    navigator.clipboard.writeText(text).then(function () {
                        showCopyFeedback(button);
                    });
                } else {
                    var textarea = document.createElement('textarea');
                    textarea.value = text;
                    textarea.style.position = 'fixed';
                    textarea.style.opacity = '0';
                    document.body.appendChild(textarea);
                    textarea.select();
                    document.execCommand('copy');
                    document.body.removeChild(textarea);
                    showCopyFeedback(button);
                }
            });
        });
    }

    function showCopyFeedback(btn) {
        var original = btn.textContent;
        btn.textContent = 'Copied!';
        btn.classList.add('copied');
        setTimeout(function () {
            btn.textContent = original;
            btn.classList.remove('copied');
        }, 2000);
    }

    /* ============================================
       12. Auto-Close Django Messages
       ============================================ */
    function autoCloseAlerts() {
        document.querySelectorAll('.alert').forEach(function (alert) {
            var closeBtn = alert.querySelector('.alert-close');
            if (closeBtn) {
                closeBtn.addEventListener('click', function () {
                    dismissAlert(alert);
                });
            }

            setTimeout(function () {
                dismissAlert(alert);
            }, 5000);
        });
    }

    function dismissAlert(alert) {
        if (!alert || alert.dataset.dismissed) return;
        alert.dataset.dismissed = 'true';
        alert.style.transition = 'opacity 0.4s ease, transform 0.4s ease, margin 0.4s ease';
        alert.style.opacity = '0';
        alert.style.transform = 'translateY(-10px)';
        setTimeout(function () {
            alert.style.maxHeight = '0';
            alert.style.padding = '0';
            alert.style.margin = '0';
            alert.style.overflow = 'hidden';
            setTimeout(function () { alert.remove(); }, 400);
        }, 400);
    }

    /* ---------- Helpers ---------- */
    function isValidEmail(email) {
        return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim());
    }

    function setFieldError(field, msg) {
        field.classList.add('error');
        showFormError(field, msg);
    }

    function clearFieldError(field) {
        field.classList.remove('error');
        clearFormError(field);
    }

    function showFormError(field, msg) {
        clearFormError(field);
        var span = document.createElement('span');
        span.className = 'form-error';
        span.textContent = msg;
        field.parentNode.appendChild(span);
    }

    function clearFormError(field) {
        var existing = field.parentNode.querySelector('.form-error');
        if (existing) existing.remove();
    }

})();
