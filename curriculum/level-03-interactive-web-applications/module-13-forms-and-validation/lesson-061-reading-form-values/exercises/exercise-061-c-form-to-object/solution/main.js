function formToObject(form) {
  const data = new FormData(form);
  const obj = {};
  for (const key of new Set(data.keys())) {
    const all = data.getAll(key);
    obj[key] = all.length > 1 ? all : all[0];
  }
  return obj;
}
console.log(JSON.stringify(formToObject(document.querySelector("#profile"))));
