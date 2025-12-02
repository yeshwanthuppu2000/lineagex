document.addEventListener("DOMContentLoaded", function() {
    fetch("/api/greeting")
        .then(response => response.json())
        .then(data => {
            document.getElementById("greeting").innerText = data.greeting;
        });
});
