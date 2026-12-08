async function greet(id) {
  const res = await fetch("https://api.example.com/users/" + id);
  if (!res.ok) {
    console.log("Could not load user " + id + " (" + res.status + ")");
    return;
  }
  const user = await res.json();
  console.log("Hello, " + user.name);
}
await greet(5);
