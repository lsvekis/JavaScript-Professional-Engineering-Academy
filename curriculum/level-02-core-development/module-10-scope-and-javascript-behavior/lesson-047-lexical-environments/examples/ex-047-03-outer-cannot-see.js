function outer() {
  function inner() {
    const secret = 42;
    return secret;
  }
  console.log(inner());
  console.log(typeof secret);
}
outer();
