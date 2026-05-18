/**
 * Smart City Dashboard — UI interactions
 */
(function () {
    "use strict";

    var sidebar = document.getElementById("sidebar");
    var overlay = document.getElementById("sidebarOverlay");
    var toggle = document.getElementById("menuToggle");

    if (toggle && sidebar && overlay) {
        toggle.addEventListener("click", function () {
            sidebar.classList.toggle("open");
            overlay.classList.toggle("visible");
        });

        overlay.addEventListener("click", function () {
            sidebar.classList.remove("open");
            overlay.classList.remove("visible");
        });
    }

    document.querySelectorAll(".alert").forEach(function (el) {
        setTimeout(function () {
            el.style.opacity = "0";
            el.style.transition = "opacity 0.3s ease";
            setTimeout(function () {
                el.remove();
            }, 300);
        }, 5000);
    });
})();
