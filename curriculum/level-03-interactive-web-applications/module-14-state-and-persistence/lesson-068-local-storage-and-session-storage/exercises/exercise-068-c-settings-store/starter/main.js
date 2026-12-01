// Write createSettings(prefix, defaults) returning:
//   get(name)        -> stored value converted to the type of defaults[name]
//                       (number, boolean or string), or the default
//   set(name, value) -> stores String(value) under prefix + name
// Booleans are stored as "true"/"false". Wrap storage access in try/catch.
