document.querySelectorAll("#tasks .done").forEach((li) => li.remove());
const left = document.querySelectorAll("#tasks li");
console.log(left.length, left[0].textContent);
