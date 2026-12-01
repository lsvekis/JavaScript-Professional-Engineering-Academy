const form = document.querySelector("#post");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  console.log(event.submitter.value, "->", form.elements.title.value);
});
const [draft, publish] = form.querySelectorAll("button");
form.requestSubmit(publish);
form.requestSubmit(draft);
