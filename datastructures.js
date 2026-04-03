// Tasks:

// Print each student’s name and age.
// OUTPUT:
// Alice is 20 years old
// Bob is 22 years old

// For each student, calculate their average score.
// OUTPUT:
// Alice: 85
// Bob: 65

// Return the student with the highest average score.
// Get all students whose average score is above 80.
// Create a new array like this:
// [
//   { name: "Alice", average: 85 },
//   { name: "Bob", average: 65 }
// ]
// Add a new property "grade" based on average.
// OUTPUT:
// A: 90+
// B: 80–89
// C: 70–79
// D: below 70

// Count how many students passed (average ≥ 70)



const students = [
  {
    name: "Alice",
    age: 20,
    subjects: [
      { name: "Math", score: 85 },
      { name: "English", score: 78 },
      { name: "Science", score: 92 }
    ]
  },
  {
    name: "Bob",
    age: 22,
    subjects: [
      { name: "Math", score: 60 },
      { name: "English", score: 70 },
      { name: "Science", score: 65 }
    ]
  },
  {
    name: "Charlie",
    age: 19,
    subjects: [
      { name: "Math", score: 95 },
      { name: "English", score: 88 },
      { name: "Science", score: 91 }
    ]
  }
];

const studentsNameAndAge = students.map(student=> `${student.name} is ${student.age} years old`);
const allScores = students.map(student => student.subjects.map(subject => subject.score));
const averageScore = allScores.map(subject => subject.reduce((sum, score) => sum + score) / allScores.length);
const studentWithAverages = students.map((student, index) => ({...student, averageScore: averageScore[index]}));
const studentAverageScore = studentWithAverages.map(student => `${student.name}: ${student.averageScore}`);
const studentWithHighestAverage = studentWithAverages.reduce((highest, student) => {
  return student.averageScore > highest.averageScore ? student : highest;
}, studentWithAverages[0]);
const studentsScoreAbove80 = studentWithAverages.filter(student => student.averageScore > 80).map(student => student.name); 
const studentGrade = studentWithAverages.map(student => {
      let grade;

     if (student.averageScore >= 90) {grade = "A"}
     else if (student.averageScore >= 80) {grade = "B"}
     else if (student.averageScore >= 70) {grade = "C"}
     else {grade = "D"};
      return {...student, grade};

});
const passedCount = studentWithAverages.filter(student => student.averageScore >= 70).length;



console.log(studentsNameAndAge);
console.log(studentAverageScore);
console.log(studentWithHighestAverage);
console.log(studentsScoreAbove80);
console.dir(studentWithAverages, { depth: null });
console.log(studentGrade)
console.log(passedCount);
