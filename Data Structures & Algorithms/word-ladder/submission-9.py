def good(x, y):
    return sum(i != j for i, j in zip(x, y)) < 2
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        n = len(wordList)
        adj = collections.defaultdict(list)
        for i in range(n):
            for j in range(i + 1, n):
                if good(wordList[i], wordList[j]):
                    adj[wordList[i]].append(wordList[j])
                    adj[wordList[j]].append(wordList[i])
            if good(beginWord, wordList[i]):
                adj[beginWord].append(wordList[i])

        visit = {beginWord}
        q = deque([(beginWord, 1)])
        while len(q) > 0:
            w, steps = q.popleft()
            if w == endWord:
                return steps
            for nei in adj[w]:
                if nei in visit : continue
                visit.add(nei)
                q.append((nei, steps + 1))
        return 0