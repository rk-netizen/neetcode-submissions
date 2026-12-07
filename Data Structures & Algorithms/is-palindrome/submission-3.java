class Solution {
    public boolean isPalindrome(String s) {
        String txt = "";
        for(int i=0;i<s.length();i++){
            char c = s.charAt(i);
            if(Character.isDigit(c) || Character.isLetter(c)){
                txt+=c;
            }
        }
        txt = txt.toLowerCase();
        int left=0;int right=txt.length()-1;
        while(left<right){
            if(txt.charAt(left)!=txt.charAt(right)) return false;
            left+=1;right-=1;
        }
        return true; 
    }
}
