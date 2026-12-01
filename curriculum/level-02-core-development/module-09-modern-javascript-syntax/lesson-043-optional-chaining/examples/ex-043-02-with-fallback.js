const profile = { name: "Grace", social: null };
const handle = profile.social?.handle ?? "(none)";
console.log(handle);
