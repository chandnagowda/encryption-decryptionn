const button = document.querySelector("button");

button.addEventListener("mouseover", () => {

    button.innerHTML = "SYSTEM SECURED";
});

button.addEventListener("mouseout", () => {

    button.innerHTML = "ENCRYPT MESSAGE";
});

// Typing animation

const title = document.querySelector(".glow");

const text = "CYBERSHIELD";

let index = 0;

title.innerHTML = "";

function typeEffect(){

    if(index < text.length){

        title.innerHTML += text.charAt(index);
        index++;

        setTimeout(typeEffect, 150);
    }
}

window.onload = typeEffect;