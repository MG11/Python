from typing import Dict


class AuthenticationManager:
    def __init__(self, timeToLive: int):
        self.time_to_live = timeToLive
        self.expires: Dict[str, int] = {}

    def generate(self, tokenId: str, currentTime: int) -> None:
        self.expires[tokenId] = currentTime + self.time_to_live

    def renew(self, tokenId: str, currentTime: int) -> None:
        if self.expires.get(tokenId, 0) > currentTime:
            self.expires[tokenId] = currentTime + self.time_to_live

    def countUnexpiredTokens(self, currentTime: int) -> int:
        return sum(expiry > currentTime for expiry in self.expires.values())
