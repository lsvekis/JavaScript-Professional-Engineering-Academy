const data = new FormData(document.querySelector("#topics"));
console.log(data.getAll("topic"));
console.log(Object.fromEntries(data).topic);
