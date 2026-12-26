class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.idx = 0 # count

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.idx, tweetId]) 
        self.idx += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        maxheap = [] 

        self.following[userId].add(userId)
        for followeeId in self.following[userId]:
            if followeeId in self.tweets:
                index = len(self.tweets[followeeId]) - 1
                count, tweetId = self.tweets[followeeId][index]
                maxheap.append([count, tweetId, followeeId, index - 1])
        heapq.heapify_max(maxheap)

        while maxheap and len(res) < 10:
            count, tweetId, followeeId, index = heapq.heappop_max(maxheap)
            res.append(tweetId)

            if index >= 0:
                count, tweetId = self.tweets[followeeId][index]
                heapq.heappush_max(maxheap, [count, tweetId, followeeId, index - 1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId) 

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
