class Solution {
    public boolean isAnagram(String s, String t) {
        if(s.length()!=t.length()) return false;

        HashMap<Character,Integer> s_map = new HashMap();
        HashMap<Character,Integer> t_map = new HashMap();

        for(int i=0;i<s.length();i++){
            char s_char = s.charAt(i);
            char t_char = t.charAt(i);

            s_map.put(s_char,s_map.getOrDefault(s_char,0)+1);
            t_map.put(t_char,t_map.getOrDefault(t_char,0)+1);

        }

        return s_map.equals(t_map);

        // for(char c: s_map.keySet()){
        //     if(s_map.get(c)!=t_map.get(c)) return false;
        // }
        // return true;

    }
}
