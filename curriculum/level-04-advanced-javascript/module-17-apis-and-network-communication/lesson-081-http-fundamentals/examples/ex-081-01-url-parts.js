const url = new URL("https://api.example.com/products?category=office&sort=price#top");
console.log("protocol:", url.protocol);
console.log("host:", url.host);
console.log("path:", url.pathname);
console.log("query:", url.search);
console.log("category:", url.searchParams.get("category"));
console.log("hash:", url.hash);
