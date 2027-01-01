# Explanation

## Prompt

~~~~text
How does a load balancer decide where to send a request?
~~~~

## Replies

Select a title to close or open that reply.

<details open>
<summary><b>Plugin off</b></summary>

A load balancer first narrows the list to backends that can take the request, then applies a rule to pick one.

**1. Filter out unhealthy servers.** It probes each backend (a TCP connect or an HTTP request such as `GET /health`) or watches real traffic for errors. Failing servers are removed until they recover.

**2. Match the request to a pool.** A layer 7 (HTTP) balancer can route on hostname, path, headers or cookies, so `/api/*` goes to one group and `/images/*` to another. A layer 4 (TCP/UDP) balancer only sees IP addresses and ports, so it chooses per connection rather than per request.

**3. Pick a server from the pool** using an algorithm:

| Algorithm | How it picks | Good for |
|---|---|---|
| Round robin | Each server in turn | Similar servers and similar requests |
| Weighted round robin | In turn, with bigger servers getting more | Mixed hardware |
| Least connections | The server with the fewest active connections | Requests that vary a lot in duration |
| Least response time | The server responding fastest, often also counting load | Latency-sensitive services |
| Hashing | A hash of the client IP, URL or user ID | Keeping the same key on the same server, e.g. for caching |
| Random two choices | Two servers at random, then the less busy one | Large fleets with several balancers |

**Stickiness can override the algorithm.** If a server holds session data in memory, the balancer can set a cookie so that user keeps returning to it. This can unbalance load, which is why many systems keep sessions in a shared store instead.

**Two subtleties**
- Plain hashing (`hash % number_of_servers`) remaps most keys when a server is added or removed. *Consistent hashing* moves only a small share of them.
- "Least busy" is only as good as the balancer's information. With several balancers, each sees only part of the traffic, and they can all pile onto the same apparently idle server. Random two choices largely avoids this.

Round robin or least connections is a sensible place to start.

</details>

<details open>
<summary><b>Plugin on</b></summary>

A load balancer applies a selection algorithm to the servers that it currently considers healthy. It finds those servers with health checks: it probes each server, or it watches real requests for errors and timeouts.

Common algorithms:

| Algorithm | How it selects a server | Good fit |
|---|---|---|
| Round robin | Each server in turn | Similar servers and similar requests |
| Weighted round robin | In turn, but larger servers get more requests | Servers with different capacity |
| Least connections | The server with the fewest active connections | Requests with very different durations |
| Least response time | A server with low latency and few active requests | Performance that changes over time |
| Random with two choices | Picks 2 servers at random, then uses the less busy one | Many load balancers that work independently |
| Hashing | A hash of a key, such as client IP or user ID | The same key must reach the same server, for example for a cache |

Two things can change the choice before the algorithm runs:

- **Routing rules:** A layer 7 (HTTP) load balancer can read the path, host or headers. For example, it can send `/api` requests to one group of servers. A layer 4 (TCP/UDP) load balancer does not read this data, and usually selects a server once for each connection.
- **Sticky sessions:** The load balancer uses a cookie or the client IP to send a client back to the same server.

</details>
