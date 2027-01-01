const test = require("node:test");
const assert = require("node:assert/strict");
const { escapeLike, buildSearchQuery } = require("./catalog");

test("escapes SQLite LIKE wildcard characters", () => {
  assert.equal(escapeLike("அ%_\\"), "அ\\%\\_\\\\");
});

test("builds number search", () => {
  const result = buildSearchQuery("42");
  assert.match(result.sql, /k\.number = \?/);
  assert.deepEqual(result.params, [42]);
});

test("builds Tamil substring search", () => {
  const result = buildSearchQuery("அருள்");
  assert.match(result.sql, /k\.text_ta LIKE/);
  assert.deepEqual(result.params, ["%அருள்%", "%அருள்%"]);
});

test("does not add hierarchy filters", () => {
  const result = buildSearchQuery("love", { paalId: 1, iyalId: 2, adhikaramId: 3 });
  assert.doesNotMatch(result.sql, /p\.id = \?/);
  assert.doesNotMatch(result.sql, /i\.id = \?/);
  assert.doesNotMatch(result.sql, /a\.id = \?/);
  assert.deepEqual(result.params, ["%love%", "%love%"]);
});
