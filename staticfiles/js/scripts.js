document.addEventListener("DOMContentLoaded", () => {
    console.log("Form page loaded.");

    const form = document.querySelector("form");
    form.addEventListener("submit", () => {
        alert("Submitting person details...");
    });
});
