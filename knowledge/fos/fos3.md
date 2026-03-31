Nexthop: 10.10.102.86   
Nexthop interface: wan2   
Nexthop global::   
Nexthop local::   
BGP connection: non shared network   
Last Reset: 01:54:42, due to BGP Notification sent   
Notification Error Message: (CeaseUnspecified Error Subcode)   
BGP neighbor is 10.100.201.88, remote AS 64511, local AS 645 BGP version 4, remote router ID 2.2.2.2 BGP state $=$ Established, up for 01:54:07 Last read 00:00:11, hold time is 180, keepalive interval i Configured hold time is 180, keepalive interval is 60 seco Neighbor capabilities: Route refresh: advertised and received (old and new) Address family IPv4 Unicast: advertised and received Address family IPv6 Unicast: advertised and received Received 527 messages, 3 notifications, 0 in queue Sent 543 messages, 8 notifications, 0 in queue Route refresh request: received 0, sent 0 Minimum time between advertisement runs is 30 seconds Update source is toFGTB   
For address family: IPv4 Unicast   
BGP table version 5, neighbor version 4 Index 1, Offset 0, Mask 0x2   
NEXT_HOP is always this router   
Community attribute sent to this neighbor (both) 1 accepted prefixes, 1 prefixes in rib 5 announced prefixes   
For address family: IPv6 Unicast   
BGP table version 1, neighbor version 1 Index 1, Offset 0, Mask 0x2 Community attribute sent to this neighbor (both) O accepted prefixes, O prefixes in rib O announced prefixes Connections established 7; dropped 6 Local host: 10.100.201.86, Local port: 179 Foreign host: 10.100.201.88, Foreign port: 6245   
Nexthop: 10.100.201.86   
Nexthop interface: toFGTB   
Nexthop global::   
Nexthop local::   
BGP connection: non shared network   
Last Reset: 01:54:12, due to BGP Notification received   
Notification Error Message: (CeaseUnspecified Error Subcode) 

```txt
FGT_B # get router info bgp neighbors  
VRF 0 neighbor table:  
BGP neighbor is 10.100.201.86, remote AS 64511, local AS 64511, internal link BGP version 4, remote router ID 1.1.1.1  
BGP state = Established, up for 01:56:04  
Last read 00:00:48, hold time is 180, keepalive interval is 60 seconds  
Configured hold time is 180, keepalive interval is 60 seconds 
```

```txt
Neighbor capabilities:  
    Route refresh: advertised and received (old and new)  
    Address family IPv4 Unicast: advertised and received  
    Address family IPv6 Unicast: advertised and received  
Received 532 messages, 3 notifications, 0 in queue  
Sent 526 messages, 3 notifications, 0 in queue  
Route refresh request: received 0, sent 0  
Minimum time between advertisement runs is 30 seconds  
Update source is toFGTA  
For address family: IPv4 Unicast  
BGP table version 4, neighbor version 3  
Index 1, Offset 0, Mask 0x2  
Community attribute sent to this neighbor (both)  
5 accepted prefixes, 5 prefixes in rib  
1 announced prefixes  
For address family: IPv6 Unicast  
BGP table version 1, neighbor version 1  
Index 1, Offset 0, Mask 0x2  
Community attribute sent to this neighbor (both)  
0 accepted prefixes, 0 prefixes in rib  
0 announced prefixes  
Connections established 7; dropped 6  
Local host: 10.100.201.88, Local port: 6245  
Foreign host: 10.100.201.86, Foreign port: 179  
Nexthop: 10.100.201.88  
Nexthop interface: toFGTA  
Nexthop global: ::  
Nexthop local: ::  
BGP connection: non shared network  
Last Reset: 01:56:09, due to BGP Notification sent  
Notification Error Message: (CeaseUnspecified Error Subcode) 
```

# get router info bgp neighbors <neighbor's IP> can also be used to verify the status of a specific neighbor. 


To verify the networks learned from neighbors or a specific network:


```txt
FGT_A # get router info bgp network  
VRF 0 BGP table version is 5, local router ID is 1.1.1.1  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal, S Stale  
Origin codes: i - IGP, e - EGP, ? - incomplete  
Network Next Hop Metric LocPrf Weight RouteTag Path  
*> 172.16.201.0/24 10.10.102.87 0 0 0 64512 i <-/-1>  
*> 172.16.202.0/24 10.10.102.87 0 0 0 64512 i <-/-1>  
*> 172.16.203.0/24 10.10.102.87 0 0 0 64512 i <-/-1>  
*> 172.16.204.0/24 10.10.102.87 0 0 0 64512 i <-/-1>  
*> 192.168.86.0 0.0.0.0 100 32768 0 i <-/-1>  
*i192.168.88.0 10.100.201.88 0 100 0 0 i <-/-1>  
Total number of prefixes 6  
FGT_A # get router info bgp network 172.16.201.0  
VRF 0 BGP routing table entry for 172.16.201.0/24 
```

```txt
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Advertised to non peer-group peers:  
10.100.201.88  
Original VRF 0  
64512  
10.10.102.87 from 10.10.102.87 (192.168.2.87)  
Origin IGP metric 0, localpref 100, valid, external, best  
Last update: Tue Dec 15 22:52:08 2020 
```

```txt
FGT_A # get router info bgp network 192.168.88.0  
VRF 0 BGP routing table entry for 192.168.88.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local  
10.100.201.88 from 10.100.201.88 (2.2.2.2)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Last update: Tue Dec 15 22:52:39 2020 
```

```txt
FGT_B # get router info bgp network  
VRF 0 BGP table version is 4, local router ID is 2.2.2.2  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal, S Stale  
Origin codes: i - IGP, e - EGP, ? - incomplete  
Network Next Hop Metric LocPrf Weight RouteTag Path  
*>i172.16.201.0/24 10.100.201.86 0 100 0 0 64512 i <- /1>  
*>i172.16.202.0/24 10.100.201.86 0 100 0 0 64512 i <- /1>  
*>i172.16.203.0/24 10.100.201.86 0 100 0 0 64512 i <- /1>  
*>i172.16.204.0/24 10.100.201.86 0 100 0 0 64512 i <- /1>  
*>i192.168.86.0 10.100.201.86 0 100 0 0 i <- /1>  
*> 192.168.88.0 0.0.0.0 100 32768 0 i <- /1>  
Total number of prefixes 6 
```

# To verify the routing tables on FGT_A and FGT_B:

```csv
FGT_A # get router info routing-table all  
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP  
0 - OSPF, IA - OSPF inter area  
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area  
* - candidate default  
Routing table for VRF=0  
S* 0.0.0.0/0 [10/0] via 172.16.151.1, port1, [5/0]  
[10/0] via 192.168.2.1, port2, [10/0]  
C 10.10.101.0/24 is directly connected, wan1  
C 10.10.102.0/24 is directly connected, wan2  
S 10.10.103.0/24 [10/0] via 10.10.101.84, wan1  
C 10.100.201.0/24 is directly connected, toFGTB  
C 10.100.201.86/32 is directly connected, toFGTB  
C 172.16.151.0/24 is directly connected, port1 
```

```csv
B 172.16.201.0/24 [20/0] via 10.10.102.87, wan2, 02:09:50  
B 172.16.202.0/24 [20/0] via 10.10.102.87, wan2, 02:09:50  
B 172.16.203.0/24 [20/0] via 10.10.102.87, wan2, 02:09:50  
B 172.16.204.0/24 [20/0] via 10.10.102.87, wan2, 02:09:50  
C 192.168.2.0/24 is directly connected, port2  
C 192.168.86.0/24 is directly connected, vlan86  
B 192.168.88.0/24 [200/0] via 10.100.201.88, toFGTB, 02:09:19 
```

```csv
FGT_B # get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP 0 - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF=0   
S\* 0.0.0.0/0 [10/0] via 10.10.103.84, port1   
C 10.10.103.0/24 is directly connected, port1   
C 10.100.201.0/24 is directly connected, toFGTA   
C 10.100.201.88/32 is directly connected, toFGTA   
B 172.16.201.0/24 [200/0] via 10.100.201.86,toFGTA, 02:11:36   
B 172.16.202.0/24 [200/0] via 10.100.201.86,toFGTA, 02:11:36   
B 172.16.203.0/24 [200/0] via 10.100.201.86,toFGTA, 02:11:36   
B 172.16.204.0/24 [200/0] via 10.100.201.86,toFGTA, 02:11:36   
B 192.168.86.0/24 [200/0] via 10.100.201.86,toFGTA, 02:11:36   
C 192.168.88.0/24 is directly connected,vlan88 
```

# Route filtering with a distribution list

During BGP operations, routes can be propagated between BGP peers and redistributed from other routing protocols. In some situations, advertising routes from one peer to another might need to be prevented. 

The Basic BGP example on page 595 explains using a route map to filter routes that are learned from iBGP to prevent them from propagating to an eBGP peer. In this example, a distribution list is used to prevent certain routes from one peer from being advertised to another peer. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/d333d1ad088e1c3e5c1cf93327193f82f39bad1fe71061b75a66cf851c238b7c.jpg)


l A company has its own web and email servers in an OSPF area, and needs to advertise routes to these resources to external peers. Users, routers, and other server all reside in the OSPF area. 

l The FortiGate acts as the BGP border router, redistributing routes from the company's network to its BGP peers. It is connected to the OSPF area using its DMZ interface. 

l Two ISP managed BGP peers in an AS (Peer 1 and Peer 2) are used to access the internet, and routes must not to be advertised from Peer 1 to Peer 2. The manufacturers of these routers, and information about other devices on the external BGP AS, are not known. 

l Routes to the BGP peers are redistributed so that external locations can access the web and email servers in the OSPF area. The FortiGate device's external interfaces and the BGP peers are in different ASs, and form eBGP peers. 

l Other networking devices must be configured for BGP. The peer routers must be updated with the FortiGate device's BGP information, including IP addresses, AS number, and any specific capabilities that are used, such as IPv6, graceful restart, BFD, and so on. 

l It is assumed that security policies have been configured to allow traffic between the networks and NAT is not used. To tighten security, only the required services should be allowed inbound to the various servers. 

l In a real life scenario, public IP addresses would be used in place of private IP addresses. 

# Configuring BGP

In this example, Peer 1 routes are blocked from being advertised to Peer 2 using an access list. All incoming routes from Peer 1 are blocked when updates are sent to Peer 2. 

Routes learned from OSPF are redistributed into BGP. EBGP multi path is enabled to load-balance traffic between the peers using ECMP. See Equal cost multi-path on page 542 for more information. 

# To configure BGP in the GUI:

1. Configure an access list to block Peer 1 routes: 

a. Go to Network $>$ Routing Objects and click Create New $>$ Access List. 

b. Set Name to block_peer1. 

c. In the Rules table, click Create New. 

d. Set Action to Deny. 

e. Enable Exact Match and specify the prefix 172.21.111.0 255.255.255.0. 

f. Click OK. 

g. Click OK. 

2. Configure BGP: 

a. Go to Network > BGP. 

b. Set Local AS to 65001 

c. Set Router ID to 10.11.201.110. 

d. In the Neighbors table, click Create New and set the following: 

<table><tr><td>IP</td><td>172.21.111.5</td></tr><tr><td>Remote AS</td><td>65001</td></tr></table>

e. Click OK. 

f. In the Neighbors table, click Create New again and set the following: 

IP 172.22.222.5 

Remote AS 65001 

Distribute list out Enable, and select the block_peer1 access list. 

g. Click OK. 

h. Under IPv4 Redistribute, enable OSPF and select ALL. 

i. Expand Best Path Selection and enable EBGP multi path. 

j. Click Apply. 

# To configure BGP in the CLI:

1. Configure an access list to block Peer 1 routes: 

```txt
config router access-list edit "blockpeer1" config rule edit 1 set action deny set prefix 172.21.111.0 255.255.255.0 set exact-match enable next end next end 
```

2. Configure BGP: 

```tcl
config router bgp  
set as 65001  
set router-id 10.11.201.110  
set ebgp-multipath enable  
config neighbor  
edit "172.21.111.5"  
    set remote-as 65001  
next  
edit "172.22.222.5"  
    set distribute-list-out "block_peer1"  
    set remote-as 65001  
next  
end  
config redistribute "ospf"  
set status enable  
end 
```

# Configuring OSPF

In this example, all of the traffic is within the one OSPF area, and there are other OSPF routers in the network. When adjacencies are formed, other routers receive the routes advertised from the FortiGate that are redistributed from BGP. 

# To configure OSPF in the GUI:

1. Go to Network > OSPF. 

2. Set Router ID to 10.11.201.110. 

3. In the Areas table, click Create New and set the following: 

<table><tr><td>Area ID</td><td>0.0.0.0</td></tr><tr><td>Type</td><td>Regular</td></tr><tr><td>Authentication</td><td>None</td></tr></table>

4. Click OK. 

5. In the Networks table, click Create New and set the following: 

<table><tr><td>Area</td><td>0.0.0.0</td></tr><tr><td>IP/Netmask</td><td>10.11.201.0 255.255.255.0</td></tr></table>

6. Click OK. 

7. In the Interfaces table, click Create New and set the following: 

<table><tr><td>Name</td><td>OSPF_dmz_network</td></tr><tr><td>Interface</td><td>dmz</td></tr></table>

8. Click OK. 

9. Enable Redistribute BGP and set Metric value to 1. 

10. Click Apply. 

# To configure OSPF in the CLI:

```tcl
config router ospf  
set router-id 10.11.201.110  
config area  
edit 0.0.0.0  
next  
end  
config ospf-interface  
edit "OSPF_dMZ_network"  
set interface "dmz"  
next  
end  
config network  
edit 1  
set prefix 10.11.201.0 255.255.255.0  
next  
end  
config redistribute "bgp"  
set status enable  
set metric 1  
end 
```

# Testing the configuration

To test this configuration, run the standard connectivity checks, and also make sure that routes are being passed between protocols as expected. Use the following checklist to help verify that the FortiGate is configured successfully: 

1. Check that the FortiGate has established peering with BGP Peer 1 and Peer 2: 

# get router info bgp summary 

# get router info bgp neighbors 

2. Check that the FortiGate has formed adjacency with OSPF neighbors: 

# get router info ospf status 

# get router info ospf neighbors 

3. Check the routing table on the FortiGate to make sure that routes from both OSPF and BGP are included: 

# get router info routing-table all 

4. Check devices in the OSPF network for internet connectivity and to confirm that routes redistributed from BGP are in their routing tables. 

5. Check the routing table on Peer 2 to confirm that no routes from Peer 1 are included. 

6. Check that the routes from the internal OSPF network are redistributed to Peer 1 and Peer 2. 

7. Verify connectivity to the HTTP and email servers. 

# Next hop recursive resolution using other BGP routes

By default, BGP routes are not considered when a BGP next hop requires recursive resolution. They are considered when recursive-next-hop is enabled. Recursive resolution will resolve to one level. 

# To consider BGP routes for recursive resolution of next hops:

```txt
config router bgp set recursive next-hop enable end 
```

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/22903d8edf91438ee92db9ea4d1cb6dc29e99c06ab47dd2b5ec78e2b16454d5b.jpg)


# To see the change in the routing table when the option is enabled:

1. Check the BGP routing table: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 10.100.1.4/30 [200/0] via 10.100.1.14 (recursive is directly connected, R560),   
00:02:06 

2. Enable BGP routes for recursive resolution of next hops: 

```txt
config router bgp set recursive next-hop enable end 
```

3. Check the BGP routing table again: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 10.100.1.4/30 [200/0] via 10.100.1.14 (recursive is directly connected, R560),   
00:02:15   
B 172.16.203.0/24 [200/0] via 10.100.1.6 (recursive via 10.100.1.14, R560), 00:00:06 

The second BGP route's next hop is now recursively resolved by another BGP route. 

# Next hop recursive resolution using ECMP routes

When there are multiple ECMP routes to a BGP next hop, all of them are considered for the next hop recursive resolution. This ensures that the outgoing traffic can be load balanced. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/a098caf860d996fabdbcaeba4e854955669fb0e03931cf8d0761e73a1d830967.jpg)


To support multipath, either EGBP or IGBP multipath must be enabled: 

```txt
config router bgp set ebgp-multipath enable set ibgp-multipath enable end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/f2a784637a8308abd30bac5d4cda2fdaaa0d6888b11283753bf9c129a6fa6ee2.jpg)


In this example, there are two static routes. The FortiGate has learned two BGP routes from Router 1 that have the same next hop at 10.100.100.1. The next hop is resolved by the two static routes. 

# To verify that the routes are added to the BGP routing table:

1. Check the two static routes: 

get router info routing-table static   
Routing table for VRF $\coloneqq 0$ S 10.100.100.0/24 [10/0] via 172.16.200.55, port9 [10/0] via 172.16.203.2, agg1 

2. Confirm that both routes are in the BGP routing table: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 10.100.10.0/24 [20/200] via 10.100.100.1 (recursive via 172.16.200.55, port9),   
00:00:07 (recursive via 172.16.203.2, agg1), 00:00:07   
B 10.100.11.0/24 [20/200] via 10.100.100.1 (recursive via 172.16.200.55, port9),   
00:00:07 (recursive via 172.16.203.2, agg1), 00:00:07 

# Next hop recursive resolution using IPv6 prefix with on-link flag from route aggregation NEW

When a FortiGate is acting as an IPv4 BGP neighbor and using stateful DHCPv6, it learns BGP routes with the IPv6 next hop belonging to an on-link prefix that is advertised through route aggregation (RA). 

By default, the administrative distance for routes learned from the kernel is 255, and the routes do not interfere with the current route selection. To make the RA route usable by BGP, the distance must be set to less than 255 using the new kernel-route-distance command. 

```txt
config router setting set kernel-route-distance <0-255> end 
```

If there are other user space routes with the same prefix, the best route is selected based on the distance. 

# To check the effect of changing the administrative distance:

1. Configure FGT_A: 

```txt
config system interface  
edit "agg1"  
set vdom "root"  
set ip 172.16.203.1 255.255.255.0  
set allowaccess ping https http  
set type aggregate  
set member "port4"  
set alias "To_FGT_B_agg1"  
set lldp-transmission enable  
set snmp-index 40  
config ipv6 
```

```txt
setip6-mode dhcp setip6-allowaccessping end next   
end 
```


2. Configure FGT_B (RA):


```tcl
config system interface
edit "agg2"
set vdom "root"
set ip 172.16.203.2 255.255.255.0
set allowaccess ping https http
set bfd disable
set type aggregate
set member "port4"
set alias "To_FGT_A_agg1"
set lldp-transmission enable
set snmp-index 28
config ipv6
set ip6-address 2001:4::133/64
set ip6-allowaccess ping
set ip6-send-adv enable
set ip6-manage-flag enable
set ip6-other-flag enable
set ip6-max-interval 10
set ip6-min-interval 5
config ip6-prefix-list
edit 2001:4:::/64
next
end
end
next 
```

```tcl
config system dhcp6 server  
edit 1  
set subnet 2001:4::/64  
set interface "agg2"  
config ip-range  
edit 1  
set start-ip 2001:4::11  
set end-ip 2001:4::20  
next  
end  
next 
```

3. By default, the learned kernel route has a distance of 255 and does not interfere with the current route selection: 

```txt
FGT_A(root)# get router info6 routing-table database  
IPv6 Routing Table  
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF, IA - OSPF inter area  
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, B - BGP, V - BGP VPNv6  
> - selected route, * - FIB route, p - stale info  
Timers: Uptime  
Routing table for VRF=0  
K * :/0 via fe80::96f3:92ff:fe15:f7b, agg1, 00:00:20  
C * :/1/128 via :, root, 00:03:33  
O 2000::1:1:1:1/128 [110/0] via :, loopback1 inactive, 00:03:32, [1024/0]  
C * :/2000::1:1:1:1/128 via :, loopback1, 00:03:33  
O * :/2000::2:2:2:2/128 [110/100] via fe80::96f3:92ff:fe15:f7b, agg1, 00:02:16, [1024/0]  
O * :/2000::3:3:3:3/128 [110/100] via fe80::6d5:90ff:fedb:e538, port1, 00:02:35, [1024/0]  
O IA * :/2000::4:4:4:4/128 [110/1100] via fe80::96f3:92ff:fe15:f7b, agg1, 00:02:16, [1024/0]  
C * :/2000::10:100:1::/126 via :, R150, 00:03:33  
O 2000::10:100:1::/4/126 [110/10000] via :, R160, 00:03:32, [1024/0]  
C * :/2000::10:100:1::/4/126 via :, R160, 00:03:33  
R * :/2000::10:101:1::/64 [120/2] via fe80::3cd3:7cff:fed5:39, R150, 00:03:31, [1024/0]  
S * :/2000::10:101:2::/64 [10/0] via :, Null, 00:03:33, [1024/0]  
S * :/2000::10:101:3::/64 [10/0] via :, Null, 00:03:33, [1024/0]  
S * :/2000::10:102:1::/64 [10/0] via :, Null, 00:03:33, [1024/0]  
S * :/2000::10:103:1::/64 [10/0] via :, Null, 00:03:33, [1024/0]  
S * :/2000::10:104:1::/64 [10/0] via :, Null, 00:03:33, [1024/0]  
O * :/2000::172:16::/48 [110/0] via :, Null, 00:03:31, [1024/0]  
O 2000::172:16:20.::/64 [110/1OO] via :, port1, 0o:O3:32, [1O24/O]  
C * :/2OoO::I72:I6:2OoO::I64 [I6I/I6I/I64 via :, portI, 9D:D33  
O E2 * :/2OoO::I72:I6I.I64 [I6I/I6I/I64 via fe8O::96f3:92ff:feI5:f7b, aggI, 9D:D33, [IOTU/D]  
O E2 2OoO::I72:I6I.I64 [I6I/I6I/I64 via fe8O::96f3:92ff:feI5:f7b, aggI, 9D:D33, [IOTU/D]  
S * :/2OoO::I72:I6I.I64 [I6I/I6I/I64 via 2OoO::I72:I6I.I64; portI, 9D:D33, [IOTU/D]  
> [IOTU/D] via 2OoO::I72:I6I.I64; portI, 9D:D33, [IOTU/D]  
> [IOTU/D] via 2OoO::I72:I6I.I64; portI, 9D:D33, [IOTU/D]  
C * :/2OoO::I72:I6I.I64 via :, vlanIOoO::I72:I6I.I64; portIOoO::I72:I6I.I64; vlanIOoO::I72:I6I.I64; VLANIOoO::I72:I6I.I64; VLANIOoO::I72:I6I.I64; VLANIOoO::I72:I6I.I64; VLANIOoO::I72:I6I.I64; VLANIOoO::I72:I6I.I64; VLANIOoO::I72:I6I.I64; VLANIOoO::I72:I6l.I64; VLANIOoO::I72:I6l.I64; VLANIOoO::I72:I6l.I64; VLANIOoO::I72:I6l.I64; VLANIOoO::I72:I6l.I64; VLANIOoO::I72:I6l.I64; VLANIOoO::I72:I6l.I64; VLANIOoO::II7. I/O :: / (5/8) via to_FG_B_root tunnel :: / 172. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D. I.D.. (5/8) via to_FG_B_root tunnel :: / 9D:D.. (5/8) via .. to_FG_B_root, 9D:D.. (5/8) via .. to_FG_B_root, 9D:D.. (5/8) via .. to_FG_B_root, 9D:D.. (5/8) via .. to_FG_B_root, 9D:D.. (5/8) via .. to_FG_B_root, 9D:D.. (5/8) via .. to_FG_B_root, 9D:D.. (5/8). 
```

FGT_A (root)# get router info6 routing-table kernel No route available 

4. Change the distance to 254: 

```txt
FGT_A(root)# config router setting set kernel-route-distance 254 end 
```

5. Now there is a kernel route: 

```txt
FGT_A(root)# get router info6 routing-table kernel  
Routing table for VRF=0  
K* ::/0 [254/1024] via fe80::96f3:92ff:fe15:f7b, agg1, 00:01:04 
```

# BGP conditional advertisement

BGP conditional advertisement allows the router to advertise a route only when certain conditions are met. Multiple conditions can be used together, with conditional route map entries treated as an AND operator, and IPv6 is supported. 

# Multiple conditions example

In this example, the FortiGate only advertises routes to its neighbor 2.2.2.2 if it learns multiple BGP routes defined in its conditional route map entry. All conditionals must be met. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/89292b3178cb69bb4aa40a64458ade90c480fcc062a333d971e41d928d2b8597.jpg)


# To configure multiple conditions in BGP conditional advertisements:

1. Configure the IPv4 prefix list: 

```tcl
config router prefix-list  
edit "281"  
config rule  
edit 1  
set prefix 172.28.1.0 255.255.255.0  
unset ge  
unset le  
next  
end  
next  
edit "282"  
config rule  
edit 1  
set prefix 172.28.2.0 255.255.255.0  
unset ge  
unset le  
next 
```

```txt
end   
next   
edit "222" config rule edit 1 set prefix 172.22.2.0 255.255.255.0 unset ge unset le next   
end   
next   
end 
```

2. Configure the IPv4 route maps: 

```txt
config router route-map  
edit "2814"  
config rule  
edit 1  
set match-ip-address "281"  
next  
end  
next  
edit "2224"  
config rule  
edit 1  
set match-ip-address "222"  
next  
end  
next  
edit "2824"  
config rule  
edit 1  
set match-ip-address "282"  
next  
end  
next  
end 
```

3. Configure the IPv6 prefix list: 

```tcl
config router prefix-list6  
edit "adv-2226"  
config rule  
edit 1  
set prefix6 2003:172:22:1::/64  
unset ge  
unset le  
next  
end  
next  
edit "list6-1" 
```

```txt
config rule  
edit 1  
set prefix6 2003:172:28:1::/64  
unset ge  
unset le  
next  
end  
next  
edit "list6-2"  
config rule  
edit 1  
set prefix6 2003:172:28:2::/64  
unset ge  
unset le  
next  
end  
next  
end 
```

4. Configure the IPv6 route maps: 

```txt
config router route-map  
edit "map-2226"  
config rule  
edit 1  
set match-ip6-address "adv-2226"  
next  
end  
next  
edit "map-2816"  
config rule  
edit 1  
set match-ip6-address "list6-1"  
next  
end  
next  
edit "map-2826"  
config rule  
edit 1  
set match-ip6-address "list6-2"  
next  
end  
next  
end 
```

5. Configure the BGP settings: 

```txt
config router bgp  
config neighbor  
edit "2.2.2.2"  
config conditional-advertise  
edit "2224" 
```

```txt
set condition-routemap "2814" "2824" set condition-type non-exist next end next edit "2003::2:2:2:2" config conditional-advertise6 edit "map-2226" set condition-routemap "map-2816" "map-2826" next end set route-reflector-client6 enable next end end 
```

# To verify the IPv4 conditional advertisements:

```txt
get router info bgp neighbors 2.2.2.2   
Conditional advertise-map: Adv-map 2224root 2814root, cond-state 0-1 2824root, cond-state 0-1 
```

In this output, the condition is that the routes in route maps 2814 and 2824 do not exist. However, routes for 2814 and 2224 exist, so the conditions are not met. 

# To verify the IPv6 conditional advertisements:

```txt
get router info6 bgp neighbors 2003::2:2:2:2 Conditional advertise-map: Adv-map map-2226root map-2816root, cond-state 1-1 map-2826root, cond-state 1-0 
```

In this output, the condition is that the routes in route maps map-2816 and map-2826 exist. However, routes for map-2816 exist, but map-2826 does not, so the conditions are not met. 

# To view the conditional route maps:

```txt
diagnose ip router command show-vrf root show running router bgp   
...   
neighbor 2.2.2.2 advertise-map 2224root exist-map 2814root   
neighbor 2.2.2.2 advertise-map 2224root exist-map 2824root   
... ...   
!   
address-family ipv6   
neighbor 2003::2:2:2:2 advertise-map map-2226root non-exist-map map-2816root 
```

```txt
neighbor 2003::2:2:2:2 advertise-map map-2226root non-exist-map map-2826root! 
```

# IPv6 example 1

In this example, the FortiGate advertises its local network to the secondary router when the primary router is down. The FortiGate detects the primary router is down in the absence of a learned route. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/8ccb319ddfb166a63453d89d6c015364f8e435c804ec5d87cc12a483b10b8e39.jpg)


l When the FortiGate learns route 2003:172:28:1::/64 from the primary router, it does not advertise its local route (2003:172:22:1::/64) to the secondary router. 

l When the FortiGate does not learn route 2003:17:28:1::/64 from the primary router, advertises its local route (2003:172:22:1::/64) to the secondary router. 

l The BGP conditional advertisement condition is set to be true if the condition route map (2003:172:28:1::/64) is not matched (non-exist). 

# To configure BGP conditional advertisement with IPv6:

1. Configure the IPv6 prefix lists: 

```txt
config router prefix-list6  
edit "adv-222"  
config rule  
edit 1  
set prefix6 2003:172:22:1::/64  
unset ge  
unset le  
next  
end  
next  
edit "lrn-281"  
config rule  
edit 1  
set prefix6 2003:172:28:1::/64  
unset ge  
unset le  
next  
end  
next  
end 
```

2. Configure the route maps: 

```txt
config router route-map  
edit "map-221"  
config rule  
edit 1  
set match-ip6-address "adv-222"  
next  
end  
next  
edit "map-281"  
config rule  
edit 1  
set match-ip6-address "lrn-281"  
next  
end  
next 
```

3. Configure BGP: 

```tcl
config router bgp  
set as 65412  
set router-id 1.1.1.1  
set ibgp-multipath enable  
set network-import-check disable  
set graceful_restart enable  
config neighbor  
edit "2003::2:2:2:2"  
    set soft-reconfiguration6 enable  
    set remote-as 65412  
    set update-source "loopback1"  
    config conditional-advertise6  
        edit "map-221"  
        set condition-routemap "map-281"  
        set condition-type non-exist  
        next  
    end  
next  
edit "2003::3:3:3:3"  
    set soft-reconfiguration6 enable  
    set remote-as 65412  
    set update-source "loopback1"  
    next  
end 
```

In this configuration, if route map map-281 does not exist, then the FortiGate advertises route map map-221 to neighbor 2003::2:2:2:2. 

4. Verify the routing table: 

```txt
get router info6 routing-table bgp B 2003:172:28:1::/64 [200/0] via 2003::3:3:3:3 (recursive via \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* 
```

```txt
port9), 01:23:45  
B 2003:172:28:2::/64 [200/0] via 2003::3:3:3:3 (recursive via ***::***:***:****, port9), 23:09:22 
```

When the FortiGate learns 2003:172:28:1::/64, it will not advertise its local route 2003:172:22:1::/64 to neighbor 2003::2:2:2:2. If the FortiGate has not learned 2003:172:28:1::/64, it will advertise its local route 2003:172:22:1::/64 to neighbor 2003::2:2:2:2. 

# IPv6 example 2

With the same IPv6 prefix lists and route maps, when the FortiGate does learn 2003:172:28:1::/64, it advertises local route 2003:172:22:1::/64 to the secondary router. The BGP conditional advertisement condition is set to be true if the condition route map is matched (exist). 

# To configure BGP conditional advertisement with IPv6:

1. Configure BGP: 

```txt
config router bgp  
config neighbor  
edit "2003::2:2:2:2"  
config conditional-advertise6  
edit "map-221"  
set condition-routemap "map-281"  
set condition-type exist  
next  
end  
next  
end 
```

2. Verify the routing table: 

```txt
get router info6 routing-table bgp  
B 2003:172:28:1::/64 [200/0] via 2003::3:3:3:3 (recursive via ****:****:****:****, port9), 01:23:45  
B 2003:172:28:2::/64 [200/0] via 2003::3:3:3:3 (recursive via ****:****:****:****, port9), 23:09:22 
```

When the FortiGate learns 2003:172:28:1::/64, it will advertise its local route 2003:172:22:1::/64 to neighbor 2003::2:2:2:2. If the FortiGate has not learned route 2003:172:28:1::/64, it will not advertise its local route 2003:172:22:1::/64 to neighbor 2003::2:2:2:2. 

# BGP conditional advertisements for IPv6 prefix when IPv4 prefix conditions are met and vice-versa

The FortiGate supports conditional advertisement of IPv4 and IPv6 route maps with edit <advertiseroutemap> under config conditional-advertise, and supports configuring IPv4 and IPv6 route maps as conditions with the condition-routemap setting. 

The FortiGate can cross-check conditions involving IPv4 and IPv6 route maps and perform conditional advertisements accordingly when those conditions are met. The global option, cross-family-conditionaladv in the BGP configuration settings allows this cross-checking to occur. 

```typescript
config router bgp set cross-family-conditional-adv {enable | disable} config conditional-advertise edit <advertise-routemap> set advertise-routemap <string> set condition-routemap <name1>, <name2>, ... set condition-type {exist | non-exist} next end end 
```

By default, the cross-family-conditional-adv setting is disabled. When disabled, the FortiGate will only check conditional route maps against the routing information base (RIB) of the IP address family (IPv4 or IPv6) that corresponds to the IP address family of the route map to be advertised conditionally. 

For example, for an IPv6 conditional advertisement, if IPv4 conditional route maps have been configured, then the FortiGate will not meet any of these conditions because IPv4 routes will not exist in the IPv6 RIB. The same behavior applies for an IPv4 conditional advertisement, namely, that the FortiGate will not meet any configured IPv6 conditions since these routes will not exist in the IPv4 RIB. If routes do not match a conditional route map, then the condition is considered non-existent. 

IPv4 and IPv6 BGP conditional advertisements using advertising and conditional route maps of the same IP address family are already supported in previous versions of FortiOS. 

# NAT64 example

In this example, the FortiGate uses NAT64 where the LAN via Router1 uses IPv6 and where Router2 is the internet gateway using IPv4. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/98729c3068d75b5da1909fb276cb456d17e2b4ae1a3f4a88d2cad7118df5c198.jpg)


This example assumes a pure NAT64 design with the following expectations: 

l IPv4 IP pools would be announced to Internet gateway when IPv6 client subnets learned from IPv6 route. 

l IPv6 virtual IP addresses (VIPs) (default = 64:ff9b::/96) would be announced to Router 1 when IPv4 default route learned from Internet gateway. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/58299fc77ce640554f721c68ea7bd7a63296ba26d2329c0563c862b70f6baa7b.jpg)


The administrator of the FortiGate has the following requirements, which are implemented using IPv4 and IPv6 conditional advertisements: 

l The FortiGate needs to announce IPv4 pools for NAT translation towards the internet gateway only if the IPv6 prefix exists in the routing table. 

l The FortiGate needs to advertise the IPv6 address towards the LAN only if the IPv4 default route exists on the FortiGate. 

The below diagram details the flow of routing advertisements: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/b25b111f350c19eb39b87285d6330e81256dbf3359a4619f582f89e8c5b20859.jpg)


The prefixes defined in IPv4 route map 2814 and IPv6 route map map-281 both exist, so the FortiGate advertises the route map prefix in route-map 2224 (172.22.2.0/255.255.255.0) to its BGP neighbor 2.2.2.2. 

For IPv6 neighbor 2003::2:2:2:2, the prefixes defined in IPv4 route map 2874 and IPv6 route map map-38 both do not exist, and the condition-type is set to non-exist, so the FortiGate advertises the route map prefix in route map map-222 (2003:172:22:1::/64) to its BGP neighbor 2003::2:2:2:2. 

When the global cross-family-conditional-adv enabled, this is the only time the FortiGate will crosscheck the address family; otherwise, it only checks the corresponding conditional map and treats the crossfamily addresses as non-existent. 

# To configure the conditional advertisement to BGP neighbor 2.2.2.2 and its conditional route maps:

1. Configure the IPv4 prefix lists: 

```txt
config router prefix-list  
edit "281"  
config rule  
edit 1  
set prefix 172.28.1.0 255.255.255.0  
unset ge  
unset le  
next  
end  
next  
edit "222"  
config rule  
edit 1  
set prefix 172.22.2.0 255.255.255.0  
unset ge  
unset le  
next  
end  
next  
end 
```

2. Configure the IPv6 prefix list: 

```tcl
config router prefix-list6  
edit "list6-1"  
config rule  
edit 1  
set prefix6 2003:172:28:1::/64  
unset ge  
unset le  
next  
end  
next 
```

3. Configure the route maps: 

```txt
config router route-map edit "2814" config rule edit 1 
```

```txt
set match-ip-address "281"  
next  
end  
next  
edit "map-281"  
config rule  
edit 1  
set match-ip6-address "list6-1"  
next  
end  
next  
edit "2224"  
config rule  
edit 1  
set match-ip-address "222"  
next  
end  
next  
end 
```

To configure the conditional advertisement to BGP neighbor 2003::2.2.2.2 and its conditional route maps: 

1. Configure the IPv4 prefix list: 

```txt
config router prefix-list edit "287" config rule edit 1 set prefix 172.28.7.0 255.255.255.0 unset ge unset le next end next end 
```

2. Configure the IPv6 prefix lists: 

```txt
config router prefix-list6  
edit "list6-38"  
config rule  
edit 1  
set prefix6 2003:172:38:1::/64  
unset ge  
unset le  
next  
end  
next  
edit "adv-222"  
config rule  
edit 1 
```

```txt
set prefix6 2003:172:22:1::/64  
unset ge  
unset le  
next  
end  
next  
end 
```

3. Configure the route maps: 

```txt
config router route-map  
edit "2874"  
config rule  
edit 1  
set match-ip-address "287"  
next  
end  
next  
edit "map-38"  
config rule  
edit 1  
set match-ip6-address "list6-38"  
next  
end  
next  
edit "map-222"  
config rule  
edit 1  
set match-ip6-address "adv-222"  
next  
end  
next  
end 
```

To configure the BGP settings with address family cross-checking: 

```tcl
config router bgp  
set as 65412  
set router-id 1.1.1.1  
set ibgp-multipath enable  
set network-import-check disable  
set cluster-id 1.1.1.1  
set graceful_restart enable  
set cross-family-conditional-adv enable  
config neighbor  
edit "3.3.3.3"  
set activate6 disable  
set capability-graceful-restart enable  
set soft-reconfiguration enable  
set prefix-list-out "local-out"  
set remote-as 65412  
set route-map-out "as-prepend" 
```

```tcl
set keep-alive-timer 30   
set holdtime-timer 90   
set update-source "loopback1"   
set route-reflector-client enable   
next edit "2.2.2.2" set advertisement-interval 5 set activate6 disable set capability-graceful_restart enable set soft-reconfiguration enable set remote-as 65412 set keep-alive-timer 34 set holdtime-timer 90 set update-source "loopback1" config conditional-advertise edit "2224" set condition-routemap "2814" "map-281" next end set route-reflector-client enable   
next edit "2003::2:2:2:2" set advertisement-interval 5 set activate disable set capability-graceful_restart6 enable set soft-reconfiguration enable set soft-reconfiguration6 enable set remote-as 65412 set keep-alive-timer 30 set holdtime-timer 90 set update-source "loopback1" config conditional-advertise6 edit "map-222" set condition-routemap "map-38" "2874" set condition-type non-exist next end set route-reflector-client6 enable   
next edit "2003::3:3:3:3" set advertisement-interval 5 set activate disable set capability-graceful_restart6 enable set soft-reconfiguration6 enable set remote-as 65412 set route-map-in6 "community-del777" set keep-alive-timer 30 set holdtime-timer 90 set update-source "loopback1"   
next   
end config network 
```

```batch
edit 1 set prefix 172.27.1.0 255.255.255.0 next edit 2 set prefix 172.27.2.0 255.255.255.0 next edit 3 set prefix 172.22.2.0 255.255.255.0 next end config network6 edit 1 set prefix6 2003:172:22:1::/64 next end end 
```


To verify the BGP status and the BGP routing table for IPv4:


```csv
# get router info bgp summary  
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412  
BGP table version is 2  
6 BGP AS-PATH entries  
2 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
2.2.2.2 4 65412 100 148 2 0 0 00:42:22 3  
3.3.3.3 4 65412 99 99 2 0 0 00:42:05 6  
6.6.6.6 4 20 0 0 0 0 never Idle (Admin)  
10.100.1.1 4 20 100 107 2 0 0 00:43:43 2  
10.100.1.5 4 20 53 57 2 0 0 00:43:42 0  
Total number of neighbors 5  
Condition route map:  
2814, state 1, use 3  
map-281, state 1, use 3 
```


To verify the BGP status and the BGP routing table for IPv6:


```txt
get router info6 bgp summary VRF 0 BGP router identifier 1.1.1.1, local AS number 65412 BGP table version is 3 6 BGP AS-PATH entries 2 BGP community entries Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd 6.6.6.6 4 20 0 0 0 0 never Idle (Admin) 10.100.1.1 4 20 100 108 3 0 0 00:43:51 0 10.100.1.5 4 20 53 57 3 0 0 00:43:50 0 2003::2:2:2:2 4 65412 98 118 3 0 0 00:42:25 1 
```

```txt
2003::3:3:3:3 4 65412 102 100 2 0 0 00:42:20 3   
Total number of neighbors 5   
Condition route map: map-38, state 0, use 3 2874, state 0, use 3 
```


To verify the BGP routing table for IPv4 and confirm the conditional advertisement occurred:


```txt
get router info routing-table bgp   
Routing table for VRF=0   
B 172.22.2.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:00:03, [1/0]   
B 172.27.1.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]   
B 172.27.2.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]   
B 172.27.5.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]   
B 172.27.6.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]   
B 172.27.7.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]   
B 172.27.8.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]   
B 172.29.1.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0]   
B 172.29.2.0/24 [200/0] via 1.1.1.1 (recursive via 172.16.203.1, agg2), 00:37:30, [1/0] 
```


To verify the BGP routing table for IPv6 and confirm the conditional advertisement occurred:


get router info6 routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 2003:172:22:1::/64 [200/0] via 2003::1:1:1:1 (recursive via 2003:172:16:203::1, agg2),   
00:00:01,[1024/0]   
B 2003:172:28:1::/64 [200/0] via 2003::3:3:3:3 (recursive via fe80::a5b:eff:feeb:ca45,   
port1),00:37:59,[1024/0]   
B 2003:172:28:2::/64 [200/0] via 2003::3:3:3:3 (recursive via fe80::a5b:eff:feeb:ca45,   
port1),00:37:59,[1024/0] 

# Behavior when address family cross-checking is disabled

Using a similar BGP configuration with cross-family-conditional-adv disabled, note the following behavior based on the condition type. 


When the condition type is set to exist:


```txt
config router bgp  
set cross-family-conditional-adv disable  
config neighbor  
edit "2.2.2.2"  
config conditional-advertise  
edit "222v4"  
set condition-routemap "4-281" "6-281"  
set condition-type exist  
next  
end 
```

```txt
next end end 
```

The FortiGate will only check the IPv4 RIB table to see if there is a matching IP address for each route map. Any IPv6 address under the route map will not get checked in the corresponding IPv6 RIB table, and the condition result will be non-existent. The 222v4 route map will not advertise to its neighbor because the result is non-existent, while the condition type is existent. 

# When the condition type is set to non-exist:

```txt
config router bgp  
set cross-family-conditional-adv disable  
config neighbor  
edit "2003::2:2:2:2"  
config conditional-advertise6  
edit "v6-222"  
set condition-routemap "v6-238" "v4-287"  
set condition-type non-exist  
next  
end  
next  
end 
```

If the v6-238 IPv6 prefix does not exist in the IPv6 RIB table, then the FortiGate will only check v4-287 in the IPv6 RIB table. The FortiGate will not find it because it is an IPv4 address. Since the condition type is also non-exist, route v6-222 will be advertised to its neighbor. 

# BGP error handling per RFC 7606

The FortiGate uses one of the three approaches to handle malformed attributes in BGP UPDATE messages, in order of decreasing severity: 

1. Notification and Session reset 

2. Treat-as-withdraw 

3. Attribute discard 

When a BGP UPDATE message contains multiple malformed attributes, the most severe approach that is triggered by one of the attributes is followed. See RFC 7606 for more information. 

The following table lists the BGP attributes, and how FortiGate handles a malformed attribute in the UPDATE message: 

<table><tr><td>BGP attribute</td><td>Handling</td></tr><tr><td>origin</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>AS path</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>AS 4 path</td><td>Handled by the attribute discard approach.</td></tr><tr><td>aggregator</td><td>Handled by the attribute discard approach.</td></tr><tr><td>aggregator 4</td><td>Handled by the attribute discard approach.</td></tr><tr><td>next-hop</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>multiple exit discriminator</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>local preference</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>atomic aggregate</td><td>Handled by the attribute discard approach.</td></tr><tr><td>community</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>extended community</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>originator</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>cluster</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>PMSI</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>MP reach</td><td>Handled by the notification message approach.</td></tr><tr><td>MP unreachable</td><td>Handled by the notification message approach.</td></tr><tr><td>attribute set</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>AIGP</td><td>Handled by the treat-as-withdraw approach.</td></tr><tr><td>Unknown</td><td>If the BGP flag does not indicate that this is an optional attribute, this malformed attribute is handled by the notification message approach.</td></tr></table>

# BGP next hop tag-match mode

Tag-match mode can be configured to increase flexibility when controlling how BGP routes' next hops are resolved: 

<table><tr><td colspan="2">config router bgp
set tag-resolve-mode {disable | preferred | merge}
end</td></tr><tr><td>Best-match (disable)</td><td>Resolve the BGP route&#x27;s next hops with best-matched routes. This is the default setting.</td></tr><tr><td>Tag-match (preferred)</td><td>Resolve the BGP route&#x27;s next hops with routes that have the same tag. If there are no results, resolve the next hops with best-matched routes.</td></tr><tr><td>Tag-and-best-match (merge)</td><td>Merge tag-match with best-match if they are using different routes, then let shortcuts hide their parents. The results exclude the next hops of tag-match whose interfaces have appeared in best-match.</td></tr></table>

In these examples: 

l Each spoke has two IPsec tunnels to each hub, and one BGP peer on loopback interface to each hub (route-reflector). 

l The loopbacks are exchanged with IKE between the spokes and hubs. They are installed as static routes that are used to provide reachability for establishing BGP neighbors. 

l The summary BGP routes from the loopback IP address ranges that originated on the hubs are advertised to the spokes for resolving the BGP next hop s on the spokes. 

l The spokes' PC LAN subnets are reflected by the hubs. 

l Spoke_1 receives BGP routes (the LAN subnet and loopback IP summary) from Hub_1 with tag 1 and from Hub_2 with tag 2. 

l SD-WAN is enabled on Spoke_1, and all of the tunnels are SD-WAN members. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/6dbd22070bd4b5dbede22e8a6d1f7c75899ba539f7d988c5802568ebc68dd86a.jpg)


# Example 1: Connection between Hub and Spoke down

If the connections between Hub_1 and Spoke_2 are down, traffic from PC_3 to PC_4 can still go through Hub_1 because of the best-match resolving on Spoke_1, but packets will be dropped on Hub_1. When tagmatch is enabled on Spoke_1, the spoke will resolve the PC_4 LAN route to Hub2, and traffic will be forwarded to Hub_2 and reach its destination. 

# To test the tag-match mode:

1. View the key routes on Spoke_1: 

```txt
Spoke_1(root) # get router info routing-table all  
C 10.0.3.0/24 is directly connected, port4  
B 10.0.4.0/24 [200/0] via 172.31.0.66 [2] (recursive via H1_T11 tunnel 172.31.1.1), 20:09:52  
    (recursive via H1_T22 tunnel 10.0.0.2), 20:09:52  
    (recursive via H2_T11 tunnel 172.31.1.101), 20:09:52  
    (recursive via H2_T22 tunnel 10.0.0.4), 20:09:52  
B 172.31.0.0/25 [200/0] via 172.31.0.1 (recursive via H1_T11 tunnel 172.31.1.1), 23:25:37  
    (recursive via H1_T22 tunnel 10.0.0.2), 23:25:37  
    [200/0] via 172.31.0.2 (recursive via H2_T11 tunnel 172.31.1.101), 23:25:37  
    (recursive via H2_T22 tunnel 10.0.0.4), 23:25:37  
S 172.31.0.1/32 [15/0] via H1_T11 tunnel 172.31.1.1, [1/0]  
    [15/0] via H1_T22 tunnel 10.0.0.2, [1/0]  
S 172.31.0.2/32 [15/0] via H2_T11 tunnel 172.31.1.101, [1/0] 
```

```txt
[15/0] via H2_T22 tunnel 10.0.0.4, [1/0] C 172.31.0.65/32 is directly connected, Loopback0 ... 
```

172.31.0.0/25 is the loopback IP summary originated by both Hub_1 and Hub_2. The next hop of the PC_ 4 LAN route is resolved to Hub_1 (H1_T11, H1_T22) and Hub_2 (H2_T11, H2_T22) based on the loopback IP summary route. 

2. When connections between Spoke_2 and Hub_1 fails due to the BGP neighbor, tunnels, or physical ports going down, the PC_4 LAN route can be still resolved to Hub_1 and Hub_2 because the loopback IP summary can still be received from both Hub_1 and Hub_2: 

```txt
Spoke_1(root) # get router info routing-table all  
C 10.0.3.0/24 is directly connected, port4  
B 10.0.4.0/24 [200/0] via 172.31.0.66 (recursive via H1_T11 tunnel 172.31.1.1), 00:03:06  
    (recursive via H1_T22 tunnel 10.0.0.2), 00:03:06  
    (recursive via H2_T11 tunnel 172.31.1.101), 00:03:06  
    (recursive via H2_T22 tunnel 10.0.0.4), 00:03:06  
B 172.31.0.0/25 [200/0] via 172.31.0.1 (recursive via H1_T11 tunnel 172.31.1.1), 23:55:34  
    (recursive via H1_T22 tunnel 10.0.0.2), 23:55:34  
    [200/0] via 172.31.0.2 (recursive via H2_T11 tunnel 172.31.1.101), 23:55:34  
    (recursive via H2_T22 tunnel 10.0.0.4), 23:55:34  
... 
```

3. If traffic sent from PC_3 to PC_4 goes through Hub_1, packets are dropped because there is no PC_4 LAN route on Hub_1: 

```txt
Spoke_1(root) # diagnose sniffer packet any 'host 10.0.4.2' 4 interfaces=[any]  
filters=[host 10.0.4.2]  
11.261264 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
11.261349 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
12.260268 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
12.260291 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
Hub_1(root) # diagnose sniffer packet any 'host 10.0.4.2' 4 interfaces=[any]  
filters=[host 10.0.4.2]  
6.966064 EDGE_T1 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
7.965012 EDGE_T1 in 10.0.3.2 -> 10.0.4.2: icmp: echo request 
```

4. If the tag-match mode is set to tag-match (preferred) on Spoke_1, then the PC_4 LAN route can only be resolved to Hub_2 because of tag-match checking: 

```txt
Spoke_1(root) # get router info routing-table all  
C 10.0.3.0/24 is directly connected, port4  
B 10.0.4.0/24 [200/0] via 172.31.0.66 tag 2 (recursive via H2_T11 tunnel 172.31.1.101), 00:02:35  
    (recursive via H2_T22 tunnel 10.0.0.4), 00:02:35  
B 172.31.0.0/25 [200/0] via 172.31.0.1 tag 1 (recursive via H1_T11 tunnel 172.31.1.1), 03:18:41  
    (recursive via H1_T22 tunnel 10.0.0.2), 03:18:41 
```

```txt
[200/0] via 172.31.0.2 tag 2 (recursive via H2_T11 tunnel 172.31.1.101), 03:18:41 (recursive via H2_T22 tunnel 10.0.0.4), 03:18:41 
```

Spoke_1(root) # get router info routing-table details 10.0.4.0/24   
Routing table for VRF $\coloneqq 0$ Routing entry for 10.0.4.0/24 Known via "bgp",distance 200, metric 0, best Last update 00:01:11 ago $^{\ast}172.31.0.66$ , tag 2 (recursive via H2_T11 tunnel 172.31.1.101), tag-match (recursive via H2_T22 tunnel 10.0.0.4), tag-match 

5. If traffic is again sent from PC_3 to PC_4, it will go through Hub_2 and reach the destination: 

```txt
Spoke_1(root) # diagnose sniffer packet any 'host 10.0.4.2' 4 interfaces=[any]  
filters=[host 10.0.4.2]  
7.216948 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
7.217035 H2_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
7.217682 H2_T11 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
7.217729 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply 
```

# Example 2: SD-WAN failover when shortcut down

After the shortcut from Spoke_1 to Spoke_2 is established, Spoke_1 will only resolve the PC_4 LAN route to the shortcut, because of best-match resolving, prohibiting SD-WAN failover. When tag-and-best-match is enabled on Spoke_1, the spoke can resolve the PC_4 LAN route to the shortcut and to other alternative tunnels, allowing SD-WAN failover. 

# To test the tag-and-best-match mode:

1. Unset tag-resolve-mode and resume the connections between Spoke_2 and Hub_1. The routing table on Spoke_1 changes to the initial state: 

```txt
Spoke_1(root) # get router info routing-table all  
C 10.0.3.0/24 is directly connected, port4  
B 10.0.4.0/24 [200/0] via 172.31.0.66 [2] (recursive via H1_T11 tunnel 172.31.1.1), 00:01:54  
    (recursive via H1_T22 tunnel 10.0.0.2), 00:01:54  
    (recursive via H2_T11 tunnel 172.31.1.101), 00:01:54  
    (recursive via H2_T22 tunnel 10.0.0.4), 00:01:54  
B 172.31.0.0/25 [200/0] via 172.31.0.1 (recursive via H1_T11 tunnel 172.31.1.1), 03:30:35  
    (recursive via H1_T22 tunnel 10.0.0.2), 03:30:35  
    [200/0] via 172.31.0.2 (recursive via H2_T11 tunnel 172.31.1.101), 03:30:35  
    (recursive via H2_T22 tunnel 10.0.0.4), 03:30:35  
S 172.31.0.1/32 [15/0] via H1_T11 tunnel 172.31.1.1, [1/0]  
    [15/0] via H1_T22 tunnel 10.0.0.2, [1/0]  
S 172.31.0.2/32 [15/0] via H2_T11 tunnel 172.31.1.101, [1/0]  
    [15/0] via H2_T22 tunnel 10.0.0.4, [1/0] 
```

```txt
C 172.31.0.65/32 is directly connected, Loopback0 ... 
```

2. Send traffic from PC_3 to PC_4. 

The shortcut from Spoke_1 o Spoke_2 is established. 

The PC_4 LAN route is only resolved to the shortcut because of best-match resolving. If the shortcut is out of SLA, then the traffic cannot switch over to another, alternative tunnel. 

```txt
Spoke_1(root) # get router info routing-table all  
C 10.0.3.0/24 is directly connected, port4  
B 10.0.4.0/24 [200/0] via 172.31.0.66 [2] (recursive via H1_T11_0 tunnel 10.0.0.40), 00:09:22  
B 172.31.0.0/25 [200/0] via 172.31.0.1 (recursive via H1_T11 tunnel 172.31.1.1), 03:40:12 (recursive via H1_T22 tunnel 10.0.0.2), 03:40:12 [200/0] via 172.31.0.2 (recursive via H2_T11 tunnel 172.31.1.101), 03:40:12 (recursive via H2_T22 tunnel 10.0.0.4), 03:40:12  
S 172.31.0.1/32 [15/0] via H1_T11 tunnel 172.31.1.1, [1/0] [15/0] via H1_T22 tunnel 10.0.0.2, [1/0]  
S 172.31.0.2/32 [15/0] via H2_T11 tunnel 172.31.1.101, [1/0] [15/0] via H2_T22 tunnel 10.0.0.4, [1/0]  
C 172.31.0.65/32 is directly connected, Loopback  
S 172.31.0.66/32 [15/0] via H1_T11_0 tunnel 10.0.0.40, [1/0] 
```

3. If the tag-match mode is set to tag-and-best-match (merge) on Spoke_1, then the PC_4 LAN route is resolved to the H1_T11_0 shortcut based on best-match resolving, and to H1_T11, H1_T22, H2_T11, H2_T22 based on tag-match resolving. It is then resolved to H1_T11, H1_T22, H2_T11, H2_T22 after letting the shortcut hide its parent tunnel. 

```txt
Spoke_1 (root) # get router info routing-table all  
C 10.0.3.0/24 is directly connected, port4  
B 10.0.4.0/24 [200/0] via 172.31.0.66 tag 1 (recursive via H1_T11_0 tunnel 10.0.0.40), 00:07:36  
    (recursive via H1_T22 tunnel 10.0.0.2), 00:07:36  
    [200/0] via 172.31.0.66 tag 2 (recursive via H1_T11_0 tunnel 10.0.0.40), 00:07:36  
    (recursive via H2_T11 tunnel 172.31.1.101), 00:07:36  
    (recursive via H2_T22 tunnel 10.0.0.4), 00:07:36  
B 172.31.0.0/25 [200/0] via 172.31.0.1 tag 1 (recursive via H1_T11 tunnel 172.31.1.1), 03:48:26  
    (recursive via H1_T22 tunnel 10.0.0.2), 03:48:26  
    [200/0] via 172.31.0.2 tag 2 (recursive via H2_T11 tunnel 172.31.1.101), 03:48:26  
    (recursive via H2_T22 tunnel 10.0.0.4), 03:48:26  
S 172.31.0.1/32 [15/0] via H1_T11 tunnel 172.31.1.1, [1/0]  
    [15/0] via H1_T22 tunnel 10.0.0.2, [1/0]  
S 172.31.0.2/32 [15/0] via H2_T11 tunnel 172.31.1.101, [1/0]  
    [15/0] via H2_T22 tunnel 10.0.0.4, [1/0]  
C 172.31.0.65/32 is directly connected, Loopback  
S 172.31.0.66/32 [15/0] via H1_T11_0 tunnel 10.0.0.40, [1/0] 
```

... 

Spoke_1(root) # get router info routing-table details 10.0.4.0/24   
Routing table for VRF $= 0$ Routing entry for 10.0.4.0/24 Known via "bgp", distance 200, metric 0, best Last update 00:01:02 ago \* 172.31.0.66, tag 1 (recursive via H1_T11_0 tunnel 10.0.0.42), best-match (recursive via H1_T22 tunnel 10.0.0.2), tag-match \* 172.31.0.66, tag 2 (recursive via H1_T11_0 tunnel 10.0.0.42), best-match (recursive via H2_T11 tunnel 172.31.1.101), tag-match (recursive via H2_T22 tunnel 10.0.0.4), tag-match 

4. If the H1_T11_0 shortcut goes out of SLA, traffic will switch to tunnel H1_T22 and shortcut H1_T22_0 is triggered. The PC_4 LAN route is resolved to H1_T11, H1_T22, H2_T11, H2_T22. 

```txt
Spoke_1(root) # get router info routing-table all  
C 10.0.3.0/24 is directly connected, port4  
B 10.0.4.0/24 [200/0] via 172.31.0.66 tag 1 (recursive via H1_T11_0 tunnel 10.0.0.40), 00:18:50  
    (recursive via H1_T22_0 tunnel 10.0.0.41), 00:18:50  
    [200/0] via 172.31.0.66 tag 2 (recursive via H1_T11_0 tunnel 10.0.0.40), 00:18:50  
    (recursive via H1_T22_0 tunnel 10.0.0.41), 00:18:50  
    (recursive via H2_T11 tunnel 172.31.1.101), 00:18:50  
    (recursive via H2_T22 tunnel 10.0.0.4), 00:18:50  
B 172.31.0.0/25 [200/0] via 172.31.0.1 tag 1 (recursive via H1_T11 tunnel 172.31.1.1), 03:59:40  
    (recursive via H1_T22 tunnel 10.0.0.2), 03:59:40  
    [200/0] via 172.31.0.2 tag 2 (recursive via H2_T11 tunnel 172.31.1.101), 03:59:40  
    (recursive via H2_T22 tunnel 10.0.0.4), 03:59:40  
S 172.31.0.1/32 [15/0] via H1_T11 tunnel 172.31.1.1, [1/0]  
    [15/0] via H1_T22 tunnel 10.0.0.2, [1/0]  
S 172.31.0.2/32 [15/0] via H2_T11 tunnel 172.31.1.101, [1/0]  
    [15/0] via H2_T22 tunnel 10.0.0.4, [1/0]  
C 172.31.0.65/32 is directly connected, Loopback  
S 172.31.0.66/32 [15/0] via H1_T11_0 tunnel 10.0.0.40, [1/0]  
    [15/0] via H1_T22_0 tunnel 10.0.0.41, [1/0]  
... 
```

Spoke_1 (root) # get router info routing-table details 10.0.4.0/24 

```txt
Routing table for VRF=0   
Routing entry for 10.0.4.0/24 Known via "bgp",distance 200,metric 0,best Last update 00:06:40 ago \* 172.31.0.66, tag 1 (recursive via H1_T11_0 tunnel 10.0.0.42), best-match (recursive via H1_T22_0 tunnel 10.0.0.43), best-match \* 172.31.0.66, tag 2 (recursive via H1_T11_0 tunnel 10.0.0.42), best-match (recursive via H1_T22_0 tunnel 10.0.0.43), best-match 
```

```txt
(recursive via H2_T11 tunnel 172.31.1.101), tag-match  
(recursive via H2_T22 tunnel 10.0.0.4), tag-match 
```


Spoke_1(root) # diagnose sys sdwan service4


Service(1): Address Mode(IPV4) flags $= 0x200$ use-shortcut-sla  
Gen(22), TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ , Protocol(0: 1->65535), Mode(sla), sla-compare-order  
Member sub interface(4):  
1: seq_num(1), interface(H1_T11):  
1: H1_T11_0(93)  
3: seq_num(4), interface(H1_T22):  
1: H1_T22_0(94)  
Members(4):  
1: Seq_num(1 H1_T11), alive, sla(0x1), gid(0),cfg_order(0), cost(0), selected  
2: Seq_num(4 H1_T22_0), alive, sla(0x1), gid(0),cfg_order(3), cost(0), selected  
3: Seq_num(4 H1_T22), alive, sla(0x1), gid(0),cfg_order(3), cost(0), selected  
4: Seq_num(1 H1_T11_0), alive, sla(0x0),gid(0),cfg_order(0),cost(0),selected  
Src address(1):  
10.0.0.0-10.255.255.255  
Dst address(1):  
10.0.0.0-10.255.255.255  
Service(2): Address Mode(IPV4) flags $= 0x200$ use-shortcut-sla  
Gen(10),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0: 1->65535),Mode(sla),sla-compare-order  
Members(2):  
1:Seq_num(6 H2_T11),alive,sla(0x1),gid(0),cfg_order(0),cost(0),selected  
2:Seq_num(9 H2_T22),alive,sla(0x1),gid(0),cfg_order(3),cost(0),selected  
Src address(1):  
10.0.0.0-10.255.255.255  
Dst address(1):  
10.0.0.0-10.255.255.255 

# BGP neighbor password

A BGP neighbor password is used for the neighbor range. Once a BGP group is configured, it uses a password to establish the neighborhood. 

```txt
config router bgp  
config neighbor-group  
edit <name>  
set password <password>  
next  
end  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/a318faaf4df668ae34f5a66346a60846ad54c2ec984c1302d35c168a2cf9e062.jpg)


# To configure the BGP group:

1. Configure the R3 FortiGate settings: 

```tcl
config router bgp
config neighbor-group
edit "FGT"
set soft-reconfiguration enable
set remote-as 65050
set local-as 65518
set local-as-no-prepend enable
set local-as-replace-as enable
set route-map-in "del-comm"
set keep-alive-timer 30
set holdtime-timer 90
set update-source "npu0_vlink0"
set weight 1000
set password ENC*****
next
end
config neighbor-range
edit 1
set prefix 172.16.201.0 255.255.255.0
set max-neighbor-num 10
set neighbor-group "FGT"
next
end
end 
```

2. Configure the R4 router settings: 

```tcl
config router bgp  
config neighbor  
edit "172.16.201.1"  
set soft-reconfiguration enable  
set remote-as 65518  
set password ***  
next  
end  
end 
```

# Defining a preferred source IP for local-out egress interfaces on BGP routes

The preferred source IP can be configured on BGP routes so that local-out traffic is sourced from that IP. In the following example, a route map is configured to set the preferred source IP so that the BGP route can support the preferred source. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/617e5b2535a094e6ef608373917b1d2d5f8ac28d2b0401c4733684714ebbd077.jpg)


# To configure preferred source IPs for BGP routing:

# 1. Configure the route maps:

```tcl
config router route-map  
edit "map1"  
config rule  
edit 1  
set set-ip-prefixrc 1.1.1.1  
next  
end  
next  
edit "map2"  
config rule  
edit 1  
set set-ip-prefixrc 1.1.1.2  
next  
end  
next 
```

# 2. Configure the BGP settings:

```tcl
config router bgp  
set as 65412  
set router-id 1.1.1.1  
set ibgp-multipath enable  
set cluster-id 1.1.1.1  
set graceful_restart enable  
config aggregate-address  
edit 1  
    set prefix 172.28.0.0 255.255.0.0  
    set as-set enable  
    set summary-only enable  
    next  
end  
config neighbor  
edit "3.3.3.3"  
    set capability-graceful_restart enable  
    set soft-reconfiguration enable  
    set prefix-list-out "local-out"  
    set remote-as 65412  
    set route-map-in "map2"  
    set route-map-out "as-prepend"  
    set keep-alive-timer 30 
```

```txt
set holdtime-timer 90   
set update-source "loopback1"   
set route-reflector-client enable   
next   
edit "2.2.2.2"   
set advertisement-interval 5   
set activate6 disable   
set capability-graceful_restart enable   
set soft-reconfiguration enable   
set distribute-list-out "local-out-FGTB-deny"   
set remote-as 65412   
set route-map-in "map1"   
set route-map-out "as-rewrite"   
set keep-alive-timer 30   
set holdtime-timer 90   
set update-source "loopback1"   
next   
end   
end 
```

# To verify the configuration:

1. Verify the BGP routing table for 172.25.1.0/24: 

```txt
get router info bgp network 172.25.1.0/24   
VRF 0 BGP routing table entry for 172.25.1.0/24   
Paths: (1 available, best #1, table Default-IP-Routing-Table) Not advertised to any peer Original VRF 0 Local 2.2.2.2 (metric 10050) from 2.2.2.2 (2.2.2.2) Origin IGP metric 0, localpref 100, valid, internal, best, prefix 1.1.1.1 Last update: Wed Jan 25 15:15:48 2023 
```

2. Verify the BGP routing table for 172.28.5.0/24: 

```txt
get router info bgp network 172.28.5.0/24  
VRF 0 BGP routing table entry for 172.28.5.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table, Advertisements suppressed by an aggregate.)  
Not advertised to any peer  
Original VRF 0  
65050, (Received from a RR-client)  
3.3.3.3 (metric 11000) from 3.3.3.3 (3.3.3.3)  
Origin IGP metric 0, localpref 100, valid, internal, best, prefix 1.1.1.2  
Last update: Wed Jan 25 15:15:48 2023 
```

3. Verify the kernel routing table for 172.28.5.0/24: 

```txt
get router info kernel | grep -B 2 172.28.5.0/24  
tab=254vf=0scope=0type=1 proto=1 prio=10.0.0.0/0.0.0.0/0->172.28.1.0/24 pref=1.1.1.2  
gwy=172.16.200.4 dev=9.port1) 
```

```txt
tab=254vf=0scope=0type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.28.2.0/24 pref=1.1.1.2  
gwy=172.16.200.4dev=9 port1)  
tab=254vf=0scope=0type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.28.5.0/24 pref=1.1.1.2  
gwy=172.16.200.4dev=9 port1) 
```

4. Verify the kernel routing table for 172.25.1.0/24: 

```txt
get router info kernel | grep -A 2 172.25.1.0/24  
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.25.1.0/24 pref=1.1.1.1  
gwy=172.16.203.2 dev=33(agg1)  
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.26.1.0/24 pref=1.1.1.1  
gwy=172.16.203.2 dev=33(agg1)  
tab=254 vf=0 scope=0 type=1 proto=11 prio=1 0.0.0.0/0.0.0.0/0->172.26.2.0/24 pref=1.1.1.1  
gwy=172.16.203.2 dev=33(agg1) 
```

The FortiGate learns routes from router 3.3.3.3 and prefers the source IP of 1.1.1.2. It learns routes from router 2.2.2.2 and prefers source IP of 1.1.1.1. 

5. Run a sniffer trace after some traffic passes. 

a. When trying to reach a destination in the 172.25.1.0/0 subnet through router 2.2.2.2: 

```txt
# diagnose sniffer packet any "icmp" 4
interfaces=[any]
filters=[icmp]
9.244334 agg1 out 1.1.1.1 -> 172.25.1.2: icmp: echo request
9.244337 port12 out 1.1.1.1 -> 172.25.1.2: icmp: echo request
10.244355 agg1 out 1.1.1.1 -> 172.25.1.2: icmp: echo request
10.244357 port12 out 1.1.1.1 -> 172.25.1.2: icmp: echo request 
```

b. When trying to reach a destination in the 172.28.5.0/24 subnet through router 3.3.3.3: 

```txt
diagnose sniffer packet any "icmp" 4 interfaces=[any] filters=[icmp] 2.434035 port1 out 1.1.1.2 -> 172.28.5.2: icmp: echo request 3.434059 port1 out 1.1.1.2 -> 172.28.5.2: icmp: echo request 
```

Traffic destined for the 172.25.1.0/24 subnet uses 1.1.1.1 as source. Traffic destined for the 172.28.5.0/24 subnet uses 1.1.1.2 as source. 

# BGP multi-exit discriminator

Border Gateway Protocol (BGP) is the routing protocol that governs how internet traffic is efficiently routed between autonomous systems (AS). BGP uses path attributes for its best path calculation to a network. 

Multi-Exit Discriminator (MED) is a BGP path attribute that discriminates among multiple exit or entry points to the same neighboring AS. MED is also known as Optional Non-Transitive path attribute. The lower the MED value, the more preferred the path is to the receiving router. 

MED is typically utilized when an AS has multiple exit points to another AS. In such cases, the AS may want to influence incoming traffic by advertising different MED values for the same route. 

# Common use case

A common use case for MED is in the context of a dual-homed AS. In a dual-homed AS scenario, the FortiGate connects to two different ISPs belonging to the same AS for redundancy and load balancing. By manipulating the MED value, the AS can direct traffic to one ISP over the other. For instance, if one link is congested, the AS can advertise a higher MED value for that link, making the other link more suitable to incoming traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/7fb8bd7c1161c3157e6a0fc61c0c127acb14645da9f72e4256acbc62335f7be9.jpg)


MED is a BGP path attribute that discriminates among multiple exit or entry points to the same neighboring AS. If an administrator has two or more eBGP peering to different AS then the local preference can be used to influence the routing decision. 

The following example discusses the use of MED in dual-homed AS network and the configuration of MED Path Attribute on FortiOS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/ae520bf43dc444238378128cbd8b75d9783318647ad231027f4c4828a962ff73.jpg)


Characteristics of the topology include the following: 

l FortiGate-A has two internet service providers: ISP1 and ISP2. 

l FortiGate-A belongs to AS 200. 

l ISP1 and ISP2 both belong to AS 300. 

l FortiGate-A will establish eBGP peering relationships with ISP1 and ISP2. 

l Network 11.11.11.0/24 resides on the Internet and is reachable by both ISP1 and ISP2. 

l eBGP multipath is enabled on FortiGate-A if FortiGate-A needs to perform equal cost load-balancing of traffic between both ISP1 and ISP2 to reach to 11.11.11.0/24. 

l The network 11.11.11.0/24 on the Internet is being advertised by both ISP1 and ISP2 to FortiGate-A through eBGP. 

For this example, the traffic originating from behind the FortiGate-A should prefer ISP1 rather than ISP2 to reach 11.11.11.0/24, and needs to use the BGP MED Path Attribute. This is done by configuring set setmetric in a route map configuration and ensuring the MED value of ISP1 is less than that of ISP2. 

# To configure MED in a dual-homed AS network using the CLI:

1. Configure eBGP peering on FortiGate-A by specifying the BGP neighbors: 

```tcl
config router bgp  
set as 200  
set router-id 2.2.2.2 
```

```txt
config neighbor edit "13.1.1.1" set remote-as 300 next edit "23.1.1.2" set remote-as 300 next end end 
```

2. Configure eBGP on ISP1 and ISP2, and advertise the 11.11.11.0/24 network: 

```txt
config router bgp  
set as 300  
set router-id 3.3.3.3  
config neighbor  
edit "13.1.1.3"  
set remote-as 200  
next  
end  
config network  
edit 1  
set prefix 11.11.11.0 255.255.255.0  
next  
end  
end 
```

3. Verify the eBGP neighbors on Fortigate-A with ISP1 and ISP2: 

```txt
get router info bgp summary VRF 0 BGP router identifier 2.2.2.2, local AS number 200 BGP table version is 6 1 BGP AS-PATH entries 0 BGP community entries Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd 13.1.1.1 4 300 48 50 0 0 0 00:25:45 1 23.1.1.2 4 300 56 60 6 0 0 00:26:30 1 
```

4. Configure the prefix list to filter and select the 11.11.11.0/24 subnet inside the prefix list: 

a. Configure ISP1: 

```txt
config router prefix-list edit "ISP1_Prefix_List" config rule edit 1 set prefix 11.11.11.0 255.255.255.0 next end next end 
```

b. Configure ISP2: 

```txt
config router prefix-list edit "ISP2_Prefix_List" config rule edit 1 set prefix 11.11.11.0 255.255.255.0 next end next end 
```

5. Configure route maps and configure the MED value: 

a. Configure ISP1: 

```tcl
config router route-map  
edit "MED_Route_MAP"  
config rule  
edit 1  
set match-ip-address "ISP1 Prefix_List"  
set set-metric 300  
next  
end  
next 
```

b. Configure ISP2: 

```tcl
config router route-map  
edit "MED_Route_MAP_2"  
config rule  
edit 1  
set match-ip-address "ISP2 Prefix_List"  
set set-metric 400  
next  
end  
next 
```

6. Apply the route map in the outbound direction: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/744d767fb55e9881b373f4df6770acce0e53ad9dcbf9b1e80eec261ef9482099.jpg)


Applying the configuration in the outbound direction ensures that the MED is changed to the respective value for the route 11.11.11.0/24 specified in the prefix list. 

a. Configure the ISP1 BGP: 

```txt
config router bgp  
set as 300  
set router-id 3.3.3.3  
config neighbor  
edit "13.1.1.3"  
set remote-as 200 
```

```txt
set route-map-out "MED_Route_MAP" next end end 
```

b. Configure the ISP2 BGP: 

```txt
config router bgp  
set as 300  
set router-id 4.4.4.4  
config neighbor  
edit "23.1.1.3"  
set remote-as 200  
set route-map-out "MED_Route_MAP_2"  
next  
end  
end 
```

7. Verify that ISP1 is selected as the best path to reach the 11.11.11.0/24 network: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/c17aa2e75b0d9cb1c871232aef5dc23d953a540935e661b391fdeb6d8881783b.jpg)


The neighbor that is considered the best, valid route is marked with a $^ * >$ 

get router info bgp network VRF 0 BGP table version is 6, local router ID is 2.2.2.2 Status codes: s suppressed, d damped, h history, * valid, > best, i - internal, S Stale Origin codes: i - IGP, e - EGP, ? - incomplete Network Next Hop Metric LocPrf Weight RouteTag Path $\ast >$ 11.11.11.0/24 13.1.1.1 300 0 0 300 i<-1> \* 23.1.1.2 400 0 0 300 i<-/-> Total number of prefixes 1 

8. Verify the routing table of FortiGate-A: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/12dd9c329cfa338558f610b0c9b469a9ae4ba9e78d96832a46ad19ebeeb11b20.jpg)


The routing table only contains the best and valid paths. 

```txt
get router info routing-table details   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP 0 - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default 
```

```txt
Routing table for VRF=0  
B 11.11.11.0/24 [20/300] via 13.1.1.1, port2, 00:37:47  
C 13.1.1.0/24 is directly connected, port2  
C 23.1.1.0/24 is directly connected, port3 
```

# TCP Authentication Option advanced security measures

BGP incorporates TCP Authentication Option (TCP-AO) advanced security measures, which supports stronger algorithms, such as AES-128 CMAC and HMAC-SHA1. This integration bolsters the security of and enhances the reliability of BGP connections and contributes to the overall security of the internet. 

# To set the algorithm to AES-128 CMAC:

```txt
config router key-chain  
edit <name>  
    config key  
    edit <id>  
    set algorithm cmac-aes128  
    next  
    end  
    next  
end 
```

# To select the key-chain with the TCP-AO in a neighbor or neighbor group:

```txt
config router bgp config {neighbor | neighbor-group} edit <ip> set auth-options <key-chain> end next   
end 
```

# To debug the TCP authentication options:

```txt
diagnose sys tcp-auth-options 
```

# Example

In this example, the router BGP neighbor is configured to use the AES-128 CMAC algorithm. 

# To configure the router BGP to use the AES-128 CMAC algorithm:

1. Configure the router key-chain to use the AES-128 CMAC algorithm: 

```txt
config router key-chain edit "11" 
```

```txt
config key edit "1" set accept-lifetime 01:01:01 01 01 2021 2147483646 set send-lifetime 01:01:01 01 01 2021 2147483646 set key-string \*\*\*\*\*\*\*\* set algorithm cmac-aes128 next end next end 
```

2. Apply the key-chain to the BGP neighbor or neighbor group: 

The key-chain is applied to the BGP neighbor with IP address 2.2.2.2. 

```txt
config router bgp  
set as 65412  
config neighbor  
edit "2.2.2.2"  
set auth-options "11"  
next  
end  
end 
```

3. Verify that the router BGP is using the algorithm. 

The command output shows that BGP neighbor 2.2.2.2 is using the AES-128 CMAC algorithm. 

```txt
# diagnose sys tcp-auth-options
VFID=0 send-id=1 recv-id=1 flags=0x784 keylen=6
alg=2(aes128) addr=2.2.2.2
send-begin: Fri Jan 1 01:01:01 2021
send-end: Wed Jan 19 04:15:07 2089
recv-begin: Fri Jan 1 01:01:01 2021
recv-end: Wed Jan 19 04:15:07 2089 
```

# Assigning multiple remote Autonomous Systems to a single BGP neighbor group

FortiOS allows the assignment of multiple remote Autonomous Systems (AS) to a single BGP neighbor group using the remote-as-filter command. This is achieved through the utilization of AS path lists. This enhancement offers increased flexibility and efficiency in managing BGP configurations, especially in intricate network environments. 

```tcl
config router bgp  
set as <local AS>  
config neighbor-group  
edit <name>  
set remote-as-filter <BGP filter for remote AS>  
next 
```

```txt
end end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/c4522dd69f909ac719174311c8ecb64543891c2f8468bfe3a10e881ddd17b8e9.jpg)


The remote-as and remote-as-filter commands are mutually exclusive in the BGP neighbor group. Unset the pre-existing value to use the other command. For example, to change from using remote-as to remote-as-filter, implement unset remote-as. 

# Example

The following example demonstrates assigning the remote AS of two spokes (AS65505 and AS65006) to a single BGP neighbor group of a hub (AS65505). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/9531123615c67b6e485f24a0caa8664b8f68ac5bc9d18aba92e96cad4aa79518.jpg)


To assign multiple remote AS to a single BGP neighbor group in the local hub: 

1. Configure the AS path list: 

config router aspath-list
edit "aslist1"
config rule
edit 1
set action permit
set regexp " $^6550[1-6]$ ""
next
end
next
end 

2. Configure the BGP neighbor group of the hub to point to the AS path list: 

```txt
config router bgp  
set as 65505  
config neighbor-group  
edit "gr1"  
set remote-as-filter "aslist1"  
next  
end  
end 
```

3. Configure the BGP neighbor range: 

```txt
config router bgp
    config neighbor-range 
```

```txt
edit 1 set prefix 10.10.100.0 255.255.255.0 set neighbor-group "gr1" next end end 
```

4. Verify that multiple remote AS have been assigned to the BGP neighbor group: 

```txt
get router info bgp summary VRF 0 BGP router identifier 11.11.11.11, local AS number 65505 BGP table version is 4 2 BGP AS-PATH entries 0 BGP community entries Next peer check timer due in 55 seconds Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd 10.10.100.2 4 65505 8240 8229 4 0 0 5d00h03m 2 10.10.100.3 4 65506 8229 8253 4 0 0 4d23h59m 2 Total number of neighbors 2 
```

# Using firewall addresses and groups for BGP network prefixes

Firewall addresses (ipmask and interface-subnet types) and groups can be used for BGP prefixes. 

```txt
config firewallalladdressedit<address>set allow-routing{enable|disable}next  
end  
configfirewalladdrgrpedit<group>set allow-routing{enable|disable}next  
end  
configrouterbgpconfignetworkedit<id>set prefix-name <address or group>next  
end 
```

```css
allow-routing {enable | Enable/disable use of this address/group in routing configurations. disable} 
```

```txt
prefix-name <address or Name of firewall address or address group. group> 
```

# To configure firewall addresses and groups and use them in BGP network prefixes:

1. Configure firewall addresses and groups with allow-routing enabled: 

```batch
config firewalladdress edit"222" set allow-routing enable set subnet 22.2.3.0 255.255.255.0 next edit "333" set allow-routing enable set subnet 33.1.1.0 255.255.255.0 next edit "555" set type interface-subnet set allow-routing enable set subnet 66.6.2.0 255.255.255.0 set interface "port6" next edit "vlan55 address" set type interface-subnet set allow-routing enable set subnet 55.2.2.0 255.255.255.0 set interface "vlan55" next end 
```

```ruby
config firewall addgrp edit"group1" set allow-routing enable set member "222" "555" next   
end 
```

2. Configure BGP network prefixes 

```txt
config router bgp   
...   
config network edit 2 set prefix-name "333" next edit 20 set network-import-check disable set prefix-name "group1" next edit 66 set prefix-name "vlan55 address" next end   
end 
```

# Troubleshooting BGP

There are some features in BGP that are used to deal with problems that may arise. Typically, the problems with a BGP network that has been configured involve routes going offline frequently. This is called route flap and causes problems for the routers using that route. 

# Clearing routing table entries

To see if a new route is being properly added to the routing table, you can clear all or some BGP neighbor connections (sessions) using the execute router clear bgp command. 

For example, if you have 10 routes in the BGP routing table and you want to clear the specific route to IP address 10.10.10.1, enter the following CLI command: 

# execute router clear bgp ip 10.10.10.1 

To remove all routes for AS number 650001, enter the following CLI command: 

# execute router clear bgp as 650001 

# Route flap

When routers or hardware along a route go offline and back online that is called a route flap. Flapping is the term that is used if these outages continue, especially if they occur frequently. 

Route flap is a problem in BGP because each time a peer or a route goes down, all the peer routers that are connected to that out-of-service router advertise the change in their routing tables. This creates a lot of administration traffic on the network and the same traffic re-occurs when that router comes back online. If the problem is something like a faulty network cable that alternates online and offline every 10 seconds, there could easily be an overwhelming amount of routing updates sent out unnecessarily. 

Another possible reason for route flap occurs with multiple FortiGate devices in HA mode. When an HA cluster fails over to the secondary unit, other routers on the network may see the HA cluster as being offline, resulting in route flap. While this doesn't occur often, or more than once at a time, it can still result in an interruption in traffic which is disruptive for network users. The easy solution for this problem is to increase the timers on the HA cluster, such as TTL timers, so they don't expire during the failover process. Also, configuring graceful restart on the HA cluster helps with a smooth failover. 

The first method of dealing with route flap is to check your hardware. If a cable is loose or bad, it can easily be replaced and eliminate the problem. If an interface on the router is bad, either avoid using that interface or swap in a functioning router. If the power source is bad on a router, either replace the power supply or use a power conditioning backup power supply. These quick and easy fixes can save you from configuring more complex BGP options. However, if the route flap is from another source, configuring BGP to deal with the outages will ensure your network users uninterrupted service. 

Some methods of dealing with route flap in BGP include: 

l Holdtime timer on page 650 

l Dampening on page 650 

l Graceful restart on page 651 

l BFD on page 653 

# Holdtime timer

The first step to troubleshooting a flapping route is the holdtime timer. This timer reduces how frequently a route going down will cause a routing update to be broadcast. 

Once activated, the holdtime timer won't allow the FortiGate to accept any changes to that route for the duration of the timer. If the route flaps five times during the timer period, only the first outage will be recognized by the FortiGate. For the duration of the other outages, there won't be changes because the Fortigate is essentially treating this router as down. If the route is still flapping after the timer expires, it will start again. 

If the route isn't flapping (for example, if it goes down, comes up, and stays back up) the timer will still count down and the route is ignored for the duration of the timer. In this situation, the route is seen as down longer than it really is but there will be only the one set of route updates. This isn't a problem in normal operation because updates are not frequent. 

The potential for a route to be treated as down when it's really up can be viewed as a robustness feature. Typically, you don't want most of your traffic being routed over an unreliable route. So if there's route flap going on, it's best to avoid that route if you can. This is enforced by the holdtime timer. 

# How to configure the holdtime timer

There are three different route flapping situations that can occur: the route goes up and down frequently, the route goes down and back up once over a long period of time, or the route goes down and stays down for a long period of time. These can all be handled using the holdtime timer. 

For example, your network has two routes that you want to set the timer for. One is your main route (to 10.12.101.4) that all of your Internet traffic goes through, and it can't be down for long if it's down. The second is a low speed connection to a custom network that's used infrequently (to 10.13.101.4). The timer for the main route should be fairly short (for example, 60 seconds). The second route timer can be left at the default, since it's rarely used. 

# To configure the BGP holdtime timer:

```txt
config router bgp config neighbor edit 10.12.101.4 set holdtime-timer 60 set keepalive-timer 60 next edit 10.13.101.4 set holdtime-timer 180 set keepalive-timer 60 next end end 
```

# Dampening

Dampening is a method that's used to limit the amount of network problems due to flapping routes. With dampening, the flapping still occurs but the peer routers pay less and less attention to that route as it flaps more often. One flap doesn't start dampening, but the second flap starts a timer where the router won't use 

that route because it is considered unstable. If the route flaps again before the timer expires, the timer continues to increase. There's a period of time called the reachability half-life, after which a route flap will be suppressed for only half the time. This half-life comes into effect when a route has been stable for a while but not long enough to clear all the dampening completely. For the flapping route to be included in the routing table again, the suppression time must expire. 

If the route flapping was temporary, you can clear the flapping or dampening from the FortiGate device's cache by using one of the execute router clear bgp CLI commands: 

```txt
execute router clear bgp dampening {<ip_address> | <ip_address/netmask>} 
```

```txt
or 
```

```txt
execute router clear bgp flap-statistics {<ip_address> | <ip_address/netmask>} 
```

For example, to remove route flap dampening information for the 10.10.0.0/16 subnet, enter the following CLI command: 

```txt
execute router clear bgp dampening 10.10.0.0/16 
```

# To configure BGP route dampening:

```txt
config router bgp  
set dampening{enable|disable}  
set dampening-max-suppress-time <minutes_integer>  
set dampening-reachability-half-life <minutes_integer>  
set dampening-reuse <reuse_integer>  
set dampening-route-map <routing-map-name_str>  
set dampening-suppress <limit_integer>  
set dampening-unreachability-half-life <minutes_integer>  
end 
```

# Graceful restart

BGP4 has the capability to gracefully restart. 

In some situations, route flap is caused by routers that appear to be offline but the hardware portion of the router (control plane) can continue to function normally. One example of this is when some software is restarting or being upgraded but the hardware can still function normally. 

Graceful restart is best used for these situations where routing won't be interrupted, but the router is unresponsive to routing update advertisements. Graceful restart doesn't have to be supported by all routers in a network, but the network will benefit when more routers support it. 

FortiGate HA clusters can benefit from graceful restart. When a failover takes place, the HA cluster advertises that it is going offline, and will not appear as a route flap. It will also enable the new HA main unit to come online with an updated and usable routing table. If there is a flap, the HA cluster routing table will be out-of-date. 

For example, the FortiGate is one of four BGP routers that send updates to each other. Any of those routers may support graceful starting. When a router plans to go offline, it sends a message to its neighbors stating how long it expects to be offline. This way, its neighboring routers don't remove it from their routing tables. 

However, if that router isn't back online when expected, the routers will mark it offline. This prevents routing flap and its associated problems. 

FortiGate devices support both graceful restart of their own BGP routing software and neighboring BGP routers. 

# To configure BGP graceful restart:

```txt
config router bgp set graceful_restart {disable | enable} set graceful_restart-time <seconds_integer> set graceful-stalepath-time <seconds_integer> set graceful-update-delay <seconds_integer> config neighbor edit 10.12.101.4 set capability-graceful_restart {enable | disable} next end end 
```

Before the restart, the router sends its peers a message to say it's restarting. The peers mark all the restarting router's routes as stale, but they continue to use the routes. The peers assume the router will restart, check its routes, and take care of them, if needed, after the restart is complete. The peers also know what services the restarting router can maintain during its restart. After the router completes the restart, the router sends its peers a message to say it's done restarting. 

# To restart the router:

```txt
execute router restart 
```

# Scheduled time offline

Graceful restart is a means for a router to advertise that it is going to have a scheduled shutdown for a very short period of time. When neighboring routers receive this notice, they will not remove that router from their routing table until after a set time elapses. During that time, if the router comes back online, everything continues to function as normal. If that router remains offline longer than expected, then the neighboring routers will update their routing tables as they assume that the router will be offline for a long time. 

The following example demonstrates if you want to configure graceful restart on the FortiGate where you expect the FortiGate to be offline for no more than two minutes, and after three minutes the BGP network should consider the FortiGate to be offline. 

# To configure graceful restart time settings:

```txt
config router bgp set graceful_restart enable set graceful_restart-time 120 set graceful-stalepath-time 180 end 
```

# BFD

Bidirectional Forwarding Detection (BFD) is a protocol that you can use to quickly locate hardware failures in the network. Routers running BFD communicate with each other and if a timer runs out on a connection then that router is declared down. BFD then communicates this information to the routing protocol and the routing information is updated. 

For more information about BFD, see BFD on page 653. 

# BGP path selection process

Sometimes the FortiGate may receive multiple BGP paths from neighbors and must decide which is the best path to take. The following criteria are used to determine the best path. 

Consider only routes with no AS loops and a valid next hop, and then: 

1. Prefer the highest weight (this attribute is local to the FortiGate). 

2. Prefer the highest local preference (applicable within AS). 

3. Prefer the route originated by the local router (next hop = 0.0.0.0). 

4. Prefer the shortest AS path. 

5. Prefer the lowest origin code ( $| \mathsf { G P } > \mathsf { E G P } >$ incomplete). 

6. Prefer the lowest MED (exchanged between autonomous systems). 

7. Prefer the EBGP path over IBGP path. 

8. Prefer the path through the closest IGP neighbor. 

9. Prefer the oldest route for EBGP paths. 

10. Prefer the path with the lowest neighbor BGP router ID. 

11. Prefer the path with the lowest neighbor IP address. 

# BFD

Bidirectional Forwarding Detection (BFD) is a protocol that you can use to quickly locate hardware failures in the network. Routers running BFD send packets to each other at a negotiated rate. If packets from a BFDenabled router fail to arrive, that router is declared to be down. BFD communicates this information to the associated routing protocols and the routing information is updated. It helps detect one way device failure and is used for fast convergence of routing protocols. 

BFD can run on an entire FortiGate, selected interfaces, or on a protocol, such as BGP, for all configured interfaces. The configuration hierarchy allows each lower level to override the BFD setting of the upper level. For example, if you enable BFD for an entire FortiGate, you can disable BFD for an interface or for BGP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/9d474562ab5704aaffca5d27adbdda354772d6b26107d6afc3ccf429e7fea407.jpg)


Echo mode and authentication are not supported for BFD on the FortiGate. 

BFD can be enabled per device, VDOM, or interface. Once enabled, a BFD neighbor should be defined. Finally, enable BFD on a route or routing protocol. 

# To configure BFD for an entire FortiGate:

```typescript
config system settings set bfd {enable | disable} set bfd-desired-min-tx <ms> set bfd-required-min-rx <ms> set bfd-detect-mult <multiplier> set bfd-dont-enforce-src-port {enable | disable} end 
```

# To configure BFD for an interface:

```txt
config system interface edit <interface-name> set bfd {global | enable | disable} set bfd-desired-min-tx <ms> set bfd-required-min-rx <ms> set bfd-detect-mult <multiplier> next end 
```

# To configure static BFD neighbors:

```txt
config router {bfd | bfd6}  
    config neighbor  
    edit <IP-address>  
    set interface <interface-name>  
    next  
    end  
end 
```

See BFD on page 653. 

# To show BFD neighbors:

```txt
get router {info | info6} bfd neighbor 
```

# To show BFD requests:

```txt
get router {info | info6} bfd requests 
```

# BFD and static routes

BFD for static routes allows you to configure routing failover based on remote path failure detection. BFD removes a static route from the routing table if the FortiGate can't reach the route's destination and returns the route to the routing table if the route's destination is restored. 

For example, you can add two static routes with BFD enabled. If one of the routes has a higher priority, all matching traffic uses that route. If BFD determines that the link to the gateway of the route with the higher priority is down, the higher priority route is removed from the routing table and all matching traffic uses the lower priority route. If the link to the gateway for the higher priority route comes back up, BFD adds the route back into the routing table and all matching traffic switches to use the higher priority route. 

You can configure BFD for IPv4 and IPv6 static routes. 

# To configure BFD for static routes:

```txt
config router {static | static6} edit <sequence-number> set bfd {enable | disable} set device <gateway-out-interface> next end 
```

# Example

The following example demonstrates the configuration of static routes between two FortiGates. There is a host behind FortiGate 2 with an IP address of 1.1.1.1. FortiGate 1 has multiple paths to reach the host. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/2945d197b617ac0d14fe06aaf017d9caf61303f28a1e819980b1a6a58fd81380.jpg)


# To configure static routes:

1. Configure FortiGate 1: 

```tcl
config system interface  
edit "port1"  
set vdom "root"  
set ip 10.180.6.237 255.255.240.0  
set allowaccess ping  
set bfd enable  
next  
end  
config router bfd  
config neighbor  
edit 10.180.4.136  
set interface "port1"  
next  
end  
end 
```

2. Configure FortiGate 2: 

```tcl
config system interface  
edit "port1"  
set vdom "root"  
set ip 10.180.4.136 255.255.240.0  
set allowaccess ping  
set bfd enable  
next  
end  
config router bfd  
config neighbor  
edit 10.180.6.237  
set interface "port1"  
next  
end  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/cd128b741d1b64424382f8639c592431c3715f6bf0e088b377b304c822f465b7.jpg)


config router bfd is not strictly required. BFD will work without statically defining the neighbor. 

# 3. Configure two static routes:

```tcl
config router static  
edit 2  
set dst 1.1.1.1 255.255.255.255  
set gateway 10.180.4.136  
set device "port1"  
set bfd enable  
next  
edit 3  
set dst 1.1.1.1 255.255.255.255  
set gateway 10.180.2.44  
set distance 20  
set device "port1"  
next  
end 
```

# 4. Confirm that BFD neighborship is established:

```txt
get router info bfd neighbor  
OurAddress NeighAddress State Interface LDesc/RDesc  
10.180.6.237 10.180.4.136 UP port1 1/1 
```

# 5. Review the active route in the routing table:

```txt
get router info routing-table all  
S 1.1.1.1/32 [10/0] via 10.180.4.136, port1  
C 10.180.0.0/20 is directly connected, port1 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/9fb52b962333cd887c5b50a09017716b3acef8587e8c598f18d9f72cba16a2c8.jpg)


The route with the lower distance is preferred in the routing table. 

If port1 on FortiGate 2 goes down or FortiGate 1 is unable to reach 10.180.4.126, the BFD neighborship will go down. 

```txt
get router info bfd neighbor  
OurAddress NeighAddress State Interface LDesc/RDesc  
10.180.6.237 10.180.4.136 DOWN port1 1/1 
```

With BFD neighborship down, the FortiGate is unable to reach 1.1.1.1/32 through gateway 10.180.4.136. The routing table will be updated so that the route through gateway 10.180.2.44 is active in the routing table. 

```txt
get router info routing-table all  
S 1.1.1.1/32 [20/0] via 10.180.2.44, port1  
C 10.180.0.0/20 is directly connected, port1 
```

BFD removes a static route from the routing table if the FortiGate cannot reach the route's destination. The static route will be returned to the routing table is the route's destination is restored. 

# BFD and OSPF

You can configure BFD for Open Shortest Path First (OSPF) on a FortiGate. FortiGate supports BFD for OSPF for both IPv4 and IPv6. BFD must be configured globally and per interface. 

# To configure BFD for OSPF:

```txt
config router {ospf | ospf6} set bfd {enable | disable} end 
```

# To enable BFD on a specific OSPF interface:

```tcl
config router {ospf | ospf6}  
set bfd enable  
config {ospf-interface | ospf6-interface}  
edit <ID>  
set bfd {global | enable | disable}  
set area-id <IP address>  
next  
end  
end 
```

If BFD is configured when OSPF is not, no BFD packets will be sent. When both BFD and OSFP are configured, the neighbors for both will be the same. Use the following commands to confirm that the neighbor IP addresses match: 

```txt
get router info ospf neighbor get router info bfd neighbor 
```

# BFD and BGP

While BGP can detect route failures, BFD can be configured to detect these failures more quickly, which allows for faster responses and improved convergence. This can be balanced with the bandwidth BFD uses in its frequent route checking. 

The config router bgp commands allow you to set the addresses of the neighbor units that are also running BFD. Both units must be configured with BFD in order to use it. 


To configure BFD for BGP:


```txt
config router bgp  
config neighbor  
edit <neighbor-IP-address>  
set bfd {enable | disable}  
next  
end  
end 
```

# BFD for Multihop paths

FortiGate BFD can support neighbors connected over multiple hops. When BFD is down, BGP sessions will be reset and will try to re-establish neighbor connection immediately. See BFD for multihop path for BGP on page 660 for more information. 


To configure BFD for multihop paths:


```tcl
config router {bfd | bfd6}  
config multihop-template  
edit <ID>  
set src <IP address/netmask>  
set dst <IP address/netmask>  
set bfd-desired-min-tx <integer>  
set bfd-required-min-rx <integer>  
set bfd-detect-mult <integer>  
set auth-mode {none | md5}  
set md5-key <password>  
next  
end  
end 
```

# BFD enabled BGP graceful restart

You can add a BFD enabled BGP neighbor as a static BFD neighbor using the following command. This example shows how to add a BFD neighbor with IP address 172.20.121.23 that is on the network connected to port4: 

```tcl
config router bfd  
config neighbor  
edit 172.20.121.23  
set port4  
next  
end  
end 
```

The FGCP supports graceful restart of BFD enabled BGP neighbors. The config router bfd command is needed as the BGP auto-start timer is 5 seconds. After HA failover, BGP on the new primary unit has to wait for 5 seconds to connect to its neighbors, and then register BFD requests after establishing the connections. With static BFD neighbors, BFD requests and sessions can be created as soon as possible after the failover. The get router info bfd requests command shows the BFD peer requests. 

A BFD session created for a static BFD neighbor/peer request will initialize its state as INIT instead of DOWN and its detection time as bfd-required-min-rx * bfd-detect-mult milliseconds. 

When a BFD control packet with nonzero your_discr is received, if no session can be found to match the your_discr, instead of discarding the packet, other fields in the packet, such as addressing information, are used to choose one session that was just initialized, with zero as its remote discriminator. 

When a BFD session in the up state receives a control packet with zero as your_discr and down as the state, the session will change its state to down, but will not notify this down event to BGP and/or other registered clients. 

# Troubleshooting BFD

You can troubleshoot BFD using the following commands: 

```tcl
get router {info | info6} bfd neighbor  
# get router {info | info6} bfd neighbor detail  
# get router {info | info6} bfd requests  
# diagnose sniffer packet any <filter> <sniffer count>  
# diagnose debug application bfdd <debug level>  
# diagnose debug enable 
```

For example: 

```txt
get router info bfd neighbor detail   
OurAddress NeighAddress State Interface LDesc/RDesc 10.56.242.195 10.56.242.129 UP port1 1/1   
Registered protocols: OSPF BGP 
```

The possible Registered protocols are: 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>static</td><td>static BFD</td></tr><tr><td>external</td><td>from routes other than existing routing protocol</td></tr><tr><td>BGP</td><td>from BGP protocol</td></tr><tr><td>OSPF</td><td>from OSPF protocol</td></tr><tr><td>pim-sm</td><td>from PIM sparse-mode protocol</td></tr></table>

# BFD for multihop path for BGP

In BFD, a FortiGate can support neighbors connected over multiple hops. When BFD is down, BGP sessions are reset and will try to immediately re-establish neighbor connections. Previously, BFD was only supported when two routers or FortiGates were directly connected on the same network. 

```txt
config router {bfd | bfd6}  
config multihop-template  
edit <ID>  
    set src <class_IP/netmask>  
    set dst <class_IP/netmask>  
    set bfd-desired-min-tx <integer>  
    set bfd-required-min-rx <integer>  
    set bfd-detect-mult <integer>  
    set auth-mode {none | md5}  
    set md5-key <password>  
    next  
end  
end 
```

<table><tr><td>src &lt;class_IP/netmask&gt;</td><td>Enter the source prefix.</td></tr><tr><td>dst &lt;class_IP/netmask&gt;</td><td>Enter the destination prefix.</td></tr><tr><td>bfd-desired-min-tx &lt;integer&gt;</td><td>Set the BFD desired minimal transmit interval, in milliseconds (100 - 30000, default = 250).</td></tr><tr><td>bfd-required-min-rx &lt;integer&gt;</td><td>Set the BFD required minimal transmit interval, in milliseconds (100 - 30000, default = 250).</td></tr><tr><td>bfd-detect-mult &lt;integer&gt;</td><td>Set the BFD detection multiplier (3 - 50, default = 3).</td></tr><tr><td>auth-mode {none | md5}</td><td>Set the authentication mode (none or meticulous MD5).</td></tr><tr><td>md5-key &lt;password&gt;</td><td>Enter the password.</td></tr></table>

# Example

This example includes IPv4 and IPv6 BFD neighbor configurations. The BFD neighbor is also a BGP neighbor that is in a different AS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/a6d6ad5c29574cb81a4c21096c746548ce9d10a4d365fc332b144437e0e7f4d9.jpg)


# To configure BFD with multihop BGP paths:

1. Enable BFD on all interfaces: 

```txt
config system settings set bfd enable end 
```

2. Enable BFD on port1 and ignore the global configuration: 

```txt
config system interface edit "port1" set bfd enable next end 
```

3. Configure the BGP neighbors: 

```txt
config router bgp  
set as 65412  
set router-id 1.1.1.1  
config neighbor  
edit "172.16.201.2"  
set bfd enable  
set ebgp-enforce-multihop enable  
set soft-reconfiguration enable  
set remote-as 65050  
next  
edit "2000:172:16:201::2"  
set bfd enable  
set ebgp-enforce-multihop enable  
set soft-reconfiguration enable  
set remote-as 65050  
next  
end  
end 
```

4. Configure the IPv4 BFD: 

```batch
config router bfd
config multihop-template
edit 1
set src 172.16.200.0 255.255.255.0
set dst 172.16.201.0 255.255.255.0
set auth-mode md5
set md5-key ****** 
```

```txt
end end 
```

5. Configure the IPv6 BFD: 

```txt
config router bfd6  
config multihop-template  
edit 1  
set src 2000:172:16:200::/64  
set dst 2000:172:16:201::/64  
next  
end  
end 
```

# Testing the connection

1. Verify the BFD status for IPv4 and IPv6: 

```python
get router info bfd requests  
BFD Peer Requests:  
    client types(ct in 0x): 01=external 02=static  
    04=oosph 08=bgp 10=pim-sm  
src=172.16.200.1 dst=172.16.201.2 ct=08 ifi=9 type=SM 
```

```txt
get router info bfd neighbor  
OurAddress NeighAddress State Interface LDesc/RDesc  
172.16.200.1 172.16.201.2 UP port1 5/3/M 
```

```txt
get router info6 bfd requests  
BFD Peer Requests:  
    client types(ct in 0x): 01=external 02=static  
    04=oosph 08=bgp 10=pim-sm  
src=2000:172:16:200::1  
dst=2000:172:16:201::2  
ct=08 ifi=9 type=SM 
```

```txt
get router info6 bfd neighbor   
OurAddress: 2000:172:16:200::1   
NeighAddress: 2000:172:16:201::2   
State: UP Interface: port1 Desc: 6/4 Multi-hop 
```

2. Verify the BGP status and the BGP routing table: 

```txt
get router info bgp summary  
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412  
BGP table version is 11  
3 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
172.16.201.2 4 65050 185 187 10 0 0 00:54:20 4 
```

2000:172:16:201::2 4 65050 159 160 10 0 0 00:54:24 4 

Total number of neighbors 2 

```txt
get router info routing-table bgp   
Routing table for VRF=0   
B 172.28.1.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:54:32   
B 172.28.2.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:54:32   
B 172.28.5.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:54:32   
B 172.28.6.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:54:32 
```

```txt
get router info6 bgp summary VRF 0 BGP router identifier 1.1.1.1, local AS number 65412 BGP table version is 8 3 BGP AS-PATH entries 0 BGP community entries Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd 172.16.201.2 4 65050 185 187 7 0 0 00:54:24 3 2000:172:16:201::2 4 65050 159 160 7 0 0 00:54:28 3 Total number of neighbors 2 
```

get router info6 routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 2000:172:28:1::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4, port1), 00:54:40   
B 2000:172:28:2::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4, port1), 00:54:40   
B 2000:172:28:3::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4, port1), 00:54:40 

3. Simulate a disruption to the BFD connection. The BFD neighbor is lost: 

```txt
get router info bfd neighbor OurAddress NeighAddress State Interface LDesc/RDesc 
```

# get router info6 bfd neighbor 

4. The BGP neighbor is reset, and the FortiGate attempts to re-establish a connection with the neighbor. The timers are reset once the neighbor connection is re-established: 

```csv
get router info bgp summary  
VRF 0 BGP router identifier 1.1.1.1, local AS number 65412  
BGP table version is 12  
4 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
172.16.201.2 4 65050 189 192 11 0 0 00:00:11 4  
2000:172:16:201::2 4 65050 165 167 12 0 0 00:00:08 4 
```


Total number of neighbors 2


```txt
get router info6 bgp summary VRF 0 BGP router identifier 1.1.1.1, local AS number 65412 BGP table version is 10 4 BGP AS-PATH entries 0 BGP community entries Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd 172.16.201.2 4 65050 189 192 8 0 0 00:00:15 3 2000:172:16:201::2 4 65050 165 167 9 0 0 00:00:12 3 Total number of neighbors 2 
```

5. The BGP routes are learned again, and there are new timers in the route tables: 

```txt
get router info routing-table bgp   
Routing table for VRF=0   
B 172.28.1.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:00:15   
B 172.28.2.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:00:15   
B 172.28.5.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:00:15   
B 172.28.6.0/24 [20/0] via 172.16.201.2 (recursive via 172.16.200.4, port1), 00:00:15 
```

get router info6 routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 2000:172:28:1::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4, port1), 00:00:13   
B 2000:172:28:2::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4, port1), 00:00:13   
B 2000:172:28:3::/64 [20/0] via 2000:172:16:201::2 (recursive via 2000:172:16:200::4, port1), 00:00:13 

# Routing objects

The following objects can be configured from the Network $>$ Routing Objects page: 

l Route maps on page 664 

l Access lists on page 668 

l Prefix lists on page 670 

l AS path lists on page 673 

l Community lists on page 674 

# Route maps

Route maps are a powerful tool to apply custom actions to dynamic routing protocols based on specific conditions. They are used primarily in BGP to manipulate routes advertised by the FortiGate (route-mapout) or received routes from other BGP routers (route-map-in). 

Route maps can be used in OSPF for conditional default-information-originate, filtering external routes, or matching specific routes for redistribution. Similarly, route maps can be used by RIP to match routes for redistribution. 

A route map may have multiple rules that are processed in the ascending order of their rule ID numbers. The rule ID number determines the order of evaluation, where each rule has an action to permit or deny. If the action is not set, the default action is to permit. 

When new are added to an existing route map, they may be shown at the end of the configuration list, regardless of their assigned rule ID. This visual arrangement does not impact functionality; FortiOS processes the rules according to their numerical IDs, and not their position in the route map configuration. For example, if a new rule with ID 15 is added to a route map that already contains rules with IDs 10, 20, 30, and 40, the new rule might appear at the bottom of the list in the configuration. Despite this placement, FortiOS will process the rules in the ascending order of Rule ID number: 10, 15, 20, 30, then 40. 

To enhance readability and maintain an organized configuration, it is recommended to arrange the rules sequentially by their IDs. This can be achieved by deleting and re-adding the rules in the desired order during a maintenance window to avoid traffic disruption. Alternatively, using a text editor to reorder the rules before applying them to the FortiOS configuration can streamline this process. 

The rules have criteria for matching a route based on various attributes, or setting attributes based on a matched route. For example, a route map can be used to match BGP routes with a certain community string, and then set an AS path to the matching route. This can be applied to a BGP neighbor by configuring the route map in the settings for that neighbor. 


To configure a route map that matches criteria based on other routing objects:


```tcl
config router route-map  
edit <name>  
config rule  
edit <id>  
set action {permit | deny}  
set match-as-path <string>  
set match-community <string>  
set match-ip-address <string>  
set match-ip6-address <string>  
set match-ip-nexthop <string>  
set match-ip6-nexthop <string>  
next  
end  
next 
```

```txt
match-as-path <string> Match a BGP AS path list.   
match-community <string> Match a BGP community list.   
match-ip-address <string> Match an IPv4 address permitted by access-list or prefix-list.   
match-ip6-address <string> Match an IPv6 address permitted by access-list6 or prefix-list6.   
match-ip-nexthop <string> Match a next hop IPv4 address passed by access-list or prefix-list.   
match-ip6-nexthop <string> Match a next hop IPv6 address passed by access-list6 or prefix-list6. 
```

Route maps can be used by various routing protocols, such as RIP, OSPF, and BGP. 


To use a route map with RIP:


```txt
config router rip  
config redistribute  
edit <name>  
set routemap <string>  
next  
end  
end 
```


To use a route map with OSPF:


```txt
config router ospf set default-information-route-map <string> set distribute-route-map-in <string> config redistribute <string> set routemap <string> end end   
default-information-route- map <string> Enter the default information route map.   
distribute-route-map-in <string> Enter the route map to filter incoming external routes.   
redistribute <string> Configure the redistribute protocol. 
```


To use a route map with BGP:


```txt
config router bgp   
config neighbor   
edit <ip> set route-map-in string> set route-map-in6 string> set route-map-in-vpv4 string> set route-map-out string> set route-map-out-preferable string> set route-map-out6 string> set route-map-out-vpv4 string> set route-map-out-vpv4-preferable string> next   
end   
config network edit id> set prefix IP/netmask> set route-map string> next 
```

```txt
end config redistribute <string> set route-map <string> end end   
route-map-in <string> Enter the IPv4 inbound route map filter.   
route-map-in6 <string> Enter the IPv6 inbound route map filter.   
route-map-in-vpvv4 <string> Enter the VPNv4 inbound route map filter.   
route-map-out <string> Enter the IPv4 outbound route map filter.   
route-map-out-preferable <string> Enter the IPv4 outbound route map filter if the peer is preferred.   
route-map-out6 <string> Enter the IPv6 outbound route map filter.   
route-map-out6-preferable <string> Enter the IPv6 outbound route map filter if the peer is preferred.   
route-map-out-vpvv4 <string> Enter the VPNv4 outbound route map filter.   
route-map-out-vpvv4- preferable <string> Enter the VPNv4 outbound route map filter if the peer is preferred.   
route-map <string> Enter the route map to modify the generated route.   
redistribute <string> Configure the redistribute protocol. 
```


To use a route map with BGP conditional advertisement:


```txt
config router bgp set as AS_number> config neighbor edit ip> set remote-as AS_number> config conditional-advertise edit <advertisement-routemap> set condition-routemap [name1], [name2], ... set condition-type {exist | non-exist} next end next end end Edit the advertising route map.   
<advertisement-routemap> Edit the advertising route map.   
condition-routemap [name1], Enter the list of conditional route maps. <name2>, ... 
```

# Access lists

Access lists are simple lists used for filtering routes based on a prefix consisting of an IPv4 or IPv6 address and netmask. 


To configure an IPv4 access list:


```txt
config router access-list edit <name> config rule edit <id> set action {permit | deny} set prefix <IPv4_address> set wildcard <wildcard_filter> set exact-match {enable | disable} next end next end 
```


To configure an IPv6 access list:


```txt
config router access-list6  
edit <name>  
    config rule  
    edit <id>  
    set action {permit | deny}  
    set prefix <IPv6_address>  
    set exact-match {enable | disable}  
    next  
    end  
    next  
end 
```

In RIP, an access list can be used in the distribute-list setting to filter received or advertised routes, or in an offset-list to offset the hop count metric for a specific prefix. 


To use an access list in RIP:


```txt
config router rip
    config distribute-list
    edit <id>
        set direction {in | out}
    set hostname <string>
    next
end
config offset-list
    edit <id>
        set direction {in | out}
    set access-list <string> 
```

```txt
set offset <integer>   
next   
end   
end 
```

In OSPF, an access list can be used in the distribute-list-in setting to act as a filter to prevent a certain route from being inserted into the routing table. An access list can also be used in the distribute-list to filter the routes that can be distributed from other protocols. 

# To use an access list in OSPF:

```txt
config router ospf
set distribute-list-in <string>
config distribute-list
edit <id>
set access-list <string>
set protocol {connected | static | rip}
next
end
end 
```

In BGP, an access list can be used to filter updates from a neighbor or to a neighbor. 

# To use an access list in BGP:

```txt
config router bgp
config neighbor
edit <ip>
    set distribute-list-in <string>
    set distribute-list-in6 <string>
    set distribute-list-in-vpv4 <string>
    set distribute-list-out <string>
    set distribute-list-out6 <string>
    set distribute-list-out-vpv4 <string>
    next
end
end 
```

```txt
distribute-list-in-vpnv4 <string> Enter the filter for VPNv4 updates from this neighbor.
distribute-list-out <string> Enter the filter for IPv4 updates to this neighbor.
distribute-list-out6 <string> Enter the filter for IPv6 updates to this neighbor.
distribute-list-out-vpnv4 <string> Enter the filter for VPNv4 updates to this neighbor. 
```

In a route map, an access list can be used to match IP addresses and next hops. 


To use an access list in a route map:


```txt
config router route-map edit <name> config rule edit <id> set match-ip-address <string> set match-ip6-address <string> set match-ip-nexthop <string> set match-ip6-nexthop <string> next end next end 
```

# Prefix lists

Similar to access lists, prefix lists are simple lists used for filtering routes based on a prefix consisting of an IPv4 or IPv6 address and netmask, but they use settings to specify the minimum (ge, greater than or equal) and maximum (le, less than or equal) prefix length to be matched. For example, a prefix of 10.0.0.0/8 with a ge of 16 will match anything in the 10.0.0.0/8 network with /16 or above; 10.10.0.0/16 will match, and 10.10.0.0/12 will not match. 


To configure an IPv4 prefix list:


```twig
config router prefix-list edit "prefix-list1" config rule edit 1 set action {permit | deny} set prefix <IPv4_address> 
```

```txt
set ge <integer> set le <integer> next end next end 
```


To configure an IPv6 prefix list:


```txt
config router prefix-list6  
edit "prefix-list-IPv6"  
config rule  
edit 1  
set action {permit | deny}  
set prefix6 <IPv6_address>  
set ge <integer>  
set le <integer>  
next  
end  
next  
end 
```

In RIP, an prefix list can be used in the distribute-list setting to filter received or advertised routes. 


To use a prefix list in RIP:


```txt
config router rip  
    config distribute-list  
    edit <id>  
    set hostname <string>  
    next  
    end  
end 
```

```txt
string> Enter the distribute access or prefix list name. 
```

In OSPF, a prefix list can be used in the distribute-list-in setting to act as a filter to prevent a certain route from being inserted into the routing table. 


To use a prefix list in OSPF:


```txt
config router ospf
set distribute-list-in <string>
end 
```

```txt
distribute-list-in <string> Enter the filter for incoming routes. 
```

In BGP, a prefix list can be used to filter updates from a neighbor or to a neighbor. 


To use a prefix list in BGP:


```txt
config router bgp config neighbor edit <ip> set prefix-list-in <string> set prefix-list-in6 <string> set prefix-list-in-vpvv4 <string> set prefix-list-out <string> set prefix-list-out6 <string> set prefix-list-out-vpvv4 <string> next end end   
prefix-list-in <string> Enter the IPv4 inbound filter for updates from this neighbor.   
prefix-list-in6 <string> Enter the IPv6 inbound filter for updates from this neighbor.   
prefix-list-in-vpv4 <string> Enter the inbound filter for VPNv4 updates from this neighbor.   
prefix-list-out <string> Enter the IPv4 outbound filter for updates to this neighbor.   
prefix-list-out6 <string> Enter the IPv6 outbound filter for updates to this neighbor.   
prefix-list-out-vpv4 <string> Enter the outbound filter for VPNv4 updates to this neighbor. 
```

In a route map, a prefix list can be used to match IP addresses and next hops. 


To use a prefix list in a route map:


```txt
config router route-map edit <name> config rule edit <id> set match-ip-address <string> set match-ip6-address <string> set match-ip-nexthop <string> set match-ip6-nexthop <string> next end next end 
```

# AS path lists

AS path lists use regular expressions to compare and match the AS_PATH attribute for a BGP route. They can be used to filter inbound or outbound routes from a BGP neighbor, or as matching criteria in a route map to match an AS_PATH in a BGP route. 

# To configure an AS path list:

```txt
config router aspath-list edit <name> config rule edit <id> set action {deny | permit} set regex <string> next end next end 
```

# To use an AS path list in BGP:

```txt
config router bgp  
config neighbor  
edit <ip>  
    set filter-list-in <string>  
    set filter-list-in6 <string>  
    set filter-list-out <string>  
    set filter-list-out6 <string>  
    next  
end  
end 
```

```txt
filter-list-in <string> Enter the BGP filter for IPv4 inbound routes.   
filter-list-in6 <string> Enter the BGP filter for IPv6 inbound routes.   
filter-list-out <string> Enter the BGP filter for IPv4 outbound routes.   
filter-list-out6 <string> Enter the BGP filter for IPv6 outbound routes. 
```

# To use an AS path list in a route map:

```txt
config router route-map  
edit <name>  
    config rule  
    edit <id>  
    set match-as-path <string>  
    next  
end 
```

```txt
next end 
```

```txt
match-as-path <string> 
```

```txt
Match a BGP AS path list. 
```

# Community lists

Community lists provide a means to filter BGP routes using a community string. They can be applied in a route map to match routes that have the community string defined in the community list. 


To configure a community list:


```typescript
config router community-list edit <name> set type {standard | expanded} config rule edit <id> set action {deny | permit} set regex <string> set match <string> next end next end 
```


To use a community list in a route map to match a BGP community:


```txt
config router route-map edit <name> config rule edit <id> set match-community <string> next end next end 
```

```txt
match-community <string> Match a BGP community list. 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/b3c30be75992a1d1590ed52803a643f0ddd9bfa79bc8564c013d8f9dd308ff3f.jpg)


In an SD-WAN deployment, a remote BGP router or spoke may communicate a preferred interface or path to route traffic using a community string. See Using BGP tags with SD-WAN rules on page 1346 and Controlling traffic with BGP route mapping and service rules on page 1352 for examples. 

# Multicast

The following topics include information about multicast: 

l Multicast routing and PIM support on page 675 

l Configuring multicast forwarding on page 678 

l Using IPS inspection for multicast UDP traffic on page 685 

l Including denied multicast sessions in the session table on page 688 

# Multicast routing and PIM support

Multicasting (also called IP multicasting) consists of using a single multicast source to send data to many receivers. Multicasting can be used to send data to many receivers simultaneously while conserving bandwidth and reducing network traffic. Multicasting can be used for one-way delivery of media streams to multiple receivers and for one-way data transmission for news feeds, financial information, and so on. Many dynamic routing protocols such as RIPv2, OSPF, and EIGRP use multicasting to share hello packets and routing information. 

A FortiGate can operate as a Protocol Independent Multicast (PIM) version 2 router. FortiGates support PIM sparse mode (RFC 4601) and PIM dense mode (RFC 3973), and can service multicast servers or receivers on the network segment to which a FortiGate interface is connected. Groups are supported in the PIM join/prune messages. Multicast routing is not supported in transparent mode. 

To support PIM communications, the sending and receiving applications, and all connecting PIM routers in between, must be enabled with PIM version 2. PIM can use static routes, RIP, OSPF, or BGP to forward multicast packets to their destinations. To enable source-to-destination packet delivery, sparse mode or dense mode must be enabled on the PIM router interfaces. Sparse mode routers cannot send multicast messages to dense mode routers. If the FortiGate is located between a source and a PIM router, between two PIM routers, or is connected directly to a receiver, you must manually create a multicast policy to pass encapsulated (multicast) packets or decapsulated data (IP traffic) between the source and destination. 

# PIM domains

A PIM domain is a logical area comprising a number of contiguous networks. The domain contains at least one bootstrap router (BSR), and if sparse mode is enabled, a number of rendezvous points (RPs) and designated routers (DRs). When PIM is enabled, the FortiGate can perform any of these functions at any time as configured. 

A PIM domain can be configured in the GUI by going to Network $>$ Multicast, or in the CLI using config router multicast. Note that PIM version 2 must be enabled on all participating routers between the source and receivers. Use config router multicast to set the global operating parameters. 

When PIM is enabled, the FortiGate allocates memory to manage mapping information. The FortiGate communicates with neighboring PIM routers to acquire mapping information and, if required, processes the multicast traffic associated with specific multicast groups. 

Instead of sending multiple copies of generated IP traffic to more than one specific IP destination address, PIM-enabled routers encapsulate the data and use a Class D multicast group address (224.0.0.0 to 

239.255.255.255) to forward multicast packets to multiple destinations. A single stream of data can be sent because one destination address is used. Client applications receive multicast data by requesting that the traffic destined for a certain multicast group address be delivered to them. 

# PIM support for virtual routing and forwarding (VRF)

PIM supports all VRFs and is aware of IPv4 multicast routing and forwarding over a single overlay, enhancing network scalability and flexibility compared to the previous VRF 0-only support. See Virtual routing and forwarding on page 714 for more information. 

Per-VRF commands are included for multicast routing or it can be configured in Network $>$ Multicast. 

# To configure VRF settings for multicast routing in the CLI:

```tcl
config router multicast
config pim-sm-global-vrf
edit <vrf>
set bsr-candidate {enable | disable}
set bsr-interface <interface>
set bsr-priority <0-255, default = 0>
set bsr hash <0-32, default = 10>
set bsr-allow-quick-refresh {enable | disable}
set cisco-crp-prefix {enable | disable}
config rp-address
edit <id>
set ip-address <RP router IP address>
set group <access list name>
next
end
next
end 
```

VRF support is also included in the following diagnose, get, and execute commands: 

```txt
diagnose ip multicast mfc-add   
diagnose ip multicast mfc-del   
diagnose vpn mr|mr6 add   
diagnose vpn mr|mr6 del   
get router info multicast igmp groups   
get router info multicast igmp groups-detail   
get router info multicast table   
get router info multicast table-count   
get router info multicast pim sparse-mode bsr-info   
get router info multicast pim sparse-mode rp-mapping   
get router info multicast pim sparse-mode next-hop   
get router info multicast pim sparse-mode table   
execute mrouter clear multicast-routes   
execute mrouter clear sparse-mode-bsr   
execute mrouter clear sparse-routes   
execute mrouter clear statistics 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/b2b5f70ad685e11572add6192b53dd52652f3559d02fa09af51b3d646b3eddd6.jpg)


NPU offloading of VRF multicast traffic on a dynamic IPsec tunnel is not supported. 

# To configure VRF settings for multicast routing in the GUI:

1. Go to Network $>$ Multicast. 

2. Enable Multicast routing if you are configuring multicast for the first time in the GUI. 

3. Under VRF multicast routing, click Create new. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/fecff2e4326009125c20ffa8ce2b721003026c0dd31538dbfdccc80c8f34d0f0.jpg)


4. Configure the settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/c2a3a153fe3635572f0baf66f56f10584bfdd2f31863ea0a505e1b7ae43b72b4.jpg)


5. Click OK. 

6. Click Apply. 

# Example

This example uses the following topology: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/489050d47afe7c90e6097b76e43ca7e01d504ec69309ba2a9185a88ff3e355c3.jpg)


In this example, the multicast server: 

l Sends out multicast traffic 225.1.1.1 from 22.1.1.22 in VRF1. 

l Sends out multicast traffic 225.1.1.2 from 22.1.1.55 in VRF2. 

# To verify VRF in IPv4 multicast routing:

# 1. Review the sniffer information:

l The VRF1 client can receive 225.1.1.1 and cannot receive 225.1.1.2: 

```txt
24.872130 vd33-vlan33 in 22.1.1.22 -> 225.1.1.1: icmp: echo request  
25.872117 vd3-vlan33 out 22.1.1.22 -> 225.1.1.1: icmp: echo request  
25.872123 vd33-vlan33 in 22.1.1.22 -> 225.1.1.1: icmp: echo request  
26.872131 vd3-vlan33 out 22.1.1.22 -> 225.1.1.1: icmp: echo request  
26.872137 vd33-vlan33 in 22.1.1.22 -> 225.1.1.1: icmp: echo request 
```

l The VRF2 client can receive 225.1.1.2 and cannot receive 225.1.1.1: 

```txt
4.320988 vd3-vlan331 out 22.1.1.55 -> 225.1.1.2: icmp: echo request  
4.320996 vd4-vlan331 in 22.1.1.55 -> 225.1.1.2: icmp: echo request  
5.320703 vd3-vlan331 out 22.1.1.55 -> 225.1.1.2: icmp: echo request  
5.320717 vd4-vlan331 in 22.1.1.55 -> 225.1.1.2: icmp: echo request  
6.320671 vd3-vlan331 out 22.1.1.55 -> 225.1.1.2: icmp: echo request  
6.320678 vd4-vlan331 in 22.1.1.55 -> 225.1.1.2: icmp: echo request 
```

# 2. Review the group information:

```txt
get router info multicast igmp groups IGMP Connected Group Membership 
```

VRF Group Address    Interface 

1   225.1.1.1 vd3-vlan33 

2   225.1.1.2 vd3-vlan331 

Uptime   Expires Last Reporter 

00:15:16 stopped(static)  0.0.0.0 

00:14:49 stopped(static)  0.0.0.0 

# Configuring multicast forwarding

There is sometimes confusion between the terms forwarding and routing. These two functions should not take place at the same time. Multicast forwarding should be enabled when the FortiGate is in NAT mode and you want to forward multicast packets between multicast routers and receivers. However, this function should not be enabled when the FortiGate itself is operating as a multicast router, or has an applicable routing protocol that uses multicast. 

Multicast forwarding is not supported on enhanced MAC VLAN interfaces. To use multicast with enhanced MAC VLAN interfaces, use PIM (Multicast routing and PIM support on page 675). 

There are two steps to configure multicast forwarding: 

1. Enabling multicast forwarding on page 679 

2. Configuring multicast policies on page 680 

# Enabling multicast forwarding

Multicast forwarding is enabled by default. If a FortiGate is operating in transparent mode, adding a multicast policy enables multicast forwarding. In NAT mode you must use the multicast-forward setting to enable or disable multicast forwarding. 

# Multicast forwarding in NAT mode

When multicast-forward is enabled, the FortiGate forwards any multicast IP packets in which the TTL is 2 or higher to all interfaces and VLAN interfaces, except the receiving interface. The TTL in the IP header will be reduced by 1. Even though the multicast packets are forwarded to all interfaces, you must add multicast policies to allow multicast packets through the FortiGate. 


To enable multicast forwarding in NAT mode:


```txt
config system settings set multicast-forward enable end 
```

# Prevent the TTL for forwarded packets from being changed

You can use the multicast-ttl-notchange option so that the FortiGate does not increase the TTL value for forwarded multicast packets. Use this option only if packets are expiring before reaching the multicast router. 


To prevent the TTL for forwarded packets from being changed:


```txt
config system settings set multicast-ttl-notchange enable end 
```

# Disable multicast traffic from passing through the FortiGate without a policy check in transparent mode

In transparent mode, the FortiGate does not forward frames with multicast destination addresses. The FortiGate should not interfere with the multicast traffic used by routing protocols, streaming media, or other multicast communication. To avoid any issues during transmission, you can disable multicast-skip-policy and configure multicast security policies. 

To disable multicast traffic from passing through the FortiGate without a policy check in transparent mode: 

```txt
config system settings set multicast-skip-policy disable end 
```

# Configuring multicast policies

Multicast packets require multicast policies to allow packets to pass from one interface to another. Similar to firewall policies, in a multicast policy you specify the source and destination interfaces, and the allowed address ranges for the source and destination addresses of the packets. You can also use multicast policies to configure source NAT and destination NAT for multicast packets. 

Keep the following in mind when configuring multicast policies: 

l The matched forwarded (outgoing) IP multicast source IP address is changed to the configured IP address. 

l The snat setting is optional. Use it when SNAT is needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/c1d0dba1d5090cd38a61aa9e853ccde3aaf9ef60401a2ac9621e089bb06a6d05.jpg)


IPv4 and IPv6 multicast policies can be configured in the GUI. Go to System > Feature Visibility, and enable Multicast Policy and IPv6. 

# Sample basic policy

In this basic policy, multicast packets received on an interface are flooded unconditionally to all interfaces on the forwarding domain, except the incoming interface. 

The destination address (dstaddr) is a multicast address object. The all option corresponds to all multicast addresses in the range 224.0.0.0-239.255.255.255. 

# To configure the multicast policy in the CLI:

```txt
config firewallmulticast-policy edit1 setname"basic" setsrcintf"any" setdstintf"any" setsrcaddr"all" setdstaddr"all" next   
end 
```

# To configure the multicast policy in the GUI:

1. Go to Policy & Objects $>$ Multicast Policy an click Create New. 

2. Enter the required information: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/54cf3ccc0335e1f8a5e3bb81403dae22ed15f1ea369de468f0af8f8b46952c30.jpg)


3. Click OK. 

# Sample policy with specific source and destination interfaces

This multicast policy only applies to the source port wan1 and the destination port internal. 

# To configure the multicast policy in the CLI:

```txt
config firewallmulticast-policy edit1 setname"SrcDst" set srcintf"wan1" set dstintf"internal" set srcaddr"all" set dstaddr"all" next   
end 
```

# To configure the multicast policy in the GUI:

1. Go to Policy & Objects $>$ Multicast Policy an click Create New. 

2. Enter the required information: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/b03cb841bff45fddfac5dad42c8b2adf966715c67ef9d6c84fefaf39d303d71c.jpg)


3. Click OK. 

# Sample policy with specific source address object

In this policy, packets are allowed to flow from wan1 to internal, and sourced by the address 172.20.120.129, which is represented by the example_addr-1 address object. 

# To configure the multicast policy in the CLI:

```ruby
config firewallmulticast-policy edit1 setname"SrcAdd" set srcintf"wan1" set dstintf"internal" set srcaddr"example_addr-1" set dstaddr"all" next   
end 
```

# To configure the multicast policy in the GUI:

1. Go to Policy & Objects $>$ Multicast Policy an click Create New. 

2. Enter the required information: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/12479c627ac601b759334c7a038d179f3ca7317393df2b90779f7926fb438ccb.jpg)


3. Click OK. 

# Sample detailed policy

This policy accepts multicast packets that are sent from a PC with IP address 192.168.5.18 to destination address range 239.168.4.0-255. The policy allows the multicast packets to enter the internal interface and then exit the external interface. When the packets leave the external interface, their source address is translated to 192.168.18.10. 

```txt
config firewalladdress edit"192.168.5.18" set subnet 192.168.5.18 255.255.255.255 next   
end 
```

```txt
config firewallmulticast-address edit"239.168.4.0" set start-ip 239.168.4.0 set end-ip 239.168.4.255 next   
end 
```

```txt
config firewallmulticast-policy edit1 setsrcintf"internal" setdstintf"external" setsrcaddr"192.168.5.18" setdstaddr"239.168.4.0" set snat enable 
```

```batch
set snat-ip 192.168.18.10 next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/ca55c4341326733b7af1cb215e1e1c34db582a2ce2b98d70ae120a7652a103e3.jpg)


To configure multicast policies in the GUI, enable Multicast Policy in System $>$ Feature Visibility. 

# Using multi-VDOM mode

When using multi-VDOM mode, it is important to avoid causing a multicast network loop by creating an allto-all multicast policy. By default, on models that support NPU virtual links, changing the vdom-mode to multi-vdom will create a pair of npu0_vlink0 and npu0_vlink1 interfaces in the same root VDOM. By virtue of the all-to-all multicast policy and the fact the npu0_vlink interfaces are virtually connected, it forms a multicast network loop. 

Therefore, when using multi-VDOM mode: 

1. Ensure there is no existing all-to-all multicast policy before changing to multi-VDOM mode. 

2. If an all-to-all multicast policy must be defined, ensure that no two connected interfaces (such as npu0_vlink0 and npu0_vlink1) belong in the same VDOM. 


This configuration will result in a multicast loop:


```txt
config system global set vdom-mode multi-vdom   
end   
config firewall1 multicast-policy edit 1 set logtraffic enable set srcintf"any" set dstintf"any" set srcaddr "all" set dstaddr "all" next   
end   
show system interface   
config system interface edit "npu0_vlink0" set vdom "root" set type physical next edit "npu0_vlink1" set vdom "root" set type physical next   
end 
```

# Using IPS inspection for multicast UDP traffic

IPS inspection can be applied for multicast UDP traffic in multicast firewall policies. 

```txt
config firewall {multicast-policy | multicast-policy6}
edit <id>
    set utm-status {enable | disable}
    set ips-sensor <name>
    set logtraffic {all | utm | disable}
    next
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/5717345f2fb3be35a5f7bac67789e1602775615cfcc58fd994bf44f3718e0470.jpg)


IPv4 and IPv6 multicast policies can be configured in the GUI. Go to System > Feature Visibility, and enable Multicast Policy and IPv6. 

The multicast policy dialog page (Policy & Objects $>$ Multicast Policy) includes a Security Profiles section where you can enable IPS and apply an IPS profile. 

Create New Policy 

Nal 

me 

mc 

ast 

-ips 

# Example

In this example, an IPv4 multicast policy is configured with IPS inspection enabled. Multicast UDP traffic that contains IPS attacks is detected and blocked. A custom IPS signature is created with an infected EICAR pattern for the UDP protocol. 

# To use IPS inspection for multicast UDP traffic:

1. Configure the IPS custom signature: 

```txt
config ips custom
edit "meicar"
set signature "F-SBID( --name \"meicar\"; --attack_id 9999; --protocol udp; --severity
medium; --default_action clear_session; --pattern \"$EICAR-STANDARD-ANTIVIRUS-TEST-FILE\";)"
set protocol UDP
set log disable
set action block
next
end 
```

2. Configure the IPS sensor: 

```txt
configips sensor edit"test-meicar-1" configentries edit 1 set rule9999 setstatus enable set action block next end next 
```

3. Configure the multicast policy: 

```txt
config firewall multicast-policy edit 1 set srcintf "port38" set dstintf "port37" set srcaddr "all" set dstaddr "all" set utm-status enable set ips-sensor "test-meicar-1" next end 
```

4. Add the server to the multicast group 239.1.1.10 and join it using a terminal: 

```txt
fosqa@ips_pc5:\~$iperf -s -u -B 239.1.1.10 -i 1   
Server listening on UDP port 5001   
Binding to local address 239.1.1.10   
Joining multicast group 239.1.1.10   
Receiving 1470 byte datagrams   
UDP buffer size: 208 KByte (default)   
[3]local 239.1.1.10 port 5001 connected with 10.1.100.11 port 52972 
```

5. From a terminal on the client, send multicast UDP traffic with the EICAR file: 

```txt
root@PC01:\~#iperf-c239.1.1.10-u-T3-t20-i1-Feicar   
Client connecting to 239.1.1.10, UDP port 5001   
Sending 1470 byte datagrams, IPG target: 11215.21 us (kalman adjust)   
Setting multicast TTL to 3   
UDP buffer size: 208 KByte (default)   
[4] local 10.1.100.11 port 33383 connected with 239.1.1.10 port 5001 [ID] Interval Transfer Bandwidth [4] 0.0-0.0 sec 1.44 KBytes 1.03 Mbits/sec [4] Sent 1 datagrams 
```

The traffic will be blocked, and the server will not be able to receive the packets. 

6. Verify that the traffic is blocked. 

a. Verify the IPS event log: 

```html
execute log filter category 4 # execute log display 1 logs found. 1 logs returned. 1: date=2023-11-01 time=17:01:43 eventtime=1698883303178500916 tz=-0700" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="vd1" severity="medium" srcip=10.1.100.11 srccountry="Reserved" dstip=239.1.1.10 dstcountry="Reserved" srcintf="port38" srcintfrole="undefined" dstintf="port37" dstintfrole="undefined" sessionid=18 action="dropped" proto=17 service="udp/5001" policyid=1 poluuid="09bdd086-78e2-51ee-1d61-0955f9046b53" policytype="multicast-policy" attack="meicar" srcport=52673 dstport=5001 direction="outgoing" attackid=9999 profile="test-meicar-1" incidentserialno=245366798 msg="custom: meicar" crscore=10 craction=16384 crlevel="medium" 
```

b. Verify the IPS traffic log: 

```html
execute log filter category 0 # execute log display 1 logs found. 1 logs returned. 1: date=2023-11-01 time=17:04:39 eventtime=1698883474200006380 tz=-0700" logid="0002000012" type="traffic" subtype="multicast" level="notice" vd="vd1" srcip=10.1.100.11 srcport=52673 srcinf="port38" srcinfrole="undefined" dstip=239.1.1.10 dstport=5001 dstinf="port37" dstinfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=18 proto=17 action="accept" policyid=1 policytype="multicast-policy" poluuid="09bdd086-78e2-51ee-1d61-0955f9046b53" policyname="mcast-ips" service="udp/5001" trandisp="noop" duration=180 sentbyte=2996 rcvbyte=0 sentpkt=2 rcvdpkt=0 appcat="unscanned" utmref=0-266 
```

c. Verify the multicast session list: 

```txt
# diagnose sys mcast-session list  
session info: id=19 vfv=1 proto=17 10.1.100.11.56538->239.1.1.10.5001 
```

```ini
used=2 path=1 duration=2 expire=177 indev=10  
state=00000000:  
session-npu-info: ipid/vlifid=0/0 vlanid/vtag_in=0/0 in_npuid=0 tae_index=0 qid=0 fwd_map=0x0000000  
path: log ndr policy=1, outdev=9, tos=0xff  
Total 1 sessions 
```

# Including denied multicast sessions in the session table

Sessions can be created for denied multicast traffic, enabling subsequent packets to be directly matched and dropped, reducing CPU usage and improving performance. 

# To configure denied multicast session inclusion:

```txt
config system setting
    set ses-denied-multicast-traffic {disable | enable} 
```

<table><tr><td>Value</td><td>Description</td></tr><tr><td>disable</td><td>Do not add denied multicast sessions to the session table (default).</td></tr><tr><td>enable</td><td>Include denied multicast sessions in the session table.</td></tr></table>

# Example

In this example, denied multicast sessions are included in the session table of the VDOM. A deny multicast policy is created and a packet is then sent that hits the policy. Checking the multicast session list shows that a denied multicast session is created. 

# To configure and test including denied multicast sessions:

1. Enable including denied multicast sessions: 

```txt
config system setting set ses-denied-multicast-traffic enable end 
```

2. Create a deny multicast policy in the multicast policy table: 

```txt
config firewall multicast-policy edit 1 set name "Deny_Multicast_Policy" set srcintf "port1" set dstintf "port3" set srcaddr "172-16-200-0" set dstaddr "230-0-0-1" set action deny set logtraffic all 
```

```txt
set auto-asic-offload disable next end 
```

3. Send packets to hit the deny multicast policy then check the multicast session list. The second session shown is the denied multicast session: 

```txt
# diagnose sys mcast-session list  
session info: id=259vf=1 proto=17 172.16.200.55.34896->230.0.0.10.7878  
used=2 path=1 duration=8 expire=174 indev=9 pkts=4 bytes=2160  
state=00000000:  
session-npu-info: ipid/vlifid=0/0 vlanid/vtag_in=0/0 in_npuid=0 tae_index=0 qid=0 fwd_map=0x0000000  
path: log npu-deny policy=2, outdev=11, tos=0xff  
session info: id=260vf=1 proto=17 172.16.200.55.33488->230.0.0.1.7878  
used=2 path=0 duration=6 expire=177 indev=9 pkts=5 bytes=2700  
state=00000200: deny  
session-npu-info: ipid/vlifid=0/0 vlanid/vtag_in=0/0 in_npuid=0 tae_index=0 qid=0 fwd_map=0x0000000  
Total 2 sessions 
```

# FortiExtender

Two configuration modes are available on FortiGate for FortiExtender integration: WAN extension mode and LAN extension mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/44a067aab2edf799d898a1e027cccbd2d196da2ebf53d5023f4802c6c0361259.jpg)


For information about configuring FortiExtender, see the FortiExtender Admin Guide (FGT-Managed) and Admin Guide (Standalone). 

# WAN extension mode

In WAN extension mode, the FortiExtender works as an extended WAN interface in IP pass-through mode. The FortiGate manages FortiExtender over the CAPWAP protocol in IP pass-through mode, and is integrated into FortiOS as a manageable interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/89e732c52b6abaa3c3130d202c3e47737a75b7dbccd9ab43fe6b4b8f265814e9.jpg)


Sample configurations in WAN extension mode could include connecting a FortiExtender to two FortiGates in HA active-passive mode, or connecting two FortiExtenders to two FortiGates in HA active-active mode to provide dual active redundancy for wireless WAN access. 

For more information, see FortiExtender and FortiGate integration in the FortiExtender (Managed) Administration Guide. 

# LAN extension mode

The LAN extension configuration mode allows FortiExtender to provide remote thin edge connectivity back to the FortiGate over a backhaul connection. A FortiExtender deployed at a remote location will discover the FortiGate access controller (AC) and form an IPsec tunnel (or multiple tunnels when multiple links exist on the FortiExtender) back to the FortiGate. A VXLAN is established over the IPsec tunnels to create an L2 network between the FortiGate and the network behind the remote FortiExtender. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/1d9f9ac11967cece6a92879eb2954cc171aabf8cb4a2ed2c0c6c899532c8decc.jpg)


For more information, see FortiExtender as FortiGate LAN extension in the FortiExtender (Managed) Administration Guide. 

# Maximum FortiExtender devices supported per mode

FortiOS supports a maximum number of FortiExtender devices in WAN or LAN extension mode: 

<table><tr><td>FortiGate Models</td><td>WAN</td><td>LAN</td></tr><tr><td>FortiGate 40F series and its variants, FortiGate VM01</td><td>2</td><td>0</td></tr><tr><td>FortiGate 60F, 70F, 80F series and their variants, FortiGate VM02</td><td>2</td><td>16</td></tr><tr><td>FortiGate 100E to 200F series and their variants</td><td>2</td><td>16</td></tr><tr><td>FortiGate 400F to 900G series and their variants, FortiGate VM04</td><td>2</td><td>32</td></tr><tr><td>FortiGate 1000D to 2600F series and their variants, FortiGate VM08</td><td>2</td><td>256</td></tr><tr><td>FortiGate 3000D and higher, FortiGate VM16 and higher</td><td>2</td><td>1024</td></tr></table>

# Adding a FortiExtender

To add a FortiExtender to the FortiGate, create a virtual FortiExtender interface, then add a FortiExtender and assign the interface to the modem. Like other interface types, the FortiExtender interface can be used in static routes, SD-WAN (see Manage dual FortiExtender devices), policies, and other functions. 

# To create a virtual FortiExtender interface in the GUI:

1. Go to Network $>$ Interfaces and click Create New $>$ FortiExtender. 

2. Enter a name for the interface. 

3. Configure the remaining settings as needed. See Interface settings on page 202 for more details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/10a63134f5d5224a46d8b4ae01b4234f04a1ce362d413c52978fc26a8f26a20e.jpg)


4. Click OK. 

# To add a FortiExtender in the GUI:

1. Go to Network $>$ FortiExtender and click Create New $>$ Extenders. 

2. Enter your FortiExtender's serial number in the Serial number field. 

3. Optionally, set an Alias for the FortiExtender. 

4. In the State section, enable Authorized. 

5. Set Interface to the FortiExtender interface. 

6. Configure the remaining setting as required. See the FortiExtender Administration Guide (FGT-Managed) for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/6e12bfb4c451381d21bb1fabc21fde5852ac42a1f72c5e50fcdeb86f1e910647.jpg)


7. Click OK. 

8. In the extenders list, right-click on the FortiExtender and select Diagnostics and Tools to review the modem and SIM status, and other details about the FortiExtender. 

# To create a virtual FortiExtender interface in the CLI:

```txt
config system interface edit "fext" 
```

```txt
set vdom "root"  
set mode dhcp  
set allowaccess ping https speed-test  
set type fext-wan  
set role wan  
set snmp-index 18  
set estimated-upstream-bandwidth 1000  
set estimated-downstream-bandwidth 500  
next  
end 
```

# To configure the FortiExtender in the CLI:

```batch
config extension-controller extender  
edit "FX211E"  
set authorized enable  
set extension-type wan-extension  
set profile <profile>  
config wan-extension  
set modem1-extension "fext"  
end  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/9174a753960ce0f0b538fd8171185b811317c46930678c787e17d56c3c73dbb1.jpg)


The device-id is automatically configured by the FortiGate. 

# To verify the modem settings in the CLI:

```txt
get extender modem-status FX211E000000000 1   
Modem 0: physical_port: 2-1.2 manufacture: Sierra Wireless, Incorporated product: Sierra Wireless, Incorporated 
```

# LTE modems

The following topics include information about configuring and using LTE modems: 

l Automatic LTE connection establishment on page 693 

l Direct IP support for LTE/4G on page 693 

l Cellular interface support for IPv6 on page 696 

l Active SIM card switching on page 699 

l Airplane mode and LTE/BLE on page 707 

l Upgrade LTE modem firmware directly from FortiGuard on page 709 

# Automatic LTE connection establishment

Establishing an LTE connection is now automated. When you insert a SIM card into FortiGate, FortiOS can obtain the Mobile Country Code (MCC) and Mobile Network Code (MNC) from the service provider's radio tower. FortiOS then uses the codes to look up the appropriate APN for the SIM card in a predefined table and automatically creates a wireless profile. Manual configuration is no longer needed, which simplifies the process of establishing an LTE connection. 

# Direct IP support for LTE/4G

Direct IP is a public IP address that is assigned to a computing device, which allows the device to directly access the internet. 

When an LTE modem is enabled in FortiOS, a DHCP interface is created. As a result, the FortiGate can acquire direct IP (which includes IP, DNS, and gateway) from the LTE network carrier. 

Since some LTE modems require users to input the access point name (APN) for the LTE network, the LTE modem configuration allows you to set the APN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/9a65dda6ce3e3104c6c770017b9ad5273fc3d64a3e54096d1a86ae710be1d544.jpg)


LTE modems can only be enabled by using the CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/1878a2ac97324bd3b620e0a89fabdd4a9e1e97f228120bac1ea663bd747da9b0.jpg)


DHCP relay packet flow through the modem interface can be enabled from the CLI using the dhcp-relay command. 

config system lte-modem set dhcp-relay enable end 

# To enable direct IP support using the CLI:

1. Enable the LTE modem: 

```txt
config system lte-modal set status enable end 
```

2. Check that the LTE interface was created: 

```txt
config system interface edit "wwan" set vdom "root" 
```

```txt
set mode dhcp  
set status down  
set distance 1  
set type physical  
set snmp-index 23  
next  
end 
```

Shortly after the LTE modem joins its carrier network, wwan is enabled and granted direct IP: 

```txt
config system interface edit wwan get   
name : wwan   
ip : 100.112.75.43 255.255.255.248   
status : up   
defaultgw : enable   
DHCP Gateway : 100.112.75.41   
Lease Expires : Thu Feb 21 19:33:27 2019   
dns-server-override : enable   
Acquired DNS1 : 184.151.118.254   
Acquired DNS2 : 70.28.245.227   
.... 
```

PCs can reach the internet via the following firewall policy: 

```txt
config firewall policy edit 5 set name"LTE" set srcintf "port9" set dstintf "wwan" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set utm-status enable set fsso disable set nat enable next end 
```

# Sample LTE interface

When an LTE modem is enabled, you can view the LTE interface in the GUI and check the acquired IP, DNS, and gateway. 

# To view the LTE interface in the GUI:

1. Go to Network $>$ Interfaces. 

2. Double-click the LTE interface (wwan) to view the properties. 

3. Look in the Address section to see the Obtained IP/Netmask, Acquired DNS, and Default Gateway. 

4. Click Return. 

# To configure the firewall policy that uses the LTE interface:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Edit the LTE policy. 

3. In the Outgoing Interface field, select the interface (wwan in this example). 

4. Configure the rest of the policy as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/03c72b90ce80864062320131c0c6688bc34857d97b6e4e3aefd28d79224ef218.jpg)


5. Click OK. 

# Limitations

l Most LTE modems have a preset APN in their SIM card. Therefore, the APN does not need to be set in the FortiOS configuration. In cases where the internet cannot be accessed, consult with your carrier and set the APN in the LTE modem configuration (for example, inet.bell.ca): 

```txt
config system lte-modal  
set status enable  
set apn "inet.bell.ca"  
end 
```

l Some models, such as the FortiGate 30E-3G4G, have built-in LTE modems. In this scenario, the LTE modem is enabled by default. The firewall policy via the LTE interface is also created by default. Once you plug in a SIM card, your network devices can connect to the internet. 

# Sample FortiGate 30E-3G4G default configuration:

```txt
config system lte-modal  
set status enable  
set extra-init ''  
set manual-handover disable  
set force-wireless-profile 0  
set authtype none  
set apr ''  
set modem-port 255  
set network-type auto  
set auto-connect disable  
set gpsd-enabled disable  
set data-usage-tracking disable  
setgps-port 255  
end 
```

```txt
config firewall policy   
edit3 set srcintf"internal" set dstintf"wwan" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL" set nat enable next   
end 
```

# Cellular interface support for IPv6

The cellular interface of FG-40F-3G4G devices supports IPv6. 

```txt
config system lte-modal
set pdtype {IPv4 | IPv6 | IPv4v6}
end 
```

pdptype 

Specify the Packet Data Protocol (PDP) for the cellular interface: 

l IPv4: use only IPv4. 

l IPv6: use only IPv6. 

l IPv4v6: use both IPv4 and IPv6 (default). 

# Example

In this example, PDP type is set to IPv4v6 in the wireless profile. 

# To use IPv4v6:

1. On FortiGate-40F-3G4G, use the execute lte-modem wireless-profile command to create or modify a wireless profile with pdptype set to IPv4v6. See the 3G4G LTE Modem Operator's Manual for details. 

2. List all profiles. 

In the following example, PDP_Type is set to 3 to indicate support for both IPv4 and IPv6. 

execute lte-modem wireless-profile list ID Type Name APN PDP_Type AuthenUsername 1 0 ota.bell.ca 3 0 2 0 Bell ota.bell.ca 3 0 Profile Type: $\theta = >$ QMI_WDS_PROFILE_TYPE_3GPP Profile PDP type: $\theta = >$ QMI_WDS_PDP_TYPE_IPV4 1 $= >$ QMI_WDS_PDP_TYPE_PPP 2 $= >$ QMI_WDS_PDP_TYPE_IPV6 3 $= >$ QMI_WDS_PDP_TYPE_IPV4_OR_IPV6 Authentication: $\theta = >$ QMI_WDS_AUTHENTICATION_NONE 1 $= >$ QMI_WDS_AUTHENTICATION_PAP 2 $= >$ QMI_WDS_AUTHENTICATION_CHAP 3 $= >$ QMI_WDS_AUTHENTICATION_PAP|QMI_WDS_AUTHENTICATION_CHAP 

3. Apply the correct profile. 

In the following example, profile 2 is selected. The apn setting must also match the apn setting in the selected profile. 

```txt
config sys lte-modal  
set pdtype ipv4v6  
set force-wireless-profile 2  
set apn ota.bell.ca  
end 
```

4. Wait for the profile to take effect, and then check the data session information: 

```txt
diagose sys lte-modem data-session-info   
LTE Modem data session information:   
Interface name: wwan   
IPV4 connection: QMI_WDS CONNECTION_STATUS_CONNECTED   
IPV6 connection: QMI_WDS CONNECTION_STATUS_CONNECTED   
Profile ID: 2   
Data profile name: Bell   
Profile type: QMI_WDS_PROFILE_TYPE_3GPP   
PDP context type: QMI_WDS_PDP_TYPE_IPV4_OR_IPV6   
APN name: ota.bell.ca   
IP: 10.34.139.21   
IP gateway: 10.34.139.22 
```

```txt
IP netmask: 255.255.255.252  
Primary DNS: 161.216.153.1  
Secondary DNS: 161.216.157.1  
MTU: 1500  
Link protocol: QMI_WDA_LINKLayerhoods(PROTOCOLRAW_IP)  
IPv6: 2605:b100:93b:cf64:bd33:e6ba:b2ef:5e58  
IPv6 prefix len: 64  
IPv6 gateway: 2605:b100:93b:cf64:60c8:e41d:be4b:eaf5  
IPv6 GW prefix len: 64  
IPv6 PRI DNS: 2605:b100:880:9::1  
IPv6 SEC DNS: 2605:b100:680:9::1  
MTU: 1500  
Link protocol: QMI_WDA LINK-layerhoods(PROTOCOLRAW_IP)  
Auto connect: QMI_WDS_AUTOCONNECT_DISABLED  
Network type: Unknown WDS Bearer Tech  
Network type(last): Unknown WDS Bearer Tech 
```

5. Verify IPv4. 

In the following example, an IPv4 address is assigned to the wwan interface, and an IPv4 route is automatically added. 

```markdown
# diagnose ip address list  
IP=192.168.2.111->192.168.2.111/255.255.255.0 index=5 devname=wan  
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=13 devname=root  
IP=169.254.1.1->169.254.1.1/255.255.255.0 index=17 devname=fortilink  
IP=192.168.1.99->192.168.1.99/255.255.255.0 index=18 devname=lan  
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=19 devname=vsys_ta  
IP=127.0.0.1->127.0.0.1/255.0.0.0 index=21 devname=vsys_fgfm  
IP=10.34.139.21->10.34.139.21/255.255.255 index=23 devname=wwan  
FortiGate-40F-3G4G # get router info routing-table all  
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP  
0 - OSPF, IA - OSPF inter area  
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area  
V - BGP VPNv4  
* - candidate default  
Routing table for VRF=0  
S* 0.0.0.0/0 [10/0] via 10.34.139.22, wwan, [1/0]  
C 10.34.139.21/32 is directly connected, wwan 
```

6. Verify IPv6. 

In the following example, an IPv6 address is assigned to the wwan interface, and an IPv6 route is automatically added. 

```txt
# diagnose ipv6 address list
dev=13 devname=root flag=P scope=254 prefix=128 addr:::1 preferred=4294967295 valid=4294967295
cstamp=2861 tstamp=2861
dev=19 devname=vsys_ha flag=P scope=254 prefix=128 addr:::1 preferred=4294967295 
```

```txt
valid=4294967295 cstamp=5231 tstamp=5231  
dev=21 devname=vsys_fgm flag=P scope=254 prefix=128 addr:::1 preferred=4294967295  
valid=4294967295 cstamp=5875 tstamp=5875  
dev=23 devname=wwan flag=P scope=0 prefix=64 addr=2605:b100:93b:cf64:bd33:e6ba:b2ef:5e58  
preferred=4294967295 valid=4294967295 cstamp=102181 tstamp=102181  
dev=23 devname=wwan flag=P scope=253 prefix=64 addr=fe80::8049:4eff:fefc:ea5e  
preferred=4294967295 valid=4294967295 cstamp=102181 tstamp=102181  
FortiGate-40F-3G4G # get router info6 routing-table database  
IPv6 Routing Table  
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF, IA - OSPF inter area  
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, B - BGP, V - BGP VPNv6  
> - selected route, * - FIB route, p - stale info  
Timers: Uptime  
Routing table for VRF=0  
S *> ::/0 [10/0] via 2605:b100:93b:cf64:60c8:e41d:be4b:caf5, wwan, 00:09:20, [1024/0]  
C *> ::1/128 via ::, root, 00:24:50  
C *> 2605:b100:93b:cf64::/64 via ::, wwan, 00:09:20 
```

# Active SIM card switching

FortiGates with a cellular modem and dual SIM card can switch in real time from the active SIM card to the passive SIM card when any of the following issues arise with the active SIM card: 

l Ping link monitor fails. The SIM switch time depends on the link monitor parameters set. 

l An active SIM card cannot be detected. The SIM switch time is about 20 seconds after the SIM card is no longer detected. 

l A modem disconnection is detected, and a specified interval has elapsed. The SIM switch time occurs after the specified interval. 

l The LTE modem traffic exceeds the specified data plan limit for the configured billing period. 

SIM card switching events are captured in the FortiGate event log. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/759363b547d3bfd617fa83e5dc5e80e7ea66a685ff098e2044a2964c0567dd8a.jpg)


In most cases, SIM cards come with the wireless carrier's APN, which is automatically retrieved at the first connection of the LTE modem. For these cases, you can use SIM cards for different wireless carriers in SIM slot 1 and slot 2. When one or both SIM cards require their APN settings to be configured on the FortiGate, then both SIM cards should be for the same wireless carrier because config system lte-modem currently only supports a single set apn < apn > setting. 

The following command and options can be used to configure this feature: 

```txt
config system lte-modem
    set data-usage-tracking {enable | disable}
    config sim-switch 
```

```tcl
set by-sim-state {enable | disable}  
set by-connection-state {enable | disable}  
set by-link-monitor {enable | disable}  
set by-data-plan {enable | disable}  
set link-monitor <link-monitor-name>  
set sim-switch-log-alert-interval <interval>  
set sim-switch-log-alert-threshold <threshold>  
set modem-disconnection-time <integer>  
end  
config data-plan  
edit <id>  
    set target-sim-slot {SIM-slot-1 | SIM-slot-2}  
    set data-limit <integer>  
    set data-limit-alert <integer>  
    set billing-period {monthly | weekly | daily}  
    set billing-date <integer>  
    set billing-weekday {sunday | monday | tuesday | wednesday | thursday | friday | saturday}  
    set billing-hour <integer>  
    set overage {enable | disable}  
    set iccid <string>  
    set delay-switch-time <time>  
    next  
end  
end 
```

```txt
data-usage-tracking {enable | disable} Enable tracking of data usage for the LTE modem: enable: track data usage. disable: do not track data usage. Must be enabled to configure SIM card switching based on data plan overage. 
```

```txt
config sim-switch   
by-sim-state {enable | disable} Enable switching based on active SIM card state: enable: switch to the passive SIM card whenever FortiGate cannot detect the active SIM card, such as when the active SIM card is ejected. disable: do not switch SIM cards based on state. 
```

```txt
by-connection-state {enable | disable} Enable switching based on the connection state of the active SIM card: enable: switch to the passive SIM card whenever FortiGate detects a modem signal loss after the modem-disconnection-time expires. disable: do not switch SIM cards based on the connection state. 
```

```txt
by-link-monitor {enable | disable} Enable switching when a configured link monitor fails: enable: switch to the passive SIM card when a link monitor configured with link-monitor-name fails. disable: do not switch SIM cards based on the failure of a configured link monitor. 
```

<table><tr><td>by-data-plan {enable | disable}</td><td>Enable switching of SIM cards on the LTE modem based on data plan limits: 
· enable: allow SIM card switching when data-limit is exceeded. 
· disable: do not switch SIM cards when data-limit is exceeded.</td></tr><tr><td>link-monitor &lt;link-monitor-name&gt;</td><td>Specify the name of the link monitor to use with by-link-monitor.</td></tr><tr><td>sim-switch-log-alert-interval &lt;interval&gt;</td><td>Identify what number of constant SIM card switch events will trigger an event log after the threshold in sim-switch-log-alert-threshold is met.</td></tr><tr><td>sim-switch-log-alert-threshold</td><td>Specify how many minutes to wait before creating an event log when the number of SIM card switches defined in sim-switch-log-alert-interval is met.</td></tr><tr><td>modem-disconnection-time &lt;integer&gt;</td><td>Specify how many seconds to wait before switching over to the passive SIM card when by-connection-state is enabled and a modem signal loss is detected.</td></tr><tr><td>config data-plan</td><td></td></tr><tr><td>target-sim-slot {sim-slot-1 | sim-slot-2}</td><td>Specify which SIM slot to configure.</td></tr><tr><td>data-limit &lt;integer&gt;</td><td>Specify the data limit for the SIM slot, in MB (0 - 100000, 0 = unlimited data).</td></tr><tr><td>data-limit-alert &lt;integer&gt;</td><td>Specify at what percentage of used data-limit to trigger a log entry (1 - 99).</td></tr><tr><td>billing-period {month | week | day}</td><td>Specify the billing period.</td></tr><tr><td>billing-date &lt;integer&gt;</td><td>When billing-period is set to monthly, specify what day of the month the bill is issued (1 - 31).</td></tr><tr><td>billing-weekday {Sunday | Monday | Tuesday | Wednesday | Thursday | Friday | Saturday}</td><td>When billing-period is set to weekly specify what day of the week the bill is issued.</td></tr><tr><td>billing-hour &lt;integer&gt;</td><td>When billing-period is set to daily specify what hour of the day the bill is issued (0 - 23).</td></tr><tr><td>overage {enable | disable}</td><td>Disable data usage from exceeding the configured data limit: 
· enable: allow data usage to exceed the amount specified in data-limit. 
· disable: do not allow data usage to exceed the amount specified in data-limit. When disabled, SIM cards are switched before the data limit is exceeded. 
Must be disabled to allow SIM card switching.</td></tr><tr><td>iccid &lt;string&gt;</td><td>Specify the Integrated Circuit Card Identification Number (ICCID) for the SIM card in 19 to 20 digits.</td></tr><tr><td>delay-switch-time &lt;integer:integer&gt;</td><td>Delay SIM card switch to a specified UTC time in format HH:MM.</td></tr></table>

# Example 1

In this example, automatic SIM card switching is disabled. When disabled, the SIM card only works in the default slot1, but you can manually switch the SIM card to slot2. Event logs include details about the SIM card switch. 

# To manually switch a SIM card:

1. Disable automatic SIM card switching: 

```txt
config system lte-modal  
config sim-switch  
set by-sim-state disable  
set by-connection-state disable  
set by-link-monitor disable  
set sim-slot 1  
end  
end 
```

2. Manually switch the SIM card from slot1 to slot2, and run the following command: 

```txt
execute lte-modem sim-switch 
```

The SIM card switch may take a few seconds. You can run diagnose system lte-modem sim-info to check the results. 

The following log is generated after unplugging an active SIM card: 

```html
7: date=2023-05-02 time=10:41:05 eventtime=1683049264795418820 tz=-0700" logid="0100046518" type="event" subtype="system" level="information" vd="root" logdesc="LTE modem active SIM card switch event" msg="LTE modem active SIM card slot changed to 2 by user." 
```

# Example 2

In this example, automatic SIM card switching is enabled and configured to switch based on SIM state, connection state, or link monitor state, and it includes example event logs for each scenario. 

# To enable automatic SIM card switching by SIM state:

1. Enable automatic SIM card switching by SIM state: 

```txt
config system lte-modal  
    config sim-switch  
    set by-sim-state enable  
    end  
end 
```

With this configuration, the second SIM card becomes active when the active SIM card is no longer detected, for example, if the active SIM card is ejected. The following event logs are generated: 

5: date=2023-04-28 time=17:27:27 eventtime=1682728046989682780 tz="-0700" logid="0100046513" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "information" vd="root" logdesc $=$ "LTE modem data link connection event" msg="LTE modem data link changed from QMI_WDS_CONNECTION_STATUS_DISCONNECTED to QMI_WDS_CONNECTION_STATUS_CONNECTED" 

6: date=2023-04-28 time=17:27:17 eventtime=1682728036493684280 tz="-0700" logid="0100046512" type="event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "information" vd="root" logdesc="LTE modem SIM card state event" msg="LTE modem SIM card change from QMI_UIM_CARD_STATE_ABSENT to QMI_UIM_CARD_STATE_ PRESENT" 

7: date=2023-04-28 time=17:27:12 eventtime=1682728032589776580 tz="-0700" logid="0100046513" type="event" subtype $^ { \ast = }$ "system" level $=$ "information" vd="root" logdesc="LTE modem data link connection event" msg="LTE modem data link changed from QMI_WDS_CONNECTION_STATUS_CONNECTED to QMI_WDS_CONNECTION_STATUS_DISCONNECTED" 

8: date=2023-04-28 time=17:27:11 eventtime $=$ 1682728031245682560 tz="-0700" logid="0100046512" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "information" vd="root" logdesc $=$ "LTE modem SIM card state event" msg="LTE modem SIM card change from QMI_UIM_CARD_STATE_PRESENT to QMI_UIM_CARD_STATE_ ABSENT" 

# To enable automatic SIM card switching by connection state:

1. Enable automatic SIM card switching by connection state: 

```txt
config system lte-modal  
config sim-switch  
set by-connection-state enable  
set modem-disconnection-time 30  
set sim-switch-log-alert-interval 15  
set sim-switch-log-alert-threshold 5  
end  
end 
```

With this configuration, the second SIM card becomes active when the modem cannot establish a connection with the carrier through the active SIM card. For example, a FortiGate is in a room with poor signal quality. With this configuration, the SIM card switch is triggered after the modem is detected as disconnected for 30 seconds, and the following event log is generated: 

56: date=2023-05-01 time=11:14:56 eventtime $^ { \ast = }$ 1682964896356933480 tz $\mathbf { \equiv }$ "-0700" logid="0100046519" type="event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd $=$ "root" logdesc $=$ "LTE modem active SIM card switched: modem disconnection detected" msg $\mathbf { \epsilon } =$ "LTE modem active SIM card slot changed to 2, due to modem connection down." 

66: date=2023-05-01 time=11:14:13 eventtime $^ { \ast = }$ 1682964852964869400 tz="-0700" logid="0100046519" type="event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd $=$ "root" logdesc $=$ "LTE modem active SIM card switched: modem disconnection detected" msg="LTE modem active SIM card slot changed to 1, due to modem connection down." 

When poor signal quality causes SIM cards to frequently switch back and forth, and the flapping rate occurs more than five times within the configured 15 minute time period, an event log is triggered to record the flapping severity: 

65: date=2023-05-01 time=11:14:13 eventtime=1682964853083194400 tz="-0700" logid="0100046521" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd="root" logdesc $=$ "LTE modem active SIM card slot flipped back and forth in short time" msg="LTE modem switched SIM slot 8 times in last 15 minutes, which is greater than 5 times threshold." 

# To enable automatic SIM card switching based on link monitor:

1. Enable automatic SIM card switching by link monitor, and specify the link monitor: 

```txt
config system lte-modal  
config sim-switch  
set by-link-monitor enable  
set link-monitor "modem"  
set sim-switch-log-alert-interval 15  
set sim-switch-log-alert-threshold 5  
end  
config system link-monitor  
edit "modem"  
set srcintf "wwan"  
set server "8.8.8.8"  
set interval 1000  
set probe-timeout 100  
set failtime 3  
set recoverytime 8  
next  
end 
```

With this configuration, the second SIM card becomes active when the link monitor detects the active SIM card exceeds the SLA. 

2. Check the link monitor status. In this example, the link monitor status is dead: 

# diagnose system link-monitor status modem   
Link Monitor: modem, Status: dead, Server num(1),cfg_version $\equiv$ 7 HA state: localdead)shared (dead)   
Flags $= 0\mathrm{x}9$ init log_downgateway, Create time: Fri Apr 28 16:34:56 2023   
Source interface: wwan (19)   
VRF:0   
Interval: 1000 ms   
Service-detect: disable   
Diffservcode: 000000   
Class-ID: 0   
Peer: 8.8.8.8(8.8.8.8) Source IP(10.192.195.164) Route: 10.192.195.164->8.8.8.8/32,gwy(10.192.195.165) protocol: ping, state: dead Packet lost: 11.667% MOS:4.353 Number of out-of-sequence packets: 0 Recovery times(5/8) Fail Times(1/3) Packet sent: 60,received: 56, Sequence(sent/rcvd/exp): 61/61/62 

The following event log is generated when the link-monitor status is dead: 

15: date=2023-04-28 time=16:31:38 eventtime=1682724697936494139 tz="-0700" logid="0100046520" type="event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd $=$ "root" logdesc $=$ "LTE modem active SIM card switched: link monitor probe failure detected" msg="LTE modem active SIM card slot changed to 2, due to link monitor probe failures." 

19: date=2023-04-28 time=16:31:13 eventtime $^ { \ast = }$ 1682724673152506599 tz="-0700" logid="0100022932" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd="root" logdesc="Link monitor status warning" name $^ { 1 = }$ "modem" interface $=$ "wwan" probeproto $=$ "ping" msg="Link Monitor changed state from alive to dead, protocol: ping." 

# Example 3

In this example, data tracking and SIM card switching by data plan are enabled for the LTE modem. Each SIM card for the LTE modem is configured with a data plan. 

When traffic causes data usage to surpass the configured data limit for one SIM card, the LTE modem disconnects, and the wwan interface loses its IP address and gateway. The idle SIM card becomes active, as long as it has available data to be used. After the SIM card switch completes, the LTE modem reconnects, and the wwan interface gains its IP address and gateway again. 

# To configure SIM card switching by data plan overage:

1. Enable data tracking for the LTE modem: 

```txt
config system lte-modem set data-usage-tracking enable end 
```

2. Enable SIM card switching by data plan for the LTE modem: 

```txt
config system lte-modal  
    config sim-switch  
    set by-data-plan enable  
    end  
end 
```

3. Configure a data plan for each SIM card on the LTE modem: 

In this example, SIM-slot-1 is configured with a data limit of 50 MB for a monthly bill issued on the 10th day of the month. 

SIM-slot-2 is configured is configured with a data limit of 60 MB for a monthly bill issued on the first day of the month. 

Data overage is disabled for both SIM card slots to allow the SIM cards to switch when the data limits are exceeded. 

```txt
config system lte-modal  
config data-plan  
edit "1"  
set target-sim-slot SIM-slot-1 
```

```batch
set data-limit 50 set billing-period monthly set overage disable set billing-date 10 next edit "2" set target-sim-slot SIM-slot-2 set data-limit 60 set billing-period monthly set overage disable set billing-date 1 next end end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/f261c2bb9de77f61ae2e94c132821a11c671aa74d997c7de47b5717cf3b08977.jpg)


When the specified data-limit is exceeded while overage is disabled, the SIM card switch is triggered. 

When overage is enabled, the specified data-limit can be exceeded, and a SIM card switch is not triggered. 

Data usage is reset after the billing period passes. 

4. Monitor data usage against the data limit: 

```txt
diagnose sys lte-modal data-usage   
Estimated LTE Modem data usage in this billing cycle: Active data plan: 1 Active SIM slot: slot-1 Plan data limit: 60(MB) Plan overage status: disable sim-switch.by-data-plan: enable Usage: 67(MB) Usage percentage: 111.67% Current time: 2023-07-20 16:16:38 Plan refresh time: 2023-08-05 01:00:00 
```

5. After the SIM card switch completes, view the active SIM card: 

```txt
diagnose sys lte-modem sim-info  
LTE Modem SIM card information:  
Active Slot: Slot 2  
SIM state: QMI_UIM_CARD_STATE_present  
ICCID: 89302370323035043340  
IMSI: 302370605258650 
```

```txt
Country: Canada  
Network: Fido  
SIM PIN status: Verified 
```

# Airplane mode and LTE/BLE

Airplane mode is supported on FGR-70F-3G4G models to enable/disable radio frequency signals for the internal LTE modem and Bluetooth Low Energy (BLE) module: 

```txt
config system global set airplane-mode {disable | enable} end 
```

By default airplane mode is disabled, and LTE and BLE radio frequency signals are transmitted. Airplane mode can be enabled with a CLI command followed by a reboot of the FortiGate. Once airplane mode is enabled, LTE and BLE radio frequency signals remain silent during normal operation of the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/7c603a821cd61673c5f999811be50723aa3ebd958e81f7d87e5b2b751af7ecf5.jpg)


A specific BIOS version is required to ensure radio frequency signals remain silent for LTE and BLE modules when FortiGate is rebooted. 

```css
airplane-mode {disable enable} 
```

Enable or disable airplane mode on FGR-70F-3G4G models: 

l disable: disable airplane mode, which means radio frequency signals of the internal LTE modem and BLE module are enabled and transmitted. 

l enable: enable airplane mode, which means radio frequency signals of the internal LTE modem and BLE module are turned off. 

# Example

# To disable airplane mode:

1. Disable airplane mode: 

```txt
config system global set airplane-mode disable end 
```

Radio frequency signals of the LTE modem and BLE module are turned on. 

2. Use the following commands to verify the settings: 

```txt
execute usb-device list 
```

Check the status of the LTE modem. 

```txt
diagnose test application lted 5 Check the signal strength of the LTE modem.   
diagnose sys lte-modem modem-details Get detailed information about the LTE modem.   
diagnose sys lte-modem data-session-info Get session information about the LTE modem.   
diagnose bluetooth test_ btconn Check the status of the BLE mode.   
diagnose bluetooth status Check the bluetooth status of the BLE mode. 
```

# To enable airplane mode:

1. Enable airplane mode: 

```txt
config system global   
...   
set airplane-mode enable   
...   
Enabling airplane mode will turn off LTE modem and Bluetooth RF signals. Do you want to continue? (y/n)y   
end 
```

2. Reboot the FortiGate. 

```txt
execute reboot  
This operation will reboot the system!  
Do you want to continue? (y/n)y 
```

The LTE modem and BLE module are disabled, and radio frequency signals are turned off. 

3. Show the configuration to confirm that airplane mode is enabled. 

```txt
show full-configuration config system global set airplane-mode enable end 
```

4. Check the USB device list (execute usb-device list) to confirm that the modem is not displayed in the list. 

5. Check the signal strength to confirm that the modem is not found. 

```txt
# diagnose test application lted 5 Modem device not currently connected! Please try again later... 
```

6. Check the modem details to confirm that airplane mode is enabled, and the modem is not detected. 

```txt
diagnose sys lte-modem modem-details LTE Modem detailed information: system.global.airplane-mode: On Modem detected: No 
```

7. Check the modem session information to confirm that the modem is not detected. 

```txt
diagnose sys lte-modem data-session-info  
LTE Modem data session information:  
Modem not detected! 
```

8. Run a Bluetooth test to confirm that airplane mode is on and Bluetooth testing is not allowed. 

```txt
diagnose bluetooth test bt conn It's on airplane mode now. Bluetooth testing is not allowed. 
```

9. Check Bluetooth status to confirm that the BLE module is disabled. 

```txt
# diagnose bluetooth status
Bluetooth Status: RESET_BOOTLoader
Connect State(0): BLE_MODE_DISABLED 
```

# Upgrade LTE modem firmware directly from FortiGuard

LTE modem firmware can be upgraded directly from the FortiGuard. This simplifies the process by eliminating the need for manual downloading and uploading, and offers users the flexibility to schedule the upgrade. 

# To schedule LTE modem firmware upgrades from FortiGuard in the GUI:

1. Go to Network $>$ Interfaces. 

2. Select the LTE modem interface and click Edit. 

Edit Interface 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/8a4c24a559c1c2c5635f9aa541f49507702bdfda5a681d98d02e0438b3ddacdc.jpg)


3. Click Manage. 

4. Set the Method as FortiGuard. 

# 5. Configure the upgrade schedule:

l Never: Disable LTE modem firmware upgrades from FortiGuard. 

l One Time: Schedule a date and time to upgrade the firmware from FortiGuard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/a3a6dde2d0c428fcc7363fd2a37e76d1ebd8350f1fbf7dee6f5fc43e268ab5b1.jpg)


l Recurring: Schedule a recurring upgrade to the firmware from FortiGuard based on a set Interval, start date, and start time. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/1d3041250e64415f140f3d21f05e4b15c819e76ef8394abdcb2235be5d0496c9.jpg)


# 6. Click OK.

To schedule a one time LTE modem firmware upgrade from FortiGuard in the CLI: 

```txt
config system central-management
    set type fortiguard
    set ltefw-upgrade-time <YYYY-MM-DD HH:MM:SS>
end 
```

To schedule recurring LTE modem firmware upgrades from FortiGuard in the CLI: 

```txt
config system central-management
    set type fortiguard
    set ltefw-upgrade-time <YYYY-MM-DD HH:MM:SS>
    set ltefw-upgrade-frequency {everyHour | every12hour | everyDay | everyWeek} 
```

To disable LTE modem firmware upgrades from FortiGuard in the CLI: 

```txt
config system central-management set type fortiguard 
```

```txt
set allow-remote-lte-firmware-upgrade disable end 
```

# LLDP reception

Device detection can scan LLDP as a source for device identification, but the FortiGate does not read or store the full information. Enabling LLDP reception allows the FortiGate to receive and store LLDP messages, learn about active neighbors, and makes the LLDP information available via the CLI, REST API, and SNMP. 

You need to enable device detection (device-identification) at the interface level, and then lldpreception can be enabled on three levels: globally, per VDOM, or per interface. 


To configure device identification on an interface:


```txt
config system interface edit <port> set device-identification enable next   
end 
```


To configure LLDP reception globally:


```txt
config system global set lldp-reception enable end 
```


To configure LLDP reception per VDOM:


```txt
config system setting set lldp-reception enable end 
```


To configure LLDP reception per interface:


```txt
config system interface edit <port> set lldp-reception enable next end 
```


To view the LLDP information in the GUI:


1. Go to Dashboard $>$ Assets & Identities. 

2. Expand the Assets widget to full screen. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/111b92f5c84d7952a8a768642b549a7528079bf67df051fb5f221ace53bb5fa2.jpg)


# To view the received LLDP information in the CLI:

```txt
# diagnose user device list  
hosts  
vd root/0 00:0c:29:1c:03:ca gen 4320 req 0  
created 515971s gen 31 seen 28s port1 gen 12  
hardware vendor 'Fortinet' src lldp id 4120 weight 255  
type 'Router' src lldp id 4120 weight 255  
family 'FortiGate' src lldp id 4120 weight 255  
os 'FortiOS' src lldp id 4120 weight 255  
hardware version 'VM64' src lldp id 4120 weight 255  
software version '7.4.0 Build 2360' src lldp id 4120 weight 255  
host 'FGVM02TM22027XXX' src lldp 
```

# To view additional information about LLDP neighbors and ports:

```typescript
diagnose lldp rx neighbor {summary | details | clear} 
```

```typescript
diagnose lldp rx port {details | summary | neighbor | filter} 
```

```typescript
diagnose lldp rx port neighbor {summary | details} 
```

Note that the port index in the output corresponds to the port index from the following command: 

```txt
diagnose netlink interface list port2 port3 | grep index if=port2 family=00 type=1 index=4 mtu=1500 link=0 master=0 if=port3 family=00 type=1 index=5 mtu=1500 link=0 master=0 
```

# To view the received LLDP information in the REST API:

```txt
"http_method":"GET", "results":[ 
```

```json
{
    "mac":"90:9c:9c:c9:c9:90",
    "chassis_id":"90:9C:9C:C9:C9:90",
    "port":19,
    "port_id":"port12",
    "port_desc":"port12",
    "system_name":"S124DN3W00000000",
    "system_desc":"FortiSwitch-124D v3.6.6, build0416, 180515 (GA)", 
        "ttl":120,
    "addresses":[
        {"type":"ipv4",
        "address":"192.168.1.99"]
    ]
} 
], 
    "vdom":"root",
    "path":"network",
    "name":"lldp",
    "action":"neighbors",
    "status":"success",
    "serial":"FG201E4Q00000000",
    "version":"v7.4.0",
    "build":"2360 
```

```json
{
    "http_method":"GET",
    "results": [
        {
            "name":"port1",
            "rx":320,
            "neighbors":1
        }
    ],
    "vdom":"root",
    "path":"network",
    "name":"lldp",
    "action":"ports",
    "mkey":"port1",
    "status":"success",
    "serial":"FG201E4Q00000000",
    "version":"v7.4.0",
    "build":2360
} 
```

# Virtual routing and forwarding

Virtual Routing and Forwarding (VRF) is used to divide the FortiGate's routing functionality (layer 3), including interfaces, routes, and forwarding tables, into separate units. Packets are only forwarded between interfaces that have the same VRF. 

An exception applies to VRF 0. When traffic that is destined for a local IP (IP assigned to an interface) in another VRF comes into an interface in VRF 0, the packet is considered a local-in packet in VRF 0 and is allowed to pass. 

VDOMs divide the FortiGate into two or more complete and independent virtual units that include all FortiGate functions. VDOMs can be used for routing segmentation, but that should not be the only reason to implement them when a less complex solution (VRFs) can be used. VDOMs also support administration boundaries, but VRFs do not. 

Up to 512 VRFs can be configured per VDOM for any device, but only ten VDOMs can be configured by default on a FortiGate (more VDOMs can be configured on larger devices with additional licenses). 

l Implementing VRF on page 714 

l VRF routing support on page 715 

l Route leaking between VRFs with BGP on page 725 

l Route leaking between multiple VRFs on page 728 

l VRF with IPv6 on page 739 

l IBGP and EBGP support in VRF on page 743 

l Support cross-VRF local-in and local-out traffic for local services on page 745 

l Support specific VRF ID for local-out traffic on page 748 

# Implementing VRF

VRFs are always enabled and, by default, all routing is done in VRF 0. To use additional VRFs, assign a VRF ID to an interface. All routes relating to that interface are isolated to that VRF specific routing table. Interfaces in one VRF cannot reach interfaces in a different VRF. 

If some traffic does have to pass between VRFs, route leaking can be used. See Route leaking between VRFs with BGP on page 725. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/1588e529be8f98893e676605e794e9cc50fa22287b54534ab08a8f82efc3f385.jpg)


VRF 0 is a special VRF, by default, all routing is done in VRF 0, so all routes in different VRFs will all be included in VRF 0. VRF 0 cannot be used in the cross-VRF case. 

For local-in/out traffic, all routes relating to one VRF are isolated from other VRFs so interfaces in one VRF cannot reach interfaces in a different VRF except VRF 0. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/620e046600f7c6347a54843a5e0c637aa0b7d40553ed88aefe0b6426d30f253a.jpg)


Enable Advanced Routing in System $>$ Feature Visibility to configure VRFs. 

# To configure a VRF ID on an interface in the GUI:

1. Go to Network $>$ Interfaces and click Create New $>$ Interface. 

2. Enter a value in the VRF ID field. 

3. Configure the other settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/d7afcaa3548ca1685383fab0a83a67f347e1bb98a90044cd3efbe2a52e15c465.jpg)


4. Click OK. 

5. To add the VRF column in the interface table, click the gear icon, select VRF, and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/34a2a897721fdaa132e369c38ef4d34cd68592a4674640aec99ca2109843c4a8.jpg)


# To configure a VRF ID on an interface in the CLI:

```txt
config system interface edit interface42 set vrf 14 next end 
```

# VRF routing support

VRF supports static routing, OSPF, and BGP. Other routing protocols require using VDOMs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/6480572f5792333011959c6b0aef761eb4b4d37a8d594c535e2b86da9b0d5014.jpg)


# BGP

The following BGP examples are provided: 

l BGP example 1: update VRF neighbors on page 716 

l BGP example 2: use overlapping subnets on page 719 

# BGP example 1: update VRF neighbors

In this example, BGP is used to update the VRF that it is neighbors with. 

The hub is configured with two neighbors connected to two interfaces. The branches are configured to match the hub, with branch networks configured to redistribute into BGP. 

Policies must be created on the hub and branches to allow traffic between them. 

# To configure the hub:

```tcl
config router bgp  
set as 65000  
config neighbor  
edit "10.101.101.2"  
set soft-reconfiguration enable  
set interface "port2"  
set remote-as 65101  
set update-source "port2"  
next  
edit "10.102.102.2"  
set soft-reconfiguration enable  
set interface "port3"  
set remote-as 65102  
set update-source "port3"  
next  
end  
end 
```

# To configure branch 101:

```batch
config router bgp  
set as 65101  
config neighbor  
edit "10.101.101.1" 
```

```tcl
set soft-reconfiguration enable  
set interface "port2"  
set remote-as 65000  
set update-source "port2"  
next  
end  
config redistribute connected  
set status enable  
end 
```


To configure branch 102:


```tcl
config router bgp  
set as 65102  
config neighbor  
edit "10.102.102.1"  
set soft-reconfiguration enable  
set interface "port2"  
set remote-as 65000  
set update-source "port2"  
next  
end  
config redistribute connected  
set status enable  
end 
```


To verify the BGP neighbors and check the routing table on the hub:


```txt
get router info bgp summary BGP router identifier 192.168.0.1, local AS number 65000 BGP table version is 2 2 BGP AS-PATH entries 0 BGP community entries Neighbor V AS MsgBoxRcvd MsgBoxSent TblVer InQ OutQ Up/Down State/PfxRcd 10.101.101.2 4 65101 4 4 2 0 00:01:05 10.102.102.2 4 65102 3 3 1 0 00:00:30 Total number of neighbors 2 
```

get router info routing-table all   
Routing table for VRF $\coloneqq 0$ Codes .. $\mathsf{S}^{*}$ 0.0.0.0/0 [10/0] via 192.168.0.254, port1   
C 10.101.101.0/24 is directly connected, port2   
C 10.102.102.0/24 is directly connected, port3   
C 192.168.0.0/24 is directly connected, port1   
B 192.168.101.0/24 [20/0] via 10.101.101.2, port2, 00:01:25   
B 192.168.102.0/24 [20/0] via 10.102.102.2, port3, 00:00:50 

# To configure VRF on the hub:

1. Put the interfaces into VRF: 

```txt
config system interface edit port2 set vrf 10 next edit port3 set vrf 20 next end 
```

2. Restart the router to reconstruct the routing tables: 

```txt
execute router restart 
```

3. Check the routing tables: 

get router info routing-table all   
Routing table for VRF $\coloneqq$ 0   
Codes .. $\mathsf{S}^{*}$ 0.0.0.0/0 [10/0] via 192.168.0.254, port1   
C 192.168.0.0/24 is directly connected, port1   
Routing table for VRF $\coloneqq$ 10   
C 10.101.101.0/24 is directly connected, port2   
B 192.168.101.0/24 [20/0] via 10.101.101.2, port2, 00:02:25   
Routing table for VRF $\coloneqq$ 20   
C 10.102.102.0/24 is directly connected, port3   
B 192.168.102.0/24 [20/0] via 10.102.102.2, port2, 00:01:50 

4. Check the BGP summary: 

```txt
# get router info bgp summary  
VRF 10 BGP router identifier 10.101.101.1, local AS number 65000  
BGP table version is 1  
2 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgBoxRcvdMsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
10.101.101.2 4 65101 4 4 2 0 0 00:00  
Total number of neighbors 1  
VRF 10 BGP router identifier 10.101.101.1, local AS number 65000  
BGP table version is 1  
2 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgBoxRcvdMsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
10.102.102.2 4 65102 3 3 1 0 0 00:00 
```

Total number of neighbors 1 

# BGP example 2: use overlapping subnets

Building on BGP example 1: update VRF neighbors on page 716, example 2 includes two additional interfaces assigned to different VRFs: port4 belongs to VRF 10, and port5 belongs to VRF 20. The IP address and subnet configuration on port4 and port5 are identical, resulting in subnet overlap. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/6031440c1df2a6ed8eb23e0001352ee2e4a13f065c2c869ae5eddd4c5fcf4277.jpg)


The hub needs to selectively advertise the overlapping prefix through BGP only to the peer within VRF 10. By default, the config network command of BGP does not advertise prefix on a per-VRF basis. 

Thus to achieve selective route advertisement to a BGP peer belonging to specific VRF, route maps can be used. 

# To configure the hub:

1. Allow configuration of subnet overlap: 

```txt
config system settings set allow-subnet-overlap enable end 
```

2. Configure IP addresses on port4 and port5: 

```txt
config system interface edit "port4" set ip 192.168.103.1 255.255.255.0 next   
end   
config system interface 
```

```txt
edit "port5" set ip 192.168.103.1 255.255.255.0 next end 
```

3. Put port4 into VRF 10 and port5 into VRF 20: 

```txt
config system interface edit "port4" set vrf 10 next   
end   
config system interface edit "port5" set vrf 20 next   
end 
```

4. Advertise the overlapped subnet inside BGP using the config network command. By default, prefix 192.168.103.0/24 is advertised to BGP peers of all VRFs. 

```tcl
config router bgp  
set as 65000  
config neighbor  
edit "10.101.101.2"  
    set soft-reconfiguration enable  
    set interface "port4"  
    set remote-as 65101  
    set update-source "port4"  
    next  
    edit "10.102.102.2"  
    set soft-reconfiguration enable  
    set interface "port3"  
    set remote-as 65102  
    set update-source "port3"  
    next  
end  
config network  
edit 1  
    set prefix 192.168.103.0 255.255.255.0  
    next  
end 
```

# To verify the routing table before using route-map:

1. Verify that the routing table on Branch 101 displays only BGP routes: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 192.168.103.0/24 [20/0] via 10.102.102.1, port2, 00:17:04, [1/0] 

2. Verify that the routing table on Branch 102 displays only BGP routes: 

get router info routing-table bgp   
Routing table for VRF $\equiv 0$ B 192.168.103.0/24 [20/0] via 10.101.101.1, port2, 00:18:48 

# To use a route map to advertise a prefix for each VRF:

1. Configure route-map on hub to match VRF 10: 

```txt
config router route-map edit "VRF_10" config rule edit 1 set match-vrf 10 next end next end 
```

2. Use route-map inside hub's BGP configuration (that is, inside the config network command) to selectively advertise a prefix 192.168.103.0/24 to BGP peers that belong to VRF 10 (that is, Branch 101): 

```txt
config router bgp  
set as 65000  
config neighbor  
edit "10.101.101.2"  
set soft-reconfiguration enable  
set interface "port4"  
set remote-as 65101  
set update-source "port4"  
next  
edit "10.102.102.2"  
set soft-reconfiguration enable  
set interface "port3"  
set remote-as 65102  
set update-source "port3"  
next  
end  
config network  
edit 1  
set prefix 192.168.103.0 255.255.255.0  
set route-map "VRF_10"  
next  
end  
end 
```

# To verify the routing table after using route-map:

1. Verify the routing table on Branch 101: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 192.168.103.0/24 [20/0] via 10.102.102.1, port2, 00:17:04, [1/0] 

2. Check the routing table on Branch 102. The routes are not advertised to BGP peer belonging to VRF 20. 

```txt
get router info routing-table bgp No route available 
```

3. Verify advertised BGP routes on hub on per-neighbor basis: 

```markdown
# get router info bgp neighbors 10.101.101.2 advertised-routes  
VRF 10 BGP table version is 1, local router ID is 192.168.103.1  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal  
Origin codes: i - IGP, e - EGP, ? - incomplete  
Network Next Hop Metric LocPrf Weight RouteTag Path  
*> 192.168.103.0 10.101.101.1 100 32768 0 i <-/>  
Total number of prefixes 1  
# get router info bgp neighbors 10.102.102.2 advertised-routes  
% No prefix for neighbor 10.102.102.2 
```

# OSPF

OSPF routes in VRFs work the same as BGP: the interface that OSPF is using is added to the VRF. 

# To configure the hub:

1. Configure OSPF: 

```txt
config router ospf  
set router-id 1.1.1.1  
config area  
edit 0.0.0.0  
next  
end  
config ospf-interface  
edit Branch101  
set interface "port2"  
set dead-interval 40  
set hello-interval 10  
next  
edit Branch102  
set dead-interval 40  
set hello-interval 10  
next  
end  
config network  
edit 0 
```

```batch
set prefix 10.101.101.0 255.255.255.0 next edit 0 set prefix 10.102.102.0 255.255.255.0 next edit 0 set prefix 192.168.1.0 255.255.255.0 next end end 
```

2. Put the interfaces into VRF: 

```txt
config system interface edit port2 set vrf 10 next edit port3 set vrf 20 next end 
```

# To configure branch 101:

```tcl
config router ospf  
set router-id 101.101.101.101  
config area  
edit 0.0.0.0  
next  
end  
config ospf-interface  
edit HUB  
set interface port2  
set dead-interval 40  
set hello-interval 10  
next  
end  
config network  
edit 0  
set prefix 10.101.101.0 255.255.255.0  
next  
edit 0  
set prefix 192.168.101.0 255.255.255.0  
next  
end  
end 
```

# To check the routing table and OSPF summary:

```txt
get router info routing-table ospf 
```

# get router info ospf interface 

# Static route

Static routes in VRFs work the same as BGP and OSPF because the interface that the static route is using is added to the VRF. 

# To add a VRF ID in a static route in the GUI:

1. Configure the interface: 

a. Go to Network $>$ Interfaces. 

b. Click Create New $>$ Interface or Edit an existing interface. 

c. Enter a value in the VRF ID field. 

d. Configure the other settings as needed. 

e. Click OK. 

2. Add a static route to VRF. For example, using blackhole: 

a. Go to Network $>$ Static Routes. 

b. Click Create New and select the type of static route. 

c. Enter a Subnet. 

d. In the Interface field, select Blackhole. 

e. In the VRF ID field, enter the ID created in step one. 

f. Click OK. 

# To add a VRF ID in a static route in the CLI:

1. Configure the interface: 

```txt
config system interface edit port2 set vrf 10 next   
end 
```

2. Add a static route to the VRF. For example, using blackhole: 

```txt
config router static  
edit 3  
set dst 0.0.0.0/0  
set blackhole enable  
set vrf 10  
next  
end 
```

A static route can also be added to the VRF when using an IPsec interface by enabling VPN ID with IPIP encapsulation. See SD-WAN segmentation over a single overlay on page 1408 for more information. 

# To add a static route to the VRF when using IPsec:

```txt
config vpn ipsec phase1-interface edit "vpn1" set interface "port2" set auto-discovery-receiver enable set encapsulation vpn-id-ipip set remote-gw 1.1.101.1 set psksecret \*\*\*\*\* next   
end   
config router static edit 1 set dst 10.32.0.0 255.224.0.0 set device "vpn1" set vrf 10 next   
end 
```

# To check the routing table:

```txt
get router info routing-table static 
```

# Route leaking between VRFs with BGP

Route leaking allows you to configure communication between VRFs. If route leaking is not configured, then the VRFs are isolated. This example shows route leaking with BGP using virtual inter-VDOM links. 

In this example, a hub FortiGate forms BGP neighbors with two branches. It learns the networks 192.168.101.0/24 and 192.168.102.0/24 from the neighbors and separates them into VRF 10 and VRF 20. 

To leak the learned routes to each other, an inter-VDOM link (IVL) is formed. An IVL normally bridges two VDOMs, but in this case the links reside on the same VDOM and are used to bridge the two VRFs. NPU inter-VDOM links could also be used on models that support it to deliver better performance. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/604ee0ba9ba3b6478b4d4a38b739b70f4123699b4ee81a4589418903ff9fc379.jpg)


You can use the following command to enable NPU inter-VDOM links: 

config system global set single-vdom-npuvlink enable end 

After entering this command, the NPU inter-VDOM links (npu0_vlink0, npu0_vlink1, and so on) are visible from the GUI and CLI and you can configure them to send traffic between VRFs. 

VRF 10 has a leaked route to 192.168.102.0/24 on IVL link-10-20-0, and VRF 20 has a leaked route to 192.168.101.0/24 on IVL link-10-20-1, 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/ca9d0a76cfe02c6322c8e195b01ac97966ce07e7e324e4957b27cca6fa624139.jpg)


# To configure route leaking:

1. Allow interface subnets to use overlapping IP addresses: 

```txt
config system settings set allow-subnet-overlap enable end 
```

2. Configure the inter-VDOM links: 

```txt
config system vdom-link edit link-10-20next   
end 
```

3. Configure the interface settings: 

```txt
config system interface  
edit link-10-20-0  
set vdom "root"  
set vrf 10  
set ip 10.1.1.1/30  
next  
edit link-10-20-1  
set vdom "root"  
set vrf 20  
set ip 10.1.1.2/30  
next  
end 
```

4. Create the prefix lists: 

These objects define the subnet and mask that are leaked. 

```tcl
config router prefix-list  
edit VRF10_Route  
config rule  
edit 1  
set prefix 192.168.101.0 255.255.255.0  
next  
end  
next  
edit VRF20_Route  
config rule  
edit 1  
set prefix 192.168.102.0 255.255.255.0 
```

```txt
next end next end 
```

5. Create the route map: 

The route map can be used to group one or more prefix lists. 

```tcl
config router route-map  
edit "Leak_from_VRF10_to_VRF20"  
config rule  
edit 1  
set match-ip-address "VRF10_Route"  
next  
end  
next  
edit "Leak_from_VRF20_to_VRF10"  
config rule  
edit 1  
set match-ip-address "VRF20_Route"  
next  
end  
next 
```

6. Configure the VRF leak in BGP, specifying a source VRF, destination VRF, an the route map to use: 

```tcl
config router bgp
config vrf
edit "10"
config leak-target
edit "20"
set route-map "Leak_from_VRF10_to_VRF20"
set interface "link-10-20-0"
next
end
next
edit "20"
config leak-target
edit "10"
set route-map "Leak_from_VRF20_to_VRF10"
set interface "link-10-20-1"
next
end
next
end 
```

7. Create policies to allow traffic between the VRFs. 

Without a policy permitting traffic on the route between the VRFs, the VRFs are still isolated. 

# Route leaking between multiple VRFs

In this example, routing leaking between three VRFs in a star topology is configured. This allows the solution to be scaled to more VRFs without building full mesh, one-to-one connections between each pair of VRFs. VLAN subinterfaces are created on VDOM links to connect each VRF to the central VRF, allowing routes to be leaked from a VRF to the central VRF, and then to the other VRFs. Static routes are used for route leaking in this example. 

For instructions on creating route leaking between two VRFs, see Route leaking between VRFs with BGP on page 725. 

# Physical topology:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/cb0de0ad412a2eaff7e832833c2524886fdeb711a34803208869ce2163eb25bb.jpg)


# Logical topology:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/07e78ac260992940f040c4f88c46b78de0693171080947934121e7cde8cc1c78.jpg)


In this example, a specific route is leaked from each of the VRFs to each of the other VRFs. VLAN subinterfaces are created based on VDOM links to connect each VRF to the core VRF router. 

NPU inter-VDOM links are used to accelerate traffic between VRFs. The setup could be configured by creating non-NPU VDOM links, but this is not recommended as these links are not offloaded to the NPU. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/31418d2f622bcbcfd9994428ba7a261e6794457790bbc45ba57a1b3338bcb1fe.jpg)


This example includes using the single-vdom-npuvlink option of the config system global command to enable NPU inter-VDOM links. You can also enable NPU inter-VDOM links by enabling multi-VDOM mode. Enabling multi-VDOM mode just to support VRF route leaking is not recommended. 

# To configure the FortiGate:

1. Enable NPU inter-VDOM links: 

```txt
config system global set single-vdom-npuvlink enable end 
```

You can enter the following command to view the NPU inter-VDOM links that are now available: 

```txt
show system interface config system interface edit "npu0_vlink0" set vdom "root" set type physical next edit "npu0_vlink1" set vdom "root" set type physical next end 
```

2. Allow interface subnets to use overlapping IP addresses: 

```txt
config vdom  
edit root  
config system settings  
set allow-subnet-overlap enable  
end 
```

3. Configure the inter-connecting VLAN subinterfaces between VRF based on VDOM-LINK: 

```tcl
config system interface  
edit "vlink0_Vlan_10"  
set vdom "root"  
set vrf 10  
set ip 10.1.1.1 255.255.255.252  
set allowaccess ping https ssh http  
set alias "vlink0_Vlan_10"  
set role lan  
set interface "npu0_vlink0"  
set vlanid 10  
next  
edit "vlink1_Vlan_10" 
```

```tcl
set vdom "root"  
set vrf 31  
set ip 10.1.1.2 255.255.255.252  
set allowaccess ping https ssh http  
set alias "vlink1_Vlan_10"  
set role lan  
set interface "npu0_vlink1"  
set vlanid 10  
next  
edit "vlink0_Vlan_11"  
set vdom "root"  
set vrf 11  
set ip 11.1.1.1 255.255.255.252  
set allowaccess ping https ssh http  
set alias "vlink0_Vlan_11"  
set role lan  
set interface "npu0_vlink0"  
set vlanid 11  
next  
edit "vlink1_Vlan_11"  
set vdom "root"  
set vrf 31  
set ip 11.1.1.2 255.255.255.252  
set allowaccess ping https ssh http  
set alias "vlink1_Vlan_11"  
set role lan  
set interface "npu0_vlink1"  
set vlanid 11  
next  
edit "vlink0_Vlan_12"  
set vdom "root"  
set vrf 12  
set ip 12.1.1.1 255.255.255.252  
set allowaccess ping https ssh http  
set alias "vlink0_Vlan_12"  
set role lan  
set interface "npu0_vlink0"  
set vlanid 12  
next  
edit "vlink1_Vlan_12"  
set vdom "root"  
set vrf 31  
set ip 12.1.1.2 255.255.255.252  
set allowaccess ping https ssh http  
set alias "vlink1_Vlan_12"  
set role lan  
set interface "npu0_vlink1"  
set vlanid 12  
next 
```

4. Configure a zone to allow intrazone traffic between VLANs in the central VRF: 

```txt
config system zone edit "Core-VRF-Router" set intrazone allow set interface "vlink1_Vlan_10" "vlink1_Vlan_11" "vlink1_Vlan_12" next end 
```

5. Add allow policies for the VRF31 core router: 

```txt
config firewall policy  
edit0  
set name"any_to_core_vrf31"  
set srcintf"any"  
set dstintf"Core- VRF-Router"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule"always"  
set service "ALL"  
set logtraffic all  
next  
edit0  
set name"core_vrf31_to_any"  
set srcintf"Core- VRF-Router"  
set dstintf"any"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule"always"  
set service "ALL"  
set logtraffic all  
next  
end 
```

6. Configure VRF10, VRF11, and VRF12 on the Internal and WAN VLAN sub-interfaces: 

```tcl
config system interface  
edit "Internal_VRF10"  
set vdom "root"  
set vrf 10  
set ip 172.16.10.1 255.255.255.0  
set allowaccess ping https ssh http  
set alias "Internal_VRF10"  
set role lan  
set interface "internal"  
set vlanid 10  
next  
edit "Internal_VRF11"  
set vdom "root"  
set vrf 11  
set ip 172.16.11.1 255.255.255.0  
set allowaccess ping https ssh http 
```

```tcl
set alias "Internal_VRF11"  
set role lan  
set interface "internal"  
set vlanid 11  
next  
edit "Internal_VRF12"  
set vdom "root"  
set vrf 12  
set ip 172.16.12.1 255.255.255.0  
set allowaccess ping https ssh http  
set alias "Internal_VRF12"  
set role lan  
set interface "internal"  
set vlanid 12  
next  
edit "wan1_VRF10"  
set vdom "root"  
set vrf 10  
set ip 202.100.10.1 255.255.255.0  
set allowaccess ping  
set alias "wan1_VRF10"  
set role wan  
set interface "wan1"  
set vlanid 10  
next  
edit "wan1_VRF11"  
set vdom "root"  
set vrf 11  
set ip 202.100.11.1 255.255.255.0  
set allowaccess ping  
set alias "wan1_VRF11"  
set role wan  
set interface "wan1"  
set vlanid 11  
next  
edit "wan1_VRF12"  
set vdom "root"  
set vrf 12  
set ip 202.100.12.1 255.255.255.0  
set allowaccess ping  
set alias "wan1_VRF12"  
set role wan  
set interface "wan1"  
set vlanid 12  
next  
end 
```

7. Configure static routing and route leaking between each VRF and Core-VRF-Router: 

```txt
config router static edit 1 set dst 172.16.10.0 255.255.255.0 
```

```batch
set gateway 10.1.1.1 set device "vlink1_Vlan_10" set comment "VRF31CORE_Router" next edit 2 set dst 172.16.11.0 255.255.255.0 set gateway 11.1.1.1 set device "vlink1_Vlan_11" set comment "VRF31CORE_Router" next edit 3 set dst 172.16.12.0 255.255.255.0 set gateway 12.1.1.1 set device "vlink1_Vlan_12" set comment "VRF31CORE_Router" next edit 4 set dst 172.16.11.0 255.255.255.0 set gateway 10.1.1.2 set device "vlink0_Vlan_10" set comment "VRF10_Route_Leaking" next edit 5 set dst 172.16.12.0 255.255.255.0 set gateway 10.1.1.2 set device "vlink0_Vlan_10" set comment "VRF10_Route_Leaking" next edit 6 set dst 172.16.10.0 255.255.255.0 set gateway 11.1.1.2 set device "vlink0_Vlan_11" set comment "VRF11_Route_Leaking" next edit 7 set dst 172.16.12.0 255.255.255.0 set gateway 11.1.1.2 set device "vlink0_Vlan_11" set comment "VRF11_Route_Leaking" next edit 8 set dst 172.16.10.0 255.255.255.0 set gateway 12.1.1.2 set device "vlink0_Vlan_12" set comment "VRF12_Route_Leaking" next edit 9 set dst 172.16.11.0 255.255.255.0 set gateway 12.1.1.2 set device "vlink0_Vlan_12" set comment "VRF12_Route_Leaking" 
```

```txt
next  
edit 10  
set gateway 202.100.10.254  
set device "wan1_VRF10"  
set comment "VRF10，默认_Route"  
next  
edit 11  
set gateway 202.100.11.254  
set device "wan1_VRF11"  
set comment "VRF11，默认_Route"  
next  
edit 12  
set gateway 202.100.12.254  
set device "wan1_VRF12"  
set comment "VRF12，默认_Route"  
next  
end
```

In the GUI, go to Network $>$ Static Routes to view the static routes: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/4b3c56112f04cdc75994140f276fed42d41a6406088fcd0fafd5e4d59c92dae6.jpg)


8. Configure firewall policies for VRF10, VRF11, and VRF12 

```tcl
config firewall policy  
edit6 set name"VRF10_to_Internet_Policy" set srcintf "Internal_VRF10" set dstintf "wan1_VRF10" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set logtraffic all set nat enable next edit7 set name"VRF10_to_VRF_Leaking_Route" set srcintf "Internal_VRF10" set dstintf "vlink0_Vlan_10" 
```

```tcl
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all  
next  
edit 8  
set name "VRF_Leaking_Route_to_VRF10"  
set srcintf "vlink0_Vlan_10"  
set dstintf "Internal_VRF10"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all  
next  
edit 9  
set name "VRF11_to_Internet_Policy"  
set srcintf "Internal_VRF11"  
set dstintf "wan1_VRF11"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set nat enable  
next  
edit 10  
set name "VRF11_to_VRF_Leaking_Route"  
set srcintf "Internal_VRF11"  
set dstintf "vlink0_Vlan_11"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all  
next  
edit 11  
set name "VRF_Leaking_Route_to_VRF11"  
set srcintf "vlink0_Vlan_11"  
set dstintf "Internal_VRF11"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all 
```

```txt
next   
edit 12 set name "VRF12_to_Internet_Policy" set srcintf "Internal_VRF12" set dstintf "wan1_VRF12" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set logtraffic all set nat enable   
next   
edit 13 set name "VRF12_to_VRF_Leaking_Route" set uuid 92bccf8e-b27b-51eb-3c56-6d5259af6299 set srcintf "Internal_VRF12" set dstintf "vlink0_Vlan_12" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set logtraffic all   
next   
edit 14 set name "VRF_Leaking_Route_to_VRF12" set srcintf "vlink0_Vlan_12" set dstintf "Internal_VRF12" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set logtraffic all   
next   
end 
```

In the GUI, go to Policy & Objects $>$ Firewall Policy to view the policies. 

# To check the results:

1. On the FortiGate, check the routing table to see each VRF: 

```markdown
# get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default 
```

```txt
Routing table for VRF=0 C 10.6.30.0/24 is directly connected, mgmt 
```

```txt
Routing table for VRF=10  
S* 0.0.0.0/0 [10/0] via 202.100.10.254, wan1_VRF10  
C 10.1.1.0/30 is directly connected, vlink0_Vlan_10  
C 172.16.10.0/24 is directly connected, Internal_VRF10  
S 172.16.11.0/24 [10/0] via 10.1.1.2, vlink0_Vlan_10  
S 172.16.12.0/24 [10/0] via 10.1.1.2, vlink0_Vlan_10  
C 202.100.10.0/24 is directly connected, wan1_VRF10 
```

```txt
Routing table for VRF=11  
S* 0.0.0.0/0 [10/0] via 202.100.11.254, wan1_VRF11  
C 11.1.1.0/30 is directly connected, vlink0_Vlan_11  
S 172.16.10.0/24 [10/0] via 11.1.1.2, vlink0_Vlan_11  
C 172.16.11.0/24 is directly connected, Internal_VRF11  
S 172.16.12.0/24 [10/0] via 11.1.1.2, vlink0_Vlan_11  
C 202.100.11.0/24 is directly connected, wan1_VRF11 
```

```txt
Routing table for VRF=12  
S* 0.0.0.0/0 [10/0] via 202.100.12.254, wan1_VRF12  
C 12.1.1.0/30 is directly connected, vlink0_Vlan_12  
S 172.16.10.0/24 [10/0] via 12.1.1.2, vlink0_Vlan_12  
S 172.16.11.0/24 [10/0] via 12.1.1.2, vlink0_Vlan_12  
C 172.16.12.0/24 is directly connected, Internal_VRF12  
C 202.100.12.0/24 is directly connected, wan1_VRF12 
```

```txt
Routing table for VRF=31  
C 10.1.1.0/30 is directly connected, vlink1_Vlan_10  
C 11.1.1.0/30 is directly connected, vlink1_Vlan_11  
C 12.1.1.0/30 is directly connected, vlink1_Vlan_12  
S 172.16.10.0/24 [10/0] via 10.1.1.1, vlink1_Vlan_10  
S 172.16.11.0/24 [10/0] via 11.1.1.1, vlink1_Vlan_11  
S 172.16.12.0/24 [10/0] via 12.1.1.1, vlink1_Vlan_12 
```

2. From the FW10-PC: 

```txt
ifconfig ens32  
ens32: flags=4163<UP,BROADCAST, RUNNING,MULTICAST> mtu 1500  
inet 172.16.10.100 netmask 255.255.255.0 broadcast 172.16.10.255  
inet6 fe80::dbed:c7fe:170e:e61c prefixlen 64 scopeid 0x20<link>  
ether 00:0c:29:2a:3a:17 txqueuelen 1000 (Ethernet)  
RX packets 1632 bytes 160001 (156.2 KiB)  
RX errors 0 dropped 52 overruns 0 frame 0  
TX packets 2141 bytes 208103 (203.2 KiB)  
TX errors 0 dropped 0 overruns 0 carrier 0 collisions 0 
```

```txt
route -n  
Kernel IP routing table  
Destination Gateway Genmask Flags Metric Ref Use Iface  
0.0.0.0 172.16.10.1 0.0.0.0 UG 100 0 0 ens32 
```

<table><tr><td>172.16.10.0</td><td>0.0.0.0</td><td>255.255.255.0</td><td>U</td><td>100</td><td>0</td><td>0 ens32</td></tr><tr><td>192.168.122.0</td><td>0.0.0.0</td><td>255.255.255.0</td><td>U</td><td>0</td><td>0</td><td>0 virbr0</td></tr></table>

a. Ping a public IP address through VRF10: 

# ping 8.8.8.8  
PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.  
64 bytes from 8.8.8.8: icmp_seq=1 ttl=113 time=4.33 ms  
64 bytes from 8.8.8.8: icmp_seq=2 ttl=113 time=4.17 ms  
64 bytes from 8.8.8.8: icmp_seq=3 ttl=113 time=4.04 ms  
^C  
--- 8.8.8.8 ping statistics ---  
3 packets transmitted, 3 received, $0\%$ packet loss, time 2002ms  
rtt min/avg/max/mdev = 4.049/4.188/4.336/0.117 ms 

b. Ping the internet gateway through VRF10: 

ping 202.100.10.254  
PING 202.100.10.254 (202.100.10.254) 56(84) bytes of data.  
64 bytes from 202.100.10.254: icmp_seq=1 ttl=254 time=0.294 ms  
64 bytes from 202.100.10.254: icmp_seq=2 ttl=254 time=0.225 ms  
64 bytes from 202.100.10.254: icmp_seq=3 ttl=254 time=0.197 ms ^C  
--- 202.100.10.254 ping statistics ---  
3 packets transmitted, 3 received, $0\%$ packet loss, time 2000ms  
rtt min/avg/max/mdev = 0.197/0.238/0.294/0.044 ms 

c. Ping the FW11-PC on VRF11 from VRF10: 

ping 172.16.11.100  
PING 172.16.11.100 (172.16.11.100) 56(84) bytes of data.  
64 bytes from 172.16.11.100: icmp_seq=1 ttl=61 time=0.401 ms  
64 bytes from 172.16.11.100: icmp_seq=2 ttl=61 time=0.307 ms  
64 bytes from 172.16.11.100: icmp_seq=3 ttl=61 time=0.254 ms  
64 bytes from 172.16.11.100: icmp_seq=4 ttl=61 time=0.277 ms  
64 bytes from 172.16.11.100: icmp_seq=5 ttl=61 time=0.262 ms  
^C  
--- 172.16.11.100 ping statistics ---  
5 packets transmitted, 5 received, $0\%$ packet loss, time 3999ms  
rtt min/avg/max/mdev = 0.254/0.300/0.401/0.054 ms 

3. On the FortiGate, sniff traffic between VRF10 and VRF11: 

```markdown
# diagnose sniffer packet any "icmp and host 172.16.11.100" 4 1 0 interfaces=[any] filters=[icmp and host 172.16.11.100] 10.086656 Internal_VRF10 in 172.16.10.100 -> 172.16.11.100: icmp: echo request 10.086705 vlink0_Vlan_10 out 172.16.10.100 -> 172.16.11.100: icmp: echo request 10.086706 npu0_vlink0 out 172.16.10.100 -> 172.16.11.100: icmp: echo request 10.086711 vlink1_Vlan_10 in 172.16.10.100 -> 172.16.11.100: icmp: echo request 10.086739 vlink1_Vlan_11 out 172.16.10.100 -> 172.16.11.100: icmp: echo request 10.086740 npu0_vlink1 out 172.16.10.100 -> 172.16.11.100: icmp: echo request 
```

```txt
10.086744 vlink0_Vlan_11 in 172.16.10.100 -> 172.16.11.100: icmp: echo request  
10.086929 Internal_VRF11 out 172.16.10.100 -> 172.16.11.100: icmp: echo request  
10.086930 internal out 172.16.10.100 -> 172.16.11.100: icmp: echo request  
10.087053 Internal_VRF11 in 172.16.11.100 -> 172.16.10.100: icmp: echo reply  
10.087061 vlink0_Vlan_11 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply  
10.087062 npu0_vlink0 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply  
10.087066 vlink1_Vlan_11 in 172.16.11.100 -> 172.16.10.100: icmp: echo reply  
10.087071 vlink1_Vlan_10 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply  
10.087072 npu0_vlink1 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply  
10.087076 vlink0_Vlan_10 in 172.16.11.100 -> 172.16.10.100: icmp: echo reply  
10.087176 Internal_VRF10 out 172.16.11.100 -> 172.16.10.100: icmp: echo reply  
10.087177 internal out 172.16.11.100 -> 172.16.10.100: icmp: echo reply ^C  
20 packets received by filter  
0 packets dropped by kernel 
```

# VRF with IPv6

IPv6 routes support VRF. Static, connected, OSPF, and BGP routes can be isolated in different VRFs. BGP IPv6 routes can be leaked from one VRF to another. 

```txt
config router bgp  
config vrf6  
edit <origin vrf-id>  
config leak-target  
edit <target vrf-id>  
set route-map <route-map>  
set interface <interface>  
next  
end  
next  
end 
```

The origin or target VRF ID is an integer value from 0 - 31. 

```txt
config router static6 edit <id> set vrf <vrf-id> next end 
```

# Using a VRF leak on BGP

In this example, the route 2000:5:5:5::/64 learned from Router 1 is leaked to VRF 20 through the interface vlan552. Conversely, the route 2009:3:3:3::/64 learned from Router 2 is leaked to VRF 10 through interface vlan55. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/7996d433d29b8a7012b8b6bbd83c201ae267fc34c3c29f414db50d0497171e16.jpg)


# To configure VRF leaking in BGP:

1. Configure the BGP neighbors: 

```txt
config router bgp  
set as 65412  
config neighbor  
edit "2000:10:100:1::1"  
set activate disable  
set remote-as 20  
set update-source "R150"  
next  
edit "2000:10:100:1::5"  
set activate disable  
set soft-reconfiguration enable  
set interface "R160"  
set remote-as 20  
next  
end  
end 
```

2. Configure the VLAN interfaces: 

```tcl
config system interface  
edit "vlan55"  
set vdom "root"  
set vrf 10  
set ip 55.1.1.1 255.255.255.0  
set device-identification enable  
set role lan  
set snmp-index 51  
config ipv6  
set ip6-address 2000:55::1/64  
end  
set interface "npu0_vlink0"  
set vlanid 55  
next  
edit "vlan552"  
set vdom "root" 
```

```txt
set vrf 20  
set ip 55.1.1.2 255.255.255.0  
set device-identification enable  
set role lan  
set snmp-index 53  
config ipv6  
set ip6-address 2000:55::2/64  
end  
set interface "npu0_vlink1"  
set vlanid 55  
next  
end 
```

3. Configure the IPv6 prefixes: 

```txt
config router prefix-list6  
edit "1"  
config rule  
edit 1  
set prefix6 2000:5:5:5::/64  
unset ge  
unset le  
next  
end  
next  
edit "2"  
config rule  
edit 1  
set prefix6 2009:3:3:3::/64  
unset ge  
unset le  
next  
end  
next  
end 
```

4. Configure the route maps: 

```txt
config router route-map  
edit "from106"  
config rule  
edit 1  
set match-ip6-address "1"  
next  
end  
next  
edit "from206"  
config rule  
edit 1  
set match-ip6-address "2"  
next  
end 
```

```txt
next end 
```

5. Configure the IPv6 route leaking (leak route 2000:5:5:5::/64 learned from Router 1 to VRF 20, then leak route 2009:3:3:3::/64 learned from Router 2 to VRF 10): 

```txt
config router bgp  
config vrf6  
edit "10"  
config leak-target  
edit "20"  
set route-map "from106"  
set interface "vlan55"  
next  
end  
next  
edit "20"  
config leak-target  
edit "10"  
set route-map "from206"  
set interface "vlan552"  
next  
end  
next  
end 
```

# To verify the VRF leaking:

1. Check the routing table before the leak: 

```txt
get router info6 routing-table bgp   
Routing table for VRF=10   
B 2000:5:5:5::/64 [20/0] via fe00::2000:0000:0000:00, R150, 00:19:45   
Routing table for VRF=20   
B 2008:3:3:3::/64 [20/0] via fe00::3000:0000:0000:00, R160, 00:18:49   
B 2009:3:3:3::/64 [20/0] via fe00::3000:0000:0000:00, R160, 00:18:49 
```

2. Check the routing table after the leak: 

```txt
get router info6 routing-table bgp   
Routing table for VRF=10   
B 2000:5:5:5::/64 [20/0] via fe00::2000:0000:0000:0, R150, 00:25:45   
B 2009:3:3:3::/64 [20/0] via fe80::10:0000:0000:4245, vlan55, 00:00:17   
Routing table for VRF=20   
B 2000:5:5:5::/64 [20/0] via fe80::10:0000:0000:4244, vlan552, 00:00:16   
B 2008:3:3:3::/64 [20/0] via fe00::3000:0000:0000:00, R160, 00:24:49   
B 2009:3:3:3::/64 [20/0] via feo::3000:0000:0000:00, R160, 00:24:49 
```

# Using VRF on a static route

In this example, a VRF is defined on static route 22 so that it will only appear in the VRF 20 routing table. 


To configure the VRF on the static route:


```txt
config router static6  
edit 22  
set dst 2010:2:2:2::/64  
set blackhole enable  
set vrf 20  
next  
end 
```

# IBGP and EBGP support in VRF

Support is included for internal and external border gateway protocols (IBGP and EBGP) in virtual routing and forwarding (VRF). 

FortiGate can establish neighbor connections with other FortiGates or routers, and the learned routes are put into different VRF tables according to the neighbor's settings. 

This example uses the following topology: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/44ae2006cea4bbcdc27d2ceae6d7c2ed0ef6136f86af32127a73d8ee4e1b0db6.jpg)


l BGP routes learned from the Router1 neighbor are put into vrf10. 

l BGP routes learned from the Router2 neighbor are put into vrf20. 


To configure this example:


```txt
config system interface edit port1 set vrf 10 next edit port2 set vrf 20 next end 
```

```txt
config router bgp  
config neighbor  
edit "192.168.1.1"  
set update-source port1  
next  
edit "192.168.2.1"  
set interface port2  
next  
end  
end 
```

# Results

Using the above topology: 

l Both Router1 and Router2 establish OSPF and BGP neighbor with the FortiGate. 

l Router1 advertises 10.10.1.0/24 into OSPF and 10.10.2.0/24 into BGP. 

l Router2 advertises 20.20.1.0/24 into OSPF and 20.20.2.0/24 into BGP. 

When port1 and port2 have not set VRF, all of the routing is in VRF $\mathtt { = 0 }$ : 

# get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF $= 0$ S\* 0.0.0.0/0 [5/0] via 10.0.1.254, port9   
C 10.0.1.0/24 is directly connected, port9   
O 10.10.1.0/24 [110/10] via 192.168.1.1, port1, 00:18:31   
B 10.10.2.0/24 [20/200] via 192.168.1.1, port1, 00:01:31   
O 20.20.1.0/22 [110/10] via 192.168.2.1, port2, 00:19:05   
B 20.20.2.0/24 [20/200] via 192.168.2.1, port2, 00:01:31   
C 192.168.1.0/24 is directly connected, port1   
C 192.168.2.0/24 is directly connected, port2 

After VRF is set for BGP, BGP routes are added to the VRF tables along with OSPF and connected routes: 

# get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF $= 0$ S\* 0.0.0.0/0 [5/0] via 10.0.1.254, port9   
C 10.0.1.0/24 is directly connected, port9 

```txt
Routing table for VRF=10  
O 10.10.1.0/24 [110/10] via 192.168.1.1, port1, 00:18:31  
B 10.10.2.0/24 [20/200] via 192.168.1.1, port1, 00:01:31  
C 192.168.1.0/24 is directly connected, port1  
Routing table for VRF=20  
O 20.20.1.0/22 [110/10] via 192.168.2.1, port2, 00:19:05  
B 20.20.2.0/24 [20/200] via 192.168.2.1, port2, 00:01:31  
C 192.168.2.0/24 is directly connected, port2 
```

# BGP neighbor groups

This feature is also supported in the BGP neighbor groups. For example: 

```txt
config router bgp  
config neighbor-group  
edit "FGT"  
set update-source "port1"  
next  
end  
config neighbor-range  
edit 1  
set prefix 172.16.201.0 255.255.255.0  
set neighbor-group "FGT"  
next  
end  
end 
```

Note that the set interface command is not supported. 

# Support cross-VRF local-in and local-out traffic for local services

When local-out traffic such as SD-WAN health checks, SNMP, syslog, and so on are initiated from an interface on one VRF and then pass through interfaces on another VRF, the reply traffic will be successfully forwarded back to the original VRF. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/3712acf87bfe79d44da0d2cab1e783cfb6a2ac67701d419315d440cb07b10f14.jpg)


VRF 0 is a special VRF. By default, all routing is done in VRF 0. So all routes in different VRFs, such as VRF 10 or VRF 20, will all be included in VRF 0. VRF 0 cannot be used in the cross-VRF case. 

For local-in and local-out traffic, all routes relating to one VRF are isolated from other VRFs so interfaces in one VRF cannot reach interfaces in a different VRF, except for VRF 0. 

# Example

In this example, there is an NPU inter-VDOM link that is configured on the root VDOM. Two VLANs, vrf10 and vrf20, are created on either ends of the NPU inter-VDOM link, each belonging to a different VRF. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/4ea5838c5a2bd12839a84df0025ac8a7b0d7e4c5bb2f7e65f0d5956cd8b0f5a7.jpg)


When pinging from the vrf10 interface in VRF 10 to the destination server 172.16.202.2, since there is a single static route for VRF 10 with a gateway of vrf20/10.32.70.2, traffic is sent to the next hop and subsequently routed through port12 to the server. 

As seen in the sniffer trace, the ICMP replies are received on port12 in VRF 20, then pass through vrf20, and are ultimately forwarded back to vrf10 in VRF 10. The traffic flow demonstrates that local-out traffic sourced from one VRF passing through another VRF can return back to the original VRF. 

# To configure cross-VRF local-out traffic for local services:

1. Configure the interfaces: 

```txt
config system interface edit "vrf10" set vdom "root" set vrf 10 set ip 10.32.70.1 255.255.255.0 set allowaccess ping set device-identification enable set role lan set snmp-index 35 set interface "npu0_vlink0" set vlanid 22 next edit "vrf20" set vdom "root" set vrf 20 set ip 10.32.70.2 255.255.255.0 set allowaccess ping set device-identification enable set role lan set snmp-index 36 set interface "npu0_vlink1" set vlanid 22 next edit "port12" set vdom "root" set vrf 20 set ip 172.16.202.1 255.255.255.0 set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric 
```

```txt
ftm speed-test set type physical set alias "TO_FGT_D_port22" set snmp-index 14 config ipv6 set ip6-address 2003:172:16:202::1/64 set ip6-allowaccess ping end next end 
```

2. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set srcintf "vrf20"  
set dstintf "port12"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
next  
end 
```

3. Configure the static route: 

```txt
config router static edit 2 set gateway 10.32.70.2 set distance 3 set device "vrf10" next end 
```

# To test the configuration:

1. Execute a ping from the vrf10 interface in VRF 10 to the destination server (172.16.202.2): 

execute ping-options interface vrf10 # execute ping 172.16.202.2 PING 172.16.202.2 (172.16.202.2): 56 data bytes 64 bytes from 172.16.202.2: icmp_seq=0 ttl=254 time=0.1 ms 64 bytes from 172.16.202.2: icmp_seq=1 ttl=254 time=0.0 ms --- 172.16.202.2 ping statistics --- 2 packets transmitted, 2 packets received, $0\%$ packet loss round-trip min/avg/max = 0.0/0.0/0.1 ms 

2. Run a sniffer trace on 172.16.202.2 for ICMP: 

```csv
diagnose sniffer packet any "host 172.16.202.2 and icmp" 4 interfaces=[any] filters=[host 172.16.202.2 and icmp]  
3.393920 vrf10 out 10.32.70.1 -> 172.16.202.2: icmp: echo request  
3.393922 npu0_vlink0 out 10.32.70.1 -> 172.16.202.2: icmp: echo request  
3.393927 vrf20 in 10.32.70.1 -> 172.16.202.2: icmp: echo request  
3.393943 port12 out 10.32.70.1 -> 172.16.202.2: icmp: echo request  
3.393977 port12 in 172.16.202.2 -> 10.32.70.1: icmp: echo reply  
3.393987 vrf20 out 172.16.202.2 -> 10.32.70.1: icmp: echo reply  
3.393988 npu0_vlink1 out 172.16.202.2 -> 10.32.70.1: icmp: echo reply  
3.393993 vrf10 in 172.16.202.2 -> 10.32.70.1: icmp: echo reply  
4.393941 vrf10 out 10.32.70.1 -> 172.16.202.2: icmp: echo request  
4.393942 npu0_vlink0 out 10.32.70.1 -> 172.16.202.2: icmp: echo request  
4.393948 vrf20 in 10.32.70.1 -> 172.16.202.2: icmp: echo request  
4.393957 port12 out 10.32.70.1 -> 172.16.202.2: icmp: echo request  
4.393980 port12 in 172.16.202.2 -> 10.32.70.1: icmp: echo reply  
4.393987 vrf20 out 172.16.202.2 -> 10.32.70.1: icmp: echo reply  
4.393987 npu0_vlink1 out 172.16.202.2 -> 10.32.70.1: icmp: echo reply  
4.393994 vrf10 in 172.16.202.2 -> 10.32.70.1: icmp: echo reply 
```

# Support specific VRF ID for local-out traffic

A Virtual Routing and Forwarding (VRF) instance can be specified for local-out traffic to provide traffic segregation, optimized routing, and enhanced policy enforcement. 

The following configuration commands include the option to set a VRF instance number: 

```txt
config system interface edit "port2" set dhcp-relay-vrf-select next end 
```

```txt
dhcp-relay-vrf-select <integer> 
```

```txt
VRF ID used for connection to sever. Set VRF instance number (0 to 511, default = 0). 
```

```txt
config system settings set dhcp-proxy-vrf-select <integer> end 
```

```txt
dhcp-proxy-vrf-select <integer> 
```

```txt
VRF ID used for connection to sever. Set VRF instance number (0 to 511, default = 0). 
```

```txt
config system dns set vrf-select <integer>   
end   
config system fortiguard set vrf-select <integer> 
```

```txt
end   
config system snmp community edit id> config hosts edit id> set vrf-select integer> next config hosts6 edit id> set vrf-select integer> next next end   
config system snmp user edit <name> set vrf-select integer> next end   
config system email-server set vrf-select integer> end   
config system vdom-dns set vrf-select integer> end   
config system external-resource set vrf-select integer> end   
config system fortindr set vrf-select integer> end   
config system central-management set vrf-select integer> end   
config system netflow|vdom-netflow config collectors edit id> set vrf-select next next end   
config system ntp config ntpserver edit id> 
```

```txt
set vrf-select <integer> next next end   
config system fortisandbox set vrf-select <integer> end   
config log syslogd setting set vrf-select <integer> end   
config log fortiguard setting set vrf-select <integer> end   
config log disk setting set vrf-select <integer> end   
config log tacacs+accounting setting set vrf-select <integer> end   
config log fortianalyzer|fortianalyzer2|fortianalyzer3|fortianalyzer-cloud setting set vrf-select <integer> end   
config system dns-database edit <name> set vrf-select <integer> end   
end   
config user external-identity-provider edit <name> set vrf-select <integer> end   
end   
config user fsso edit <name> set vrf-select <integer> end   
end 
```

```stltext
config user radius edit <name> set vrf-select <integer> config accounting-server edit id> set vrf-select <integer> end end end end   
end   
config user tacacs+ edit <name> set vrf-select <integer> end end   
config vpn certificate setting set vrf-select <integer>   
end   
config vpn kmip-server edit <name> set vrf-select <integer> end end 
```

vrf-select <integer> 

VRF ID used for connection to sever. Set VRF instance number (0 to 511, default $= 0$ ). 

The following execute commands now include the option to specify a VRF instance number: 

```erb
# execute ping-options vrf <integer>
# execute ping6-options vrf <integer>
# execute traceroute-options vrf <integer> 
```

vrf <integer> 

VRF ID (0 to 511). 

The following execute command now includes the option to specify a VRF instance number: 

# execute tracert6 -v <integer> 

-v <integer> 

VRF ID (0 to 511). 

The following diagnose commands now include the option to specify a VRF instance number: 

```txt
# diagnose ip proute match <dst> <src> <iif> <proto> <dport> <sport> <vrf>
# diagnose ipv6 proute match <dst> <src> <iif> <proto> <dport> <sport> <vrf>
# diagnose test authserver radius-direct <server_name or IP> <port number (0 default port)> <udp | tcp | tls> <secret> <pap | chap | mschap | mschap2> <vrf> <user> <password 
```

vrf <integer> 

VRF ID (0 to 511). 

# Example 1: RADIUS server and VRF ID

In this example, the local-out traffic flows through the VRF interface to its destination. The VRF server can be reached by port1 (VRF 22), but not port2 (VRF 0). 

# To configure a VRF ID for a RADIUS server:

1. Specify a VRF ID for the RADIUS server: 

```txt
config user radius  
edit "FAC"  
set server "192.168.100.129"  
set secret ftntxxxxxx  
set password-renewal disable  
set vrf-select 22  
next  
end 
```

2. Get the static routing table: 

get router info routing-table static   
Routing table for VRF $\coloneqq 0$ $\mathsf{S}^{*}$ 0.0.0.0/0 [5/0] via 10.100.1.249, npu0_vlink0, [1/0]   
S 192.168.100.0/24 [10/0] via 172.16.205.11, port2, [1/0]   
Routing table for VRF $= 22$ $\mathsf{S}^{*}$ 0.0.0.0/0 [2/0] via 172.16.200.254, port1, [1/0] 

# Example 2: ping command and VRF ID

In this example, the local-out traffic flows through the VRF interface to its destination. IP address 3.3.3.3 can be reached by port1 (VRF 22). 

# To use a VRF ID with ping:

1. Get the static routing table: 

get router info routing-table static   
Routing table for VRF $\coloneqq 0$ $\mathsf{S}^{*}$ 0.0.0.0/0 [5/0] via 10.100.1.249, npu0_vlink0, [1/0]   
S 3.3.3.0/24 [10/0] via 172.16.205.11, port2, [1/0]   
S 192.168.100.0/24 [10/0] via 172.16.205.11, port2, [1/0]   
Routing table for VRF $= 22$ $\mathsf{S}^{*}$ 0.0.0.0/0 [2/0] via 172.16.200.254, port1, [1/0] 

2. Specify a VRF ID for the interface with ping access allowed: 

```txt
config system interface  
edit "loop2"  
set vdom "root"  
set vrf 22  
set ip 1.1.1.2 255.255.255.255  
set allowaccess ping https http  
set type loopback  
set snmp-index 84  
next  
end 
```

3. Execute the ping command: 

```python
# execute ping-options vrf 22
# execute ping-options source 1.1.1.2
# execute ping 3.3.3.3
PING 3.3.3.3 (3.3.3.3): 56 data bytes
64 bytes from 3.3.3.3: icmp_seq=0 ttl=255 time=0.1 ms 
```

# Example 3: traceroute command and VRF ID

The VRF ID can be used with the traceroute command. 

# To use a VRF ID with traceroute:

1. Get the routing table details for IP address 3.3.3.3: 

get router info routing-table details 3.3.3.3   
Routing table for VRF $\coloneqq$ 0   
Routing entry for 3.3.3.3/32 Known via "ospf",distance 110, metric 10200, best Last update 05:53:57 ago \* vrf 0 172.16.203.2, via agg1   
Routing table for VRF=22   
Routing entry for 3.3.3.3/32 Known via "ospf",distance 110, metric 11000, best Last update 05:31:31 ago \* vrf 22 172.16.200.4, via port1 \* vrf 22 172.16.200.40, via port1 

2. Execute a traceroute for VRF 22: 

```txt
execute traceroute 3.3.3.3 VRF 22, traceroute to 3.3.3.3 (3.3.3.3), 32 hops max, 3 probe packets per hop, 84 byte packets 1 3.3.3.3 0.135 ms 0.090 ms 0.073 ms 
```

# Example 4: diagnose command and VRF ID

Like the other examples in this topic, port1 is in VRF 22, and port2 is in VRF 0. This example demonstrates how the diagnose ip proute match command works with and without a specified VRF ID. 

# To use a VRF ID with a diagnose command:

1. Configure the router policy for port1 and port2: 

```txt
config router policy  
edit 1  
set dst "23.23.23.23/255.255.255.255"  
set gateway 172.16.200.55  
set output-device "port1"  
next  
edit 2  
set dst "23.23.23.23/255.255.255.255"  
set gateway 172.16.205.11  
set output-device "port2"  
next  
end 
```

2. Run the diagnose firewall proute list command: 

# diagnose firewalll proute list   
list route policy info(vf=root):   
id=1(0x01) dscp_tag $\coloneqq$ 0xfc 0xfc flags $= 0\times 0$ tos $= 0\times 00$ tos_mask $= 0\times 00$ protocol $= 0$ port $=$ src(0->0):dst (0->0)iif $= 0$ (any)   
path(1): oif $= 7$ (port1) gwy $= 172.16.200.55$ source wildcard(1): 0.0.0.0/0.0.0.0   
destination wildcard(1): 23.23.23.23/255.255.255.255   
hit_count=1 rule_last_used=2024-10-11 15:40:23   
id $= 2(0\times 02)$ dscp_tag $\coloneqq$ 0xfc 0xfc flags $= 0\times 0$ tos $= 0\times 00$ tos_mask $= 0\times 00$ protocol $= 0$ port $=$ src(0->0):dst (0->0)iif $= 0$ (any)   
path(1): oif $= 8$ (port2) gwy $= 172.16.205.11$ source wildcard(1): 0.0.0.0/0.0.0.0   
destination wildcard(1): 23.23.23.23/255.255.255.255   
hit_count $= 2$ rule_last_used $= 2024 - 10 - 11$ 15:40:39 

3. Run the diagnose ip route match command without a VRF ID: When the VRF is not specified, VRF 0 is used, and it will match port2. 

```txt
# diagnose ip proute match 23.23.23.23 2.2.2.22 port4 6 23 23  
dst=23.23.23.23 src=2.2.2.22 smac=00:00:00:00:00 iif=10 protocol=6 sport=23 dport=23 vrf=-1  
id=00000002 type=Policy Route  
seq-num=2 oif=8.port2)flags=0x0 
```

4. Run the diagnose ip route match command with a VRF ID: When VRF 22 is specified, it will match policy route with port1, which is in VRF 22: 

```txt
# diagnose ip proute match 23.23.23.23 2.2.2.22 port4 6 23 23 22  
dst=23.23.23.23 src=2.2.2.22 smac=00:00:00:00:00 iif=10 protocol=6 sport=23 dport=23 vrf=22  
id=00000001 type=Policy Route  
seq-num=1 oif=7.port1)flags=0x0 
```

# NetFlow

NetFlow allows you to collect IP network traffic statistics for an interface, and then export those statistics for analysis. NetFlow samplers, that sample every packet, are configured per interface. Full NetFlow is supported through the information maintained in the firewall session. 


To configure NetFlow:


```typescript
config system netflow set active-flow-timeout <integer> set inactive-flow-timeout <integer> set template-tx-timeout <integer> set template-tx-counter <integer> set session-cache-size {min | default | max} config collectors edit id> set collector-ip <IP address> set collector-port <port> set source-ip <IP address> set interface-select-method {auto | sdwan | specify} set interface <interface> next end end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/6624525eab8b82783ef1e8936f9d18a3d6326cda4b8ef4d9bfd8be1dcc11f552.jpg)


The source-ip-interface and source-ip commands are unavailable for NetFlow configurations when ha-direct is enabled. (See config system ha in the CLI Reference guide). 

The source-ip-interface and source-ip commands are also mutually exclusive; they cannot be used at the same time, but one or the other can be used together with the interface-select-method command 

```txt
active-flow-timeout <integer> Timeout to report active flows, in seconds (60 - 3600, default = 1800).  
inactive-flow-timeout <integer> Timeout for periodic report of finished flows, in seconds (10 - 600, default = 15).  
template-tx-timeout <integer> Timeout for periodic template flowset transmission, in seconds (60 - 86400, default = 1800). 
```

<table><tr><td>template-tx-counter
&lt;integer&gt;</td><td>Counter of flowset records, before resending a template flowset record (10 - 6000, default = 20).</td></tr><tr><td>session-cache-size {min | default | max}</td><td>Maximum RAM usage allowed for NetFlow session cache.
• min: Up to 0.5% of system RAM.
• default: Up to 1% of system RAM.
• max: Up to 2% of system RAM.</td></tr><tr><td>collector-ip &lt;ip&gt;</td><td>Collector IPv4 or IPv6 address.</td></tr><tr><td>collector-port &lt;port&gt;</td><td>NetFlow collector port number (0 - 65535).</td></tr><tr><td>source-ip &lt;ip&gt;</td><td>Source IPv4 or IPv6 address, for communication with the NetFlow agent.</td></tr><tr><td>interface-select-method {auto | sdwan | specify}</td><td>Routing of the NetFlow messages is determined by the selected method.
If neither source-ip-interface nor source-ip is configured, then the source address of the message is the IP address of the interface selected by the interface select method.
See Local out traffic on page 1380 for details.</td></tr><tr><td>source-ip-interface &lt;name&gt;</td><td>Utilize the IP address of the specified interface as the source when sending out the NetFlow messages. Routing of the messages does not change based on this setting.
The source-ip-interface is unavailable for NetFlow configurations when FortiGate is in transparent VDOM mode.</td></tr><tr><td>interface &lt;interface&gt;</td><td>The outgoing interface to reach the server.</td></tr></table>


To configure NetFlow in a specific, non-management VDOM:


```tcl
config vdom  
edit <vdom>  
    config system vdom-netflow  
    set vdom-netflow enable  
    config collectors  
    edit <id>  
        set collector-ip <IP address>  
        set collector-port <port>  
        set source-ip <IP address>  
        set interface-select-method {auto | sdwan | specify}  
        set interface <interface>  
    next  
end  
end  
next 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/0f948dd1162df3390a730150b6fc50bb27912876253132629183a736cd125c8b.jpg)


The vdom-netflow command is only available for non-management VDOMs. The management VDOM utilizes the global NetFlow settings. 

# To configure a NetFlow sampler on an interface:

```txt
config system interface edit <interface> set netflow-sampler {disable | tx | rx | both} next end disable Disable the NetFlow protocol on this interface (default).   
tx Monitor transmitted traffic on this interface.   
rx Monitor received traffic on this interface.   
both Monitor transmitted/received traffic on this interface. 
```

# To configure a source interface for syslog:

# 1. Configure the interface:

```txt
config system interface  
edit "loopback"  
set vdom "vdom1"  
set ip 10.10.10.2 255.255.255.0  
set allowaccess ping  
set type loopback  
next  
end 
```

# 2. Configure the syslog device:

```tcl
config log syslogd setting  
set status enable  
set server "172.16.200.55"  
set facility local6  
set source-ip-interface "loopback"  
end 
```

# Verification and troubleshooting

If data are not seen on the NetFlow collector after it has been configured, use the following sniffer commands to verify if the FortiGate and the collector are communicating: 

l By collector port: 

```markdown
# diagnose sniffer packet 'port <collector-port>' 60 a 
```

l By collector IP address: 

```markdown
# diagnose sniffer packet 'host <collector-ip>' 60 a 
```

NetFlow uses the sflow daemon. The current NetFlow configuration can be viewed using test level 3 or 4: 

```txt
diagnose test application sflowd 3 
```

```txt
# diagnose test application sflowd 4  
Netflow Cache Stats:  
vdoms=1 Collectors=1 Cached_intf=2 Netflow-enabled_intf=1 Live Sessions=0 Session cache max count:71950 
```

# NetFlow templates

NetFlow uses templates to capture and categorize the data that it collects. FortiOS supports the following NetFlow templates: 

<table><tr><td>Name</td><td>Template ID</td><td>Description</td></tr><tr><td>STAT_OPTIONS</td><td>256</td><td>Statistics information about exporter</td></tr><tr><td>APP_ID_OPTIONS</td><td>257</td><td>Application information</td></tr><tr><td>IPV4</td><td>258</td><td>No NAT IPv4 traffic</td></tr><tr><td>IPV6</td><td>259</td><td>No NAT IPv6 traffic</td></tr><tr><td>ICMP4</td><td>260</td><td>No NAT ICMPv4 traffic</td></tr><tr><td>ICMP6</td><td>261</td><td>No NAT ICMPv6 traffic</td></tr><tr><td>IPV4_NAT</td><td>262</td><td>Source/Destination NAT IPv4 traffic</td></tr><tr><td>IPV4_AF_NAT</td><td>263</td><td>AF NAT IPv4 traffic (4-&gt;&gt;6)</td></tr><tr><td>IPV6_NAT</td><td>264</td><td>Source/Destination NAT IPv6 traffic</td></tr><tr><td>IPV6_AF_NAT</td><td>265</td><td>AF NAT IPv6 traffic (6-&gt;&gt;4)</td></tr><tr><td>ICMP4_NAT</td><td>266</td><td>Source/Destination NAT ICMPv4 traffic</td></tr><tr><td>ICMP4_AF_NAT</td><td>267</td><td>AF NAT ICMPv4 traffic (4-&gt;&gt;6)</td></tr><tr><td>ICMP6_NAT</td><td>268</td><td>Source/Destination NAT ICMPv6 traffic</td></tr><tr><td>ICMPv6_AF_NAT</td><td>269</td><td>AF NAT ICMPv6 traffic (6-&gt;&gt;4)</td></tr></table>

# 256 - STAT_OPTIONS

<table><tr><td>Description</td><td>Statistics information about exporter</td></tr><tr><td>Scope Field Count</td><td>1</td></tr><tr><td>Data Field Count</td><td>7</td></tr><tr><td>Option Scope Length</td><td>4</td></tr><tr><td>Option Length</td><td>28</td></tr><tr><td>Padding</td><td>0000</td></tr></table>


Scope fields


<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>System</td><td>System (1)</td><td>2</td></tr></table>


Data fields


<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>TOTAL_BYTES_EXP</td><td>TOTAL_BYTES_EXP (40)</td><td>8</td></tr><tr><td>2</td><td>TOTAL_PKTS_EXP</td><td>TOTAL_PKTS_EXP (41)</td><td>8</td></tr><tr><td>3</td><td>TOTAL_FLOW_EXP</td><td>TOTAL_FLOW_EXP (42)</td><td>8</td></tr><tr><td>4</td><td>FLOWACTIVE_TIMEOUT</td><td>FLOWACTIVE_TIMEOUT (36)</td><td>2</td></tr><tr><td>5</td><td>FLOW_INACTIVE_TIMEOUT</td><td>FLOW_INACTIVE_TIMEOUT (37)</td><td>2</td></tr><tr><td>6</td><td>SAMPLING_interval</td><td>SAMPLING_interval (34)</td><td>4</td></tr><tr><td>7</td><td>SAMPLING_ALGORITHM</td><td>SAMPLING_ALGORITHM (35)</td><td>1</td></tr></table>


257 - APP_ID_OPTIONS


<table><tr><td>Description</td><td>Application information</td></tr><tr><td>Scope Field Count</td><td>1</td></tr><tr><td>Data Field Count</td><td>4</td></tr><tr><td>Option Scope Length</td><td>4</td></tr><tr><td>Option Length</td><td>16</td></tr><tr><td>Padding</td><td>0000</td></tr></table>


Scope fields


<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>System</td><td>System (1)</td><td>2</td></tr></table>


Data fields


<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>2</td><td>APPLICATION_NAME</td><td>APPLICATION_NAME (96)</td><td>64</td></tr><tr><td>3</td><td>APPLICATION_DESC</td><td>APPLICATION_DESC (94)</td><td>64</td></tr><tr><td>4</td><td>applicationCategoryName</td><td>applicationCategoryName (372)</td><td>32</td></tr></table>


258 - IPV4


<table><tr><td>Description</td><td>No NAT IPv4 traffic</td></tr><tr><td>Data Field Count</td><td>17</td></tr></table>


Data fields


<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTES</td><td>BYTES (1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTES</td><td>OUT_BYTES (23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS (2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS (24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED (22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED (21)</td><td>4</td></tr><tr><td>7</td><td>L4_SRC_PORT</td><td>L4_SRC_PORT (7)</td><td>2</td></tr><tr><td>8</td><td>L4_DST_PORT</td><td>L4_DST_PORT (11)</td><td>2</td></tr><tr><td>9</td><td>INPUT_SNMP</td><td>INPUT_SNMP (10)</td><td>2</td></tr><tr><td>10</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP (14)</td><td>2</td></tr><tr><td>11</td><td>PROTOCOL</td><td>PROTOCOL (4)</td><td>1</td></tr><tr><td>12</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>13</td><td>FLOW Flags</td><td>FLOW_FLAGS (65)</td><td>2</td></tr><tr><td>14</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS (89)</td><td>1</td></tr><tr><td>15</td><td>flowEndReason</td><td>flowEndReason (136)</td><td>1</td></tr><tr><td>16</td><td>IP_SRC_ADDR</td><td>IP_SRC_ADDR (8)</td><td>4</td></tr><tr><td>17</td><td>IP_DST_ADDR</td><td>IP_DST_ADDR (12)</td><td>4</td></tr></table>


259 - IPV6


<table><tr><td>Description</td><td>No NAT IPv6 traffic</td></tr><tr><td>Data Field Count</td><td>17</td></tr></table>


Data fields


<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTE</td><td>BYTE (1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTE</td><td>OUT_BYTE (23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS (2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS (24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED (22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED (21)</td><td>4</td></tr><tr><td>7</td><td>L4_SRC_PORT</td><td>L4_SRC_PORT (7)</td><td>2</td></tr><tr><td>8</td><td>L4_DST_PORT</td><td>L4_DST_PORT (11)</td><td>2</td></tr><tr><td>9</td><td>INPUT_SNMP</td><td>INPUT_SNMP (10)</td><td>2</td></tr><tr><td>10</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP (14)</td><td>2</td></tr><tr><td>11</td><td>PROTOCOL</td><td>PROTOCOL (4)</td><td>1</td></tr><tr><td>12</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>13</td><td>FLOW Flags</td><td>FLOW_FLAGS (65)</td><td>2</td></tr><tr><td>14</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS (89)</td><td>1</td></tr><tr><td>15</td><td>flowEndReason</td><td>flowEndReason (136)</td><td>1</td></tr><tr><td>16</td><td>IPV6_SRC_ADDR</td><td>IPV6_SRC_ADDR (27)</td><td>16</td></tr><tr><td>17</td><td>IPV6_DST_ADDR</td><td>IPV6_DST_ADDR (28)</td><td>16</td></tr></table>


260 - ICMP4


<table><tr><td>Description</td><td>No NAT ICMPv4 traffic</td></tr><tr><td>Data Field Count</td><td>16</td></tr></table>


Data fields


<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTES</td><td>BYTES (1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTES</td><td>OUT_BYTES (23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS (2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS (24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED (22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED (21)</td><td>4</td></tr><tr><td>7</td><td>INPUT_SNMP</td><td>INPUT_SNMP (10)</td><td>2</td></tr><tr><td>8</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP (14)</td><td>2</td></tr><tr><td>9</td><td>ICMP_TYPE</td><td>ICMP_TYPE (32)</td><td>2</td></tr><tr><td>10</td><td>PROTOCOL</td><td>PROTOCOL (4)</td><td>1</td></tr><tr><td>11</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>12</td><td>FLOW Flags</td><td>FLOW_FLAGS (65)</td><td>2</td></tr><tr><td>13</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS (89)</td><td>1</td></tr><tr><td>14</td><td>flowEndReason</td><td>flowEndReason (136)</td><td>1</td></tr><tr><td>15</td><td>IP_SRC_ADDR</td><td>IP_SRC_ADDR (8)</td><td>4</td></tr><tr><td>16</td><td>IP_DST_ADDR</td><td>IP_DST_ADDR(12)</td><td>4</td></tr></table>

# 261 - ICMP6

<table><tr><td>Description</td><td>No NAT ICMPv6 traffic</td></tr><tr><td>Data Field Count</td><td>16</td></tr></table>

# Data fields

<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTES</td><td>BYTES (1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTES</td><td>OUT_BYTES (23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS (2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS (24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED (22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED (21)</td><td>4</td></tr><tr><td>7</td><td>INPUT_SNMP</td><td>INPUT_SNMP (10)</td><td>2</td></tr><tr><td>8</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP (14)</td><td>2</td></tr><tr><td>9</td><td>ICMP_TYPE</td><td>ICMP_TYPE (32)</td><td>2</td></tr><tr><td>10</td><td>PROTOCOL</td><td>PROTOCOL (4)</td><td>1</td></tr><tr><td>11</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>12</td><td>FLOW_FLAGS</td><td>FLOW_FLAGS (65)</td><td>2</td></tr><tr><td>13</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS (89)</td><td>1</td></tr><tr><td>14</td><td>flowEndReason</td><td>flowEndReason (136)</td><td>1</td></tr><tr><td>15</td><td>IPV6_SRC_ADDR</td><td>IPV6_SRC_ADDR (27)</td><td>16</td></tr><tr><td>16</td><td>IPV6_DST_ADDR</td><td>IPV6_DST_ADDR (28)</td><td>16</td></tr></table>

# 262 - IPV4_NAT

<table><tr><td>Description</td><td>Source/Destination NAT IPv4 traffic</td></tr><tr><td>Data Field Count</td><td>25</td></tr></table>

# Data fields

<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTES</td><td>BYTES (1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTES</td><td>OUT_BYTES (23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS (2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS (24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED (22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED (21)</td><td>4</td></tr><tr><td>7</td><td>L4_SRC_PORT</td><td>L4_SRC_PORT (7)</td><td>2</td></tr><tr><td>8</td><td>L4_DST_PORT</td><td>L4_DST_PORT (11)</td><td>2</td></tr><tr><td>9</td><td>INPUT_SNMP</td><td>INPUT_SNMP (10)</td><td>2</td></tr><tr><td>10</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP (14)</td><td>2</td></tr><tr><td>11</td><td>PROTOCOL</td><td>PROTOCOL (4)</td><td>1</td></tr><tr><td>12</td><td>postlpDiffServCodePoint</td><td>postlpDiffServCodePoint (98)</td><td>1</td></tr><tr><td>13</td><td>IP_TOS</td><td>ipClassofService (5)</td><td>1</td></tr><tr><td>14</td><td>DST_DOS</td><td>postlpClassOfService (55)</td><td>1</td></tr><tr><td>15</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>16</td><td>INTERNET APPLICATION_ID</td><td>INTERNET APPLICATION_ID(66)</td><td>4</td></tr><tr><td>17</td><td>FLOW_FLAGS</td><td>FLOW_FLAGS (65)</td><td>2</td></tr><tr><td>18</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS (89)</td><td>1</td></tr><tr><td>19</td><td>flowEndReason</td><td>flowEndReason (136)</td><td>1</td></tr><tr><td>20</td><td>IP_SRC_ADDR</td><td>IP_SRC_ADDR (8)</td><td>4</td></tr><tr><td>21</td><td>IP_DST_ADDR</td><td>IP_DST_ADDR (12)</td><td>4</td></tr><tr><td>22</td><td>postNATSourceIPv4Address</td><td>postNATSourceIPv4Address (225)</td><td>4</td></tr><tr><td>23</td><td>postNATDestinationIPv4Address</td><td>postNATDestinationIPv4Address (226)</td><td>4</td></tr><tr><td>24</td><td>postNAPTSOURCETransportPort</td><td>postNAPTSOURCETransportPort (227)</td><td>2</td></tr><tr><td>25</td><td>postNAPTDestinationTransportPort</td><td>postNAPTDestinationTransportPort (228)</td><td>2</td></tr></table>

# 263 - IPV4_AF_NAT

<table><tr><td>Description</td><td>AF NAT IPv4 traffic (4-&gt;6)</td></tr><tr><td>Data Field Count</td><td>21</td></tr></table>

# Data fields

<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTE</td><td>BYTE(1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTE</td><td>OUT_BYTE(23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS(2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS(24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED(22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED(21)</td><td>4</td></tr><tr><td>7</td><td>L4_SRC_PORT</td><td>L4_SRC_PORT(7)</td><td>2</td></tr><tr><td>8</td><td>L4_DST_PORT</td><td>L4_DST_PORT(11)</td><td>2</td></tr><tr><td>9</td><td>INPUT_SNMP</td><td>INPUT_SNMP(10)</td><td>2</td></tr><tr><td>10</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP(14)</td><td>2</td></tr><tr><td>11</td><td>PROTOCOL</td><td>PROTOCOL(4)</td><td>1</td></tr><tr><td>12</td><td>APPLICATION_ID</td><td>APPLICATION_ID(95)</td><td>9</td></tr><tr><td>13</td><td>FLOW Flags</td><td>FLOW_FLAGS(65)</td><td>2</td></tr><tr><td>14</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS(89)</td><td>1</td></tr><tr><td>15</td><td>flowEndReason</td><td>flowEndReason(136)</td><td>1</td></tr><tr><td>16</td><td>IPV6_SRC_ADDR</td><td>IPV6_SRC_ADDR(27)</td><td>16</td></tr><tr><td>17</td><td>IPV6_DST_ADDR</td><td>IPV6_DST_ADDR (28)</td><td>16</td></tr><tr><td>18</td><td>postNATSourceIPv6Address</td><td>postNATSourceIPv6Address (281)</td><td>16</td></tr><tr><td>19</td><td>postNATDestinationIPv6Address</td><td>postNATDestinationIPv6Address (282)</td><td>16</td></tr><tr><td>20</td><td>postNAPTSOURCETransportPort</td><td>postNAPTSOURCETransportPort (227)</td><td>2</td></tr><tr><td>21</td><td>postNAPTDestinationTransportPort</td><td>postNAPTDestinationTransportPort (228)</td><td>2</td></tr></table>

# 264 - IPV6_NAT

<table><tr><td>Description</td><td>Source/Destination NAT IPv6 traffic</td></tr><tr><td>Data Field Count</td><td>21</td></tr></table>

# Data fields

<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTES</td><td>BYTES (1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTES</td><td>OUT_BYTES (23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS (2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS (24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED (22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED (21)</td><td>4</td></tr><tr><td>7</td><td>L4_SRC_PORT</td><td>L4_SRC_PORT (7)</td><td>2</td></tr><tr><td>8</td><td>L4_DST_PORT</td><td>L4_DST_PORT (11)</td><td>2</td></tr><tr><td>9</td><td>INPUT_SNMP</td><td>INPUT_SNMP (10)</td><td>2</td></tr><tr><td>10</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP (14)</td><td>2</td></tr><tr><td>11</td><td>PROTOCOL</td><td>PROTOCOL (4)</td><td>1</td></tr><tr><td>12</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>13</td><td>FLOW Flags</td><td>FLOW_FLAGS (65)</td><td>2</td></tr><tr><td>14</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS (89)</td><td>1</td></tr><tr><td>15</td><td>flowReason</td><td>flowReason (136)</td><td>1</td></tr><tr><td>16</td><td>IP_SRC_ADDR</td><td>IP_SRC_ADDR (8)</td><td>4</td></tr><tr><td>17</td><td>IP_DST_ADDR</td><td>IP_DST_ADDR (12)</td><td>4</td></tr><tr><td>18</td><td>postNATSourceIPv6Address</td><td>postNATSourceIPv6Address (281)</td><td>16</td></tr><tr><td>19</td><td>postNATDestinationIPv6Address</td><td>postNATDestinationIPv6Address (282)</td><td>16</td></tr><tr><td>20</td><td>postNAPTSOURCETransportPort</td><td>postNAPTSOURCETransportPort (227)</td><td>2</td></tr><tr><td>21</td><td>postNAPTDestinationTransportPort</td><td>postNAPTDestinationTransportPort (228)</td><td>2</td></tr></table>

# 265 - IPV6_AF_NAT

<table><tr><td>Description</td><td>AF NAT IPv6 traffic (6-&gt;4)</td></tr><tr><td>Data Field Count</td><td>21</td></tr></table>

# Data fields

<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTES</td><td>BYTES (1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTES</td><td>OUT_BYTES (23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS (2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS (24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED (22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED (21)</td><td>4</td></tr><tr><td>7</td><td>L4_SRC_PORT</td><td>L4_SRC_PORT (7)</td><td>2</td></tr><tr><td>8</td><td>L4_DST_PORT</td><td>L4_DST_PORT (11)</td><td>2</td></tr><tr><td>9</td><td>INPUT_SNMP</td><td>INPUT_SNMP (10)</td><td>2</td></tr><tr><td>10</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP (14)</td><td>2</td></tr><tr><td>11</td><td>PROTOCOL</td><td>PROTOCOL (4)</td><td>1</td></tr><tr><td>12</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>13</td><td>FLOW Flags</td><td>FLOW_FLAGS (65)</td><td>2</td></tr><tr><td>14</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS (89)</td><td>1</td></tr><tr><td>15</td><td>flowReason</td><td>flowReason (136)</td><td>1</td></tr><tr><td>16</td><td>IPV6_SRC_ADDR</td><td>IPV6_SRC_ADDR (27)</td><td>16</td></tr><tr><td>17</td><td>IPV6_DST_ADDR</td><td>IPV6_DST_ADDR (28)</td><td>16</td></tr><tr><td>18</td><td>postNATSourceIPv4Address</td><td>postNATSourceIPv4Address (225)</td><td>4</td></tr><tr><td>19</td><td>postNATDestinationIPv4Address</td><td>postNATDestinationIPv4Address(226)</td><td>4</td></tr><tr><td>20</td><td>postNAPTSOURCETransportPort</td><td>postNAPTSOURCETransportPort (227)</td><td>2</td></tr><tr><td>21</td><td>postNAPTDestinationTransportPort</td><td>postNAPTDestinationTransportPort(228)</td><td>2</td></tr></table>

# 266 - ICMPV4_NAT

<table><tr><td>Description</td><td>Source/Destination NAT ICMPv4 traffic</td></tr><tr><td>Data Field Count</td><td>20</td></tr></table>

# Data fields

<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTES</td><td>BYTES (1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTES</td><td>OUT_BYTES (23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS (2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS (24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED (22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED (21)</td><td>4</td></tr><tr><td>7</td><td>INPUT_SNMP</td><td>INPUT_SNMP (10)</td><td>2</td></tr><tr><td>8</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP (14)</td><td>2</td></tr><tr><td>9</td><td>ICMP_TYPE</td><td>ICMP_TYPE (32)</td><td>2</td></tr><tr><td>10</td><td>PROTOCOL</td><td>PROTOCOL (4)</td><td>1</td></tr><tr><td>11</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>12</td><td>FLOW Flags</td><td>FLOW_FLAGS (65)</td><td>2</td></tr><tr><td>13</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS (89)</td><td>1</td></tr><tr><td>14</td><td>flowEndReason</td><td>flowEndReason (136)</td><td>1</td></tr><tr><td>15</td><td>IP_SRC_ADDR</td><td>IP_SRC_ADDR (8)</td><td>4</td></tr><tr><td>16</td><td>IP.dst_ADDR</td><td>IP.dst_ADDR (12)</td><td>4</td></tr><tr><td>17</td><td>postNATSourceIPv4Address</td><td>postNATSourceIPv4Address (225)</td><td>4</td></tr><tr><td>18</td><td>postNATDestinationIPv4Address</td><td>postNATDestinationIPv4Address (226)</td><td>4</td></tr><tr><td>19</td><td>postNAPTSourceTransportPort</td><td>postNAPTSourceTransportPort (227)</td><td>2</td></tr><tr><td>20</td><td>postNAPTDestinationTransportPort</td><td>postNAPTDestinationTransportPort (228)</td><td>2</td></tr></table>

# 267 - ICMPV4_AF_NAT

<table><tr><td>Description</td><td>AF NAT ICMPv4 traffic (4-&gt;&gt;6)</td></tr><tr><td>Data Field Count</td><td>20</td></tr></table>

# Data fields

<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTES</td><td>BYTES (1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTES</td><td>OUT_BYTES (23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS (2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS (24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED (22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED (21)</td><td>4</td></tr><tr><td>7</td><td>INPUT_SNMP</td><td>INPUT_SNMP (10)</td><td>2</td></tr><tr><td>8</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP (14)</td><td>2</td></tr><tr><td>9</td><td>ICMP_TYPE</td><td>ICMP_TYPE (32)</td><td>2</td></tr><tr><td>10</td><td>PROTOCOL</td><td>PROTOCOL (4)</td><td>1</td></tr><tr><td>11</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>12</td><td>FLOW_FLAGS</td><td>FLOW_FLAGS (65)</td><td>2</td></tr><tr><td>13</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS (89)</td><td>1</td></tr><tr><td>14</td><td>flowEndReason</td><td>flowEndReason (136)</td><td>1</td></tr><tr><td>15</td><td>IPV6_SRC_ADDR</td><td>IPV6_SRC_ADDR (27)</td><td>16</td></tr><tr><td>16</td><td>IPV6_DST_ADDR</td><td>IPV6_DST_ADDR (28)</td><td>16</td></tr><tr><td>17</td><td>postNATSourceIPv6Address</td><td>postNATSourceIPv6Address (281)</td><td>16</td></tr><tr><td>18</td><td>postNATDestinationIPv6Address</td><td>postNATDestinationIPv6Address (282)</td><td>16</td></tr><tr><td>19</td><td>postNAPTSOURCETransportPort</td><td>postNAPTSOURCETransportPort (227)</td><td>2</td></tr><tr><td>20</td><td>postNAPTDestinationTransportPort</td><td>postNAPTDestinationTransportPort (228)</td><td>2</td></tr></table>

# 268 - ICMPV6_NAT

<table><tr><td>Description</td><td>Source/Destination NAT ICMPv6 traffic</td></tr><tr><td>Data Field Count</td><td>20</td></tr></table>

# Data fields

<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTE</td><td>BYTE(1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTE</td><td>OUT_BYTE(23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS(2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS(24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED(22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED(21)</td><td>4</td></tr><tr><td>7</td><td>INPUT_SNMP</td><td>INPUT_SNMP(10)</td><td>2</td></tr><tr><td>8</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP(14)</td><td>2</td></tr><tr><td>9</td><td>ICMP_TYPE</td><td>ICMP_TYPE(32)</td><td>2</td></tr><tr><td>10</td><td>PROTOCOL</td><td>PROTOCOL(4)</td><td>1</td></tr><tr><td>11</td><td>APPLICATION_ID</td><td>APPLICATION_ID(95)</td><td>9</td></tr><tr><td>12</td><td>FLOW_FLAGS</td><td>FLOW_FLAGS(65)</td><td>2</td></tr><tr><td>13</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS(89)</td><td>1</td></tr><tr><td>14</td><td>flowEndReason</td><td>flowEndReason(136)</td><td>1</td></tr><tr><td>15</td><td>IP_SRC_ADDR</td><td>IP_SRC_ADDR(8)</td><td>4</td></tr><tr><td>16</td><td>IP_DST_ADDR</td><td>IP_DST_ADDR(12)</td><td>4</td></tr><tr><td>17</td><td>postNATSourceIPv6Address</td><td>postNATSourceIPv6Address(281)</td><td>16</td></tr><tr><td>18</td><td>postNATDestinationIPv6Address</td><td>postNATDestinationIPv6Address(282)</td><td>16</td></tr><tr><td>19</td><td>postNAPTSOURCETransportPort</td><td>postNAPTSOURCETransportPort(227)</td><td>2</td></tr><tr><td>20</td><td>postNAPTDestinationTransportPort</td><td>postNAPTDestinationTransportPort(228)</td><td>2</td></tr></table>

# 269 - ICMPV6_AF_NAT

<table><tr><td>Description</td><td>AF NAT ICMPv6 traffic (6-&gt;4)</td></tr><tr><td>Data Field Count</td><td>20</td></tr></table>


Data fields


<table><tr><td>Field #</td><td>Field</td><td>Type</td><td>Length</td></tr><tr><td>1</td><td>BYTES</td><td>BYTES (1)</td><td>8</td></tr><tr><td>2</td><td>OUT_BYTES</td><td>OUT_BYTES (23)</td><td>8</td></tr><tr><td>3</td><td>PKTS</td><td>PKTS (2)</td><td>4</td></tr><tr><td>4</td><td>OUT_PKTS</td><td>OUT_PKTS (24)</td><td>4</td></tr><tr><td>5</td><td>FIRST_SWITCHED</td><td>FIRST_SWITCHED (22)</td><td>4</td></tr><tr><td>6</td><td>LAST_SWITCHED</td><td>LAST_SWITCHED (21)</td><td>4</td></tr><tr><td>7</td><td>INPUT_SNMP</td><td>INPUT_SNMP (10)</td><td>2</td></tr><tr><td>8</td><td>OUTPUT_SNMP</td><td>OUTPUT_SNMP (14)</td><td>2</td></tr><tr><td>9</td><td>ICMP_TYPE</td><td>ICMP_TYPE (32)</td><td>2</td></tr><tr><td>10</td><td>PROTOCOL</td><td>PROTOCOL (4)</td><td>1</td></tr><tr><td>11</td><td>APPLICATION_ID</td><td>APPLICATION_ID (95)</td><td>9</td></tr><tr><td>12</td><td>FLOW Flags</td><td>FLOW_FLAGS (65)</td><td>2</td></tr><tr><td>13</td><td>FORWARDING_STATUS</td><td>FORWARDING_STATUS (89)</td><td>1</td></tr><tr><td>14</td><td>flowEndReason</td><td>flowEndReason (136)</td><td>1</td></tr><tr><td>15</td><td>IPV6_SRC_ADDR</td><td>IPV6_SRC_ADDR (27)</td><td>16</td></tr><tr><td>16</td><td>IPV6_DST_ADDR</td><td>IPV6_DST_ADDR (28)</td><td>16</td></tr><tr><td>17</td><td>postNATSourceIPv4Address</td><td>postNATSourceIPv4Address (225)</td><td>4</td></tr><tr><td>18</td><td>postNATDestinationIPv4Address</td><td>postNATDestinationIPv4Address (226)</td><td>4</td></tr><tr><td>19</td><td>postNAPTSOURCETransportPort</td><td>postNAPTSOURCETransportPort (227)</td><td>2</td></tr><tr><td>20</td><td>postNAPTDestinationTransportPort</td><td>postNAPTDestinationTransportPort (228)</td><td>2</td></tr></table>

# NetFlow on FortiExtender and tunnel interfaces

NetFlow sampling is supported on FortiExtender and VPN tunnel interfaces. 

VPN tunnel interfaces can be IPsec, IP in IP, or GRE tunnels. NetFlow sampling is supported on both NPU and non-NPU offloaded tunnels. 

# Examples

In the following examples, a FortiExtender and a VPN tunnel interface are configured with NetFlow sampling. 

# To configure a FortiExtender interface with NetFlow sampling:

1. Configure a FortiExtender interface with NetFlow sampling enabled for both transmitted and received traffic: 

```txt
config system interface edit "fext-211" set vdom "root" set mode dhcp set type fext-wan set netflow-sampler both set role wan set snmp-index 8 set macaddr 2a:4e:68:a3:f4:6a next end 
```

2. Check the NetFlow status and configuration: 

Device index 26 is the FortiExtender interface fext-211. 

```txt
# diagnose test application sflowd 3  
=== Netflow Vdom Configuration===  
Global collector:172.18.60.80:[2055] source ip: 0.0.0.0 active-timeout(seonds):60 inactive-timeout(seonds):600  
_ vdom: root, index=0, is master, collector: disabled (use global config) (mgmt vdom)  
|_ coll_ip:172.18.60.80[2055], src_ip:10.6.30.105, seq_num:300,pkts/time to next template: 18/29  
|_ exported: Bytes:3026268, Packets:11192, Sessions:290 Flows:482  
|_ interface:fext-211 sample_position:both device_index:26 snmp_index:8 
```

3. Check the network interface list: 

```txt
diagnose netlink interface list  
if=feaxt-211 family=00 type=1 index=26 mtu=1500 link=0 master=0  
ref=27 state=start present fw_flags=60000 flags=up broadcast run multicast  
... 
```

4. Check the session list for the FortiExtender interface and NetFlow flowset packet: 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=1732 expire=59 timeout=0 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255 
```

```txt
state=may_dirty netflow-origin netflow-reply  
statistic(bytes/packets/allow_err): org=145572/1733/1 reply=145572/1733/1 tuples=2  
tx speed(Bps/kbps): 83/0 rx speed(Bps/kbps): 83/0  
origin->sink: org pre->post, reply pre->post dev=5->26/26->5 gwy=10.39.252.244/172.16.200.55  
hook=post dir=org act=snat 172.16.200.55:61290->8.8.8:8(10.39.252.243:61290)  
hook=pre dir=rep=act=dnat 8.8.8.8:61290->10.39.252.243:0(172.16.200.55:61290)  
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=0  
serial=00001298 tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x040000  
no_ofld_reason: non-npu-intf  
total session 1 
```

5. The flowset packet can be captured on UDP port 2055 by a packet analyzer, such as Wireshark: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/dd5db95bd2b7d32b558ad351dbb244b2bef1c903c5c0be84d3726b9cfa3b7842.jpg)


# To configure a VPN tunnel interface with NetFlow sampling:

1. Configure a VPN interface with NetFlow sampling enabled for both transmitted and received traffic: 

```txt
config system interface edit "A-to-B_vpn" set vdom "vdom1" set type tunnel set netflow-sampler both set snmp-index 42 set interface "port3" next end 
```

2. Configure the VPN tunnel: 

```batch
config vpn ipsec phase1-interface edit "A-to-B vpn" set interface "port3" 
```

```tcl
set peertype any   
set net-device disable   
set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1   
set comments "VPN: A-to-B_vpn [Created by VPN wizard]"   
set wizard-type static-fortigate   
set remote-gw 10.2.2.2   
set psksecret ENC   
next   
end 
```

```txt
config vpn ipsec phase2-interface edit "A-to-B vpn" set phase1name "A-to-B vpn" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set comments "VPN: A-to-B vpn [Created by VPN wizard]" set src-addr-type name set dst-addr-type name set src-name "A-to-B vpn_local" set dst-name "A-to-B vpn_remote" next end 
```

3. Check the NetFlow status and configuration: 

Device index 52 is the VPN interface A-to-B_vpn. 

```markdown
# diagnose test application sflowd 3
=== Netflow Vdom Configuration */
Global collector:172.18.60.80:[2055] source ip: 0.0.0.0 active-timeout(seonds):60 inactive-timeout(seonds):15
_ vdom: vdom1, index=1, is master, collector: disabled (use global config) (mgmt vdom)
|_ coll_ip:172.18.60.80[2055], src_ip:10.1.100.1, seq_num:60,pkts/time to next template: 15/6
|_ exported: Bytes:11795591, Packets:48160, Sessions:10 Flows:34
|_ interface:A-to-B_vpn sample_direction:both device_index:52 snmp_index:42 
```

4. Check the session list for the VPN interface and NetFlow flowset packet (unencapsulated traffic going through the VPN tunnel): 

```python
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=6 expire=3599 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty npu netflow-origin netflow-reply  
statistic(bytes/packets/allow_err): org=6433/120/1 reply=884384/713/1 tuples=2  
tx speed(Bps/kbps): 992/7 rx speed(Bps/kbps): 136479/1091  
origin->sink: org pre->post, reply pre->post dev=10->52/52->10 gwy=10.2.2.2/10.1.100.22  
hook=pre dir=org act=noop 10.1.100.22:43714->172.16.200.55:80(0.0.0.0:0)  
hook=post dir-reply act=noop 172.16.200.55:80->10.1.100.22:43714(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0) 
```

```python
src_mac=00:0c:29:ac:ae:4f  
misc=0 policy_id=5 auth_info=0CHK_client_info=0 vd=1  
serial=00003b6c tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id=0000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x00001 no_offload  
npu info: flag=0x82/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000  
vlifid=0/0, vtag_in=0x000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0  
no_ofld_reason: disabled-by-policy  
total session 1 
```

5. The flowset packet can be captured on UDP port 2055 by a packet analyzer, such as Wireshark: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/75dba65fbb4bb7868ebe83456c4bbb9d7bb57c72aaf967087c8111867989930a.jpg)



Count ofpacets in fow (cfowpaets), 4bytes



Pacets:19-Dsplayed：19 （000%)·opped0 (0.0%)



|Profle: Default


# Allow multiple NetFlow collectors

FortiOS can be configured with a maximum of six NetFlow collectors. This also applies to multi-VDOM environments where a maximum of six NetFlow collectors can be used globally or on a per-VDOMs basis. This feature enables up to a maximum of six unique parallel NetFlow streams or transmissions per NetFlow sample to six different NetFlow collectors. The NetFlow collector configuration can only be configured in the CLI. 

The netflow command is global, and utilized by the management VDOM. The vdom-netflow command is only available for non-management VDOMs. 

```typescript
config system {netflow | vdom-netflow}  
    config collectors  
    edit <id>  
        set collector-ip <IP address>  
        set collector-port <port>  
        set source-ip <IP address>  
        set interface-select-method {auto | sdwan | specify}  
        set interface <interface>  
    next 
```

<table><tr><td colspan="2">end
end</td></tr><tr><td>collector-ip</td><td>Enter the IPv4 or IPv6 address of the NetFlow collector that NetFlow agents added to interfaces in this VDOM send NetFlow datagrams to.</td></tr><tr><td>collector-port</td><td>Enter the UDP port number used for sending NetFlow datagrams; only configure if it is required by the NetFlow collector or network configuration (0 - 65535, default = 6343).</td></tr><tr><td>source-ip</td><td>Enter the source IPv4 or IPv6 address for the NetFlow agent.</td></tr><tr><td>interface-select-method</td><td>Specify how to select the outgoing interface to reach the server.
• auto: Set the outgoing interface automatically.
• sdwan: Set the outgoing interface by SD-WAN or policy routing rules.
• specify: Set the outgoing interface manually.</td></tr><tr><td>interface &lt;interface&gt;</td><td>Enter the outgoing interface to reach the server.</td></tr><tr><td colspan="2">If the interface-select-method is set to auto, the outgoing interface that is used to send the sampled NetFlow traffic to the NetFlow collector is decided by the routing table lookup.</td></tr></table>

# Example 1: Multiple NetFlow collectors in a non-VDOM environment

In this example, six NetFlow collectors are configured in a non-VDOM environment with NetFlow sampling on the port1 interface. 

# To configure multiple NetFlow collectors:

1. Configure the NetFlow collectors: 

```txt
config system netflow   
config collectors   
set active-flow-timeout 60   
set template-tx-timeout 60 edit 1 set collector-ip 172.16.200.155 set collector-port 2055 set source-ip 172.16.200.6 set interface-select-method specify set interface "port1" next edit 2 set collector-ip 10.1.100.59 set collector-port 2056 set source-ip 10.1.100.6 set interface-select-method specify set interface "port2" 
```

```txt
next  
edit 3  
set collector-ip 172.18.60.80  
set collector-port 2057  
set interface-select-method specify  
set interface "port1"  
next  
edit 4  
set collector-ip "172.18.60.1"  
set collector-port 2058  
next  
edit 5  
set collector-ip "172.18.60.3"  
set collector-port 2059  
next  
edit 6  
set collector-ip "172.18.60.4"  
set collector-port 2060  
next  
end  
end 
```

2. Configure NetFlow sampling on port1: 

```txt
config system interface edit port1 set netflow-sampler both next end 
```

3. Verify the NetFlow diagnostics. 

a. Verify the NetFlow configuration status: 

```markdown
# diagnose test application sflowd 3
=== Netflow Vdom Configuration ===
Global collector(s) active-timeout(seonds):60 inactive-timeout(seonds):15
Collector id:1: 172.16.200.155[2055] source IP:172.16.200.6
Collector id:2: 10.1.100.59[2056] source IP:10.1.100.6
Collector id:3: 172.18.60.80[2057] source IP:
Collector id:4: 172.18.60.1[2058] source IP:
Collector id:5: 172.18.60.3[2059] source IP:
Collector id:6: 172.18.60.4[2060] source IP:
-- vdom: root, index=0, is master, collector: disabled (use global config) (mgmt vdom)
|_coll_ip:172.16.200.155:2056, src_ip:172.16.200.6
|_coll_ip:10.1.100.59:2057, src_ip:10.1.100.6
|_coll_ip:172.18.60.80:2058, src_ip:172.16.200.6
|_coll_ip:172.18.60.1:2058, src_ip:172.16.200.6
|_coll_ip:172.18.60.3:2059, src_ip:172.16.200.6
|_coll_ip:172.18.60.4:2060, src_ip:172.16.200.6
|_seq_num:13 pkts/time to next template: 16/29
|_exported: Bytes:2533746, Packets:3911, Sessions:70 Flows:70 
```

```txt
|__active_intf:1  
|___interface:port1 sample_direction:both device_index:9 snnp_index:3 
```

b. Verify the sampled NetFlow traffic packet capture: 

```markdown
# diagnose sniffer packet any 'udp and port 2056 or 2057 or 2058' 4 filters=[udp and port 2056 or 2057 or 2058]  
5.717060 port1 out 172.16.200.6.2472 -> 172.16.200.155.2055: udp 60  
5.717068 port2 out 10.1.100.6.2472 -> 10.1.100.59.2056: udp 60  
5.717075 port1 out 172.16.200.6.2472 -> 172.18.60.80.2057: udp 60  
5.717078 port1 out 172.16.200.6.2472 -> 172.18.60.1.2058: udp 60  
5.717081 port1 out 172.16.200.6.2472 -> 172.18.60.3.2059: udp 60  
5.717085 port1 out 172.16.200.6.2472 -> 172.18.60.4.2060: udp 60 
```

# Example 2: Multiple NetFlow collectors in a multi-VDOM environment

In this example, six NetFlow collectors are configured in a multi-VDOM environment globally and per VDOM. NetFlow sampling is on the port1 and port4 interfaces. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/4a09eb7b0cf5100de079f9def7be481ba1098d3380a5fca9237d77dbf504db15.jpg)


Please note it is not mandatory to set up per-VDOM NetFlow collectors in a multivdom environment. However, if you don’t enable per-VDOM collectors, the settings of the global NetFlow Collector will be used instead. 

# To configure multiple NetFlow collectors:

1. Configure the global NetFlow collectors: 

```txt
config system netflow   
config collectors   
set active-flow-timeout 60   
set template-tx-timeout 60 edit 1 set collector-ip 172.16.200.155 set collector-port 2055 set source-ip 172.16.200.6 set interface-select-method specify set interface "port1" next edit 2 set collector-ip 10.1.100.59 set collector-port 2056 set source-ip 10.1.100.6 set interface-select-method specify set interface "port2" next edit 3 set collector-ip 172.18.60.80 
```

```txt
set collector-port 2057 set interface-select-method specify set interface "port1" next edit 4 set collector-ip "172.18.60.1" set collector-port 2058 next edit 5 set collector-ip "172.18.60.3" set collector-port 2059 next edit 6 set collector-ip "172.18.60.4" set collector-port 2060 next end end 
```

2. Configure the per-VDOM NetFlow collectors: 

```txt
config system vdom-netflow  
set vdom-netflow enable  
config collectors  
edit 1  
    set collector-ip "172.10.100.101"  
    set collector-port 2059  
next  
edit 2  
    set collector-ip "172.10.100.102"  
    set collector-port 2060  
next  
edit 3  
    set collector-ip "172.10.100.103"  
    set collector-port 2061  
next  
edit 4  
    set collector-ip "172.10.100.104"  
    set collector-port 2062  
next  
edit 5  
    set collector-ip "172.10.100.105"  
    set collector-port 2063  
next  
edit 6  
    set collector-ip "172.10.100.106"  
    set collector-port 2064  
next  
end  
end 
```

3. Configure NetFlow sampling on port1 and port4: 

```txt
config system interface edit port1 set netflow-sampler both next edit port4 set netflow-sampler both next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/0c3278302ec3a52403ebd9935e45036e892d132b9d27afaaad6c047af6f5953a.jpg)


In a multi-VDOM environment, ensure the interface selected for NetFlow sampling is in the same VDOM as the per-VDOM NetFlow collector. For global NetFlow collectors, the interface selected for NetFlow sampling should be in the management VDOM. 

4. Verify the NetFlow diagnostics. 

a. Verify the NetFlow configuration status: 

```txt
# diagnose test application sflowd 3
=== Netflow Vdom Configuration ===
Global collector(s) active-timeout(seconds):60 inactive-timeout(seconds):15
Collector id:1: 172.16.200.155[2055] source IP:172.16.200.6
Collector id:2: 10.1.100.59[2056] source IP:10.1.100.6
Collector id:3: 172.18.60.80[2057] source IP:
Collector id:4: 172.18.60.1[2058] source IP:
Collector id:5: 172.18.60.3[2059] source IP:
Collector id:6: 172.18.60.4[2060] source IP:
-- vdom: root, index=0, is master, collector: disabled (use global config) (mgmt vdom)
|_coll_ip:172.16.200.155:2056, src_ip:172.16.200.6
|_coll_ip:10.1.100.59:2057, src_ip:10.1.100.6
|_coll_ip:172.18.60.80:2058, src_ip:172.16.200.6
|_coll_ip:172.18.60.1:2058, src_ip:172.16.200.6
|_coll_ip:172.18.60.3:2059, src_ip:172.16.200.6
|_coll_ip:172.18.60.4:2060, src_ip:172.16.200.6
|_seq_num:13 pkts/time to next template: 16/29
|_exported: Bytes:2533746, Packets:3911, Sessions:70 Flows:70
|_active_intf: 1
|__interface:port1 sampleDirection:both device_index:9 snmp_index:3
-- vdom: vdom1, index=1, is master, collector: enabled
|_coll_ip:172.10.100.101:2059, src_ip:20.1.100.111
|_coll_ip:172.10.100.102:2060, src_ip:20.1.100.111
|_coll_ip:172.10.100.103:2061, src_ip:20.1.100.111
|_coll_ip:172.10.100.104:2062, src_ip:20.1.100.111
|_coll_ip:172.10.100.105:2063, src_ip:20.1.100.111
|_coll_ip:172.10.100.106:2064, src_ip:20.1.100.111
|_seq_num:27 pkts/time to next template: 15/18
|_exported: Bytes:5040, Packets:60, Sessions:6 Flows:6
|__active_intf: 1
|__interface:port4 sampleDirection:both device_index:12 snmp_index:6 
```

b. Verify the sampled NetFlow traffic packet capture: 

```txt
diagnose sniffer packet any 'udp and port 2059 or 2060 or 2061 or 2062 or 2063 or 2064'  
4  
filters=[udp and port 2059 or 2060 or 2061 or 2062 or 2063 or 2064]  
7.005812 port4 out 20.1.100.111.2472 -> 172.10.100.101.2059: udp 60  
7.005821 port4 out 20.1.100.111.2472 -> 172.10.100.102.2060: udp 60  
7.005826 port4 out 20.1.100.111.2472 -> 172.10.100.103.2061: udp 60  
7.005830 port4 out 20.1.100.111.2472 -> 172.10.100.104.2062: udp 60  
7.005834 port4 out 20.1.100.111.2472 -> 172.10.100.105.2063: udp 60  
7.005838 port4 out 20.1.100.111.2472 -> 172.10.100.106.2064: udp 60 
```

# Netflow sampling

Netflow sampling counts the number of packets or bytes an interface has sampled. If the packet count for a session surpasses the configured threshold for transmitted or received traffic on a NetFlow-enabled interface, a NetFlow report is exported. This helps reduce the load on the collector. 

```txt
config system interface edit <name> set netflow-sampler {tx | rx | both} set netflow-sample-rate <integer> set netflow-sampler-id <integer> next end 
```

```txt
netflow-sampler{tx|rx} Enable/disableNetFlow on this interface and set the data that NetFlow collects. both} 
```

```txt
netflow-sample-rate NetFlow sample rate. Sample one packet every configured number of packets (1 - 65535, default = 1, which means standard NetFlow where all packets are sampled). 
```

```txt
netflow-sampler-id <integer> NetFlow sampler ID. 
```

All sessions that hit the interface with NetFlow sampling configured are still reported to the exporter daemon (sflowd), which keeps a tally of the sampled packets and bytes. If the session has more ingress, egress, or both, packets than the configured threshold (netflow-sample-rate), then a NetFlow report is exported. The Netflow report includes rounded-up numbers of packets and bytes divided by the sampling rate. 

In this example, FortiGate is connect on port2 to a NetFlow collector, NetFlow sampling is configured on port2 with a sampling rate of 100. It is assumed that policies are already configured. Packets are sent that hit the policy. If the number of packets is less than the sampling, then no flowset is sent to the collector. If the number of packets is more than the sampling rate, then a flowset is sent to the collector. 

# To configure the interface and test sending different numbers of packets:

1. Connect the FortiGate port2 interface to the NetFlow collector. 

2. Configure the interface: 

```tcl
config system interface
edit "port2"
set vdom "root"
set ip 10.1.100.6 255.255.255.0
set allowaccess https ssh snmp http telnet
set type physical
set netflow-sampler both
set netflow-sample-rate 100
set netflow-sampler-id 99
set alias "To_vlan20"
set snmp-index 2
config ipv6
set ip6-address 2000:10:1:100::6/64
set ip6-allowaccess https ssh http telnet
end
set speed 1000auto
next 
```

3. Send 80 ICMP packets to pass through port2. 

Because this is less than the sample rate of 100, the FortiGate does not send any flowsets to the collector after the session timeout. 

```ini
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=114 expire=26 timeout=0 refresh_dir=both  
flags=00000000 socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty f00 netflow-origin netflow-reply  
statistic(bytes/packets/allow_err): org=6720/80/1 reply=6720/80/1 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0  
hook=post dir=org act=snat 10.1.100.41:20043->172.16.200.155:8(172.16.200.6:20043)  
hook=pre dir=reply act=dnat 172.16.200.155:20043->172.16.200.6:0(10.1.100.41:20043)  
misc=0 policy_id=44 pol_uuididx=8183 auth_info=0 chk_client_info=0 vd=0  
serial=0001e4be tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
total session: 1 
```

4. Send 105 ICMP packets to pass through port2. 

Because this is more than the sample rate of 100, the FortiGate sends one flowset packet to the collector after the session timeout. 

```ini
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=110 expire=55 timeout=0 refresh_dir=both  
flags=00000000 socktype=0 sockport=0 avidx=0 use=3 
```

origin-shaper=   
reply-shaper=   
per_ip_shaper=   
class_id $= 0$ ha_id $= 0$ policy_dir $= 0$ tunnel=/vlan_cos $= 0 / 255$ state $\equiv$ log may_dirty f00 netflow-origin netflow-reply   
statistic(bytes/packets/allow_err): org $= 8820 / 105 / 1$ reply $= 8820 / 105 / 1$ tuples $= 2$ tx speed(Bps/kbps):78/0 rx speed(Bps/kbps):78/0   
origin->sink:org pre->post,reply pre->post dev $= 8 - > 7 / 7 - > 8$ gwy $= 0.0.0.0 / 0.0.0.0$ hook $\equiv$ post dir $\equiv$ org act $\equiv$ snat 10.1.100.41:20072->172.16.200.155:8(172.16.200.6:20072)   
hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 172.16.200.155:20072->172.16.200.6:0(10.1.100.41:20072)   
misc $= 0$ policy_id $= 44$ pol_uuididx $= 8183$ auth_info $= 0$ chk_client_info $= 0$ vd $= 0$ serial $= 0001e56f$ tos $= \mathrm{ff} / \mathrm{ff}$ app_list $= 0$ app $= 0$ url_cat $= 0$ rpdb_link_id $= 00000000$ ngfwid=n/a   
npu_state $= 0x00001$ no_offload   
no_ofld_reason:disabled-by-policy   
total session:1 


5. Check the flowset:


```txt
Octets: 88  
Post Octets: 88  
Packets: 1  
Post Packets: 1  
......  
SamplerID: 99  
Srcaddr: 10.1.100.41  
Dstaddr: 172.16.200.155 
```

Because the sample rate is 100, the flowset means: 

l $8 8 * 1 0 0 = 8 8 0 0$ Bytes 

l $1 * 1 0 0 = 1 0 0$ Packets 

This is basically equal to the actual value of 8820 bytes / 105 packets. This shows that after configuring the NetFlow sampling rate, the received flowsets have been reduced, and the flowsets' values are consistent with the actual values, although not exactly the same. 

# Filter NetFlow sampling

Exclusion filters can be applied to NetFlow sampling based on criteria including source and destination IP addresses, source and destinations ports, and IP protocol. This enhances the relevance of collected data, streamlines data management processes, and reduces excess network traffic. Exclusion filters are defined globally, and up to 64 can be configured. 

```txt
config system netflow
config exclusion-filters
edit <id>
set source-ip <IP_address>
set destination-ip <IP_address>
set source-port <port>
set destination-port <port> 
```

```txt
set protocol <protocol_ID> next end end source-ip <IP_address> Session source address. destination-ip <IP_address> Session destination address. source-port <port> Session source port number or range. destination-port <port> Session destination port number or range. protocol <protocol_ID> Session IP protocol (0 - 255, default = 255, meaning any). 
```

In this example, IPv4-IPv4 and IPv6-IPv4 exclusion filters are configured on a FortiGate that is connected to a NetFlow connector. Packets are sent that hit the filters, then the session lists are checked for the NetFlow flag and the sessions are checked on the collector. 

# To configure and test the NetFlow exclusion filters:

1. Create NetFlow exclusion filters: 

```txt
config system netflow   
set active-flow-timeout 60   
set template-tx-timeout 60   
config exclusion-filters edit 44 set source-ip 10.1.100.41 set destination-ip 172.16.200.155 next edit 66 set source-ip 2000:10:1:100::41 set destination-ip 2000:172:16:200::155 next edit 64 set source-ip 2000:10:1:100::41 set destination-ip 65:ff9b::ac10:c837 next edit 46 set source-ip 10.1.100.41 set destination-ip 10.1.100.101 next end config collectors edit 1 set collector-ip "10.1.100.59" next end 
```

2. Send packets to generate sessions. 

3. Check if the NetFlow flag is attached in the session/session6 list: 

l If there are two IPv4-IPv4 sessions, and only the first one matches filter ID 44: 

```ini
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=17 expire=59 timeout=0 refresh_dir=both  
flags=00000000 socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty f00 netflow-origin netflow-reply  
statistic(bytes/packets/allerr): org=1512/18/1 reply=1512/18/1 tuples=2  
tx speed(Bps/kbps): 84/0 rx speed(Bps/kbps): 84/0  
origin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0  
hook=post dir=org act=snat 10.1.100.41:11165->172.16.200.155:8(172.16.200.6:11165)  
hook=pre dir=reply act=dnat 172.16.200.155:11165->172.16.200.6:0(10.1.100.41:11165)  
misc=0 policy_id=2 pol_uuididx=8173 auth_info=0 chk_client_info=0 vd=0  
serial=000032e9 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
session info: proto=1 proto_state=00 duration=16 expire=59 timeout=0 refresh_dir=both  
flags=0000000 socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty f00 netflow-origin netflow-reply  
statistic(bytes/packets/allerr): org=1428/17/1 reply=1428/17/1 tuples=2  
tx speed(Bps/kbps): 86/0 rx speed(Bps/kbps): 86/0  
origin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0  
hook=post dir=resg act=snat 10.1.100.41:11166->172.16.200.55:8(172.16.200.6:11166)  
hook=resg act=resg act=dnat 172.16.200.55:11166->172.16.200.6:0(10.1.100.41:11166)  
misc=0 policy_id=2 pol_uuididx=8173 auth_info=0 chk_client_info=0 vd=0  
serial=000032ea tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
total session: 2 
```

l If there are two IPv6-IPv4 (NAT64) sessions, and only the first one matches filter ID 64: 

```python
# diagnose sys session6 list  
session6 info: proto=58 proto_state=00 duration=23 expire=59 timeout=0 refresh_dir=both  
flags=00000000 sockport=0 socktype=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=log may_dirty netflow-origin netflow-reply  
statistic(bytes/packets/allow_err): org=2392/23/0 reply=2392/23/0 tuples=2  
tx speed(Bps/kbps): 102/0 rx speed(Bps/kbps): 102/0  
orgin->sink: org pre->post, reply pre->post dev=8->43/43->8 
```

hook=pre dir=org act=dnat 2000:10:1:100::41:11138->65:ff9b::ac10:c837:128 (65:ff9b::ac10:c837:11138)   
hook=post dir=reply act=snat 65:ff9b::ac10:c837:11138->2000:10:1:100::41:129 (65:ff9b::ac10:c837:11138)   
peer=172.16.201.8:1066->172.16.200.55:8 naf=1   
hook=pre dir=org act=noop 172.16.201.8:1066->172.16.200.55:8(0.0.0.0:0)   
hook=post dir=reply act=noop 172.16.200.55:1066->172.16.201.8:0(0.0.0.0:0) misc=0 policy_id=4 pol_uuididx=8176 auth_info=0 chk_client_info=0 vd=0 serial=0000067e tos=ff/ff ips_view=9572 app_list=0 app=0 url_cat=0 rpdb_link_id=0000000 ngfwid=n/a   
npu_state=0x040001 no_offload   
no_ofld_reason: disabled-by-policy non-npu-intf   
session6 info: proto=58 proto_state=00 duration=25 expire=59 timeout=0 refresh_dir=both flags=0000000 sockport=0 socktype=0 use=3 origin-shaper= reply-shaper= per_ip_shaper= class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0 state=log may_dirty netflow-origin netflow-reply statistic(bytes/packets/allow_err): org=2600/25/0 reply=2600/25/0 tuples=2 tx speed(Bps/kbps): 103/0 rx speed(Bps/kbps): 103/0 origin->sink: org pre->post, reply pre->post dev=8->43/43->8 hook=pre dir=org act=dnat 2000:10:1:100::41:11137->65:ff9b::ac10:c89b:128 (65:ff9b::ac10:c89b:11137)   
hook=post dir=reply act=snat 65:ff9b::ac10:c89b:11137->2000:10:1:100::41:129 (65:ff9b::ac10:c89b:11137)   
peer=172.16.201.8:1065->172.16.200.155:8 naf=1   
hook=pre dir=org act=noop 172.16.201.8:1065->172.16.200.155:8(0.0.0.0:0) hook=post dir=reply act=noop 172.16.200.155:1065->172.16.201.8:0(0.0.0.0:O) misc=O policy_id=4 pol_uuididx=8176 auth_info=O chk_client_info=O vd=O serial=0000067d tos=ff/ff ips_view=9572 app_list=O app=O url_cat=O rpdb_link_id=0000000 ngfwid=n/a   
npu_state $=$ $^{\mathrm{O}}\times 4$ 4o4oooi no_offload   
no_ofld_reason: disabled-by-policy non-npu-intf   
total session6: 2 

4. Check on the collector server. The FlowSets are received on collector for the session/session6 if they do not match the filters. If the sessions match the filter in the system NetFlow, then no FlowSets are received on the collector. 

l IPv4-IPv4 FlowSets: 

Do not receive FlowSets that match exclusion filter ID 44: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/13c2046182345814ffa0b9f39cdd3e64fed2940e6b4247275aeb2abc8bd0e974.jpg)


Receive FlowSets that do not match any exclusion filters: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/76786e6f906bbcbfce15663f3b1282694f720bd5f4ec546b36d1b969289e4f17.jpg)


# l IPv6-IPv4 FlowSets:

Do not receive FlowSets that match exclusion filter ID 64: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/bc96bfb899a4ee872e085c53718cbff1e1055c505c50fef78039860646077eab.jpg)


Receive FlowSets that do not match any exclusion filters: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/759b916054b9cb8fa6e3f0b017a1af93ada9314a8be93e265bc8ca58fb975e30.jpg)


# sFlow

sFlow is a method of monitoring the traffic on your network to identify areas on the network that may impact performance and throughput. FortiGate supports sFlow v5. sFlow collector software is available from a number of third-party software vendors. For more information about sFlow, see www.sflow.org. 

The packet information that the FortiGate's sFlow agent collects depends on the interface type: 

l On an internal interface, when the interface receives packets from devices with private IP addresses, the collected information includes the private IP addresses. 

l On an external, or WAN, interface, when the interface receives to route to or from the internet, the collected information includes the IP address of the WAN interface as the source or destination interface, depending on the direction of the traffic. It does not include IP addresses that are NATed on another interface. 

sFlow datagrams contain the following information: 

l Packet headers, such as MAC, IPv4, and TCP 

l Sample process parameters, such as rate and pool 

l Input and output ports 

l Priority (802.1p and ToS) 

l VLAN (802.1Q) 

l Source prefixes, destination prefixes, and next hop addresses 

l BGP source AS, source peer AS, destination peer AS, communities, and local preference 

l User IDs (TACACS, RADIUS) for source and destination 

l Interface statistics (RFC 1573, RFC 2233, and RFC 2358) 

# Configuring sFlow

sFlow can be configured globally, then on traffic VDOMs and individual interfaces. When configuring sFlow on a VDOM, the collector can be specified, or the collector that is configured globally can be used. 

FortiOS can be configured with a maximum of three sFlow collectors. This also applies to multi-VDOM environments where a maximum of three sFlow collectors can be used globally and/or on a per-VDOMs basis. This enables up to a maximum of three unique parallel sFlow streams or transmissions per sFlow sample to three different sFlow collectors. 

sFlow is supported on some interface types, such as physical, VLAN, and aggregate. It is not supported on virtual interfaces, such as VDOM link, IPsec, GRE, or SSL. When configuring sFlow on an interface, the rate that the agent samples traffic, the direction of that traffic, and the frequency that the agent sends sFlow datagrams to the sFlow collector can be specified. If sFlow is configured on the VDOM that the interface belongs to, the agent sends datagrams to the collector configured for the VDOM. Otherwise, the datagrams are sent to the collector that is configured globally. 

Configuring sFlow for an interface disables NP offloading for all traffic on that interface. 

# To configure sFlow globally:

```txt
config system sflow   
config collectors   
edit <id> set collector-ip <ipv4_address> set collector-port <port> set source-ip <ipv4_address> set interface-select-method {auto | sdwan | specify} set interface <interface> next   
end   
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>collector-ip &lt;ipv4_address&gt;</td><td>Enter the IPv4 address of the sFlow collector that sFlow agents added to interfaces in this VDOM send sFlow datagrams to (default = 0.0.0.0).</td></tr><tr><td>collector-port &lt;port&gt;</td><td>Enter the UDP port number used for sending sFlow datagrams; only configure if required by the sFlow collector or network configuration (0 - 65535, default = 6343).</td></tr><tr><td>source-ip &lt;ipv4_address&gt;</td><td>Enter the source IP address for the sFlow agent.</td></tr><tr><td>interface-select-method {auto | sdwan | specify}</td><td>Specify how to select the outgoing interface to reach the server (default = auto).</td></tr><tr><td>interface &lt;interface&gt;</td><td>Enter the outgoing interface to reach the server.</td></tr></table>

# To configure sFlow for a VDOM:

```tcl
config vdom  
edit <vdom>  
    config system vdom-sflow  
    set vdom-sflow {enable | disable}  
    set collector-ip <ipv4_address>  
    set collector-port <port>  
    set source-ip <ipv4_address>  
    set interface-select-method {auto | sdwan | specify}  
    set interface <interface>  
end  
next  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>vdom-sflow {enable | disable}</td><td>Enable/disable the sFlow configuration for the current VDOM (default = disable).</td></tr><tr><td>collector-ip &lt;ipv4_address&gt;</td><td>Enter the IPv4 address of the sFlow collector that sFlow agents added to interface (default = 0.0.0.0).</td></tr><tr><td></td><td>If this option is not configured, the global setting will be used.</td></tr><tr><td>collector-port &lt;port&gt;</td><td>Enter the UDP port number used for sending sFlow datagrams (0 - 65535, default = 6343).Only configured this option if required by the sFlow collector or your network configuration.If this option is not configured, the global setting will be used.</td></tr><tr><td>source-ip &lt;ipv4_address&gt;</td><td>Enter the source IPv4 address that the sFlow agent used to send datagrams to the collector (default = 0.0.0.0).If this option is not configured, the FortiGate uses the IP address of the interface that it sends the datagram through.</td></tr><tr><td>interface-select-method {auto | sdwan | specify}</td><td>Specify how the outgoing interface to reach the server is selected (default = auto).</td></tr><tr><td>interface &lt;interface&gt;</td><td>Enter the outgoing interface used to reach the server.This option is only available when interface-select-method is specify.</td></tr></table>


To configure sFlow on an interface:


```tcl
config system interface  
edit <interface>  
set sflow-sampler {enable | disable}  
set sample-rate <integer>  
set polling-interval <integer>  
set sample-direction {tx | rx | both}  
next  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>sflow-sampler {enable | disable}</td><td>Enable/disable sFlow on this interface (default = disable).</td></tr><tr><td>sample-rate &lt;integer&gt;</td><td>Enter the average number of packets that the agent lets pass before taking a sample (10 - 99999, default = 2000).Setting a lower rate will sample a higher number of packets, increasing the accuracy or the sampling data, but also increasing the CPU and network bandwidth usage. The default value is recommended.</td></tr><tr><td>polling-interval &lt;integer&gt;</td><td>Enter the amount of time that the agent waits between sending datagrams to the collector, in seconds (1 - 255, default = 20).Setting a higher value lowers the amount of data that the agent sends across the network, but makes the collector&#x27;s view of the network less current.</td></tr><tr><td>sample-direction {tx | rx | both}</td><td>Select the direction of the traffic that the agent collects (default = both).</td></tr></table>

# Example 1: multiple sFlow collectors in a non-VDOM environment

In this example, three sFlow collectors are configured in a non-VDOM environment with sFlow sampling on the wan1 interface. 

# To configure multiple sFlow collectors:

1. Configure the sFlow collectors: 

```tcl
config system sflow
config collectors
edit 1
set collector-ip 10.1.1.1
set collector-port 6344
set source-ip 0.0.0.0
set interface-select-method auto
next
edit 2
set collector-ip 10.1.1.2
set collector-port 6345
set source-ip 0.0.0.0
set interface-select-method auto
next
edit 3
set collector-ip 10.1.1.3
set collector-port 6346
set source-ip 0.0.0.0
set interface-select-method auto
next
end
end 
```

2. Configure sFlow sampling on wan1: 

```txt
config system interface edit wan1 set sflow-sampler enable set sample-rate 2000 set polling-interval 20 set sample-direction both next   
end 
```

3. Verify the sFlow diagnostics. 

a. Verify the sFlow configuration status: 

```txt
diagnose test application sflowd 1 global collector:10.1.1.1:[6344] global source ip:0.0.0.0:[1399] 
```

global collector:10.1.1.2:[6345] global source ip: 0.0.0.0:[1399]   
global collector:10.1.1.3:[6346] global source ip: 0.0.0.0:[1399]   
vdom: root, index $= 0$ , vdom sflow collector is disabled(use global sflow config), primary (management vdom) intf:wan1 sample_rate:2000 polling_interval:20 sample的方向：both

b. Verify the sampled sFlow traffic packet capture: 

```txt
# diagnose sniffer packet any 'port 1399' 4 0 1  
interfaces=[any]  
filters=[port 6344 or port 6345 or port 6346]  
2023-11-14 15:44:41.658799 wan1 out 172.16.151.157.1399 -> 10.1.1.1.6344: udp 144  
2023-11-14 15:44:41.658829 wan1 out 172.16.151.157.1399 -> 10.1.1.2.6345: udp 144  
2023-11-14 15:44:41.658848 wan1 out 172.16.151.157.1399 -> 10.1.1.3.6346: udp 144 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/45c722733f99d274e31ec4654bda27ff38dd3c2169751b107f3e580ecf4f3f79.jpg)


The outgoing interface that is used to send the sampled sFlow traffic to the sFlow collector is decided by the routing table lookup. 

# Example 2: multiple sFlow collectors in a multi-VDOM environment

In this example, three sFlow collectors are configured in a multi-VDOM environment globally and per VDOM. sFlow sampling is on the wan1 and dmz interfaces. 

# To configure multiple sFlow collectors:

1. Configure the global sFlow collectors: 

```txt
config system sflow   
config collectors   
edit 1 set collector-ip 10.1.1.1 set collector-port 6344 set source-ip 0.0.0.0 set interface-select-method auto next edit 2 set collector-ip 10.1.1.2 set collector-port 6345 set source-ip 0.0.0.0 set interface-select-method auto next edit 3 set collector-ip 10.1.1.3 set collector-port 6346 set source-ip 0.0.0.0 
```

```txt
set interface-select-method auto next end end 
```

2. Configure the per-VDOM sFlow collectors: 

```tcl
config vdom  
edit testvdom  
config system vdom-sflow  
set vdom-sflow enable  
config collectors  
edit 1  
    set collector-ip 10.1.1.4  
    set collector-port 6347  
    set source-ip 0.0.0.0  
    set interface-select-method auto  
next  
edit 2  
    set collector-ip 10.1.1.5  
    set collector-port 6348  
    set source-ip 0.0.0.0  
    set interface-select-method auto  
next  
edit 3  
    set collector-ip 10.1.1.6  
    set collector-port 6349  
    set source-ip 0.0.0.0  
    set interface-select-method auto  
next  
end  
end  
next 
```

3. Configure sFlow sampling on wan1 and dmz: 

```tcl
config system interface  
edit wan1  
set vdom "root"  
set sflow-sampler enable  
set sample-rate 2000  
set polling-interval 20  
set sample-direction both  
next  
edit dmz  
set vdom "testvdom"  
set sflow-sampler enable  
set sample-rate 2000  
set polling-interval 20  
set sample-direction both 
```

```txt
next end 
```

4. Verify the sFlow diagnostics. 

a. Verify the sFlow configuration status: 

# diagnose test application sflowd 1   
global collector:10.1.1.1:[6344] global source ip:0.0.0.0:[1399]   
global collector:10.1.1.2:[6345] global source ip:0.0.0.0:[1399]   
global collector:10.1.1.3:[6346] global source ip:0.0.0.0:[1399]   
vdom: root, index $= 0$ , vdom sflow collector is disabled(use global sflow config), primary (management vdom) intf:wan1 sample_rate:2000 polling_interval:20 sampleDirection:both   
vdom: testvdom, index $= 1$ , vdom sflow collector is enabled, primary collector:10.1.1.4:[6347] src:192.168.1.1:[1399] collector:10.1.1.5:[6348] src:192.168.1.1:[1399] collector:10.1.1.6:[6349] src:192.168.1.1:[1399] intf:dMZ sample_rate:2000 polling_interval:20 sampleDirection:both 

b. Verify the sampled sFlow traffic packet capture: 

```shell
sudo root diagnose sniffer packet any 'port 1399' 4 0 1  
interfaces=[any]  
filters=[port 1399]  
2023-11-14 16:50:11.118807 wan1 out 172.16.151.157.1399 -> 10.1.1.1.6344: udp 144  
2023-11-14 16:50:11.118838 wan1 out 172.16.151.157.1399 -> 10.1.1.2.6345: udp 144  
2023-11-14 16:50:11.118865 wan1 out 172.16.151.157.1399 -> 10.1.1.3.6346: udp 144  
2023-11-14 16:50:20.198784 dmz out 192.168.1.1.1399 -> 10.1.1.4.6347: udp 144  
2023-11-14 16:50:20.198813 dmz out 192.168.1.1.1399 -> 10.1.1.5.6348: udp 144  
2023-11-14 16:50:20.198832 dmz out 192.168.1.1.1399 -> 10.1.1.6.6349: udp 144 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/2a27000f699d58e704b70accdde5bbbe23f21bcdc73a286634203eb9ec77e5b6.jpg)


The outgoing interface that is used to send the sampled sFlow traffic to the sFlow collector is decided by the routing table lookup. 

# Link monitor

The link monitor is a mechanism that allows the FortiGate to probe the status of a detect server in order to determine the health of the link, next hop, or the path to the server. Ping, TCP echo, UDP echo, HTTP, and TWAMP protocols can be used for the probes. Typically, the detect server is set to a stable server several hops away. Multiple servers can also be configured with options to define the protocol and weights for each server. 

The link monitor serves several purposes. In the most basic configuration, it can be used to detect failures and remove routes associated with the interface and gateway to prevent traffic from routing out the failed link. More granularity is added in 7.0 that allows only the routes specified in the link monitor to be removed from the routing table. With this benefit, only traffic to specific routing destinations are removed, rather than all routing destinations. 

Another enhancement starting in 7.0.1 is an option to toggle between enabling or disabling policy route updates when a link health monitor fails. 

The link monitor can also monitor remote servers for HA failover. Using the HA built-in link monitor, it is only able to detect physical link failovers to trigger HA link failover. With the link monitor, remote servers can be used to monitor the health of the path to the server in order to trigger HA failover. 

Finally, the link monitor can cascade the failure to other interfaces. When the update-cascade-interface option is enabled, the interface can be configured in conjunction with fail-detect enabled to trigger a link down event on other interfaces. 

The following topics provide more information about the link monitor: 

l Link monitor with route updates on page 794 

l Enable or disable updating policy routes when link health monitor fails on page 795 

l Add weight setting on each link health monitor server on page 798 

l Dual internet connections on page 546 

l SLA link monitoring for dynamic IPsec and SSL VPN tunnels on page 801 

# Link monitor with route updates

When a link monitor fails, only the routes that are specified in the link monitor are removed from the routing table, instead of all the routes with the same interface and gateway. If no routes are specified, then all of the routes are removed. Only IPv4 routes are supported. 

# Example

In this example, the FortiGate has several routes to 23.2.2.2/32 and 172.16.202.2/24, and is monitoring the link agg1 by pinging the server at 10.1.100.22. The link monitor uses the gateway 172.16.203.2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/289bb864723e38f60e1d700b6a7ab4c4c392694ec0d7fc3836364a60736e4660.jpg)


When the link monitor fails, only the routes to the specified subnet using interface agg1 and gateway 172.16.203.2 are removed. 

# To configure the link monitor:

```txt
config system link-monitor  
edit "22"  
set srcintf "agg1"  
set server "10.1.100.22"  
set gateway-ip 172.16.203.2  
set route "23.2.2.2/32" "172.16.202.0/24"  
next  
end 
```

# To check the results:

1. When the link monitor is alive: 

get router info routing-table static   
Routing table for VRF $\coloneqq 0$ $\mathsf{S}^{*}$ 0.0.0.0/0 [5/0] via 10.100.1.249, port12   
S 10.1.100.0/24 [10/0] via 172.16.203.2, agg1   
S 23.2.2.2/32 [10/0] via 172.16.203.2, agg1   
S 23.2.3.2/32 [10/0] via 172.16.203.2, agg1   
S 172.16.201.0/24 [10/0] via 172.16.200.4, port9   
S 172.16.202.0/24 [10/0] via 172.16.203.2, agg1   
S 172.16.204.0/24 [10/0] via 172.16.200.4, port9 [10/0] via 172.16.203.2, agg1 [10/0] via 172.16.206.2, vlan100, [100/0] 

2. When the link monitor is dead: 

get router info routing-table static   
Routing table for VRF $\coloneqq 0$ $\mathsf{S}^{*}$ 0.0.0.0/0 [5/0] via 10.100.1.249, port12   
S 10.1.100.0/24 [10/0] via 172.16.203.2, agg1   
S 23.2.3.2/32 [10/0] via 172.16.203.2, agg1   
S 172.16.201.0/24 [10/0] via 172.16.200.4, port9   
S 172.16.204.0/24 [10/0] via 172.16.200.4, port9 [10/0] via 172.16.203.2, agg1 [10/0] via 172.16.206.2, vlan100, [100/0] 

# Enable or disable updating policy routes when link health monitor fails

An option has been added to toggle between enabling or disabling policy route updates when a link health monitor fails. By disabling policy route updates, a link health monitor failure will not cause corresponding policy-based routes to be removed. 

```tcl
config system link-monitor  
edit <name>  
set update-policy-route {enable | disable} 
```

```txt
next end 
```

# Example

In the following topology, the FortiGate is monitoring the detect server, 10.1.100.22. The FortiGate has a policy-based route to destination 172.16.205.10 using the same gateway (172.16.202.1) and interface (port22). By configuring update-policy-route disable, the policy-based route is not removed when the link health monitor detects a failure. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/13659e79686a221947a2c4d480ecf06ba856ca7b8e393727b858fb1fbb270c60.jpg)


# To disable updating policy routes when the link health monitor fails:

1. Configure the link health monitor: 

```txt
config system link-monitor  
edit "test-1"  
set srcintf "port22"  
set server "10.1.100.22"  
set gateway-ip 172.16.202.1  
set failtime 3  
set update-policy-route disable  
next  
end 
```

2. Configure the policy route: 

```txt
config router policy  
edit 1  
set input-device "port16"  
set dst "172.16.205.10/255.255.255.255"  
set gateway 172.16.202.1  
set output-device "port22"  
set tos 0x14  
set tos-mask 0xff  
next  
end 
```

3. When the health link monitor status is up, verify that the policy route is active. 

a. Verify the link health monitor status: 

```txt
# diagnose sys link-monitor status  
Link Monitor: test-1, Status: alive, Server num(1), HA state: local(alive), shared(alive)  
Flags=0x1 init, Create time: Fri May 28 15:20:15 2021  
Source interface: port22 (14)  
Gateway: 172.16.202.1 
```

```txt
Interval: 500 ms  
Service-detect: disable  
Diffservcode: 000000  
Class-ID: 0  
Peer: 10.1.100.22(10.1.100.22)  
Source IP(172.16.202.2)  
Route: 172.16.202.2->10.1.100.22/32, gwy(172.16.202.1)  
protocol: ping, state: alive  
Latency(Min/Max/Avg): 0.374/0.625/0.510 ms  
Jitter(Min/Max/Avg): 0.008/0.182/0.074  
Packet lost: 0.000%  
Number of out-of-sequence packets: 0  
Fail Times(0/3)  
Packet sent: 7209, received: 3400, Sequence(sent/rcvd/exp): 7210/7210/7211 
```

b. Verify the policy route list: 

```python
# diagnose firewall proute list  
list route policy info(vf=root):  
id=1 dscp_tag=0xff 0xff flags=0x0 tos=0x14 tos_mask=0xff protocol=0 sport=0-0 iif=41  
dport=0-65535 oif=14.port22 gwy=172.16.202.1  
source wildcard(1): 0.0.0.0/0.0.0.0  
destination wildcard(1): 172.16.205.10/255.255.255.255  
hit_count=1 last_used=2021-05-27 23:04:33 
```

4. When the health link monitor status is down, verify that the policy route is active: 

a. Verify the link health monitor status: 

# diagnose sys link-monitor status   
Link Monitor: test-1, Status: die, Server num(1), HA state: local(die), shared(die)   
Flags $= 0\times 9$ init log_downgateway, Create time: Fri May 28 15:20:15 2021   
Source interface: port22 (14)   
Gateway: 172.16.202.1   
Interval: 500 ms   
Service-detect: disable   
Diffservcode: 000000   
Class-ID: 0   
Peer: 10.1.100.22(10.1.100.22) Source IP(172.16.202.2) Route: 172.16.202.2->10.1.100.22/32, gwy(172.16.202.1) protocol: ping, state: die Packet lost: 11.000% Number of out-of-sequence packets: 0 Recovery times(0/5) Fail Times(0/3) Packet sent: 7293,received: 3471, Sequence(sent/rcvd/exp): 7294/7281/7282 

b. Verify the policy route list: 

```python
# diagnose firewall proute list  
list route policy info(vf=root):  
id=1 dscp_tag=0xff 0xff flags=0x0 tos=0x14 tos_mask=0xff protocol=0 sport=0-0 iif=41  
dport=0-65535 oif=14.port22) gwy=172.16.202.1 
```

```txt
source wildcard(1): 0.0.0.0/0.0.0.0  
destination wildcard(1): 172.16.205.10/255.255.255.255  
hit_count=1 last_used=2021-05-27 23:04:33 
```

If the update-policy-route setting is enabled, the link health monitor would be down and the policybased route would be disabled: 

# diagnose firewall proute list   
list route policy info(vf=root):   
id=1 dscp_tag $\coloneqq$ 0xff 0xff flags $=$ 0x8 disable tos $\coloneqq$ 0x14 tos_mask $\coloneqq$ 0xff protocol $\coloneqq$ 0 sport $\coloneqq$ 0-0 iif=41   
dport $\coloneqq$ 0-65535 oif $\coloneqq$ 14 port22) gwy $\coloneqq$ 172.16.202.1   
source wildcard(1): 0.0.0.0/0.0.0.0   
destination wildcard(1): 172.16.205.10/255.255.255.255   
hit_count=1 last_used=2021-05-27 23:04:33 

# Add weight setting on each link health monitor server

Prior to FortiOS 7.0.1, the link health monitor is determined to be dead when all servers are unreachable. Starting in 7.0.1, the link health monitor can configure multiple servers and allow each server to have its own weight setting. When the link health monitor is down, it will trigger static route updates and cascade interface updates if the weight of all dead servers exceeds the monitor's fail weight threshold. 

```tcl
config system link-monitor  
edit <name>  
set srcintf <interface>  
set server-config {default | individual}  
set fail-weight <integer>  
config server-list  
edit <id>  
set dst <address>  
set weight <integer>  
next  
end  
next 
```

```txt
server-config Set the server configuration mode: default: all servers share the same attributes. individual: some attributes can be specified for individual servers.   
fail-weight <integer> Threshold weight to trigger link failure alert (0 - 255, default = 0).   
server-list Configure the servers to be monitored by the link monitor.   
dst <address> Enter the IP address of the server to be monitored.   
weight <integer> Weight of the monitor to this destination (0 - 255, default = 0). 
```

# Examples

In the following topology, there are two detect servers that connect to the FortiGate through a router: server 1 (10.1.100.22) and server 2 (10.1.100.55). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/d2bc3a255678228eb03c0b8d70a9c266a3c156db442245b932b4800aa371d12d.jpg)


# Alive link health monitor

In this configuration, one server is dead and one server alive. The failed server weight is not over the threshold, so the link health monitor status is alive. 

# To configure the weight settings on the link health monitor:

1. Configure the link health monitor: 

```tcl
config system link-monitor  
edit "test-1"  
set srcintf "port22"  
set server-config individual  
set gateway-ip 172.16.202.1  
set failtime 3  
set fail-weight 40  
config server-list  
edit 1  
set dst "10.1.100.22"  
set weight 60  
next  
edit 2  
set dst "10.1.100.55"  
set weight 30  
next  
end  
next 
```

2. Trigger server 2 to go down. The link monitor is still alive because the fail weight threshold has not been reached. 

3. Verify the link health monitor status: 

```txt
# diagnose sys link-monitor status test-1  
Link Monitor: test-1, Status: alive, Server num(2), HA state: local(alive), shared(alive)  
Flags=0x1 init, Create time: Fri Jun 4 17:23:29 2021  
Source interface: port22 (14)  
Gateway: 172.16.202.1 
```

```txt
Interval: 500 ms  
Service-detect: disable  
Diffservcode: 000000  
Class-ID: 0  
Fail-weight (40): not activated  
Peer: 10.1.100.22(10.1.100.22)  
Source IP(172.16.202.2)  
Route: 172.16.202.2->10.1.100.22/32, gwy(172.16.202.1)  
protocol: ping, state: alive  
Latency(Min/Max/Avg): 0.417/0.585/0.530 ms  
Jitter(Min/Max/Avg): 0.007/0.159/0.057  
Packet lost: 0.000%  
Number of out-of-sequence packets: 0  
Fail Times(0/3)  
Packet sent: 239, received: 236, Sequence(sent/rcvd/exp): 240/240/241  
Peer: 10.1.100.55(10.1.100.55)  
Source IP(172.16.202.2)  
Route: 172.16.202.2->10.1.100.55/32, gwy(172.16.202.1)  
Fail weight 30 applied  
protocol: ping, state: dead  
Packet lost: 100.000%  
Number of out-of-sequence packets: 0  
Recovery times(0/5) Fail Times(1/3)  
Packet sent: 239, received: 3, Sequence(sent/rcvd/exp): 240/4/5 
```

# Dead link health monitor

In this configuration, one server is dead and one server alive. The failed server weight is over the threshold, so the link health monitor status is dead. 

# To configure the weight settings on the link health monitor:

1. Configure the link health monitor: 

```txt
config system link-monitor  
edit "test-1"  
set srcintf "port22"  
set server-config individual  
set gateway-ip 172.16.202.1  
set failtime 3  
set fail-weight 40  
config server-list  
edit 1  
set dst "10.1.100.22"  
set weight 30  
next  
edit 2  
set dst "10.1.100.55"  
set weight 50  
next  
end 
```

```txt
next end 
```

2. Trigger server 2 to go down. The link monitor is dead because the fail weight threshold has been reached. 

3. Verify the link health monitor status: 

# diagnose sys link-monitor status test-1   
Link Monitor: test-1, Status: dead, Server num(2), HA state: localdead), shared(dead)   
Flags $= 0\mathrm{x}9$ init log_downgateway, Create time: Fri Jun 4 17:23:29 2021   
Source interface: port22 (14)   
Gateway: 172.16.202.1   
Interval: 500 ms   
Service-detect: disable   
Diffservcode: 000000   
Class-ID: 0   
Fail-weight (40): activated   
Peer: 10.1.100.22(10.1.100.22) Source IP(172.16.202.2) Route: 172.16.202.2->10.1.100.22/32, gwy(172.16.202.1) protocol: ping, state: alive Latency(Min/Max/Avg): 0.393/0.610/0.520 ms Jitter(Min/Max/Avg): 0.009/0.200/0.095 Packet lost: 0.000% Number of out-of-sequence packets: 0 Fail Times(0/3) Packet sent: 680, received: 677, Sequence(sent/rcvd/exp): 681/681/682   
Peer: 10.1.100.55(10.1.100.55) Source IP(172.16.202.2) Route: 172.16.202.2->10.1.100.55/32, gwy(172.16.202.1) Fail weight 50 applied protocol: ping, state: dead Packet lost: 100.000% Number of out-of-sequence packets: 0 Recovery times(0/5) Fail Times(1/3) Packet sent: 680, received: 3, Sequence(sent/rcvd/exp): 681/4/5 

# SLA link monitoring for dynamic IPsec and SSL VPN tunnels

The link health monitor settings can measure SLA information of dynamic VPN interfaces, which assign IP addresses to their clients during tunnel establishment. This includes SSL VPN tunnels, IPsec remote access, and IPsec site-to-site tunnels. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/53462e650c3cf327463818012122a31a920f8c05937905703053e30a80d1013a.jpg)


This feature currently only supports IPv4 and the ICMP monitoring protocol. In the IPsec tunnel settings, net-device must be disabled. 

```typescript
config system link-monitor edit <name> set server-type {static | dynamic} next end 
```

# To view the dial-up tunnel statistics:

```txt
# diagnose sys link-monitor tunnel {name | all} [<tunnel_name>] 
```

# Example

In this example, endpoint users dial up using FortiClient to create IPSec tunnels with the FortiGate and obtain IP addresses. The link monitor on the FortiGate's dynamic VPN interface detects the path quality to the endpoints. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/908855b5d2429793f96c24f05ad07158a0aca6fb4b06437e6445928cf052a7e8.jpg)


# To configure SLA link health monitoring in dynamic IPsec tunnels:

1. Configure the IPsec phase 1 interface: 

```txt
config vpn ipsec phase1-interface edit "for Branch" set type dynamic set interface "port15" set mode aggressive set peertype any set net-device disable set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set dpd on-idle set dhgrp 5 set xauthtype auto set authusrgrp "vpngroup" set assign-ip-from name set ipv4-netmask 255.255.255.0 set dns-mode auto set ipv4-split-include "172.16.205.0" set ipv4-name "client_range" set save-password enable set psksecret \*\*\*\*\*\*\* set dpd-retryinterval 60 next end 
```

2. Configure the IPsec phase 2 interface: 

```txt
config vpn ipsec phase2-interface edit "for/Branch_p2" set phase1name "for/Branch" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set dhgrp 5 next end 
```

3. Configure the dynamic interface: 

```batch
config system interface edit "for Branch" set vdom "root" set ip 10.10.10.254 255.255.255.255 set type tunnel set remote-ip 10.10.10.253 255.255.255.0 set snmp-index 100 set interface "port15" next end 
```

4. Add the IPsec dial-up tunnel to the link health monitor: 

```txt
config system link-monitor  
edit "1"  
set srcintf "for Branch"  
set server-type dynamic  
next  
end 
```

5. Once endpoint users have connected using FortiClient, verify the tunnel information: 

```txt
get vpn ipsec tunnel summary  
'for/Branch_0' 10.1.100.23:0 selectors(total,up): 1/1 rx(pkt,err): 21091/0 tx(pkt,err): 20741/0  
'for/Branch_1' 10.1.100.13:0 selectors(total,up): 1/1 rx(pkt,err): 19991/0 tx(pkt,err): 20381/0 
```

6. Verify the link health monitor status: 

```txt
# diagnose sys link-monitor tunnel all  
for/Branch_0 (1): state=alive, peer=10.10.10.1, create_time=2022-02-08 10:43:11, srcintf=for/Branch, latency=0.162, jitter=0.018, pktloss=0.000%  
for/Branch_1 (1): state=alive, peer=10.10.10.2, create_time=2022-02-08 10:49:24, srcintf=for/Branch, latency=0.266, jitter=0.015, pktloss=0.000% 
```

7. Manually add 200 ms latency on the path between the FortiGate and FortiClients. 

8. Verify the link health monitor status again: 

```python
# diagnose sys link-monitor tunnel all  
for/Branch_0 (1): state=alive, peer=10.10.10.1, create_time=2022-02-08 10:43:11, srcintf=for/Branch, latency=200.177, jitter=0.021, pktloss=0.000%  
for/Branch_1 (1): state=alive, peer=10.10.10.2, create_time=2022-02-08 10:49:24, srcintf=for/Branch, latency=200.257, jitter=0.017, pktloss=0.000% 
```

# IPv6

From an administrative point of view IPv6 works almost the same as IPv4 in FortiOS. The primary difference is the use of IPv6 format for addresses. See IPv6 overview on page 805 for more information. 

By default, the IPv6 settings are not displayed in the GUI. 

# To enable IPv6 in the GUI:

1. Go to System $>$ Feature Visibility. 

2. Under Core Features, enable IPv6. 

3. Click Apply. 

Once enabled, you will be able to use IPv6 addresses as well as the IPv4 addressing for the following FortiGate firewall features which are not limited to: 

l Interfaces 

l DHCP Server 

l DHCP Relay 

DNS 

l Static Routes 

l Firewall Policy 

l NAT 

l Addresses 

l Virtual IPs 

l IP Pools 

l IPsec VPN 

l GRE over IPsec 

This section also contains the following topics: 

l IPv6 overview on page 805 

l IPv6 quick start on page 806 

l Neighbor discovery proxy on page 809 

l IPv6 address assignment on page 811 

l NAT66, NAT46, NAT64, and DNS64 on page 827 

l DHCPv6 relay on page 839 

l IPv6 tunneling on page 840 

l IPv6 Simple Network Management Protocol on page 852 

l Dynamic routing in IPv6 on page 855 

l IPv6 configuration examples on page 857 

# IPv6 overview

Internet Protocol version 6 (IPv6) is the latest version of the Internet Protocol (IP) and was developed to address the limitations of its predecessor, IPv4. The primary issue with IPv4 is its limited number of addresses, which are based on a 32-bit scheme and have a theoretical limit of 2 to the power of 32. In contrast, IPv6 uses a 128-bit address scheme, allowing for a much larger theoretical limit of 2 to the power of 128 addresses. 

In simpler terms: 

l IPv4 can support 4 294 967 296 addresses. 

l IPv6 can support 340 282 366 920 938 463 463 374 607 431 768 211 456 addresses. 

In addition to the expanded number of addresses, some of the other benefits of IPv6 include: 

l More efficient routing due to reduction in the size of routing tables. This is achieved through hierarchical address allocation, which allows for more efficient routing of data packets. 

l Reduced management requirements by supporting stateless auto-reconfiguration of hosts. This means that devices can automatically configure their network settings without the need for manual intervention. 

l Improved methods to change Internet Service Providers. With IPv6, it is easier for users to switch between different ISPs without experiencing any service disruption. 

l Better mobility support by providing seamless connection. This means that devices can move between different networks without losing their connection. 

l Multi-homing. This allows a device to have multiple network connections, providing increased reliability and redundancy. 

l Improved security with built-in support for IPsec. IPsec is a security protocol that provides authentication and encryption for data transmitted over a network. 

l IPv6 offers scoped addresses with link-local, unique local, and global address spaces. This allows for more flexible addressing and improved network organization. 

<table><tr><td>Address Type</td><td>Notation</td><td>Description</td><td>Example</td></tr><tr><td>Link-local Unicast</td><td>FE80::/10</td><td>Designed for use on a local link and are automatically configured on all interfaces. These addresses are not routable.</td><td>FE80::1</td></tr><tr><td>Unique Local Unicast</td><td>FC00::/7</td><td>Similar to IPv4 private addresses and can be used on your own network. They are not routable globally.</td><td>FC00::1
FD00::1</td></tr><tr><td>Global Unicast</td><td>2001::/3</td><td>Similar to IPv4 public addresses and can be used on the Internet. They are routable globally.</td><td>2001::1
3000::1</td></tr></table>

See Internet Protocol Version 6 Address Space for more information. 

# IPv6 quick start

This section provides an introduction to setting up a few basic IPv6 settings on the FortiGate. See Summary of steps on page 29 for more information about basic FortiGate administration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/19fc60939c4b5d279f0dfd0b4c15d0249aef748accf25c0494435924ffff69a9.jpg)


This chapter provides instructions for basic IPv6 configuration that should work in most cases, regardless of whether the device has an existing IPv4 configuration or is a new FortiGate device. 

The topics covered in this section include: 

l Configuring an interface on page 806 

l Configuring the default route on page 807 

l Configuring the DNS on page 807 

l Configuring the address object on page 808 

l Configuring the address group on page 808 

l Configuring the firewall policy on page 809 

Before starting, make sure to enable the IPv6 feature. 

# To enable IPv6 in the GUI:

1. Go to System $>$ Feature Visibility. 

2. Under Core Features, enable IPv6. 

3. Click Apply. See IPv6 quick start example on page 858 for a sample configuration. 

# Configuring an interface

# To configure an interface in the GUI:

1. Go to Network $>$ Interfaces. 

2. Select an interface and click Edit. 

3. In the Address section, enter the IPv6 Address/Prefix. 

4. In the Administrative Access section, select the IPv6 access options as needed (such as PING, HTTPS, and SSH). 

5. Click OK. 

# To configure an interface in the CLI:

```typescript
config system interface edit <interface name> config ipv6 set ip6-address <IPv6 prefix> set ip6-allowaccess {ping | https | ssh | snmp | http | telnet | fgfm | fabric | scim | probe-response} end 
```

```txt
next end 
```

# Configuring the default route

Setting the default route enables basic routing to allow the FortiGate to return traffic to sources that are not directly connected. The gateway address should be your existing router or L3 switch that the FortiGate is connected to. Set the interface to be the interface the gateway is connected to. 

# To configure the default route in the GUI:

1. Go to Network $>$ Static Routes. 

2. Click Create New $>$ IPv6 Static Route. 

3. Leave the Destination prefix as ::/0. This is known as a default route, since it would match any IPv6 address. 

4. Enter the Gateway Address. 

5. Select an Interface. 

6. Click OK. 

# To configure the default route in the CLI:

```txt
config router static6 edit 0 set gateway <IPv6 address> set device <interface name> next end 
```

# Configuring the DNS

# To configure a DNS domain list in the GUI:

1. Go to Network $>$ DNS. 

2. Under IPv6 DNS Settings, configure the primary and secondary DNS servers as needed. 

3. Click Apply. 

# To configure a DNS domain list in the CLI:

```txt
config system dns
set ip6-primary <IPv6 address>
set ip6-secondary <IPv6 address>
end 
```

# Configuring the address object

Addresses define sources and destinations of network traffic and can be used in many functions such as firewall policies, ZTNA, and so on. When creating an IPv6 address object, several different types of addresses can be specified similar to IPv4 addresses. See Address Types on page 1873 for more information. 

# To configure an IPv6 address in the GUI:

1. Go to Policy & Objects $>$ Addresses and select IPv6 Address. 

2. Select Create new. 

3. Enter a Name for the address object. 

4. In the Type field, select one of the types from the dropdown menu. 

5. Configure the rest of the settings as required. 

6. Click OK. 

# To configure an IPv6 address in the CLI:

```txt
config firewallalladdress6 edit <name> set type{ipprefix丨iprange丨fqdn丨geography丨dynamic丨template丨mac丨route-tag} next   
end
```

# Configuring the address group

Address groups are designed for ease of use in the administration of the device. See Address group on page 1893 for more information. 

# To create an address group:

1. Go to Policy & Objects $>$ Addresses and select IPv6 Address Group. 

2. Go to Create new. 

3. Enter a Name for the address object. 

4. Select the $^ +$ in the Members field. The Select Entries pane opens. 

5. Select members of the group. It is possible to select more than one entry. Select the x icon in the field to remove an entry. 

6. Enter any additional information in the Comments field. 

7. Click OK. 

# To configure an address group in the CLI:

```txt
config firewall1 addrgrp6 edit <name> set member <name> 
```

```txt
next end 
```

# Configuring the firewall policy

A firewall policy must be in place for any traffic that passes through a FortiGate. See Firewall policy on page 1686 for more information. 

# To create a firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Enter a Name and configure the following necessary settings: 

<table><tr><td>Incoming Interface</td><td>Incoming (ingress) interface</td></tr><tr><td>Outgoing Interface</td><td>Outgoing (egress) interface</td></tr><tr><td>Source</td><td>Source IPv6 address name and address group names</td></tr><tr><td>Destination</td><td>Destination IPv6 address name and address group names</td></tr><tr><td>Schedule</td><td>Schedule name</td></tr><tr><td>Service</td><td>Service and service group names</td></tr><tr><td>Action</td><td>Policy action</td></tr></table>

# To configure a firewall policy in the CLI:

```tcl
config firewall policy  
edit<policyid>  
set srcintf <name>  
set dstintf <name>  
set action {accept | deny}  
set srcaddr6 <name>  
set dstaddr6 <name>  
set schedule <name>  
set service <name>  
next  
end 
```

See IPv6 quick start example on page 858 for a sample configuration. 

# Neighbor discovery proxy

This feature provides support for proxying the IPv6 Neighbor Discovery Protocol (NDP) to allow the following ICMP messages to be forwarded between upstream and downstream interfaces. 

<table><tr><td>Message type</td><td>Function</td></tr><tr><td>Router Solicitation (RS)</td><td>Used by hosts to find any routers in a local segment and to request that they advertise their presence on the network.</td></tr><tr><td>Router Advertisement (RA)</td><td>Used by an IPv6 router to advertise its presence on the network.</td></tr><tr><td>Neighbor Solicitation (NS)</td><td>Sent by a host to determine a remote host&#x27;s link layer IPv6 address. Verifies the reachability of the neighbor or remote host in the Neighbor Discovery (ND) table</td></tr><tr><td>Neighbor Advertisement (NA)</td><td>Message used by the host to respond to an NS message. If an NS message is received by a remote host, it reciprocates with an NA message to the originating host. Additionally, this message is used by a host to announce a link layer address change.</td></tr><tr><td>Network Redirect</td><td>Message used by IPv6 routers to notify an originating host of a more optimal next-hop address for a specific destination. Only routers can send redirect messages. Redirect messages are exclusively processed by hosts.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/ff38e679f9312912f5c4502ad4f8b1c5f5dab6b9e9080258ef9d614ae9c492ef.jpg)


Typically only one interface receives RA traffic, and the interface is automatically considered the upstream interface. 

The Neighbor Discovery Protocol (NDP) is a layer 2 protocol that performs several tasks to improve the efficiency and consistency of data transmission across multiple networks and processes. NDP uses ICMPv6 messages to perform the following tasks: 

l Stateless auto-configuration: This enables the auto-configuration of IPv6 addresses without the need for a DHCP server. This means that each host on the network can automatically configure its unique IPv6 link-local address and global unicast address. 

l Address Resolution: NDP performs a function similar to IPv4's Address Resolution Protocol (ARP), but instead of using ARP, it uses NDP to dynamically resolve IPv6 addresses to their corresponding MAC addresses. 

l Neighbor Unreachability Detection (NUD): This function detects when a host is no longer reachable, allowing for more efficient routing and data transmission. 

l Duplicate Address Detection (DAD): This function verifies that there is no duplication of unicast IPv6 addresses in the network, ensuring that each host has a unique address. 

Configure ND proxy in the CLI using the following syntax: 

```txt
config system nd-proxy
    set status {enable|disable}
    set member <interface> <interface> [<interface>...]
end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>status</td><td>Enable/disable the use of neighbor discovery proxy.</td></tr><tr><td>member</td><td>List of interfaces using the neighbor discovery proxy.</td></tr></table>

In this example, the client is connected to a FortiGate device that is configured as an ND (Neighbor Discovery) proxy. Port1 is the upstream interface that receives Router Advertisement (RA) traffic, and port5 is the downstream interface that connects to the client. This setup allows the FortiGate device to facilitate communication between the client and the IPv6 router. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/6236c224c2da6241d84753b2d0f32cbdd070708327cdeab95bbe2bf72888f917.jpg)


# To configure ND Proxy on FortiGate:

1. Enable address auto-configuration on the upstream interface: 

```txt
config system interface edit "port1" config ipv6 set autoconf enable end next end 
```

2. Enable ND proxy on the interfaces: 

```txt
config system nd-proxy set status enable set member "port1" "port5" end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/acb33ec2489d77727bf29838d50533f8d298a3dab0d902e5d60bced03f12f0e6.jpg)


See RFC 4389 for more information on Neighbor Discovery Proxies (ND Proxy). 

# IPv6 address assignment

On the FortiGate, an interface can use the following methods to obtain an IPv6 address: 

<table><tr><td>Method</td><td>Overview</td></tr><tr><td>IPv6 stateless address auto-configuration (SLAAC) on page 812</td><td>• Enables each network host to auto-configure a unique IPv6 address.
• The lack of a state eliminates the need for a centralized server, thereby simplifying network management.
• SLAAC does not provide DNS server addresses to hosts.</td></tr><tr><td>DHCPv6 stateful server on page 813</td><td>• Provides IPv6 addresses and additional information to hosts, such as a DNS server list and a domain name.
• Offers more control to the administrator in assigning addresses, but requires extra configuration.</td></tr><tr><td>SLAAC with DHCPv6stateless server on page 818</td><td>Combines the benefits of SLAAC and DHCPv6.Enables each host on the network to auto-configure a unique IPv6address and allows them to obtain additional information, such as aDNS server list and a domain name.</td></tr><tr><td>IPv6 prefix delegation onpage 821</td><td>Enables internet service providers (ISPst) to provide organizationswith a block of addresses that can be distributed throughout theirnetwork.</td></tr></table>

Deciding which method to employ should be based on the requirements of your system and your overall IT practice. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/a7210a787390ac3c34184f072029c84a1748b98bc6f37bd7deb475c34b0dabbb.jpg)


You can configure IPv6 using the CLI. To configure IPv6 using the GUI, ensure IPv6 is enabled by going to System $>$ Feature Visibility and enabling IPv6. 

# IPv6 stateless address auto-configuration (SLAAC)

FortiGate can easily obtain an IPv6 address on any given interface using SLAAC (stateless address autoconfiguration). SLAAC is designed only for IP assignments and does not provide DNS server addresses to hosts. See RFC 4862 for more information. 

Use one of the following options to obtain a DNS server address: 

l DHCPv6 stateful server on page 813 

l SLAAC with DHCPv6 stateless server on page 818 

In this example, the Enterprise Core FortiGate is connected to the First Floor FortiGate. The Enterprise Core FortiGate has SLAAC enabled, which allows the First Floor FortiGate to automatically obtain an IPv6 address using the auto-configuration IPv6 address option. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/2453c9acef326b805622171de9824a93c2c9189eeb168a122480e3f295873543.jpg)


# To enable IPv6 auto-configuration in the GUI:

1. Configure SLAAC on the Enterprise Core FortiGate: 

a. Go to Network $>$ Interfaces and edit port5. 

b. Configure the following settings: 

<table><tr><td>IPv6 addressing mode</td><td>Manual</td></tr><tr><td>IPv6 Address/Prefix</td><td>2001:db8:d0c:1::1/64</td></tr><tr><td>Stateless Address Auto-configuration (SLAAC)</td><td>Enable</td></tr></table>

IPv6 prefix list 

Enable 

IPv6 prefix 

2001:db8:d0c:1::/64 

c. Click OK. 

2. Configure the First Floor FortiGate to automatically obtain an IPv6 address: 

a. Go to Network $>$ Interfaces and edit port5. 

b. Enable Auto configure IPv6 address. The First Floor FortiGate uses the prefix that it obtains from the Enterprise Core FortiGate interface, and automatically generates an IPv6 address. 

3. Verify that the First Floor FortiGate automatically generated an IPv6 address: 

a. Go to Network $>$ Interfaces and edit port5. The IPv6 Address/Prefix field is prepopulated with an IPv6 address. 

# To enable IPv6 auto-configuration in the CLI:

1. Configure SLAAC on the Enterprise Core FortiGate: 

```txt
config system interface  
edit "port5"  
config ipv6  
set ip6-address 2001:db8:d0c:1::1/64  
set ip6-send-adv enable  
config ip6-prefix-list  
edit 2001:db8:d0c:1::/64  
next  
end  
end  
next 
```

2. Configure the First Floor FortiGate to automatically obtain an IPv6 address: 

```txt
config system interface edit "port5" config ipv6 set autoconf enable end next   
end 
```

3. Verify that the First Floor FortiGate automatically generated an IPv6 address: 

```txt
# diagnose ipv6 address list | grep port5
dev=4 devname=port5 flag= scope=0 prefix=64 addr=2001:db8:d0c:1:20c:29ff:fe4d:f83d
preferred=604419 valid=2591619 cstamp=976270 tstamp=979470 
```

# DHCPv6 stateful server

Similar to a DHCPv4 server, a DHCPv6 server is stateful. It can track client/server states, assign IP addresses to clients, and maintain full control over the process. In addition to assigning IP addresses, a 

DHCP server can also provide DNS server addresses. However, this IP address assignment method does not support failover protection. If the DHCPv6 server fails, hosts are unable to obtain an IPv6 address, and the network ceases to function. Furthermore, DHCPv6 does not provide gateway information. See RFC 3315 for more information. 

DHCPv6 server/client can accommodate multiple DHCP options, including fqdn, hex (default), ip6, and string. Option 16 or Vendor Class Option is also supported, which allows IP pools and options to be assigned based on VCI matching for DHCPv6 server and client. 

# Example: basic configuration

In this example, the Enterprise Core FortiGate is connected to the First Floor FortiGate. The Enterprise Core FortiGate has a stateful DHCPv6 server configured that allows the First Floor FortiGate to automatically obtain an IPv6 address and DNS server address using the DHCP option. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/eb009a05bc8614639e89f8ec62ecc597071a2c5112ba9adedafad194b0bfc1f3.jpg)


# To configure a DHCPv6 stateful server in the GUI:

1. Configure the Enterprise Core FortiGate with DHCPv6 stateful server: 

a. Go to Network $>$ Interfaces and edit port5. 

b. Configure the following settings: 

<table><tr><td>DHCPv6 Server</td><td>Enable</td></tr><tr><td>IPv6 subnet</td><td>2001:db8:d0c:1::/64</td></tr><tr><td>DNS service</td><td>Same as System DNS</td></tr><tr><td>Stateful server.</td><td>Enable</td></tr><tr><td>IP mode</td><td>IP range</td></tr><tr><td>Address range</td><td>2001:db8:d0c:1::a to 2001:db8:d0c:1::f</td></tr></table>

c. Click OK. 

2. Configure the First Floor FortiGate to obtain an IPv6 address using DHCP: 

a. Go to Network $>$ Interfaces and edit port5. 

b. Set IPv6 addressing mode to DHCP. 

c. Click OK. 

3. Verify that the First Floor FortiGate obtained an IPv6 address and DNS server address from the DHCPv6 server: 

a. Go to Network $>$ Interfaces and edit port5. The Obtained IP/Netmask and Acquired DNS fields are populated with an IPv6 address. 

# To configure a DHCPv6 stateful server in the CLI:

1. Configure the Enterprise Core FortiGate with DHCPv6 stateful server: 

```batch
config system dhcp6 server
edit 1
set dns-service default
set subnet 2001:db8:d0c:1::/64
set interface "port5"
config ip-range
edit 1
set start-ip 2001:db8:d0c:1::a
set end-ip 2001:db8:d0c:1::f
next
end
next 
```

2. Configure the First Floor FortiGate to obtain an IPv6 address using DHCP: 

```txt
config system interface edit "port5" config ipv6 set ip6-mode dhcp end next end 
```

3. Verify that the First Floor FortiGate obtained an IPv6 address and DNS server address from the DHCPv6 server: 

```txt
# diagnose ipv6 address list | grep port5
dev=4 devname=port5 flag=P scope=0 prefix=128 addr=2001:db8:d0c:1::a preferred=4294967295
valid=4294967295 cstamp=1298969 tstamp=1298969ip6-address
# dia test application dnsproxy 3
worker idx: 0
VDOM: root, index=0, is primary, vdom dns is enabled, pip-0.0.0.0 dns_log=1
dns64 is disabled
DNS servers:
2001:db8:d0c:1::ff:53 vrf=0 tz=0 encrypt=none req=1 to=1 res=0 rt=0 ready=1 timer=0 probe=0
failure=1 last_FAILED=19812 
```

# Example: multiple DHCP options

The DHCPv6 server/client can accommodate multiple (more than three) DHCP options: fqdn, hex (default), ip6, and string. 

# To configure the options and IP range when the FortiGate is the DHCPv6 server:

```txt
config system dhcpp6 server
edit 1
set dns-service default 
```

```txt
set subnet 2000:11:1::/64   
set interface "port3"   
config options edit 1 set code 16 set type string set value "vendor class option" next edit 2 set code 15 set type string set value "user class option" next edit 3 set code 72 set type string set value "www.test.com" next edit 4 set code 70 set type ip6 set ip6 2000:8:8:8::8 next edit 5 set code 96 set type hex set value "0000013700084d53465420352e30" next end config ip-range edit 1 set start-ip 2000:11:1:1::2 set end-ip 2000:11:1::10 next end next edit 2 set subnet 2000:10:1:100::/64 set interface "port2" config ip-range edit 1 set start-ip 2000:10:1:100::11 set end-ip 2000:10:1:100::11 next end end next end 
```

To configure the options and IP range when the FortiGate is a DHCPv6 client: 

```txt
config system interface edit "port3" 
```

```tcl
set vdom "vdom1"  
set allowaccess ping https ssh snmp http telnet  
set type physical  
set snmp-index 5  
config ipv6  
    set ip6-mode dhcp  
    config client-options  
        edit 1  
        set code 16  
        set type hex  
        set value "0000013700084d53465420352e30"  
        next  
    end  
    set ip6-allowaccess ping https ssh http telnet  
    end  
    set macaddr 00:09:0f:09:00:00  
    next  
end 
```

# Example: VCI matching in IP ranges

DHCPv6 supports option 16, also known as the Vendor Class Option. This allows IP pools and options assignment based on VCI matching for DHCPv6 server and client. 

# VCI matching in IP ranges

There are three cases: 

1. If VCI matching is disabled in the IP range, then the DHCP client can get an IP address. This is the default. 

2. If VCI matching is enabled and the VCI value matches the DHCP client, then the DHCP client can get an IP address. 

3. If VCI matching is enabled and the VCI value does not match the DHCP client, then the DHCP client cannot get an IP address. 

# To enable VCI matching in an IP range:

```tcl
config system dhcp6 server  
edit 2  
set subnet 2000:10:1:100::/64  
set interface "port2"  
config ip-range  
edit 1  
set start-ip 2000:10:1:100::11  
set end-ip 2000:10:1:100::11  
set vci-match enable  
set vci-string "PC1"  
next  
end  
next 
```

# VCI matching in DHCPv6 options

There are three cases: 

1. If VCI matching is disabled in the option, then all options are sent back to the client. This is the default. 

2. If VCI matching is enabled and the VCI value matches the DHCP client, then all options are sent back to the client. 

3. If VCI matching is enabled and the VCI value does not matches the DHCP client, then the unmatched options cannot be sent back to the client. 

# To enable VCI matching in an option:

```tcl
config system dhcp6 server  
edit 2  
set subnet 2000:10:1:100::/64  
set interface "port2"  
config options  
edit 1  
set code 16  
set type string  
set value "vendor class option"  
set vci-match enable  
set vci-string "PC1"  
next  
end  
config ip-range  
edit 1  
set start-ip 2000:10:1:100::11  
set end-ip 2000:10:1:100::11  
next  
end  
next 
```

# SLAAC with DHCPv6 stateless server

Using Stateless Address Auto Configuration (SLAAC) with a stateless DHCPv6 server provides a solution for obtaining other host configurations, such as DNS server addresses, while retaining the autoconfiguration aspect of SLAAC. This approach also provides failover protection in the event that the DHCPv6 server fails. In addition to obtaining host configurations through the stateless DHCPv6 server, interfaces can also obtain gateway information through Router Advertisements (RAs). This allows for a robust and flexible IPv6 network configuration. 

In this example, the Enterprise Core FortiGate is connected to the First Floor FortiGate. The Enterprise Core FortiGate has both SLAAC and stateless DHCPv6 server enabled. This allows the First Floor FortiGate to automatically obtain an IPv6 address using the Auto configure IPv6 address option and to acquire a DNS server address using the dhcp6-information-request option. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/e2706512b50d7497afb4cfa625ced0f546ec856fcf25fde002a420ba6efc6ec8.jpg)


# To enable IPv6 auto-configuration with DHCPv6 stateless server in the GUI:

1. Configure SLAAC on the Enterprise Core FortiGate: 

a. Go to Network $>$ Interfaces and edit port5. 

b. Configure the following settings: 

<table><tr><td>IPv6 addressing mode</td><td>Manual</td></tr><tr><td>IPv6 Address/Prefix</td><td>2001:db8:d0c:1::1/64</td></tr><tr><td>Stateless Address Auto-configuration (SLAAC)</td><td>Enable</td></tr><tr><td>IPv6 prefix list</td><td>Enable</td></tr><tr><td>IPv6 prefix</td><td>2001:db8:d0c:1::/64</td></tr></table>

c. Click OK. 

d. Input the following commands from the CLI: 

```txt
config system interface edit "port5" config ipv6 set ip6-other-flag enable end next   
end 
```

2. Configure DHCPv6 stateless server on the Enterprise Core FortiGate: 

a. Go to Network $>$ Interfaces and edit port5. 

b. Configure the following settings: 

<table><tr><td>DHCPv6 Server</td><td>Enable</td></tr><tr><td>DNS service</td><td>Same as System DNS</td></tr><tr><td>Stateful server</td><td>Disable</td></tr></table>

c. Click OK. 

3. Configure the First Floor FortiGate to automatically obtain an IPv6 address and DNS server address from the DHCPv6 server: 

a. Go to Network $>$ Interfaces and edit port5. 

b. Enable Auto configure IPv6 address. The First Floor FortiGate uses the prefix obtained from the Enterprise Core FortiGate interface to automatically generate an IPv6 address. 

c. Input the following commands from the CLI: 

```txt
config system interface  
edit "port5"  
config ipv6  
set dhcp6-information-request enable  
end  
next  
end 
```

d. Click OK. 

4. Verify that the First Floor FortiGate automatically generated an IPv6 address and obtained the DNS server address from the DHCPv6 server: 

a. Go to Network $>$ Interfaces and edit port5. The IPv6 Address/Prefix field is populated with an IPv6 address 

b. Use the below CLI command to verify the DNS server address: 

#dia test application dnsproxy 3   
worker idx:0   
VDOM: root, index $= 0$ , is primary, vdom dns is enabled, pip-0.0.0.0 dns_log $\coloneqq 1$ dns64 is disabled   
DNS servers:   
2001:db8:d0c:1::1:53 vrf $= 0$ tz $= 0$ encrypt $\equiv$ none req $\equiv$ 1 to $\equiv$ 1 res $\equiv$ 0 rt $\equiv$ 0 ready $\equiv$ 1 timer $\equiv$ 0 probe $\equiv$ 0   
failure $\equiv$ 1 last Failed $\equiv$ 46738   
… 

# To enable IPv6 auto-configuration with DHCPv6 stateless server in the CLI:

1. Configure SLAAC on the Enterprise Core FortiGate: 

```txt
config system interface  
edit "port5"  
config ipv6  
set ip6-address 2001:db8:d0c:1::1/64  
set ip6-send-adv enable  
set ip6-other-flag enable  
config ip6-prefix-list  
edit 2001:db8:d0c:1::/64  
next  
end  
next 
```

2. Configure DHCPv6 stateless server on the Enterprise Core FortiGate: 

```txt
config system dhcp6 server  
edit 1  
set dns-service default  
set interface "port5"  
next  
end 
```

3. Configure the First Floor FortiGate to obtain an IPv6 address automatically: 

```txt
config system interface  
edit "port5"  
config ipv6  
set autoconf enable  
set dhcp6-information-request enable  
end  
next  
end 
```

4. Verify that the First Floor FortiGate automatically generated an IPv6 address and obtained the DNS server address from the DHCPv6 server: 

```ini
# diagnose ipv6 address list | grep port5
dev=4 devname=port5 flag= scope=0 prefix=64 addr=2001:db8:d0c:1:20c:29ff:fe4d:f83d
preferred=604681 valid=2591881 cstamp=1675487 tstamp=1772919
# dia test application dnsproxy 3
worker idx: 0
VDOM: root, index=0, is primary, vdom dns is enabled, pip-0.0.0.0 dns_log=1
dns64 is disabled
DNS servers:
2001:db8:d0c:1::1:53 vrf=0 tz=0 encrypt=none req=1 to=1 res=0 rt=0 ready=1 timer=0 probe=0
failure=1 last_FAILED=46738
... 
```

# IPv6 prefix delegation

IPv6 prefix delegation allows the dynamic assignment of an address prefix and DNS server address to an upstream interface. An upstream interface is typically the interface that is connected to an Internet Service Provider (ISP). This process also automates the assignment of prefixes to downstream interfaces. A downstream interface is any interface that is not an upstream interface and uses delegated addressing mode. Downstream interfaces can be configured to request specific IPv6 subnets from the upstream interface. Once a downstream interface receives the IPv6 address, other devices connected to the downstream interface can obtain an IPv6 address by using DHCPv6 or by configuring their own IP address using auto-configuration. 

In this example, the Enterprise Core FortiGate is connected to a DHCPv6 server provided by the ISP through an upstream interface (port1). The Enterprise Core FortiGate is configured with a delegate interface (port5) to receive the IPv6 prefix and DNS server address from the upstream interface. 

A downstream interface (port5) connects the First Floor FortiGate to the Enterprise Core FortiGate. The First Floor FortiGate interface (port5) is configured to receive the IPv6 address and DNS server address from the Enterprise Core FortiGate using DHCP addressing mode or auto-configuration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/527d6926aad22d37f3fd5adc6e1e19d0727854467588e1624ef0c414e5394df4.jpg)


Using the GUI or CLI to configure a downstream FortiGate to obtain the IPv6 and DNS server address from delegated interface using DHCP mode requires the following steps: 

1. Configure the following items on the Enterprise Core FortiGate: 

l Upstream interface 

l Downstream interface 

l DHCPv6 server on the downstream interface. 

2. Configure First Floor FortiGate to receive IPv6 prefix and DNS from the delegated interface. 

Instead of configuring a DHCPv6 server on the downstream interface of the Enterprise Core FortiGate, you can configure SLAAC. See IPv6 prefix delegation with SLAAC on page 825. 

# GUI configuration

# To configure the Enterprise Core FortiGate:

1. Configure the upstream interface on Enterprise Core FortiGate: 

a. Go to Network $>$ Interfaces and edit port1. 

b. Enable DHCPv6 prefix delegation. 

c. Select the $^ +$ in the IAPD prefix hint to open the ID and prefix field. 

d. Enter 1 for ID and ::/48 for prefix field. You can add two or more entries. Select the x icon in the field to remove an entry. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/fe7c7cf3c50bb6362945427b5070fc9af18d785e5a02ed19424993d14ecf54c6.jpg)


e. Click OK. 

2. Verify that the upstream interface obtained the prefix delegation, see Verify upstream interface obtained prefix delegation and DNS server address. 

3. Configure the downstream interface on Enterprise Core FortiGate: 

a. Go to Network $>$ Interfaces and edit port5. 

b. Set IPv6 addressing mode to Delegated. 

c. Enter 1 for Identity association identifier field. 

d. Set IPv6 upstream interface to port1. 

e. Click OK. 

4. Verify that the downstream interface obtained an IPv6 address/prefix: 

a. Go to Network $>$ Interfaces and edit port5. The IPv6 Address/Prefix field is prepopulated. 

5. Configure the DHCPv6 server on the downstream interface: 

a. Go to Network $>$ Interfaces and edit port5 

b. Enable DHCPv6 Server. 

c. Set DNS service to Delegated. 

d. From the Upstream interface dropdown list, select port1. 

e. Input the following commands from the CLI: 

```txt
config system dhcp6 server  
edit 1  
set delegated-prefix-iaid 1  
next  
end 
```

f. Enable Stateful server. 

g. Set IP mode to Delegated. 

h. Click OK. 

# To configure the First Floor FortiGate:

1. Configure the First Floor FortiGate interface using DHCP mode: 

a. Go to Network $>$ Interfaces and edit the port5. 

b. Set IPv6 addressing mode to DHCP. This allows the First Floor FortiGate to obtain the IPv6 prefix and DNS from the delegated interface. 

c. Click OK. 

2. Verify that the First Floor FortiGate obtained an IPv6 address and the DNS server address from the delegated interface: 

a. Go to Network $>$ Interfaces and edit port5. The Obtained IP/Netmask and Acquired DNS fields are prepopulated with an IPv6 address. 

# CLI configuration

Using the CLI to configure a downstream FortiGate to obtain the IPv6 and DNS server address from delegated interface using DHCP mode requires the following steps: 

# To configure the Enterprise Core FortiGate:

1. Configure the upstream interface on the Enterprise Core FortiGate: 

```txt
config system interface  
edit "port1"  
config ipv6  
set dhcp6-prefix-delegation enable  
config dhcp6-iapd-list  
edit 1  
set prefix-hint ::/48  
next  
end  
end  
next 
```

2. Verify that the upstream interface obtained a prefix delegation and DNS server address: 

```txt
config system interface
edit port1
config ipv6
Enterprise Core FortiGate # get
ip6-mode : static
...
dhcp6-prefix-delegation: enable
delegated-prefix iaid 1 : 2001:db8:d0c::/48
preferred-life-time : 4294967295
valid-life-time : 4294967295
delegated-DNS1 : 2001:db8::35
delegated-DNS2 : ...
...
dhcp6-iapd-list: 
```

$= = [1]$ iaid: 1 prefix-hint: ::/48 prefix-hint-plt: 604800 prefix-vlt: 2592001 

3. Configure the downstream interface on the Enterprise Core FortiGate: 

```txt
config system interface  
edit "port5"  
config ipv6  
set ip6-mode delegated  
set ip6-delegated-prefix-iaid 1  
set ip6-upstream-interface "port1"  
end  
next  
end 
```

4. Verify that the downstream interface obtained an IPv6 address/prefix: 

```txt
config system interface  
edit "port5"  
config ipv6  
Enterprise Core FortiGate # get  
ip6-mode : delegated  
nd-mode : basic  
ip6-address : 2001:db8:d0c::/48  
...  
ip6-delegated-prefix-iaid: 1  
ip6-upstream-interface: port1  
ip6-subnet : ::/0 
```

5. Configure the DHCPv6 server on the downstream interface: 

```txt
config system dhcp6 server  
edit 1  
set dns-service delegated  
set interface "port5"  
set upstream-interface "port1"  
set delegated-prefix-iaid 1  
set ip-mode delegated  
next  
end 
```

# To configure the First Floor FortiGate:

1. Configure the First Floor FortiGate interface to use DHCP mode: 

```txt
config system interface edit "port5" config ipv6 set ip6-mode dhcp end 
```

```txt
next end 
```

2. Verify that the First Floor FortiGate obtained an IPv6 address and DNS server address from the delegated interface: 

```ini
# diagnose ipv6 address list | grep port5
dev=7 devname=port5 flag=P scope=0 prefix=128 addr=2001:db8:d0c::1 preferred=4294967295
valid=4294967295 cstamp=43208325 tstamp=43208325
# dia test application dnsproxy 3
worker idx: 0
VDOM: root, index=0, is primary, vdom dns is enabled, pip-0.0.0.0 dns_log=1
dns64 is disabled
DNS servers:
2001:db8::35:53 vrf=0 tz=0 encrypt=none req=3 to=2 res=0 rt=1046 ready=1 timer=0 probe=0
failure=2 last_FAILED=65131 
```

# IPv6 prefix delegation with SLAAC

A downstream FortiGate can be configured to obtain the IPv6 address and DNS server address from a delegated interface using SLAAC instead of DHCPv6. Following is a summary of the configuration steps: 

1. Configure the following items on the Enterprise Core FortiGate: 

l Upstream interface 

l Downstream interface 

l SLAAC on the downstream interface 

2. Configure the First Floor FortiGate to receive an IPv6 prefix and DNS server address from the delegated interface. 

# To configure the Enterprise Core FortiGate:

1. Configure the upstream interface on Enterprise Core FortiGate: 

a. Go to Network $>$ Interfaces and edit port1. 

b. Enable DHCPv6 prefix delegation. 

c. Select the $^ +$ in the IAPD prefix hint to open the ID and prefix field. 

d. Enter 1 for ID and ::/48 for prefix field. You can add two or more entries. Select the x icon in the field to remove an entry. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/04d39f0364dc76b38b09777414873f90fa86dd389f00e5b29a45a5603eaf6510.jpg)


e. Click OK. 

2. Verify that the upstream interface obtained the prefix delegation, see Verify upstream interface obtained prefix delegation and DNS server address. 

3. Configure the downstream interface on Enterprise Core FortiGate: 

a. Go to Network $>$ Interfaces and edit port5. 

b. Set IPv6 addressing mode to Delegated. 

c. Enter 1 for Identity association identifier field. 

d. Set IPv6 upstream interface to port1. 

e. Click OK. 

4. Verify that the downstream interface obtained an IPv6 address/prefix: 

a. Go to Network $>$ Interfaces and edit port5. The IPv6 Address/Prefix field is prepopulated. 

5. Configure SLAAC on the downstream interface: 

```txt
config system interface  
edit "port5"  
config ipv6  
set ip6-mode delegated  
set ip6-send-adv enable  
set ip6-delegated-prefix-iaid 1  
set ip6-upstream-interface "port1"  
config ip6-delegated-prefix-list  
edit 1  
set upstream-interface "port1"  
set delegated-prefix-iaid 1  
set subnet 0:0:0:1::/64  
set rdnss-service delegated  
next  
end  
end  
next 
```

# To configure the First Floor FortiGate:

1. Configure the First Floor FortiGate interface using auto-configure: 

```txt
config system interface edit "port5" config ipv6 set autoconf enable end next   
end 
```

2. Verify that the First Floor FortiGate automatically generated an IPv6 address and obtained the DNS server address from the delegated interface: 

```txt
# diagnose ipv6 address list | grep port5
dev=4 devname=port5 flag= scope=0 prefix=64 addr=2000:db8:d0c:1:20c:29ff:fe4d:f847
preferred=4294967295 valid=4294967295 cstamp=17203697 tstamp=17225377 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/ad6e601c6b633cbfc104c9e8bd8214f97f398ddcf3a08fd0a96a702b7d3084e6.jpg)


FortiGate can send DNS server addresses using Router Advertisement (RA), which allows any device that is capable of receiving DNS server addresses by using RA to obtain DNS server addresses. 

Additionally, FortiGate can receive DNS server addresses through the use of SLAAC with a DHCPv6 stateless server, even though it is currently unable to receive DNS server addresses using RA due to RFC 4862 implementation. See SLAAC with DHCPv6 stateless server on page 818 for more information. 

# NAT66, NAT46, NAT64, and DNS64

NAT66, NAT46, NAT64, and DNS64 each offer their own distinct strategies and solutions to tackle the obstacles encountered during the transition from IPv4 to IPv6. This section provides a concise overview of these methods. 

<table><tr><td>Method</td><td>Overview</td></tr><tr><td>NAT66</td><td>·NAT66 is used for translating an IPv6 source or destination address to a different IPv6 source or destination address.
·Not a common method, since most IPv6 networks do not require NAT66.</td></tr><tr><td>NAT46</td><td>·NAT46 is used to translate IPv4 addresses to IPv6 addresses.
·Enable a client on an IPv4 network to communicate transparently with a server on an IPv6 network.</td></tr><tr><td>NAT64 and DNS64</td><td>·NAT64 is used to translate IPv6 addresses to IPv4 addresses.
·Enable a client on an IPv6 network to communicate transparently with a server on an IPv4 network.
·Typically used when networks are being transitioned from IPv4 to IPv6.
·NAT64 is typically employed in tandem with DNS64. DNS64 is responsible for synthesizing AAAA records from A records.</td></tr></table>

Note that these are broad use cases and the specific use of each type of NAT can vary depending on the network configuration and requirement. 

# NAT66 policy

NAT66 is used for translating an IPv6 source or destination address to a different IPv6 source or destination address. NAT66 is not as common or as important as IPv4 NAT, as many IPv6 addresses do not need NAT66 as much as IPv4 NAT. However, NAT66 can be useful for a number of reasons. For example, you may have changed the IP addresses of some devices on your network but want traffic to still appear to be coming from their old addresses. You can use NAT66 to translate the source addresses of packets from the devices to their old source addresses. 

In FortiOS, NAT66 options can be added to an IPv6 security policy. Configuring NAT66 is very similar to configuring NAT in an IPv4 security policy. 

# To configure NAT66:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Configure the required policy parameters. 

4. Enable NAT and select Use Outgoing Interface Address. For packets that match this policy, its source IP address is translated to the IP address of the outgoing interface. 

5. Click OK. 

Nat66 can also translate one IPv6 source address to another address that is not the same as the address of the existing interface. You can do this using IP pools. 

# To configure the IPv6 pool:

1. Go to Policy & Objects $>$ IP Pools and navigate to the IPv6 IP Pool tab. 

2. Click Create new. 

3. Enter the following: 

<table><tr><td>Name</td><td>test-ippool6-1</td></tr><tr><td>External IP Range</td><td>2000:172:16:101::1-2000:172:16:101::1</td></tr></table>

4. Click OK. 

# To use the IPv6 pool in the firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New or edit an existing policy. 

3. Configure the required policy parameters. 

4. Enable NAT and select Use Dynamic IP Pool. 

5. Click OK. 

# NAT66 destination address translation

NAT66 can also be used to translate destination addresses. This is done in an IPv6 policy by using IPv6 virtual IPs. For example, the destination address 2001:db8::dd can be mapped to 2001:db8::ee. 

# To configure the IPv6 VIP:

1. Go to Policy & Objects $>$ Virtual IPs and navigate to the Virtual IP tab. 

2. Click Create new. 

3. Enter the following: 

<table><tr><td>VIP type</td><td>IPv6</td></tr><tr><td>Name</td><td>example-vip6</td></tr><tr><td>External IP address/range</td><td>2001:db8::dd</td></tr><tr><td>Map to IPv6 address/range</td><td>2001:db8::ee</td></tr></table>

4. Click OK. 

# To use the IPv6 VIP in the firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New or edit an existing policy. 

3. Configure the required policy parameters. 

4. In the Destination field, select example-vip6 from the dropdown menu. 

5. Click OK. 

# NAT46 policy

NAT46 refers to the mechanism that allows IPv4 addressed hosts to communicate with IPv6 hosts. Without such a mechanism, IPv4 environments cannot connect to IPv6 networks. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/df807a39a54caffa2929cb4edf626580f261d48eec49b5cee2e142d8bb0c331b.jpg)


In this example, an IPv4 client tries to connect to an IPv6 server. A VIP is configured on FortiGate to map the server IPv6 IP address 2000:172:16:200:55 to an IPv4 address 10.1.100.55. On the other side, an IPv6 IP pool is configured and the source address of packets from client are changed to the defined IPv6 address. In this setup, the client PC can access the server by using IP address 10.1.100.55. 

# Sample configuration

# To configure NAT46 in the GUI:

1. Enable IPv6: 

a. Go to System $>$ Feature Visibility. 

b. In the Core Features section, enable IPv6. 

c. Click Apply. 

2. Configure the VIP: 

a. Go to Policy & Objects $>$ Virtual IPs and navigate to the Virtual IP tab. 

b. Click Create new. 

c. Enter the following: 

<table><tr><td>Name</td><td>vip46_server</td></tr><tr><td>Interface</td><td>port2</td></tr><tr><td>Type</td><td>Static NAT</td></tr><tr><td>External IP address/range</td><td>10.1.100.55</td></tr><tr><td>Map to IPv6 address/range</td><td>2000:172:16:200::55</td></tr></table>

d. Click OK. 

3. Configure the IPv6 IP pool: 

a. Go to Policy & Objects $>$ IP Pools and navigate to the IPv6 IP Pool tab. 

b. Click Create new. 

c. Enter the following: 

<table><tr><td>Name</td><td>client_external</td></tr><tr><td>External IP address/range</td><td>2000:172:16:201::-2000:172:16:201::7</td></tr><tr><td>NAT46</td><td>Enable</td></tr></table>

d. Click OK. 

4. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Enter the following: 

<table><tr><td>Name</td><td>policy46-1</td></tr><tr><td>Incoming Interface</td><td>port10</td></tr><tr><td>Outgoing Interface</td><td>port9</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>vip46_server</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>NAT46</td></tr><tr><td>IP Pool Configuration</td><td>client_external</td></tr></table>

c. Configure the other settings as needed. 

d. Click OK. 

# To configure NAT46 in the CLI:

1. Enable IPv6: 

```txt
config system global set gui-ipv6 enable end 
```

2. Configure the VIP: 

```txt
config firewallvip edit"vip46_server" setextip10.1.100.55 setnat44 disable setnat46 enable 
```

```txt
setextintf"port2" set ipv6-mappedip 2000:172:16:200::55 next   
end 
```

3. Configure the IPv6 IP pool: 

```ruby
config firewall1 ippool6 edit"client_external" set startup 2000:172:16:201:: set endip 2000:172:16:201::7 set nat46 enable next   
end 
```

4. Configure the firewall policy: 

```batch
config firewall policy edit 2 set name "policy46-1" set srcintf "port10" set dstintf "port9" set action accept set nat46 enable set srcaddr "all" set dstaddr "vip46_server" set srcaddr6 "all" set dstaddr6 "all" set schedule "always" set service "ALL" set logtraffic all set auto-asic-offload disable set ippool enable setPOOLname6 "client_external" next end 
```

# Sample troubleshooting

# To trace the flow and troubleshoot:

```python
# diagnose debug flow filter saddr 10.1.100.11
# diagnose debug flow show function-name enable
show function name
# diagnose debug flow show iprobe enable
show trace messages about iprobe
# diagnose debug flow trace start 5
id=20085 trace_id=1 func=print_pkt_detail line=5401 msg="vd-root:0 received a packetProto=1, 10.1.100.11:27592->10.1.100.55:2048) from port10. type=8, code=0, id=27592, seq=1." 
```

```txt
id=20085 trace_id=1 func=init_ip_session_common line=5561 msg="allocate a new session-000003b9"  
id=20085 trace_id=1 func=iprope_dnat_check line=4948 msg="in-[port10], out-[""]  
id=20085 trace_id=1 func=iprope_dnat_tree_check line=822 msg="len=1"  
id=20085 trace_id=1 func\_iprope_check_one_dnat_policy line=4822 msg="checking gnum-100000 policy-1"  
id=20085 trace_id=1 func=get_vip46_addr line=998 msg="find DNAT46: IP-2000:172:16:200::55, port-27592"  
id=20085 trace_id=1 func\_iprope_check_one_dnat_policy line=4904 msg="matched policy-1, act=accept, vip=1, flag=100, sflag=2000000"  
id=20085 trace_id=1 func=iprope_dnat_check line=4961 msg="result: skb_flags-0200000, vid-1, ret-matched, act-accept, flag-00000100"  
id=20085 trace_id=1 func=fw_pre-route_handler line=183 msg="VIP-10.1.100.55:27592, outdev-unkown"  
id=20085 trace_id=1 func\_ip_session_run_tuple line=3220 msg="DNAT 10.1.100.55:8->10.1.100.55:27592"  
id=20085 trace_id=1 func=vf_ip-route_input_common line=2594 msg="find a route: flag=8000000 gw-10.1.100.55 via root"  
id=20085 trace_id=1 func=ip4_nat.af_input line=601 msg="nat64 ipv4 received a packet proto=1"  
id=20085 trace_id=1 func\_iprope_check line=2112 msg="gnum-100012, check-FFFFFFfa0024ebe"  
id=20085 trace_id=1 func\_iprope_check_one_policy line=1873 msg="checked gnum-100012 policy-1, ret-matched, act-accept"  
id=20085 trace_id=1 func\_iprope_user_identity_check line=1677 msg="ret-matched"  
id=20085 trace_id=1 func=get_new_addr46 line=1047 msg="find SNAT46: IP-2000:172:16:201::13(from IPPool), port-27592"  
id=20085 trace_id=1 func\_iprope_check_one_policy line=2083 msg="policy-1 is matched, act-accept"  
id=20085 trace_id=1 func\_iprope_check line=2131 msg="gnum-100012 check result: ret-matched, act-accept, flag-08050500, flag2-0020000"  
id=20085 trace_id=1 func=iprope_policy_group_check line=4358 msg="after check: ret-matched, act-accept, flag-08050500, flag2-0020000"  
id=20085 trace_id=1 func=resolve_ip6 tuple line=4389 msg="allocate a new session-0000081" 
```

# NAT64 policy and DNS64 (DNS proxy)

NAT64 policy translates IPv6 addresses to IPv4 addresses so that a client on an IPv6 network can communicate transparently with a server on an IPv4 network. 

NAT64 policy is usually implemented in combination with the DNS proxy called DNS64. DNS64 synthesizes AAAA records from A records and is used to synthesize IPv6 addresses for hosts that only have IPv4 addresses. DNS proxy and DNS64 are interchangeable terms. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/2c393f1f17e2aaaebf3456517a3f18c875c7a846c11cdd52eb4842797494a91d.jpg)


In this example, a host on the internal IPv6 network communicates with ControlPC.qa.fortinet.com that only has IPv4 address on the Internet. Central NAT is disabled. 

1. The host on the internal network does a DNS lookup for ControlPC.qa.fortinet.com by sending a DNS query for an AAAA record for ControlPC.qa.fortinet.com. 

2. The DNS query is intercepted by the FortiGate DNS proxy. The DNS proxy performs an A-record query for ControlPC.qa.fortinet.com and gets back an RRSet containing a single A record with the IPv4 address 172.16.200.55. 

3. The DNS proxy then synthesizes an AAAA record. The IPv6 address in the AAAA record begins with the configured NAT64 prefix in the upper 96 bits and the received IPv4 address in the lower 32 bits. By default, the resulting IPv6 address is 64:ff9b::172.16.200.55. 

4. The host on the internal network receives the synthetic AAAA record and sends a packet to the destination address 64:ff9b::172.16.200.55. 

5. The packet is routed to the FortiGate internal interface (port10) where it is accepted by the NAT64 security policy. 

6. The FortiGate translates the destination address of the packets from IPv6 address 64:ff9b::172.16.200.55 to IPv4 address 172.16.200.55 and translates the source address of the packets to 172.16.200.200 (or another address in the IP pool range) and forwards the packets out the port9 interface to the Internet. 

# Sample configuration

# To configure a NAT64 policy with DNS64 in the GUI:

1. Enable IPv6 and DNS database: 

a. Go to System $>$ Feature Visibility. 

b. In the Core Features section, enable IPv6. 

c. In the Additional Features section, enable DNS Database. 

d. Click Apply. 

2. Enable DNS proxy on the IPv6 interface: 

a. Go to Network $>$ DNS Servers. 

b. In the DNS Service on Interface table, click Create New. 

c. For Interface, select port10. 

d. For Mode, select Forward to System DNS. 

e. Click OK. 

3. Configure the IPv6 DHCP server: 

a. Go to Network $>$ Interfaces and edit port10. 

b. Enable DHCPv6 Server and enter the following: 

<table><tr><td>IPv6 subnet</td><td>2001:db8:1::/64</td></tr><tr><td>DNS service</td><td>Specify</td></tr><tr><td>DNS server 1</td><td>2001:db8:1::10</td></tr></table>

c. Click OK. 

4. Configure the IPv6 VIP for the destination IPv6 addresses: 

These are all of the IPv6 addresses that the FortiGate DNS proxy synthesizes when an IPv6 device performs a DNS query that resolves to an IPv4 Address. In this example, the synthesized IPv6 address in the AAAA record begins with the configured NAT64 prefix in the upper 96 bits, so the VIP is for all the IPv6 addresses that begin with 64:ff9b. 

a. Go to Policy & Objects $>$ Virtual IPs and navigate to the IPv6 Virtual IP tab. 

b. Click Create new. 

c. Enter the following: 

<table><tr><td>Name</td><td>vip6</td></tr><tr><td>Eternal IP address/range</td><td>64:ff9b::-64:ff9b::ffff:ffff</td></tr><tr><td>Map to IPv4 address/range</td><td>Use Embedded</td></tr></table>

d. Click OK. 

5. Configure the IPv6 firewall address for the internal network: 

a. Click Create New $>$ Address. 

b. Enter the following: 

<table><tr><td>Category</td><td>IPv6 Address</td></tr><tr><td>Name</td><td>internal-net6</td></tr><tr><td>Type</td><td>IPv6 Subnet</td></tr><tr><td>IP/Netmask</td><td>2001:db8:1::/48</td></tr></table>

c. Click OK. 

6. Configure the IP pool containing the IPv4 address that is used as the source address of the packets exiting port9: 

a. Go to Policy & Objects $>$ IP Pools and navigate to the IP Pool tab. 

b. Click Create new. 

c. Enter the following: 

<table><tr><td>Name</td><td>exit-pool4</td></tr><tr><td>Type</td><td>Overload</td></tr><tr><td>External IP address/range</td><td>172.16.200.200-172.16.200.207</td></tr><tr><td>NAT64</td><td>Enable</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/42e02ba04d79ce0cf3c105793deebaa34b53af2aaeca2d14980c4f4969bb1490.jpg)


External IP address/range must start and end on the boundaries of a valid subnet. For example, 172.16.200.0-172.16.200.7 and 172.16.200.16- 172.16.200.31 are a valid subnets (/29 and /28 respectively). 

d. Click OK. 

7. Configure the NAT64 policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Enter the following: 

<table><tr><td>Name</td><td>policy64-1</td></tr><tr><td>Incoming Interface</td><td>port10</td></tr><tr><td>Outgoing Interface</td><td>port9</td></tr><tr><td>Source</td><td>internal-net6</td></tr><tr><td>Destination</td><td>vip6</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>NAT64</td></tr><tr><td>IP Pool Configuration</td><td>exit-pool4</td></tr></table>

c. Click OK. 

# To configure a NAT64 policy with DNS64 in the CLI:

1. Enable IPv6 and DNS database: 

```txt
config system global set gui-ipv6 enable end 
```

```txt
config system settings set gui-dns-database enable end 
```

2. Enable DNS proxy on the IPv6 interface: 

```txt
config system dns-server edit "port10" set mode forward-only next end 
```

3. Configure the IPv6 DHCP server: 

```tcl
config system dhcp6 server  
edit 1  
set subnet 2001:db8:1::/64  
set interface "port10"  
set dns-server1 2001:db8:1::10  
next  
end 
```

4. Configure the IPv6 VIP for the destination IPv6 addresses: 

```txt
config firewallvip6 edit"vip6" setextip64:ff9b::-64:ff9b::ffff:ffff setembedded-ipv4-address enable next end 
```

5. Configure the IPv6 firewall address for the internal network: 

```ruby
config firewall1address6 edit"internal-net6" setip62001:db8:1::/48 next   
end 
```

6. Configure the IP pool containing the IPv4 address that is used as the source address of the packets exiting port9: 

```txt
config firewall1ppool edit"exit-pool4" set startup 172.16.200.200 set endip 172.16.200.207 set nat64 enable next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/770b84eef37cf0f53fd1d338164ac2026db0ff01e473325e7f7553aa812b822e.jpg)


External IP address/range must start and end on the boundaries of a valid subnet. For example, 172.16.200.0-172.16.200.7 and 172.16.200.16-172.16.200.31 are a valid subnets (/29 and /28 respectively). 

7. Configure the NAT64 policy: 

```txt
config firewall policy  
edit 1  
set name "policy64-1"  
set srcintf "port10"  
set dstintf "port9"  
set action accept  
set nat64 enable  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 internal-net6  
set dstaddr6vip6  
set schedule "always"  
set service "ALL"  
set ippool enable  
set poolname "exit-pool4"  
next  
end 
```

# To enable DNS64 and related settings using the CLI:

Enabling DNS64 means that all IPv6 traffic received by the current VDOM can be subject to NAT64 if the source and destination address matches an NAT64 security policy. 

By default, the setting always-synthesize-aaaa-record is enabled. If you disable this setting, the DNS proxy (DNS64) will attempt to find an AAAA records for queries to domain names and therefore resolve the host names to IPv6 addresses. If the DNS proxy cannot find an AAAA record, it synthesizes one by adding the NAT64 prefix to the A record. 

```txt
config system dns64 set status {enable | disable} set dns64-prefix <ipv6-prefix> set always-synthesize-aaaa-record {enable | disable} end 
```

By default, the dns64-prefix is 64:ff9b::/96. 

# Port block allocation with NAT64

Port block allocation (PBA) support for NAT64 is supported on FortiGates with a hyperscale firewall license. This feature has been added to mainstream FortiOS to make it available to non-hyperscale customers, including customers running a VM version of FortiOS. Hyperscale firewall logging is designed for optimal performance and does not have the same detailed logging features as are available for non-hyperscale traffic. 

```txt
config firewall1ippool edit <name> set type port-block-allocation set nat64 enable next   
end 
```

# Example

In this example, a NAT64 virtual IPv6 address and PBA IP pool are configured on FGT-B. IPv6 traffic from the client PC is able to access the IPv4 server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/682f47551fdc8c6604ca00b1f0f220c1e87d2527bf0169da36da42fc45ffe9b7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/5291bc2709725545ca7e7a5b0fc4ca22faf4e05e34659026d1888650504bd0af.jpg)


The IPv6 addresses used in this example are for demonstrative purposes only and should not be used in your environment. 

The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information. 

# To configure PBA for NAT64 on FGT-B:

1. Configure the IP pools and enable NAT 64: 

```txt
(vdom1) config firewall1 ippool  
edit "ippool4-1072390-1"  
set type port-block-allocation  
set startup 172.16.164.164  
set endip 172.16.164.164  
set block-size 64  
set num-blocks-per-user 1 
```

```txt
set pba-timeout 60   
set nat64 enable   
next   
edit "ippool4-1072390-2"   
set type port-block-allocation   
set startup 172.16.164.165   
set endip 172.16.164.165   
set block-size 64   
set num-blocks-per-user 1   
set pba-timeout 60   
set nat64 enable   
next   
end 
```

2. Configure the virtual IP for IPv6: 

```txt
(vdom1) config firewall1vip6 edit"vip64-1072390" setextip64:ff9b::-64:ff9b::ffff:ffff set nat66 disable set nat64 enable set embedded-ipv4-address enable next end 
```

3. Configure the firewall policy: 

```tcl
(vdom1) config firewall policy  
edit 1072390  
set srcintf "port7"  
set dstintf "port1"  
set action accept  
set nat64 enable  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "vip64-1072390"  
set schedule "always"  
set service "ALL"  
set auto-asic-offload disable  
set ippool enable  
set poolname "ippool4-1072390-1" "ippool4-1072390-2"  
next  
end 
```

4. Send IPv6 packets from the client to access the IPv4 server. 

5. Verify the NAT64 sessions: 

```txt
(vdom1) # diagnose sys session6 stat  
misc info: session_count=128 setup_rate=0 exp_count=0 reflect_count=0 clash=0 memory_tension_drop=0 ephemeral=0/0 removeable=0 extreme_low_mem=0 npu_session_count=0 
```

nturbo_session_count $= 0$ delete $\coloneqq 0$ flush $= 3$ dev_down $= 0 / 0$ ses walkers $= 0$ 

There are 128 sessions allocated to the two PBA IP pools. 

6. Verify the PBA IP pools status: 

```txt
(vdom1) # diagnose firewall ippool list  
list ippool info: (vf=vdom1)  
ippool ippool4-1072390-1: id=1, block-sz=64, num-block=1, fixed-port=no, use=5  
nat ip-range=172.16.164.164-172.16.164 start-port=5117, num-pba-per-ip=944  
clients=2, inuse-NAT-IPs=1  
total-PBAs=944, inuse-PBAs=1, expiring-PBAs=1, free-PBAs=99.89%  
allocate-PBA-times=2, reuse-PBA-times=0  
ippool ippool4-1072390-2: id=2, block-sz=64, num-block=1, fixed-port=no, use=4  
nat ip-range=172.16.164.165-172.16.164.165 start-port=5117, num-pba-per-ip=944  
clients=1, inuse-NAT-IPs=1  
total-PBAs=944, inuse-PBAs=1, expiring-PBAs=0, free-PBAs=99.89%  
allocate-PBA-times=1, reuse-PBA-times=0 
```

Each IP pool uses one IPv4 address and one block (64 ports) for SNAT. 

7. Verify the PBAs in the IP pools in the current VDOM: 

```txt
(vdom1) # diagnose firewall ippool list pba  
user 2001:db8:d0c:1::1, 172.16.164.164, 5181-5244, idx=1, use=66  
user 2001:db8:d0c:1::1, 172.16.164.165, 5117-5180, idx=0, use=66 
```

This output includes the client IP, NAT IP, NAT port range, port block index, and a kernel reference counter. 

8. Verify the NAT IPs in use in the current VDOM: 

```txt
(vdom1) # diagnose firewall ippool list nat-ip  
NAT-IP 172.16.164.164, pba=1, use=3  
NAT-IP 172.16.164.165, pba=1, use=3 
```

This output includes the number of PBAs allocated for the NAT IP and the number of PBAs in use. 

9. Verify the number of PBAs assigned to the user IP and the number of PBAs being used: 

```txt
(vdom1) # diagnose firewall ippool list user  
User-IP 2001:db8:d0c:1::1, pba=1, use=3  
User-IP 2001:db8:d0c:1::1, pba=1, use=3 
```

# DHCPv6 relay

Similar to DHCPv4, DHCPv6 facilitates communication between networks by relaying queries and responses between a client and a DHCP server on separate networks. The FortiGate device serves as a DHCPv6 relay agent and forwards DHCPv6 messages between clients and servers. The relay agent receives DHCPv6 messages from clients and forwards them to the appropriate DHCPv6 server. In response, the server sends a message containing configuration information for the client, which the relay agent forwards to the client. This enables seamless information exchange between the two networks. 

Configure DHCPv6 relay in the CLI using the following syntax: 

```txt
config system interface  
edit <interface>  
    config ipv6  
        set dhcp6-relay-service {enable|disable}  
        set dhcp6-relay-type regular  
        set dhcp6-relay-ip <ip6-address>  
    end  
next  
end 
```

In this example, a client connects to a FortiGate device that is configured to function as a DHCPv6 relay. Port1 on the FortiGate device connects to a DHCPv6 server, and port5 is configured as a DHCPv6 relay. The DHCPv6 server has an IP address of 2000:db8:d0c::a. This configuration enables the FortiGate device to facilitate communication between the client and the DHCPv6 server on separate networks. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/4b2d8f90386fa0e996afdbb10df226242d5688d9ef6a244df6dad5527ffebb27.jpg)


# To configure DHCPv6 relay on the FortiGate:

```txt
config system interface  
edit port5  
config ipv6  
set dhcp6-relay-service enable  
set dhcp6-relay-type regular  
set dhcp6-relay-ip 2000:db8:d0c::a  
end  
next  
end 
```

# IPv6 tunneling

IPv6 tunneling involves tunneling IPv6 packets from an IPv6 network through an IPv4 network to another IPv6 network. This is different than NAT because once the packet reaches its final destination, the true originating address of the sender is still readable. The IPv6 packets are encapsulated within packets with IPv4 headers that carry their IPv6 payload through the IPv4 network. IPv6 tunneling is suitable in networks that have completely transitioned over to IPv6 but need an internet connection, which is still mostly IPv4 addresses. 

Both IPv6 tunneling devices, whether they are a host or a network device, must be dual stack compatible. The tunneling process is as follows: 

1. The tunnel entry node creates an encapsulating IPv4 header and transmits the encapsulated packet. 

2. The tunnel exit node receives the encapsulated packet. 

3. The IPv4 header is removed. 

4. The IPv6 header is updated and the IPv6 packet is processed. 

There are two types of tunnels in IPv6 tunneling, automatic and configured. Automatic tunnels are configured by using IPv4 address information embedded in an IPv6 address. The IPv6 address of the destination host includes information about which IPv4 address the packet should be tunneled to. Configured tunnels are manually configured, and they are used for IPv6 addresses that do not have any embedded IPv4 information. The IPv6 and IPv4 addresses of the tunnel endpoints must be specified. 

# Tunnel configurations

There are four tunneling configurations available depending on which segment of the path between the endpoints of the session the encapsulation takes place. 

<table><tr><td>Type</td><td>Description</td></tr><tr><td>Network device-to-network device</td><td>Dual stack capable devices connected by an IPv4 infrastructure can tunnel IPv6 packets between themselves. The tunnel spans one segment of the path taken by the IPv6 packets.</td></tr><tr><td>Host-to-network device</td><td>Dual stack capable hosts can tunnel IPv6 packets to an intermediary IPv6 or IPv4 network device that is reachable through an IPv4 infrastructure. The tunnel spans the first segment of the path taken by the IPv6 packets.</td></tr><tr><td>Host-to-host</td><td>Dual stack capable hosts that are interconnected by an IPv4 infrastructure can tunnel IPv6 packets between themselves. The tunnel spans the entire path taken by the IPv6 packets.</td></tr><tr><td>Network device-to-host</td><td>Dual stack capable network devices can tunnel IPv6 packets to their final destination IPv6 or IPv4 host. The tunnel spans only the last segment of the path taken by the IPv6 packets.</td></tr></table>

Regardless of whether the tunnel starts at a host or a network device, the node that does the encapsulation needs to maintain soft state information, such as the maximum transmission unit (MTU), about each tunnel in order to process the IPv6 packets. 

# 6in4 tunnel

The following tunnel configuration tunnels IPv6 traffic over an IPv4 network. An internal IPv6 interface can be configured under config system interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/ed0ff0adeae64965390883834ce2f135008c71813c48ec16ef4ee5c1e786a08f.jpg)


To configure an IPv6 tunnel over IPv4: 

```txt
config system sit-tunnel  
edit <name>  
    set source <src_IPv4_address>  
    set destination <dst_IPv4_address>  
    set interface <src-interface> 
```

```txt
setip6 <tunnelIPv6_address> next end 
```

# 4in6 tunnel

Conversely, the following tunnel configuration tunnels IPv4 traffic over an IPv6 network. 

# To configure an IPv4 tunnel over IPv6:

```txt
config system ipv6-tunnel  
edit <name>  
    set source <src_IPv6_address>  
    set destination <dst_IPv6_address>  
    set interface <src-interface>  
    next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/db71bc9c6772d86b5d1fa061469340a719e3e284e654d1240ef5d8e49c9a20a2.jpg)


The preceding configurations are not available in transparent mode. 

This section includes: 

l IPv6 IPsec VPN on page 842 

l IPv6 GRE tunnels on page 844 

l IPv6 tunnel inherits MTU based on physical interface on page 844 

l Configuring IPv4 over IPv6 DS-Lite service on page 847 

# IPv6 IPsec VPN

This topic describes how to configure the IPv6 IPsec VPN feature on your FortiGate device. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/8b41ca9586cefe1667684f21d4feb68c85aeb158a5c647a5e47ee272d913cc79.jpg)


You can configure IPv6 using the CLI. To configure IPv6 using GUI, ensure IPv6 is enabled by going to System $>$ Feature Visibility and enabling IPv6. 

# Overview

FortiOS supports route-based IPv6 IPsec, but not policy-based. This section describes different ways IPv6 IPsec can be used: 

IPv4 over IPv6 

The VPN gateways have IPv6 addresses. 

The protected networks have IPv4 addresses. The phase 2 configurations at either end use IPv4 selectors. See Site-to-site IPv4 over IPv6 VPN example on page 873 for sample configuration. 

<table><tr><td>IPv6 over IPv4</td><td>The VPN gateways have IPv4 addresses.
The protected networks use IPv6 addresses. The phase 2 configurations at either end use IPv6 selectors. See Site-to-site IPv6 over IPv4 VPN example on page 882 for sample configuration.</td></tr><tr><td>IPv6 over IPv6</td><td>Both the VPN gateways and the protected networks use IPv6 addresses.
The phase 2 configurations at either end use IPv6 selectors. See Site-to-site IPv6 over IPv6 VPN example on page 864 for sample configuration.</td></tr></table>

# Configuring IPv6 IPsec VPNs

Configuration of an IPv6 IPsec VPN follows the same sequence as for an IPv4 route-based VPN: 

<table><tr><td>Phase 1 and Phase 2 settings</td><td>The configuration is the same as for an IPv4 route-based VPN, except that ip-version is set to 6 and the remote-gw6 keyword is used to specify an IPv6 remote gateway address. See Phase 1 configuration on page 2584 and Phase 2 configuration on page 2609 for more information.</td></tr><tr><td>Security policies</td><td>To complete the VPN configuration, you need a security policy in each direction to permit traffic between the protected network&#x27;s port and the IPsec interface. You need IPv6 policies unless the VPN is IPv4 over IPv6. See VPN security policies on page 2632 for more information.</td></tr><tr><td>Routing</td><td>Appropriate routing is needed for both the IPsec packets and the encapsulated traffic within them:
• You need a route, which could be the default route, to the remote VPN gateway via the appropriate interface.
• You need a route to the remote protected network via the IPsec interface.
• You need a blackhole route to the remote protected network to ensure that IPsec traffic doesn&#x27;t match the default route when the IPsec tunnel is down.
Routing is dependent on the method:
• IPv4 over IPv6: The route to the remote VPN gateway is an IPv6 route. The route to the remote protected network is an IPv4 route.
• IPv6 over IPv4: The route to the remote VPN gateways is an IPv4 route. The route to the remote protected network is an IPv6 route.
• IPv6 over IPv6: Routes to both the remote VPN gateway and the remote protected network are IPv6 routes.</td></tr><tr><td></td><td>You can create a new IPv6 static route from Network &gt; Static Routes.</td></tr></table>

You can configure Phase 1 and Phase 2 settings from VPN $>$ IPsec Wizard. 

# To configure Phase 1 and phase 2 settings:

1. Go to VPN > IPsec Wizard. 

2. Enter a name and set Template type to Custom. 

3. Click Next. 

4. Under Network, set IP Version to IPv6 . 

5. Configure the rest of phase 1 and phase 2 settings as required and click OK. 

# IPv6 GRE tunnels

IPv6 addresses can be used at both ends of a GRE tunnel in the same way as with IPv4. See GRE over IPsec on page 2686 for more information. 

The configuration is similar to a tunnel for IPv4. However, when you configure the specific tunnel, you need to set the ip-version option to 6. This will enable IPv6-specific options for the tunnel. 

# To configure a GRE tunnel:

```txt
config system gre-tunnel  
edit <name of tunnel>  
set ip-version 6  
set remote-gw6 <IPv6 address of the remote gateway>  
set local-gw6 <IPv6 address of the local gateway>  
next  
end 
```

# IPv6 tunnel inherits MTU based on physical interface

The MTU of an IPv6 tunnel interface is calculated from the MTU of its parent interface minus headers. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/19c8c4baa5215536b95d442e49997f5752fe5d97fb30eca3067b0938b0e4d64b.jpg)


In this topology, FortiGate B and FortiGate D are connected over an IPv6 network. An IPv6 tunnel is formed, and IPv4 can be used over the IPv6 tunnel. The tunnel interface MTU is based on the physical interface MTU minus the IP and TCP headers (40 bytes). On FortiGate B's physical interface port5, the MTU is set to 1320. The IPv6 tunnel is based on port5, and its MTU value of 1280 is automatically calculated from the MTU value of its physical interface minus the header. The same is true for port3 on FortiGate D. 

# To verify the MTU for the IPv6 tunnel on FortiGate B:

1. Configure port5: 

```txt
config system interface edit "port5" 
```

```txt
set vdom "root"  
set type physical  
set snmp-index 7  
config ipv6  
    set ip6-address 2000:172:16:202::1/64  
    set ip6-allowaccess ping  
end  
set mtu-override enable  
set mtu 1320  
next  
end 
```

2. Configure the IPv6 tunnel: 

```tcl
config system ipv6-tunnel  
edit "B_2_D"  
set source 2000:172:16:202::1  
set destination 2000:172:16:202::2  
set interface "port5"  
next  
end 
```

3. Configure the tunnel interface: 

```tcl
config system interface  
edit "B_2_D"  
set vdom "root"  
set ip 172.16.210.1 255.255.255.255  
set allowaccess ping https http  
set type tunnel  
set remote-ip 172.16.210.2 255.255.255.255  
set snmp-index 33  
config ipv6  
set ip6-address 2000:172:16:210::1/64  
set ip6-allowaccess ping  
config ip6-extra-addr  
edit fe80::2222/10  
next  
end  
end  
set interface "port5"  
next 
```

4. Verify the interface lists: 

```txt
# diagnose netlink interface list port5  
if=port5 family=00 type=1 index=13 mtu=1320 link=0 master=0  
ref=68 state=start present fw_flags=0 flags=up broadcast run multicast  
Qdisc=mq hw_addr=***:***:***:***:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:****:***** 
```

```txt
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0  
te: txa=0 txc=0 txfi=0 txh=0 txw=0  
misc rxc=0 txc=0  
input_type=0 state=3 arp_entry=0 refcnt=68 
```

```ini
# diagnose netlink interface list B_2_D
if=B_2_D family=00 type=769 index=41 mtu=1280 link=0 master=0
ref=25 state=start present fw_flags=0 flags=up p2p run noarp multicast
Qdisc=noqueue local=0.0.0.0 remote=0.0.0.0
stat: rxp=407 txp=417 rxb=66348 txb=65864 rxe=0 txe=61 rxd=0 txd=0 mc=0 collision=60 @ time=1631647126
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=25 
```

# To verify the MTU for the IPv6 tunnel on FortiGate D:

1. Configure port3: 

```txt
config system interface  
edit "port3"  
set vdom "root"  
set type physical  
set snmp-index 5  
config ipv6  
set ip6-address 2000:172:16:202::2/64  
set ip6-allowaccess ping  
end  
set mtu-override enable  
set mtu 1320  
next  
end 
```

2. Configure the IPv6 tunnel: 

```tcl
config system ipv6-tunnel  
edit "D_2_B"  
set source 2000:172:16:202::2  
set destination 2000:172:16:202::1  
set interface "port3"  
next  
end 
```

3. Configure the tunnel interface: 

```txt
config system interface  
edit "D_2_B"  
set vdom "root"  
set ip 172.16.210.2 255.255.255.255  
set allowaccess ping https http  
set type tunnel 
```

```txt
set remote-ip 172.16.210.1 255.255.255.255  
set snmp-index 36  
config ipv6  
    set ip6-address 2000:172:16:210::2/64  
    set ip6-allowaccess ping  
    config ip6-extra-addr  
        edit fe80::4424/10  
        next  
    end  
    end  
    set interface "port3"  
    next  
end 
```

4. Verify the interface lists: 

```txt
diagnose netlink interface list port3 
```

```txt
diagnose netlink interface list D_2_B 
```

# Configuring IPv4 over IPv6 DS-Lite service

IPv4 over IPv6 DS-Lite service can be configured on a virtual network enabler (VNE) tunnel. In addition, VNE tunnel fixed IP mode supports username and password authentication. 

```txt
config system vne-tunnel  
set status enable  
set mode {map-e | fixed-ip | ds-lite}  
set ipv4-address <IPv4_address>  
set br <IPv6_address or FQDN>  
set http-username <string>  
set http-password <password>  
end 
```

```txt
mode{map-e|fixed-ip|ds- Set the VNE tunnel mode: .map-e: MAP-E fixed-ip: fixed IP .ds-lite: DS-Lite 
```

```txt
ipv4-address <IPv4_address> Enter the tunnel IPv4 address and netmask. This setting is optional. 
```

```txt
br <IPv6_address or FQDN> Enter the IPv6 or FQDN of the border relay. 
```

```txt
http-username <string> Enter the HTTP authentication user name. 
```

```txt
http-password <password> Enter the HTTP authentication password. 
```

DS-Lite allows applications using IPv4 to access the internet with IPv6. DS-Lite is supported by internet providers that do not have enough public IPv4 addresses for their customers, so DS-Lite is used for IPv6 internet connections. When a DS-Lite internet connections is used, the FortiGate encapsulates all data from IPv4 applications into IPv6 packets. The packets are then transmitted to the internet service provider using 

the IPv6 connection. Next, a dedicated server unpacks the IPv6 packets and forwards the IPv4 data to the actual destination on the internet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/7ebc84da28d9c95fa6f73aa17bb57f95ab687d47f06f68f38a8adae99459d3a4.jpg)


# DS-Lite example

In this example, DS-Lite VNE tunnel mode is used between the FortiGate and the BR. 

# To configure a DS-Lite tunnel between the FortiGate and the BR:

1. Configure the IPv6 interface: 

```txt
config system interface edit "wan1" set vdom "root" set mode dhcp set allowaccess ping fgfm set type physical set role wan set snmp-index 1 config ipv6 set ip6-allowaccess ping set dhcp6-information-request enable set autoconf enable set unique-autoconf-addr enable end next end 
```

2. Configure the VNE tunnel: 

```txt
config system vne-tunnel  
set status enable  
set interface "wan1"  
set ssl-certificate "Fortinet_Factory"  
set auto-asic-offload enable  
set ipv4-address 192.168.1.99 255.255.255.255  
set br "dgw.xxxxx.jp"  
set mode ds-lite  
end 
```

3. View the wan1 IPv6 configuration details: 

```txt
config system interface
edit "wan1"
config ipv6
get
ip6-mode : static
nd-mode : basic
ip6-address : 2001:f70:2880:xxxx:xxxx:fe39:ccd2/64
ip6-allowaccess : ping
icmp6-send-direct : enable
ra-send-mtu : enable
ip6-reachable-time : 0
ip6-retrans-time : 0
ip6-hop-limit : 0
 dhcp6-information-request: enable
cliconn6-status : 1
vrrp-virtual-mac6 : disable
vrip6_link_local : :
ip6-dns-server-override: enable
Acquired DNS1 : 2001:f70:2880:xxxx:xxxx:fe40:9082
Acquired DNS2 : :
ip6-extra ADDR:
ip6-send-adv : disable
autoconf : enable
prefix : 2001:f70:2880:xxxx::/64
preferred-life-time : 942735360
valid-life-time : 1077411840
unique-autoconf-addr: enable
interface-identifier: \
dhcp6-relay-service : disable
end
next
end 
```

4. Verify the IPv6 address list: 

```ini
# diagnose ipv6 address list
dev=5 devname=wan1 flag= scope=0 prefix=64 addr=2001:f70:2880:xxxx:xxxx:fe39:ccd2
preferred=11525 valid=13325 cstamp=6520 tstamp=6892
dev=5 devname=wan1 flag=P scope=253 prefix=64 addr=fe80::xxxx:xxxx:fe39:ccd2
preferred=4294967295 valid=4294967295 cstamp=6373 tstamp=6373
dev=18 devname=root flag=P scope=254 prefix=128 addr=:1 preferred=4294967295 valid=4294967295
cstamp=3531 tstamp=3531
dev=25 devname=vsys_ha flag=P scope=254 prefix=128 addr=:1 preferred=4294967295
valid=4294967295 cstamp=5604 tstamp=5604
dev=27 devname=vsys_fgfm flag=P scope=254 prefix=128 addr=:1 preferred=4294967295
valid=4294967295 cstamp=6377 tstamp=6377 
```

5. Test the tunnel connection by pinging the Google public DNS IPv6 address: 

```txt
execute ping6 2001:4860:4860::8888  
PING 2001:4860:4860::8888(2001:4860:4860::8888) 56 data bytes  
64 bytes from 2001:4860:4860::8888: icmp_seq=1 ttl=114 time=6.89 ms  
64 bytes from 2001:4860:4860::8888: icmp_seq=2 ttl=114 time=3.39 ms  
64 bytes from 2001:4860:4860::8888: icmp_seq=3 ttl=114 time=3.46 ms  
64 bytes from 2001:4860:4860::8888: icmp_seq=4 ttl=114 time=3.34 ms  
64 bytes from 2001:4860:4860::8888: icmp_seq=5 ttl=114 time=3.39 ms  
--- 2001:4860:4860::8888 ping statistics ---  
5 packets transmitted, 5 packets received, 0% packet loss, time 4079ms  
rtt min/avg/max/mdev = 3.340/4.097/6.895/1.400 ms 
```

# Fixed IP mode example

In this example, fixed IP VNE tunnel mode with HTTP authentication is used between the FortiGate and the BR. 

# To configure a fixed IP mode with HTTP authentication between the FortiGate and the BR:

1. Configure the IPv6 interface: 

```tcl
config system interface  
edit "wan1"  
set vdom "root"  
set mode dhcp  
set allowaccess ping fgfm  
set type physical  
set role wan  
set snmp-index 1  
config ipv6  
set ip6-allowaccess ping  
set dhcp6-information-request enable  
set autoconf enable  
end  
next 
```

2. Configure the VNE tunnel: 

config system vne-tunnel  
set status enable  
set interface "wan1"  
set ipv4-address 120.51.xxxx.xxx1 255.255.255.255  
set br "2001:f60:xxxx:xxxx::1"  
set update-uri "https://ddnssweb1.ddns.xxxxxxxxx.jp/cgi-bin/ddns_  
api.cgi?d=xxxxxx.v4v6.xxxxx.jp&p $\equiv$ \*\*\*\*\*\*\*\*\*a=[IP6]&u=xxxxxx.v4v6.xxxxx.jp"  
set mode fixed-ip  
set http-username "laptop-1"  
set http-password \*\*\*\*\*\*\*\* 

3. Verify the wan1 IPv6 configuration details: 

```txt
config system interface edit "wan1" config ipv6 get .... 
```

4. Verify the VNE daemon: 

```ini
# diagnose test application vned 1
-- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
```
vdom: root/0, is master, devname=wan1 link=0 tun=vne.root mode=fixed-ip ssl_cert=Fortinet_Factory
end user ipv6 perfix: 2001:f70:2880:xxxx::/64
interface ipv6 addr: 2001:f70:2880:xxxx:xxxx:fe39:ccd2
config ipv4 perfix: 120.51.xxx.xxx1/255.255.255.255
config br: 2001:f60:xxxx:xxxx::1
HTTP username: laptops-1
update url: https://ddnssweb1.ddns.xxxxx.xx.jp/cgi-bin/ddns_
api.cgi?d=xxxxxx.v4v6.xxxxx.jp&p=**********&a=[IP6]&u=xxxxxx.v4v6.xxxxx.xx
host: ddnssweb1.ddns.xxxxx.xxjp path:/cgi-bin/ddns_
api.cgi?d=xxxxxx.v4v6.xxxxx.jp&p=**********&a=[IP6]&u=xxxxxx.v4v6.xxxxx.xxjp port:443 ssl: 1
tunnel br: 2001:f60:xxxx:xxxx::1
tunnel ipv6 addr: 2001:f70:2880:xxxx:xxxx:fe39:ccd2
tunnel ipv4 addr: 120.51.xxx.xxx1/255.255.255.255
update result: <H1>DDNS API</H1><HR><H2>* Query parameter check:
OK</H2>FQDN=xxxxxx.v4v6.xxxxx.xxjp<BR>Password=**********<BR>IPv6=2001:f70:2880:xxxx:xxxx:f
e39:ccd2<BR>UID=xxxxxx.v4v6.xxxxx.xxjp<BR ADDRESS=2001:f70:2880:xxxx:xxxx:fe39:ccd2<H
2>* routerinfo check: OK</H2><H2>* records check: OK</H2><H2>* routerinfo update:
OK</H2><H2>* records update: OK</H2><H2>* DDNS API update: Success [2022-01-18 18:37:58
1642498678]</H2>
Fixed IP rule client: state=succeed retries=0 interval=0 expiry=0 reply_code=0
fqdn=2001:f60:xxxxx.xxx::1 num=1 cur=0 ttl=4294967295 expiry=0
2001:f60:xxxxx.xxx::1
Fixed IP DDNS client: state=succeed retries=0 interval=10 expiry=0 reply_code=200
fqdn=ddnssweb1.ddns.xxxxx.xxjp num=1 cur=0 ttl=6 expiry=0
2001:f61:0:2a::18 
```

5. Test the tunnel connection by pinging the Google public DNS IPv4 and IPv6 addresses: 

```txt
execute ping 8.8.8.8  
PING 8.8.8.8 (8.8.8.8): 56 data bytes  
64 bytes from 8.8.8.8: icmp_seq=0 ttl=119 time=3.7 ms  
64 bytes from 8.8.8.8: icmp_seq=1 ttl=119 time=3.6 ms  
64 bytes from 8.8.8.8: icmp_seq=2 ttl=119 time=3.6 ms  
64 bytes from 8.8.8.8: icmp_seq=3 ttl=119 time=3.6 ms  
64 bytes from 8.8.8.8: icmp_seq=4 ttl=119 time=3.5 ms  
--- 8.8.8.8 ping statistics --- 
```

5 packets transmitted, 5 packets received, $0\%$ packet loss round-trip min/avg/max = 3.5/3.6/3.7 ms 

execute ping6 2001:4860:4860::8888  
PING 2001:4860:4860::8888(2001:4860:4860::8888) 56 data bytes  
64 bytes from 2001:4860:4860::8888: icmp_seq=1 ttl=114 time=6.99 ms  
64 bytes from 2001:4860:4860::8888: icmp_seq=2 ttl=114 time=3.61 ms  
64 bytes from 2001:4860:4860::8888: icmp_seq=3 ttl=114 time=3.34 ms  
64 bytes from 2001:4860:4860::8888: icmp_seq=4 ttl=114 time=3.27 ms  
64 bytes from 2001:4860:4860::8888: icmp_seq=5 ttl=114 time=3.75 ms  
--- 2001:4860:4860::8888 ping statistics ---  
5 packets transmitted, 5 packets received, $0\%$ packet loss, time 4039ms  
rtt min/avg/max/mdev = 3.276/4.195/6.992/1.409 ms 

# IPv6 Simple Network Management Protocol

Simple Network Management Protocol (SNMP) in IPv6 is similar to IPv4, with the main difference being the address format. Despite this, SNMP's principles and functionalities, including network management, device monitoring, and performance information gathering, remain consistent across both versions. See SNMP on page 3786 for more information. 

# SNMP for monitoring interface status example

In this example, SNMP manager (2001:db8:d0c:2::1) is configured to receive notifications when a FortiGate port either goes down or is brought up. Additionally, the SNMP manager has the capability to query the current status of the FortiGate port. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/0a67e770c6ac7f68f2f01c0f8cb1d2e6cefb9eaf4f9d7f2133c1ebfb712bcad3.jpg)


Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. 

The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information. 

# To configure SNMP for monitoring interface status in the GUI:

1. Configure the Interface access: 

a. Go to Network $>$ Interfaces and edit port1. 

b. In the Administrative Access options, enable SNMP under IPv6. 

c. Click OK. 

2. Configure the SNMP agent: 

a. Go to System $>$ SNMP. 

b. Enable SNMP Agent. 

c. Configure the following fields: 

<table><tr><td>Description</td><td>Branch</td></tr><tr><td>Location</td><td>Burnaby</td></tr><tr><td>Contact Info</td><td>Jane Doe</td></tr></table>

d. Click Apply. 

3. Configure an SNMP v3 user: 

a. Go to System $>$ SNMP. 

b. In the SNMP v3 table, click Create New. 

c. Configure the following fields: 

<table><tr><td>User Name</td><td>Interface_Status</td></tr><tr><td>Security Level</td><td>Authentication</td></tr><tr><td>Authentication Algorithm</td><td>SHA1</td></tr><tr><td>Password</td><td>**********</td></tr><tr><td>IPv6 Hosts &gt; IP Address</td><td>2001:db8:d0c:2::1</td></tr></table>

d. Click OK. 

e. Click Apply. 

# To configure SNMP for monitoring interface status in the CLI:

1. Configure the Interface access: 

```txt
config system interface  
edit port1  
config ipv6  
append ip6-allowaccess snmp  
end  
next  
end 
```

2. Configure the SNMP agent: 

```txt
config system snmp sysinfo  
set status enable  
set description Branch  
set contact-info "Jane Doe"  
set location Burnaby  
end 
```

3. Configure an SNMP v3 user: 

```tcl
config system snmp user  
edit "Interface_Status"  
set notify-hosts6 2001:db8:d0c:2::1  
set security-level auth-no-priv  
set auth-proto sha  
set auth-pwd *** 
```

```txt
next end 
```

# Verification

# To verify the SNMP configuration:

1. Start the packet capture on interface port1 with the filter set to port 162. See Using the packet capture tool on page 942 for more information. 

2. Turn off one of the FortiGate interface statuses to down; in this case, port2. 

3. Save the packet capture. 

>Internet Protocol Version 6, Src:2001:db8:d0c:2::f,Dst:2001:db8:d0c:2::1  
>User Datagram Protocol,Src Port:162,Dst Port:162 $\nless$ Simple Network Management Protocol msgVersion:snmpv3(3) $\succ$ msgGlobalData $\succ$ msgAuthoritativeEngineID:80003044058000304404085b0e9f05f0 msgAuthoritativeEngineBoots:1695743618 msgAuthoritativeEngineTime:189193 msgUserName:Interface_Status msgAuthenticationParameters:064b1a16a3db6b06f4d66d86 msgPrivacyParameters:\<MISSING> $\nless$ msgData: plaintext(0) $\nless$ plaintext $\succ$ contextEngineID:80003044058000304404085b0e9f05f0 contextName: $\nless$ data:snmpV2-trap(7) snmpV2-trap request-id:753 error-status:noError(0) error-index:0 variable-bindings:9 items $>$ 1.3.6.1.2.1.1.3.0:18925675 $>$ 1.3.6.1.6.3.1.1.4.1.0:1.3.6.1.6.3.1.1.5.3 (iso.3.6.1.6.3.1.1.5.3) $>$ 1.3.6.1.2.1.2.2.1.1.2:2 $>$ 1.3.6.1.2.1.2.2.1.7.2:1 $>$ 1.3.6.1.2.1.2.2.1.8.2:2 $>$ 1.3.6.1.4.1.12356.100.1.1.1.0:"FGVM08TM22004645" $>$ 1.3.6.1.2.1.1.5.0:"Root" $>$ 1.3.6.1.2.1.31.1.1.1.2:"port2" $>$ 1.3.6.1.2.1.2.2.1.2..2:\<MISSING> 

The SNMP v3 trap is observed to be transmitted from port1 to the SNMP manager. It's also noteworthy that the msgAuthenticationParameters are configured, signifying that authentication is active. However, the absence of msgPrivacyParameters suggests that encryption is not in place, a fact further corroborated by the plaintext nature of the msgData. 

4. Verify that the SNMP manager has received the trap. See Important SNMP traps on page 3793 for an example of a trap. 

5. Verify that the SNMP manager can successfully query and receive a response on the current status of the FortiGate ports. 

```txt
snmpwalk -v3 -u Interface_Status -1 authNoPriv -a SHA -A xxxxxxxx udp6:2001:db8:d0c:2::f 1.3.6.1.2.1.2.2.1.8   
iso.3.6.1.2.1.2.2.1.8.1 = INTEGER: 1   
iso.3.6.1.2.1.2.2.1.8.2 = INTEGER: 2   
iso.3.6.1.2.1.2.2.1.8.3 = INTEGER: 1   
iso.3.6.1.2.1.2.2.2.1.8.4 = INTEGER: 1   
iso.3.6.1.2.1.2.2.2.1.8.5 = INTEGER: 1 
```

```python
iso.3.6.1.2.1.2.2.1.8.6 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.7 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.8 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.9 = INTEGER: 1  
iso.3.6.1.2.1.2.2.1.8.10 = INTEGER: 1 
```

# Dynamic routing in IPv6

The principles that govern dynamic routing in IPv6 are fundamentally the same as those in IPv4. However, it’s crucial to understand that while IPv6 operates similarly to IPv4 in terms of routing, it utilizes a distinct routing table and process. 

When a router receives a packet, the routing scheme of the packet determines how the traffic will be routed. If the packet is using the IPv4 scheme, the router will refer to the IPv4 routing table to determine the best path for the packet. This table contains all the necessary information about network paths within the IPv4 framework. See Dynamic routing on page 552 for more information. 

Conversely, if the router receives a packet with an IPv6 address, it will consult the IPv6 routing table. This separate table contains all the relevant information for routing within the IPv6 framework. 

In essence, while both IPv4 and IPv6 use similar methods for routing packets, they each have their own dedicated processes and tables to ensure efficient and accurate routing. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/a4437b9fca1e2f5327d0e7024b1d409edc820687b63fee605a48bb0b6ce9a9fa.jpg)


Go to System $>$ Feature Visibility and enable Advanced Routing to configure dynamic routing options in the GUI. See Feature visibility on page 3855 for more information. 

This section includes: 

l OSPFv3 and IPv6 on page 856 

l BGP and IPv6 on page 857 

To view the routing table and perform route look-ups in the GUI, go to Dashboard $>$ Network and expand the Routing widget. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/a7e90b5f514749b1cd0d644d8d343c40b01af6c8ef952d9ef8ce43e08d04a404.jpg)


# To view the routing table in the CLI:

```txt
get router info6 routing-table   
IPv6 Routing Table   
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, B - BGP, V - BGP VPNv6 \* - candidate default 
```

Timers: Uptime 

Routing table for VRF=0  
B* : $/ / 0$ [20/0] via fe80::20c:29ff:febc:eec2, port3, 02:45:56, [1024/0]  
C : $/ / 1 / 28$ via :, root, 03:45:04  
B 64:ff9b::/96 [20/0] via fe80::20c:29ff:febc:eec2, port3, 02:45:56, [1024/0]  
C 2001:db8:d0c:1:/64 via :, port1, 00:33:21  
O 2001:db8:d0c:2:/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:33:04, [1024/0]  
[110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:33:04, [1024/0]  
C 2001:db8:d0c:3:/64 via :, port2, 03:45:04  
O 2001:db8:d0c:4:/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:33:04, [1024/0]  
O 2001:db8:d0c:5:/64 [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 02:51:32, [1024/0]  
C 2001:db8:d0c:6:/64 via :, port3, 03:45:04 

# OSPFv3 and IPv6

OSPF version 3 (OSPFv3) includes support for IPv6 and can only be configured via the CLI. Unlike its predecessor, OSPFv2, which uses IPv4, OSPFv3 utilizes IPv6 addresses. However, the area numbers in 

OSPFv3 still adhere to the 32-bit numbering system of OSPFv2, as described in RFC 2740. Likewise, the router ID and area ID are in the same format as OSPFv2. See OSPF on page 575 for more information. 

For IPv6, the main difference in OSPFv3 is that rather than using a network statement to enable OSPFv3 on an interface, you define OSPF6 (OSPF for IPv6) interfaces, which are bound to the interface and area. This configuration must be done in the CLI, as follows: 

```txt
config router ospf6 set router-id <id> config area edit <id> next end config ospf6-interface edit <name> set interface <string> set area-id <id> next end 
```

Note that OSPFv3 neighbors use link-local IPv6 addresses, but with broadcast and point-to-point network types, and neighbors are automatically discovered. You only have to manually configure neighbors when using non-broadcast network types. 

See Basic OSPFv3 example on page 891 for a sample configuration. 

# BGP and IPv6

Border Gateway Protocol (BGP) is a standardized routing protocol that is used to route traffic across the internet. See BGP on page 593 for more information. 

FortiGate units support IPv6 over BGP using the same config router bgp command as IPv4, but different subcommands. 

The main CLI keywords have IPv6 equivalents that are identified by the $" 6 "$ on the end of the keyword, such as with config network6 or set allowas-in6. 

See config router bgp for a comprehensive list of commands. 

See Basic IPv6 BGP example on page 899 for a sample configuration. 

# IPv6 configuration examples

The following topics provide instructions on different IPv6 configuration examples: 

l IPv6 quick start example on page 858 

l Site-to-site IPv6 over IPv6 VPN example on page 864 

l Site-to-site IPv4 over IPv6 VPN example on page 873 

l Site-to-site IPv6 over IPv4 VPN example on page 882 

l Basic OSPFv3 example on page 891 

l Basic IPv6 BGP example on page 899 

l NPTv6 protocol for IPv6 address translation example on page 902 

l Enhancing SIP reliability in 464XLAT environments on page 906 

# IPv6 quick start example

In this example, a host belonging to a specific range on the internal IPv6 network can communicate exclusively with the web server and FTP server. 

Additionally, all internal clients can access the Internet. 

# Prerequisites

Before you begin to configure IPv6, go through the following steps: 

1. Obtain an IPv6 /48 global routing prefix, commonly known as a site prefix. To procure a 48-bit IPv6 site prefix for your organization simply liaise with your ISP. 

2. Design a subnetting plan for your organization's IPv6 network using a 16-bit subnet ID, allowing for up to 65 535 subnets. The specific scheme will depend on the network's size, structure, and the organization's needs. 

At this stage, the following installation and configuration conditions are assumed: 

l You have administrative access to the GUI or CLI. 

l The FortiGate unit is incorporated into your WAN or other networks, but for simplicity, only the standalone ForiGate configuration is displayed. 

# Topology

The following topology is used for this example: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/14634008820b51c827bfda74f281091ac70312978fca0d0006da9744a2fc87c8.jpg)


l The company is assigned the site prefix of 2001:db8:d0c::/48 by their ISP. 

l The IPv6 address for the Web Server is 2001:db8:d0c:3::1/64. 

l The IPv6 address for the FTP Server is 2001:db8:d0c:3::2/64. 

l The IPv6 address for the TFTP Server is 2001:db8:d0c:3::3/64. 

l The range on the internal IPv6 network that can access both servers is from 2001:db8:d0c:2::1 to 2001:db8:d0c:2::32. 

l The IPv6 address of port1 is 2001:db8:d0c:1::1/64. 

l The IPv6 address of port2 is 2001:db8:d0c:2::f/64. 

l The IPv6 address of port3 is 2001:db8:d0c:3::f/64. 

l The IPv6 address of the default gateway is 2001:db8:d0c:1::f/64. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/ceeba65d27c970cf07b77dc30bee5b4e0fae56e57fcf6eb90b7069c17ccbaf2f.jpg)


Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. 

The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information. 

# To configure the example in the GUI:

1. Configure the IPv6 address on port1, port2 and port3: 

a. Go to Network $>$ Interfaces and edit port1. 

b. For IPv6 addressing Mode, select manual and enter the IPv6 Address/Prefix. 

IPv6 Address/Prefix 

2001:db8:d0c:1::1/64 

c. Click OK. 

d. Repeat steps a and b for port2. 

IPv6 Address/Prefix 

2001:db8:d0c:2::f/64 

e. Repeat steps a and b for port3. 

IPv6 Address/Prefix 

2001:db8:d0c:3::f/64 

2. Configure the default route: 

a. Go to Network $>$ Static Routes. 

b. Click Create New $>$ IPv6 Static Route. 

c. Configure the following settings: 

Destination 

::/0 

Gateway Address 

2001:db8:d0c:1::f 

Interface 

port1 

d. Select OK. 

3. Configure the IPv6 firewall address for the Web Server: 

a. Go to Policy & Objects $>$ Addresses and select IPv6 Address. 

b. Select Create new. 

c. Fill out the fields with the following information: 

Name 

Web_Server 

Type 

IPv6 Subnet 

IPv6 Address 

2001:db8:d0c:3::1/128 

d. Select OK. 

4. Configure the IPv6 firewall address for the FTP Server: 

a. Go to Policy & Objects $>$ Addresses and select IPv6 Address. 

b. Select Create new. 

c. Fill out the fields with the following information: 

<table><tr><td>Name</td><td>FTP Servers</td></tr><tr><td>Type</td><td>IPv6 Subnet</td></tr><tr><td>IPv6 Address</td><td>2001:db8:d0c:3::2/128</td></tr></table>

d. Select OK. 

5. Configure the IPv6 address group, which includes both the Web and FTP servers: 

a. Go to Policy & Objects $>$ Addresses and select IPv6 Address Group. 

b. Fill out the fields with the following information: 

<table><tr><td>Group name</td><td>Custom Servers</td></tr><tr><td>Members</td><td>Web Servers, FTP Servers</td></tr></table>

c. Select OK. 

6. Configure the IPv6 firewall address for the Internal IPv6 network range which can access both the Web and FTP server: 

a. Go to Policy & Objects $>$ Addresses and select IPv6 Address. 

b. Select Create new. 

c. Fill out the fields with the following information: 

<table><tr><td>Name</td><td>InternalCustomRange</td></tr><tr><td>Type</td><td>IPv6 Range</td></tr><tr><td>IP Range</td><td>2001:db8:d0c:2::1 - 2001:db8:d0c:2::32</td></tr></table>

d. Select OK. 

7. Configure the IPv6 firewall policy to allow IPv6 traffic from Internal_Custom_Range to Custom_Server: 

a. Go to Policy & Objects $>$ Firewall Policy. 

b. Click Create New. 

c. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>port2</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>InternalCustomRange</td></tr><tr><td>Destination</td><td>Custom Servers</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>FTP, HTTPS</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

d. Click OK. 

8. Configure the IPv6 firewall policy to allow IPv6 traffic from internal clients to the Internet: 

a. Go to Policy & Objects $>$ Firewall Policy. 

b. Click Create New. 

c. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>port2</td></tr><tr><td>Outgoing Interface</td><td>port1</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

d. Click OK. 

# To configure the example in the CLI:

1. Configure the IPv6 address on port1, port2, and port3: 

```ruby
config system interface
edit "port1"
    config ipv6
    set ip6-address 2001:db8:d0c:1::1/64
    end
next
edit "port2"
    config ipv6
    set ip6-address 2001:db8:d0c:2::f/64
    end
next
edit "port3"
    config ipv6
    set ip6-address 2001:db8:d0c:3::f/64
    end
next
end 
```

2. Configure the default route: 

```txt
config router static6 edit 0 set gateway 2001:db8:d0c:1::f set device "port1" next end 
```

3. Configure the IPv6 firewall address for the Web Server: 

```ruby
config firewalladdress6 edit"Web Servers" setip62001:db8:d0c:3::1/128 next   
end 
```

4. Configure the IPv6 firewall address for the FTP Server: 

```ruby
config firewall1address6 edit"FTP Serversetip62001:db8:d0c:3::2/128 next   
end 
```

5. Configure the IPv6 address group, which includes for the Web and FTP Servers: 

```ruby
config firewall1 addrgrp6 edit"Custom_Perver" set member"FTP_Perver" "Web_Perver" next   
end 
```

6. Configure the IPv6 firewall address for the Internal IPv6 network range which can access both the Web and FTP Server: 

```ruby
config firewall1address6 edit"Internal_Custom_Range" set typeiprange set start-ip2001:db8:d0c:2::1 set end-ip 2001:db8:d0c:2::32 next   
end 
```

7. Configure the IPv6 firewall policy to allow IPv6 traffic from Internal_Custom_Range to Custom_Server: 

```tcl
config firewall policy  
edit 1  
set name "IPv6_internal_to_server"  
set srcintf "port2"  
set dstintf "port3"  
set action accept  
set srcaddr6 "Internal_Custom_Range"  
set dstaddr6 "Custom_Server"  
set schedule "always"  
set service "FTP" "HTTPS"  
set utm-status enable  
set logtraffic all  
next  
end 
```

8. Configure the IPv6 firewall policy to allow IPv6 traffic from Internal clients to the Internet: 

```txt
config firewall policy  
edit 1  
set name "IPv6_internal_to_internet"  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set logtraffic all  
next  
end 
```

# Verification

The following commands can be used to verify that IPv6 traffic is entering and leaving the FortiGate as expected. See Debugging the packet flow on page 4629 for more information. 

```txt
diagnose debug enable  
diagnose debug flow trace start6 200 
```

The output below indicates that hosts belonging to the Internal_Custom_Range can successfully reach both the Web_Server and FTP_Server defined in the Custom_Server address group. 

However, they are unable to reach the TFTP server, as it is not included in the Custom_Server group. Furthermore, hosts with IPv6 addresses that do not belong to the Internal_Custom_Range are not able to access Custom_Server. 

Host belonging to Internal_Custom_Range accessing Web_Server: 

```txt
id=65308 trace_id=21 func=resolve_ip6_tuple_fast line=4962 msg="vd-root:0 received a packet (proto=6, 2001:db8:d0c:2::1:55114->2001:db8:d0c:3::1:443) from port2."  
id=65308 trace_id=21 func=resolve_ip6_tuple line=5102 msg="allocate a new session-0000006b"  
id=65308 trace_id=21 func=ip6_route_input line=2186 msg="find a route: gw-:: via port3 err 0 flags 40000001"  
id=65308 trace_id=21 func=fw6_forwardhandler line=501 msg="Check policy between port2 -> port3"  
id=65308 trace_id=21 func=fw6_forwardhandler line=638 msg="Allowed by Policy-1:" 
```

Host belonging to Internal_Custom_Range accessing FTP_Server: 

```txt
id=65308 trace_id=6 func=resolve_ip6_tuple_fast line=4962 msg="vd-root:0 received a packet (proto=6, 2001:db8:d0c:2::32:50982->2001:db8:d0c:3::2:21) from port2." id=65308 trace_id=6 func=resolve_ip6_tuple line=5102 msg="allocate a new session-00000053" id=65308 trace_id=6 func=ip6-route_input line=2186 msg="find a route: gw-:: via port3 err 0 flags 40000001" id=65308 trace_id=6 func=fw6_forwardhandler line=501 msg="Check policy between port2 -> port3" id=65308 trace_id=6 func=fw6_forwardhandler line=638 msg="Allowed by Policy-1:" 
```

# Host belonging to Internal_Custom_Range accessing TFTP Server:

```txt
id=65308 trace_id=17 func=resolve_ip6_tuple_fast line=4962 msg="vd-root:0 received a packet (proto=17, 2001:db8:d0c:2::32:65316->2001:db8:d0c:3::3:69) from port2."  
id=65308 trace_id=17 func=resolve_ip6_tuple line=5102 msg="allocate a new session-00000055"  
id=65308 trace_id=17 func=ip6-route_input line=2186 msg="find a route: gw-:: via port3 err 0 flags 40000001"  
id=65308 trace_id=17 func=fw6_forwardhandler line=501 msg="Check policy between port2 -> port3"  
id=65308 trace_id=17 func=fw6_forwardhandler line=530 msg="Denied by forward policy check" 
```

# Host not belonging to Internal_Custom_Range accessing FTP_Server:

```txt
id=65308 trace_id=1 func=resolve_ip6_tuple_fast line=4962 msg="vd-root:0 received a packet (proto=6, 2001:db8:d0c:2::33:52555->2001:db8:d0c:3::2:21) from port2."  
id=65308 trace_id=1 func=resolve_ip6_tuple line=5102 msg="allocate a new session-0000004d"  
id=65308 trace_id=1 func=ip6-route_input line=2186 msg="find a route: gw-:: via port3 err 0 flags 40000001"  
id=65308 trace_id=1 func=fw6_forward_handler line=501 msg="Check policy between port2 -> port3"  
id=65308 trace_id=1 func=fw6_forward_handler line=530 msg="Denied by forward policy check" 
```

# Internal clients accessing the Internet:

The output below indicates that internal clients can successfully reach the internet. 

1. Go to Log & Report $>$ Forward Traffic. 

2. View the log details in the GUI, or download the log file: 

```txt
1: date=2023-05-10 time=13:22:54 eventtime=1683750174692262952 tz=-0700" logid="000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=2001:db8:d0c:2::1
srcport=64780 srcintf="port2" srcintfrole="undefined" dstip=64:ff9b::83fd:21c8 dstport=443
dstintf="port1" dstintfrole="undefined" sessionid=15723 proto=6 action="close" policyid=2
policytype="policy" poluuid="ea8a972e-d7e9-51ed-9b29-757f04e7194c" policymname="IPv6_internal_
to_internet" srccountry="Reserved" service="HTTPS" trandisp="noop" duration=3 sentbyte=47192
rcvddbyte=13199 sentpkt=49 rcvdpkt=48 appcat="unscanned"
2: date=2023-05-10 time=13:19:47 eventtime=1683749987902192921 tz=-0700" logid="000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=2001:db8:d0c:2::33
srcport=51246 srcintf="port2" srcintfrole="undefined" dstip=64:ff9b::349f:31c7 dstport=443
dstintf="port1" dstintfrole="undefined" sessionid=15126 proto=6 action="close" policyid=2
policytype="policy" poluuid="ea8a972e-d7e9-51ed-9b29-757f04e7194c" policymname="IPv6_internal_
to_internet" srccountry="Reserved" service="HTTPS" trandisp="noop" duration=59 sentbyte=5109
rcvddbyte=7726 sentpkt=13 rcvdpkt=11 appcat="unscanned" 
```

# Site-to-site IPv6 over IPv6 VPN example

In this example, clients on IPv6-addressed networks communicate securely over public IPv6 infrastructure. The following topology is used for this example: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/597c36a7256546c285f07291b8e1802a7f0a028346eae0f57715a3fd07a248ff.jpg)


l Port2 connects to the public network and port3 connects to the local network. 

l The IPv6 address for HQ1 port2 and port3 is 2001:db8:d0c:1::e and 2001:db8:d0c:4::e, respectively. 

l The IPv6 address for HQ2 port2 and port3 is 2001:db8:d0c:2::e and 2001:db8:d0c:3::e, respectively. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/fd9fa0931fea4ea77a296939b20385a1adce643d760193def5568ab5028c33bb.jpg)


Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. 

The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information. 

# To configure the example in the GUI:

1. Configure the HQ1 FortiGate. 

a. Configure the IPv6 address on port2 and port3: 

i. Go to Network $>$ Interfaces and edit port2. 

ii. Set IPv6 addressing mode to Manual and enter the IPv6 Address/Prefix. 

IPv6 Address/Prefix 

2001:db8:d0c:1::e/64 

iii. Click OK. 

iv. Repeat these steps for port3. 

IPv6 Address/Prefix 

2001:db8:d0c:4::e/64 

b. Configure IPsec settings: 

i. Go to VPN > IPsec Wizard and enter a VPN name. 

ii. Set Template type to Custom. 

iii. Click Next. 

iv. Configure the following Network settings: 

IP Version 

IPv6 

Remote Gateway 

Static IP Address 

IP Address 

2001:db8:d0c:2::e 

Interface 

port2 

v. Configure the following Authentication settings: 

Method 

Pre-shared Key 

Pre-shared Key sample 

vi. Configure the following New Phase 2 settings: 

Local Address IPv6 Subnet 

Remote Address IPv6 Subnet 

c. Configure the IPv6 firewall policy to allow IPv6 traffic from port3 to the IPsec interface: 

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Outgoing Interface</td><td>to_HQ2</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

d. Configure the IPv6 firewall policy to allow IPv6 traffic from the IPsec interface to port3: 

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>to_HQ2</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

e. Configure the static routes: 

i. Go to Network $>$ Static Routes. 

ii. Click Create New $>$ IPv6 Static Route. 

iii. Configure the following settings for the default route to the remote VPN gateway: 

Destination ::/0 

<table><tr><td>Gateway Address</td><td>2001:db8:d0c:1::f</td></tr><tr><td>Interface</td><td>port2</td></tr></table>

iv. Select OK. 

v. Repeat the first two steps and configure the following settings for the route to the remote protected network: 

<table><tr><td>Destination</td><td>2001:db8:d0c:3::/64</td></tr><tr><td>Interface</td><td>to_HQ2</td></tr></table>

vi. Select OK. 

vii. Repeat the first two steps and configure the following settings for the blackhole route: 

<table><tr><td>Destination</td><td>2001:db8:d0c:3::/64</td></tr><tr><td>Interface</td><td>Blackhole</td></tr><tr><td>Administrative Distance</td><td>254</td></tr></table>

viii. Select OK. 

2. Configure the HQ2 FortiGate: 

a. Configure the IPv6 address on port2 and port3: 

i. Go to Network $>$ Interfaces and edit port2. 

ii. Set IPv6 addressing mode to Manual and enter the IPv6 Address/Prefix. 

<table><tr><td>IPv6 Address/Prefix</td><td>2001:db8:d0c:2::e/64</td></tr></table>

iii. Click OK. 

iv. Repeat these steps for port3. 

<table><tr><td>IPv6 Address/Prefix</td><td>2001:db8:d0c:3::e/64</td></tr></table>

b. Configure IPsec settings: 

i. Go to $V P N > I P s e c$ Wizard and enter a VPN name. 

ii. Set Template type to Custom. 

iii. Click Next. 

iv. Configure the following Network settings: 

<table><tr><td>IP Version</td><td>IPv6</td></tr><tr><td>Remote Gateway</td><td>Static IP Address</td></tr><tr><td>IP Address</td><td>2001:db8:d0c:1::e</td></tr><tr><td>Interface</td><td>port2</td></tr></table>

v. Configure the following Authentication settings: 

<table><tr><td>Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared Key</td><td>sample</td></tr></table>

vi. Configure the following New Phase 2 settings: 

Local Address IPv6 Subnet 

Remote Address IPv6 Subnet 

c. Configure the IPv6 firewall policy to allow IPv6 traffic from port3 to the IPsec interface: 

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Outgoing Interface</td><td>to_HQ1</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

d. Configure the IPv6 firewall policy to allow IPv6 traffic from the IPsec interface to port3: 

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>to_HQ1</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

e. Configure the static routes: 

i. Go to Network $>$ Static Routes. 

ii. Click Create New $>$ IPv6 Static Route. 

iii. Configure the following settings for the default route to the remote VPN gateway: 

<table><tr><td>Destination</td><td>::/0</td></tr><tr><td>Gateway Address</td><td>2001:db8:d0c:2::f</td></tr><tr><td>Interface</td><td>port2</td></tr></table>

iv. Select OK. 

v. Repeat the first two steps and configure the following settings for the route to the remote protected network: 

<table><tr><td>Destination</td><td>2001:db8:d0c:4::/64</td></tr><tr><td>Interface</td><td>to_HQ1</td></tr></table>

vi. Select OK. 

vii. Repeat the first two steps and configure the following settings for the blackhole route: 

<table><tr><td>Destination</td><td>2001:db8:d0c:4::/64</td></tr><tr><td>Interface</td><td>Blackhole</td></tr><tr><td>Administrative Distance</td><td>254</td></tr></table>

viii. Select OK. 

# To configure the example in the CLI:

1. Configure the HQ1 FortiGate. 

a. Configure the IPv6 address on port2 and port3: 

```txt
config system interface  
edit port2  
    config ipv6  
    set ip6-address 2001:db8:d0c:1::e/64  
    end  
next  
edit port3  
    config ipv6  
    set ip6-address 2001:db8:d0c:4::e/64  
    end  
next  
end 
```

b. Configure IPsec settings: 

```txt
config vpn ipsec phase1-interface edit "to_HQ2" set interface port2 set ip-version 6 set peertype any set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw6 2001:db8:d0c:2::e set psksecret sample next end config vpn ipsec phase2-interface edit "to_HQ2" set phase1name "to_HQ2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm 
```

```txt
aes256gcm chacha20poly1305 set src-addr-type subnet6 set dst-addr-type subnet6 next end 
```

c. Configure the IPv6 firewall policy to allow IPv6 traffic between port3 to the IPsec interface: 

```tcl
config firewall policy  
edit 1  
set srcinf "port3"  
set dstinf "to_HQ2"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
edit 2  
set srcinf "to_HQ2"  
set dstinf "port3"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
end 
```

d. Configure the static routes: 

```txt
config router static6  
edit 1  
set gateway 2001:db8:d0c:1::f  
set device "port2"  
next  
edit 2  
set dst 2001:db8:d0c:3::/64  
set device "to_HQ2"  
next  
edit 3  
set dst 2001:db8:d0c:3::/64  
set blackhole enable  
set distance 254  
next  
end 
```

2. Configure the HQ2 FortiGate. 

a. Configure the IPv6 address on port2 and port3: 

```txt
config system interface  
edit port2  
    config ipv6  
    set ip6-address 2001:db8:d0c:2::e/64  
    end  
next  
edit port3  
    config ipv6  
    set ip6-address 2001:db8:d0c:3::e/64  
    end  
next  
end 
```

b. Configure IPsec settings: 

```txt
config vpn ipsec phase1-interface edit "to_HQ1" set interface port2 set ip-version 6 set peertype any set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw6 2001:db8:d0c:1::e set psksecret sample next end config vpn ipsec phase2-interface edit "to_HQ2" set phase1name "to_HQ1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type subnet6 set dst-addr-type subnet6 next end 
```

c. Configure the IPv6 firewall policy to allow IPv6 traffic between port3 to the IPsec interface: 

```tcl
config firewall policy  
edit 1  
set srcintf "port3"  
set dstintf "to_HQ1"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
edit 2  
set srcintf "to_HQ1"  
set dstintf "port3" 
```

```tcl
set srcaddr6 "all"  
set dstaddr6 "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
end 
```

d. Configure the static routes: 

```txt
config router static6  
edit 1  
set gateway 2001:db8:d0c:2::f  
set device "port2"  
next  
edit 2  
set dst 2001:db8:d0c:4::/64  
set device "to_HQ1"  
next  
edit 3  
set dst 2001:db8:d0c:4::/64  
set blackhole enable  
set distance 254  
next  
end 
```

# Verification

The following commands are useful to check IPsec phase1/phase2 interface status: 

1. Run the diagnose vpn ike gateway list command on HQ1. The system should return the following: 

```txt
vd: root/0  
name: to_HQ2  
version: 1  
interface: port2 6  
addr: 2001:db8:d0c:1::e:500 -> 2001:db8:d0c:2::e:500  
tun_id: 10.0.0.1/::10.0.0.1  
remote_location: 0.0.0.0  
network-id: 0  
created: 1537s ago  
peer-id: 2001:db8:d0c:2::e  
peer-id-auth: no  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
id/spi: 160 8d7231820bb5ffd9/6c840a4c11b57927  
direction: initiator  
status: established 1537-1537s ago = 0ms  
proposal: aes128-sha256  
key: 32d8521a77d98529-5fe4b67914d30f87 
```

```txt
lifetime/rekey: 86400/84562  
DPD sent/recv: 0000007/0000003  
peer-id: 2001:db8:d0c:2::e 
```

2. Run the diagnose vpn tunnel list command on HQ1. The system should return the following: 

list all ipsec tunnel in vd 0   
name=to_HQ2 ver=1 serial=1 2001:db8:d0c:1::e:0->2001:db8:d0c:2::e:0 tun_id=10.0.0.1 tun_ id6=:10.0.0.1 dst_mtu=1500 dpd-link=on weight=1   
bound_if=6 lgwy-static/1 tun=intf mode $\equiv$ auto/1 encaps $\equiv$ none/552 options[0228]=npu frag-rfc run_ state $=$ 0 role $\equiv$ primary acceptTraffic $\equiv$ 1 overlay_id $=$ 0   
proxyid_num=1 child_num=0 refcnt=4 ilast=416 olast=416 ad=/0   
stat: rxp=28 txp=51 rxb=76440 txb=274972   
dpd: mode $\equiv$ on-demand on=1 idle $= 20000ms$ retry $=$ 3 count $=$ 0 seqno $=$ 7   
natt: mode $\equiv$ none draft $=$ 0 interval $=$ 0 remote_port $=$ 0   
fec: egress $=$ 0 ingress $=$ 0   
proxyid $\equiv$ to_HQ2 proto $=$ 0 sa=1 ref $=$ 2 serial=1   
src: 0::-ffff:ffff:ffff:ffff:ffff:ffff:0   
dst: 0::-ffff:ffff:ffff:ffff:ffff:ffff:ffff:0   
SA: ref=3 options=10202 type $\coloneqq$ 00 soft $\coloneqq$ 0 mtu=1422 expire $\coloneqq$ 41332/0B replaywin=2048 seqno=34 esn $\coloneqq$ 0 replaywin_lastseq $\coloneqq$ 0000001d qat $\coloneqq$ 0 rekey $\coloneqq$ 0 hash_search_len=1   
life: type $=$ 01 bytes $=$ 0 /0 timeout $=$ 42897/43200   
dec: spi $=$ 97511fOc esp=aes key $=$ 16 3b65a0121f54e07101d7b7a84b0ce243 ah $\coloneqq$ sha1 key $=$ 20 c64cdb40949573383c2c9f26d5af5d63776b1ce   
enc: spi $\coloneqq$ 0f65cc64 esp=aes key $=$ 16 3de2f282167bac0o0d0a9dd942359cff3 ah $\coloneqq$ sha1 key $=$ 20 e8o31d277f045053950e56db9ecc5b6e529ea1a   
dec: pkts/bytes $=$ 56/152880, enc: pkts/bytes $=$ 99/357420   
npu_flag $=$ 0 npu_rgwy $=$ 2001:db8:dOc:2::e npu_lgwy $=$ 2001:db8:dOc:1::e npu_solid $\coloneqq$ 0 dec_npuid $\coloneqq$ 0   
enc_npuid $\coloneqq$ 0   
run_tally $\coloneqq$ 0 

# Site-to-site IPv4 over IPv6 VPN example

In this example, two private networks with IPv4 addressing communicate securely over IPv6 infrastructure. 

The following topology is used for this example: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/c38a78c8349f8e1c25f5fad59537e8fae9f67af66488e77a2d07a36b8eb107dc.jpg)


l Port2 connects to the IPv6 public network and port3 connects to the IPv4 local network. 

l HQ1 port2 IPv6 address is 2001:db8:d0c:1::e and port3 IPv4 address is 192.168.2.1. 

l HQ2 port2 IPv6 address is 2001:db8:d0c:2::e and port3 IPv4 address is 192.168.3.1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/554f0026aab3c8956ac2b3402e7523ca5b70c12c6da5c67863fe5aa08be9065b.jpg)


Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. 

The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information. 

# To configure the example in the GUI:

# 1. Configure the HQ1 FortiGate.

a. Configure the IPv6 address on port2 and IPv4 address on port3: 

i. Go to Network $>$ Interfaces and edit port2. 

ii. Set IPv6 addressing mode to Manual and enter the IPv6 Address/Prefix. 

IPv6 Address/Prefix 

2001:db8:d0c:1::e/64 

iii. Click OK. 

iv. Go to Network $>$ Interfaces and edit port3. 

v. Set Addressing mode to Manual and enter the IP/Netmask. 

IP/Netmask 

192.168.2.1/24 

b. Configure IPsec settings: 

i. Go to VPN > IPsec Wizard and enter a VPN name. 

ii. Set Template type to Custom. 

iii. Click Next. 

iv. Configure the following Network settings: 

IP Version 

IPv6 

Remote Gateway 

Static IP Address 

IP Address 

2001:db8:d0c:2::e 

Interface 

port2 

v. Configure the following Authentication settings: 

Method 

Pre-shared Key 

Pre-shared Key 

sample 

vi. Configure the following New Phase 2 settings: 

Local Address 

addr_subnet 

Remote Address 

addr_subnet 

c. Configure the IPv4 firewall policy to allow IPv4 traffic from port3 to the IPsec interface: 

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Outgoing Interface</td><td>to_HQ2</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

d. Configure the IPv4 firewall policy to allow IPv4 traffic from the IPsec interface to port3: 

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>to_HQ2</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

e. Configure the static routes: 

i. Go to Network $>$ Static Routes. 

ii. Click Create New $>$ IPv6 Static Route. 

iii. Configure the following settings for the default route to the remote VPN gateway: 

<table><tr><td>Destination</td><td>0.0.0.0/0.0.0.0</td></tr><tr><td>Gateway Address</td><td>2001:db8:d0c:1::f</td></tr><tr><td>Interface</td><td>port2</td></tr></table>

iv. Select OK. 

v. Repeat the first two steps for IPv4 Static Route and configure the following settings for the route to the remote protected network: 

<table><tr><td>Destination</td><td>192.168.3.0/24</td></tr><tr><td>Interface</td><td>to_HQ2</td></tr></table>

vi. Select OK. 

vii. Repeat the first two steps for IPv4 Static Route and configure the following settings for the blackhole route: 

<table><tr><td>Destination</td><td>192.168.3.0/24</td></tr><tr><td>Interface</td><td>Blackhole</td></tr><tr><td>Administrative Distance</td><td>254</td></tr></table>

viii. Select OK. 

2. Configure the HQ2 FortiGate: 

a. Configure the IPv6 address on port2 and IPv4 address on port3: 

i. Go to Network $>$ Interfaces and edit port2. 

ii. Set IPv6 addressing mode to Manual and enter the IPv6 Address/Prefix. 

IPv6 Address/Prefix 2001:db8:d0c:2::e/64 

iii. Click OK. 

iv. Go to Network $>$ Interfaces and edit port3. 

v. Set Addressing mode to Manual and enter the IP/Netmask. 

IP/Netmask 192.168.3.1/24 

b. Configure IPsec settings: 

i. Go to VPN > IPsec Wizard and enter a VPN name. 

ii. Set Template type to Custom. 

iii. Click Next. 

iv. Configure the following Network settings: 

IP Version IPv6 

Remote Gateway Static IP Address 

IP Address 2001:db8:d0c:1::e 

Interface port2 

v. Configure the following Authentication settings: 

Method Pre-shared Key 

Pre-shared Key sample 

vi. Configure the following New Phase 2 settings: 

Local Address addr_subnet 

Remote Address addr_subnet 

c. Configure the IPv4 firewall policy to allow IPv4 traffic from port3 to the IPsec interface: 

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Outgoing Interface</td><td>to_HQ1</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

d. Configure the IPv4 firewall policy to allow IPv4 traffic from the IPsec interface to port3: 

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>to_HQ1</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

e. Configure the static routes: 

i. Go to Network $>$ Static Routes. 

ii. Click Create New $>$ IPv6 Static Route. 

iii. Configure the following settings for the default route to the remote VPN gateway: 

<table><tr><td>Destination</td><td>0.0.0.0/0.0.0.0</td></tr><tr><td>Gateway Address</td><td>2001:db8:d0c:2::f</td></tr><tr><td>Interface</td><td>port2</td></tr></table>

iv. Select OK. 

v. Repeat the first two steps for IPv4 Static Route and configure the following settings for the route to the remote protected network: 

<table><tr><td>Destination</td><td>192.168.2.0/24</td></tr><tr><td>Interface</td><td>to_HQ1</td></tr></table>

vi. Select OK. 

vii. Repeat the first two steps for IPv4 Static Route and configure the following settings for the blackhole route: 

<table><tr><td>Destination</td><td>192.168.2.0/24</td></tr><tr><td>Interface</td><td>Blackhole</td></tr><tr><td>Administrative Distance</td><td>254</td></tr></table>

viii. Select OK. 

# To configure the example in the CLI:

1. Configure the HQ1 FortiGate. 

a. Configure the IPv6 address on port2 and IPv4 address on port3: 

```txt
config system interface  
edit port2  
config ipv6  
set ip6-address 2001:db8:d0c:1::e/64  
end  
next  
edit port3  
set ip 192.168.2.1/24  
next  
end 
```

b. Configure IPsec settings: 

```txt
config vpn ipsec phase1-interface edit "to_HQ2" set interface port2 set ip-version 6 set peertype any set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw6 2001:db8:d0c:2::e set psksecret sample next end config vpn ipsec phase2-interface edit "to_HQ2" set phase1name "to_HQ2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type subnet set dst-addr-type subnet next end 
```

c. Configure the IPv4 firewall policy to allow IPv4 traffic between port3 to the IPsec interface: 

```txt
config firewall policyedit1 
```

```tcl
set srcintf "port3"  
set dstintf "to_HQ2"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
edit 2  
set srcintf "to_HQ2"  
set dstintf "port3"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
end 
```

d. Configure the static routes: 

```txt
config router static6  
edit 1  
set gateway 2001:db8:d0c:1::f  
set device "port2"  
next  
end  
config router static  
edit 1  
set dst 192.168.3.0 255.255.255.0  
set device "to_HQ2"  
next  
edit 2  
set dst 192.168.3.0 255.255.255.0  
set device blackhole  
set distance 254  
next  
end 
```

2. Configure the HQ2 FortiGate. 

a. Configure the IPv6 address on port2 and IPv4 address on port3: 

```tcl
config system interface  
edit port2  
    config ipv6  
    set ip6-address 2001:db8:d0c:2::e/64  
    end  
next  
edit port3  
    set ip 192.168.3.1/24 
```

```txt
next end 
```

b. Configure IPsec settings: 

```txt
config vpn ipsec phase1-interface edit "to_HQ1" set interface port2 set ip-version 6 set peertype any set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw6 2001:db8:d0c:1::e set psksecret sample next end config vpn ipsec phase2-interface edit "to_HQ2" set phase1name "to_HQ1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type subnet set dst-addr-type subnet next end 
```

c. Configure the IPv4 firewall policy to allow IPv4 traffic between port3 to the IPsec interface: 

```tcl
config firewall policy  
edit 1  
set srcintf "port3"  
set dstintf "to_HQ1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
edit 2  
set srcintf "to_HQ1"  
set dstintf "port3"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
end 
```

d. Configure the static routes: 

```txt
config router static6  
edit 1  
set gateway 2001:db8:d0c:2::f  
set device "port2"  
next  
end  
config router static  
edit 1  
set dst 192.168.2.0 255.255.255.0  
set device "to_HQ1"  
next  
edit 2  
set dst 192.168.2.0 255.255.255.0  
set device blackhole  
set distance 254  
next  
end 
```

# Verification

The following commands are useful to check IPsec phase1/phase2 interface status: 

1. Run the diagnose vpn ike gateway list command on HQ1. The system should return the following: 

```txt
vd: root/0  
name: to_HQ2  
version: 1  
interface: port2 6  
addr: 2001:db8:d0c:1::e:500 -> 2001:db8:d0c:2::e:500  
tun_id: 10.0.0.1/::10.0.0.1  
remote_location: 0.0.0.0  
network-id: 0  
created: 7215s ago  
peer-id: 2001:db8:d0c:2::e  
peer-id-auth: no  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/2 established 1/2 time 0/5/10 ms  
id/spi: 160 8d7231820bb5ffd9/6c840a4c11b57927  
direction: initiator  
status: established 7215-7215s ago = 0ms  
proposal: aes128-sha256  
key: 32d8521a77d98529-5fe4b67914d30f87  
lifetime/rekey: 86400/78884  
DPD sent/recv: 00000007/0000003  
peer-id: 2001:db8:d0c:2::e 
```

2. Run the diagnose vpn tunnel list command on HQ1. The system should return the following: 

```txt
list all ipsec tunnel in vd 0
...
...
name=to_HQ2 ver=1 serial=1 2001:db8:d0c:1::e:0->2001:db8:d0c:2::e:0 tun_id=10.0.0.1 tun_ 
```

id6:10.0.0.1 dst_mtu=1500 dpd-link=on weight=1   
bound_if=6 lgwy=static/1 tun=intf mode $\equiv$ auto/1 encaps $\equiv$ none/552 options[0228] $\equiv$ npu frag-rfc run_ state $= 0$ role $\equiv$ primary acceptTraffic $= 1$ overlay_id $= 0$ proxyid_num $= 1$ child_num $= 0$ refcnt $= 4$ ilast $= 581$ olast $= 581$ ad $= /0$ stat: rxp $= 4$ txp $= 4$ rxb $= 26312$ txb $= 26312$ dpd: mode $\equiv$ on-demand on $= 1$ idle $= 20000ms$ retry $= 3$ count $= 0$ seqno $= 7$ natt: mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ fec: egress $= 0$ ingress $= 0$ proxyid $\equiv$ to_HQ2 proto $= 0$ sa $= 1$ ref $= 2$ serial $= 2$ src: 0:0.0.0.0-255.255.255.255:0   
dst: 0:0.0.0.0-255.255.255.255:0   
SA: ref $= 3$ options $= 10202$ type $= 00$ soft $= 0$ mtu $= 1422$ expire $= 42116 / 0B$ replaywin $= 2048$ seqno $= 5$ esn $= 0$ replaywin_lastseq $\equiv$ 0000005 qat $= 0$ rekey $= 0$ hash_search_len $= 1$ life: type $= 01$ bytes $= 0 / 0$ timeout $= 42902 / 43200$ dec: spi $\equiv$ 97511f0d esp $\equiv$ aes key $= 16$ c7323977434f48604c37d7be423f7519 ah $\equiv$ sha1 key $= 20$ ee8f9b457cec9b3c2e614db058bb97896d7ef8d9   
enc: spi $\equiv$ 0f65cc65 esp $\equiv$ aes key $= 16$ 8b78642018b02165d1ef29ad3d8215c8 ah $\equiv$ sha1 key $= 20$ f2adca47b0b3925a87e329a237f0fd521e0afd19   
dec: pkts/bytes $= 8 / 52624,$ enc: pkts/bytes $= 8 / 52984$ npu_flag $\equiv$ 00 npu_rgwy $\equiv$ 2001:db8:dOc:2::e npu_lgwy $\equiv$ 2001:db8:dOc:1::e npu_solid $\equiv$ 1 dec_npuid $\equiv$ O   
enc_npuid $\equiv$ O   
run_tally $\equiv$ O 

# Site-to-site IPv6 over IPv4 VPN example

In this example, IPv6-addressed networks communicate securely over IPv4 public infrastructure. 

The following topology is used for this example: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/c4677af99c24d58519ecbcf1850bb60e1c577877dcc1cafe4c415d0943cc3781.jpg)


l Port2 connects to the IPv4 public network and port3 connects to the IPv6 local network. 

l HQ1 port2 IPv4 address is 10.0.0.1 and port3 IPv6 address is 2001:db8:d0c:4::e. 

l HQ2 port2 IPv4 address is 10.0.1.1 and port3 IPv6 address is 2001:db8:d0c:3::e. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/645773e48673975a3c5826d51033fa1ee672f893581bcbcff13a4fd21bf8bded.jpg)


Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. 

The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information. 

# To configure the example in the GUI:

# 1. Configure the HQ1 FortiGate.

a. Configure the IPv4 address on port2 and IPv6 address on port3: 

i. Go to Network $>$ Interfaces and edit port2. 

ii. Set Addressing mode to Manual and enter the IP/Netmask. 

IP/Netmask 10.0.0.1/24 

iii. Click OK. 

iv. Go to Network $>$ Interfaces and edit port3. 

v. Set IPv6 addressing mode to Manual and enter the IPv6 Address/Prefix. 

IPv6 Address/Prefix 2001:db8:d0c:4::e/64 

# b. Configure IPsec settings:

i. Go to VPN > IPsec Wizard and enter a VPN name. 

ii. Set Template type to Custom. 

iii. Click Next. 

iv. Configure the following Network settings: 

IP Version IPv4 

Remote Gateway Static IP Address 

IP Address 10.0.1.1 

Interface port2 

# v. Configure the following Authentication settings:

Method Pre-shared Key 

Pre-shared Key sample 

# vi. Configure the following New Phase 2 settings:

Local Address IPv6 Subnet 

Remote Address IPv6 Subnet 

# c. Configure the IPv6 firewall policy to allow IPv6 traffic from port3 to the IPsec interface:

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

Incoming Interface port3 

Outgoing Interface to_HQ2 

Source all 

Destination all 

<table><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

d. Configure the IPv6 firewall policy to allow IPv6 traffic from the IPsec interface to port3: 

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>to_HQ2</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

e. Configure the static routes: 

i. Go to Network $>$ Static Routes. 

ii. Click Create New > IPv4 Static Route. 

iii. Configure the following settings for the default route to the remote VPN gateway: 

<table><tr><td>Destination</td><td>0.0.0.0/0.0.0.0</td></tr><tr><td>Gateway Address</td><td>10.0.0.2</td></tr><tr><td>Interface</td><td>port2</td></tr></table>

iv. Select OK. 

v. Repeat the first two steps for IPv6 Static Route and configure the following settings for the route to the remote protected network: 

<table><tr><td>Destination</td><td>2001:db8:d0c:3::/64</td></tr><tr><td>Interface</td><td>to_HQ2</td></tr></table>

vi. Select OK. 

vii. Repeat the first two steps for IPv6 Static Route and configure the following settings for the blackhole route: 

<table><tr><td>Destination</td><td>2001:db8:d0c:3::/64</td></tr><tr><td>Interface</td><td>Blackhole</td></tr><tr><td>Administrative Distance</td><td>254</td></tr></table>

viii. Select OK. 

# 2. Configure the HQ2 FortiGate:

a. Configure the IPv4 address on port2 and IPv6 address on port3: 

i. Go to Network $>$ Interfaces and edit port2. 

ii. Set Addressing mode to Manual and enter the IP/Netmask. 

IP/Netmask 10.0.1.1/24 

iii. Click OK. 

iv. Go to Network $>$ Interfaces and edit port3. 

v. Set IPv6 addressing mode to Manual and enter the IPv6 Address/Prefix. 

IPv6 Address/Prefix 2001:db8:d0c:3::e/64 

# b. Configure IPsec settings:

i. Go to VPN > IPsec Wizard and enter a VPN name. 

ii. Set Template type to Custom. 

iii. Click Next. 

iv. Configure the following Network settings: 

IP Version IPv4 

Remote Gateway Static IP Address 

IP Address 10.0.0.1 

Interface port2 

# v. Configure the following Authentication settings:

Method Pre-shared Key 

Pre-shared Key sample 

# vi. Configure the following New Phase 2 settings:

Local Address IPv6 Subnet 

Remote Address IPv6 Subnet 

# c. Configure the IPv6 firewall policy to allow IPv6 traffic from port3 to the IPsec interface:

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

Incoming Interface port3 

Outgoing Interface to_HQ1 

Source all 

Destination all 

<table><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

d. Configure the IPv6 firewall policy to allow IPv6 traffic from the IPsec interface to port3: 

i. Go to Policy & Objects $>$ Firewall Policy. 

ii. Click Create New. 

iii. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>to_HQ1</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

iv. Click OK. 

e. Configure the static routes: 

i. Go to Network $>$ Static Routes. 

ii. Click Create New > IPv4 Static Route. 

iii. Configure the following settings for the default route to the remote VPN gateway: 

<table><tr><td>Destination</td><td>0.0.0.0/0.0.0.0</td></tr><tr><td>Gateway Address</td><td>10.0.1.2</td></tr><tr><td>Interface</td><td>port2</td></tr></table>

iv. Select OK. 

v. Repeat the first two steps for IPv6 Static Route and configure the following settings for the route to the remote protected network: 

<table><tr><td>Destination</td><td>2001:db8:d0c:4::/64</td></tr><tr><td>Interface</td><td>to_HQ1</td></tr></table>

vi. Select OK. 

vii. Repeat the first two steps for IPv6 Static Route and configure the following settings for the blackhole route: 

<table><tr><td>Destination</td><td>2001:db8:d0c:4::/64</td></tr><tr><td>Interface</td><td>Blackhole</td></tr><tr><td>Administrative Distance</td><td>254</td></tr></table>

viii. Select OK. 

# To configure the example in the CLI:

1. Configure the HQ1 FortiGate. 

a. Configure the IPv6 address on port2 and port3: 

```txt
config system interface  
edit port2  
set ip 10.0.0.1/24  
next  
edit port3  
config ipv6  
set ip6-address 2001:db8:d0c:4::e/64  
end  
next  
end 
```

b. Configure IPsec settings: 

```txt
config vpn ipsec phase1-interface edit "to_HQ2" set interface port2 set ip-version 4 set peertype any set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 10.0.1.1 set psksecret sample next end config vpn ipsec phase2-interface edit "to_HQ2" set phase1name "to_HQ2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type subnet6 set dst-addr-type subnet6 next end 
```

c. Configure the IPv6 firewall policy to allow IPv6 traffic between port3 to the IPsec interface: 

```tcl
config firewall policy  
edit 1  
set srcintf "port3"  
set dstintf "to_HQ2"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all" 
```

```tcl
next  
edit 2  
set srcintf "to_HQ2"  
set dstintf "port3"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
end 
```

d. Configure the static routes: 

```txt
config router static  
edit 1  
set gateway 10.0.0.2  
set device "port2"  
next  
end  
config router static6  
edit 1  
set dst 2001:db8:d0c:3::/64  
set device "to_HQ2"  
next  
edit 2  
set dst 2001:db8:d0c:3::/64  
set device blackhole  
set distance 254  
next  
end 
```

2. Configure the HQ2 FortiGate. 

a. Configure the IPv6 address on port2 and port3: 

```txt
config system interface  
edit port2  
set ip 10.0.1.1/24  
next  
edit port3  
config ipv6  
set ip6-address 2001:db8:d0c:3::e/64  
end  
next  
end 
```

b. Configure IPsec settings: 

```txt
config vpn ipsec phase1-interface edit "to_HQ1" set interface port2 
```

```txt
set ip-version 4   
set peertype any   
set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1   
set remote-gw 10.0.0.1   
set psksecret sample   
next   
end   
config vpn ipsec phase2-interface edit "to_HQ2" set phase1name "to_HQ1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type subnet6 set dst-addr-type subnet6 next   
end 
```

c. Configure the IPv6 firewall policy to allow IPv6 traffic between port3 to the IPsec interface: 

```tcl
config firewall policy  
edit 1  
set srcintf "port3"  
set dstintf "to_HQ1"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
edit 2  
set srcintf "to_HQ1"  
set dstintf "port3"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic "all"  
next  
end 
```

d. Configure the static routes: 

```tcl
config router static  
edit 1  
set gateway 10.0.1.2  
set device "port2"  
next  
end  
config router static6  
edit 1  
set dst 2001:db8:d0c:4::/64 
```

```txt
set device "to_HQ1"  
next  
edit 2  
set dst 2001:db8:d0c:4::/64  
set device blackhole  
set distance 254  
next  
end 
```

# Verification

The following commands are useful to check IPsec phase1/phase2 interface status: 

1. Run the diagnose vpn ike gateway list command on HQ1. The system should return the following: 

```txt
vd: root/0   
name: to_HQ2   
version: 1   
interface: port2 6   
addr: 10.0.0.1:500 -> 10.0.0.2:500   
tun_id: 10.0.0.2/::10.0.0.2   
remote_location: 0.0.0.0   
network-id: 0   
created: 576319s ago   
peer-id: 10.0.0.2   
peer-id-auth: no   
IKE SA: created 1/8 established 1/8 time 0/1127/9000 ms   
IPsec SA: created 1/7 established 1/7 time 0/5/10 ms id/spi: 8 c04ab0ead989f579/267813e164d4ec22 direction: initiator status: established 59710-59710s ago = 0ms proposal: aes128-sha256 key: 034a0c3bf3deb551-8d647af9b6f76578 lifetime/rekey: 86400/26389 DPD sent/recv: 0000044/0000047 peer-id: 10.0.0.2 
```

2. Run the diagnose vpn tunnel list command on HQ1. The system should return the following: 

list all ipsec tunnel in vd 0   
name=to_HQ2 ver=1 serial=1 10.0.0.1:0->10.0.0.2:0 tun_id=10.0.0.2 tun_id6 $\coloneqq$ :10.0.0.2 dst_ mtu=1500 dpd-link=on weight=1   
bound_if $=$ 6 lgwy $\equiv$ static/1 tun=intf mode $\equiv$ auto/1 encaps $\equiv$ none/552 options[0228] $\equiv$ npu frag-rfc run_ state $=$ 0 role $\equiv$ primary acceptTraffic $\equiv$ 1 overlay_id $=$ 0   
proxyid_num=1 child_num $\equiv$ 0 refcnt=4 ilast=27652 olast=27652 ad=/0   
stat: rxp=198 txp=192 rxb=15840 txb=15360   
dpd:mode $\equiv$ on-demand on $=$ 1 idle $= 20000\mathrm{ms}$ retry $=$ 3 count $=$ 0 seqno $= 68$ natt:mode $\equiv$ none draft $=$ 0 interval $=$ 0 remote_port $=$ 0   
fec: egress $=$ 0 ingress $=$ 0 

```txt
proxyid=to_HQ2 proto=0 sa=1 ref=2 serial=1  
src: 0::-FFFF:ffff:ffff:ffff:ffff:ffff:ffff:0  
dst: 0::-FFFF:ffff:ffff:ffff:ffff:ffff:ffff:0  
SA: ref=3 options=10202 type=00 soft=0 mtu=1438 expire=2709/0B replaywin=2048 seqno=d esn=0 replaywin_lastseq=000000c qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=42933/43200  
dec: spi=24fe1f3a esp=aes key=16 de482993279020176bb2709052ef0656 ah=sha1 key=20 b6fe007aa8e2c587762c4f9808321ae5e015dc0a  
enc: spi=5989a2d9 esp=aes key=16 438c8d60ae9ca8400138965ff90a1384 ah=sha1 key=20 a931ee4518c365dae630431b25edfe6d930e8075  
dec: pkts/bytes=22/1760, enc: pkts/bytes=24/2784  
npu_flag=00 npu_rgwy=10.0.0.2 npu_lgwy=10.0.0.1 npu_solid=0 dec_npuid=0 enc_npuid=0 
```

# Basic OSPFv3 example

In this example, three FortiGate devices are configured in an OSPF network. 

l 1st Floor FortiGate is the Designated Router (DR). It has the highest priority and the lowest IP address, to ensure that it becomes the DR. 

l 2nd Floor FortiGate is the Backup Designated Router (BDR). It has a high priority to ensure that it becomes the BDR. 

l Enterprise Core FortiGate is the Autonomous System Border Router (ASBR). It routes all traffic to the ISP BGP router for internet access. It redistributes routes from BGP and advertises a default route to its neighbors. It can allow different types of routes, learned outside of OSPF, to be used in OSPF. Different metrics can be assigned to these routes to make them more or less preferred than regular OSPF routes. Route maps could be used to further control what prefixes are advertised or received from the ISP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/14371748d5056d551929cae756215763a21b87c2d9e3e848117516891868750e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/905612b5d15ae9c9896cb35114c1a40e2d10e7b83aa6b86f55d37f6f97851c95.jpg)


Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. 

The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information. 

<table><tr><td>FortiGate</td><td>Interface</td><td>IP address</td></tr><tr><td rowspan="4">1st Floor FortiGate (DR)</td><td>loopback</td><td>1.1.1.1</td></tr><tr><td>port1</td><td>2001:db8:d0c:2::1/64</td></tr><tr><td>port2</td><td>2001:db8:d0c:1::2/64</td></tr><tr><td>port3</td><td>2001:db8:d0c:4::1/64</td></tr><tr><td rowspan="4">2nd Floor FortiGate (BDR)</td><td>loopback</td><td>2.2.2.2</td></tr><tr><td>port1</td><td>2001:db8:d0c:2::2/64</td></tr><tr><td>port2</td><td>2001:db8:d0c:3::2/64</td></tr><tr><td>port3</td><td>2001:db8:d0c:5::1/64</td></tr><tr><td rowspan="4">Enterprise Core FortiGate (ASBR)</td><td>loopback</td><td>13.13.13.13</td></tr><tr><td>port1</td><td>2001:db8:d0c:1::1/64</td></tr><tr><td>port2</td><td>2001:db8:d0c:3::1/64</td></tr><tr><td>port3</td><td>2001:db8:d0c:6::1/64</td></tr></table>

l Firewall policies are already configured to allow unfiltered traffic in both directions between all of the connected interfaces. 

l The interfaces are already configured. The cost for all of the interfaces is left at 0. 

l The OSPF network belongs to Area 0, and is not connected to any other OSPF networks. All of the routers are part of the backbone 0.0.0.0 area, so no inter-area communications are needed. 

l Enterprise Core FortiGate redistributes BGP routes into the OSPF AS and peers with the ISP BGP Router over eBGP. For information about configuring BGP, see Basic IPv6 BGP example on page 899. 

l The ISP IPv6 address is 2001:db8:d0c:6::2/64. 

# 1st Floor FortiGate


To configure 1st Floor FortiGate in the CLI:


```txt
config router ospf6  
set router-id 1.1.1.1  
config area  
edit 0.0.0.0  
next  
end  
config ospf6-interface  
edit "1st-Floor-FortiGate-Internal-DR"  
set interface "port1"  
set priority 255  
set dead-interval 40  
set hello-interval 10  
next  
edit "1st-Floor-FortiGate-External"  
set interface "port2" 
```

```txt
set dead-interval 40 set hello-interval 10 next end edit "1st-Floor-FortiGate-Internal" set interface "port3" set dead-interval 40 set hello-interval 10 next end 
```

# 2nd Floor FortiGate


To configure 2nd Floor FortiGate in the CLI:


```txt
config router ospf6 set router-id 2.2.2.2 config area edit 0.0.0.0 next end config ospf6-interface edit "2nd-Floor-FortiGate-Internal" set interface "port1" set priority 250 set dead-interval 40 set hello-interval 10 next edit "2nd-Floor-FortiGate-External" set interface "port2" set dead-interval 40 set hello-interval 10 next end edit "2nd-Floor-FortiGate-Internal1" set interface "port3" set dead-interval 40 set hello-interval 10 next end 
```

# Enterprise Core FortiGate


To configure Enterprise Core FortiGate in the CLI:


```txt
config router ospf6 set default-information-originate enable set router-id 13.13.13.13 config area edit 0.0.0.0 
```

```txt
next   
end   
config ospf6-interface edit "Enterprise-Core-FortiGate-Internal" set interface "port1" set dead-interval 40 set hello-interval 10 next edit "Enterprise-Core-FortiGate-Internal2" set interface "port2" set dead-interval 40 set hello-interval 10 next   
end   
config redistribute "bgp" set status enable   
end 
```

# Testing and configuration

Both the network connectivity and OSPF routing are tested. When a link goes down, routes should converge as expected. 

# 1. Working state

l Enterprise Core FortiGate: 

```batch
get router info6 ospf neighbor OSPFv3 Process (root) Neighbor ID Pri State Dead Time Interface 1.1.1.1 1 Full/Backup 00:00:38 port1 2.2.2.2 1 Full/Backup 00:00:32 port2 
```

```txt
get router info6 ospf status   
Routing Process "OSPFv3 (root)" with ID 13.13.13.13   
Process uptime is 28 minutes   
Do not support Restarting   
This router is an ASBR (injecting external routing information)   
SPF schedule delay 5 secs, Hold time between SPFs 10 secs   
Minimum LSA interval 5 secs, Minimum LSA arrival 1 secs   
Number of incoming current DD exchange neighbors 0/5   
Number of outgoing current DD exchange neighbors 0/5   
Number of external LSA 0. Checksum Sum 0x0000   
Number of AS-Scoped Unknown LSA 0   
Number of LSA originated 14   
Number of LSA received 187   
Number of areas in this router is 1 Area BACKBONE(0) Number of interfaces in this area is 2(2) SPF algorithm executed 36 times 
```

```txt
Number of LSA 9. Checksum Sum 0x2DB91  
Number of Unknown LSA 
```

get router info6 routing-table   
IPv6 Routing Table   
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, B - BGP, V - BGP VPNv6 \* - candidate default   
Timers: Uptime   
Routing table for VRF=0   
B\*: $/ / 0$ [20/0] via fe80::20c:29ff:febc:eec2, port3, 00:02:56, [1024/0] C ::1/128 via :, root, 00:17:23   
B 64:ff9b::/96 [20/0] via fe80::20c:29ff:febc:eec2, port3, 00:02:56, [1024/0] C 2001:db8:d0c:1:/64 via :, port1, 00:17:23   
O 2001:db8:d0c:2:/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:16:36, [1024/0] [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:16:36, [1024/0]   
C 2001:db8:d0c:3:/64 via :, port2, 00:17:23   
O 2001:db8:d0c:4:/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:16:36, [1024/0]   
O 2001:db8:d0c:5:/64 [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:16:52, [1024/0]   
C 2001:db8:d0c:6:/64 via :, port3, 00:17:23 


l 2nd Floor FortiGate:


```txt
get router info6 ospf neighbor OSPFv3 Process (root) Neighbor ID Pri State Dead Time Interface 1.1.1.1 255 Full/DR 00:00:35 port1 13.13.13.13 1 Full/DR 00:00:31 port2 
```

```txt
get router info6 ospf status   
Routing Process "OSPFv3 (root)" with ID 2.2.2.2   
Process is not up   
SPF schedule delay 5 secs, Hold time between SPFs 10 secs   
Minimum LSA interval 5 secs, Minimum LSA arrival 1 secs   
Number of incoming current DD exchange neighbors 0/5   
Number of outgoing current DD exchange neighbors 0/5   
Number of external LSA 0. Checksum Sum 0x0000   
Number of AS-Scoped Unknown LSA 0   
Number of LSA originated 19   
Number of LSA received 157   
Number of areas in this router is 1 Area BACKBONE(0) Number of interfaces in this area is 2(2) 
```

```txt
SPF algorithm executed 32 times  
Number of LSA 9. Checksum Sum 0x2D793  
Number of Unknown LSA 
```

```txt
get router info6 routing-table   
IPv6 Routing Table   
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, B - BGP \* - candidate default   
Timers: Uptime   
0\*E2 ::/0 [110/10] via fe80::20c:29ff:fefc:185e, port2, 00:00:37 C ::1/128 via :, root, 00:15:47   
O E2 64:ff9b::/96 [110/10] via fe80::20c:29ff:fefc:185e, port2, 00:00:37 O 2001:db8:d0c:1::/64 [110/2] via fe80::20c:29ff:fe4d:f815, port1, 00:14:10 [110/2] via fe80::20c:29ff:fefc:185e, port2, 00:14:10 C 2001:db8:d0c:2::/64 via :, port1, 00:15:47 C 2001:db8:d0c:3::/64 via :, port2, 00:15:47 O 2001:db8:d0c:4::/64 [110/2] via fe80::20c:29ff:fe4d:f815, port1, 00:14:36 C 2001:db8:d0c:5::/64 via :, port3, 00:15:47 C fe80::/64 via :, port8, 00:15:47 
```

The default route advertised by Enterprise Core FortiGate using default-information-originate is considered an OSPF E2 route. Other routes redistributed from BGP are also E2 routes. 

l 1st Floor FortiGate: 

```txt
get router info6 ospf neighbor OSPFv3 Process (root) Neighbor ID Pri State Dead Time Interface 2.2.2.2 250 Full/Backup 00:00:33 port1 13.13.13.13 1 Full/DR 00:00:31 port2 
```

```txt
get router info6 ospf status   
Routing Process "OSPFv3 (root)" with ID 1.1.1.1   
Process uptime is 38 minutes   
SPF schedule delay 5 secs, Hold time between SPFs 10 secs   
Minimum LSA interval 5 secs, Minimum LSA arrival 1 secs   
Number of incoming current DD exchange neighbors 0/5   
Number of outgoing current DD exchange neighbors 0/5   
Number of external LSA 0. Checksum Sum 0x0000   
Number of AS-Scoped Unknown LSA 0   
Number of LSA originated 21   
Number of LSA received 95   
Number of areas in this router is 1 Area BACKBONE(0) Number of interfaces in this area is 2(2) SPF algorithm executed 30 times 
```

```txt
Number of LSA 9. Checksum Sum 0x2D793  
Number of Unknown LSA 0 
```

get router info6 routing-table   
IPv6 Routing Table   
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, B - BGP \* - candidate default   
Timers: Uptime   
Routing table for VRF $= 0$ O\*E2 ::/0 [110/10] via fe80::20c:29ff:fefc:1854, port2, 00:00:12 C ::1/128 via :, root, 00:15:10   
O E2 64:ff9b::/96 [110/10] via fe80::20c:29ff:fefc:1854, port2, 00:00:12 C 2001:db8:d0c:1:/64 via :, port2, 00:15:10 C 2001:db8:d0c:2:/64 via :, port1, 00:15:10   
O 2001:db8:d0c:3:/64 [110/2] via fe80::20c:29ff:fe6b:b2bf, port1, 00:13:45 [110/2] via fe80::20c:29ff:fefc:1854, port2, 00:13:45 C 2001:db8:d0c:4:/64 via :, port3, 00:15:10   
O 2001:db8:d0c:5:/64 [110/2] via fe80::20c:29ff:fe6b:b2bf, port1, 00:14:20 C fe80::/64 via :, port3, 00:15:10 

# 2. Link down state

If port1 is disconnected on Enterprise Core FortiGate: 

l Enterprise Core FortiGate: 

```txt
# get router info6 routing-table   
IPv6 Routing Table   
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, B - BGP, V - BGP VPNv6 \* - candidate default   
Timers: Uptime   
Routing table for VRF=0   
B\*::/0 [20/0] via fe80::20c:29ff:febc:eec2, port3, 00:30:38, [1024/0] C ::1/128 via :, root, 01:29:46   
B 64:ff9b::/96 [20/0] via fe80::20c:29ff:febc:eec2, port3, 00:30:38, [1024/0]   
O 2001:db8:d0c:1::/ 64 [110/3] via fe80::20c:29ff:fe6b:b2c9, port2, 00:00:01, [1024/0]   
O 2001:db8:d0c:2::/64 [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:02:57, [1024/0]   
C 2001:db8:d0c:3::/64 via :, port2, 01:29:46   
O 2001:db8:d0c:4::/64 [110/3] via fe80::20c:29ff:fe6b:b2c9, port2, 00:02:24, 
```

```txt
[1024/0]  
0 2001:db8:d0c:5::/64 [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:36:14, [1024/0]  
C 2001:db8:d0c:6::/64 via ::, port3, 01:29:46 
```

l 2nd Floor FortiGate: 

```txt
get router info6 routing-table   
IPv6 Routing Table   
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, B - BGP \* - candidate default   
Timers: Uptime   
O\*E2 ::/0 [110/10] via fe80::20c:29ff:fefc:185e, port2, 00:28:38 C ::1/128 via :, root, 01:28:29   
O E2 64:ff9b::/96 [110/10] via fe80::20c:29ff:fefc:185e, port2, 00:28:38F O 2001:db8:d0c:1::/64 [110/2] via fe80::20c:29ff:fe4d:f815, port1, 00:00:27 C 2001:db8:d0c:2::/64 via :, port1, 01:28:29 C 2001:db8:d0c:3::/64 via :, port2, 01:28:29   
O 2001:db8:d0c:4::/64 [110/2] via fe80::20c:29ff:fe4d:f815, port1, 00:34:12 C 2001:db8:d0c:5::/64 via :, port3, 01:28:29 C fe80::/64 via :, port8, 01:28:29 
```

l 1st Floor FortiGate: 

```txt
get router info6 routing-table   
IPv6 Routing Table   
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, B - BGP \* - candidate default   
Timers: Uptime   
Routing table for VRF=0   
O\*E2 ::/0 [110/10] via fe80::20c:29ff:fe6b:b2bf, port1, 00:00:55 C ::1/128 via :, root, 01:28:14   
O E2 64:ff9b::/96 [110/10] via fe80::20c:29ff:fe6b:b2bf, port1, 00:00:55 C 2001:db8:d0c:1::/64 via :, port2, 01:28:14 C 2001:db8:d0c:2::/64 via :, port1, 01:28:14   
O 2001:db8:d0c:3::/64 [110/2] via fe80::20c:29ff:fe6b:b2bf, port1, 00:00:56 C 2001:db8:d0c:4::/64 via :, port3, 01:28:14   
O 2001:db8:d0c:5::/64 [110/2] via fe80::20c:29ff:fe6b:b2bf, port1, 00:33:59 C fe80::/64 via :, port3, 01:28:14 
```

# Basic IPv6 BGP example

In this example, Enterprise Core FortiGate peers with the ISP BGP Router over eBGP to receive a default route. 

# Topology

The following topology is used for this example: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/0703ea87126c1758fd5646b21c20df41adb68ece9ea91f4ca3b5fe7184763815.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/edc8a4af405d008bcd910e039a7bd03b3fc28dd9131387f040447ea58283d84a.jpg)


Please note that the IPv6 addresses used in this example are for illustrative purposes only and should not be used in your environment. 

The 2001:db8::/32 prefix is a special IPv6 prefix designated for use in documentation examples. See RFC 3849 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/312bfe55-21d4-4b64-8972-596fb003f78b/ce3793570dc78bb8fbdaa7e1bd4fe3961a51804cbb795182ea13390b78c51689.jpg)


Please note that the Autonomous System Numbers (ASN) used in this example are reserved for documentation use only and should not be used in your environment. See RFC 5398 for more information. 

# To configure BGP on the Enterprise Core FortiGate in the GUI:

1. Go to Network > BGP. 

2. Set Local AS to 64511. 

3. Set Router ID to 13.13.13.13. 

4. In the Neighbors table, click Create New and set the following: 

<table><tr><td>IP</td><td>2001:db8:d0c:6::2</td></tr><tr><td>Remote AS</td><td>64510</td></tr></table>

5. Click OK. 

6. Under IPv6 Networks, set IP/Netmask to 2001:db8:d0c:6::/64. 

7. Click Apply. 

# To configure BGP on the Enterprise Core FortiGate in the CLI:

<table><tr><td>config router bgp
set as 64511</td></tr></table>

```txt
set router-id 13.13.13.13  
config neighbor  
edit "2001:db8:d0c:6::2"  
set remote-as 64510  
next  
end  
config network6  
edit 1  
set prefix6 2001:db8:d0c:6::/64  
next  
end 
```

# Testing the configuration


To verify the status of the neighbors:


```txt
# get router info6 bgp neighbors  
VRF 0 neighbor table:  
BGP neighbor is 2001:db8:d0c:6::2, remote AS 64510, local AS 64511, external link  
BGP version 4, remote router ID 1.1.1.2  
BGP state = Established, up for 02:43:35  
Last read 00:00:14, hold time is 180, keepalive interval is 60 seconds  
Configured hold time is 180, keepalive interval is 60 seconds  
Neighbor capabilities:  
    Route refresh: advertised and received (old and new)  
    Address family IPv4 Unicast: advertised and received  
    Address family VPNv4 Unicast: advertised and received  
    Address family IPv6 Unicast: advertised and received  
    Address family L2VPN EVPN: advertised and received  
    Received 263 messages, 0 notifications, 0 in queue  
    Sent 260 messages, 1 notifications, 0 in queue  
    Route refresh request: received 0, sent 0  
    NLRI treated as withdraw: 0  
    Minimum time between advertisement runs is 30 seconds  
For address family: IPv4 Unicast  
BGP table version 1, neighbor version 0  
Index 1, Offset 0, Mask 0x2  
Community attribute sent to this neighbor (both)  
0 accepted prefixes, 0 prefixes in rib  
0 announced prefixes  
For address family: VPNv4 Unicast  
BGP table version 1, neighbor version 0  
Index 1, Offset 0, Mask 0x2  
Community attribute sent to this neighbor (both)  
0 accepted prefixes, 0 prefixes in rib  
0 announced prefixes  
For address family: IPv6 Unicast 
```