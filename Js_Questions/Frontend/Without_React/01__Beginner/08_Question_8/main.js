const { Console } = require("console");
const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output:process.stdout
});

function Classsifying(check) {
    if (check === 0) {
        console.log("Its Zero")
    } else if (check > 0){
        console.log("Its Positive")
    }
    else{
        console.log("Its Negative")
    }
}

rl.question("Enter The Number: ", (num)=>{
    num = parseInt(num);
    Classsifying(num)
    rl.close()
  
})