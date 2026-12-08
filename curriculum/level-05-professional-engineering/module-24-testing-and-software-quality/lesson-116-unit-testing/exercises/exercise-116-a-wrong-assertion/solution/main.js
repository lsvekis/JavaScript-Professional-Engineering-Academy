const { assert } = academy;
const t = academy.tests();
const evens = (nums) => nums.filter((n) => n % 2 === 0);
t.test("keeps even numbers", () => assert.deepEqual(evens([1, 2, 3, 4]), [2, 4]));
t.run();
