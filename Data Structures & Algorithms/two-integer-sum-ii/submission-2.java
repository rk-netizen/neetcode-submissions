class Solution {
    public int[] twoSum(int[] numbers, int target) {
        HashMap<Integer,Integer> hash = new HashMap();

        for(int i=0;i<numbers.length;i++){
            int diff = target-numbers[i];
            if(hash.containsKey(diff)){
                return new int[] {hash.get(diff),i+1};

            }
            hash.put(numbers[i],i+1);
        }
        return new int[] {};
        
    }
}
