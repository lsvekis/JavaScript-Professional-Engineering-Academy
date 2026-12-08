// createPriceClient(fetchPrice) returns async get(sku):
//   on success: remember the price and return { price, stale: false }
//   on failure: if a price was remembered, return { price: <remembered>, stale: true }; otherwise rethrow the error
let up = true;
const fetchPrice = async (sku) => { if (!up) throw new Error("timeout"); return sku === "lamp" ? 30 : 99; };
const client = createPriceClient(fetchPrice);
(async () => {
  console.log(await client.get("lamp"));
  up = false;
  console.log(await client.get("lamp"));
  try { await client.get("desk"); } catch (e) { console.log("error:", e.message); }
})().catch((e) => console.log(e.message));
