class Solution {
    public boolean isValid(String s) {
        if (s == null || s.length() <= 1 || s.isEmpty())
            return false;

        Stack<Character> stack = new Stack();

        for (int i = 0; i < s.length(); i++) {
            if (i > 0 && s.charAt(i) == '}') {
                if (stack.size() >= 1 && stack.peek() == '{')
                    stack.pop();
                else
                    return false;
            } else if (i > 0 && s.charAt(i) == ')') {
                if (stack.size() >= 1 && stack.peek() == '(')
                    stack.pop();
                else
                    return false;
            } else if (i > 0 && s.charAt(i) == ']') {
                if (stack.size() >= 1 && stack.peek() == '[')
                    stack.pop();
                else
                    return false;
            } else {
                stack.push(s.charAt(i));
            }
        }
        return stack.isEmpty() ? true : false;
    }
}
