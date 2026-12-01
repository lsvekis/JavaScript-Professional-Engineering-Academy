const visits = ["home", "shop", "home", "cart", "shop"];
const pages = new Set(visits);
console.log(pages.size);
console.log([...pages]);
