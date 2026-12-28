*This activity has been created as part of the 42 curriculum by nfavier.*

# NetPractice

## Description

NetPractice is a system administration exercise about the basics of computer networking. It consists of 10 levels, each showing a small simulated network that does not work. The goal is to fix the IP addresses, subnet masks and routes until every host can reach the ones it is supposed to.

The early levels cover addressing on a single link. The later ones add switches, routers, routing tables and a simulated Internet, and require splitting an address range into subnets that do not overlap.

This repository contains one exported configuration per level.

## Instructions

### Running the training interface

1. Download the archive attached to the activity's page and extract it into any folder.
2. From that folder, run:

   ```sh
   ./run.sh
   ```

   This starts a local web server and opens the interface in the default browser.

3. If the script does not work, start the server manually:

   ```sh
   python3 -m http.server 49242
   ```

   Then open <http://localhost:49242>. Any free port will do.

4. Enter your 42 login to load your personal configuration, or use the evaluation tab to get a random one.

### Solving a level

Edit the unshaded fields, then click **Check again**. The logs at the bottom of the page show each hop a packet takes and where it fails.

### Exporting a configuration

Once a level is solved, click **Get my config** to download its configuration, before moving on to the next level.

### Submission

The 10 exported configuration files, one per level, must be placed at the root of the repository:

```
level1.json  level2.json  level3.json  level4.json  level5.json
level6.json  level7.json  level8.json  level9.json  level10.json
```

They must be exported with the login entered in the interface.

## Resources

### Networking concepts studied

- **TCP/IP addressing**: an IPv4 address is 32 bits, split into a network part and a host part.
- **Subnet masks and CIDR**: the mask sets where that split is. `/26` is `255.255.255.192`, which gives blocks of 64 addresses. The first address of a block is the network and the last is the broadcast, so neither can be assigned to an interface.
- **Subnetting**: dividing a range into smaller networks that do not overlap.
- **Default gateways**: the router a host sends a packet to when the destination is outside its own network.
- **Switches**: connect devices within the same network.
- **Routers and routing tables**: connect different networks. Each route pairs a destination network with a next hop, which must be directly reachable. Replies need a route back too.
- **Route aggregation**: covering several adjacent networks with a single route, such as `/27` for two neighbouring `/28` blocks.
- **Private and reserved ranges**: private addresses are not routed on the Internet, and `127.0.0.0/8` is reserved for loopback.
- **OSI layers**: switches work at layer 2 (data link), while IP addressing and routing belong to layer 3 (network).

### References

- [RFC 791: Internet Protocol](https://www.rfc-editor.org/rfc/rfc791)
- [RFC 950: Internet Standard Subnetting Procedure](https://www.rfc-editor.org/rfc/rfc950)
- [RFC 1918: Address Allocation for Private Internets](https://www.rfc-editor.org/rfc/rfc1918)
- [RFC 4632: Classless Inter-domain Routing (CIDR)](https://www.rfc-editor.org/rfc/rfc4632)
- [Wikipedia: OSI model](https://en.wikipedia.org/wiki/OSI_model)

### Use of AI

Claude was used during this activity as a tutor and reviewer:

- **Concepts**: explaining subnet masks, CIDR notation, block sizes, gateways and routing tables.
- **Levels**: reviewing logs of attempted configurations, pointing out mistakes and understanding what went wrong and why.
- **Documentation**: drafting this README.
