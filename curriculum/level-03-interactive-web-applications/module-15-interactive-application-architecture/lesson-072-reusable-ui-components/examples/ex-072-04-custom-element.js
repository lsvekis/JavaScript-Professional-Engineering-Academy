class PriceTag extends HTMLElement {
  connectedCallback() {
    const amount = Number(this.getAttribute("amount"));
    const currency = this.getAttribute("currency") || "USD";
    this.textContent = new Intl.NumberFormat("en-CA", { style: "currency", currency }).format(amount);
  }
}
customElements.define("price-tag", PriceTag);
console.log(document.querySelector("price-tag").textContent);
const extra = document.createElement("price-tag");
extra.setAttribute("amount", "3");
extra.setAttribute("currency", "CAD");
document.body.append(extra);
console.log(extra.textContent);
