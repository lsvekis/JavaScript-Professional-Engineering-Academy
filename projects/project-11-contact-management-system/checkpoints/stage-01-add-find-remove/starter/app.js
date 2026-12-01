// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

let contacts = CONTACTS;
const $ = (id) => document.querySelector("#" + id);

function render() {
  const shown = sortContacts(searchContacts(contacts, $("search").value), $("sort").value);
  $("list").innerHTML = "";
  for (const c of shown) {
    const li = document.createElement("li");
    li.innerHTML = "<span><strong></strong><br><span class=\"small muted\"></span></span><button type=\"button\" class=\"secondary\">Delete</button>";
    li.querySelector("strong").textContent = c.name;
    li.querySelector(".muted").textContent = [c.email, c.phone, c.company].filter(Boolean).join(" · ");
    li.querySelector("button").dataset.id = c.id;
    li.querySelector("button").setAttribute("aria-label", "Delete " + c.name);
    $("list").append(li);
  }
  $("count").textContent = shown.length + " of " + contacts.length + " contacts";
  $("companies").textContent = Object.entries(companyCounts(contacts)).map(([k, n]) => (k || "No company") + ": " + n).join(" · ");
}

$("search").addEventListener("input", render);
$("sort").addEventListener("change", render);
$("list").addEventListener("click", (event) => {
  const b = event.target.closest("button[data-id]");
  if (b) { contacts = removeById(contacts, Number(b.dataset.id)); render(); }
});
$("add-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const c = normalizeContact({ name: $("name").value, email: $("email").value, phone: $("phone").value, company: $("company").value });
  const errors = validateContact(c, contacts);
  $("form-error").textContent = Object.values(errors).join(" ");
  if (Object.keys(errors).length) return;
  contacts = addContact(contacts, c);
  event.target.reset();
  render();
});
render();
