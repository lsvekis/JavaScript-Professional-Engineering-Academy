const form = document.getElementById("f");
function readSignup(form) {
  const { email, subscribe } = form.elements;
  return { email: email.value, subscribed: Boolean(subscribe.value) };
}
const signup = readSignup(form);
console.log(signup.email, "subscribed:", signup.subscribed);
