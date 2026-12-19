Import deque from collections.
Define a RateLimiter class.
Configure limit = 5 and window = 60.
Create a dictionary to maintain separate timestamps for each user.
Implement allow(user_id, now_ts).
Remove expired timestamps before checking the limit.
Return True or False appropriately.
