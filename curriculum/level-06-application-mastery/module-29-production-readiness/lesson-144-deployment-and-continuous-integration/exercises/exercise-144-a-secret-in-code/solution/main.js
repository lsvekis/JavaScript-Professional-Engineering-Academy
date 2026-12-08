const env = { API_BASE_URL: "https://staging-api.example.com" };   // set by each environment
const API_BASE_URL = env.API_BASE_URL;
const ordersUrl = API_BASE_URL + "/orders";
console.log(ordersUrl);
