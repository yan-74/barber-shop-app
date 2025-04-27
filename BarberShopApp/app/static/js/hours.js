document.addEventListener("DOMContentLoaded", () => {
    const days = [
        "Sunday",
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday"
    ];

    const dayIndex = new Date().getDay();
    const today = days[dayIndex]; 
    const elemList = document.querySelectorAll('#wrapper-hours ul li');
    elemList.forEach(li => {
        if (li.textContent.trim().startsWith(today)) {
            li.classList.add("today");
        }
    });
});
