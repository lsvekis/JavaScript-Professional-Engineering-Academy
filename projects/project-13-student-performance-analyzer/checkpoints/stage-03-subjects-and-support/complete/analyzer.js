// analyzer.js · analysis logic. Pure functions over nested data.

// Average of numbers, to one decimal place (0 for an empty list).
function average(numbers) {
  if (numbers.length === 0) return 0;
  const sum = numbers.reduce((a, b) => a + b, 0);
  return Math.round(sum / numbers.length * 10) / 10;
}

// Letter for an average.
function letterFor(avg) {
  if (avg >= 90) return "A";
  if (avg >= 80) return "B";
  if (avg >= 70) return "C";
  if (avg >= 60) return "D";
  return "F";
}

// One summary per student: { name, average, letter }.
function studentSummaries(students) {
  return students.map(({ name, scores }) => {
    const avg = average(Object.values(scores));
    return { name, average: avg, letter: letterFor(avg) };
  });
}

// The top n summaries by average.
function rankStudents(summaries, n = summaries.length) {
  return [...summaries].sort((a, b) => b.average - a.average).slice(0, n);
}

// How many students have each letter.
function gradeDistribution(summaries) {
  return summaries.reduce((counts, s) => {
    counts[s.letter]++;
    return counts;
  }, { A: 0, B: 0, C: 0, D: 0, F: 0 });
}

// Average per subject: { math: 79, ... }.
function subjectAverages(students) {
  if (students.length === 0) return {};
  const subjects = Object.keys(students[0].scores);
  const result = {};
  for (const subject of subjects) result[subject] = average(students.map((s) => s.scores[subject]));
  return result;
}

// A student's weakest subject.
function weakestSubject(scores) {
  return Object.entries(scores).reduce((low, entry) => (entry[1] < low[1] ? entry : low))[0];
}

// Students below a threshold, with their weakest subject.
function needsSupport(students, threshold) {
  return students
    .map((s) => ({ name: s.name, average: average(Object.values(s.scores)), weakest: weakestSubject(s.scores) }))
    .filter((s) => s.average < threshold);
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { average, letterFor, studentSummaries, rankStudents, gradeDistribution, subjectAverages, weakestSubject, needsSupport };
}
