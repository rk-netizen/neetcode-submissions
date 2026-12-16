class Solution {
    public boolean isValid(String s) {
        if (s == null || s.length() <= 1 || s.isEmpty())
            return false;
        if (s.charAt(0) == ']' || s.charAt(0) == '}' || s.charAt(0) == ')')
            return false;

        Stack<Character> stack = new Stack();

        for (int i = 0; i < s.length(); i++) {
            if (i>0 && s.charAt(i) == '}') {
                if (stack.peek() == '{')
                    stack.pop();
            } else if (i>0 && s.charAt(i) == ')') {
                if (stack.peek() == '(')
                    stack.pop();
            } else if (i>0 && s.charAt(i) == ']') {
                if (stack.peek() == '[')
                    stack.pop();
            } else {
                stack.push(s.charAt(i));
            }
        }
        return stack.isEmpty() ? true : false;
    }
}
