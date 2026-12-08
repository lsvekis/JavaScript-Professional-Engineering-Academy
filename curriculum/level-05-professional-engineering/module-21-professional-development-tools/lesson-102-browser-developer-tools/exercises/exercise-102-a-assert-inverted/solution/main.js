const stock = [{ name: "Lamp", qty: 3 }, { name: "Mug", qty: -1 }, { name: "Pen", qty: 0 }];
for (const item of stock) console.assert(item.qty >= 0, item.name + " has negative stock");
