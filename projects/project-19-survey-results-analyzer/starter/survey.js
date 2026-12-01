// survey.js · survey analysis. Pure functions over the responses.

// Average of a numeric answer, to one decimal place.
function averageOf(responses, key) {
  // TODO (stage 1): average of r[key] across the responses, one decimal; 0 for none
  return 0;
}

// How many responses gave each satisfaction rating from 1 to 5.
function ratingCounts(responses) {
  // TODO (stage 1): an array of five counts: index 0 for rating 1 … index 4 for rating 5
  return [0, 0, 0, 0, 0];
}

// Feature mentions, most used first.
function featureRanking(responses) {
  // TODO (stage 2): flatMap the features, count them in a Map, return [{ feature, count }] sorted by count then name
  return [];
}

// Net Promoter Score from the 0–10 recommend answers.
function nps(responses) {
  // TODO (stage 2): promoters score 9–10, detractors 0–6; NPS = (promoters − detractors) ÷ total × 100, rounded
  return 0;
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
