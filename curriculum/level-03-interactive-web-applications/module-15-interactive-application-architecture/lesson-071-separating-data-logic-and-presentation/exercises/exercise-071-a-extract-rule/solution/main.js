function canEnter(age) {
  return age >= 18;
}
document.querySelector("#check").addEventListener("click", () => {
  const age = Number(document.querySelector("#age").value);
  document.querySelector("#out").textContent = canEnter(age) ? "Welcome" : "Sorry, adults only";
});
document.querySelector("#check").click();
console.log(typeof canEnter === "function" ? canEnter(18) : "no rule");
