"use strict"

document.addEventListener('DOMContentLoaded', function() {
    let edit_form = document.getElementById('edit_form')
    let review_form = document.getElementById('review_form')
    document.getElementById('edit_button').addEventListener('click', function() {
        if(review_form.style.display!='none'){
            review_form.style.display='none'
        }
        edit_form.style.display='block'
    });
    document.getElementById('review_button').addEventListener('click', function() {
        if(edit_form.style.display!='none'){
            edit_form.style.display='none'
        }
        review_form.style.display='block'
    });
});

