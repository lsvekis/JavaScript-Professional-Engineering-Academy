function formatAddress({ street, city, country = "UK" } = {}) {
  if (!street) return "Unknown address";
  return `${street}, ${city}, ${country}`;
}
console.log(formatAddress({ street: "1 High St", city: "Leeds" }));
console.log(formatAddress());
