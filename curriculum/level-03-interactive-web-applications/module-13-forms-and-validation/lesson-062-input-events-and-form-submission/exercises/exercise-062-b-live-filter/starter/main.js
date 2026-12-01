const filter = document.querySelector("#filter");
const items = [...document.querySelectorAll("#fruits li")];
// TODO: on input, hide every li whose text does not include the filter
// text (ignore case)
filter.value = "ap";
filter.dispatchEvent(new Event("input"));
console.log(items.filter((li) => !li.hidden).map((li) => li.textContent).join(", "));
