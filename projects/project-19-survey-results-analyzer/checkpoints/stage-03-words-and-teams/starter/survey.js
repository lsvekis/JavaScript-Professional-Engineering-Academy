// survey.js · survey analysis. Pure functions over the responses.

// Average of a numeric answer, to one decimal place.
function averageOf(responses, key) {
  if (responses.length === 0) return 0;
  return Math.round(responses.reduce((sum, r) => sum + r[key], 0) / responses.length * 10) / 10;
}

// How many responses gave each satisfaction rating from 1 to 5.
function ratingCounts(responses) {
  const counts = [0, 0, 0, 0, 0];
  for (const { satisfaction } of responses) counts[satisfaction - 1]++;
  return counts;
}

// Feature mentions, most used first.
function featureRanking(responses) {
  const counts = new Map();
  for (const f of responses.flatMap((r) => r.features)) counts.set(f, (counts.get(f) ?? 0) + 1);
  return [...counts].map(([feature, count]) => ({ feature, count })).sort((a, b) => b.count - a.count || a.feature.localeCompare(b.feature));
}

// Net Promoter Score from the 0–10 recommend answers.
function nps(responses) {
  if (responses.length === 0) return 0;
  const promoters = responses.filter((r) => r.recommend >= 9).length;
  const detractors = responses.filter((r) => r.recommend <= 6).length;
  return Math.round((promoters - detractors) / responses.length * 100);
}

// The n most common comment words: [{ word, count }].
function topWords(responses, stopwords, n) {
  // TODO (stage 3): lower-case each comment, split on anything that is not a letter, drop stop words and words under 3 letters, count, sort by count then word, take n
  return [];
}

// Average of an answer per team.
function byTeam(responses, key) {
  // TODO (stage 3): group responses by team, then average the key for each team; return { team: average }
  return {};
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { averageOf, ratingCounts, featureRanking, nps, topWords, byTeam };
}
