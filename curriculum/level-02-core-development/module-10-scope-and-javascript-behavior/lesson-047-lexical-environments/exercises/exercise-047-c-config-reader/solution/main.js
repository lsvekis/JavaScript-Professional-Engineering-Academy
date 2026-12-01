function createReader(config) {
  return {
    get(key) {
      if (!(key in config)) throw new Error(`Unknown setting: ${key}`);
      return config[key];
    },
    describe() {
      return Object.keys(config).join(", ");
    }
  };
}
console.log(createReader({ theme: "dark", lang: "en" }).describe());
console.log(createReader({ lang: "fr" }).get("lang"));
