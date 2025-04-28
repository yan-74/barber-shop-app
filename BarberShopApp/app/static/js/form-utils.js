"use strict"

document.addEventListener('DOMContentLoaded', function() {
    document.getElementById('thumbs-up').addEventListener('click', function() {
        let count = document.getElementById('up-count');
        count.textContent = parseInt(count.textContent) + 1;
    });

    document.getElementById('thumbs-down').addEventListener('click', function() {
        let count = document.getElementById('down-count');
        count.textContent = parseInt(count.textContent) + 1;
    });
});

