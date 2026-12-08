// loadScore(callback) is provided: it calls callback(87) after 40 ms.
function loadScore(callback) {
  setTimeout(() => callback(87), 40);
}
// Print "Loading score..." first, then "Score: 87 (pass)" when it arrives.
// A score of 50 or more is a pass, otherwise "fail".
