const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

function askNumber() {
    rl.question("Enter Number (or type 'exit' to quit): ", (num) => {
        if (num.toLowerCase() === "exit") {
            console.log("Goodbye!");
            rl.close();
            return;
        }

        num = parseInt(num);
        if (isNaN(num)) {
            console.log("Please enter a valid number.");
        }
        else {
            let print = (num % 5 === 0 || num % 3 === 0)
                ? `Your Given Number: ${num} is Divisible by ${(num % 5 === 0) ? "5" : "3"}`
                : `Your Given Number: ${num} is Not Divisible`;
            console.log(print);
        }


        askNumber();
    });
}

askNumber();
