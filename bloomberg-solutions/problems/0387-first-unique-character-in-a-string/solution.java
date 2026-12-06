class Solution {
    public int firstUniqChar(String s) {
        int[] hash = new int[26];
        
        for(int i = 0; i< s.length(); i++){
            char c = s.charAt(i);
            hash[c-'a'] += 1;
        }
        
        for(int i = 0; i< s.length(); i++){
            char c = s.charAt(i);
            if (hash[c-'a'] == 1)
                return i;
        }
        return -1;
    }
}
