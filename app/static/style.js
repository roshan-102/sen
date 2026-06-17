window.addEventListener("load", function () {
    const result = document.getElementById("result");

    const navEntries = performance.getEntriesByType("navigation");

    if (
        result &&
        navEntries.length > 0 &&
        navEntries[0].type === "reload"
    ) {
        result.style.display = "none";
    }
});




















      