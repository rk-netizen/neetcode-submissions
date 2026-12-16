class Solution {
    public int calPoints(String[] operations) {
        Stack<Integer> stack = new Stack();

        for (String s : operations) {
            if (s.equals("+")) {
                int top = stack.pop();
                int prev = stack.peek();
                stack.push(top);
                int sum = prev + top; 
                stack.push(sum);
            }else if(s.equals("C")){
                stack.pop();

            }else if(s.equals("D")){
                int d = stack.peek() * 2;
                stack.push(d);
            }
             else {
                stack.push(Integer.parseInt(s));
            }
        }

        int sum = 0;
        for(int val: stack){
            sum+=val;

        }
        return sum;
    }
}