const status = "global";
function show() {
  const status = "function";
  {
    const status = "block";
    console.log(status);
  }
  console.log(status);
}
show();
console.log(status);
