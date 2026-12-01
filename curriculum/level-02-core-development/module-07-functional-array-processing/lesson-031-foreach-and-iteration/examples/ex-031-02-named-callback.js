function announce(name, position) {
  console.log(`Now serving #${position + 1}: ${name}`);
}
["Ada", "Grace"].forEach(announce);
