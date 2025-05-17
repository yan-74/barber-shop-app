"use strict"

// thumbs up and thumbs down functionality in the 'was this review helpful section'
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

