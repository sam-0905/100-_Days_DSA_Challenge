// Brute force method
// Time Complexity: O(n)
// Space Complexity: O(1)

for(let i = n; i>= 1; i--){
    console.log(i);
}



// Recursive method
// Time Complexity: O(n)
// Space Complexity: O(n)

function printNto1(n){
    if(n > x) return;
    console.log(n);
    n = n+ 1
    printNto1(n);
}


// recursive before call 

// Time Complexity: O(n)
// Space Complexity: O(n)

function printNto1Before(n){
    if(n == 0) return;
    console.log(n);
    printNto1Before(n-1);
}