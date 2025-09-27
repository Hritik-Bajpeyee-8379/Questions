
//* For Nodejs
// const readline = require("readline");

// const rl = readline.createInterface({
//     input:process.stdin,
//     output:process.stdout
// });

// rl.question("Enter Age: ",(age)=>{
//     age = parseInt(age);
//     Check(age)
//     rl.close;
// })

//* For Windows Console

// let age = prompt("Enter Age: ");
// age = parseInt(age);
// Check(age);



 function Check(age){

let message= (age>=18)? "Adult":"Minor";
console.log(message)
}