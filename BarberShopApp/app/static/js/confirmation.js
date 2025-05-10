"use strict"

document.addEventListener('DOMContentLoaded', function(){
    confirm_delete();
})

function confirm_delete(){
    const delete_button = document.getElementById('delete_button');

    delete_button.addEventListener('click', function(e){
       const confirm_delete = window.confirm("Are you sure you want to delete this user? (THERE IS NO GOING BACK)");

        if(!confirm_delete){
           e.preventDefault(); 
        }
    })
}