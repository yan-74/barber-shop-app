"use strict"

document.addEventListener('DOMContentLoaded', function() {
    let review_form = document.getElementById('review_form')
    
    console.log("Edit review button:", document.getElementById('edit_review_button'));

    document.getElementById('edit_review_button').addEventListener('click', function() {
        console.log('test')
        edit_review_form.style.display='block'
    });
});

