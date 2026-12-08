class Solution {
    public boolean validPalindrome(String s) {
        int left=0; int right=s.length()-1;

        while(left<right){
            if(s.charAt(left)!=s.charAt(right)){
                if(left<right && s.charAt(left+1) == s.charAt(right)) left+=1;
                else if(left<right && s.charAt(left) == s.charAt(right-1)) right-=1;
                else return false;
                
            }
            left+=1; right-=1;
        }
        return true;

        // a c d c c b a
        
    }
}