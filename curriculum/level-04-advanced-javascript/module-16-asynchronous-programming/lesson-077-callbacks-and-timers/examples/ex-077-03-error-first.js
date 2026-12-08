function findUser(id, callback) {
  setTimeout(() => {
    const users = { 1: "Ada", 2: "Ben" };
    if (!users[id]) callback(new Error("No user " + id), null);
    else callback(null, users[id]);
  }, 10);
}
function show(err, name) {
  if (err) console.log("Error:", err.message);
  else console.log("Found:", name);
}
findUser(2, show);
findUser(9, show);
