class Solution:
    hashmap = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
    
    def __init__(self):
        self.res = []
    
    def combinationshelpers(self, digits, index, output):
        if len(digits) == index:
            self.res.append(''.join(output)) if output else None
            return
        
        for a in self.hashmap.get(digits[index]):
            output.append(a)
            self.combinationshelpers(digits, index+1, output)
            output.pop()
        return
        
    def letterCombinations(self, digits: str) -> List[str]:
        
        self.combinationshelpers(digits, 0, [])
        return self.res
