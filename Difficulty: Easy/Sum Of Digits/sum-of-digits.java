class Solution {
    static int sumOfDigits(int n) {
        // code here
        int sod=0;
        while(n>0){
            sod=sod+n%10;
            n/=10;
        }
        return sod;
    }
}