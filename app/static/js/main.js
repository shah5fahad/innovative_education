$(function () {
    const $toggle = $(".menu-toggle");
    const $nav = $(".main-nav");

    $toggle.on("click", function () {
        const isOpen = $nav.toggleClass("open").hasClass("open");
        $(this).attr("aria-expanded", isOpen ? "true" : "false");
    });

    $(".main-nav a").on("click", function () {
        $nav.removeClass("open");
        $toggle.attr("aria-expanded", "false");
    });

    // Lightweight client-side validation feedback.
    $("#consultationForm").on("submit", function (event) {
        const email = $(this).find('input[type="email"]').val();
        if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
            event.preventDefault();
            alert("Please enter a valid email address.");
        }
    });

    // Subtle reveal animation for cards as they enter the viewport.
    if ("IntersectionObserver" in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.12 });
        document.querySelectorAll(".feature-card, .programme-card, .tutor-card, .subject-card").forEach((el) => observer.observe(el));
    } else {
        $(".feature-card, .programme-card, .tutor-card, .subject-card").addClass("is-visible");
    }
});
