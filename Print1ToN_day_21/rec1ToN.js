// Brute force method

// Time Complexity: O(n)
// Space Complexity: O(1)

function print1ToN(n) {
    for (let i = 1; i <= n; i++) {
        console.log(i);
    }
}



// Recursion  method
// Time Complexity: O(n)
// Space Complexity: O(1)

function print(n){
    if(n === 0) return;
    console.log(n);
    print(n - 1);
}