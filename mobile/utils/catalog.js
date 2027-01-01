function escapeLike(value) {
  return String(value).replace(/[\\%_]/g, "\\$&");
}

function buildSearchQuery(rawQuery, filters = {}) {
  const query = String(rawQuery || "").trim();
  const conditions = [];
  const params = [];

  if (/^\d+$/.test(query)) {
    conditions.push("k.number = ?");
    params.push(Number(query));
  } else if (query) {
    const escaped = escapeLike(query);
    conditions.push("(k.text_ta LIKE ? ESCAPE '\\' OR k.transliteration LIKE ? ESCAPE '\\')");
    params.push(`%${escaped}%`, `%${escaped}%`);
  }

  const fromAndJoins =
    "FROM kural k " +
    "JOIN adhikaram a ON a.id = k.adhikaram_id " +
    "JOIN iyal i ON i.id = a.iyal_id " +
    "JOIN paal p ON p.id = i.paal_id";
  const where = conditions.length ? `WHERE ${conditions.join(" AND ")}` : "";

  return {
    sql:
      "SELECT k.id, k.number, k.text_ta, k.transliteration, " +
      "a.id AS adhikaram_id, a.name_ta AS adhikaram_name " +
      fromAndJoins +
      ` ${where} ORDER BY k.number LIMIT 100`,
    params,
  };
}

function cleanKuralText(value) {
  return String(value || "").replace(/<br\s*\/?>/gi, "\n").replace(/\r/g, "").trim();
}

module.exports = { escapeLike, buildSearchQuery, cleanKuralText };
