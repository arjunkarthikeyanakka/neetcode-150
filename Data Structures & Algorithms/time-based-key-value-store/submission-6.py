from bisect import bisect_left as bl
from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.store=defaultdict(dict)

    def set(self, key: str, value: str, ts: int) -> None:
        self.store[key][ts]=value

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        ts=list(self.store[key].keys())
        if ts[-1]<timestamp:
            return self.store[key][ts[-1]]
        if ts[0]>timestamp:
            return ""
        idx=bl(ts,timestamp)
        if ts[idx]>timestamp:
            idx=max(idx-1,0)
        return self.store[key][ts[idx]]