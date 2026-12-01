const tea = document.querySelector("#tea");
console.log(tea.dataset.id, typeof tea.dataset.id);
console.log(Number(tea.dataset.unitPrice) * 2);
tea.dataset.selected = "yes";
console.log(tea.getAttribute("data-selected"));
