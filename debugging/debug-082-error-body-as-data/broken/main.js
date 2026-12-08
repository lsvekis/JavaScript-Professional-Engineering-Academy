async function greet(id) {
  try {
    const res = await fetch("https://api.example.com/users/" + id);
    const user = await res.json();
    console.log("Hello, " + user.name);
  } catch (e) {
    console.log("Could not load user " + id);
  }
}
await greet(5);
