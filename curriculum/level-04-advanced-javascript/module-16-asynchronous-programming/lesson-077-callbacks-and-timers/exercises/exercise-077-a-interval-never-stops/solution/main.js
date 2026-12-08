let checks = 0;
const id = setInterval(() => {
  checks++;
  console.log("checking messages (" + checks + ")");
  if (checks === 3) clearInterval(id);
}, 15);
