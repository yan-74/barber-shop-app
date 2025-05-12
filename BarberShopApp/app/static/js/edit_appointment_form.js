"use strict"

document.addEventListener('DOMContentLoaded', function() {
    let edit_appointment_form = document.getElementById('edit_appointment_form')
    let review_form = document.getElementById('review_form')
    
    document.getElementById('edit_appointment_button').addEventListener('click', function() {
        if(review_form.style.display!='none'){
            review_form.style.display='none'
        }
        edit_appointment_form.style.display='block'
    });
    document.getElementById('review_button').addEventListener('click', function() {
        if(edit_appointment_form.style.display!='none'){
            edit_appointment_form.style.display='none'
        }
        review_form.style.display='block'
    });
});

