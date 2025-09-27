const readline = require("readline");

const rl = readline.createInterface({
    input:process.stdin,
    output:process.stdout
});

rl.question("Enter Number from(1 To 4): ", (num)=>{
    num = parseInt(num);
    switch (num) {
    case 1 :
        console.log("Spring");
        break;
    case 2 :
        console.log("Summer");
        break;
    case 3 :
        console.log("Auntum");
        break;
    case 4 :
        console.log("Winter");
        break;

    default:
        break;
}
rl.close();
})
