// JavaScript to handle dropdowns for mobile compatibility
document.addEventListener("DOMContentLoaded", function () {
    let dropdowns = document.querySelectorAll(".dropdown > a");
    
    dropdowns.forEach(dropdown => {
        dropdown.addEventListener("click", function (event) {
            event.preventDefault();
            let submenu = this.nextElementSibling;
            submenu.style.display = submenu.style.display === "block" ? "none" : "block";
        });
    });

    // Pika Chatbot Functions
    document.getElementById("pika-button").addEventListener("click", openPikaPopup);
    document.getElementById("close-btn").addEventListener("click", closePikaPopup);

    function openPikaPopup() {
        document.getElementById("pika-popup").style.display = "block";
    }

    function closePikaPopup() {
        document.getElementById("pika-popup").style.display = "none";
    }

    // Show the speech bubble after 2 seconds
    setTimeout(() => {
        document.getElementById("pika-speech").classList.add("show");
    }, 2000);
});
