sessionStorage.setItem("step", "2");
localStorage.setItem("email", "kim@example.com");
console.log(sessionStorage.getItem("step"), localStorage.getItem("email"));
console.log(localStorage.length, sessionStorage.length);
localStorage.removeItem("email");
console.log(localStorage.getItem("email"));
