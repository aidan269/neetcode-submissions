class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> List[str]:
        res = []
        i = currentState.find("++")
        while i != -1:
            res.append(currentState[:i] + "--" + currentState[i + 2:])
            i = currentState.find("++", i + 1)
        return res
