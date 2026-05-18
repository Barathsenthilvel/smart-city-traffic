(function () {
    "use strict";

    var toggle = document.getElementById("passwordToggle");
    var password = document.getElementById("id_password");
    var icon = document.getElementById("passwordToggleIcon");

    if (toggle && password && icon) {
        toggle.addEventListener("click", function () {
            var isHidden = password.type === "password";
            password.type = isHidden ? "text" : "password";
            icon.textContent = isHidden ? "visibility_off" : "visibility";
        });
    }
})();
