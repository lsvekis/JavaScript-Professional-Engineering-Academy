function createPriceClient(fetchPrice) {
  const cache = new Map();
  return {
    async get(sku) {
      try { const price = await fetchPrice(sku); cache.set(sku, price); return { price, stale: false }; }
      catch (e) { if (cache.has(sku)) return { price: cache.get(sku), stale: true }; throw e; }
    }
  };
}
let up = true;
const fetchPrice = async (sku) => { if (!up) throw new Error("timeout"); return sku === "lamp" ? 30 : 99; };
const client = createPriceClient(fetchPrice);
(async () => {
  console.log(await client.get("lamp"));
  up = false;
  console.log(await client.get("lamp"));
  try { await client.get("desk"); } catch (e) { console.log("error:", e.message); }
})();
