async function loadUserName(id) {
  try {
    const res = await fetch("https://api.example.com/users/" + id);
    if (!res.ok) throw new Error("HTTP " + res.status);
    const user = await res.json();
    return user.name;
  } catch (error) {
    return "Unknown user";
  }
}
console.log(await loadUserName(3));
console.log(await loadUserName(42));
