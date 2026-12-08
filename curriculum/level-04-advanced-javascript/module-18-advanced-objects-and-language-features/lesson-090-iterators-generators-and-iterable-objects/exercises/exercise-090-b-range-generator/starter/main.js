// range(start, end, step = 1) yields start, start + step, ... while below end.
// A negative step counts down while above end. A step of 0 throws RangeError("step cannot be 0").
console.log([...range(0, 5)]);
console.log([...range(10, 0, -3)]);
console.log([...range(2, 3, 0.5)]);
