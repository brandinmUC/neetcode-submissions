class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordList = set(wordList)
        if endWord not in wordList:
            return 0

        wmap = defaultdict(list)
        wordList.add(beginWord)

        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1:]
                wmap[pattern].append(word)

        seen = set([beginWord])
        q = deque([beginWord])
        ctr = 1

        while q:
            for i in range(len(q)):
                w = q.popleft()
                if w == endWord:
                    return ctr
                for j in range(len(w)):
                    pattern = w[:j] + "*" + w[j + 1:]
                    for mword in wmap[pattern]:
                        if mword not in seen:
                            seen.add(mword)
                            q.append(mword)
            ctr += 1
        return 0     
