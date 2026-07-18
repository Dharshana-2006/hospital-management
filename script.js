/* =====================================================================
   HealthPlus Hospital - shared front-end behaviour
   (dark/light mode toggle, mobile nav menu, toast notifications)
   ===================================================================== */

document.addEventListener('DOMContentLoaded', function () {

    /* ---------- Loading screen ---------- */
    // Hide the loading overlay once the page (including images/CSS) has
    // finished loading. A tiny minimum delay keeps it from feeling like
    // a flicker on fast connections.
    const loadingScreen = document.getElementById('loadingScreen');
    if (loadingScreen) {
        window.addEventListener('load', function () {
            setTimeout(function () {
                loadingScreen.classList.add('hidden');
            }, 250);
        });
    }

    /* ---------- Dark / Light mode toggle ---------- */
    const themeToggle = document.getElementById('themeToggle');
    const body = document.body;

    // Remember the user's choice using localStorage so it persists
    // between page visits.
    const savedTheme = localStorage.getItem('hms-theme');
    if (savedTheme === 'dark') {
        body.classList.add('dark-mode');
        updateThemeIcon(true);
    }

    if (themeToggle) {
        themeToggle.addEventListener('click', function () {
            const isDark = body.classList.toggle('dark-mode');
            localStorage.setItem('hms-theme', isDark ? 'dark' : 'light');
            updateThemeIcon(isDark);
        });
    }

    function updateThemeIcon(isDark) {
        const icon = themeToggle.querySelector('i');
        if (!icon) return;
        icon.classList.toggle('fa-moon', !isDark);
        icon.classList.toggle('fa-sun', isDark);
    }

    /* ---------- Mobile nav menu ---------- */
    const menuToggle = document.getElementById('menuToggle');
    const navLinks = document.getElementById('navLinks');
    if (menuToggle && navLinks) {
        menuToggle.addEventListener('click', function () {
            navLinks.classList.toggle('open');
        });
    }
});

/* ---------- Toast notifications ---------- */
// Usage: showToast('Your message here');
function showToast(message) {
    let container = document.getElementById('toastContainer');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toastContainer';
        document.body.appendChild(container);
    }
    const toast = document.createElement('div');
    toast.className = 'toast';
    toast.textContent = message;
    container.appendChild(toast);

    // Remove the toast automatically after 3.5 seconds
    setTimeout(function () {
        toast.remove();
    }, 3500);
}
