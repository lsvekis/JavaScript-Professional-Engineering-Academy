const prefs = document.querySelector("#prefs");
const { size, gift, colour } = prefs.elements;
console.log(size.value, gift.checked, gift.value, colour.value);
gift.checked = true;
console.log(gift.checked);
