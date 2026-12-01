const company = "Acme";
function team() {
  const teamName = "Web";
  function member() {
    const person = "Ada";
    return `${person} / ${teamName} / ${company}`;
  }
  return member();
}
console.log(team());
