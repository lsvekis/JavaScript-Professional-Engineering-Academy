const close = document.querySelector("#close");
close.addEventListener("click", () => {
  document.querySelector("#banner").remove();
  console.log("Banner closed");
}, { once: true });
close.click();
close.click();
