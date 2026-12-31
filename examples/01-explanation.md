# Explanation

## Prompt

~~~~text
How does a load balancer decide where to send a request?
~~~~

## Replies

Select a title to close or open that reply.

<details open>
<summary><b>Plugin off</b></summary>

A load balancer decides in two steps: it works out which servers are eligible, then picks one using a balancing algorithm.

**1. Filtering the pool**
- **Health checks:** it probes each server (TCP connect, HTTP `/health`, etc.) or watches real traffic for errors, and removes the failing ones.
- **Routing rules:** a layer 7 (HTTP) balancer can choose a pool by hostname, path, headers or cookies, so `/api` goes to one group and `/images` to another. A layer 4 balancer sees only IPs and ports.

**2. Picking a server**

| Algorithm | How it picks | Good for |
|---|---|---|
| Round robin | Each server in turn | Similar servers, similar requests |
| Weighted round robin | In turn, but bigger servers get more | Mixed hardware |
| Least connections / outstanding requests | Whichever is least busy | Requests of varying duration |
| Least response time | Favors the fastest recent responders | Latency-sensitive services |
| Power of two choices | Picks two at random, takes the less loaded | Large fleets, or many balancers without shared state |
| Hashing | Hashes a client IP, URL or user ID | Keeping the same key on the same server, e.g. for caches |

**Things that can override the algorithm**
- **Sticky sessions:** a cookie or client IP pins a user to one server, which helps if session state is held in memory but can unbalance load.
- **Consistent hashing:** a form of hashing where adding or removing a server remaps only a small share of keys.
- **Slow start and draining:** new servers ramp up gradually, and servers being removed finish existing requests but get no new ones.

Round robin or least connections is a common default. Least connections usually copes better when some requests take much longer than others.

</details>

<details open>
<summary><b>Plugin on</b></summary>

A load balancer chooses a server in 2 stages: it removes servers that cannot take traffic, then it applies a selection algorithm to the rest.

**1. Health checks**

The load balancer tests each server at regular intervals, for example with an HTTP request to `/health`. If a server fails several checks, the load balancer usually stops sending it new requests. When the server passes again, it returns to the pool.

**2. Selection algorithm**

| Algorithm | How it chooses | Good fit |
|---|---|---|
| Round robin | Each server in turn | Similar servers and similar requests |
| Weighted round robin | In turn, but larger servers get more requests | Servers with different capacity |
| Least connections | The server with the fewest open connections | Requests or connections that differ much in duration |
| Least response time | A server that currently responds quickly | Latency-sensitive services |
| Hashing | A hash of a key, such as the client IP or URL | The same key must reach the same server |
| Power of 2 random choices | Picks 2 servers at random, then takes the less busy one | Large pools or several load balancers |

With simple hashing, a change in the number of servers moves most keys to a different server. **Consistent hashing** moves only a small share of them.

**What the load balancer can see**

- A **Layer 4** load balancer works with IP addresses and ports. It usually chooses a server once for each connection.
- A **Layer 7** load balancer reads the application protocol, such as HTTP. It can route by path, header, or cookie. For example, it can send `/api` requests to one pool and image requests to another.

**Sticky sessions**

Some applications keep user session data in the memory of one server. The load balancer can then use a cookie or the client IP to send that user to the same server. This can cause uneven load, and the user can lose the session if that server fails. A shared session store avoids the need for sticky sessions.

</details>
