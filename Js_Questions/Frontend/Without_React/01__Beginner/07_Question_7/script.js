// Write a program that classifies a given number as positive, negative, or zero
let num = 7

if (num%2===0) {
    console.log("The Given Number "+num+ " is Even");
}
else{
    console.log("The Given Number "+num+ " is Odd");
}


//uSING PROMPT

const readline = require('node:readline');
const { stdin, stdout } = require('node:process');

const rl = readline.createInterface({ input: stdin, output: stdout });

rl.question('Enter a number: ', numStr => {
  const num1 = Number(numStr);
  if (num1 % 2 === 0) {
    console.log(`The Given Number ${num1} is Even`);
  } else {
    console.log(`The Given Number ${num1} is Odd`);
  }
  rl.close();
});
