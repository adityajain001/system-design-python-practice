# Consistent hashing

This exercise uses a circular mapping to allot lookup requests to servers. A request is allotted to the first virtual node clockwise from its hash position. If its hash is past the last position, the lookup goes back to the first one.

Run the experiment from the repository root with `python3 "consistent hashing/constant_hashing.py"`.

## Interview questions

### Why does giving each physical server more virtual nodes make the load more even?

When each physical server occupies different parts of the circle in shorter intervals, the total ring space owned by each server tends to be closer to an equal share. The servers can still receive different numbers of lookup requests. If a lot of request hashes fall between virtual nodes `k` and `k + 1`, those requests go to the physical server that owns `k + 1`. The total space owned by each server can still be different, and the requests can land unevenly in a finite run.

### What happens to a hot key when I add more virtual nodes?

In consistent hashing, I move clockwise from the key's hash to the next virtual node. Adding virtual nodes can give the hot key a new node closer in the clockwise direction, so it can move to a different server. All the requests for that same key have the same hash, so all its traffic still goes to one server.

### What happens when server B goes offline?

First I find the key for server B in `nodePositions`. For each position in its list, I remove the corresponding entry from `nodeMappings`. In the end I remove the server B entry from `nodePositions` too. The requests that earlier went to B get allotted to the next remaining virtual node clockwise. Other keys keep their servers.

## Load distribution experiment

I used the same 10,000 request keys with three servers. With an even split, each server would receive about 33.3% of the requests.

| Virtual nodes per server | A | B | C | Gap between busiest and least busy |
| --- | ---: | ---: | ---: | ---: |
| 50 | 3,665 | 3,698 | 2,637 | 1,061 |
| 200 | 3,111 | 3,536 | 3,353 | 425 |

I measured the distance from an even split by taking the absolute difference between each server's share and 33⅓%. The largest distance fell from 6.96 to 2.22 percentage points.
