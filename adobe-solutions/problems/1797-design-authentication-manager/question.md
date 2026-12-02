# 1797. Design Authentication Manager

**Medium** | [Actual LeetCode question](https://leetcode.com/problems/design-authentication-manager/description/)

**Original paraphrase**, verified through signed-in Copilot Browser on
December 2, 2026. Follow the link for the full statement.

## Input and output

Implement `AuthenticationManager(timeToLive)`,
`generate(tokenId, currentTime) -> None`,
`renew(tokenId, currentTime) -> None`, and
`countUnexpiredTokens(currentTime) -> int`.

Generation gives the token an expiry of `currentTime + timeToLive`.
Renewal sets the same new expiry only if the token exists and has not expired;
otherwise it does nothing. At the exact expiry timestamp the token is
already invalid, including for renewal.

## Constraints

TTL and timestamps are 1..100000000; timestamps strictly increase across
all calls. IDs contain 1..5 lowercase letters; generated IDs are unique.
There are at most 2000 total method calls.

## Original example and boundaries

TTL 4: generate `"ant"` at 2; renew at 5, extending expiry to 9;
count at 6 returns 1; renew at 9 is ignored; count at 10 returns 0.
Renewing a missing token must not create it.

## Solution and evidence

[Original Python3 solution](solution.py) | [Explanation and dry run](README.md).
Expiry map: expected `O(1)` generation/renewal, `O(g)` counting and `O(g)`
space for `g` generated tokens.
Local results: [validation.json](../../validation.json); no acceptance claim.
