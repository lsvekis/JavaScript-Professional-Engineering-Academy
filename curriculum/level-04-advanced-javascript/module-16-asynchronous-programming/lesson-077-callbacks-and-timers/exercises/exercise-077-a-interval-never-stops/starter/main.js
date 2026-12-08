let checks = 0;
const id = setInterval(() => {
  checks++;
  console.log("checking messages (" + checks + ")");
}, 15);
if (checks === 3) clearInterval(id);
