const fav = document.querySelector("#fav");
fav.classList.add("active");
console.log(fav.className);
fav.classList.toggle("active");
console.log(fav.classList.contains("active"), fav.className);
