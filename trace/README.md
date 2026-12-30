<p align="center">
  <img src="../assets/packet.svg" alt="A packet with a red nose hops from router to router, its TTL going down, until it meets the clown" width="100%">
</p>

# You are a packet

`ttl=4` You leave a warm laptop in Barcelona. Somewhere out there is a clown who owes you an echo reply.

<details>
<summary>Skip the router, jump out of the window</summary>
<blockquote>

`No route to host`. Brave, though.

</blockquote>
</details>
<details>
<summary>Ask the router for the way</summary>
<blockquote>

`ttl=3` The router takes one off your TTL, as if it were a coat, and does not give it back. It knows two ways.

<details>
<summary>Shout to the whole subnet: who has the clown?</summary>
<blockquote>

Everybody hears you. Two of them say “me”, with different MAC addresses. You are now talking to the wrong one, and he is very friendly.

<sub>[rARP](https://github.com/j4sm1num/rARP) would have told you.</sub>

</blockquote>
</details>
<details>
<summary>Take the default route, like everybody else</summary>
<blockquote>

`ttl=2` Your provider. Nobody introduces himself, only `* * *`. Behind them is the clown’s address, and three doors.

<details>
<summary>Look up his name first, to be polite</summary>
<blockquote>

`SERVFAIL`. It was DNS. It is always DNS.

</blockquote>
</details>
<details>
<summary>Knock on 1313/tcp</summary>
<blockquote>

Filtered. You wait. Nobody says no, nobody says yes. This is where feelings live.

</blockquote>
</details>
<details>
<summary>Try 22/tcp, the side door</summary>
<blockquote>

`ttl=1` Open. The clown looks at your last hop, nods, and sends the reply:

```console
64 bytes from j4sm1num: icmp_seq=1 ttl=13 time=45.0 ms  honk
```

You made it. [Sign the guest book](https://github.com/j4sm1num/j4sm1num/issues/new?title=honk&body=64%20bytes%20from%20me%3A%20), or go home, the way back is on the house.

</blockquote>
</details>

</blockquote>
</details>

</blockquote>
</details>

---

<sub>Every way that ends badly here is one that packets really take. The one who draws them for a living is [rustyroute](https://github.com/j4sm1num/rustyroute). [Back to the web](https://github.com/j4sm1num).</sub>
