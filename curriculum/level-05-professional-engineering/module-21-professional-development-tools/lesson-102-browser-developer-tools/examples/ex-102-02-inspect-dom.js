const btn = document.querySelector("#buy");
console.log(btn.outerHTML);
console.log("classes:", [...btn.classList].join(", "));
console.log("disabled:", btn.disabled, "| cursor:", getComputedStyle(btn).cursor);
btn.disabled = false;
console.log("after edit:", btn.outerHTML);
