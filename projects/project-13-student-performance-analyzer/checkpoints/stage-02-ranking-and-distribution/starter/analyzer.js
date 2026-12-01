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
  // TODO (stage 2): sort a copy of the summaries by average, highest first; then take the first n with slice
  return summaries;
}

// How many students have each letter.
function gradeDistribution(summaries) {
  // TODO (stage 2): reduce into { A: 0, B: 0, C: 0, D: 0, F: 0 } counting each letter
  return { A: 0, B: 0, C: 0, D: 0, F: 0 };
}

// Average per subject: { math: 79, ... }.
function subjectAverages(students) {
  // TODO (stage 3): for each subject name in the first student's scores, average that subject across all students
  return {};
}

// A student's weakest subject.
function weakestSubject(scores) {
  // TODO (stage 3): the subject with the lowest score, using Object.entries and reduce
  return "";
}

// Students below a threshold, with their weakest subject.
function needsSupport(students, threshold) {
  // TODO (stage 3): students whose average is below threshold, as { name, average, weakest }
  return [];
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { average, letterFor, studentSummaries, rankStudents, gradeDistribution, subjectAverages, weakestSubject, needsSupport };
}
