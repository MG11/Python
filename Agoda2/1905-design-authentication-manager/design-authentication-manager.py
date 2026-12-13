from collections import OrderedDict

class AuthenticationManager:

    def __init__(self, timeToLive: int):
        self.expiry = OrderedDict()
        self.life = timeToLive

    def _evict_expired(self, currentTime):
        while self.expiry:
            token_id, exp_time = self.expiry.popitem(last=False)
            if exp_time > currentTime:
                self.expiry[token_id] = exp_time
                self.expiry.move_to_end(token_id, last=False)
                break

    def generate(self, tokenId: str, currentTime: int) -> None:
        self._evict_expired(currentTime)
        self.expiry[tokenId] = self.life + currentTime

    def renew(self, tokenId: str, currentTime: int) -> None:
        self._evict_expired(currentTime)
        if tokenId in self.expiry:
            self.expiry[tokenId] = self.life + currentTime
            self.expiry.move_to_end(tokenId)

    def countUnexpiredTokens(self, currentTime: int) -> int:
        self._evict_expired(currentTime)
        return len(self.expiry)


# Your AuthenticationManager object will be instantiated and called as such:
# obj = AuthenticationManager(timeToLive)
# obj.generate(tokenId,currentTime)
# obj.renew(tokenId,currentTime)
# param_3 = obj.countUnexpiredTokens(currentTime)


 # https://leetcode.com/problems/design-authentication-manager/solutions/1118796/javapython-3-two-codes-hashmapdict-and-l-dcbb 