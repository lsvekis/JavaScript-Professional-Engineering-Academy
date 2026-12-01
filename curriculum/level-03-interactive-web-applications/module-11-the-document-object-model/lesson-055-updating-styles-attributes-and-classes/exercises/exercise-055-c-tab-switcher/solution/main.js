function setTab(index) {
  document.querySelectorAll(".tab").forEach((tab, i) => {
    tab.classList.toggle("active", i === index);
    tab.setAttribute("aria-selected", String(i === index));
  });
  document.querySelectorAll(".panel").forEach((panel, i) => {
    panel.hidden = i !== index;
  });
}
setTab(2);
console.log(document.querySelector(".panel:not([hidden])").textContent);
