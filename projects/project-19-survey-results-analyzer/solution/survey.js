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
  const skip = new Set(stopwords);
  const counts = {};
  for (const { comment } of responses) {
    for (const word of comment.toLowerCase().split(/[^a-z]+/)) {
      if (word.length < 3 || skip.has(word)) continue;
      counts[word] = (counts[word] ?? 0) + 1;
    }
  }
  return Object.entries(counts).map(([word, count]) => ({ word, count })).sort((a, b) => b.count - a.count || a.word.localeCompare(b.word)).slice(0, n);
}

// Average of an answer per team.
function byTeam(responses, key) {
  const groups = {};
  for (const r of responses) (groups[r.team] ??= []).push(r);
  return Object.fromEntries(Object.entries(groups).map(([team, list]) => [team, averageOf(list, key)]));
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { averageOf, ratingCounts, featureRanking, nps, topWords, byTeam };
}
