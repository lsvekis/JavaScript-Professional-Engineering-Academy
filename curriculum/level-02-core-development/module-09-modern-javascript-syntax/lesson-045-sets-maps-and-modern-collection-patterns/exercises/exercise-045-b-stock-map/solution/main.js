const stock = new Map([["apple", 5], ["pear", 2]]);
stock.set("apple", stock.get("apple") - 2);
stock.set("plum", 10);
stock.delete("pear");
console.log(stock);
