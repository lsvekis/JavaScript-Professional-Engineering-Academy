// analyzer.js · analysis logic. Pure functions over nested data.

// Average of numbers, to one decimal place (0 for an empty list).
function average(numbers) {
  // TODO (stage 1): sum with reduce, divide by the length, round to one decimal; 0 for an empty list
  return 0;
}

// Letter for an average.
function letterFor(avg) {
  // TODO (stage 1): A 90+, B 80+, C 70+, D 60+, otherwise F
  return "";
}

// One summary per student: { name, average, letter }.
function studentSummaries(students) {
  // TODO (stage 1): map each student to { name, average, letter } using Object.values on the scores
  return [];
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
