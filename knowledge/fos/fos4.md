```txt
BGP table version 3, neighbor version 2
Index 1, Offset 0, Mask 0x2
Community attribute sent to this neighbor (both)
3 accepted prefixes, 3 prefixes in rib
1 announced prefixes
For address family: L2VPN EVPN
BGP table version 1, neighbor version 1
Index 1, Offset 0, Mask 0x2
Community attribute sent to this neighbor (both)
0 accepted prefixes, 0 prefixes in rib
0 announced prefixes
Connections established 2; dropped 1
Local host: 2001:db8:d0c:6::1, Local port: 179
Foreign host: 2001:db8:d0c:6::2, Foreign port: 16500
Egress interface: 9
Nexthop: 13.13.13.13
Nexthop interface: port3
Nexthop global: 2001:db8:d0c:6::1
Nexthop local: fe80::20c:29ff:fefc:1868
BGP connection: shared network
Last Reset: 02:43:42, due to BGP Notification sent
Notification Error Message: (CeaseUnspecified Error Subcode) 
```

# To verify the networks learned from neighbors or a specific network:

```markdown
# get router info6 bgp network  
VRF 0 BGP table version is 3, local router ID is 13.13.13.13  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal, S Stale  
Origin codes: i - IGP, e - EGP, ? - incomplete  
Network Next Hop Metric LocPrf Weight RouteTag Path  
*> ::/0 2001:db8:d0c:6::2(fe80::20c:29ff:febc:eec2)  
0 0 0 64510 ? <-/-1>  
*> 64:ff9b::/96 2001:db8:d0c:6::2(fe80::20c:29ff:febc:eec2)  
0 0 0 64510 ? <-/-1>  
* 2001:db8:d0c:6::/64  
2001:db8:d0c:6::2(fe80::20c:29ff:febc:eec2)  
0 0 0 64510 i <-/->  
*> 100 32768 0 i <-/-1>  
Total number of prefixes 3 
```

# To verify the routing table:

```txt
get router info6 routing-table   
IPv6 Routing Table   
Codes: K - kernel route, C - connected, S - static, R - RIP, O - OSPF, IA - OSPF inter area 
```

```txt
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, B - BGP, V - BGP VPNv6  
* - candidate default  
Timers: Uptime  
Routing table for VRF=0  
B* ::/0 [20/0] via fe80::20c:29ff:febc:eec2, port3, 02:45:56, [1024/0]  
C ::1/128 via :, root, 03:45:04  
B 64:ff9b::/96 [20/0] via fe80::20c:29ff:febc:eec2, port3, 02:45:56, [1024/0]  
C 2001:db8:d0c:1::/64 via :, port1, 00:33:21  
O 2001:db8:d0c:2::/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:33:04, [1024/0]  
[110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 00:33:04, [1024/0]  
C 2001:db8:d0c:3::/64 via :, port2, 03:45:04  
O 2001:db8:d0c:4::/64 [110/2] via fe80::20c:29ff:fe4d:f81f, port1, 00:33:04, [1024/0]  
O 2001:db8:d0c:5::/64 [110/2] via fe80::20c:29ff:fe6b:b2c9, port2, 02:51:32, [1024/0]  
C 2001:db8:d0c:6::/64 via :, port3, 03:45:04 
```

# NPTv6 protocol for IPv6 address translation example

FortiOS adds partial support of the Network Prefix Translation (NPTv6) protocol in RFC6296 for IPv6 address translation, ensuring end-to-end connectivity, address independence, and 1:1 address mapping. It allows the use of private IPv6 addresses internally while translating them to globally routable IPv6 addresses when communicating with external networks. It operates at the prefix level by translating the network, prefix portion of an IPv6 address while leaving the host information unchanged. This enhances network scalability and facilitates efficient IPv6 network management. 

A new NPTv6 type IP pool is introduced which allows an internal prefix of an IPv6 address to be translated to an external prefix. This enables administrators the freedom to use any internal prefix, but efficiently translate these to the prefix provided by their provider that can be routed globally. 

# To configure NPTv6 in the CLI:

```txt
config firewall1 ippool6 edit <IPv6 IP pool name> set type nptv6 set internal-prefix <internal NPTv6 prefix length> set external-prefix <external NPTv6 prefix length> next end 
```

# To configure NPTv6 in the GUI:

1. Go to Policy & Objects $>$ IP Pools. 

2. Go to the IPv6 IP Pool tab. 

3. Click Create new. 

4. Configure the IP pool: 

a. Enter a Name. 

b. Set the Type to NPTv6. 

c. Enter the Internal prefix and External prefix. 

d. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/af6bf6f16c29e9a0815d2572ae437120c0fc8e016832825acf544f50171f57ae.jpg)


# How NPTv6 works

NPTv6 works on the principle that network translation is accomplished using a stateless approach, and that it is checksum-neutral at the transport layer. For instance, at the TCP layer, TCP checksums should remain unchanged even after the IP address has been translated. 

In brief, TCP checksum is calculated based on a pseudo-header that includes the source and destination IP address. When the source address is translated, it needs to be done in a way that offsets the change to keep the checksum unchanged. This can be accomplished with the following rules: 

l For an IPv6 with prefix length of 48-bit or shorter, a 16-bit adjustment can be made on the 4th word (4th hextat) of the IPv6 address which is the subnet field. 

l For an IPv6 with prefix length greater than 48-bit, a 16-bit adjustment can be made on the 5th, 6th, 7th or 8th word of the IPv6 address. 

For example, to translate from an internal prefix of fc00:1::/48 to an external prefix of 2003:db8:1::/48, an “adjustment” of 0xce45 has to be made in the 5th word, by adding 0xce45 to the 16-bit subnet field. 

Therefore, the internal address fc00:1::1/48 becomes 2003:db8:1:ce45::1/48. 

For more information, see section RFC6296 Section 3 – NPTv6 Algorithmic Specification. 

# Example

In the following example, an NPTv6 pool will be created and applied to the firewall policy. The packet IPv6 address translation will then be verifeid. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/3698cd69cd32990450b07a016c9c3bb18db2014448b8d75d3ae7217af48b1b6c.jpg)


# To configure the NPTv6 IP pool:

1. Configure the NPTv6 IP pool and prefix length: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/1d08a73f4fc2417a526d29a5cbb9db4f29634ca8e3d8dfa70b9fe7eefd7d373a.jpg)


The internal and external prefix must be the same length. 

```batch
config firewall1 ippool6 edit "NPTv6-ippool6-1" set type nptv6 set internal-prefix 2000:10:1:100::/64 set external-prefix 2000:172:16:200::/64 next end 
```

2. Apply the IP pool in the firewall policy: 

```txt
config firewall policy edit 2 set name "NPTv6_policy6-1" set srcintf "port2" set dstintf "port1" set action accept set srcaddr6 "all" set dstaddr6 "all" set schedule "always" set service "ALL" set logtraffic all set nat enable set ippool enable set poolname6 "NPTv6-ippool6-1" next end 
```

# To verify the address translation:

1. Start an ICMP ping from 2000:10:1:100::41 to 2000:172:16:200::155. 

2. Identify the 16-bit subnet field adjustment that is calculated according to the algorithm specified by RFC6296: 

diagnose firewall iprobe6 list 100004   
policy id:2,group:00100004,uuid_idx=8162 action:accept,schedule:always cos_fwd $= 255$ cos_rev $= 255$ flag(08050109):log redir nat master use_src pol stats flag2(00004000):resolve_sso flag3(0000080):best-route shapers:/per_ip $\equiv$ sub_groups:av 00004e20 auth 0000000 split 0000000 misc 0000000 app_list:O ips_view:O 

vdom_id:0   
zone_from(1):8   
zone_to(1):7   
address_src(1): all uuididx=8045   
address.dst(1): all uuididx=8045   
service(1): [0:0x0:0/(0,65535)->(0,65535)] helper:auto   
nat(0):   
nat_64(0):   
nptv6(1): 2000:10:1:100::/64->2000:172:16:200::/64 adjust $\equiv$ FD88 

3. Verify the session table. The translated IP address shows 2000:172:16:200:fd88::41 after applying the external prefix and the adjustment. 

```ini
# diagnose sys session6 list  
session6 info: proto=58 proto_state=00 duration=15 expire=45 timeout=0 refresh_dir=both  
flags=00000000 sockport=0 socktype=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cost=0/0  
state=log may_dirty npu  
statistic(bytes/packets/allow_err): org=1096/2/0 reply=1096/2/0 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
org->sink: org pre->post, reply pre->post dev=8->7/7->8  
hook=post dir=org act=snat 2000:10:1:100::41:15308->2000:172:16:200::155:128  
(2000:172:16:200:fd88::41:15308)  
hook=pre dir-reply act=dnat 2000:172:16:200::155:15308->2000:172:16:200:fd88::41:129  
(2000:10:1:100::41:15308)  
misc=0 policy_id=2 pol_uuididx=8162 auth_info=0 chk_client_info=0 vd=0  
serial=0000b86 tos=ff/ff ips_view=0 app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00c00 ofld-0 ofld-R  
npu info: flag=0x81/0x81, offload=9/9, ips_offload=0/0, epid=128/129, ipid=129/128,  
vlan=0x00c/0x0c0  
vlifid=129/128, vtag_in=0x00c/0x0c0 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=4/7, ha_  
divert=0/0  
total session6: 1 
```

4. Take a sniffer trace. The IP address also shows 2000:172:16:200:fd88::41. 

```txt
# diagnose sniffer packet any icmp6 4
interfaces=[any]
filters=[icmp6]
6.712522 port2 in 2000:10:1:100::41 -> 2000:172:16:200::155: icmp6: echo request seq 1
[flowlabel 0xc6f01]
6.712555 port1 out 2000:172:16:200:fd88::41 -> 2000:172:16:200::155: icmp6: echo request seq 1
[flowlabel 0xc6f01]
6.712706 port1 in 2000:172:16:200::155 -> 2000:172:16:200:fd88::41: icmp6: echo reply seq 1 
```

```txt
[flowlabel 0xa0b59]  
6.712718 port2 out 2000:172:16:200::155 -> 2000:10:1:100::41: icmp6: echo reply seq 1  
[flowlabel 0xa0b59]  
7.721168 port2 in 2000:10:1:100::41 -> 2000:172:16:200::155: icmp6: echo request seq 2  
[flowlabel 0xc6f01]  
7.721181 port1 out 2000:172:16:200:fd88::41 -> 2000:172:16:200::155: icmp6: echo request seq 2  
[flowlabel 0xc6f01]  
7.721347 port1 in 2000:172:16:200::155 -> 2000:172:16:200:fd88::41: icmp6: echo reply seq 2  
[flowlabel 0xa0b59]  
7.721355 port2 out 2000:172:16:200::155 -> 2000:10:1:100::41: icmp6: echo reply seq 2  
[flowlabel 0xa0b59]  
^C  
8 packets received by filter  
0 packets dropped by kernel 
```

The IPv6 prefix and subnet fields have been translated but the host field remains unchanged. 

# Enhancing SIP reliability in 464XLAT environments

FortiGate can now disable IP address translation within the SIP payload in 464XLAT environments as needed. This ensures SIP packets with IPv4 information reach user equipment without translation, which addresses an issue where the customer-side translator (CLAT) component does not revert the IPv6 address to IPv4 within the SIP header and body, which leads to RTP connection issues in 464XLAT environments. By preventing unnecessary translation, FortiGate ensures seamless communication and robust connectivity to improve the reliability of SIP-based services in complex network scenarios. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/2ee44a2ba3574a4d794793da0b93af3e36c720ff7163c13b0da1fa0298ec9fd7.jpg)


FortiGate only uses this feature as needed. A flag is added to each voip_session_ stream, and FortiGate uses the flag and other information to identify 464XLAT environments. When a client initiates SIP traffic to a server, such as a REGISTER request to a server, and if the VOIP daemon detects an IPv6 layer address, but the SIP payload header contains an IPv4 address, the payload is identified as for a 464XLAT environment, and FortiGate stops NAT46 on the SIP payload. 

# Scope and limitations

Only one TCP connection is used between each SIP client and the SIP server, and the TCP connection remains up (in other words, doesn't tear down). 

All SIP traffic between each SIP client and the SIP server must use the same TCP connection. 

Because of the above requirements, SIP pinhole is not created. 

The SIP server must offer its own IP address. The twin case for hnt_464xlat is not supported. 

Only SIP/TCP-5060 is supported, and session-helper must be configured: 

```tcl
config system session-helper  
edit 13  
set name sip  
set protocol 6  
set port 5060 
```

next end 

# Example

The example uses the following topology: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/65d62126c4d4830d0fd5a34edd62f615ef0a61414a57d0caef7be48b8c109aec.jpg)


1. The CLAT component run insides the user equipment (UE) and performs a one-to-one (IPv4 to IPv6) stateless translation. The CLAT component translates traffic with an IPv4 destination to IPv6. While the IPv4 address is converted to IPv6 in the IP header, the IP information within the payload, including the SIP header and body, remains unchanged (IPv4). 

2. FortiGate as PLAT performs many-to-one (IPv6 to IPv4) stateful translation to translate the IP address within the IP header from IPv6 to IPv4. Furthermore, SIP-ALG modifies the IP address within the payload in the SIP header and body by substituting the IPv4 address with a publicly NATed IP address. 

3. For traffic returning from SIP server, FortiGate stops NAT46 on the SIP payload and only translates the IPv4 addresses in the IP header into an IPv6 address. Thus, the IP address contained within the SIP header and body remains IPv4, which the user equipment can recognize, and RTP connections can be successfully established. 

4. The packet reaches UE, and the CLAT component translates the IP address of the IP header from IPv6 to IPv4. The CLAT component does not function as an ALG and does not modify the IP address within the SIP header and body. 

5. The UE receives the packet but cannot establish RTP connection with the IPv6 destination. 

# To check the SIP calls when phone A (10.1.100.11) and phone B (172.16.200.33) are registering to the SIP server (172.16.200.44):

1. View the SIP proxy SIP calls: 

```txt
# diagnose sys sip-proxy calls  
sip calls  
vdom 1 (vdom1) vrf 0 call 7fc9eb265000  
call-id: QFwxzc1FTIYZQJsQZW3-kKofMxJUcxaB  
txn 7fc9eb250e00 (REGISTER)  
cseq 49308 dir 0 state 5 status 200 expiry 903 HA 0  
i_session: 7fc9eb250000 r_session: 7fc9eb250000  
register: present  
from: sip:1001@172.16.200.44  
to: sip:1001@172.16.200.44  
src: [2000:1:1:1::1:6e0c]:49555  
dst: 172.16.200.44:5060  
vdom 1 (vdom1) vrf 0 call 7fc9eb265000  
call-id: QFwxzc1FTIYZQJsQZW3-kKofMxJUcxaB  
txn 7fc9eb250700 (REGISTER)  
cseq 49307 dir 0 state 7 status 401 expiry 23 HA 0  
i_session: 7fc9eb250000 r_session: 7fc9eb250000  
register: present  
from: sip:1001@172.16.200.44  
to: sip:1001@172.16.200.44  
src: [2000:1:1:1::1::6e0c]:49555  
dst: 172.16.200.44:5060 
```

# To check the SIP calls and session lists when phone A (10.1.100.1) is calling phone B (172.16.200.33):

1. View the SIP proxy SIP calls: 

```txt
diagnose sys sip-proxy calls   
sip calls vdom 1 (vdom1) vrf 0 call 7fc9eb265100 call-id: mNcOPU8ul76A1ihupFMNU78kePJYEfr3 txn 7fc9eb251c00 (INVITE) cseq 102 dir 1 state 11 status 200 expiry 297 HA 0 i_session: 7fc9eb250000 r_session: 7fc9eb250000 register: not-present from: sip:1003@172.16.200.44 to: sip:1001@172.16.200.44 src: 172.16.200.44:5060 dst: [2000:1:1:1::1:6e0c]:49555   
vdom 1 (vdom1) vrf 0 call 7fc9eb265100 call-id: mNcOPU8ul76A1ihupFMNU78kePJYEfr3 txn 7fc9eb250700 (INVITE) cseq 22155 dir 0 state 11 status 200 expiry 296 HA 0 i_session: 7fc9eb250000 r_session: 7fc9eb250000 register: not-present 
```

```txt
from: sip:1001@172.16.200.44  
to: sip:1003@172.16.200.44  
src: [2000:1:1:1::1:6e0c]:49555  
dst: 172.16.200.44:5060  
vdom 1 (vdom1) vrf 0 call 7fc9eb265100  
call-id: mNcOPU8ul76A1ihupFMNU78kePJYEfr3  
txn 7fc9eb251500 (INVITE)  
cseq 22154 dir 0 state 11 status 200 expiry 296 HA 0  
i_session: 7fc9eb250000 r_session: 7fc9eb250000  
register: not-present  
from: sip:1001@172.16.200.44  
to: sip:1003@172.16.200.44  
src: [2000:1:1:1::1:6e0c]:49555  
dst: 172.16.200.44:5060  
vdom 1(vdom1) vrf 0 call 7fc9eb265000  
call-id: QFwxzc1FTIYZQJsQZW3-kKofMxJUcxaB  
txn 7fc9eb250e00 (REGISTER)  
cseq 49308 dir 0 state 5 status 200 expiry 871 HA 0  
i_session: 7fc9eb250000 r_session: 7fc9eb250000  
register: present  
from: sip:1001@172.16.200.44  
to: sip:1001@172.16.200.44  
src: [2000:1:1:1::1:6e0c]:49555  
dst: 172.16.200.44:5060 
```


2. View the IPv6 session list:


```txt
# diagnose sys session6 list
...
orgin->sink: org pre->post, reply pre->post dev=34->43/43->34
hook=pre dir=org act=dnat 2000:1:1:1::1:6e0c:34143->2000:172:16:200::44:5060
(2000:172:16:200::44:5060)
hook=post dir=reply act=snat 2000:172:16:200::44:5060->2000:1:1:1::1:6e0c:34143
(2000:172:16:200::44:5060)
peer=172.16.200.6:34143->172.16.200.44:5060 naf=1
hook=pre dir=org act=noop 172.16.200.6:34143->172.16.200.44:5060(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.44:5060->172.16.200.6:34143(0.0.0.0:0)
...
orgin->sink: org pre->post, reply pre->post dev=34->43/43->0
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:9117->2000:172:16:200::44:64446(::::0)
hook=pre dir=reply act=noop 2000:172:16:200::44:64446->2000:1:1:1::1:6e0c:9117(::::0)
peer=172.16.200.6:64444->172.16.200.44:18764 naf=1
hook=pre dir=org act=noop 172.16.200.6:64444->172.16.200.44:18764(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.44:18764->172.16.200.6:64444(0.0.0.0:0)
...
orgin->sink: org pre->post, reply pre->post dev=34->43/43->34
hook=pre dir=org act=dnat 2000:1:1:1::1:6e0c:9117->2000:172:16:200::33:64448
(2000:172:16:200::33:64448)
hook=post dir=reply act=snat 2000:172:16:200::33:64448->2000:1:1:1::1:6e0c:9117
(2000:172:16:200::33:64448)
peer=172.16.200.6:9117->172.16.200.33:64448 naf=1 
```

```txt
hook=pre dir=org act=noop 172.16.200.6:9117->172.16.200.33:64448(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.33:64448->172.16.200.6:9117(0.0.0.0:0)
...
origin->sink: org pre->post, reply pre->post dev=34->43/43->34
hook=post dir=org act=noop 2000:1:1::1:6e0c:9118->2000:172:16:200::44:64447(::::0)
hook=pre dir=reply act=noop 2000:172:16:200::44:64447->2000:1:1::1::1:6e0c:9118(::::0)
peer=172.16.200.6:64445->172.16.200.44:18765 naf=1
hook=pre dir=org act=noop 172.16.200.6:64445->172.16.200.44:18765(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.44:18765->172.16.200.6:64445(0.0.0.0:0)
...
origin->sink: org pre->post, reply pre->post dev=34->43/43->34
hook=pre dir=org act=dnat 2000:1:1::1:6e0c:9118->2000:172:16:200::33:64449
(2000:172:16:200::33:64449)
hook=post dir=reply act=snat 2000:172:16:200::33:64449->2000:1:1::1::1:6e0c:9118
(2000:172:16:200::33:64449)
peer=172.16.200.6:9118->172.16.200.33:64449 naf=1
hook=pre dir=org act=noop 172.16.200.6:9118->172.16.200.33:64449(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.33:64449->172.16.200.6:9118(0.0.0.0:0)
... 
```

# 3. View the IPv6 expectation session list:

```txt
# diagnose sys session6 list expectation
...
...
origin->sink: org pre->post, reply pre->post dev=34->0/43->0
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:0->2000:172:16:200::44:64448(::::0)
peer=172.16.200.6:64444->172.16.200.33:4000 naf=1
...
origin->sink: org pre->post, reply pre->post dev=34->0/43->0
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:0->2000:172:16:200::44:64448(::::0)
peer=172.16.200.6;64444->172.16.200.33:4000 naf=1
...
origin->sink: org pre->post, reply pre->post dev=34->0/43->0
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:0->2000:172:16:20o::44:64449(::::0)
peer=172.16.200.6;64445->172.16.200.33:4001 naf=1
...
origin->sink: org pre->post, reply pre->post dev=34->0/43->0
hook=post dir=org act=noop 2000:1:1:1::1:6e0c:0->2000:172:16:20o::44:64449(::::0)
peer=172.16. 200.6;64445->172.16.200.33:4001 naf=1
... 
```

# 4. View the IPv4 session list:

```txt
# diagnose sys session list  
...  
origin->sink: org pre->post, reply pre->post dev=43->23/23->43 gwy=172.16.200.33/172.16.200.6  
hook=pre dir=org act=noop 172.16.200.6:9117->172.16.200.33:64448(0.0.0.0:0)  
hook=post dir=reply act=noop 172.16.200.33:64448->172.16.200.6:9117(0.0.0.0:0)  
peer=2000:172:16:200::33:64448->2000:1:1:1::1:6e0c:9117 naf=2  
hook=pre dir=org act=dnat 2000:1:1::1::1:6e0c:9117->2000:172:16:200::33:64448 
```

(2000:172:16:200::33:64448)   
hook $=$ post dir $\equiv$ reply act $=$ snat 2000:172:16:200::33:64448->2000:1:1:1::1:6e0c:9117   
(2000:172:16:200::33:64448)   
...   
orgin->sink: org pre->post, reply pre->post dev $= 43 - > 23 / 23 - > 43$ gwy $= 172.16.200.33 / 172.16.200.6$ hook $=$ pre dir $\equiv$ org act $\equiv$ noop 172.16.200.6:9118->172.16.200.33:64449(0.0.0.0:0)   
hook $=$ post dir $\equiv$ reply act $\equiv$ noop 172.16.200.33:64449->172.16.200.6:9118(0.0.0.0:0)   
peer $= 2000:172:16:200::33:64449->2000:1:1:1::1:6e0c:9118$ naf $= 2$ hook $=$ pre dir $\equiv$ org act $\equiv$ dnat 2000:1:1:1::1:6e0c:9118->2000:172:16:200::33:64449   
(2000:172:16:200::33:64449)   
hook $=$ post dir $\equiv$ reply act $\equiv$ snat 2000:172:16:200::33:64449->2000:1:1:1::1:6e0c:9118   
(2000:172:16:200::33:64449)   
...   
orgin->sink: org pre->post, reply pre->post dev $= 43 - > 23 / 23 - > 43$ gwy $= 172.16.200.44 / 172.16.200.6$ hook $=$ pre dir $\equiv$ org act $\equiv$ noop 172.16.200.6:34143->172.16.200.44:5060(0.0.0.0:0)   
hook $=$ post dir $\equiv$ reply act $\equiv$ noop 172.16.200.44:5060->172.16.200.6:34143(0.0.0.0:O)   
peer $= 2000:172:16:200::44:5060->2000:1:1:1::1:6e0c:34143$ naf $= 2$ hook $=$ pre dir $\equiv$ org act $\equiv$ dnat 2000:1:1:1::1:6eOc:34143->200O:172:16:2Oo::44:5OoO   
(200O:172:16:2Oo::44:5OoO)   
hook $=$ post dir $\equiv$ reply act $\equiv$ snat 20OoO:172:16:2Oo::44:5OoO->2OooO:1:1:1::1:6eOc:34I43   
(2oOOO : 172 : 16 : 2Ooo : 44 : 5Ooo)   
...   
orgin->sink: org pre->post, reply pre->post dev $= 43 - > 23 / 23 - > 0$ gwy $= 172.16.20O.44 / 0.0.0.0$ hook $=$ pre dir $\equiv$ org act $\equiv$ noop 172.16.2Oo.6:64444->172.16.2Oo.44:18764(0.0.0. O)   
hook $=$ post dir $\equiv$ reply act $\equiv$ noop 172.16.2Oo.44:18764->172.16.2Oo.6:64444(0.0.0.O):O)   
peer $= 2\text{OO}  = 1\text{U} 7\text{U}: 1\text{U} 7\text{U} : 4\text{U} 4:\text{U} 4\text{U} : 5\text{U} 4\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 5\text{UU} : 8$ hook $=$ post dir $\equiv$ org act $\equiv$ noop 2OooO : 1 : 1 : . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   
hook $=$ pre dir $\equiv$ reply act $\equiv$ noop 2OooO : 172 : 16 : 2Ooo::44 : 64446->2OooO : 1 : 1 : . .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. .. ... .. ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... 
...   
orgin->sink: org pre->post, reply pre->post dev $= 43 - > 23 / 23 - > 43$ gwy $= 172.16.2Oo.44 / 172.16.2Oo.6$ hook $=$ pre dir $\equiv$ org act $\equiv$ noop 172.16.2Oo.6:64445->172.16.2Oo.44:18765(0.0.0. O):O)   
hook $=$ post dir $\equiv$ reply act $\equiv$ noop 172.16.2Oo.44:18765->172.16.2Oo.6:64445(0.0.0.O):O)   
peer $= 2\text{OO}  = 1\text{U} 7\text{U}: 1\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{U} : 5\text{UA}$ naf $= 2$ hook $=$ post dir $\equiv$ org act $\equiv$ noop 2OooO : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : I : 

5. View the IPv4 expectation session list: 

```txt
# diagnose sys session list expectation
...
...
origin->sink: org pre->post, reply pre->post dev=43->0/23->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 172.16.200.6:0->172.16.200.33:4001(0.0.0.0:0)
peer=:::0->::0 naf=2
...
origin->sink: org pre->post, reply pre->post dev=43->0/23->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 172.16.200.6:0->172.16.200.33:4001(0.0.0.0:0)
peer:=::0->::0 naf=2
...
origin->sink: org pre->post, reply pre->post dev=43->0/23->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 172.16.200.6:0->172.16.200.33:4000(0.0.0.0:0) 
```

```txt
peer:::0->::0 naf=2  
...  
origin->sink: org pre->post, reply pre->post dev=43->0/23->0 gwy=0.0.0.0/0.0.0.0  
hook=pre dir=org act=noop 172.16.200.6:0->172.16.200.33:4000(0.0.0.0:0)  
peer::0->::0 naf=2  
... 
```

# FortiGate LAN extension

LAN extension mode allows a remote FortiGate to provide remote connectivity to a local FortiGate over a backhaul connection. 

The remote FortiGate, called the FortiGate Connector, discovers the local FortiGate, called the FortiGate Controller, and forms one or more IPsec tunnels back to the FortiGate Controller. A VXLAN is established over the IPsec tunnels creating an L2 network between the FortiGate Controller and the network behind the FortiGate Connector. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/922920af387a2b02a2c2c6945275049cc8ec82e05868ad1195bbefe27362a45c.jpg)


The following topics describe further details about the FortiGate LAN extension feature: 

l Example CLI configuration on page 912 

l Example GUI configuration on page 919 

l DHCP client mode for inter-VDOM links on page 924 

l FortiGate secure edge to FortiSASE on page 925 

l WiFi access point with internet connectivity on page 929 

# Example CLI configuration

In this example, the Controller provides secure internet access to the remote network behind the Connector. The Controller has two WAN connections: an inbound backhaul connection and an outbound internet connection. The Connector has two wired WAN/uplink ports that are connected to the internet. 

After the Connector discovers the Controller and is authorized by the Controller, the Controller pushes a FortiGate LAN extension profile to the Connector. The Connector uses the profile configurations to form two IPsec tunnels back to the Controller. Additional VXLAN aggregate interfaces are automatically configured to create an L2 network between the Connector LAN port and a virtual LAN extension interface on the Controller. Clients behind the Connector can then connect to the internet through the Controller that is securing the internet connection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/02c5eae1db74cc00da9672d727a8a55d4fca138e3ebd6de7da90151e4d21445b.jpg)


# To discover and authorize the FortiGate Controller:

# 1. On the FortiGate Controller:

a. For high-end models (1000 series and higher), enable the FortiExtender setting: 

```txt
config system global set fortiextender enable end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/d626f3b0e17b0cda64dfc4cce4716224d1edec26948c653ff934d1ec1562e444.jpg)


This command is configured by default on entry-level and mid-range models (900 series and lower). 

b. Enable IPAM and management of LAN extension interface addresses: 

```txt
config system ipam set status enable set manage-lan-extension-addresses enable end 
```

c. Enable security fabric connections on port3 to allow the Connector to connect over CAPWAP: 

```txt
config system interface  
edit "port3"  
set vdom "root"  
set ip 1.1.1.10 255.255.255.0  
set allowaccess fabric ping  
set ip-managed-by-fortiipam disable next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/1ad89b04f354c1f7c44f5cc75d1309b8dc2d25f829baa6a8a55138822646fdc0.jpg)


IPAM is specifically disabled for this interface since a static IP address is desired for this topology. 

# 2. On the FortiGate Connector:

a. Enable VDOMs: 

```txt
config system global set vdom-mode multi-vdom end 
```

You will be logged out of the device when VDOM mode is enabled. 

b. For high-end models (1000 series and higher), enable the FortiExtender setting in the global VDOM: 

```txt
config global config system global set fortiextender enable end   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/f2d0ad481bab9f9350420412cdb0e7d118611b7386220db004b4f0eef4317962.jpg)


This command is configured by default on entry-level and mid-range models (900 series and lower). 

c. Create the lan-ext VDOM while setting the VDOM type to LAN extension (making the VDOM act as a FortiExtender in LAN extension mode), and add the Controller IP address: 

```txt
config vdom  
edit lan-ext  
config system settings  
set vdom-type lan-extension  
set lan-extension-controller-addr "1.1.1.10"  
set ike-port 4500  
end  
next  
end 
```

d. Configure port1 and port2 to access the Controller: 

```txt
config system interface  
edit "port1"  
set vdom "lan-ext"  
set ip 5.5.5.1 255.255.255.0  
set allowaccess ping fabric  
set type physical  
set lldp-reception enable  
set role wan  
next  
edit "port2"  
set vdom "lan-ext"  
set ip 6.6.6.1 255.255.255.0  
set allowaccess ping fabric  
set type physical  
set lldp-reception enable  
set role wan  
next  
end 
```

3. On the FortiGate Controller: 

a. Extension controller configurations are automatically initialized: 

```txt
config extension-controller fortigate-profile edit "FGCONN-lanext-default" set id 0 config lan-extension set ipsec-tunnel "fg-ipsec-XdSpij" set backhaul-interface "port3" end next end 
```

```txt
config extension-controller fortigate edit "FGT60F000000001" set id "FG5H1E000000001" set device-id 0 set profile "FGCONN-lanext-default" next end 
```

b. Authorize the Connector: 

```txt
config extension-controller fortigate edit "FGT60F000000001" set authorized enable next end 
```

4. After the FortiGate Connector has been authorized, the Controller pushes the IPsec tunnel configuration to the Connector, forcing it to establish the tunnel and form the VXLAN mechanism. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/81c9a7ce7cd345e44f8bc32262486d68b4d286f9e2aa939c9b20607b823b1daf.jpg)


The VXLANs are built on the IPsec tunnels between the Connector and Controller. The VXLAN interfaces are aggregated for load balancing and redundancy. A softswitch combines the aggregate interface with the local LAN ports, allowing the LAN ports to be part of the VXLAN. This combines the local LAN ports with the virtual LAN extension interface on the FortiGate Controller. 

a. The Connector receives the IPsec configurations from the Controller, and automatically creates tunnels for each uplink: 

```batch
config vpn ipsec phase1-interface edit "ul-port1" set interface "port1" set ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set localid "peerid-T4YLv2rp62SU6JhoCPIv02MzjLtS7P5HlxRER1Qpi609ZsAsbPSpvoiE" set dpd on-idle set comments "[FGCONN] Do NOT edit. Automatically generated by extension controller." set remote-gw 1.1.1.10 set psksecret \*\*\*\*\* next edit "ul-port2" set interface "port2" set ike-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set localid "peerid-T4YLv2rp62SU6JhoCPIv02MzjLtS7P5HlxRER1Qpi609ZsAsbPSpvoiE' set dpd on- idle set comments "[FGCONN] Do NOT edit. Automatically generated by extension controller." set remote-gw 1.1.1.10 set psksecret \*\*\*\*\* next end 
```

b. VXLAN interfaces are automatically configured and formed over each tunnel: 

```txt
config system vxlan  
edit "vx-port1"  
set interface "ul-port1"  
set vni 1  
set dstport 9999  
set remote-ip "10.252.0.1"  
next  
edit "vx-port2"  
set interface "ul-port2"  
set vni 1  
set dstport 9999  
set remote-ip "10.252.0.1"  
next  
end 
```

c. An aggregate interface is automatically configured to load balance between the two VXLAN interfaces, using the source MAC and providing link redundancy: 

```txt
config system interface edit "le-agg-link" set vdom "lan-ext" set type aggregate 
```

```txt
set member "vx-port1" "vx-port2" set snmp-index 35 set lacp-mode static set algorithm Source-MAC next end 
```

d. The softswitch is automatically configured and bridges the aggregate interface and the local LAN to connect the LAN to the VXLAN bridged L2 network that goes to the FortiGate LAN extension interface: 

```txt
config system switch-interface edit "le-switch" set vdom "lan-ext" set member "le-agg-link" "lan" next end 
```

# To configure the LAN extension interface and firewall policy on the FortiGate Controller:

1. After the IPsec tunnel is setup and the VXLAN is created over the tunnel, the LAN extension interface is automatically created on the Controller: 

```txt
config system interface edit "FGT60F0000000001" set vdom "root" set ip 192.168.0.254 255.255.255.0 set allowaccess ping ssh set type lan-extension set role lan set snmp-index 27 set ip-managed-by-fortiipam enable set interface "fg-ipsec-XdSpij" next end 
```

Devices on the remote LAN network will use this IP address as their gateway. 

2. Observe that with IPAM enabled on the Controller that the DHCP server settings have been automatically configured: 

```txt
config system dhcp server  
edit 3  
set dns-service default  
set default-gateway 9.9.9.99  
set netmask 255.255.255.0  
set interface "FGT60F000000001"  
config ip-range  
edit 1  
set start-ip 9.9.9.100  
set end-ip 9.9.9.254  
next  
end 
```

```txt
set dhcp-settings-from-fortiipam enable config exclude-range edit 1 set start-ip 9.9.9.254 set end-ip 9.9.9.254 next end next end 
```

3. Configure the firewall policy to allow traffic from the LAN extension interface to the WAN interface (port1): 

```txt
config firewall policy  
edit "2"  
set name "lan-ext"  
set srcintf "FGT60F0000000001"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
end 
```

Optionally, security profiles and other settings can be configured. 

The policy allows remote LAN clients to access the internet through the backhaul channel. Clients in the remote LAN behind the Connector receive an IP address over DHCP and access the internet securely through the Controller. 

# To verify the FortiGate LAN extension configuration:

1. Verify the IPsec tunnels' phase 1 and phase 2 negotiations on the Controller and Connector: 

```txt
diagnose ike vpn gateway list # diagnose vpn tunnel list 
```

2. Verify the VXLAN tunnel forwarding database list on the Controller and Connector: 

```txt
diagnose sys vxlanfdb list 
```

3. Verify the DHCP server lease list on the Controller: 

```txt
execute dhcp lease-list 
```

4. Verify the LAN extension session information on the Controller: 

```txt
Controller-FGT # get extender session-info Total 1 WS sessions, 0 AS sessions: fg connector sessions: 
```

```txt
FGT60F000000001 : 1.1.1.10:5246 (dport 65535)lan-extension, running, install, data-enable, refcnt 6, miss_chos -1, up-time 1554 secs, change 1 extender sessions: 
```

In this example, the Connector is in a working state. 

5. Verify the LAN extension status on the Connector:* 

```txt
Connector-FGT (lan-ext) # get extender lanextension-vdom-status  
Control-Channel:  
    controller ip: 1.1.1.0  
    controller port: 5246  
    controller name: FG5H1E000000001  
    missed echo: 0  
    up time(segments): 29483  
    status: EXTWSRUN  
Data-Channel:  
uplink [0]: port1  
    IPsec tunnel ul-port1  
    VxLAN interface vx-port1  
uplink [1]: port2  
    IPsec tunnel ul-port2  
    VxLAN interface vx-port2  
downlink [0]: lan 
```

In this example, the Connector is in a working state. 

# Example GUI configuration

In this example, the FortiGate Controller has CAPWAP access allowed on port3. The FortiGate Connector has its WAN port3 connected to the FortiGate Controller, and LAN port5 is connected to the client PCs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/30ffa923bfaba94683a57c24701d3d5a3e1d0a20948a2c2c896dc03828ddd211.jpg)


# To configure the FortiGate LAN extension:

1. On the FortiGate Controller, enable the FortiExtender setting. For high-end models (1000 series and higher) and VM models, enter: 

```txt
config system global set fortiextender enable end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/57890930eb66a98ca1bcb04f1c8aa68c68b450dda95fc790e992e9dfab43962f.jpg)


This command is configured by default on entry-level and mid-range models (900 series and lower). 

2. On the FortiGate Controller, configure the port3 settings: 

a. Go to Network $>$ Interfaces and edit port3. 

b. Set the Addressing mode to IPAM. 

c. In this example, IPAM is not enabled yet. Click Enable IPAM. The IPAM Settings pane opens. 

d. Set the Status to Enabled, enable FortiExtender LAN extensions, then click OK. 

e. In the Administrative Access > IPv4 section, select Security Fabric Connection to enable CAPWAP on the interface. 

f. Enable DHCP Server. 

g. Click OK. 

3. On the FortiGate Connector, enable VDOMs: 

a. Go to System $>$ Settings. 

b. In the System Operation Settings sections, enable Virtual Domains. 

c. Click OK. You will be logged out of the device when VDOM mode is enabled. 

4. On the FortiGate Connector, enable the FortiExtender setting. For high-end models (1000 series and higher) and VM models, enter: 

```txt
config system global set fortiextender enable end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/fcd9907b47463e9e34905034163da3f64b0605c915b2c5a2b9006427d95ee6ac.jpg)


This command is configured by default on entry-level and mid-range models (900 series and lower). 

5. On the FortiGate Connector, configure the LAN extension VDOM: 

a. Go to System $>$ VDOM and click Create New. 

b. Enter a name (lan-extvdom) and set the Type to LAN Extension. 

New Virtual Domain 

Virtual Domain 

Type 

Comments 

lan-extvdom 

LAN Extension 

OK 

Cancel 

c. Click OK. The LAN Extension VDOM Created prompt appears. 

LAN Extension VDOM Created 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/d22e599497cbe904262f9cbc71fa34ba69465293e227dd088f776d2183c4e38c.jpg)


An interface with its role set to WAN must now be moved to the new VDOM to continue the setup. 

Go to nterface list page 

Return to VDOM list page 

d. Click Go to interface list page to assign a role (LAN or WAN) and the LAN extension VDOM. 

6. On the FortiGate Connector, edit port3: 

a. Set the Role to WAN. 

b. Set the Virtual domain to lan-extvdom. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/8d3624ebfe0f255a8929935234477bbc8165c12f93983ffcedc23bf0ade4c0f2.jpg)


c. Click OK. 

7. On the FortiGate Connector, edit port5: 

a. Set the Role to LAN. 

b. Set the Virtual domain to lan-extvdom. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/20f289dc1faa4f561c02626f2cf929575873e4d082960f54472e527b79b5e1a0.jpg)


The addressing mode is set to Manual and the IP/Netmask set to 0.0.0.0/0.0.0.0 because port5 will become part of the le-switch software switch, which has its own IP address already assigned. 

c. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/46a239b34308b887a0206c2550d046f546feeacf61a265aacd870d9cf99439cc.jpg)


Setting the Role to LAN will automatically add this interface to the le-switch LAN extension software switch, which forms an L2 network with the VXLAN. To add more LAN ports to le-switch automatically, set the Role to LAN for other desired LAN ports. 

8. On the FortiGate Connector, select the LAN extension VDOM, and enter the IP address of the FortiGate controller: 

a. Go to Network $>$ LAN Extension. 

b. Set the Access Controller (AC) address to the IP address of port3 on the FortiGate Controller. In this example, use 172.31.0.254. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/c8aa5fe7683a791808780bec56cca539b960183e7d499503d1ec216abde29f30.jpg)


c. Click Apply. 

9. On the FortiGate Controller, enable the FortiExtender feature visibility in the GUI, and authorize the FortiGate connector: 

a. Go to System $>$ Feature Visibility. In the Additional Features section, enable FortiExtender and click Apply. 

b. Go to Network $>$ FortiExtenders and select the Managed FortiExtenders tab. 

c. Select the device, then right-click and select Authorization $>$ Authorize. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/669e80b2763983156152485c7d4b2be6be3be7c1374f373abf2b31f6eee113ff.jpg)


d. Click OK to authorize the device. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/cf710c669df1b565c218097bd1740df22b276f4ee47ebea06371e9be42fa68ca.jpg)


10. On the FortiGate Controller, configure the LAN extension interface: 

a. Go to Network $>$ Interfaces and edit the LAN extension interface. 

b. Set the Addressing mode to IPAM and set When to use IPAM to Inherit IPAM auto-manage settings (default). 

c. Enable DHCP Server, and configure the settings as needed (see DHCP servers and relays on page 497 for more information). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/db3b84a7910af04575be69857d2e1a8cbe1a171996da809b2dcd74788b9bceb6.jpg)


d. Click OK. 

11. On the FortiGate Controller, configure the default gateway if a static WAN IP configuration is used: 

a. Go to Network $>$ Static Routes and edit the default gateway settings to specify the correct internet gateway address and WAN interface. 

b. Click OK. 

12. On the FortiGate Controller, configure the firewall policy to allow traffic to pass: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Set the Incoming Interface to the LAN extension interface. 

c. Configure the other settings as needed. 

d. Click OK. 

13. On the FortiGate Connector, verify that the LAN extension is connected: 

a. Go to Network $>$ LAN Extension. 

b. Verify that the Status is Connected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/9070e852dc4f0b9633b4ef49479bda7ec8f0e96ce530c17919dc273da4db290d.jpg)


# DHCP client mode for inter-VDOM links

Continuing with the same configuration as Example GUI configuration on page 919, a new VDOM named lanextvdom was created on the FortiGate Connector and its type was set to LAN extension. This configuration allows the VDOM to function as a FortiExtender in LAN extension mode. However, it should be noted that this configuration results in the loss of FortiGate security features on that VDOM. For users who wish to utilize the security features of the FortiGate locally on the FortiGate Connector, another VDOM, such as the root VDOM, can be used. 

Once the DHCP server is enabled on the FortiGate Controller (as shown in step 2 of Example GUI configuration on page 919), an inter-VDOM link belonging to another VDOM (in this case, the root VDOM) can receive an IP address by DHCP from the FortiGate Controller. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/918f98db5cf73625f0755a58216d35d9e6615f4e6d93b45a5215d924de558423.jpg)


In this topology, the DHCP clients on the FortiGate Connector interact with the different DHCP servers on the FortiGate Controller. 

l The port3 IP address is obtained by DHCP from the FortiGate Controller DHCP server on the port3 connected interface. 

l The lan_ext1 IP address is obtained by DHCP from the FortiGate Controller DHCP server on the LAN extension interface. 

# To configure DHCP client mode on the inter-VDOM link on the FortiGate Connector:

1. Add the VDOM link with an Ethernet type: 

```txt
config system vdom-link edit "lan-extvdom" set type ethernet next end 
```

2. Configure the VDOM link interfaces: 

```tcl
config system interface  
edit "lan_ext0"  
set vdom "lan-extvdom"  
set role lan  
next  
edit "lan_ext1"  
set vdom "root"  
set mode dhcp 
```

next end 

Since lan_ext0 has its role set to lan, this interface is added to the le-switch software switch in the lanextvdom VDOM. This software switch provides network connectivity to the LAN extension clients (in Example GUI configuration on page 919) and the root VDOM clients (in this example) through the FortiGate Connector LAN extension VXLAN aggregate link. 

3. Verify that the lan_ext1 interface obtained an IP address from the FortiGate Controller (the client IP address for the lan_ext1 VDOM link is from the same 192.168.0.0/24 subnet in step 10c of Example GUI configuration on page 919): 

Connector-FGT (lan-ext) # diagnose ip address list | grep lan_ext1 IP=192.168.0.1->192.168.0.1/255.255.255.0 index $= 3 0$ devname $=$ lan_ext1 

# FortiGate secure edge to FortiSASE

VDOM configuration for the FortiGate LAN extension has been simplified. When you configure the FortiGate LAN extension VDOM, FortiOS automatically configures a VDOM link between a traffic VDOM, which is by default the root VDOM, and the LAN extension VDOM. 

After connecting to the FortiGate Controller, the following settings are automatically configured on the FortiGate Connector: 

l VDOM link interface in the LAN extension VDOM is a part of the LAN extension software switch. 

l VDOM link interface in the traffic VDOM is dynamically assigned an IP address obtained through the FortiGate Controller. 

The traffic VDOM can be used to: 

l Apply application steering to the local internet connection or to FortiGate Controller network (FortiSASE) using SD-WAN. 

l Apply local security features for traffic egressing the local internet connection, such as antivirus, intrusion prevention security (IPS), application control, and web filtering, by creating a firewall policy with the destination interface configured as either the FortiGate WAN interface or an SD-WAN zone with the FortiGate WAN interface as a member. 

# Example

This example demonstrates how to configure the FortiGate Connector to connect to FortiSASE as the FortiGate Controller. In FortiSASE, the FortiGate Connector is more commonly known as the FortiGate secure edge. 

# To configure the FortiGate Connector using the CLI:

1. Enable multi-VDOM mode from the CLI: 

```txt
config system global set vdom-mode multi-vdom end 
```

2. Verify that the FortiExtender setting is enabled in the global VDOM: 

```txt
# config global
# show full system global | grep fortiextender -f
...
set fortiextender enable
... 
```

3. Create a new LAN extension VDOM with the LAN extension controller address as the FortiSASE domain name. 

See Connecting FortiGate to FortiSASE using GUI and CLI for details on how to find the FortiSASE domain name. 

In this example, the VDOM name is ext, and the FortiSASE domain name is turboa1p0hv3p.edge.prod.fortisase.com. 

```txt
config vdom  
edit ext  
config system settings  
set vdom-type lan-extension  
set lan-extension-controller-addr turbo-a1p0hv3p(edge.prod.fortisase.com  
set Ike-port 4500  
end  
next  
end 
```

4. Move interfaces from the root VDOM to the new LAN extension VDOM, and set the appropriate WAN and LAN roles. 

l Before moving an interface to a new VDOM, delete all references, such as firewall policies or firewall objects. See Finding object dependencies on page 4648. 

l If interfaces are already part of a hardware switch, remove them from the hardware switch to make them available for the new VDOM. See Hardware switch on page 256. 

In this example from the global VDOM, the wan1 and internal1 interfaces are moved to the LAN extension VDOM named ext, and their roles are set appropriately as WAN and LAN. 

a. From the GUI, go to the Global VDOM. 

b. Go to Network $>$ Interfaces and edit the wan1 interface: 

i. Set the Role to WAN. 

ii. Set the Virtual domain to ext. 

iii. Click OK. 

c. Go to Network $>$ Interfaces and edit the internal1 interface: 

i. Set the Role to LAN. 

ii. Set the Virtual domain to ext. 

iii. Click OK. 

5. For the WAN interface within the LAN extension VDOM, edit the interface and ensure that Security Fabric connections are allowed: 

a. From the GUI, go to the Global VDOM. 

b. Go to Network $>$ Interfaces and edit the WAN1 interface. 

c. Under Administrative Access, ensure PING and Security Fabric Connection are selected. 

d. Click OK. 

This configuration assumes that the WAN and LAN interfaces are already configured with static IP addresses or configured to use DHCP accordingly. 

6. (Optional) If your LAN extension VDOM is not configured as the management VDOM, and you require a custom DNS server to resolve the FortiGate Controller hostname, then you must configure the VDOM DNS settings within the VDOM: 

```txt
config vdom  
edit ext  
config system vdom-dns  
set vdom-dns enable  
set primary 1.2.3.4  
set secondary 2.3.4.5  
end  
next  
end 
```

7. In FortiSASE, authorize the FortiGate as a LAN extension in the Edge Devices $>$ FortiGates page. See Authorizing a FortiGate. 

8. In the LAN extension VDOM, in Network $>$ LAN Extension observe that the Connection Summary shows values for the Access Controller Name, Access Controller IP, and Connected status. These all indicate the LAN extension VDOM established a successful connection with FortiSASE. 

9. After the LAN extension VDOM connects to FortiSASE, observe from the Global VDOM under Network > Interfaces: 

l A VDOM link ivl-lan-ext is created. 

l The VDOM link interface in the LAN extension VDOM (ivl-lan-ext1) is part of the le-switch LAN extension software switch. Network connectivity to the FortiGate Controller (that is, to FortiSASE) is achieved through the software switch. 

l The VDOM link interface in the traffic (root) VDOM (ivl-lan-ext0) has obtained an IP address dynamically from the FortiGate Controller. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/529458a3125f342848632abf113bd44a50724c8cc51642cc7f9202a0e0f2eb9d.jpg)


10. Within the root VDOM, create a firewall policy with ivl-lan-ext0 as the destination and lan as the source within the traffic VDOM to allow local traffic in the IP address range for DHCP clients in the LAN subnet (LAN-DHCP-RANGE) from the FortiGate Connector to access the internet through the FortiGate Controller (FortiSASE). 

a. From the GUI, go to the root VDOM. 

b. Go to Policy & Objects $>$ Firewall Policy. 

c. Click Create New. 

d. Create a new policy with the following settings: 

<table><tr><td>Name</td><td>traffic-VDOM-to-FortiSASE</td></tr><tr><td>Incoming Interface</td><td>lan</td></tr><tr><td>Outgoing Interface</td><td>ivl-lan-ext0</td></tr><tr><td>Source</td><td>LAN-DHCP-RANGE</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Enabled</td></tr></table>

e. Click OK. 

a. Within the root VDOM, create a firewall policy with wan2 (second ISP link on FortiGate with proper routing already set up) as the destination and lan as the source within the traffic VDOM to allow local traffic in the IP address range for static IP clients in the LAN subnet (LAN-STATIC-RANGE) from the FortiGate Connector to access the internet through the FortiGate Controller (FortiSASE). Security Profiles and SSL certificate inspection are also enabled on this policy. 

i. From the GUI, go to the root VDOM. 

ii. Go to Policy & Objects $>$ Firewall Policy. 

iii. Click Create New. 

iv. Create a new policy with the following settings: 

<table><tr><td>Name</td><td>traffic-VDOM-to-wan2</td></tr><tr><td>Incoming Interface</td><td>lan</td></tr><tr><td>Outgoing Interface</td><td>wan2</td></tr><tr><td>Source</td><td>LAN-STATIC-RANGE</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Enabled</td></tr><tr><td>AntiVirus</td><td>g-default</td></tr><tr><td>Web filter</td><td>g-default</td></tr><tr><td>DNS filter</td><td>default</td></tr><tr><td>Application control</td><td>g-default</td></tr><tr><td>SSL inspection</td><td>certificate-inspection</td></tr></table>

v. Click OK. 

# WiFi access point with internet connectivity

A FortiGate LAN extension can be configured to allow clients that are connected to a WiFi access point on FortiExtender to have access to the internet. This example describes how to configure a WiFi access point with internet access for a managed FortiExtender. An overview of the configuration steps is provided followed by the details: 

1. Create a LAN extension SSID for FortiExtender. 

2. Configure a FortiExtender profile. 

3. Apply the profile to FortiExtender and authorize the device. 

4. Configure the LAN extension interface as a DHCP server. 

5. Configure a firewall policy to allow internet access. 

6. Verify settings. 

# Creating a LAN extension SSID for FortiExtender

Use the FortiExtender SSIDs tab to create a LAN extension SSID for a managed FortiExtender device. In this The SSID name in this example is 2G-lanext. 

# To create a LAN extension SSID for FortiExtender in the GUI:

1. Go to Network $>$ FortiExtenders $>$ FortiExtender SSIDs, and click Create New. 

2. Set the following options: 

<table><tr><td>Type</td><td>Select LAN extension.</td></tr><tr><td>SSID</td><td>Enter a name, such as 2G-lanext.</td></tr><tr><td>Security Type</td><td>Select a type of security.</td></tr><tr><td>Passphrase</td><td>Enter a passphrase.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/988cddc75992ff2bbf71f445847f4bf4f852d3ab5094507ebea38e881093018a.jpg)


3. Set the remaining options as desired, and click OK. 


To create a LAN extension SSID for FortiExtender in the CLI:


```txt
config extension-controller extender-vap edit "2G-lan" set type lan-ext-vap set ssid "2G-lanext" set max-clients 0 set broadcast-ssid enable set security WPA2-Personal set passphrase 12345678 next end 
```

# Configuring a FortiExtender profile

Use a FortiExtender profile to define the LAN extension settings, such as the radio band for the LAN extension SSID, to create a WiFi SSID. 

The FortiExtender profile in this example is named FVA22F-lanext-default, and the LAN extension named 2G-lanext is selected to create a WiFi SSID named 2G-lanext (2G-lan). 

# To configure a FortiExtender profile in the GUI:

1. Go to Network $>$ FortiExtenders, and create a new profile or double-click an existing profile to open it for editing. 

2. Expand WiFi and set the following options: 

2.4 GHz WiFi Radio 

Click to display 2 GHz radio band options. 

5 GHz WiFi Radio 

Click to display 5 GHz radio band options. 

LAN extension SSID 

Select the LAN extension SSID, for example, 2G-lanext. 

Local SSID 

Select an SSID. 

Edit FortiExtender Profle 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/92db3d72389633ccaf59fb2a13e252c7a103fed024266f32daffe8deae1c67e8.jpg)


LAN extension 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/38eb4a22a46f63084d77c60429a81d26f7b58713520210561f7fb7155f088e30.jpg)


WiFi 

Country/Region 

Canada 

5 GHz WiFi Radio 

2.4 GHz WiFi Radio 

Operating standard 

Status 

Extension channel 

Bandwidth 

Guard interval 

Transmit power 

Channels 

Auto 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/3e24b90883274f0a9112b4311660a637488a5fd1a84f7cbebb04addf6df6495c.jpg)


× Disable 

Auto 

HigherLower 

Auto 

20MHz40MHz 

Auto 

400ns800ns 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/6494dc7018ea7861cfba08a3aa7eb8e74a2c5eb63967f0bd4faa176238a1e7cd.jpg)


□2 

□6 

□3 

□7 

LAN extension SSID 

Local SSID 

2G-lanext (2G-lan) 

2G-Guest (2G) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/8a2950a4208fd2d8f3aa43478fbc90917b8bdae49359d3abca16d68f1af6e718.jpg)


3. Set the remaining options as desired, and click OK. 

# To configure a FortiExtender profile in the CLI:

```txt
config extension-controller extender-profile edit "FVA22F-lanext-default" set id 5 set model FVA22F set extension lan-extension config cellular config sms-notification end config modem1 end config modem2 end end config lan-extension set ipsec-tunnel "fext-ipsec-g180" set backhaul-interface "lan" config backhaul edit "1" set port wan set role primary next 
```

```txt
edit "2" set port lte1 set role secondary next config wifi set country CA config radio-1 set mode AP set band 2.4GHz set status enable set operating-standard auto set lan-ext-vap "2G-lan" set local-vaps "2G" end config radio-2 set mode AP set band 5GHz set status enable set operating-standard auto set local-vaps "5G" end end next end 
```

# Apply the profile to FortiExtender and authorize the device

Associate the profile with FortiExtender and authorize the device. The profile settings are applied to the device during the authorization process. 

# To apply the profile and authorize FortiExtender in the GUI:

1. Go to Network $>$ FortiExtenders, and double-click a FortiExtender device to open its settings. 

2. In the Profile list, select the profile. 

3. Click Authorize. 

# Edit FortiExtender

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/dd4efeed16e759ab0d7d7bcb3caf3e41289e2e4ab57410e722f18ac471846294.jpg)


4. Set the remaining settings as desired, and click OK. 

# To apply the profile and authorize FortiExtender in the CLI:

```txt
config extension-controller extender  
edit "FV017TF23000004"  
set id "FVA22FTF23000004"  
set authorized enable  
set device-id 0  
set extension-type lan-extension  
set profile "FVA22F-lanext-default"  
next  
end 
```

# Configuring the LAN extension interface as a DHCP server

Configure the LAN extension interface as an DHCP server to assign IP addresses to WiFi clients. 

# To configure the LAN extension interface as a DHCP server in the GUI:

1. Go to Network $>$ Interfaces, and double-click the LAN extension interface to open it for editing. 

2. Enable DHCP Server. 

3. Set Address range, Netmask, and Default gateway. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/73b97df8c44f770033de57c7ca06398a38e1bbd7432d78b0e4da6cbb239a740d.jpg)


4. Set the remaining options as desired, and click OK. 

# To configure the LAN extension interface as a DHCP server in the CLI:

1. Assign an IP address to the LAN extension interface: 

```txt
config system interface edit "FV017TF2300004" set vdom "root" set ip 172.31.0.254 255.255.255.0 set allowaccess ping ssh set type lan-extension set role lan set snmp-index 27 set ip-managed-by-fortiipam enable config ipv6 set ip6-send-adv enable set ip6-other-flag enable end set interface "fext-ipsec-wiUx" next end 
```

2. Configure the DHCP server on the LAN extension interface: 

```tcl
config system dhcp server  
edit 3  
set dns-service default  
set default-gateway 172.31.0.254 
```

```tcl
set netmask 255.255.255.0  
set interface "FV017TF23000004"  
config ip-range  
edit 1  
    set start-ip 172.31.0.1  
    set end-ip 172.31.0.254  
next  
end  
set dhcp-settings-from-fortiipam enable  
config exclude-range  
edit 1  
    set start-ip 172.31.0.254  
    set end-ip 172.31.0.254  
next  
end  
next 
```

3. Confirm that the DHCP server can assign IP addresses to clients connecting to the FortiExtender Virtual Access Point (VAP). 

In this example, an iPhone connects to the FortiExtender 2.4GHz radio VAP named 2G-lan and receives an IP address of 172.31.0.3 from the LAN extension interface. 

```txt
execute dhcp lease-list  
FV017TF23000004  
IP MAC-Address Hostname VCI SSID  
AP SERVER-ID Expiry  
172.31.0.2 74:78:a6:8b:52:ff FVA22FTF23000004 FortiExtenderVehic1  
3 Fri Apr 19 13:30:48 2024  
172.31.0.3 0a:ba:c9:5f:47:4d 
```

# Configuring a firewall policy

Configure a firewall policy with incoming interface set to the LAN extension interface to allow FortiExtender WiFi clients to reach the internet. 

# To configure a firewall policy to use the LAN extension interface in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and double-click the LAN extension policy to open it for editing. 

2. Set Incoming interface to the LAN extension interface. 

3. Set Outgoing Interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/2ddf0bc2daa6610cbc11c1459b964442936362b60d426a20edc39a3f6484dd5d.jpg)


4. Set the remaining options as desired, and click OK. 

To configure a firewall policy to use the LAN extension interface in the GUI: 

```ruby
config firewall policy   
edit4 set name"lan-ext" set uuid 341c7010-270b-51ec-16b6-309891e3e880 set srcintf "FV017TF23000004" set dstintf "dmz" set action accept set srcaddr "all" set dstaddr "all" set schedule"always" set service "ALL" set nat enable   
next   
end 
```

# Verifying FortiExtender received the configuration

Verify that FortiExtender received the configuration from FortiGate. 

# To verify FortiExtender received the configuration:

1. On FortiExtender GUI, go to SSIDs, and verify that the device received a LAN extension type of SSID. In this example, the LAN extension type of SSID is named 2G-lanext. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/fa06ea159493715211bbd74ab0df9f6880927d7d811674ae98a346134c019843.jpg)


2. Go to Switch Interface, and verify that the device received the WiFi interface for the LAN extension. In this example, the WiFi interface is named 2G-lan. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a4ed2d39e29597cd5b3e9a95da68fdcad283a0c1d77d9458a7935f53c839fe56.jpg)


3. Go to Wi-Fi Status, and verify that the WiFi client is connected to the LAN extension SSID. In this example, the client is connected to 2G-lanext. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a29a3c08a0c9e00f72b0a090620995cce43fa61489ee05535faf64dc8ed27d2e.jpg)


4. Confirm the FortiExtender WiFi client can reach the internet. 

# SCTP packets with zero checksum on the NP7 platform

The sctp-csum-err command provides flexibility to discard or permit IPv4 SCTP packets with zero checksum on the NP7 platform. 

<table><tr><td>config system npu
  config fp-anomaly
  set sctp-csum-err {allow | drop | trap-to-host}
  end
  end</td><td></td></tr><tr><td>allow</td><td>The NP7 platform will forward all SCTP packets with zero checksum.</td></tr><tr><td>drop</td><td>The NP7 platform will drop all SCTP packets with zero checksum. This is the default value.</td></tr><tr><td>trap-to-host</td><td>NP7 anomaly protection for SCTP will be disabled and SCTP packets with zero checksum will be forwarded.</td></tr><tr><td></td><td>This option can also be used with a DoS policy to configure anomaly protection. If policy-offload-level is set to dos-offload, DoS policy anomaly protection is offloaded to the NP7 platform.</td></tr></table>

# Industrial Connectivity

The industrial connectivity daemon (icond) and Industrial Connectivity service are available for FortiGate Rugged models equipped with a serial RS-232 (DB9/RJ45) interface to: 

l Receive data in IEC 60870-5-101 serial protocol and convert it to IEC 60870-5-104 TCP/IP. See Sample configuration to convert IEC 60870-5-101 serial to IEC 60870-5-104 TCP/IP transport  on page 940. 

l Receive data in Modbus serial (RTU/ASCII) protocol and convert it to Modbus TCP. See Sample configuration to convert Modbus serial to Modbus TCP on page 941. 

You can allow Industrial Connectivity access to an interface in the GUI and CLI. 

# To enable Industrial Connectivity for an interface in the GUI:

1. Go to Network $>$ Interfaces. 

2. Click Create New $>$ Interface, or double-click an interface to open in for editing. 

3. Set Role to Undefined or WAN 

Only internal and WAN interfaces support Industrial Connectivity administrative access. 

4. In the Administrative Access section, select Industrial Connectivity. 

Edit Interface 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/90909096e199ce879ceca0aeaf1b337ecf9bcc4e1ac5ad6a9e3f41786036ebdc.jpg)


5. Set the remaining options as desired, and click OK. 

# To enable Industrial Connectivity for an interface in the CLI:

```txt
config system interface edit <name> set allowaccess icond ... next end   
allowaccess icond Specify what types of management protocols can access the interface: - icond: Industrial Connectivity service access to proxy traffic between serial port and TCP/IP. 
```

Use the config system icond command to configure the Industrial Connectivity service provided by the Industrial Connectivity daemon (icond). 

# Sample configuration to convert IEC 60870-5-101 serial to IEC 60870-5-104 TCP/IP transport

After the Industrial Connectivity service is enabled and configured for an interface, supported FortiGate Rugged devices can receive data from Supervisory Control and Data Acquisition (SCADA) systems in serial format and convert it to TCP/IP formats. 

In the following topology, PC1 uses the IEC 60870-5-101 (shortened to IEC-101) protocol to transmit data from SCADA systems to FortiGate Rugged, where the data is converted to the IEC 60870-5-104 (shortened to IEC-104) protocol, and sent to PC2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/dd614146d79c407c2ec5f52950f33bf1b234c083d779421b9a3a3939835d327d.jpg)


The data is converted as follows: 

l FortiGate Rugged transmits data over TCP port 502. 

l Protocols IEC 60870-5-101 and IEC 60870-5-104 are both used to transmit the data. 

While IEC-101 is based on a serial transmission of data (for example, using RS-232 and FSK-based modems), IEC-104 is packet oriented and based on TCP/IP transmission. 

# To enable Industrial Connectivity for an interface in the CLI:

```txt
config system interface  
edit "internal1"  
set vdom "root"  
set ip 10.1.100.60 255.255.255.0  
set allowaccess ping https ssh http telnet icond  
set type physical  
set snmp-index 3  
next  
end 
```

# To configure the Industrial Connectivity service in the CLI:

1. Configure the Industrial Connectivity service 

```txt
config system icond  
set status enable  
set type iec101-104  
set tty-device "serial0"  
end 
```

2. Get the default status: 

```txt
get system icond  
status : enable  
type : iec101-104  
tty-device : serial0 
```

```txt
tty-baudrate : 9600  
tty-parity : even  
tty-databits : 8  
tty-stopbits : 1  
tty-flowcontrol : none  
iec101-mode : unbalanced  
iec101-laddr-size : 1  
iec101-laddr-local : 1  
iec101-laddr-remote : 2  
iec101-use-ack-char : disable  
iec101-keepalive : enable  
iec101-t0 : 500  
iec101-trp : 2500  
iec104-t1 : 15  
iec104-t2 : 10  
iec104-t3 : 20  
iec104-k : 12  
iec104-w : 8 
```

# Sample configuration to convert Modbus serial to Modbus TCP

After the Industrial Connectivity service is enabled and configured for an interface, supported FortiGate Rugged devices can receive data from Modbus networks in serial format and convert it to TCP. 

In the following topology, the Modbus controller uses Modbus serial to transmit data to FortiGate Rugged, where the data is converted to the Modbus TCP, and sent to the Modbus Remote Terminal Unit (RTU). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/02199943e6c79c7a58e6a2935d988e6e59c8c0afa4840ed797cef42a5515e535.jpg)



To enable Industrial Connectivity for an interface in the CLI:


```txt
config system interface edit "internal1" set vdom "root" set ip 10.1.100.60 255.255.255.0 set allowaccess ping https http telnet icond set type physical set description "link to modbus server" set snmp-index 3 next end 
```

# To configure the Industrial Connectivity service in the CLI:

# 1. Configure the Industrial Connectivity service

```txt
config system icond set status enable set type modbus-serial-tcp set tty-device "serial0" end 
```

# 2. Get the default status:

```txt
get system icond  
status : enable  
type : modbus-serial-tcp  
tty-device : serial0  
tty-baudrate : 9600  
tty-parity : even  
tty-databits : 8  
tty-stopbits : 1  
tty-flowcontrol : none  
modbus-serial-mode : RTU/ASCII  
modbus-serial-addr : 1  
modbus-serial-timeout-resp: 500  
modbus-tcp-unit-id : 255 
```

# Diagnostics

Administrators can use the Diagnostics page to access the following tools: 

<table><tr><td>Capture packet</td><td>Captures packet streams in real-time to let you view header and payload information. See Using the packet capture tool on page 942.</td></tr><tr><td>Debug flow</td><td>Traces packet flow through FortiOS to help you diagnose and debug issues. See Using the debug flow tool on page 949.</td></tr></table>

See also Performing a sniffer trace or packet capture on page 4627 and Debugging the packet flow on page 4629. 

# Using the packet capture tool

Administrators can use the packet capture tool to select a packet and view its header and payload information in real-time. Once completed, packets can be filtered by various fields or through the search bar. The capture can be saved as a PCAP file that you can use with a third-party application, such as Wireshark, for further analysis. 

Packet capture criteria can be stored for the re-initiation of packet captures multiple times using the same parameters, such as interface, filters, and so on. 

Packet capture criteria can be created and stored in order to re-initiate packet captures in the GUI with the same parameters. Capture cards in the Network $>$ Diagnostics page are sorted in alphabetical order of the configured name and colored depending on state: 

l Green: The packet capture is running. 

l Gray: The packet capture has not started yet, has completed, or the capture files have been deleted. 

Debug flow 

+ New packet capture 

port1 Capture 

$\textcircled{1}$ Not started 

Advanced filter 

port2_root 

) Running 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/dd9818d28a40a7ee226cd3b48f67818f62f59b050c9862ba054c4032568c0ca9.jpg)


DMZ (port2) 

10.000 

port4_root 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/b183bc6491df569381a7a193594c509379c2962418fe0acb54177b4751717657.jpg)


Completed 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/608e95c219571ae276bfe1d34e650edf1b12c1c8f3606f0a59cdd554b635b800.jpg)


MGMT (port4) 

10.000 

Enabled 

2024/06/20 

# When creating the packet capture:

l The Name field must be a unique name for the packet capture criteria being configured. 

l Enabling Include non-IP packets allows non-IP address packets to be captured when enabled. Supported non-IP address packet types include ARP, RARP, LLC, LLDP, VLAN, and LACPDU. When the packet capture is complete, non-IP address packets will include header information, however, unsupported types will display as Unknown. 

l After configuring the packet capture criteria, you can choose to Start capture, Save settings for later, or Close. Starting a packet capture or saving the configured settings will both store criteria for future use. 

System event logs are generated when a packet capture is started or stopped in the GUI. 

# To use the packet capture tool in the GUI:

1. Go to Network $>$ Diagnostics and select the Packet Capture tab. 

2. Optionally, select an Interface (any is the default). 

3. Optionally, enable Filters and select a Filtering syntax: 

a. Basic: enter criteria for the Host, Port, and Protocol number. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/1abb50e59a007f09e2978445724db91d9421d7419cd755445ae70578e0a54bbf.jpg)


b. Advanced: enter a string, such as src host 172.16.200.254 and dst host 172.16.200.1 and dst port 443. 

4. Click Start capture. The capture is visible in real-time. 

5. While the capture is running, select a packet, then click the Headers or Packet data tabs to view more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/5d0c829a80d1662bc02980dadc24ed00f3b992aef81c361199255102c4113420.jpg)


When the packet capture is running, disable Auto-scroll to stop automatic scrolling behavior when new packets arrive. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/83bf20f52ada09bf18fa92a2d5441d045128cfa194c791cfdab8427501c832a2.jpg)


6. When the capture is finished, click Save as pcap. The PCAP file is automatically downloaded. 

7. Optionally, use the Search bar or the column headers to filter the results further. 

# Multiple packet captures

Multiple packet captures can be run simultaneously for when many packet captures are needed for one situation. For example, ingress and egress interfaces can be captured at the same time to compare traffic or the physical interface and VPN interface can be captured using different filters to see if packets are leaving the VPN. 

The packet capture dialog can be docked and minimized to run in the background. The minimized dialog aligns with other CLI terminals that are minimized. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/9132ef3121a060b5003c07776cfc8fb04296d0522734ce9eafa024e5f9b460fe.jpg)


How many packet captures and the number of packets that can be captured depend on the device model. 

Whether the device model has disk storage affects when packet captures are deleted. Without disk storage, packet captures are deleted 24 hours after completion or immediately after reboot. With disk storage, packet captures are deleted after 7 days. 

To find the limit on the number of packet captures supported for a specific device model, use the Maximum Values Table, and search for the object firewall.ondemand-sniffer. 

# To run multiple packet captures at the same time:

1. Go to Network $>$ Diagnostics. 

2. Configure the first packet capture: 

a. Click New packet capture. 

b. Select the Interface and configure other settings as needed. 

c. Click Start capture. The first packet capture begins. 

3. Minimize the packet capture. The packet capture continues to run. 

4. Configure the second packet capture: 

a. Click New packet capture. 

b. Select the Interface and configure other settings as needed. 

c. Click Start capture. The second packet capture begins. 

5. When the captures are complete, expand the dialog and select Save as pcap for each packet capture. 

# Persistent packet captures

If the browser is closed or refreshed, users can return at a later time to view, stop, restart, and download the packet capture. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/3c71041ad00e98eb77b6495f432aa7b184d52ca046fed61df7e4b922a30a27a0.jpg)


The limit of simultaneous packet captures and the number of packets per capture that can be saved is dependent on the FortiGate model and capabilities. If this limit is reached, new packet captures cannot be created. Go to Network $>$ Diagnostics to view the limit values. 

# To interact with a packet capture in the GUI:

1. Go to Network $>$ Diagnostics. 

2. Click New packet capture. 

3. Configure the packet capture fields. 

4. Click Start Capture. 

5. Stop the packet capture: 

l If you have closed the packet capture, select the packet capture and click Stop. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/56ea473d10b41c513369e6daed977a8b348d8037c3932d809da0f15c7d6dde34.jpg)


l If you are viewing the packet capture, click Stop capture. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/458891004433397916a2e3978668d974f80d0f96643a5d67afb1f468f0eadc5e.jpg)


# 6. Download the packet capture:

l If you have closed the packet capture, select the packet capture and click Download. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/57ff527e6b8299eef658aa2657da64f2e896eb1a38cf856875e10cfa9f55c176.jpg)


l If you are viewing the packet capture, click Save as .pcap. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/4eff256aa0a2e7e731c6d95c64966eca734f3626c796e642d1173d698f4e1036.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/eba1a70b3c05ac8b8fafd9c3aec5ab326685f09af213763a060314837cc13b5f.jpg)


7. Restart the packet capture: 

l If you have closed the packet capture, select the packet capture and click Restart. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/201f07e31aa3b36752d8813e0f6ce154c13994286a3f520e492d6183c58a12fc.jpg)


l If you are viewing the packet capture, click Restart capture. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/54c21baab762855867be17377d7ab53a09f301243c174a1d1bccf7cc8fe597e6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/754e10e0affe836425469d1b2bbc150702c84e1988d9d3fab6c6f3724d07c1cc.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/b1a38962558dfe5f32a9073490a6b73f0bc98e673bd622585a08712ff698b67b.jpg)


You will have the option to save the previous packet capture or discard it. 

# Controlling GUI packet captures in the CLI

GUI packet captures can be controlled in the CLI using the on-demand-sniffer commands. 

# To control GUI packet captures in the CLI:

1. Add a new firewall on-demand sniffer table to store the GUI packet capture settings and filters: 

```txt
config firewallon-demand-sniffer edit"port1Capture" setinterface"port1" setmax-packet-count10000 setadvanced-filter"net172.16.200.0/24and port443and port49257" next   
end 
```

2. Run packet capture commands: 

a. List all of the packet captures: 

```txt
diagnose on-demand-sniffer list  
mkey: port1 Capture 
```

```txt
interface: port1  
status: not_started  
start time:  
end time: 
```

b. Start a packet capture: 

```txt
# diagnose on-demand-sniffer start "port1 Capture" 
```

c. Stop a packet capture: 

```txt
diagnose on-demand-sniffer stop "port1 Capture" 
```

d. Delete the result of a packet capture: 

```txt
# diagnose on-demand-sniffer delete-results "port1 Capture" 
```

# To clean packet capture files:

```txt
# diagnose test application forticron 14 Running packet capture cleanup forcefully 
```

For more information about running a packet capture in the CLI, see Performing a sniffer trace or packet capture on page 4627. 

# Using the debug flow tool

Administrators can use the debug flow tool to display debug flow output in real-time until it is stopped. The completed output can be filtered by time, message, or function. The output can be exported as a CSV file. 

For information about using the debug flow tool in the CLI, see Debugging the packet flow on page 4629. 

# To run a debug flow:

1. Go to Network $>$ Diagnostics and select the Debug Flow tab. 

2. Optionally, enable Filters and select a Filter type: 

a. Basic: filter by IP address, Port, and Protocol, which is the equivalent of: 

```txt
- # diagnose debug flow filter addr <addr/range> 
```

```txt
- # diagnose debug flow filter port <port/range> 
```

```txt
- # diagnose debug flow filter proto <protocol> 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/905df22a62055f88f3f4f2d7675b035bc7c7933a2ad8b7f3c37f92ca7862972b.jpg)


b. Advanced: filter by Source IP, Source port, Destination IP, Destination port, and Protocol, which is the equivalent of: 

# diagnose debug flow filter saddr <addr/range> 

# diagnose debug flow filter sport <port/range> 

# diagnose debug flow filter daddr <addr/range> 

# diagnose debug flow filter dport <port/range> 

# diagnose debug flow filter proto <protocol> 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/f9116126e34142f577112bcf87502243a7848cf120518b72c66162ef1446ecde.jpg)


3. Click Start debug flow. The debug messages are visible in real-time. 

# :: Capturing Packets

14:34:08401vd-root:0receivedapacket(proto=6,127.0.0.1:9980->127.0.0.1:22393)tun_id=0.00.0fromloc 

14:34:08401 Find an existing session,id-Ooo1ed8f, reply direction 

14:34:08402 vd-root:0 received apacket(proto=6,127.0.0.1:22393->127.0.0.1:9980)tun_id=0.0.0.0from loc 

14:34:08 402 Find an existing session,id-Ooo1ed8f,original direction 

14:34:08403 vd-root:0received apacket(proto=6,192.168.1.114:80->192.168.1.69:64488)tun_id=0.0.0.0fr 

14:34:08403 Find an existing session,id-Oo01ed8c,reply direction 

14:34:08404vd-root:0 received apacket(proto=6,127.0.0.1:22393->127.0.0.1:9980)tun_id=0.0.0.0fromloc 

14:34:08 404 Find an existing session,id-Oo01ed8f, original direction 

14:34:08405vd-root:0 received apacket(proto=6,127.0.0.1:9980->127.0.0.1:22393)tun_id=0.0.0.0fromloc 

14:34:08405Find an existing session,id-Ooo1ed8f, reply direction 

14:34:08406vd-root:0received apacket(proto=6,127.0.0.1:22393->127.0.0.1:9980)tun_id=0.0.0.0fromloc 

14:34:08 406 Find an existing session,id-Oo01ed8f,original direction 

14:34:08407 vd-root:0recejvedapacket(proto=6.192.168.1.69:64488->192.168.1,114:80)tun id=0.0.0.0fr 

14:34:08 407Find an existing session,id-Ooo1ed8c,original direction 

14:34:10 408 vd-root:0received apacket(proto=17,127.0.0.1:24267->127.0.0.1:12121)tun_id=00.0.0from 

14:34:10 408 Find an existing session,id-Oooodca8,original direction 

14:34:10409vd-root:0received apacket(proto=6,192.168.1.114:80->192.168.1.69:58153)tun_id=0.0.0.0fr 

14:34:10 409 Find an existing session,id-Oo01ea11,reply direction 

14:34:10 410 vd-root:0received apacket(proto=6,192.168.1.114:80->192.168.1.69:58153)tun_id=0.0.0.0fr 

14:34:10 410 Find an existing session,id-Oo01ea11,reply direction 

14:34:10411 vd-root:0received apacket(proto=6,192.168.1.114:80->192.168.1.69:58153)tun_id=0.0.0.0fr 

14:34:10 411 Find an existing session,id-0o01ea11,reply direction 

14:34:10 412 vd-root:0received apacket(proto=6,192.168.1.114:80->192.168.1.69:58153)tun_id=0.0.0.0fr 

14:34:10 412 Find an existing session,id-Oo01ea11,reply direction 

14:34:10 413 vd-root:0received apacket(proto=6,192.168.1.69:58153->192.168.1.114:80)tun_id=0.0.0.0fr 

14:34:10 413 Find an existing session,id-Oo01ea11,original direction 

Stop debug flow 

Trace the flow of a packet through the FortiGate's various systems. 

Used foradvanceddiagnostics and debugging. 

4. When the debug flow is finished (or you click Stop debug flow), click Save as CSV. The CSV file is automatically downloaded. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/aa2d6605940edf366aaddde94d40caeae3db25932244e393e659fb0f4be2d99e.jpg)


The current output can be filtered by Time and Message. The Function field can be added. 

5. Hover over the table header and click the gear icon (Configure Table). 

6. Select Function and click Apply. The Function column is displayed and can be used to filter the output for further analysis. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/b7378b0e6e072b2049a99a02fd659b0330128323e141e43f362f235cdbe531ea.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/6704a0cb6b033527570f3b4a0104e8dcd0c115e674e418ec6c7c450d29173a42.jpg)


Trace the flow of a packet through the FortiGate's various systems. Used for advanced diagnostics and debugging. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/97beb1576c0d404688efac6bf1c7c1403c21d0548e5db77c0f0b1b2aa39ed371.jpg)


Time 

Message 

Function 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/d1639ac70ac8e025e0ec030f50f8bf4535e4c7832a98d11661a4c15c7ced0f9a.jpg)


Resize to Contents 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/02294cacf8a51e0ac1c2339cbdaddbc040e967245b7a31ba69fc2a6483315b0c.jpg)


PacketTrace#4 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/b791cf4ddcc8df909c9a2ed2b75e4f6dd71e652e7bc0c82efaddb56737967e7b.jpg)


14:34:08 

vd-root:O received a packet(proto=6. 

127.0.0.1:9980->127.0.0.1:22393) 

tunid=0.0.0.0 from local.flag[.].seq 

14:34:08 

Find an existing session, id-Ooo1ed8f, reply 

direction 

resolve_ip_tuple_fast 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/42477060321ea9b080093956cb901550e39fbf9d36b19d96d2811ef4907dccf8.jpg)


Packet Trace #402 

14:34:08 

vd-root:O received a packet(proto=6, 

127.0.0.1:22393->127.0.0.1:9980) 

tun_id0romoal.g 

14:34:08 

Find an existing session, id-Ooo1ed8f, original 

direction 

resolve_ip_tuple_fast 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/1a0f9613f66640e81b821376c6b8019ca69ea540106cdaa713fffe0f98d39ddf.jpg)


Packet Trace #403 

14:34:08 

vd-root:O received a packet(proto=6, 

192.168.1.114:80->192.168.1.69:64488) 

tun_id=O.0.o.ofromlocal.flag[.],seq 

Find an existing session,id-Ooo1ed8c, reply 

direction 

print_pkt_detail 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/d7d6601a438bf75463955a052f23926dd8b8d65e5efcca4e1a53931adb673b9a.jpg)


PacketTrace #404 

14:34:08 

vd-root:O received a packet(proto=6, 

127.0.0.1:22393->127.0.0.1:9980) 

tun_id=O.o.0.Ofrom local.flag[F.],seq 

Find an existing session,id-Ooo1ed8f, original 

direction 

print_pkt_detail 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/82388dc97965912b42a73b7d24d19f9c4f994b3711b8cf7164acf5b2566ddd92.jpg)


PacketTrace #405 

14:34:08 

vd-root:O received a packet(proto=6, 

127.0.0.1:9980->127.0.0.1:22393) 

tun_id=O.0.0.0 from local.flag[F.],seq 

Find an existing session_id-Ooo1ed8f renlvresolve in tunle fast 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/99694591dc5d025b9586757cdcd2a23be79009f5c4f0b926f26acaaa690c3d6d.jpg)


Return 

# SD-WAN

The following topics provide information about SD-WAN: 

l SD-WAN overview on page 954 

l SD-WAN quick start on page 958 

l SD-WAN members and zones on page 969 

l SD-WAN performance SLA on page 985 

l SD-WAN rules on page 1022 

l SD-WAN Underlay Bandwidth and Quality Monitoring service on page 1136 

l Overlay on page 1203 

l Routing on page 1338 

l Security on page 1387 

l Advanced configuration on page 1388 

l Troubleshooting SD-WAN on page 1468 

l SD-WAN cloud on-ramp on page 1480 

# SD-WAN overview

SD-WAN is a software-defined approach to managing Wide-Area Networks (WAN). It consolidates the physical transport connections, or underlays, and monitors and load-balances traffic across the links. VPN overlay networks can be built on top of the underlays to control traffic across different sites. 

Health checks and SD-WAN rules define the expected performance and business priorities, allowing the FortiGate to automatically and intelligently route traffic based on the application, internet service, or health of a particular connection. 

WAN security and intelligence can be extended into the LAN by incorporating wired and wireless networks under the same domain. FortiSwitch and FortiAP devices integrate seamlessly with the FortiGate to form the foundation of an SD-Branch. 

Some of the key benefits of SD-WAN include: 

l Reduced cost with transport independence across MPLS, 4G/5G LTE, and others. 

l Reduced complexity with a single vendor and single-pane-of-glass management. 

l Improve business application performance thanks to increased availability and agility. 

l Optimized user experience and efficiency with SaaS and public cloud applications. 

Starting in FortiOS 7.6.5, some FortiGate models with two WAN interfaces have a default SD-WAN configuration. See Default SD-WAN configuration on FortiGate models with two WAN ports NEW on page 116 for more information. 

# SD-WAN components and design principles

SD-WAN can be broken down into three layers: 

l Management and orchestration 

l Control, data plane, and security 

l Network access 

The control, data plane, and security layer can only be deployed on a FortiGate. The other two layers can help to scale and enhance the solution. For large deployments, FortiManager and FortiAnalyzer provide the management and orchestration capabilities FortiSwitch and FortiAP provide the components to deploy an SD-Branch. 

<table><tr><td>Layer</td><td>Functions</td><td colspan="2">Devices</td></tr><tr><td>Management and orchestration</td><td>·Unified management
·Template based solution
·Zero touch provisioning
·Logging, monitoring, and analysis
·Automated orchestration using the REST API</td><td>FortiManager</td><td>FortiAnalyzer</td></tr><tr><td>Control, data plane, and security</td><td>·Consolidation of underlays and overlays into SD-WAN zones
·Underlay and Overlay
·Scalable VPN solutions using ADVPN
·Overlay
·Static and dynamic routing definition
·Routing
·NGFW firewalling
·Security
·SD-WAN health-checks and monitoring
·SD-WAN
·Application-aware steering and intelligence
·SD-WAN</td><td>FortiGate</td><td></td></tr><tr><td>Network access</td><td>·Wired and wireless network segmentation
·Built-in network access control</td><td>FortiSwitch</td><td>FortiAP</td></tr></table>

# Design principles

The Five-pillar approach, described in the SD-WAN / SD-Branch Architecture for MSSPs guide, is recommended when designing a secure SD-WAN solution. 

# Underlay

Determine the WAN links that will be used for the underlay network, such as your broadband link, MPLS, 4G/5G LTE connection, and others. 

For each link, determine the bandwidth, quality and reliability (packet loss, latency, and jitter), and cost. Use this information to determine which link to prefer, what type of traffic to send across the each link, and to help you the baselines for health-checks. 

# Overlay

VPN overlays are needed when traffic must travel across multiple sites. These are usually site-to-site IPsec tunnels that interconnect branches, datacenters, and the cloud, forming a hub-and-spoke topology. 

The management and maintenance of the tunnels should be considered when determining the overlay network requirements. Manual tunnel configuration might be sufficient in a small environment, but could become unmanageable as the environment size increases. ADVPN can be used to help scale the solution; see ADVPN on page 2924 for more information. 

# Routing

Traditional routing designs manipulate routes to steer traffic to different links. SD-WAN uses traditional routing to build the basic routing table to reach different destinations, but uses SD-WAN rules to steer traffic. This allows the steering to be based on criteria such as destination, internet service, application, route tag, and the health of the link. Routing in an SD-WAN solution is used to identify all possible routes across the underlays and overlays, which the FortiGate balances using ECMP. 

In the most basic configuration, static gateways that are configured on an SD-WAN member interface automatically provide the basic routing needed for the FortiGate to balance traffic across the links. As the number of sites and destinations increases, manually maintaining routes to each destination becomes difficult. Using dynamic routing to advertise routes across overlay tunnels should be considered when you have many sites to interconnect. 

# Security

Security involves defining policies for access control and applying the appropriate protection using the FortiGate's NGFW features. Efficiently grouping SD-WAN members into SD-WAN zones must also be considered. Typically, underlays provide direct internet access and overlays provide remote internet or network access. Grouping the underlays together into one zone, and the overlays into one or more zones could be an effective method. 

# SD-WAN

The SD-WAN pillar is the intelligence that is applied to traffic steering decisions. It is comprised of four primary elements: 

# l SD-WAN zones

SD-WAN is divided into zones. SD-WAN member interfaces are assigned to zones, and zones are used in policies as source and destination interfaces. You can define multiple zones to group SD-WAN interfaces together, allowing logical groupings for overlay and underlay interfaces. Routing can be configured per zone. 

See SD-WAN members and zones on page 969. 

# l SD-WAN members

Also called interfaces, SD-WAN members are the ports and interfaces that are used to run traffic. At least one interface must be configured for SD-WAN to function. 

See Underlay on page 959. 

# l Performance SLAs

Also called health-checks, performance SLAs are used to monitor member interface link quality, and to detect link failures. When the SLA falls below a configured threshold, the route can be removed, and traffic can be steered to different links in the SD-WAN rule. 

SLA health-checks use active or passive probing: 

l Active probing requires manually defining the server to be probed, and generates consistent probing traffic. 

l Passive probing uses active sessions that are passing through firewall policies used by the related SD-WAN interfaces to derive health measurements. It reduces the amount of configuration, and eliminates probing traffic. See Passive WAN health measurement on page 999 for details. 

See SD-WAN performance SLA on page 985. 

# l SD-WAN rules

Also called services, SD-WAN rules control path selection. Specific traffic can be dynamically sent to the best link, or use a specific route. 

Rules control the strategy that the FortiGate uses when selecting the outbound traffic interface, the SLAs that are monitored when selecting the outgoing interface, and the criteria for selecting the traffic that adheres to the rule. When no SD-WAN rules match the traffic, the implicit rule applies. 

See SD-WAN rules on page 1022. 

# SD-WAN designs and architectures

The core functionalities of Fortinet's SD-WAN solution are built into the FortiGate. Whether the environment contains one FortiGate, or one hundred, you can use SD-WAN by enabling it on the individual FortiGates. 

At a basic level, SD-WAN can be deployed on a single device in a single site environment: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/0338d67834998986b41eff0c0cd3ad307748660df48d86bc0dc91bb7ff46ea37.jpg)


At a more advanced level, SD-WAN can be deployed in a multi-site, hub and spoke environment: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/51b8aa27a5df9b829c800a1efeab5cff71c3d0eb6e100a26991d87559072beba.jpg)


At an enterprise or MSSP level, the network can include multiple hubs, possibly across multiple regions: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/dbdc341c476fea534db5de3e4dde89743b43a74aac933cd03e2cf9f9e341d566.jpg)


For more details, see the SD-WAN / SD-Branch Architecture for MSSPs guide. 

# SD-WAN quick start

This section provides an example of how to start using SD-WAN for load balancing and redundancy. In this example, two ISP internet connections, wan1 (DHCP) and wan2 (static), use SD-WAN to balance traffic between them at $50 \%$ each. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/79b78b4c19c120ff9b913b687fcd112b4b7761f685e5a2631a2aa121ab4f685c.jpg)


1. Underlay on page 959 

2. Overlay on page 960 

3. Routing on page 960 

4. Security on page 961 

5. SD-WAN on page 961 

6. Results on page 964 

7. Configuring SD-WAN in the CLI on page 966 

# Underlay

First, SD-WAN must be enabled and member interfaces must be selected and added to a zone. The selected FortiGate interfaces can be of any type (physical, aggregate, VLAN, IPsec, and others), but must be removed from any other configurations on the FortiGate. 

In this step, two interfaces are configured and added to the default SD-WAN zone (virtual-wan-link) as SD-WAN member interfaces. This example uses a mix of static and dynamic IP addresses; your deployment could also use only one or the other. 

Once the SD-WAN members are created and added to a zone, the zone can be used in firewall policies, and the whole SD-WAN can be used in static routes. 

# To configure SD-WAN members:

1. Configure the wan1 and wan2 interfaces. See Interface settings on page 202 for details. 

a. Set the wan1 interface Addressing mode to DHCP and Distance to 10. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/e20d310608468cbcde6db278c77136b55768b6ad56dc55ecd578fcd8732f5242.jpg)


By default, Retrieve default gateway from server (defaultgw in the CLI) is enabled for DHCP interfaces. This enables using the default gateway information that is retrieved from the DHCP server to create a default route through the DHCP interface with the default administrative distance. 

The default administrative distance for DHCP interfaces is 5, and for static routes it is 10. It is important to account for this when configuring your SD-WAN for 50/50 load balancing by setting the DHCP interface's distance to 10. 

b. Set the wan2 interface IP/Netmask to 10.100.20.1 255.255.255.0. 

2. Go to Network $>$ SD-WAN, select the SD-WAN Zones tab, and click Create New $>$ SD-WAN Member. 

# Overlay

VPN overlays are utilized when traffic must travel securely between company sites, such as between a datacenter and a remote branch. In this example, the single site is concerned with only internet-destined traffic. Therefore there is no use for any VPN overlays. 

See SD-WAN cloud on-ramp on page 1480 for an example of adding an overlay to a single site SD-WAN implementation 

# Routing

You must configure a default route for the SD-WAN. The default gateways for each SD-WAN member interface do not need to be defined in the static routes table. FortiGate will decide what route or routes are preferred using Equal Cost Multi-Path (ECMP) based on distance and priority. 

# To create a static route for SD-WAN:

1. Go to Network $>$ Static Routes. 

2. Click Create New. The New Static Route page opens. 

3. Set Destination to Subnet, and leave the IP address and subnet mask as 0.0.0.0/0.0.0.0. 

4. In the Interface field select an SD-WAN zone. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/8aa5f7d5c56d50f0f6713ee1b2f2b21858de16d5ca2af064593c34452887e146.jpg)


5. Ensure that Status is Enabled. 

6. Click OK. 

By default, a static route or the default route outgoing through an SD-WAN zone have an administrative distance of 1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/8a1e533deb7155970bf4a0c1f2ee05f0c47896ff0910a979d3cab7c74bebdf7d.jpg)


# To change the default distance in the CLI:

```txt
config router static edit <static-route-entry> set distance <AD> next end 
```

# Security

SD-WAN zones can be used in policies as source and destination interfaces. Individual SD-WAN members cannot be used in policies. 

You must configure a policy that allows traffic from your organization's internal network to the SD-WAN zone. Policies configured with the SD-WAN zone apply to all SD-WAN interface members in that zone. 

# To create a firewall policy for SD-WAN:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. The New Policy page opens. 

3. Configure the following: 

<table><tr><td>Name</td><td>Enter a name for the policy.</td></tr><tr><td>Incoming Interface</td><td>internal</td></tr><tr><td>Outgoing Interface</td><td>virtual-wan-link</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Firewall / Network Options</td><td>Enable NAT and set IP Pool Configuration to Use Outgoing Interface Address.</td></tr><tr><td>Security Profiles</td><td>Apply profiles as required.</td></tr><tr><td>Logging Options</td><td>Enable Log Allowed Traffic and select All Sessions. This allows you to verify results later.</td></tr></table>

4. Enable the policy, then click OK. 

# SD-WAN

This section includes the following topics: 

l Members and zones on page 961 

l Performance SLAs on page 962 

l SD-WAN rules on page 963 

# Members and zones

First, SD-WAN must be enabled and member interfaces must be selected and added to a zone. The selected FortiGate interfaces can be of any type (physical, aggregate, VLAN, IPsec, and others), but must 

be removed from any other configurations on the FortiGate. 

In this step, two interfaces are configured and added to the default SD-WAN zone (virtual-wan-link) as SD-WAN member interfaces. This example uses a mix of static and dynamic IP addresses; your deployment could also use only one or the other. 

Once the SD-WAN members are created and added to a zone, the zone can be used in firewall policies, and the whole SD-WAN can be used in static routes. 

# To configure SD-WAN members:

1. Set the Interface to wan1. 

2. Leave SD-WAN Zone as virtual-wan-link. 

3. As wan1 uses DHCP, leave Gateway set to 0.0.0.0. 

If IPv6 visibility is enabled in the GUI, an IPv6 gateway can also be added for each member. See Feature visibility on page 3855 for details. 

4. Leave Cost as 0. 

The Cost field is used by the Lowest Cost (SLA) strategy. The link with the lowest cost is chosen to pass traffic. The lowest possible Cost is 0. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/ab5edbba0b382a63a69bc0184a63503eecfa21592483d5ff6960d45fef5647b1.jpg)


5. Set Status to Enable, and click OK. 

6. Repeat the above steps for wan2, setting Gateway to the ISP's gateway: 10.100.20.2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/53650021663b8ad95310777f0f8714a8ed2b9239468188abcc0783ef15944c5a.jpg)


# Performance SLAs

Performance SLA link monitoring measures the health of links that are connected to SD-WAN member interfaces by sending probing signals through each link to a server, and then measuring the link quality based on latency, jitter, and packet loss. If a link is broken, the routes on that link are removed and traffic is routed through other links. When the link is working again, the routes are re-enabled. This prevents traffic being sent to a broken link and lost. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/0a0f164e735ae75db89456905b88fb8c56a9adde100310e33a417d0caa3a4616.jpg)


In this example, the detection server IP address is 208.91.112.53. A performance SLA is created so that, if ping fails per the metrics defined, the routes to that interface are removed and traffic is detoured to the other interface. The ping protocol is used, but other protocols could also be selected as required. 

# To configure a performance SLA:

1. Go to Network $>$ SD-WAN, select the Performance SLAs tab, and click Create New. 

2. Enter a name for the SLA and set Protocol to Ping. 

3. In the Server field, enter the detection server IP address (208.91.112.53 in this example). 

4. In the Participants field, select Specify and add wan1 and wan2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/924b41380d03e4d4781322df952c797c37ebe19a72da9e3ddc68ca0b74abe0a9.jpg)


SLA targets are not required for link monitoring. 

5. Configure the required metrics in Link Status. 

6. Ensure that Update static route is enabled. This disables static routes for the inactive interface and restores routes on recovery. 

7. Click OK. 

# SD-WAN rules

SD-WAN rules define specific routing options to route traffic to an SD-WAN member. 

If no routing rules are defined, the default Implicit rule is used. It can be configured to use one of five different load balancing algorithms. See Implicit rule on page 1031 for more details and examples. 

This example shows four methods to equally balance traffic between the two WAN connections. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and edit the sd-wan rule to select the method that is appropriate for your requirements. 

l Source IP (CLI command: source-ip-based): 

Select this option to balance traffic equally between the SD-WAN members according to a hash algorithm based on the source IP addresses. 

l Session (weight-based): 

Select this option to balance traffic equally between the SD-WAN members by the session numbers ratio among its members. Use weight 50 for each of the 2 members. 

l Source-Destination IP (source-dest-ip-based): 

Select this option to balance traffic equally between the SD-WAN members according to a hash algorithm based on the source and destination IP addresses. 

l Volume (measured-volume-based): 

Select this option to balance traffic equally between the SD-WAN members according to the bandwidth ratio among its members. 

# Results

The following GUI pages show the function of the SD-WAN and can be used to confirm that it is setup and running correctly: 

l Performance SLA on page 964 

l Routing table on page 966 

l Firewall policy on page 966 

# Performance SLA

Go to Network $>$ SD-WAN, select the Performance SLAs tab, and select the SLA from the table (server in this example) to view the packet loss, latency, and jitter on each SD-WAN member in the health check server. 

# Packet loss

Select Packet Loss to see the percentage of packets lost for each member. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/4532a800e400ba75b63554d92ccba9b7830d10513577434f7e1edab05e07b699.jpg)


# Latency

Select Latency to see the current latency, in milliseconds, for each member. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/8cbc869c7f05e9f907d94b5e8be9b7fabc143535d3d4d3a3907f42873b7fb01e.jpg)


# Jitter

Select Jitter to see the jitter, in milliseconds, for each member. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/8e9747a427c8cbb3f8bef409b5c9dda40a08cfe899ad22e8faf205da91dcf23c.jpg)


# Routing table

Go to Dashboard $>$ Network and expand the Static & Dynamic widget to review all static and dynamic routes. For more information about the widget, see Static & Dynamic Routing monitor on page 142. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/e788515d6438be83b95b669aa3dcb06e82246c665b23d0dd62e3635ae4a131db.jpg)


# Firewall policy

Go to Policy & Objects $>$ Firewall Policy to review the SD-WAN policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/5446cf985ef63868533b27d3b7cd05cba30cd8cce334d60a5155ce97e090fac0.jpg)


# Configuring SD-WAN in the CLI

This example can be entirely configured using the CLI. 

# To configure SD-WAN in the CLI:

1. Configure the wan1 and wan2 interfaces: 

```txt
config system interface  
edit "wan1"  
set alias to_ISP1  
set mode dhcp  
set distance 10  
next  
edit "wan2"  
set alias to_ISP2  
set ip 10.100.20.1 255.255.255.0  
next  
end 
```

2. Enable SD-WAN and add the interfaces as members: 

```txt
config system sdwan  
set status enable  
config members  
edit 1  
    set interface "wan1"  
    next  
    edit 2  
    set interface "wan2"  
    set gateway 10.100.20.2  
    next  
end  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/8ee145e80c6330abb7753ac9f74d926a290be2b08948fbd7337b6f4da408577d.jpg)


If no SD-WAN zone is specified, members are added to the default virtual-wanlink zone. 

3. Create a static route for SD-WAN: 

```txt
config router static edit 1 set sdwan-zone "virtual-wan-link" next end 
```

4. Select the implicit SD-WAN algorithm: 

```txt
config system sdwan
    set load-balance-mode {source-ip-based | weight-based | source-dest-ip-based | measured-volume-based}
end 
```

5. Create a firewall policy for SD-WAN: 

```tcl
config firewall policy  
edit <policy_id>  
set name <policy_name>  
set srcintf "internal"  
set dstintf "virtual-wan-link"  
set srcaddr all  
set dstaddr all  
set action accept  
set schedule always  
set service ALL  
set utm-status enable  
set ssl-ssh-profile <profile_name>  
set av-profile <profile_name>  
set webfilter-profile <profile_name>  
set dnsfilter-profile <profile_name>  
set emailfilter-profile <profile_name> 
```

```txt
set ips_sensor <sensor_name>  
set application-list <app_list>  
set voip-profile <profile_name>  
set logtraffic all  
set nat enable  
set status enable  
next  
end 
```

6. Configure a performance SLA: 

```txt
config system sdwan  
config health-check  
edit "server"  
set server "208.91.112.53"  
set update-static-route enable  
set members 1 2  
next  
end  
end 
```

# Results

To view the routing table: 

get router info routing-table all   
Routing table for VRF $\coloneqq 0$ Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O-OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default $\mathsf{S}^{*}$ 0.0.0.0/0 [1/0] via 172.16.20.2, wan1 [1/0] via 10.100.20.2, wan2   
C 10.100.20.0/24 is directly connected, wan2   
C 172.16.20.2/24 is directly connected, wan1   
C 192.168.0.0/24 is directly connected, internal 

To diagnose the Performance SLA status: 

```python
FGT # diagnose sys sdwan health-check  
Health Check(server):  
Seq(1): state(alive), packet-loss(0.000%) latency(15.247), jitter(5.231) sla_map=0x0  
Seq(2): state(alive), packet-loss(0.000%) latency(13.621), jitter(6.905) sla_map=0x0 
```

# SD-WAN members and zones

SD-WAN bundles interfaces together into zones. Interfaces are first configured as SD-WAN members. This does not change the interface, it just allows SD-WAN to reference the interface as a member. SD-WAN member interfaces can be any interface supported by FortiGates, such as physical ports, VLAN interfaces, LAGs, IPsec tunnels, GRE tunnels, IPIP tunnels, and FortiExtender interfaces. Once SD-WAN members are configured, they can be assigned to a zone. Zones are used in policies as source and destination interfaces, in static routes, and in SD-WAN rules. 

Multiple zones can be used to group SD-WAN interfaces for logical scenarios, such as overlay and underlay interfaces. Using multiple zones in policies allows for more granular control over functions like resource access and UTM access. Individual SD-WAN member interfaces cannot be used directly in policies, but they can be moved between SD-WAN zones at any time. If a member interface requires a special SD-WAN consideration, it can be put into an SD-WAN zone by itself. 

SD-WAN zones and members can be used in IPv4 and IPv6 static routes to make route configurations more flexible. SD-WAN zones and members can be used in SD-WAN rules to simplify the rule configuration. See Specify an SD-WAN zone in static routes and SD-WAN rules on page 976 for more information. 

SD-WAN zones can also be specified as interfaces in Local In policies, DoS policies, Multicast policies, TTL policies, and central SNAT maps. See Specify SD-WAN zones in some policies on page 983 for more information. 

When the Security Fabric is configured, SD-WAN zones are included in the Security Fabric topology views. 

Starting in FortiOS 7.6.5, some FortiGate models with two WAN interfaces have a default SD-WAN configuration. See Default SD-WAN configuration on FortiGate models with two WAN ports NEW on page 116 for more information. 

# Topology

This topology is used in the following procedures: 

l Configuring SD-WAN member interfaces 

l Configuring SD-WAN zones 

l Using SD-WAN zones 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/efbf4f470afa33f6031a7614a6597ac9b2e37dbd81bceb8882ba3ca37235c840.jpg)


# Configuring SD-WAN member interfaces

When configuring SD-WAN zones and members, it does not matter what order they are defined. In this example, the members are defined first, and they will be placed temporarily in the default zone called virtual-wan-link. A zone must be defined when creating a member, and the overlay and underlay zones will created in the next procedure. It is standard practice to create SD-WAN members for each underlay and overlay interface, as most SD-WAN implementations apply SD-WAN intelligence to both underlay and overlay networks. 

The following options can be configured for SD-WAN members: 

<table><tr><td>GUI option</td><td>CLI option</td><td>Description</td></tr><tr><td>Interface</td><td>interface</td><td>Select the interface to use as an SD-WAN member. Optionally, select None in the GUI to not use an interface yet.</td></tr><tr><td>SD-WAN Zone</td><td>zone</td><td>Select the destination zone if it exists at the time of member creation. Otherwise, the default virtual-wan-link zone is applied.A new zone can be created within the GUI dropdown field.</td></tr><tr><td>Gateway/IPv6 Gateway</td><td>gateway/gateway6</td><td>Enter the default gateway for the interface. For interfaces that already have a default gateway, such as those configured using DHCP, this field is pre-populated in the GUI.</td></tr><tr><td>Cost</td><td>cost</td><td>Enter the cost of the interface for services in SLA mode (0 - 4294967295, default = 0). A lower cost has a higher preference.</td></tr><tr><td>Fallback priority</td><td>priority</td><td>Enter the priority of the interface for IPv4 (1 - 65535, default = 1). The priority is used in the static route created for the SD-WAN member interface and in SD-WAN rules (including the implicit rule). When priority is used to determine the best route, the lower value takes precedence.</td></tr><tr><td>Status</td><td>status</td><td>Enable or disable the interface in SD-WAN.</td></tr><tr><td>n/a</td><td>source/source6</td><td>Set the source IP address used in the health check packet to the server.</td></tr></table>

# To configure the SD-WAN members and add them to the default zone in the GUI:

1. Go to Network $>$ SD-WAN, select the SD-WAN Zones tab, and click Create New $>$ SD-WAN Member. 

2. Set the Interface to WAN1. 

3. Leave the SD-WAN Zone as virtual-wan-link. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a2cd68da3650206f2f17a037c7f28fef2d8a92c3ee189e58164dbb8fea48f460.jpg)


4. Click OK. 

5. Repeat these steps to create SD-WAN members for the WAN2, VPN1, and VPN2 interfaces. 

# To configure the SD-WAN members and add them to the default zone in the CLI:

config system sdwan config members 

```txt
edit 1 set interface"WAN1" set zone "virtual-wan-link" next edit 2 set interface"WAN2" set zone "virtual-wan-link" next edit 3 set interface"VPN1" set zone "virtual-wan-link" next edit 4 set interface"VPN2" set zone "virtual-wan-link" next end end 
```

# Configuring SD-WAN zones

While SD-WAN zones are primarily used to logically group interfaces that are often used for the same purpose (such as WAN1 and WAN2), sometimes an SD-WAN zone can have a single member. This is due to the constraint that SD-WAN members may not be referenced directly in policies; however, SD-WAN members can be referenced directly in SD-WAN rules. 

In this example, two zones named Overlay and Underlay are configured, and the member interfaces are added to their respective zones. 

# To configure the SD-WAN zones in the GUI:

1. Go to Network $>$ SD-WAN and select the SD-WAN Zones tab. 

2. Click Create New $>$ SD-WAN Zone. 

3. Enter the Name, Underlay. 

4. Set the Interface members to WAN1 and WAN2. 

New SD-WAN Zone 

Name 

Interface members 

Underlay 

WAN1 

WAN2 

+ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/cfad040181d137719a2ef578c5524982865ca7738d8a49ee4287ac8eec53be4f.jpg)


API Preview 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/d6bdd4722812ab8aa3b29d755a4fe031fc85852bf7397693431a01a7fb0a5cb1.jpg)


Edit in CLI 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/f470459c5a7edf3ec8d771ad871d454193d0947f8ca2006c2b45712796f50202.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/aefc8c52f325bca14c7dbb93f2e162dfde94c3d977c67870251d57688850f9b8.jpg)


Relevant Documentation 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/101047524bf7cf156b39081b25f9ce51140f57c6a87834b917ec4abcf44edd08.jpg)


Video Tutorials 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/41169d812bbeef53e94a989a42ac67832715d58c9a0807d8c65137e86fe14dfe.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/020b083d095fb5ab5bbe25f386aac857811ed367f092d6ade8f8b862eef50feb.jpg)


Join the Discussion 

Cancel 

5. Click OK. 

6. Repeat these steps to configure the Overlay zone with members VPN1 and VPN2. 

# To configure the SD-WAN zones in the CLI:

# 1. Configure the SD-WAN zones:

```txt
config system sdwan  
config zone  
edit "Overlay"  
next  
edit "Underlay"  
next  
end  
end 
```

# 2. Add the member interfaces to their respective zones:

```txt
config system sdwan  
config members  
edit 1  
set interface WAN1  
set zone "Underlay"  
next  
edit 2  
set interface WAN2  
set zone "Underlay"  
next  
edit 3  
set interface VPN1  
set zone "Overlay"  
next  
edit 4  
set interface VPN2  
set zone "Overlay"  
next  
end  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/39f5d6b94dc9aeb756839cc7cce53d84784b2b0fe9fa75f3c7556d3a90e6910c.jpg)


In the config zone settings, there is a service-sla-tie-break parameter that includes three options for the tie-break method used when multiple interfaces in a zone are eligible for traffic: 

l cfg-order: members that meet the SLA are selected in the order they are configured (default). 

l fib-best-match: members that meet the SLA are selected that match the longest prefix in the routing table. 

l input-device: members that meet the SLA are selected by matching the input device. 

See Overlay stickiness on page 1409 for more information. 

# Using SD-WAN zones

Once SD-WAN zones are defined, they can be used in firewall policies. This section covers three policy scenarios: 

l Datacenter resource access 

l Direct internet access 

l Remote internet access 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/3ef34fb425b665eadfa71c61c82b1bd65eec4ee688b924f04099d3ed2571a967.jpg)


SD-WAN zones are a critical component of SD-WAN rules. See Fields for configuring WAN intelligence on page 1028 for more information. 

# Datacenter resource access

Datacenter resources are made available through the VPN branches or overlay. In this example, there are two SD-WAN members in the overlay zone that the branch FortiGate can use to route traffic to and from the datacenter resource. The overlay zone is used as the destination in the firewall policy. 

# To configure the firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>DC_Access</td></tr><tr><td>Incoming Interface</td><td>LAN</td></tr><tr><td>Outgoing Interface</td><td>Overlay</td></tr><tr><td>Source</td><td>Branch_LAN</td></tr><tr><td>Destination</td><td>DC_LAN</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

3. Configure the other settings as needed. 

4. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/ec7e21d18cef98228b79e4cca623e7bc3429c65887a7f0a6710e7006ec06b1b4.jpg)


This firewall policy allows traffic to any interfaces included in the zone. The SD-WAN rules contain the intelligence used to select which members in the zone to use. 

# Direct internet access

Direct internet access (DIA) is how a branch may access resources contained on the public internet. This can be non-business resources (such as video streaming sites), or publically available business resources 

(such as vendor portals). 

# To configure the firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>DIA</td></tr><tr><td>Incoming Interface</td><td>LAN</td></tr><tr><td>Outgoing Interface</td><td>Underlay</td></tr><tr><td>Source</td><td>Branch_LAN</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

3. Configure the other settings as needed. 

4. Click OK. 

# Remote internet access

Remote internet access (RIA) is the ability for a branch location to route public internet access requests across the overlay and out one of the hub's (or datacenter's) WAN interfaces. This option is effective when a branch has a WAN circuit with a local ISP and a second circuit that is private, such as MPLS. When the WAN circuit goes down, it is possible to send traffic through the hub using the MPLS overlay. 

# To configure the firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>RIA</td></tr><tr><td>Incoming Interface</td><td>LAN</td></tr><tr><td>Outgoing Interface</td><td>Overlay</td></tr><tr><td>Source</td><td>Branch_LAN</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

3. Configure the other settings as needed. 

4. Click OK. 

# Specify an SD-WAN zone in static routes and SD-WAN rules

SD-WAN zones can be used in IPv4 and IPv6 static routes, and in SD-WAN service rules. This makes route configuration more flexible, and simplifies SD-WAN rule configuration. 

# To configure an SD-WAN zone in a static route in the GUI:

1. Go to Network $>$ Static Routes 

2. Edit an existing static route, or click Create New to create a new route. 

3. Set Interface to one or more SD-WAN zones. 

New Static Route 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/cc7c7a24a60df79b5666ade5e40f9cf49253e70686976acf6ed6269a61947ba3.jpg)


4. Configure the remaining settings are required. 

5. Click OK. 

# To configure an SD-WAN zone in a static route in the CLI:

config router{static|static6} edit 1 set sdwan-zone $\langle$ zone $\rangle$ zone>... next end 

# To configure an SD-WAN zone in an SD-WAN rule in the GUI:

1. Go to Network $>$ SD-WAN and select the SD-WAN Rules tab 

2. Edit an existing rule, or click Create New to create a new rule. 

3. In the Zone preference field add one or more SD-WAN zones. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/99c55cae54ad3d305dbdeee2daff140f9c2bd643cee1b8c95cbb52d78cafed23.jpg)


4. Configure the remaining settings are needed. 

5. Click OK. 

# To configure an SD-WAN zone in an SD-WAN rule in the CLI:

```txt
config system sdwan config service edit 1 set priority-zone zone> next end end 
```

# Examples

In these two examples, three SD-WAN members are created. Two members, port13 and port15, are in the default zone (virtual-wan-link), and the third member, to_FG_B_root, is in the SASE zone. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/7d867924a6ad60f3046b6d48da424444e998206fb9842016bcaffc958f9f58d5.jpg)


# Example 1

In this example: 

l Two service rules are created. Rule 1 uses the virtual-wan-link zone, and rule 2 uses the SASE zone. 

l Two IPv4 static routes are created. The first route uses the virtual-wan-link zone, and the second route uses the SASE zone. 

# To configure the SD-WAN:

1. Assign port13 and port15 to the virtual-wan-link zone and to_FG_B_root to the SASE zone: 

```tcl
config system sdwan  
set status enable  
config members  
edit 1  
    set interface "port13"  
    set zone "virtual-wan-link"  
    set gateway 10.100.1.1  
next  
edit 2  
    set interface "port15"  
    set zone "virtual-wan-link"  
    set gateway 10.100.1.5  
next  
edit 3  
    set interface "to_FG_B_root"  
    set zone "SASE"  
next  
end  
end 
```

2. Create two service rules, one for each SD-WAN zone: 

```txt
config system sdwan  
config service  
edit 1  
set dst "10.100.20.0"  
set priority-zone "virtual-wan-link"  
next  
edit 2  
set internet-service enable  
set internet-service-name "Fortinet-FortiGuard"  
set priority-zone "SASE"  
next  
end  
end 
```

3. Configure static routes for each of the SD-WAN zones: 

```txt
config router static  
edit 1  
set distance 1  
set sdwan-zone "virtual-wan-link"  
next  
edit 2  
set dst 172.16.109.0 255.255.255.0  
set distance 1  
set sdwan-zone "SASE"  
next  
end 
```

# To verify the results:

1. Check the service rule 1 diagnostics: 

diagnose sys sdwan service4 1   
Service(1):Address Mode(IPV4) flags $= 0\times 200$ use-shortcut-sla Gen(1)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(0:1->65535)，Mode(manual) Members(2): 1:Seq_num(1 port13)，alive,selected 2:Seq_num(2 port15)，alive,selected Dst address(1): 10.100.20.0-10.100.20.255 

Both members of the virtual-wan-link zone are selected. In manual mode, the interface members are selected based on the member configuration order. In SLA and priority mode, the order depends on the link status. If all of the link statuses pass, then the members are selected based on the member configuration order. 

2. Check the service rule 2 diagnostics: 

```python
# diagnose sys sdwan service4 2
Service(2): Address Mode(IPV4) flags=0x200 use-shortcut-sla
Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
Members(1):
    1: Seq_num(3 to_FG_B_root), alive, selected
    Internet Service(1): Fortinet-FortiGuard(1245324,0,0,0) 
```

The member of the SASE zone is selected. 

3. Review the routing table: 

get router info routing-table static   
Routing table for VRF $\coloneqq 0$ $\mathsf{S}^{*}$ 0.0.0.0/0 [1/0] via 10.100.1.1, port13 [1/0] via 10.100.1.5, port15   
S 172.16.109.0/24 [1/0] via 172.16.206.2,to_FG_B_root 

The default gateway has the members from the virtual-wan-link zone, and the route to 172.16.10.9.0/24 has the single member from the SASE zone. 

# Example 2

In this example, two IPv6 static routes are created. The first route uses the virtual-wan-link zone, and the second route uses the SASE zone. 

# To configure the SD-WAN:

1. Configure port13 and port15 with IPv6 addresses and assign them to the virtual-wan-link zone, and assign to_FG_B_root to the SASE zone: 

```txt
config system sdwan set status enable 
```

```tcl
config members  
edit 1  
set interface "port13"  
set zone "virtual-wan-link"  
set gateway6 2004:10:100:1::1  
set source6 2004:10:100:1::2  
next  
edit 2  
set interface "port15"  
set zone "virtual-wan-link"  
set gateway6 2004:10:100:1::5  
set source6 2004:10:100:1::6  
next  
edit 3  
set interface "to_FG_B_root"  
set zone "SASE"  
next  
end  
end 
```

2. Configure IPv6 static routes for each of the SD-WAN zones: 

```txt
config router static6  
edit 1  
set distance 1  
set sdwan-zone "virtual-wan-link"  
next  
edit 2  
set dst 2003:172:16:109::/64  
set distance 1  
set sdwan-zone "SASE"  
next  
end 
```

# To verify the results:

1. Review the routing table: 

get router info6 routing-table static   
Routing table for VRF $\coloneqq 0$ $\mathsf{S}^{*}$ ：/0[1/0]via2004:10:100:1::1,port13，00:20:51,[1024/0][1/0]via2004:10:100:1::5,port15，00:20:51,[1024/0]   
S 2003:172:16:109:/64[1/0]via：ac10:ce02,to_FG_B_root，00:20:51，[1024/0]   
S 2003:172:16:209:/64[5/0]via：ac10:ce02,to_FG_B_root，14:40:14，[1024/0] 

The IPv6 default route includes the members from the virtual-wan-link zone, and the route to 2003:172:16:109::/64 has the single member from the SASE zone. 

# Defining a preferred source IP for local-out egress interfaces on SD-WAN members

The preferred source IP can be configured on SD-WAN members so that local-out traffic is sourced from that IP. In the following example, two SD-WAN members (port5 and port7) will use loopback1 and loopback2 as sources instead of their physical interface address. A static route is created for destination 200.0.0.0/24 to use the virtual-wan-link. In turn, the FortiGate will create two ECMP routes to the member gateways and source the traffic from the loopback IPs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/c0ee36f8a172a89567be8a739abd44b076161201bffff9bf29a863d2e9d70dd1.jpg)


# To configure preferred source IPs for SD-WAN members:

1. Configure the SD-WAN members and other settings: 

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "port5"  
set gateway 10.100.1.1  
set preferred-source 1.1.1.1  
set source 1.1.1.1  
next  
edit 2  
set interface "port7"  
set gateway 10.100.1.5  
set preferred-source 1.1.1.2  
set source 1.1.1.2  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/84f554a674965c2d780d40e51a0284aa2c3b71105ec739257ad184c5b34fe597.jpg)


In the SD-WAN config members settings, configuring the source for the health check probes is still required. SD-WAN adds dedicated kernel routes (proto $= 1 7$ ) for the health checks using the interface IP or source IP when specified. To view the kernel routes, use diagnose ip route list. 

2. Configure the static route: 

```txt
config router static  
edit 2000  
set dst 200.0.0.0 255.255.255.0  
set distance 1  
set sdwan-zone "virtual-wan-link"  
next  
end 
```

# To verify the configuration:

1. Verify the kernel routing table for 200.0.0.0/24: 

```shell
get router info kernel | grep -A 2 200.0.0.0/24  
tab=254 vf=0 scope=0 type=1 proto=1 prio=1 0.0.0.0/0.0.0.0/0->200.0.0.0/24 pref=0.0.0.0  
gwy=10.100.1.1 flag=14 hops=255 oif=13.port5) pref=1.1.1.1  
gwy=10.100.1.5 flag=14 hops=254 oif=15.port7) pref=1.1.1.2 
```

2. Verify the routing table for 200.0.0.0/24: 

get router info routing-table details 200.0.0.0/24   
Routing table for VRF $\equiv$ 0   
Routing entry for 200.0.0.0/24 Known via "static",distance 1, metric 0, best \* vrf 0 10.100.1.1, via port5, prefix 1.1.1.1 \* vrf 0 10.100.1.5, via port7, prefix 1.1.1.2 

3. Run a sniffer trace after some traffic passes. 

a. When traffic leaves port5: 

```markdown
# diagnose sniffer packet any "host 200.0.0.1" 4
interfaces=[any]
filters=[host 200.0.0.1]
6.592488 port5 out 1.1.1.1 -> 200.0.0.1: icmp: echo request
7.592516 port5 out 1.1.1.1 -> 200.0.0.1: icmp: echo request
8.592532 port5 out 1.1.1.1 -> 200.0.0.1: icmp: echo request 
```

b. When traffic leaves port7: 

```txt
diagnose sniffer packet any "host 200.0.0.1" 4 interfaces=[any] filters=[host 200.0.0.1] 75.664173 port7 out 1.1.1.2 -> 200.0.0.1: icmp: echo request 76.664194 port7 out 1.1.1.2 -> 200.0.0.1: icmp: echo request 
```

Traffic exiting each interface is sourced from the corresponding loopback IP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/bea7febd2df3a68d316f73d24a8b893d69faec1aeea0d7c32e21251b6ee4caab.jpg)


Individual source IP commands, such as FortiManager source IP and FortiAnalyzer source IP, take precedence over these preferred-source configurations. 

# Specify SD-WAN zones in some policies

SD-WAN zones can be specified as interfaces in Local In policies, DoS policies, Multicast policies, TTL policies, and central SNAT maps. This simplifies policy management and improves operational efficiency. 

```txt
config firewall local-in-policy edit <id> set intf <SD-WAN zone> next end   
end config firewall DoS-policy edit <id> set interface <SD-WAN zone> next end   
end config firewall interface-policy edit <id> set interface <SD-WAN zone> next   
end   
end config firewall multicast-policy edit <id> set srcintf <SD-WAN zone> set dstintf <SD-WAN zone> next   
end   
end config firewall ttl-policy edit <id> set srcintf <SD-WAN zone> next   
end   
end config firewall central-snat-map edit <id> set srcintf <SD-WAN zone> set dstintf <SD-WAN zone> next   
end 
```

# Example

To configure a use an SD-WAN zone as an interface in some policies: 

1. Configure an SD-WAN zone: 

```batch
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
edit "test" 
```

```txt
next   
end   
config members edit 1 set interface "agg1" set zone "test" set gateway 172.16.203.2 next edit 2 set interface "vlan100" set zone "test" set gateway 172.16.206.2 next   
end   
end 
```

2. Use that SD-WAN zone as an interface in policies: 

```txt
config firewalllocal-in-policy edit1 setintf"test" setsrcaddr"172.16.205.0" setdstaddr"all" setservice"ALL" setschedule"always" next   
end 
```

```ruby
config firewalldDoS-policy edit 1 setinterface"test" set srcaddr "172.16.205.0" set dstaddr "all" set service "ALL" config anomaly edit"tcp_syn_flood" set threshold 2000 next edit"tcp_port_scan" set threshold 1000 next edit"tcp_src_session" set threshold 5000 next end next end 
```

```txt
config firewallinterface-policyedit1 
```

```txt
set interface "test" set srcaddr "172.16.205.0" set dstaddr "all" set service "ALL" next end 
```

```txt
config firewallmulticast-policy edit1 setsrcintf"test" setdstintf"any" set srcaddr "172.16.205.0" set dstaddr"all" next   
end 
```

```ruby
config firewallt1-policy edit 1 set srcintf"test" set srcaddr "172.16.205.0" set service"ALL" set schedule"always" set ttl5 next   
end 
```

```txt
config firewall central-snat-map edit 1 set srcintf any set dstintf "test" set orig-addr "all" set dst-addr "172.16.205.0" next end 
```

# SD-WAN performance SLA

Performance SLAs are used to measure the health of links that are connected to SD-WAN member interfaces by either sending probing signals through each link to a server, or using session information that is captured by firewall policies (see Passive WAN health measurement on page 999 for information), and measuring the link quality based on latency, jitter, and packet loss. If a link fails all of the health checks, the routes on that link are removed from the SD-WAN link load balancing group, and traffic is routed through other links. When the link passes SLA, the routes are reestablished. This prevents traffic from being sent to a broken link and getting lost. 

The following topics provide instructions on configuring performance SLA: 

l Performance SLA overview on page 986 

l Link health monitor on page 991 

l Monitoring performance SLA on page 994 

l Passive WAN health measurement on page 999 

l Passive health-check measurement by internet service and application on page 1005 

l Mean opinion score calculation and logging in performance SLA health checks on page 1009 

l SD-WAN application monitor using FortiMonitor on page 1012 

l Classifying SLA probes for traffic prioritization on page 1017 

# Performance SLA overview

Performance SLAs consist of three parts: 

l Health checks 

l SLA targets 

l Link status 

# Health checks

A health check is defined by a probe mode, protocol, and server. These three options specify what resource is being evaluated and how the evaluation is done. Each health check should be configured specifically for that resource, so the probe mode, protocol and server should be tailored for the particular service. For example, the health check for a VoIP service will differ than one for a database replication service. 

Performance SLA participants are the interfaces that will be evaluated for a given health check. They must be SD-WAN member interfaces, but do not have to belong to the same zone. When selecting participants, only select participants that you expect the service communications to use. For example, a health check for a corporate resource might only use the overlay to access the service. Therefore, you would only add the VPN interfaces as participants. 

There are five predefined performance SLA profiles for newly created VDOMs or factory reset FortiGate devices: DNS, FortiGuard, Gmail, Google Search, and Office 365. These performance SLA profiles provide Fortinet recommended settings for common services. To complete the performance SLA configuration, add the participants for the service. You can adjust the default settings to suit your needs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/9dec1c78218ca1c7c6494a8603edb50e7072505e6ab5a4a2271d04c811830db5.jpg)


Bandwidth limits and traffic prioritization can be enabled using SLA probe classification. The class-id command can be used to assign a class ID to SLA probes. Class IDs then guarantee that assigned bandwidth is honored when traffic congestion occurs. See Classifying SLA probes for traffic prioritization on page 1017. 

# Probe mode

The probe mode can be set to active, passive, or prefer passive. 

In active mode, the FortiGate sends a packet of the type specified by the protocol setting towards the defined server. This allows you to evaluate the path to the destination server using the protocol that 

matches the service provided by the server. Active probing does add some overhead in the form of health check probes (and additional configurations to define the probe type and server), but it has the benefit of constantly measuring the performance of the path to the server. This can be beneficial when reviewing historical data. 

In passive mode, session information captured by firewall policies is used to determine latency, jitter, and packet loss. This has the added benefit of not generating additional traffic, and does not require the performance SLA to define a specific server for measurement. Instead, the SD-WAN rule must define the traffic to evaluate, and the firewall policy permitting the traffic must have a setting enabled. See Passive WAN health measurement on page 999 and Passive health-check measurement by internet service and application on page 1005 for more information. 

Prefer passive mode is a combination of active and passive modes. Health is measured using traffic when there is traffic, and using probes when there is no traffic. A protocol and server must be configured. 

# Protocol

Health checks support a variety of protocols and protocol specific options. The most commonly used protocols (ping, HTTP, and DNS) can be configured in the GUI when creating a new performance SLA on the Network $>$ SD-WAN > Performance SLAs page. The following protocols and options can be configured in the CLI using the set protocol <option> parameter: 

<table><tr><td>ping</td><td>Use PING to test the link with the server.</td></tr><tr><td>tcp-echo</td><td>Use TCP echo to test the link with the server.</td></tr><tr><td>udp-echo</td><td>Use UDP echo to test the link with the server.</td></tr><tr><td>http</td><td>Use HTTP-GET to test the link with the server.</td></tr><tr><td>https</td><td>Use HTTPS-GET to test the link with the server.</td></tr><tr><td>twamp</td><td>Use TWAMP to test the link with the server.</td></tr><tr><td>dns</td><td>Use DNS query to test the link with the server. The FortiGate sends a DNS query for an A Record and the response matches the expected IP address.</td></tr><tr><td>tcp-connect</td><td>Use a full TCP connection to test the link with the server. The method to measure the quality of the TCP connection can be: 
• half-open: FortiGate sends SYN and gets SYN-ACK. The latency is based on the round trip between SYN and SYN-ACK (default). 
• half-close: FortiGate sends FIN and gets FIN-ACK. The latency is based on the round trip between FIN and FIN-ACK.</td></tr><tr><td>ftp</td><td>Use FTP to test the link with the server. The FTP mode can be: 
• passive: The FTP health-check initiates and establishes the data connection (default). 
• port: The FTP server initiates and establishes the data connection.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/daa95c2434280bdf4f44dd0d980476aa3e94e3c1868eefb985502829e07aabaa.jpg)


SD-WAN health checks can generate traffic that becomes quite high as deployments grow. Take this into consideration when setting DoS policy thresholds. For details on setting DoS policy thresholds, refer to DoS policy on page 1745. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/8141b5d03b25e03f53556e5769fecfd9fa4ddd52d9b5a2cab7f8fae1ddedb78d.jpg)


The default FortiGuard, Google Search, and Office 365 performance SLA profiles use HTTPS. 


To use UDP-echo and TCP-echo as health checks:


```txt
config system sdwan   
set status enable   
config health-check edit "h4udp1" set protocol udp-echo set port 7 set server <server> next edit "h4.tcp1" set protocol tcp-echo set port 7 set server <server> next edit "h6udp1" set addr-mode ipv6 set server "2032:::12" set protocol udp-echo set port 7 next end end 
```


To use DNS as a health check, and define the IP address that the response must match:


```txt
config system sdwan   
set status enable   
config health-check edit "h4_dns1" set protocol dns set dns-request-domain "ip41.forti2.com" set dns-match-ip 1.1.1.1 next edit "h6_dns1" set addr-mode ipv6 set server "2000::15.1.1.4" set protocol dns set port 53 set dns-request-domain "ip61.xxx.com" next end 
```


To use TCP Open (SYN/SYN-ACK) and TCP Close (FIN/FIN-ACK) to verify connections:


```txt
config system sdwan   
set status enable   
config health-check edit "h4.tcpconnect1" set protocol tcp-connect set port 443 set quality-measured-method {half-open | half-close} set server <server> next edit "h6.tcpconnect1" set addr-mode ipv6 set server "2032::13" set protocol tcp-connect set port 444 set quality-measured-method {half-open | half-close} next end 
```


To use active or passive mode FTP to verify connections:


```txt
config system sdwan   
set status enable   
config health-check edit "h4 FTP1" set protocol ftp set port 21 set user "root" set password \*\*\*\*\*\*\*\*\* set ftp-mode{passive | port} set ftp-file "1.txt" set server next edit "h6 FTP1" set addr-mode ipv6 set server "2032::11" set protocol ftp set port 21 set user "root" set password \*\*\*\*\*\*\*\* set ftp-mode{passive | port} set ftp-file "2.txt" next end 
```

Health check probe packets support DSCP markers for accurate link performance evaluation for high priority applications. This allows the probe packet to match the real traffic it is providing measurements for, including how that traffic is shaped by upstream devices based on the DSCP markers. 

# To mark health check packets with DSCP:

```txt
config system sdwan config health-check edit <name> set diffservcode <6-bits_binary, 000000-111111> set protocol <option> next end   
end 
```

# Server

An IP address or FQDN can be defined as the server that the probe packets will be sent to. Up to two servers can be defined this way. When two servers are provided, both must fail in order for the health check to fail. This is to avoid a scenario where one remote server is down and causes a false positive that the link is down. The FortiGate can still use the interface associated with this health check to reach the remaining healthy server. 

The purpose of the server is not simply to measure the health of the link, but rather the health of the path to a resource. It is highly recommended to use an IP address or FQDN that reflects the resource so the traffic path is considered. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/f7c3cbb2515fe8db058ab35023f94869728dbd7657b8ad1c86418ea00882ad6f.jpg)


A server can only be used in one performance SLA at any given time. 

# SLA targets

SLA targets are a set of constraints that are used in SD-WAN rules to control the paths that traffic takes. The constraints are: 

l Latency threshold: latency for SLA to make a decision, in milliseconds (0 - 10000000, default $= 5$ ). 

l Jitter threshold: jitter for SLA to make a decision, in milliseconds (0 - 10000000, default $= 5$ ). 

l Packet loss threshold: packet loss for SLA to make a decision, in percentage (0 - 100, default $= 0$ ). 

These settings should be specific to the service whose performance is being considered. You should attempt to configure the constraints to be just under the maximum values for the application or service to function well. For example, if your application requires less than 100 ms latency, then you should configure the SLA target to be 90 ms. Misconfiguring these settings will cause the performance SLA to lose value. If the values are too tight, then you may have traffic flipping between links before necessary. If the values are too loose, then performance may be impacted and the FortiGate will do nothing about it. 

In the GUI, one SLA target can be configured, but additional targets can be configured in the CLI. Once a second target is configured in the CLI, additional targets can be configured from the GUI. Multiple SLA targets can be configured where a server provides multiple services that have different values for acceptable performance. For example, Google provides a DNS service and entertainment services (YouTube), so it is necessary to configure multiple SLA targets in this case since you can only configure a server in one performance SLA. 

# Link status

The Link Status section of the performance SLA configuration consists of three settings that determine the frequency that the link is evaluated, and the requirements to be considered valid or invalid: 

l Check interval: the interval in which the FortiGate checks the interface, in milliseconds (20 - 3600000, default $= 5 0 0$ ). If the protocol type is set to HTTP or HTTPS, the check interval is automatically increased to 120,000. 

l Failures before inactive: the number of failed status checks before the interface shows as inactive (1 - 3600, default $= 5$ ). This setting helps prevent flapping, where the system continuously transfers traffic back and forth between links. 

l Restore link after: the number of successful status checks before the interface shows as active (1 - 3600, default $= 5$ ). This setting also helps prevent flapping. 

When a participant becomes inactive, the performance SLA causes the FortiGate to withdraw all static routes associated with that interface. If there are multiple static routes using the same interface, they will all be withdrawn when the link monitor is failing. 

# Link health monitor

Performance SLA link health monitoring measures the health of links that are connected to SD-WAN member interfaces by either sending probing signals through each link to a server, or using session information that is captured on firewall policies (see Passive WAN health measurement on page 999 for information), and measuring the link quality based on latency, jitter, and packet loss. If a link fails all of the health checks, the routes on that link are removed from the SD-WAN link load balancing group, and traffic is routed through other links. When the link is working again the routes are reestablished. This prevents traffic being sent to a broken link and lost. 

When an SD-WAN member has multiple health checks configured, all of the checks must fail for the routes on that link to be removed from the SD-WAN link load balancing group. 

Two health check servers can be configured to ensure that, if there is a connectivity issue, the interface is at fault and not the server. A server can only be used in one health check. 

The FortiGate uses the first server configured in the health check server list to perform the health check. If the first server is unavailable, then the second server is used. The second server continues to be used until it becomes unavailable, and then the FortiGate returns to the first server, if it is available. If both servers are unavailable, then the health check fails. 

You can configure the protocol that is used for status checks, including: Ping, HTTP, HTTPS. DNS, TCP echo, UDP echo, two-way active measurement protocol (TWAMP), TCP connect, and FTP. In the GUI, only Ping, HTTP, and DNS are available. 

You can view link quality measurements by going to Network $>$ SD-WAN and selecting the Performance SLAs tab. The table shows the default health checks, the health checks that you configured, and information about each health check. The values shown in the Packet Loss, Latency, and Jitter columns are for the health check server that the FortiGate is currently using. The green up arrows indicate that the server is responding, and does not indicate if the health checks are being met. See Results on page 964 for more information. 

# To configure a link health monitor in the GUI:

1. Go to Network $>$ SD-WAN, select the Performance SLAs tab, and click Create New. 

2. Set a Name for the SLA. 

3. If enabled in Feature Visibility, set the IP Version. IPv6 does not support all of the protocols. 

4. Set the Probe mode: 

l Active: Send probes to determine link quality. 

l Passive: Use traffic to determine link quality. Enable passive health checks in policies to allow measurement. 

l Prefer Passive: Same as passive mode, but send probes when there is no traffic. 

5. Set the Protocol that you need to use for status checks: Ping, HTTP, or DNS. 

6. Set Server to the IP addresses of up to two servers that all of the SD-WAN members in the performance SLA can reach. If the Protocol is DNS, set the DNS Server to either the same as the system DNS, or specify the primary and secondary DNS servers. 

7. Set Participants to All SD-WAN Members, or select Specify to choose specific SD-WAN members. 

8. Set Enable probe packets to enable or disable sending probe packets. 

9. Configure SLA Target: 

If the health check is used in an SD-WAN rule that uses Manual or Best Quality strategies, enabling SLA Target is optional. If the health check is used in an SD-WAN rule that uses Lowest Cost (SLA) or Maximum Bandwidth (SLA) strategies, then SLA Target is enabled. 

When SLA Target is enabled, configure the following: 

l Latency threshold: Calculated based on last 30 probes (default $= 5 \mathsf { m s }$ ). 

l Jitter threshold: Calculated based on last 30 probes (default $= 5 { \mathsf { m } } { \mathsf { s } }$ ). 

l Packet Loss threshold: Calculated based on last 100 probes (default $=0 \%$ ). 

10. In the Link Status section configure the following: 

l Check interval: the interval in which the FortiGate checks the interface, in milliseconds (20 - 3600000, default $= 5 0 0$ ). 

l Failures before inactive: The number of failed status checks before the interface shows as inactive (1 - 3600, default $= 5$ ). This setting helps prevent flapping, where the system continuously transfers traffic back and forth between links 

l Restore link after: The number of successful status checks before the interface shows as active (1 - 3600, default $= 5$ ). This setting helps prevent flapping, where the system continuously transfers traffic back and forth between links 

11. In the Actions when Inactive section, enable Update static route to disable static routes for inactive interfaces and restore routes when interfaces recover. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/6e3f0193a6a52d3713d6639770bd71faafe14756a4abf878559c7a54ca9d2e51.jpg)


When a performance SLA is inactive or out-of-SLA, SD-WAN will not send traffic through the link that the performance SLA is evaluating. Enabling Update static route applies the SD-WAN logic to every traffic flow, whether or not it is steered by SD-WAN. When you enable Update static route, you must carefully consider the consequence for overlay tunnels. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/3e11241589ab66e8e0c34bd8cd59280327c258230a3dd6deac12b9246eb7a0eb.jpg)


# 12. Click OK.

# To configure a link health monitor in the CLI:

```txt
config system sdwan config health-check edit "PingSLA" set addr-mode {ipv4 | ipv6} set server <server1_IP_address> <server2_IP_address> set detect-mode {active | passive | prefer-passive | remote | agent-based} set protocol {ping | tcp-echo | udp-echo | http | https| twamp | dns | tcp-connect | ftp} set ha-priority <integer> set probe-count <integer> set probe-packets {enable | disable} set probe-timeout <integer> set agent-probe-timeout <integer> set remote-probe-timeout <integer> set interval <integer> set failtime <integer> set recoverytime <integer> set diffservcode <binary> set update-static-route {enable | disable} set update-cascade-interface {enable | disable} set sla-fail-log-period <integer> set sla-pass-log-period <integer> set threshold-warning-packetloss <integer> set threshold-alert-packetloss <integer> set threshold-warning-latency <integer> set threshold-alert-latency <integer> set threshold-warning-jitter <integer> set threshold-alert-jitter <integer> set vrf <integer> set source <ip address> 
```

```txt
set members <member_number> ... <member_number>  
config sla  
edit 1  
    set link-cost-factor {latency jitter packet-loss}  
    set latency-threshold <integer>  
    set jitter-threshold <integer>  
    set packetloss-threshold <integer>  
    next  
    end  
    next  
    end  
    end 
```

Additional settings are available for some of the protocols: 

<table><tr><td>Protocol</td><td>Additional options</td></tr><tr><td rowspan="4">http, https</td><td>port &lt;port_number&gt;</td></tr><tr><td>http-get &lt;url&gt;</td></tr><tr><td>http-agent &lt;string&gt;</td></tr><tr><td>http-match &lt;response_string&gt;</td></tr><tr><td rowspan="4">twamp</td><td>port &lt;port_number&gt;</td></tr><tr><td>security mode {none | authentication}</td></tr><tr><td>password &lt;password&gt;</td></tr><tr><td>packet-size &lt;size&gt;</td></tr><tr><td rowspan="2">ftp</td><td>ftp-mode {passive | port}</td></tr><tr><td>ftp-file &lt;path&gt;</td></tr></table>

For more examples see Protocol. 

# Monitoring performance SLA

SD-WAN diagnostics can be used to help maintain your SD-WAN solution. 

# Monitoring SD-WAN link quality status

Link quality plays a significant role in link selection for SD-WAN. Investigate any prolonged issues with packet loss, latency, or jitter to ensure that your network does not experience degraded performance or an outage. 

You can monitor the link quality status of SD-WAN interface members by going to Network > SD-WAN and selecting the Performance SLAs tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/12e2dd5018c2b61e8e577ef5d19c1857bc3eb05acefe79b7b9c6546afca91fe9.jpg)


The live charts show the packet loss, latency, or jitter for the selected health check. Hover the cursor over a line in the chart to see the specific value for that interface at that specific time. 

The table shows information about each health check, including the configured servers, link quality data, and thresholds. The colored arrow indicates the status of the interface when the last status check was performed: green means that the interface was active, and red means that the interface was inactive. Hover the cursor over the arrow for additional information. 

# Monitoring system event logs

The features adds an SD-WAN daemon function to keep a short, 10 minute history of SLA that can be viewed in the CLI. 

Performance SLA results related to interface selection, session failover, and other information, can be logged. These logs can then be used for long-term monitoring of traffic issues at remote sites, and for reports and views in FortiAnalyzer. 

The time intervals that Performance SLA fail and pass logs are generated in can be configured. 

# To configure the fail and pass logs' generation time interval:

```txt
config system sdwan  
config health-check  
edit "PingSLA"  
set sla-fail-log-period 30  
set sla-pass-log-period 60  
next  
end  
end 
```

# To view the 10 minute Performance SLA link status history:

FGDocs # diagnose sys sdwan sla-log PingSLA 1 

Timestamp: Fri Sep 4 10:32:37 2020, vdom root, health-check PingSLA, interface: wan2, status: up, latency: 4.455, jitter: 0.430, packet loss: $0 . 0 0 0 \%$ . 

Timestamp: Fri Sep 4 10:32:37 2020, vdom root, health-check PingSLA, interface: wan2, status: up, latency: 4.461, jitter: 0.436, packet loss: $0 . 0 0 0 \%$ . 

Timestamp: Fri Sep 4 10:32:38 2020, vdom root, health-check PingSLA, interface: wan2, status: up, 

latency: 4.488, jitter: 0.415, packet loss: $0 . 0 0 0 \%$ 

... 

Timestamp: Fri Sep 4 10:42:36 2020, vdom root, health-check PingSLA, interface: wan2, status: up, latency: 6.280, jitter: 0.302, packet loss: $0 . 0 0 0 \%$ . 

Timestamp: Fri Sep 4 10:42:37 2020, vdom root, health-check PingSLA, interface: wan2, status: up, latency: 6.261, jitter: 0.257, packet loss: $0 . 0 0 0 \%$ . 

Timestamp: Fri Sep 4 10:42:37 2020, vdom root, health-check PingSLA, interface: wan2, status: up, latency: 6.229, jitter: 0.245, packet loss: $0 . 0 0 0 \%$ . 

# SLA pass logs

The FortiGate generates Performance SLA logs at the specified pass log interval (sla-pass-log-period) when SLA passes. 

```batch
date="2021-04-15" time="10:04:56" id=6951431609690095758 bid=52507 dvid=1047 itime=1618506296  
euid=3 epid=3 dsteuid=3 dstepid=3 logver=700000066 logid="0113022925" type="event" subtype="sdwan"  
level="information" msg="Health Check SLA status." logdesc="SDWAN SLA information" status="up"  
interface="port1" eventtime=1618506296222639301 tz=-0700" eventtype="SLA" jitter="0.277"  
inbandwidthavailable="10.00Gbps" outbandwidthavailable="10.00Gbps"  
bibandwidthavailable="20.00Gbps" packetloss="1.000%" latency="186.071" smap="0x1"  
healthcheck="BusinessCritical_CloudApps" slatargetid=1 outbandwidthused="40kbps"  
inbandwidthused="24kbps" bibandwidthused="64kbps" devid="FGVM02TM2000000" vd="root"  
devname="Branch_Office_01" sf="fabric" 
```

```txt
date="2021-04-15" time="10:04:56" id=6951431609690095759 bid=52507 dvid=1047 itime=1618506296  
euid=3 epid=3 dsteid=3 logver=700000066 logid="0113022925" type="event" subtype="sdwan"  
level="information" msg="Health Check SLA status." logdesc="SDWAN SLA information" status="up"  
interface="port2" eventtime=1618506296223163068 tz=-0700" eventtype="SLA" jitter="0.204"  
inbandwidthavailable="10.00Gbps" outbandwidthavailable="10.00Gbps"  
bibandwidthavailable="20.00Gbps" packetloss="0.000%" latency="185.939" slmap="0x1"  
healthcheck="BusinessCritical_CloudApps" sltargetid=1 outbandwidthused="142kbps"  
inbandwidthused="23kbps" bibandwidthused="165kbps" devid="FGVM02TM2000000" vd="root"  
devname="Branch_Office_01" sf="fabric" 
```

# In the FortiAnalyzer GUI:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/f987cf5a19f7951748c6144d1e67d85f284b8315edcad451e71d4044ae3405ef.jpg)


# SLA fail logs

The FortiGate generates Performance SLA logs at the specified fail log interval (sla-fail-log-period) when SLA fails. 

```txt
date="2021-04-15" time="10:04:59" id=6951431618280030243 bid=52507 dvid=1047 itime=1618506298  
euid=3 epid=3 dsteuid=3 dstepid=3 logver=700000066 logid="0113022925" type="event" subtype="sdwan"  
level="notice" msg="Health Check SLA status. SLA failed due to being over the performance metric threshold." logdesc="SDWAN SLA information" status="down" interface="To-HQ-MPLS"  
eventtime=1618506299718862835 tz=-0700" eventtype="SLA" jitter="0.000"  
inbandwidthavailable="10.00Gbps" outbandwidthavailable="10.00Gbps"  
bibandwidthavailable="20.00Gbps" packetloss="100.000%" latency="0.000" slap="0x0"  
healthcheck="BusinessCritical_CloudApps" sltargetid=1 metric="packetloss"  
outbandwidthused="0kbps" inbandwidthused="0kbps" bibandwidthused="0kbps" devid="FGVM02TM20000000"  
vd="root" devname="Branch_Office_01" sf="fabric" 
```

```txt
date="2021-04-15" time="10:05:03" id=6951431639754866704 bid=52514 dvid=1046 itime=1618506303  
euid=3 epid=3 dsteuid=3 dstepid=3 logver=700000066 logid="0113022925" type="event" subtype="sdwan"  
level="notice" msg="Health Check SLA status. SLA failed due to being over the performance metric threshold." logdesc="SDWAN SLA information" status="down" interface="To-HQ-MPLS"  
eventtime=1618506304085863643 tz=-0700" eventtype="SLA" jitter="0.000"  
inbandwidthavailable="10.00Gbps" outbandwidthavailable="10.00Gbps"  
bibandwidthavailable="20.00Gbps" packetloss="100.000%" latency="0.000" slapap="0x0"  
healthcheck="BusinessCritical_CloudApps" slatargetid=1 metric="packetloss"  
outbandwidthused="6kbps" inbandwidthused="3kbps" bibandwidthused="9kbps" devid="FGVM02TM2000000"  
vd="root" devname="Branch_Office_02" sf="fabric" 
```

# In the FortiAnalyzer GUI:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/d530916719c4c5fa11ae032438854dd608818ba68b7d83c6fde30f322676bd14.jpg)


# Monitoring using the REST API

SLA log and interface information can be monitored using the REST API. This feature is also used by FortiManager as part of its detailed SLA monitoring and drilldown features. 

<table><tr><td>API call</td><td>URL</td></tr><tr><td>Interface log</td><td>https://172.172.172.9/api/v2/monitor/virtual-wan/interface-log</td></tr><tr><td>SLA log</td><td>https://172.172.172.9/api/v2/monitor/virtual-wan/sla-log</td></tr><tr><td>Health check log</td><td>https://172.172.172.9/api/v2/monitor/virtual-wan/health-check</td></tr></table>

A comprehensive list of API calls with sample output is available on the Fortinet Developer Network. 

# CLI diagnose commands:

# diagnose sys sdwan intf-sla-log port13 

Timestamp: Wed Jan 9 18:33:49 2019, used inbandwidth: 3208bps, used outbandwidth: 3453bps, used bibandwidth: 6661bps, tx bytes: 947234bytes, rx bytes: 898622bytes. 

Timestamp: Wed Jan 9 18:33:59 2019, used inbandwidth: 3317bps, used outbandwidth: 3450bps, used bibandwidth: 6767bps, tx bytes: 951284bytes, rx bytes: 902937bytes. 

Timestamp: Wed Jan 9 18:34:09 2019, used inbandwidth: 3302bps, used outbandwidth: 3389bps, used bibandwidth: 6691bps, tx bytes: 956268bytes, rx bytes: 907114bytes. 

Timestamp: Wed Jan 9 18:34:19 2019, used inbandwidth: 3279bps, used outbandwidth: 3352bps, used bibandwidth: 6631bps, tx bytes: 958920bytes, rx bytes: 910793bytes. 

Timestamp: Wed Jan 9 18:34:29 2019, used inbandwidth: 3233bps, used outbandwidth: 3371bps, used bibandwidth: 6604bps, tx bytes: 964374bytes, rx bytes: 914854bytes. 

Timestamp: Wed Jan 9 18:34:39 2019, used inbandwidth: 3235bps, used outbandwidth: 3362bps, used bibandwidth: 6597bps, tx bytes: 968250bytes, rx bytes: 918846bytes. 

Timestamp: Wed Jan 9 18:34:49 2019, used inbandwidth: 3165bps, used outbandwidth: 3362bps, used bibandwidth: 6527bps, tx bytes: 972298bytes, rx bytes: 922724bytes. 

Timestamp: Wed Jan 9 18:34:59 2019, used inbandwidth: 3184bps, used outbandwidth: 3362bps, used bibandwidth: 6546bps, tx bytes: 977282bytes, rx bytes: 927019bytes. 

# diagnose sys sdwan sla-log ping 1 spoke11-p1_0 

Timestamp: Wed Mar 3 15:35:20 2021, vdom root, health-check ping, interface: spoke11-p1_0, status: up, latency: 0.135, jitter: 0.029, packet loss: 0.000%. 

# diagnose sys sdwan sla-log ping 2 spoke12-p1_0 

Timestamp: Wed Mar 3 15:36:08 2021, vdom root, health-check ping, interface: spoke12-p1_0, status: up, latency: 0.095, jitter: 0.010, packet loss: $0 . 0 0 0 \%$ . 

# diagnose sys sdwan health-check 

Health Check(ping): 

Seq(1 spoke11-p1): state(alive), packet-loss(0.000%) latency(0.156), jitter(0.043) sla_map=0x1 

Seq(1 spoke11-p1_0): state(alive), packet-loss(0.000%) latency(0.128), jitter(0.024) sla_ map=0x1 

Seq(2 spoke12-p1): state(alive), packet-loss(0.000%) latency(0.125), jitter(0.028) sla_map=0x1 

Seq(2 spoke12-p1_0): state(alive), packet-loss(0.000%) latency(0.093), jitter(0.008) sla_ map=0x1 

# Passive WAN health measurement

SD-WAN passive WAN health measurement determines the health check measurements (jitter, latency, and packet loss) using session information captured from the firewall policies that have Passive Health Check (passive-wan-health-measurement) enabled. Passive measurements analyze session information that is gathered from various TCP sessions can be viewed using the command diagnose sys link-monitorpassive admin list by-interface. 

Using passive WAN health measurement reduces the amount of configuration required and decreases the traffic that is produced by health check monitor probes doing active measurements. Passive WAN health measurement analyzes real-life traffic; active WAN health measurement using a detection server might not reflect the real-life traffic. 

By default, active WAN health measurement is enabled when a new health check is created. It can be changed to passive or prefer passive: 

<table><tr><td>passive</td><td>Health is measured using live traffic passing through an SD-WAN link to determine link metrics (jitter, latency, and packet loss) of participating SD-WAN links. No link health monitor needs to be configured.</td></tr><tr><td>prefer-passive</td><td>Health is measured using live traffic when there is traffic passing though an SD-WAN link to determine link metrics (jitter, latency, and packet loss). If there is no live traffic flowing through an SD-WAN link for three continuous minutes, then the FortiGate sends out active probes to the configured health check server (set server) to calculate the link metrics. A link health monitor must be configured, see Link health monitor for details.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/87eecdb96bc44198b7d9e26a79037ed2035062b833f74808c479c4bca44660b3.jpg)


When passive-wan-health-measurement is enabled, auto-asic-offload will be disabled. 

# Example

In this example, the FortiGate is configured to load-balance between two WAN interfaces, port15 and port16. A health check is configured in passive mode, and SLA thresholds are set. Passive WAN health measurement is enabled on the SD-WAN policy. 

Measurements are taken from YouTube traffic generated by the PC. When latency is introduced to the traffic on port15, the passive health check trigger threshold is exceeded and traffic is rerouted to port16. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/cd406a5f4844a70f27e8e570dd49bae161963d7ce696ed6415cf814cb277b46b.jpg)


# To configure the SD-WAN in the GUI:

# 1. Create the SD-WAN zone:

a. Go to Network $>$ SD-WAN and select the SD-WAN Zones tab. 

b. Click Create New $>$ SD-WAN Zone. 

c. Enter a name for the zone, such as SD-WAN. 

d. Click OK. 

# 2. Create the SD-WAN members:

a. Go to Network $>$ SD-WAN and select the SD-WAN Zones tab. 

b. Click Create New $>$ SD-WAN Member. 

c. Set Interface to port15, SD-WAN Zone to SD-WAN, and Gateway set to 172.16.209.2. 

d. Click OK. 

e. Click Create New $>$ SD-WAN Member again. 

f. Set Interface to port16, SD-WAN Zone to SD-WAN, and Gateway set to 172.16.210.2. 

g. Click OK. 

# 3. Create a performance SLA:

a. Go to Network $>$ SD-WAN and select the Performance SLAs tab. 

b. Edit an existing health check, or create a new one. 

c. Set Probe mode to Passive. 

d. Set Participants to Specify and add port15 and port16. 

e. Configure two SLA targets. Note that the second SLA target must be configured in the CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/f7ba6083becf67a6ca877886da7231a557867851df72d3b28b2079ba4707bee5.jpg)


# f. Configure the remaining settings as needed.

# g. Click OK.

The SLA list shows the probe mode in the Detect Server column, if the probe mode is passive or prefer passive. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/feb26e2297f219b52050f399415258b24a36af6e89103a88ff86a8325e32024d.jpg)


Probe packets can only be disabled in the CLI and when the probe mode is not passive. 

# 4. Create SD-WAN rules:

a. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

b. Configure the first rule: 

<table><tr><td>Name</td><td>Background_Traffic</td></tr><tr><td>Source address</td><td>172.16.205.0</td></tr><tr><td>Application</td><td>Click in the field, and in the Select Entries pane search for YouTube and select all of the entries</td></tr><tr><td>Strategy</td><td>Maximize Bandwidth (SLA)</td></tr><tr><td>Interface preference</td><td>port15 and port16</td></tr><tr><td>Required SLA target</td><td>Passivechecking#2</td></tr></table>

c. Click OK. 

d. Click Create New again and configure the second rule: 

<table><tr><td>Name</td><td>Foreground_Traffic</td></tr><tr><td>Source address</td><td>172.16.205.0</td></tr><tr><td>Address</td><td>all</td></tr><tr><td>Protocol number</td><td>Specify - 1</td></tr><tr><td>Strategy</td><td>Lowest Cost (SLA)</td></tr><tr><td>Interface preference</td><td>port15 and port16</td></tr><tr><td>Required SLA target</td><td>Passive_Check#1</td></tr></table>

e. Click OK. 

# To configure the firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the policy: 

<table><tr><td>Name</td><td>SD-WAN-HC-policy</td></tr><tr><td>Incoming Interface</td><td>port5</td></tr><tr><td>Outgoing Interface</td><td>SD-WAN</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Passive Health Check</td><td>Enabled</td></tr></table>

Passive health check can only be enabled in a policy when the outgoing interface is an SD-WAN zone. 

# 3. Click OK.


To configure the SD-WAN in the CLI:


```txt
config system sdwan   
set status enable   
config zone edit"SD-WAN"   
next   
end   
config members edit 1 set zone "SD-WAN" set interface "port15" set gateway 172.16.209.2 next edit 2 set zone "SD-WAN" set interface "port16" set gateway 172.16.210.2 next   
end   
config health-check edit "Passive_Check" set detect-mode passive set members 1 2 config bla edit 1 set latency-threshold 500 set jitter-threshold 500 set packetloss-threshold 10 next edit 2 set latency-threshold 1000 set jitter-threshold 1000 set packetloss-threshold 10 next end   
next   
end   
config service edit 1 set name "Background_Traffic" set mode bla set load-balance enable set src "172.16.205.0" set internet-service enable set internet-service-app-ctrl 31077 33321 41598 31076 33104 23397 30201 16420 17396 
```

```txt
config sla edit "Passive_Check" set id 2 next end set priority-member 1 2 next edit 2 set name "Foreground_Traffic" set mode sla set src "172.16.205.0" set protocol 1 set dst "all" config sla edit "Passive_Check" set id 1 next end set priority-member 1 2 next end 
```


To configure the firewall policy in the CLI:


```txt
config firewall policy edit 1 set name"SD-WAN-HC-policy" set srcintf "port5" set dstintf"SD-WAN" set nat enable set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL" set passive-wan-health-measurement enable set auto-asic-offload disable next end 
```

# Results


When both links pass the SLA:


```txt
diagnose sys link-monitor-passive admin list by-interface Interface port16 (28): Default(0x00000000): latency=10.0 15:46:36, jitter=5.0 15:46:37, pktloss=0.0 % 10:09:21 
```

```txt
Interface port15 (27): Default(0x00000000): latency=60.0 15:46:36, jitter=0.0 15:46:37, pktloss=0.0 % 10:39:24 
```

```python
# diagnose sys sdwan health-check
Health Check(Passive_Detect):
Seq(1 port15): state(alive), packet-loss(0.000%) latency(60.000), jitter(0.750) sla_map=0x3
Seq(2 port16): state(alive), packet-loss(0.000%) latency(10.000), jitter(5.000) sla_map=0x3 
```

# diagnose sys sdwan service4 2   
Service(2): Address Mode(IPV4) flags $= 0x200$ Gen(1),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(1:1->65535),Mode(sla),sla-compare-order Members(2): 1:Seq_num(1 port15), alive, sla(0x1),gid(0),cfg_order(0),cost(0),selected 2:Seq_num(2 port16), alive,sla(0x1),gid(0),cfg_order(1),cost(0), selected Src address(1): 172.16.205.0-172.16.205.255 Dst address(1): 8.8.8.8-8.8.8.8 


When the latency is increased to 610ms on port15, the SLA is broken and pings are sent on port16:


```python
# diagnose sys sdwan health-check
Health Check(Passive_Detect):
Seq(1 port15): state(alive), packet-loss(0.000%) latency(610.000), jitter(2.500) sla_map=0x3
Seq(2 port16): state(alive), packet-loss(0.000%) latency(50.000), jitter(21.000) sla_map=0x3 
```

```python
# diagnose sys sdwan service4 2
Service(2): Address Mode(IPV4) flags=0x200
    Gen(6), TOS(0x0/0x0), Protocol(1: 1->65535), Mode(sla), sha-compare-order
    Members(2):
        1: Seq_num(2 port16), alive, sla(0x1), gid(1),_cfg_order(1), cost(0), selected
        2: Seq_num(1 port15), alive, sla(0x0), gid(2),_cfg_order(0), cost(0), selected
    Src address(1):
        172.16.205.0-172.16.205.255
Dst address(1):
8.8.8.8-8.8.8.8 
```

# Passive measurement

Passive measurement allows SLA information per internet service/application to be differentiated and collected when internet services/applications are defined in an SD-WAN rule that uses passive or prefer passive SLA. The SLA metrics (jitter, latency, and packet loss) on each SD-WAN member in the rule are calculated based on the relevant internet services/applications SLA information. These metrics help analyze the performance of different applications using the same WAN link. See Passive health-check measurement by internet service and application on page 1005 for more information. 

# Passive health-check measurement by internet service and application

Active probing relies on checking the performance metrics of underlying infrastructure using layer 3 probes (ping) and layer 4 probes (tcp-echo, http, dns, and others) to provide limited information about an application's true performance. 

Passive WAN health measurement uses passive probing to provide more realistic application performance information by collecting the performance metrics (jitter, latency, and packet loss) of live traffic that is passing through the firewall policies. See Passive WAN health measurement on page 999. 

Different applications can have different performance on the same WAN link, depending on the application's implementation. Passive measurement can be used to measure the performance of different internet services/applications that use the same WAN link. 

The following is required: 

1. Firewall policy configuration: 

l Enable passive WAN health measurement (set passive-wan-health-measurement enable). 

l Disable hardware offloading (set auto-asic-offload disable). 

l Use an application control security profile to identify applications. 

2. SD-WAN rule configuration: 

l Use passive or prefer passive performance SLA. 

l Use ISDB/application signatures or ISDB/application signature groups to identify applications. 

l Enable passive measurement (set passive-measurement enable). 

If internet services or applications are defined in an SD-WAN rule with passive or prefer passive performance SLA , SLA information for each service or application will be differentiated and collected. SLA metrics (jitter, latency, and packet loss) on each SD-WAN member in the rule are then calculated based on the relevant internet service's or application's SLA information. 

In this example, three SD-WAN rules are created: 

l Rule 1: Best quality (latency) using passive SLA for the internet services Alibaba and Amazon. 

l Rule 2: Best quality (latency) using passive SLA for the applications Netflix and YouTube. 

l Rule 3: Best quality (latency) using passive SLA for all other traffic. 

After passive application measurement is enabled for rules one and two, the SLA metric of rule one is the average latency of the internet services Alibaba and Amazon, and the SLA metric of rule two is the average latency of the applications Netflix and YouTube. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/c00d58cdbddbd0a6dbeceeaf2ba32cd038782ea9b842da30af40e5e05420accf.jpg)


# To configure the SD-WAN:

1. Configure the SD-WAN members: 

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "dmz"  
set gateway 172.16.208.2  
next  
edit 2  
set interface "port15"  
set gateway 172.16.209.2  
next  
end  
end 
```

2. Configure the passive mode health check: 

```txt
config health-check edit "Passive_HC" set detect-mode passive set members 1 2 next end 
```

3. Configure SD-WAN service rules: 

```tcl
config service  
edit 1  
set name "1"  
set mode priority  
set src "172.16.205.0"  
set internet-service enable  
set internet-service-name "Alibaba-Web" "Amazon-Web"  
set health-check "Passive_HC"  
set priority-members 1 2  
set passive-measurement enable //Enable "passive application measurement", it is a new command which is introduced in this project.  
next  
edit 2  
set name "2"  
set mode priority  
set src "172.16.205.0"  
set internet-service enable  
set internet-service-app-ctrl 18155 31077  
set health-check "Passive_HC"  
set priority-members 1 2 
```

```txt
set passive-measurement enable ////Enable "passive application measurement"  
next  
edit 3  
set name "3"  
set mode priority  
set dst "all"  
set src "172.16.205.0"  
set health-check "Passive_HC"  
set priority-members 1 2  
next  
end 
```

4. Configure SD-WAN routes: 

```txt
config router static edit 1 set distance 1 set sdwan-zone "virtual-wan-link" next end 
```

5. Configure the firewall policy with passive WAN health measurement enabled: 

```txt
config firewall policy edit 1 set uuid 972345c6-1595-51ec-66c5-d705d266f712 set srcintf"port5" set dstintf"virtual-wan-link" set action accept set srcaddr "172.16.205.0" set dstaddr "all" set schedule "always" set service "ALL" set passive-wan-health-measurement enable set utm-status enable set ssl-ssh-profile "certificate-inspection" set application-list "g-default" set auto-asic-offload disable next end 
```

# To verify the results:

1. On the PC, open the browser and visit the internet services and applications. 

2. On the FortiGate, check the collected SLA information to confirm that each server or application on the SD-WAN members was measured individually: 

```python
diagnose sys link-monitor-passive admin list by-interface Interface dmz (5): Default(0x00000000): latency=3080.0 11:57:54, jitter=5.0 11:58:08, pktloss=0.0 % NA 
```

```txt
Alibaba-Web(0x00690001): latency=30.0 11:30:06, jitter=25.0 11:29:13, pktloss=0.0 %  
NA  
YouTube(0x00007965): latency=100.0 12:00:35, jitter=2.5 12:00:30, pktloss=0.0 %  
NA  
Netflix(0x000046eb): latency=10.0 11:31:24, jitter=10.0 11:30:30, pktloss=0.0 %  
NA  
Amazon-Web(0x00060001): latency=80.0 11:31:52, jitter=35.0 11:32:07, pktloss=0.0 %  
NA  
Interface port15 (27):  
Default(0x0000000): latency=100.0 12:00:42, jitter=0.0 12:00:42, pktloss=0.0 %  
NA  
Amazon-Web(0x00060001): latency=30.0 11:56:05, jitter=0.0 11:55:21, pktloss=0.0 %  
NA  
Alibaba-Web(0x00690001): latency=0.0 11:26:08, jitter=35.0 11:27:08, pktloss=0.0 %  
NA  
YouTube(0x00007965): latency=100.0 11:33:34, jitter=0.0 11:33:50, pktloss=0.0 %  
NA  
Netflix(0x000046eb): latency=0.0 11:26:29, jitter=0.0 11:29:03, pktloss=0.0 %  
NA 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/8c3f9b003ad02df6531a6b7b206a4bfb5a71c5d996c20c39effb9c6ef9d76c3e.jpg)


The Default(0x00000000) applications are other, unidentified applications that do not have ISDB or application signatures configured in SD-WAN rules. The latency of default/application is taken into account in per SD-WAN rule calculations only if passive-measurement is disabled in any one of the SD-WAN rules. 

3. Verify that the SLA metrics on the members are calculated as expected: 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x600$ use-shortcut-sla Gen(1),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0:1->65535),Mode(priority),link-cost-factor(latency), link-cost-threshold(10),health-check(Passive_HC) Members(2): 1:Seq_num(2 port15),alive, latency: 15.000, selected //Average latency of "Alibaba-Web" and "Amazon-Web" on port15: $15.000 = (0.0 + 30.0) / 2$ 2:Seq_num(1 dmz),alive, latency: 55.000, selected //Average latency of "Alibaba-Web" and "Amazon-Web" on dmz: $55.000 = (30.0 + 80.0) / 2$ Internet Service(2): Alibaba-Web(6881281,0,0,0) Amazon-Web(393217,0,0,0) Src address(1): 172.16.205.0-172.16.205.255   
Service(2):Address Mode(IPV4) flags $= 0x600$ use-shortcut-sla Gen(2),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0:1->65535),Mode(priority),link-cost-factor(latency), link-cost-threshold(10),health-check(Passive_HC) Members(2): 1:Seq_num(1 dmz),alive, latency: 55.000, selected //Average latency of "Netflix" and "YouTube" on dmz: $55.000 = (10.0 + 100.0) / 2$ 2:Seq_num(2 port15),alive, latency: 50.000, selected //Average latency of "Netflix" and "YouTube" on port15: $50.000 = (0.0 + 100.0) / 2$ 

Internet Service(2):Netflix(4294837427,0,0,0 18155)YouTube(4294838283,0,0,0 31077)  
Src address(1):  
172.16.205.0-172.16.205.255  
Service(3):Address Mode(IPV4) flags $= 0x200$ use-shortcut-sla  
Gen(9),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(0:1->65535)，Mode(priority)，link-cost-factor(latency),  
link-cost-threshold(10)，health-check(Passive_HC)  
Members(2):  
1:Seq_num(2 port15)，alive，latency:46.000,selected //Average latency of all  
TCP traffic on port15: 46 $= (100.0 + 30.0 + 0.0 + 100.0 + 0.0) / 5$ 2:Seq_num(1dmz)，alive，latency:660.000,selected //Average latency of all  
TCP traffic on dmz: $660 = (3080.0 + 30.0 + 100.0 + 10.0 + 80.0) / 5$ Src address(1):  
172.16.205.0-172.16.205.255  
Dst address(1):  
0.0.0.0-255.255.255.255 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/c389845bad717991c528225e89331d981b20386f11e5d5fdd867ab867e2541f2.jpg)


The latency on each member interface per SD-WAN rule is the average of the latency of the application identified by respective SD-WAN rules. 

The SLA metrics listed for each member interface per SD-WAN rule shown by the diagnose sys sdwan service4 and diagnose sys sdwan service6 commands are derived from the output of the SLA information for the applications shown in the output of the diagnose sys link-monitor-passive admin list by-interface command. 

Until the applications are identified, their SLA metrics are not used to calculate SLA metrics for each member per SD-WAN rule. Applications are identified only when there is (or was) any application traffic passing through a member interface. 

# Mean opinion score calculation and logging in performance SLA health checks

The mean opinion score (MOS) is a method of measuring voice quality using a formula that takes latency, jitter, packet loss, and the codec into account to produce a score from one to five (1 - 5). The G.711, G.729, and G.722 codecs can be selected in the health check configurations, and an MOS threshold can be entered to indicate the minimum MOS score for the SLA to pass. The maximum MOS score will depend on which codec is used, since each codec has a theoretical maximum limit. 

```txt
config system sdwan   
config health-check edit <name> set mos-codec {g711 | g729 | g722} config sla edit <id> set link-cost-factor {latency jitter packet-loss mos} set mos-threshold <value> next 
```

```txt
end   
next   
end   
end 
```


To configure a health check to calculate the MOS:


```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "dmz"  
set gateway 172.16.208.2  
next  
edit 2  
set interface "port15"  
set gateway 172.16.209.2  
next  
end  
config health-check  
edit "Test_MOS"  
set server "2.2.2.2"  
set rsa-fail-log-period 30  
set rsa-pass-log-period 30  
set members 0  
set mos-codec g729  
config rsa  
edit 1  
set link-cost-factor mos  
set mos-threshold "4.0"  
next  
end  
next  
end 
```

# To use an MOS SLA to steer traffic in an SD-WAN rule:

```txt
config system sdwan  
config service  
edit 1  
set name "MOS_traffic_steering"  
set mode sla  
set dst "HQ_LAN"  
set src "Branch_LAN"  
config sla  
edit "Test_MOS"  
set id 1  
next  
end  
set priority-members 0  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/d552aee1580a96f15b5009dea3771f7a75df6710898c53fbb74ffb7e77791e6e.jpg)


The MOS currently cannot be used to steer traffic when the mode is set to priority. 

# To verify the MOS calculation results:

# 1. Verify the health check diagnostics:

# diagnose sys sdwan health-check   
Health Check(Test_MOS):   
Seq(1 dmz): state(alive), packet-loss $(0.000\%)$ latency(0.114), jitter(0.026), mos(4.123),   
bandwidth-up(999999), bandwidth-dw(99997), bandwidth-bi(1999996) sla_map $= 0x1$ Seq(2 port15): state(alive), packet-loss $(0.000\%)$ latency(0.100), jitter(0.008), mos(4.123),   
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map $= 0x1$ 

```txt
# diagnose sys sdwan sla-log Test_MOS 1  
Timestamp: Tue Jan 4 11:23:06 2022, vdom root, health-check Test_MOS, interface: dmz, status: up, latency: 0.151, jitter: 0.040, packet loss: 0.000%, mos: 4.123.  
Timestamp: Tue Jan 4 11:23:07 2022, vdom root, health-check Test_MOS, interface: dmz, status: up, latency: 0.149, jitter: 0.041, packet loss: 0.000%, mos: 4.123. 
```

```txt
# diagnose sys sdwan rsa-log Test_MOS 2
Timestamp: Tue Jan 4 11:25:09 2022, vdom root, health-check Test_MOS, interface: port15,
status: up, latency: 0.097, jitter: 0.009, packet loss: 0.000%, mos: 4.123.
Timestamp: Tue Jan 4 11:25:10 2022, vdom root, health-check Test_MOS, interface: port15,
status: up, latency: 0.097, jitter: 0.008, packet loss: 0.000%, mos: 4.123. 
```

# 2. Change the mos-codec to g722. The diagnostics will now display different MOS values:

```txt
diagnose sys sdwan health-check Health Check(Test_MOS): 
```

```txt
Seq(1 dmz): state(alive), packet-loss(0.000%) latency(0.150), jitter(0.031), mos(4.453), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1  
Seq(2 port15): state(alive), packet-loss(0.000%) latency(0.104), jitter(0.008), mos(4.453), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1 
```

3. Increase the latency on the link in port15. The calculated MOS value will decrease accordingly. In this example, port15 is out of SLA since its MOS value is now less than the 4.0 minimum: 

```txt
# diagnose sys sdwan health-check
Health Check(Test_MOS):
Seq(1 dmz): state(alive), packet-loss(0.000%) latency(0.106), jitter(0.022), mos(4.453), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
Seq(2 port15): state(alive), packet-loss(0.000%) latency(300.119), jitter(0.012), mos(3.905), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x0 
```

# Sample logs

```batch
date=2022-01-04 time=11:57:54 eventtime=1641326274876828300 tz=-0800" logid="0113022933" type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN SLA notification" eventtype="SLA" healthcheck="Test_MOS" slatargetid=1 interface="port15" status="up" latency="300.118" jitter="0.013" packetloss="0.000" mos="3.905" inbandwidthavailable="1000.00Mbps" outbandwidthavailable="1000.00Mbps" bibandwidthavailable="2.00Gbps" inbandwidthused="0kbps" outbandwidthused="0kbps" bibandwidthused="0kbps" smap="0x0" metric="mos" msg="Health Check SLA status. SLA failed due to being over the performance metric threshold." 
```

```html
date=2022-01-04 time=11:57:24 eventtime=1641326244286635920 tz=-0800" logid="0113022923" type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype="Health Check" healthcheck="Test_MOS" slatargetid=1 oldvalue="2" newvalue="1" msg="Number of pass member changed." 
```

```html
date=2022-01-04 time=11:57:24 eventtime=1641326244286627260 tz=-0800" logid="0113022923" type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype="Health Check" healthcheck="Test_MOS" slatargetid=1 member="2" msg="Member status changed. Member out-of-sla." 
```

```txt
date=2022-01-04 time=11:57:02 eventtime=1641326222516756500 tz=-0800" logid="0113022925" type="event" subtype="sdwan" level="information" vd="root" logdesc="SDWAN SLA information" eventtype="SLA" healthcheck="Test_MOS" sltargetid=1 interface="port15" status="up" latency="0.106" jitter="0.007" packetloss="0.000" mos="4.453" inbandwidthavailable="1000.00Mbps" outbandwidthavailable="1000.00Mbps" bibandwidthavailable="2.00Gbps" inbandwidthused="0kbps" outbandwidthused="0kbps" bibandwidthused="0kbps" smap="0x1" msg="Health Check SLA status." 
```

# SD-WAN application monitor using FortiMonitor

The agent-based health check detection mode works with FortiMonitor to provide more accurate user level performance statistics. FortiMonitor acts as an agent and sends health check probes on behalf of the monitored FortiGate interface. FortiMonitor mimics a real user, and the probes return a more accurate application level performance. The SLA information collected from FortiMonitor is sent back to the FortiGate 

as the monitored interface's SLA information. These statistics can be used to gain a deeper insight into the SD-WAN traffic performance. 

FortiGate can log statistics when using FortiMonitor to detect advanced SD-WAN application performance metrics. These logs may also be sent to FortiAnalyzer and FortiManager for review and reporting. 

```txt
config system sdwan
    config health-check
        edit <name>
            set detect-mode agent-based
        next
    end
    config service
        edit <id>
            set agent-exclusive {enable | disable}
        next
    end
    set app-perf-log-period <time in seconds>
end 
```

The following diagnostic commands can be used to view agent related metrics: 

```txt
diagnose sys link-monitor-passive agent <option> 
```

```txt
- list
- List all the collected reports.
- list-app
- List the details of each application.
- flush
- Flush all the collected reports.
- flush-app
- Flush the details of all the applications.
- agent-oif-map
- List the agent and interface maps. 
```

# Example

In this example, routing is achieved through SD-WAN rules. The agent-based health check detection mode creates the FortiMonitor IP address and FortiGate SD-WAN interface map. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/40a658f5f044fb0694866e6efbe5dd0501a80e21376c25fa78e2ae102f6f0904.jpg)


This example assumes that the FortiMonitor has already been added to the Security Fabric (see Configuring FortiMonitor on page 4057 for detailed instructions). The FortiMonitor OnSight (client) can be configured 

for two or more IP addresses, and each IP address is capable of sending application probes to userspecified applications. 

Specific routing is implemented on the FortiGate to ensure each FortiMonitor client collects performance statistics for only one SD-WAN member interface. The FortiMonitor is configured to send applicationspecific probes to measure that application’s performance on a given SD-WAN member. The FortiGate uses the FortiMonitor performance statistics to determine link quality based on application performance by mapping the health check. The link quality for a given application can then be used to steer the matching application traffic with greater accuracy. 

# To configure the FortiGate:

1. Configure the address objects for each FortiMonitor client: 

```txt
config firewall1address edit"FMR_OnSight1" set subnet 10.2.1.80 255.255.255.255 next edit"MR_OnSight2" set subnet 10.2.1.81 255.255.255.255 next end 
```

2. Set the logging frequency: 

```txt
config system sdwan set status enable set app-perf-log-period 60 end 
```

3. Configure the SD-WAN zone and members: 

```txt
config system sdwan  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "v1236"  
set gateway 10.12.36.2  
next  
edit 2  
set interface "v1237"  
set gateway 10.12.37.20  
next  
end  
end 
```

4. Configure the SD-WAN rules to ensure each OnSight client uses only one SD-WAN member, and map the FortiMonitor IP to an SD-WAN member (interface): 

```shell
config system sdwan  
config service  
edit 1  
set dst "all"  
set src "FMR_OnSight1"  
set priority-members 1  
set agent-exclusive enable  
next  
edit 2  
set dst "all"  
set src "FMR_OnSight2"  
set priority-members 2  
set agent-exclusive enable  
next  
end  
end 
```

5. Configure the SD-WAN health check: 

```txt
config health-check edit "FMR" set detect-mode agent-based set members 1 2 config sla edit 1 next end next end 
```

# To verify the SD-WAN member performance:

1. Verify the health check diagnostics: 

```python
# diagnose sys sdwan health-check
Health Check(FMR):
Seq(1 v1236): state(alive), packet-loss(0.000%) latency(183.214), jitter(0.124), mos(4.225), bandwidth-up(999992), bandwidth-dw(999976), bandwidth-bi(1999968) sla_map=0x0
Seq(2 v1237): state(alive), packet-loss(0.000%) latency(182.946), jitter(0.100), mos(4.226), bandwidth-up(999998), bandwidth-dw(999993), bandwidth-bi(1999991) sla_map=0x0 
```

2. Verify the collected reports: 

```txt
diagnose sys link-monitor-passive agent list v1236(23) | src=10.2.1.80 | latency=183.2 20:27:24 | jitter=0.1 20:27:24 | pktloss=0.0 % 20:27:24 v1237(24) | src=10.2.1.81 | latency=182.9 20:27:24 | jitter=0.1 20:27:24 | pktloss=0.0 % 20:27:24 
```

3. Verify the details of each application: 

```txt
diagnose sys link-monitor-passive agent list-app  
app_id=0x00000000, app=fortinet.com, dev=v1236(23)  
latency=183.2, jitter=0.1, pktloss=0.0, ntt=99.2, srt=384.8, app_err=0.0, 20:28:25  
app_id=0x00000000, app=fortinet.com, dev=v1237(24)  
latency=183.1, jitter=0.5, pktloss=0.0, ntt=104.4, srt=377.8, app_err=0.0, 20:28:25 
```

4. Verify the agent and interface maps: 

```txt
# diagnose sys link-monitor-passive agent agent-oif-map
oif=v1236(23), src=10.2.1.80
oif=v1237(24), src=10.2.1.81 
```

5. Review the SD-WAN logs: 

6. # execute log filter category event # execute log filter field subtype sdwan # execute log display 

```html
1: date=2023-01-27 time=16:32:15 eventtime=1674865935918381398 tz=-0800" logid="0113022937" type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link application performance metrics via FortiMonitor" eventtype="Application Performance Metrics" app="fortinet.com" appid=0 interface="v1237" latency="200.2" jitter="0.6" packetloss="0.0" serverresponsetime="827.7" networktransfertime="107.7" apperror="0.0" timestamp="01-28 00:31:59" msg="Application Performance Metrics via FortiMonitor" 
```

```html
2: date=2023-01-27 time=16:32:15 eventtime=1674865935918367770 tz=-0800" logid="0113022937" type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link application performance metrics via FortiMonitor" eventtype="Application Performance Metrics" app="fortinet.com" appid=0 interface="v1236" latency="200.0" jitter="0.3" packetloss="0.0" serverresponsetime="870.6" networktransfertime="130.4" apperror="0.0" timestamp="01-28 00:31:59" msg="Application Performance Metrics via FortiMonitor" 
```

```txt
3: date=2023-01-27 time=16:31:15 eventtime=1674865875917685437 tz=-0800" logid="0113022937" type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link application performance metrics via FortiMonitor" eventtype="Application Performance Metrics" app="fortinet.com" appid=0 interface="v1237" latency="200.5" jitter="0.7" packetloss="0.0" serverresponsetime="1008.9" networktransfertime="129.8" apperror="0.0" timestamp="01-28 00:31:02" msg="Application Performance Metrics via FortiMonitor" 
```

```html
4: date=2023-01-27 time=16:31:15 eventtime=1674865875917672824 tz=-0800" logid="0113022937" type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link application performance metrics via FortiMonitor" eventtype="Application Performance Metrics" app="fortinet.com" appeid=0 interface="v1236" latency="200.3" jitter="0.8" packetloss="0.0" serverresponsetime="825.4" networktransfertime="106.4" apperror="0.0" timestamp="01-28 00:31:02" msg="Application Performance Metrics via FortiMonitor" 
```

```html
5: date=2023-01-27 time=16:30:15 eventtime=1674865815912801725 tz=-0800" logid="0113022937" type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link application performance metrics via FortiMonitor" eventtype="Application Performance Metrics" app="fortinet.com" appid=0 interface="v1237" latency="200.1" jitter="0.4" packetloss="0.0" serverresponsetime="845.4" networktransfertime="116.0" apperror="0.0" timestamp="01-28 00:30:01" msg="Application Performance Metrics via FortiMonitor" 
```

6: date=2023-01-27 time=16:30:15 eventtime=1674865815912786458 tz="-0800" logid="0113022937" type="event" subtype $^ { \ast = }$ "sdwan" level $=$ "information" vd $=$ "root" logdesc $=$ "Virtuan WAN Link application performance metrics via FortiMonitor" eventtype $^ { \ast = }$ "Application Performance Metrics" app $^ { 1 = }$ "fortinet.com" appid=0 interface="v1236" latency="200.0" jitter="0.3" packetloss="0.0" serverresponsetime $=$ "1032.0" networktransfertime $^ { \ast = }$ "138.9" apperror="0.0" timestamp $=$ "01-28 00:30:01" msg="Application Performance Metrics via FortiMonitor" 

# Classifying SLA probes for traffic prioritization

Traffic classification on SLA probes helps to ensure that they are prioritized in times of congestion. This prevents SD-WAN link flapping and unexpected routing behaviors, and stabilizes SD-WAN from unnecessary failovers. 

SLA probes can be classified into a specific class ID so that SLA probes assigned to a class ID with higher priority are prioritized over other traffic. SLA probes are assigned using the class-id command: 

```txt
config system sdwan config health-check edit <health-check name> set class-id <class name> next end end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/cb253d6356c51f53e9c21cc783620db7f486f0324fe380822d9330035a13225c.jpg)


For more information on traffic shaping, see Traffic shaping on page 1932. 

# Example

In this example, SLA probes are assigned into different class ID. The interfaces dmz and vd1-01 both have outbandwidth of 1000000 Kbps (1 Gbps) configured. Three traffic shaping classes are defined: 

<table><tr><td>Class ID</td><td>Name</td><td>Definition</td></tr><tr><td>2</td><td>slaprobe</td><td>High priority with a guaranteed 10% of bandwidth (100 Mbps)</td></tr><tr><td>3</td><td>default</td><td>Low priority with a guaranteed 80% of bandwidth (800 Mbps)</td></tr><tr><td>4</td><td>slaprobe_2</td><td>Medium priority with a guaranteed 10% of bandwidth (100 Mbps)</td></tr></table>

Under this scheme, when congestion occurs, traffic in each class will have their guaranteed bandwidth honored. If there is remaining bandwidth, higher priority traffic will get the bandwidth. On the SD-WAN health check, probes to server 2.2.2.2 are assigned to class 2 (sla_probe). This means it has a guaranteed 

bandwidth and has the highest priority to use unused bandwidth. This allows SD-WAN health check to function properly even during times of congestion. 

# To classify SLA probes for traffic prioritization:

1. Configure the firewall traffic class: 

```ruby
config firewalltraffic-class edit2 setclass-name"slaprobe" next edit3 set class-name "default" next edit4 set class-name"sla Probe_2" next end 
```

2. Configure the class ID priority and guaranteed bandwidth: 

```txt
config firewallshaping-profile edit"profile-1" set default-class-id 3 config shaping-entries edit2 set class-id 2 setpriority high set guaranteed-bandwidth-percentage 10 set maximum-bandwidth-percentage 100 next edit 3 setclass-id3 setpriority low set guaranteed-bandwidth-percentage80 set maximum-bandwidth-percentage 100 next edit4 setclass-id4 setpriority medium set guaranteed-bandwidth-percentage 10 set maximum-bandwidth-percentage 100 next end next end 
```

3. Configure the interfaces: 

```txt
config system interface edit "dmz" set outbandwidth 1000000 set egress-shaping-profile "profile-1" 
```

```txt
...   
next   
edit "vd1-p1" set outbandwidth 1000000 set egress-shaping-profile "profile-1" ...   
next   
end 
```

4. Configure the SD-WAN health check and assign the SLA probes into class 2: 

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "dmz"  
set gateway 172.16.208.2  
next  
edit 2  
set interface "vd1-p1"  
next  
end  
config health-check  
edit "1"  
set server "2.2.2.2"  
set members 1 2  
set class-id 2  
config sla  
edit 1  
next  
end  
next  
end 
```

# To verify the SLA probe assignment:

1. Verify the health check diagnostics: 

# diagnose sys sdwan health-check   
Health Check(1):   
Seq(1 dmz): state(alive), packet-loss $(0.000\%)$ latency(0.247), jitter(0.022), mos(4.404),   
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map $= 0\times 1$ Seq(2 vd1-p1): state(alive), packet-loss $(0.000\%)$ latency(0.247), jitter(0.018), mos(4.404),   
bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map $= 0\times 1$ 

2. Verify the SLA probes are assigned into class 2: 

```ini
# diagnose netlink interface list dmz  
if=dmz family=00 type=1 index=5 mtu=1500 link=0 master=0  
ref=36 state=start present fw_flags=10018000 flags=up broadcast run multicast  
Qdisc=mq hw_addr=e0:23:ff:9d:f9:9e broadcast_addr=ff:ff:ff:ff:ff  
egress traffic control:  
bandwidth=1000000(kbps) lock_hit=0 default_class=3 n.active_class=3  
class-id=3 allocated-bandwidth=800000(kbps) guaranteed-bandwidth=800000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=1(kbps)  
priority=low forwarded_bytes=1446  
dropped_packets=0 dropped_bytes=0  
class-id=4 allocated-bandwidth=100000(kbps) guaranteed-bandwidth=100000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=0(kbps)  
priority=medium forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
class-id=2 allocated-bandwidth=100000(kbps) guaranteed-bandwidth=100000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=1(kbps)  
priority=high forwarded_bytes=1404  
dropped_packets=0 dropped_bytes=0  
stat: rxp=19502 txp=14844 rxb=2233923 txb=802522 rxe=0 txe=0 rxd=0 txd=0 mc=0 collision=0 @ time=1675121675  
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0  
te: txa=0 txc=0 txfi=0 txh=0 txw=0  
misc rxc=0 txc=0  
input_type=0 state=3 arp_entry=0 refcnt=36 
```

# diagnose netlink interface list vd1-p1  
if=vd1-p1 family=00 type=768 index=99 mtu=1420 link=0 master=0  
ref=20 state=start present fw_flags=10010000 flags=up p2p run noarp multicast  
Qdisc=noqueue  
egress traffic control:  
bandwidth=1000000(kbps) lock_hit=0 default_class=3 n.active_class=3  
class-id=3 allocated-bandwidth=800000(kbps) guaranteed-bandwidth=800000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=0 (kbps)  
priority=low forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
class-id=4 allocated-bandwidth=1000000(kbps) guaranteed-bandwidth=100000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=0 (kbps)  
priority=medium forwarded_bytes=0  
droppedILA $=$ 0 dropped_bytes $=$ 0  
class-id=2 allocated-bandwidth=1000000(kbps) guaranteed-bandwidth=100000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=1 (kbps)  
priority=high forwarded_bytes=1120  
droppedILA $=$ 0 dropped_bytes $=$ 0  
stat: rxp=4097 txp=4586 rxb=540622 txb=221500 rxe=0 txe=19 rxd=0 txd=0 mc=O collision $\coloneqq$ 0 @ time $=$ 1675121742  
re: rxl $=$ 0 rxo $=$ 0 rxc $=$ 0 rxf $=$ 0 rxfi $=$ 0 rxm $=$ 0 

```ini
te: txa=0 txc=0 txfi=0 txh=0 txw=0  
misc rxc=0 txc=0  
input_type=0 state=3 arp_entry=0 refcnt=20 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a36373e8da071328248d3b1838314deca221233635cb24ae23cad779d89c691f.jpg)


When verifying the class assignment, the counter value should increase. 

The example also demonstrates assigning SLA probes to class 4 (sla_probe_2), in which case the probes get medium priority. 

# To assign the SLA probe to medium priority:

1. Assign SLA probes into class 4: 

```txt
config sys sdwan config health-check edit 1 set class-id 4 next end set status disable   
end config sys sdwan set status enable   
end 
```

2. Verify the SLA probes are assigned into class 4. 

```ini
# diagnose netlink interface list dmz  
if=dmz family=00 type=1 index=5 mtu=1500 link=0 master=0  
ref=34 state=start present fw_flags=10018000 flags=up broadcast run multicast  
Qdisc=mq hw_addr=e0:23:ff:f9:9e broadcast_addr=ff:ff:ff:ff:ff  
egress traffic control:  
bandwidth=1000000(kbps) lock_hit=0 default_class=3 n.active_class=3  
class-id=3 allocated-bandwidth=800000(kbps) guaranteed-bandwidth=800000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=1(kbps)  
priority=low forwarded_bytes=24K  
dropped_packets=0 dropped_bytes=0  
class-id=4 allocated-bandwidth=1000000(kbps) guaranteed-bandwidth=1000000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=1(kbps)  
priority=medium forwarded_bytes=1674  
dropped_packets=0 dropped_bytes=0  
class-id=2 allocated-bandwidth=1000000(kbps) guaranteed-bandwidth=1000000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=0(kbps)  
priority=high forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
stat: rxp=20818 txp=15874 rxb=2382789 txb=857674 rxe=0 txe=0 rxd=0 txd=0 mc=0 collision=0 @ 
```

```txt
time=1675122057  
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0  
te: txa=0 txc=0 txfi=0 txh=0 txw=0  
misc rxc=0 txc=0  
input_type=0 state=3 arp_entry=0 refcnt=34 
```

```ini
# diagnose netlink interface list vd1-p1  
if=vd1-p1 family=00 type=768 index=99 mtu=1420 link=0 master=0  
ref=20 state=start present fw_flags=10010000 flags=up p2p run noarp multicast  
Qdisc=noqueue  
egress traffic control:  
bandwidth=1000000(kbps) lock_hit=0 default_class=3 n.active_class=3  
class-id=3 allocated-bandwidth=800000(kbps) guaranteed-bandwidth=800000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=0 (kbps)  
priority=low forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
class-id=4 allocated-bandwidth=1000000(kbps) guaranteed-bandwidth=1000000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=1 (kbps)  
priority=medium forwarded_bytes=1280  
dropped_packets=0 dropped_bytes=0  
class-id=2 allocated-bandwidth=1000000(kbps) guaranteed-bandwidth=1000000  
(kbps)  
max-bandwidth=1000000(kbps) current-bandwidth=0 (kbps)  
priority=high forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
stat: rxp=4097 txp=4703 rxb=540622 txb=226180 rxe=0 txe=19 rxd=0 txd=0 mc=0 collision=0 @ time=1675122058  
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0  
te: txa=0 txc=0 txfi=0 txh=0 txw=0  
misc rxc=0 txc=0  
input_type=0 state=3 arp_entry=0 refcnt=20 
```

# SD-WAN rules

SD-WAN rules, which are sometimes called service rules, identify traffic of interest, and then route the traffic based on a strategy and the condition of the route or link between two devices. You can use many strategies to select the outgoing interface and many performance service level agreements (SLAs) to evaluate the link conditions. 

Use the following topics to learn about and create SD-WAN rules for your needs: 

l SD-WAN rules overview on page 1023 

l Implicit rule on page 1031 

l Strategy on page 1036 

l SDN dynamic connector addresses in SD-WAN rules on page 1061 

l Application steering using SD-WAN rules on page 1063 

l DSCP tag-based traffic steering in SD-WAN on page 1077 

l ECMP support for the longest match in SD-WAN rule matching on page 1084 

l Override quality comparisons in SD-WAN longest match rule matching on page 1087 

l Internet service and application control steering on page 1090 

l Use maximize bandwidth to load balance traffic between ADVPN shortcuts on page 1100 

l Use SD-WAN rules to steer multicast traffic on page 1107 

l Use SD-WAN rules for WAN link selection with load balancing on page 1128 

# SD-WAN rules overview

SD-WAN rules control how sessions are distributed to SD-WAN members. You can configure SD-WAN rules from the GUI and CLI. 

From the GUI, go to Network $>$ SD-WAN > SD-WAN Rules. When creating a new SD-WAN rule, or editing an existing SD-WAN rule, use the Source and Destination sections to identify traffic, and use the Outgoing interfaces section to configure WAN intelligence for routing traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/2708be24e819814dbb15293405e38bdc5568197d832f876abef01004ab006a72.jpg)


From the CLI, use the following command to configure SD-WAN rules: 

```txt
config system sdwan config service edit ID> set comment string> next end 
```

The following topics describe the fields used to configure SD-WAN rules: 

l Fields for identifying traffic on page 1024 

l Fields for configuring WAN intelligence on page 1028 

l Additional fields for configuring WAN intelligence on page 1030 

# Fields for identifying traffic

This topic describes the fields in an SD-WAN rule used for defining the traffic to which the rule applies. Some fields are available only in the CLI. 

SD-WAN rules can identify traffic by a variety of means: 

<table><tr><td>Address type</td><td>Source</td><td>Destination</td></tr><tr><td>IPv4/6</td><td>✓</td><td>✓</td></tr><tr><td>MAC</td><td>✓</td><td>✓</td></tr><tr><td>Group</td><td>✓</td><td>✓</td></tr><tr><td>FABRIC_DEVICE dynamic address</td><td>✓</td><td>✓</td></tr><tr><td>Users</td><td>✓</td><td>✓</td></tr><tr><td>User groups</td><td>✓</td><td>✓</td></tr><tr><td>Application control (application aware routing)</td><td></td><td>✓</td></tr><tr><td>Internet service database (ISDB)</td><td></td><td>✓</td></tr><tr><td>BGP route tags</td><td></td><td>✓</td></tr><tr><td>Differentiated Services Code Point (DSCP) tags</td><td></td><td>✓</td></tr></table>

In the GUI, go to Network > SD-WAN > SD-WAN Rules. Click Create New, or double-click an existing rule to open it for editing. The Source and Destination sections are used to identify traffic for the rule: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/6ea65605d53ee7a7b1d7ffd5d10dc4a16e386566d4bc3a7f0ec3d38cc09b5a17.jpg)


In the CLI, edit the service definition ID number to identify traffic for the rule: 

```txt
config system sdwan   
config service edit ID> set comment string> <CLI commands from the following tables> next   
end 
```

The following table describes the fields used for the name, ID, and IP version of the SD-WAN rule: 

<table><tr><td colspan="3">ID, Name, and IP version</td></tr><tr><td>Field</td><td>CLI</td><td>Description</td></tr><tr><td>ID</td><td>config system sdwan
config service
edit &lt;ID&gt;
set comment &lt;string&gt;
next
end</td><td>ID is generated when the rule is created. You can only specify the ID from the CLI.</td></tr><tr><td>Name</td><td>set name &lt;string&gt;</td><td>The name does not need to relate to the traffic being matched, but it is good practice to have intuitive rule names.</td></tr><tr><td rowspan="2">IP version</td><td rowspan="2">set addr-mode &lt;ipv4 | ipv6&gt;</td><td>The addressing mode can be IPv4 or IPv6.</td></tr><tr><td>To configure in the GUI, IPv6 must be enabled from System &gt; Feature Visibility page.</td></tr></table>

The following table describes the fields used for source section of the SD-WAN rule: 

<table><tr><td colspan="3">Source</td></tr><tr><td>Field</td><td>CLI</td><td>Description</td></tr><tr><td>Source address</td><td>set src &lt;object&gt; 
set start-src-port &lt;integer&gt; 
set end-src-port &lt;integer&gt; 
Use set src-negate enable to negate the address object.</td><td>One or more address objects. 
Start source port number. CLI only. 
End source port number. CLI only.</td></tr><tr><td>User group</td><td>set users &lt;user object&gt; 
set groups &lt;group object&gt;</td><td>Individual users or user groups</td></tr><tr><td>Source interface</td><td>set input-device &lt;interface name&gt; 
Can be negated with set input-device-negate enable.</td><td>Select one or more source interfaces. CLI only.</td></tr></table>

The following table describes the fields used for the destination section of the SD-WAN rule: 

<table><tr><td colspan="3">Destination</td></tr><tr><td>Field</td><td>CLI</td><td>Description</td></tr><tr><td rowspan="5">Address</td><td>set dst &lt;object&gt;</td><td>One or more address objects.</td></tr><tr><td>set protocol &lt;integer&gt;</td><td rowspan="3">One protocol and one port range can be combined with the address object.</td></tr><tr><td>set start-port &lt;integer&gt;</td></tr><tr><td>set end-port &lt;integer&gt;</td></tr><tr><td>Use set dst-negate enable to negate the address object.</td><td>If it is necessary for an SD-WAN rule to match multiple protocols or multiple port ranges, you can create a custom Internet Service.</td></tr><tr><td rowspan="5">Internet Service</td><td>set internet-service enable</td><td rowspan="5">One or more internet services or service groups.</td></tr><tr><td>set internet-service-custom &lt;name_1&gt; &lt;name_2&gt; ... &lt;name_n&gt;</td></tr><tr><td>set internet-service-custom-group &lt;name_1&gt; &lt;name_2&gt; ... &lt;name_n&gt;</td></tr><tr><td>set internet-service-name &lt;name_1&gt; &lt;name_2&gt; ... &lt;name_n&gt;</td></tr><tr><td>set internet-service-group &lt;name_1&gt; &lt;name_2&gt; ... &lt;name_n&gt;</td></tr><tr><td>Application</td><td>set internet-service-app-ctrl &lt;id_1&gt; &lt;id_2&gt; ... &lt;id_n&gt; set internet-service-app-ctrl- group &lt;name_1&gt; &lt;name_2&gt; ... &lt;name_n&gt; set internet-service-app-ctrl- category &lt;id_1&gt; &lt;id_2&gt; ... &lt;id_n&gt;</td><td>One or more applications or application groups. Can be used with internet services or service group.</td></tr><tr><td>Route tag (route-tag)</td><td>set route-tag &lt;integer&gt;</td><td>CLI only. This replaces the dst field (if previously configured) and matches a BGP route tag configured in a route map. See Using BGP tags with SD-WAN rules on page 1346.</td></tr><tr><td>TOS mask (tos-mask)</td><td>set tos-mask &lt;8-bit hex value&gt;</td><td>CLI only. In order to leverage type of service (TOS) matching or DSCP matching on the IP header, the SD-WAN rule must specify the bit mask of the byte holding the TOS value. For example, a TOS mask of 0xe0 (11100000) matches the upper 3 bits.</td></tr><tr><td>TOS (tos)</td><td>set tos &lt;8 bit hex value&gt;</td><td>CLI only. The value specified here is matched after the tos-mask is applied. For example, the FortiGate receives DSCP values 110000 and 111011. (DSCP is the upper 6 bits of the TOS field - 11000000 and 11101100 respectively). Using the TOS value 0xe0 (11100000), only the second DSCP value is matched.</td></tr></table>

By default, individual applications and application groups cannot be selected in SD-WAN rules. To enable this functionality in the GUI, go to System $>$ Feature Visibility and enable Application Detection Based SD-WAN. In the CLI, enter: 

```txt
config system global set gui-app-detection-sdwan enable end 
```

# Fields for configuring WAN intelligence

This topic describes the fields in an SD-WAN rule used for configuring WAN intelligence, which processes and routes traffic that matches the SD-WAN rule. 

In the GUI, go to Network $>$ SD-WAN > SD-WAN Rules. Click Create New, or double-click an existing rule to open it for editing. The Outgoing Interfaces section is used to configure WAN intelligence for the rule: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/276334812d75e7c0d68d039745f6f4b0f26d78aadabfdb0e6563b8ca3177df7a.jpg)


WAN intelligence is comprised of the following parts: 

l Interface or zone preference on page 1028 

l Strategy on page 1029 

l Performance SLA on page 1029 

# Interface or zone preference

By default, the configured order of interfaces and/or zones in a rule are used. Interfaces and zones that are selected first have precedence over interfaces selected second and so on. 

You can specify both interfaces and zones. When a zone is specified in the Zone preference field, it is equivalent to selecting each of the contained interface members in the Interface preference section. Interface members in a zone have lower priority than interfaces configured in the Interface preference section. 

# For example:

l There are 3 interfaces: port1, port2 and port3. 

l Port2 is in Zone1 

l Port1 and port3 belong to the default virtual-wan-link zone. 

l An SD-WAN rule is created with Interface preference set to port3 and port1, and Zone preference set to Zone1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/3587056c19c32cec6dcfd18999b4d9c598b87f0c70209db598b3af4af4b83620.jpg)


The SD-WAN rule prefers the interfaces in the following order: 

1. port3 

2. port1 

3. port2 

You can configure the interface and zone preference in the CLI: 

```txt
config system sdwan  
config service  
edit <ID>  
set priority-members <integer>  
set priority-zone <interface>  
next  
end  
end 
```

# Strategy

Strategy dictates how the interface and/or zone order changes as link conditions change. You can use the following strategies: 

l Automatic (auto): interfaces are assigned a priority based on quality. See Automatic strategy on page 1036. 

l Manual (manual): interfaces are manually assigned a priority. See Manual strategy on page 1037. 

l Best Quality (priority): interfaces are assigned a priority based on the link-cost-factor of the interface. See Best quality strategy on page 1040. 

l Lowest cost (SLA) (sla): interfaces are assigned a priority based on selected SLA settings. See Lowest cost (SLA) strategy on page 1044. 

# Performance SLA

The best quality, lowest cost, and maximize bandwidth strategies are the most intelligent modes, and they leverage SLA health checks to provide meaningful metrics for a given link. FortiGate uses the metrics to make intelligent decisions to route traffic. 

Automatic and manual strategies have pre-configured logic that do not leverage SLA health checks. 

The goal of the performance SLA is to measure the quality of each SD-WAN member link. The following methods can be used to measure the quality of a link: 

l Active measurement 

l Health-check traffic is sent to a server with a variety of protocols options. 

l The following SLA metrics are measured on this probe traffic: 

l Latency 

l Jitter 

l Packet loss 

l Passive measurement 

l SLA metrics are measured on real or live traffic, reducing the amount of probe traffic that is sent and received. 

l There is the option (prefer passive) to initiate probe traffic when no live traffic is present. 

Performance SLA is utilized by auto, Lowest Cost (SLA), Maximize Bandwidth (SLA), and Best Quality strategies. Lowest Cost (SLA) and Maximize Bandwidth SLA use SLA targets in a pass or fail style to evaluate whether a link is considered for traffic. Best Quality compares a specific metric of the SLA to pick the best result. 

Therefore it is integral to select or create an SLA target(s) that relates to the traffic targeted by the rule. It does not make sense to evaluate a public resource, such as YouTube, when the rule matches Azure traffic. 

See SD-WAN performance SLA on page 985 for more details. 

# Additional fields for configuring WAN intelligence

This topic describes the fields in an SD-WAN rule used for configuring WAN intelligence for egress traffic: 

l Forward and/or reverse differentiated services code point (DSCP) on page 1030 

l Default and gateway options on page 1031 

For information about accessing fields for configuring WAN intelligence, see Fields for configuring WAN intelligence on page 1028. 

# Forward and/or reverse differentiated services code point (DSCP)

The FortiGate differentiated services feature can be used to change the DSCP value for all packets accepted by a policy. 

The packet's DSCP field for traffic initiating a session (forward) or for reply traffic (reverse) can be changed and enabled in each direction separately by configuring it in the firewall policy using the Forward DSCP and Reverse DSCP fields. 

From the CLI: 

```txt
config system sdwan config service edit ID> .. set dscp-forward enable ... next end end 
```

# Command

# Description

```txt
dscp-forward enable Enable use of forward DSCP tag.  
dscp-forward-tag 000000 Forward traffic DSCP tag.  
dscp-reverse enable Enable use of reverse DSCP tag. 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>dscp-reverse-tag 000000</td><td>Reverse traffic DSCP tag.</td></tr></table>

# Default and gateway options

Following are additional gateway options that can be set only in the CLI: 

```txt
config system sdwan config service edit ID> set default enable next end end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>default [enable|disable]</td><td>Enable or disable use of SD-WAN as default service.</td></tr><tr><td>gateway [enable|disable]</td><td>Enable or disable SD-WAN service gateway.</td></tr></table>

By default, these settings are set to disable. 

These two commands help adjust FortiGate route selection by affecting how the FortiGate consults the Forward Information Base (FIB). 

In order to decide whether an SD-WAN policy-route can be matched, FortiGate performs the following FIB lookups: 

l FIB best match for the destination must return an SD-WAN member. 

l FIB route to the destination must exist over the desired SD-WAN member. 

When set default enable is used with set gateway enable, FortiGate bypasses the FIB checks, and instead routes any matching traffic of the SD-WAN rule to the chosen SD-WAN member using the member’s configured gateway. SD-WAN members must have a gateway configured. 

When set default disable is used with set gateway enable, FortiGate keeps the first rule in effect but causes the second rule to change to: 

l FIB route to the gateway IP address must exist over any interface. 

See also Fields for configuring WAN intelligence on page 1028. 

# Implicit rule

SD-WAN rules define specific policy routing options to route traffic to an SD-WAN member. When no explicit SD-WAN rules are defined, or if none of the rules are matched, then the default implicit rule is used. 

In an SD-WAN configuration, the default route usually points to the SD-WAN interface, so each active member's gateway is added to the routing table's default route. FortiOS uses equal-cost multipath (ECMP) to balance traffic between the interfaces. One of five load balancing algorithms can be selected: 

<table><tr><td>Source IP (source-ip-based)</td><td>Traffic is divided equally between the interfaces, including the SD-WAN interface. Sessions that start at the same source IP address use the same path.
This is the default selection.</td></tr><tr><td>Sessions (weight-based)</td><td>The workload is distributing based on the number of sessions that are connected through the interface.
The weight that you assign to each interface is used to calculate the percentage of the total sessions that are allowed to connect through an interface, and the sessions are distributed to the interfaces accordingly.
The sessions with the same source and destination IP are forwarded to the same path if the device model and kernel version supports route cache. However, it is not guaranteed and the route cache could be refreshed in case network events take place. In most cases where route cache is not supported, the sessions with the same source and destination IP will be load balanced between SD-WAN member interfaces.
An interface&#x27;s weight value cannot be zero.</td></tr><tr><td>Spillover (usage-based)</td><td>The interface is used until the traffic bandwidth exceeds the ingress and egress thresholds that you set for that interface. Additional traffic is then sent through the next SD-WAN interface member.</td></tr><tr><td>Source-Destination IP (source-dest-ip-based)</td><td>Traffic is divided equally between the interfaces. Sessions that start at the same source IP address and go to the same destination IP address use the same path.</td></tr><tr><td>Volume (measured-volume-based)</td><td>The workload is distributing based on the number of packets that are going through the interface.
The volume weight that you assign to each interface is used to calculate the percentage of the total bandwidth that is allowed to go through an interface, and the bandwidth is distributed to the interfaces accordingly.
An interface&#x27;s volume value cannot be zero.</td></tr><tr><td></td><td>You cannot exclude an interface from participating in load balancing using the implicit rule. If the weight or volume were set to zero in a previous FortiOS version, the value is treated as a one.
When using dynamic routes for routing, sessions are distributed equally regardless of weight.
Interfaces with static routes can be excluded from ECMP if they are configured with a lower priority than other static routes.</td></tr></table>

# Examples

The following four examples demonstrate how to use the implicit rules (load-balance mode). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/2a77a35b7041ebba35943d2482289a9ab57d3a73c37cac5980553c3b5ee1c05e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a563a900dc6dac4879a55808e467ad8ff1759af7a8775609b5c1d37563bd673f.jpg)


If no SD-WAN zone is specified, members are added to the default virtual-wan-link zone. 

# Example 1

Outgoing traffic is equally balanced between wan1 and wan2, using source-ip-based or source-dest-ipbased mode. 

# Using the GUI:

1. On the FortiGate, enable SD-WAN and add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 958 for details. 

2. Go to Network $>$ SD-WAN and select the SD-WAN Rules tab. 

3. Edit the sd-wan rule (the last default rule). 

4. For the Load Balancing Algorithm, select either Source IP or Source-Destination IP. 

5. Click OK. 

# Using the CLI:

1. Enable SD-WAN and add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 958 for details. 

2. Set the load balancing algorithm: 

Source IP based: 

```txt
config system sdwan set load-balance-mode source-ip-based end 
```

Source-Destination IP based: 

```txt
config system sdwan set load-balance-mode source-dest-ip-based end 
```

# Example 2

Outgoing traffic is balanced between wan1 and wan2 with a customized ratio, using weight-based mode: wan1 runs $80 \%$ of the sessions, and wan2 runs $20 \%$ of the sessions. 

Sessions with the same source and destination IP addresses (src-ip and dst-ip) will be forwarded to the same path, but will still be considered in later session ratio calculations. 

# Using the GUI:

1. Go to Network $>$ SD-WAN and select the SD-WAN Rules tab. 

2. Edit the sd-wan rule (the last default rule). 

3. For the Load Balancing Algorithm, select Sessions. 

4. Enter 80 in the wan1 field, and 20 in the wan2 field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/c13a5f034dcb7628b63f70d9a807debd4df4a959a10fc6f518e617cad6a607f3.jpg)


5. Click OK. 

# Using the CLI:

```txt
config system sdwan  
set load-balance-mode weight-based  
config members  
edit 1  
    set interface "wan1"  
    set weight 80  
next  
edit 2  
    set interface "wan2"  
    set weight 20  
next  
end  
end 
```

# Example 3

Outgoing traffic is balanced between wan1 and wan2 with a customized ratio, using measured-volumebased mode: wan1 runs $80 \%$ of the volume, and wan2 runs $20 \%$ of the volume. 

# Using the GUI:

1. Go to Network > SD-WAN and select the SD-WAN Rules tab. 

2. Edit the sd-wan rule (the last default rule). 

3. For the Load Balancing Algorithm, select Volume. 

4. Enter 80 in the wan1 field, and 20 in the wan2 field. 

5. Click OK. 

# Using the CLI:

```txt
config system sdwan  
set load-balance-mode measured-volume-based  
config members  
edit 1  
    set interface "wan1"  
    set volume-ratio 80  
    next  
    edit 2  
    set interface "wan2"  
    set volume-ratio 20  
    next  
end  
end 
```

# Example 4

Load balancing can be used to reduce costs when internet connections are charged at different rates. For example, if wan2 charges based on volume usage and wan1 charges a fixed monthly fee, we can use wan1 at its maximum bandwidth, and use wan2 for overflow. 

In this example, wan1's bandwidth is 10Mbps down and 2Mbps up. Traffic will use wan1 until it reaches its spillover limit, then it will start to use wan2. Note that auto-asic-offload must be disabled in the firewall policy. 

# Using the GUI:

1. On the FortiGate, enable SD-WAN and add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 958 for details. 

2. Go to Network $>$ SD-WAN and select the SD-WAN Rules tab. 

3. Edit the sd-wan rule (the last default rule). 

4. For the Load Balancing Algorithm, select Spillover. 

5. Enter 10000 in the wan1 Ingress Spillover Threshold field, and 2000 in the wan1 Egress Spillover Threshold field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/8aff8030217e586a01423ffe41a92306ce2c23305817742801322105d483f560.jpg)


6. Click OK. 

# Using the CLI:

```shell
config system sdwan  
set load-balance-mode usage-based  
config members  
edit 1  
set interface "wan1"  
set spillover-threshold 2000  
set ingress-spillover-threshold 10000  
next  
end  
end 
```

# Strategy

The following strategies can be used: 

l Automatic strategy on page 1036 

l Manual strategy on page 1037 

l Best quality strategy on page 1040 

l Lowest cost (SLA) strategy on page 1044 

l Hybrid strategy of priority and SLA modes on page 1051 

# Automatic strategy

The automatic strategy is a legacy rule that lets you select an outgoing interface based on its performance ranking compared to the other SD-WAN interfaces. This is achieved by applying a performance SLA to rank the interfaces, and then selecting the desired rank. 

In this example, you have three SD-WAN interfaces to three different ISPs that all go to the public internet. WAN1 is your highest quality link and should be reserved for business critical traffic. WAN2 and WAN3 are redundant backup links. You noticed one non-critical application is taking up a lot of bandwidth and want to prioritize it to the lowest quality link at any given time. 

# To configure automatic SD-WAN rules from the CLI:

```txt
config system sdwan  
config members  
edit 1  
set interface "wan1"  
next  
edit 2  
set interface "wan2"  
next  
edit 3  
set interface "wan3"  
next  
end 
```

```html
config health-check edit "non-critical application" set server "noncritical.application.com" set members 1 2 3 config sla edit 1 set latency-threshold 250 set jitter-threshold 50 set packetloss-threshold 3 next end next end config service edit 1 set name "non-critical application" set mode auto set quality-link 3 set dst "non-critical-app-address-object" set health-check "non-critical application" next end end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/9e5c6ae20700e35d4a984104bd4f7c42b0f19cffdeabaaad638087fbfcaa3b26.jpg)


The auto option is only available in the CLI. If you use the GUI to edit the rule, the auto option will be overwritten because you cannot select auto in the GUI. 

# Manual strategy

In manual mode, no health checks are used. As a result, the decision making closer resembles logic than intelligence. SD-WAN manual rules are similar to regular policy-based routes, but have the added features of application-aware routing and BGP-tag routing. A manual strategy rule is comprised of the following parts: 

l Defining the interfaces to be used 

l Ordering the interfaces based on preference, or load balancing traffic out of the specified interfaces using a load balancing algorithm 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/2e90d7f4ac12bc3d354b6e80176b2bec7e4a71d896d3a6894f46cbd6d06be77a.jpg)


The maximize bandwidth (load-balance) strategy used prior to FortiOS 7.4.1 is now known as the load balancing strategy. This strategy can be configured under the manual mode and the lowest cost (SLA) strategies. 

l When the load balancing strategy is configured under the manual mode strategy, SLA targets are not used. 

l When the load balancing strategy is configured under the lowest cost (SLA) strategy, SLA targets are used. 

# To configure manual SD-WAN rules from the GUI:

1. Go to Network $>$ SD-WAN. 

2. Select the SD-WAN Rules tab, and click Create New. 

3. Set the following options to create a manual rule: 

<table><tr><td>Name</td><td>Type a name for the rule.</td></tr><tr><td>Source</td><td>(Optional) Specify a Source address and/or User group.</td></tr><tr><td>Destination</td><td>Specify the destination using an Address object or an Internet Service or an Application.</td></tr><tr><td>Zone preference</td><td>Specify one or more SD-WAN interfaces or zones.The order in which the interfaces or zones are specified determines their priority when the rule is matched.</td></tr></table>

4. Set the remaining options as desired, and click OK to create the rule. 

# To configure manual SD-WAN rules from the CLI:

```txt
config system sdwan  
config members  
edit 1  
set interface "wan1"  
next  
edit 2  
set interface "wan2"  
next  
end  
config service  
edit 1  
set name "manual"  
set mode manual  
set priority-members 2 1  
set dst "DC_net"  
set hold-down-time 60  
next  
end  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/ce060ee31961da9b4ee9ad52d5c89cabf9bc4de193fd0f4a15319f057cd35e65.jpg)


l The command set mode manual will not appear in the configuration because it is the default mode. 

l The command set hold-down-time <integer> is an optional command that controls how long to wait before switching back to the primary interface in the event of a failover. 

# Load balancing strategy without SLA targets

The load balancing strategy known as maximize bandwidth (load-balance) prior FortiOS 7.4.1 is now configured within manual mode SD-WAN rules to achieve load balancing but without the need to configure 

# SLA targets.

By enabling load balancing mode (set load-balance enable) inside the manual SD-WAN rule, SD-WAN will start to load balance traffic out of all the specified interfaces based on the configured load balancing algorithm. There is no explicit need to configure SLA targets to achieve load balancing. The load balancing algorithm, or hash method, can be one of the following: 

<table><tr><td>round-robin</td><td>All traffic is distributed to selected interfaces in equal portions and circular order. This is the default method, and the only option available when using the GUI.</td></tr><tr><td>source-ip-based</td><td>All traffic from a source IP is sent to the same interface.</td></tr><tr><td>source-dest-ip-based</td><td>All traffic from a source IP to a destination IP is sent to the same interface.</td></tr><tr><td>inbandwidth</td><td>All traffic is distributed to a selected interface with most available bandwidth for incoming traffic.</td></tr><tr><td>outbandwidth</td><td>All traffic is distributed to a selected interface with most available bandwidth for outgoing traffic.</td></tr><tr><td>bibandwidth</td><td>All traffic is distributed to a selected interface with most available bandwidth for both incoming and outgoing traffic.</td></tr></table>

When the inbandwidth, outbandwidth, or bibandwidth load balancing algorithm is used, the FortiGate will compare the bandwidth based on the configured upstream and downstream bandwidth values. 

The interface speedtest can be used to populate the bandwidth values based on the speedtest results. See GUI speed test on page 1159 for details. 

# To manually configure the upstream and downstream bandwidth values:

```txt
config system interface edit <interface> set estimated-upstream-bandwidth <speed in kbps> set estimated-downstream-bandwidth <speed in kbps> next end 
```

# To enable the load balancing strategy for manual mode in the GUI:

1. Go to Network $>$ SD-WAN. 

2. Select the SD-WAN Rules tab, and click Create New. 

3. Set the Interface selection strategy to Manual. 

4. Enable Load balancing. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/9786d4ff13e733961cb336a45350c517633f0e954f9ccf9cbe8132b3e92be830.jpg)


5. Set the remaining options as desired, and click OK to create the rule. 

To enable the load balancing strategy for manual mode in the CLI: 

```txt
config system sdwan   
...   
config service edit 1 set name "manual" set mode manual set load-balance enable set hash-mode round-robin set priority-members 2 1 set dst "DC_net" set hold-down-time 60 next   
end   
end 
```

# Best quality strategy

When using Best Quality mode, SD-WAN will choose the best link to forward traffic by comparing the linkcost-factor. A link-cost factor is a specific metric of participating link(s) (such as, latency, packet loss, and 

so on) evaluated against a target that you define (such as a health-check server), for example, the latency of WAN1 and WAN2 to your datacenter. Below is a list of link-cost factors available to you: 

<table><tr><td>GUI</td><td>CLI</td><td>Description</td></tr><tr><td>Latency</td><td>latency</td><td>Select a link based on latency.</td></tr><tr><td>Jitter</td><td>jitter</td><td>Select a link based on jitter.</td></tr><tr><td>Packet Loss</td><td>packet-loss</td><td>Select a link based on packet loss.</td></tr><tr><td>Downstream</td><td>inbandwidth</td><td>Select a link based on available bandwidth of incoming traffic.</td></tr><tr><td>Upstream</td><td>outbandwidth</td><td>Select a link based on available bandwidth of outgoing traffic.</td></tr><tr><td>Bandwidth</td><td>bibandwidth</td><td>Select a link based on available bandwidth of bidirectional traffic.</td></tr><tr><td>Customized profile</td><td>custom-profile-1</td><td>Select link based on customized profile. If selected, set the following weights: 
• packet-loss-weight: Coefficient of packet-loss. 
• latency-weight: Coefficient of latency. 
• jitter-weight: Coefficient of jitter. 
• bandwidth-weight: Coefficient of reciprocal of available bidirectional bandwidth.</td></tr></table>

Although SD-WAN intelligence selects the best quality link according to the selected metric, by default a preference or advantage is given to the first configured SD-WAN member. This default is $10 \%$ and may be configured with the CLI command set link-cost-threshold 10. 

Example of how link-cost-threshold works: 

```txt
config system sdwan  
config members  
edit 1  
set interface "wan1"  
next  
edit 2  
set interface "wan2"  
next  
end  
config service  
edit 1  
set name "Best_Quality"  
set mode priority  
set priority-members 2 1  
set dst "DC_net"  
set health-check "DC_HealthCheck"  
set link-cost-factor latency  
set link-cost-threshold 10  
next  
end  
end 
```

In this example both WAN1 and WAN2 are assumed to have 200ms latency to the health-check server named DC_HealthCheck. Because WAN2 is specified before WAN1 in priority-members, SD-WAN parses the two interfaces metric as follows: 

l WAN1: 200ms 

l WAN2: 200ms / $( 1 + 1 0 \% ) = { \sim } 1 8 2 \mathrm { m s }$ 

As a result, WAN2 is selected because the latency is lower. 

If the Downstream (inbandwidth), Upstream (outbandwidth), or Bandwidth (bibandwidth) quality criteria is used, the FortiGate uses the upstream and downstream bandwidth values configured on the member interfaces to calculate bandwidth. 

The interface bandwidth configuration can be done manually, or the interface speedtest can be used to populate the bandwidth values based on the speedtest results. See GUI speed test on page 1159 for details. 

# To manually configure the upstream and downstream interface bandwidth values:

```txt
config system interface edit <interface> set estimated-upstream-bandwidth <speed in kbps> set estimated-downstream-bandwidth <speed in kbps> next end 
```

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/cd6699990edaf7cc6ac408b3a809eee974b1cd1c282730cf9981390bbaf7ed24.jpg)


In this example, your wan1 and wan2 SD-WAN interfaces connect to two ISPs that both go to the public internet, and you want Gmail services to use the link with the least latency. 

# To configure an SD-WAN rule to use Best Quality:

1. On the FortiGate, add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 958 for more details. 

2. Go to Network $>$ SD-WAN, select the Performance SLAs tab, and click Create New. 

3. Enter a name for the performance SLA, such as google, and set the Server to google.com. See Health checks for more details. 

4. Click OK. 

5. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

6. Enter a name for the rule, such as gmail. 

7. Configure the following settings: 

Priority Rule 

Name 

gmail 

Source 

Source address 

User group 

Destination 

Addre 

Max 

mize 

Bang 

widt 

(SLA 

Internet 

1Google 

mail 

X 

Application 

Outgoing Interfaces 

Select a strategy for how outgoing interfaces willbe chosen. 

OManual 

Manually assign outgoing interfaces, 

. Best Quality 

The interface with the best measured performance is selected 

O Lowest Cost (SLA) 

The interface that meets SLA targets is selected.When there is a tie, the interface with the 

lowest assigned cost is selected 

OMaximize Bandwidth (SLA) 

Interface preference 

Zone preference 

Measured SLA 

Quality criteria 

Forward DSCP 

Reverse DSCP 

Status 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/37290bb513221199163661a3c97324ebc8cbab026bc41940e498a039f15b6b95.jpg)


ble 

Internet Service 

Strategy 

Interface 

preference 

Measured SLA 

Quality criteria 

Google-Gmail 

Best Quality 

wan1 and wan2 

google 

Latency 

# 8. Click OK.

# To configure an SD-WAN rule to use priority:

```txt
config system sdwan  
config health-check  
edit "google"  
set server "google.com"  
set members 1 2  
next  
end  
config service  
edit 1  
set name "gmail"  
set mode priority  
set internet-service enable  
set internet-service-id 65646 
```

```txt
set health-check "google" set link-cost-factor latency set priority-members 1 2 next end end 
```

# To diagnose the Performance SLA status:

FGT # diagnose sys sdwan health-check google   
Health Check google):   
Seq(1): state(alive), packet-loss $(0.000\%)$ latency(14.563), jitter(4.334) sla_map $= 0x0$ Seq(2): state(alive), packet-loss $(0.000\%)$ latency(12.633), jitter(6.265) sla_map $= 0x0$ FGT # diagnose sys sdwan service4 1   
Service(1):   
TOS $(0\times 0 / 0\times 0)$ ,protocol(0:1->65535),Mode(priority),link-cost-facotr(latency), link-cost- threshold(10),health-check google) Members: 1: Seq_num(2), alive, latency: 12.633, selected 2: Seq_num(1), alive, latency: 14.563, selected   
Internet Service: Google-Gmail(65646) 

As wan2 has a smaller latency, SD-WAN will put Seq_num(2) on top of Seq_num(1) and wan2 will be used to forward Gmail traffic. 

# Lowest cost (SLA) strategy

When using Lowest Cost (SLA) mode (sla in the CLI), SD-WAN will choose the lowest cost link that satisfies SLA to forward traffic. The lowest possible cost is 0. If multiple eligible links have the same cost, the Interface preference order will be used to select a link. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/815145e2ac0bac6c86eed89528b41c70a488da769b18bf5aa25389d4264935db.jpg)


In this example, your wan1 and wan2 SD-WAN interfaces connect to two ISPs that both go to the public internet. The cost of wan2 is less than that of wan1. You want to configure Gmail services to use the lowest cost interface, but the link quality must meet a standard of latency: 10ms, and jitter: 5ms. 

# To configure an SD-WAN rule to use Lowest Cost (SLA):

1. On the FortiGate, add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 958 for details. 

2. Go to Network $>$ SD-WAN, select the Performance SLAs tab, and click Create New. 

3. Enter a name for the performance SLA, such as google, and set the Server to google.com. 

4. Enable SLA Target. Set the Latency threshold to 10 ms, and the Jitter threshold to 5 ms. See Health checks for more details. 

5. Click OK. 

6. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

7. Enter a name for the rule, such as gmail. 

8. Configure the following settings: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/be4be1b0cf803f8ceeb48a6af4fd372be2cea472e814af1c4a5f9d6ca661fff3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/7ffe888b557e244e45df9d7b2f4538af7f3a3ee0e313e850b1bae7b637a296ae.jpg)


9. Click OK. 


To configure an SD-WAN rule to use SLA:


```txt
config system sdwan
config members
edit 1
set interface "wan1"
set cost 10
next
edit 2
set interface "wan2"
set cost 5
next
end
config health-check
edit "google"
set server "google.com"
set members 1 2
config sla
edit 1
set latency-threshold 10
set jitter-threshold 5
next
end
next
end
config service
edit 1
set name "gmail"
set mode sla
set internet-service enable
set internet-service-id 65646
config sla
edit "google"
set id 1
next
end
set priority-members 1 2
next
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/c840da5b8da4d94665019f5b525aa778e7532daadfaac566f1d94982294719b6.jpg)


If no SD-WAN zone is specified, members are added to the default virtual-wan-link zone. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/01a586456a68651e8c0859eb68bacd01695d92bbe501351b890ca6ee4bee5669.jpg)


The CLI command set minimum-sla-meet-members allows you to specify the number of links that must meet SLA for the rule to take effect. If the number of members is less than the minimum set with this command, the rule will not take effect. 

# To diagnose the performance SLA status:

FGT # diagnose sys sdwan health-check status   
Health Check(google):   
Seq(1): state(alive), packet-loss $(0.000\%)$ latency(14.563), jitter(4.334) sla_map $= 0\times 0$ Seq(2): state(alive), packet-loss $(0.000\%)$ latency(12.633), jitter(6.265) sla_map $= 0\times 0$ FGT # diagnose sys sdwan service4 1   
Service(1): Address Mode(IPV4) flags $= 0\times 0$ TOS $(0x0 / 0x0)$ , Protocol(0: 1->65535), Mode(sla) Members:<<BR>> 1: Seq_num(2), alive, sla(0x1),cfg_order(1), selected 2: Seq_num(1), alive, sla(0x1),cfg_order(0), selected   
Internet Service: Google.Gmail(65646) 

When both wan1 and wan2 meet the SLA requirements, Gmail traffic will only use wan2. If only wan1 meets the SLA requirements, Gmail traffic will only use wan1, even though it has a higher cost. If neither interface meets the requirements, wan2 will be used. 

If both interface had the same cost and both met the SLA requirements, the first link configured in set priority-members would be used. 

# Load balancing strategy with SLA targets

SD-WAN rules can be configured to load balance traffic out of all the interfaces that satisfy the SLA target. 

The load balancing strategy known as maximize bandwidth (load-balance) prior FortiOS 7.4.1 is now configured within Lowest Cost (SLA) mode (sla) SD-WAN rules. 

By enabling load balancing mode (set load-balance enable) inside the lowest cost SD-WAN rule, SD-WAN will choose all of the links that satisfy the SLA target to forward traffic based on a load balancing algorithm. The load balancing algorithm, or hash method, can be one of the following: 

<table><tr><td>round-robin</td><td>All traffic is distributed to selected interfaces in equal portions and circular order. This is the default method, and the only option available when using the GUI.</td></tr><tr><td>source-ip-based</td><td>All traffic from a source IP is sent to the same interface.</td></tr><tr><td>source-dest-ip-based</td><td>All traffic from a source IP to a destination IP is sent to the same interface.</td></tr><tr><td>inbandwidth</td><td>All traffic is distributed to a selected interface with most available bandwidth for incoming traffic.</td></tr><tr><td>outbandwidth</td><td>All traffic is distributed to a selected interface with most available bandwidth for outgoing traffic.</td></tr><tr><td>bibandwidth</td><td>All traffic is distributed to a selected interface with most available bandwidth for both incoming and outgoing traffic.</td></tr></table>

When the inbandwidth, outbandwidth, or bibandwidth load balancing algorithm is used, the FortiGate will compare the bandwidth based on the configured upstream and downstream bandwidth values. 

The interface speedtest can be used to populate the bandwidth values based on the speedtest results. See GUI speed test on page 1159 for details. 

# To manually configure the upstream and downstream bandwidth values:

```txt
config system interface edit <interface> set estimated-upstream-bandwidth <speed in kbps> set estimated-downstream-bandwidth <speed in kbps> next end 
```

# Example

Based on the same topology as the preceding example, your wan1 and wan2 SD-WAN interfaces connect to two ISPs that both go to the public internet. You want to configure Gmail services to use both of the interface, but the link quality must meet a standard of latency: 10ms, and jitter: 5ms. This can maximize the bandwidth usage by using load balancing. 

# To configure an SD-WAN rule to use load balancing with SLA targets in the GUI:

1. On the FortiGate, add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 958 for details. 

2. Go to Network $>$ SD-WAN, select the Performance SLAs tab, and click Create New. 

3. Enter a name for the performance SLA, such as google, and set the Server to google.com. 

4. Enable SLA Target. Set the Latency threshold to 10 ms, and the Jitter threshold to 5 ms. See Health checks for more details. 

5. Click OK. 

6. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

7. Enter a name for the rule, such as gmail. 

# 8. Configure the following settings:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/6dba7b73a69080e52bff447ac38d5fec874620c20428b344c71243d6567a07c5.jpg)


# 9. Click OK.

# To configure an SD-WAN rule to use load balancing with SLA targets in the CLI:

```txt
config system sdwan  
config members  
edit 1  
set interface "wan1"  
set cost 10  
next  
edit 2 
```

```batch
set interface "wan2" set cost 5 next end config health-check edit "google" set server "google.com" set members 1 2 config sla edit 1 set latency-threshold 10 set jitter-threshold 5 next end next end config service edit 1 set name "gmail" set load-balance enable set mode sla set internet-service enable set internet-service-name "Google-Gmail" config sla edit "google" set id 1 next end set priority-members 1 2 next end 
```

# To diagnose the performance SLA status:

FGT # diagnose sys sdwan health-check status   
Health Check google):   
Seq(1): state(alive), packet-loss $(0.000\%)$ latency(14.563), jitter(4.334) sla_map $= 0\times 0$ Seq(2): state(alive), packet-loss $(0.000\%)$ latency(12.633), jitter(6.265) sla_map $= 0\times 0$ FGT # diagnose sys sdwan service4 1   
Service(1): Address Mode(IPV4) flags $= 0\times 0$ TOS $(0\times 0 / 0\times 0)$ , Protocol(0: 1->65535), Mode(load-balance) Members:<<BR>>   
1: Seq_num(1), alive, sla(0x1), num of pass(1), selected   
2: Seq_num(2), alive, sla(0x1), num of pass(1), selected   
Internet Service: Google.Gmail(65646) 

When both wan1 and wan2 meet the SLA requirements, Gmail traffic will use both wan1 and wan2. If only one of the interfaces meets the SLA requirements, Gmail traffic will only use that interface. 

If neither interface meets the requirements but the health-check is still alive, then wan1 and wan2 tie. The traffic will try to balance between wan1 and wan2, using both interfaces to forward traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/92a290f56bb7ffbe4163e0c3bcf9dacd802e4a3a59a8bc1864d6db9bf8f4616d.jpg)


The maximize bandwidth (load-balance) strategy used prior to FortiOS 7.4.1 is now known as the load balancing strategy. This strategy can be configured under the manual mode and the lowest cost (SLA) strategies. 

l When the load balancing strategy is configured under the manual mode strategy, SLA targets are not used. 

l When the load balancing strategy is configured under the lowest cost (SLA) strategy, SLA targets are used. 

The load balancing strategy functionality remains the same as the maximum bandwidth (SLA) strategy when it is configured inside the lowest cost (SLA) strategy: load balance traffic out of all the interfaces that satisfy the SLA targets. Interface cost is not considered when selecting the best path when the load balancing strategy is used. 

# Load balancing strategy

The maximize bandwidth (load-balance) strategy used prior to FortiOS 7.4.1 is now known as the load balancing strategy. This strategy can be configured under the manual mode and the lowest cost (SLA) strategies. 

l When the load balancing strategy is configured under the manual mode strategy, SLA targets are not used (see Load balancing strategy without SLA targets for an example configuration). 

l When the load balancing strategy is configured under the lowest cost (SLA) strategy, SLA targets are used (see Load balancing strategy with SLA targets for an example configuration). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/ccdee5c1e4ecf60f9739906820b07a35c83cc7db6e19f2a45a597f01394d2e12.jpg)


The load balancing strategy functionality remains the same as the maximum bandwidth (SLA) strategy when it is configured inside the lowest cost (SLA) strategy: load balance traffic out of all the interfaces that satisfy the SLA targets. Interface cost is not considered when selecting the best path when the load balancing strategy is used. 

# Hybrid strategy of priority and SLA modes

A hybrid strategy for service rules is where priority mode and SLA mode work together for sla-mode service rules. See Best quality strategy on page 1040 and Lowest cost (SLA) strategy on page 1044 for more information about priority mode and SLA mode. 

With the hybrid strategy, SD-WAN selects the best member based on both SLA value and link quality (latency, jitter, packet-loss). Additionally, health-check supports custom-profile as a link-cost-factor, allowing for a more customized SLA evaluation based on various link quality metrics. 

In the hybrid mode, the sla-mode service rule selects the outgoing interface based on the following criteria: 

1. Highest SLA Value: The SD-WAN member with the highest SLA value is chosen. 

2. Tie-breaker 1: If multiple members have the same SLA value, the system compares members' cost to determine the better option. 

3. Tie-breaker 2: If there is still a tie, members' quality based on specified link-cost-factor is considered and is used for ranking. 

4. Tie-breaker 3: If there is still a tie, cfg_order is considered. 

The following CLI commands are available: 

```txt
config system sdwan   
config health-check edit <health-check name> set packet-loss-weight <weight> set latency-weight <weight> set jitter-weight <weight> set bandwidth-weight <weight> config bla edit 1 set link-cost-factor custom-profile-1 set custom-profile-threshold <threshold> next end next end config service edit 1 set mode bla set tie-break priority set link-cost-factor custom-profile-1 set link-cost-threshold <threshold> config bla edit <health-check name> set id 1 next end end next 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>packet-loss-weight &lt;weight&gt;</td><td>Coefficient of packet-loss in the formula of custom-profile-1 (0 - 10000000, default = 0).</td></tr><tr><td>latency-weight &lt;weight&gt;</td><td>Coefficient of latency in the formula of custom-profile-1 (0 - 10000000, default = 0).</td></tr><tr><td>jitter-weight &lt;weight&gt;</td><td>Coefficient of jitter in the formula of custom-profile-1 (0 - 10000000, default = 0).</td></tr><tr><td>bandwidth-weight &lt;weight&gt;</td><td>Coefficient of reciprocal of available bidirectional bandwidth in the formula of custom-profile-1 (0 - 10000000, default = 0).</td></tr><tr><td>link-cost-factor custom-profile-1</td><td>Custom profile allowing for a more customized SLA evaluation based on various link quality metrics.</td></tr><tr><td>custom-profile-threshold&lt;threshold&gt;</td><td>Custom profile threshold for SLA to be marked as pass (0 - 10000000, default = 0).</td></tr><tr><td>tie-break priority</td><td>Select the best members that meet the SLA based on link-cost-factor. This command is only configurable for sla-mode service rule.</td></tr><tr><td>link-cost-factor custom-profile-1</td><td>Link cost factor. This command is only configurable when tie-break is set to priority.</td></tr><tr><td>link-cost-threshold&lt;threshold&gt;</td><td>Percentage threshold change of link cost values that will result in policy route regeneration (0 - 10000000, default = 10). This command is only configurable when tie-break is set to priority.</td></tr></table>

# Example

This example shows how the sla-mode service rule selects the outgoing interface based on different criteria as members experience various degradation. 

The configuration contains the following components: 

l Two PoPs: 

l The primary PoP has two hubs (Hub-1 and Hub-2). 

l The secondary PoP has one hub (Hub-3). 

l Spoke-1 has six overlays, with two overlay connections to each hub. 

l Spoke-1 has three BGP neighbors, with one BGP neighbor for each hub. 

l All BGP neighbors are established on loopback IPs. 

l Each hub has two paths to external peers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/0026fe2a5077ad41f8186668a981cad0f010d7f12e3bc08349dd968f5247e659.jpg)


1. Configure Spoke-1: 

```txt
config system sdwan   
set status enable   
config zone edit "virtual-wan-link" next edit "PoP1" set minimum-sla-meet-members 2 next edit "PoP2"   
next   
end   
config members edit 1 set interface"H1_T11" set zone "PoP1" next edit 2 set interface"H1_T22" set zone "PoP1" next edit 3 set interface"H2_T11" set zone "PoP1"   
next 
```

```txt
edit 4 set interface "H2_T22" set zone "PoP1" next edit 5 set interface "H3_T11" set zone "PoP2" next edit 6 set interface "H3_T22" set zone "PoP2" next end config health-check edit "Hubs" set server "172.31.100.100" set source 172.31.0.65 set members 0 set packet-loss-weight 1 set latency-weight 1 set jitter-weight 1 config ssl edit 1 set link-cost-factor latency packet-loss jitter custom-profile-1 set latency-threshold 100 set jitter-threshold 20 set packetloss-threshold 10 set custom-profile-threshold 60 next end next end config service edit 1 set mode sla set zone-mode enable set dst "all" set src "CORP_LAN" set tie-break priority set link-cost-factor packet-loss set link-cost-threshold 1 config ssl edit "Hubs" set id 1 next end set priority-zone "PoP1" "PoP2" next end 
```

2. Check the initial SD-WAN status on Spoke-1: 

# diagnose sys sdwan health-check   
Health Check(Hubs):   
Seq(1 H1_T11): state(alive), packet-loss $(0.000\%)$ , latency(0.256), jitter(0.030), mos(4.404),   
custom_profile(0.286), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996), sla_ map $= 0\times 1$ Seq(2 H1_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.215), jitter(0.010), mos(4.404),   
custom_profile(0.225), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ Seq(3 H2_T11): state(alive), packet-loss $(0.000\%)$ , latency(0.219), jitter(0.022), mos(4.404),   
custom_profile(0.241), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996), sla_ map $= 0\times 1$ Seq(4 H2_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.208), jitter(0.013), mos(4.404),   
custom_profile(0.221), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ Seq(5 H3_T11): state(alive), packet-loss $(0.000\%)$ , latency(0.199), jitter(0.014), mos(4.404),   
custom_profile(0.213), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996), sla_ map $= 0\times 1$ Seq(6 H3_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.191), jitter(0.010), mos(4.404),   
custom_profile(0.200), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ 

Zone PoP1 is preferred over zone PoP2 because the number of in-sla members in PoP1 is four, which is more than the configured minimum-sla-meet-members. 

In the preferred zone PoP1, all members have the same SLA value (0x01), cost (0), and link quality (packet-loss $0 . 0 0 0 \%$ ). As a result, the first member in the cfg-order, H1_T11, is selected as the best outgoing interface. 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x14200$ use-shortcut-sla use-shortcut Tie break: priority Shortcut priority: 2 Gen(4765), TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ , Protocol(0): src(1->65535):dst(1->65535), Mode(sla), link-costfactorpacket-loss), link-cost-threshold(1), sla compare-order Service role: standalone Members(6): 1: Seq_num(1 H1_T11 PoP1 active), alive, sla(0x1),gid(0),cfg_order(0),local cost(0), packet loss: $0.000\%$ , selected 2:Seq_num(2 H1_T22 PoP1 active), alive, sla(0x1),gid(0),cfg_order(0), local cost(0), packet loss: $0.000\%$ , selected 3:Seq_num(3 H2_T11 PoP1 active), alive, sla(0x1),gid(0),cfg_order(0),local cost(0), packet loss: $0.000\%$ , selected 4:Seq_num(4 H2_T22 PoP1 active), alive, sla(0x1),gid(0),cfg_order(0),local cost(0), packet loss: $0.000\%$ , selected 5:Seq_num(5 H3_T11 PoP2 standby), alive, sla(0x1),gid(0),cfg_order(1),local cost(0), packet loss: $0.000\%$ , selected 6:Seq_num(6 H3_T22 PoP2 standby), alive, sla(0x1),gid(0),cfg_order(1),local cost(0), packet loss: $0.000\%$ , selected Src address(1): 10.0.0.0-10.255.255.255 Dst address(1): 0.0.0.0-255.255.255.255 

Traffic matching service 1 selects H1_T11 as outgoing interface: 

```txt
# diagnose sniffer packet any 'host 172.31.200.200' 4  
interfaces=[any]  
filters=[host 172.31.200.200]  
2.863817 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
2.863926 H1_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
2.864236 H1_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
2.864389 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
3.862809 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
3.862836 H1_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
3.863040 H1_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
3.863072 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply 
```

3. Introduce packet-loss on some members, then check the SD-WAN status on Spoke-1: 

# diagnose sys sdwan health-check   
Health Check(Hubs):   
Seq(1 H1_T11): state(alive), packet-loss $(8.000\%)$ , latency(0.259), jitter(0.026), mos(4.400),   
custom_profile(8.285), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ Seq(2 H1_T22): state(alive), packet-loss $(6.000\%)$ , latency(0.253), jitter(0.083), mos(4.401),   
custom_profile(6.337), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_ map $= 0\times 1$ Seq(3 H2_T11): state(alive), packet-loss $(5.000\%)$ , latency(0.228), jitter(0.028), mos(4.402),   
custom_profile(5.256), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ Seq(4 H2_T22): state(alive), packet-loss $(1.000\%)$ , latency(0.219), jitter(0.014), mos(4.404),   
custom_profile(1.232), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_ map $= 0\times 1$ Seq(5 H3_T11): state(alive), packet-loss $(0.000\%)$ , latency(0.229), jitter(0.068), mos(4.404),   
custom_profile(0.297), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ Seq(6 H3_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.191), jitter(0.016), mos(4.404),   
custom_profile(0.207), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999998), sla_ map $= 0\times 1$ 

Zone PoP1 is preferred over zone PoP2 because the number of in-sla members in PoP1 is four, which is more than the configured minimum-sla-meet-members. 

In the preferred zone PoP1, all members have the same SLA value (0x01) and cost (0). As a result, the members' quality based on packet-loss is considered, and the member H2_T22 with lowest packet-loss is selected as the best outgoing interface. 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x14200$ use-shortcut-sla use-shortcut Tie break: priority Shortcut priority: 2 Gen(7067), TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ , Protocol(0): src(1->65535):dst(1->65535), Mode(sla), link-costfactorpacket-loss), link-cost-threshold(1), sla compare-order Service role: standalone Members(6): 

```csv
1: Seq_num(4 H2_T22 PoP1 active), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), packet loss: 1.000%, selected  
2: Seq_num(3 H2_T11 PoP1 active), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), packet loss: 5.000%, selected  
3: Seq_num(2 H1_T22 PoP1 active), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), packet loss: 6.000%, selected  
4: Seq_num(1 H1_T11 PoP1 active), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), packet loss: 8.000%, selected  
5: Seq_num(5 H3_T11 PoP2 standby), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), packet loss: 0.000%, selected  
6: Seq_num(6 H3_T22 PoP2 standby), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), packet loss: 0.000%, selected  
Src address(1):  
10.0.0.0-10.255.255.255  
Dst address(1):  
0.0.0.0-255.255.255 
```

Traffic matching service 1 selects H2_T22 as outgoing interface: 

```txt
# diagnose sniffer packet any 'host 172.31.200.200' 4  
interfaces=[any]  
filters=[host 172.31.200.200]  
3.755271 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
3.755377 H2_T22 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
3.755708 H2_T22 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
3.755759 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
4.754278 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
4.754352 H2_T22 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
4.754572 H2_T22 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
4.754617 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply 
```

4. Introduce some latency on H2_T22, then check the SD-WAN status on Spoke-1: 

On H2_T22, custom_profile $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ (weight 1 * packet-loss 1.190) $^ +$ (weight $\uparrow ^ { * }$ latency 60.202) $^ +$ (weight 1 * jitter $0 . 0 1 0 ) = 6 1 . 4 0 2$ , which is above the threshold of 60, so H2_T22 is out of SLA. 

# diagnose sys sdwan health-check   
Health Check(Hubs):   
Seq(1 H1_T11: state(alive), packet-loss(8.333%), latency(0.257), jitter(0.034), mos(4.400),   
custom_profile(8.623), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ Seq(2 H1_T22: state(alive), packet-loss(6.052%), latency(0.219), jitter(0.012), mos(4.401),   
custom_profile(6.183), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_ map $= 0\times 1$ Seq(3 H2_T11: state(alive), packet-loss(5.271%), latency(0.214), jitter(0.012), mos(4.403),   
custom_profile(3.797), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ Seq(4 H2_T22: state(alive), packet-loss(1.190%), latency(60.202), jitter(0.010), mos(4.372),   
custom_profile(61.402), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998),   
sla_map $= 0\times 0$ Seq(5 H3_T11: state(alive), packet-loss(0.000%), latency(0.224), jitter(0.074), mos(4.404),   
custom_profile(0.298), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ 

```txt
Seq(6 H3_T22): state(alive), packet-loss(0.000%), latency(0.194), jitter(0.017), mos(4.404), custom_profile(0.211), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sha map=0x1 
```

Zone PoP1 is preferred over zone PoP2 because the number of in-sla members in PoP1 is three, which is more than the configured minimum-sla-meet-members. 

In the preferred zone PoP1, H2_T11, H1_T22 and H1_T11 have the same highest SLA value (0x01) and cost(0). As a result, the members' quality based on packet-loss is considered and the member H2_T11 with lowest packet-loss is selected as the best outgoing interface. 

# diagnose sys sdwan service4   
Service(1):Address Mode(IPV4) flags $= 0x14200$ use-shortcut-sla use-shortcut Tie break: priority Shortcut priority:2 Gen(347),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(sla),link-costfactorpacket-loss),link-cost-threshold(1),sla compare-order Service role:standalone Members(6): 1:Seq_num(3 H2_T11 PoP1 active), alive, sla(0x1),gid(0),cfg_order(0),local cost(0), packet loss: $5.000\%$ , selected 2:Seq_num(2 H1_T22 PoP1 active), alive, sla(0x1),gid(0),cfg_order(0),local cost(0), packet loss: $6.000\%$ , selected 3:Seq_num(1 H1_T11 PoP1 active), alive, sla(0x1),gid(0),cfg_order(0),local cost(0), packet loss: $8.000\%$ , selected 4:Seq_num(5 H3_T11 PoP2 standby), alive, sla(0x1),gid(0),cfg_order(1),local cost(0), packet loss: $0.000\%$ , selected 5:Seq_num(6 H3_T22 PoP2 standby), alive, sla(0x1),gid(0),cfg_order(1),local cost(0), packet loss: $0.000\%$ , selected 6:Seq_num(4 H2_T22 PoP1 standby), alive, sla(0x0),gid(0),cfg_order(0),local cost(0), packet loss: $1.000\%$ , selected Src address(1): 10.0.0.0-10.255.255.255 Dst address(1): 0.0.0.0-255.255.255 

Traffic matching service 1 selects H2_T11 as outgoing interface: 

```txt
# diagnose sniffer packet any 'host 172.31.200.200' 4  
interfaces=[any]  
filters=[host 172.31.200.200]  
2.235538 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
2.235629 H2_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
2.235955 H2_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
2.235990 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
3.234544 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
3.234570 H2_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
3.234776 H2_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
3.234811 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply 
```

5. Introduce some latency on H2_T11 and H1_T22, then check the SD-WAN status on Spoke-1: 

H2_T11, H1_T22, and H2_T22 are out of SLA becasue custom_profile on them are above the threshold of 60. 

# diagnose sys sdwan health-check   
Health Check(Hubs):   
Seq(1 H1_T11): state(alive), packet-loss $(9.000\%)$ , latency(0.281), jitter(0.023), mos(4.400),   
custom_profile(9.305), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ Seq(2 H1_T22): state(alive), packet-loss $(6.000\%)$ , latency(60.233), jitter(0.021), mos(4.369),   
custom_profile(66.254), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997),   
sla_map $= 0\times 0$ Seq(3 H2_T11): state(alive), packet-loss $(4.000\%)$ , latency(60.214), jitter(0.016), mos(4.371),   
custom_profile(64.231), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997),   
sla_map $= 0\times 0$ Seq(4 H2_T22): state(alive), packet-loss $(1.000\%)$ , latency(60.236), jitter(0.020), mos(4.372),   
custom_profile(61.255), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998),   
sla_map $= 0\times 0$ Seq(5 H3_T11): state(alive), packet-loss $(0.000\%)$ , latency(0.217), jitter(0.015), mos(4.404),   
custom_profile(0.232), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_ map $= 0\times 1$ Seq(6 H3_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.223), jitter(0.028), mos(4.404),   
custom_profile(0.251), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_ map $= 0\times 1$ 

Zone PoP2 is preferred over zone PoP1 because the number of in-sla members in zone PoP1 is one, which is less than the configured minimum-sla-meet-members. 

In the preferred zone PoP2, all members have the same SLA value (0x01), cost (0), and link quality (packet-loss $0 . 0 0 0 \%$ ). As a result, the first member in cfg-order, H3_T11, is selected as the best outgoing interface. 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x14200$ use-shortcut-sla use-shortcut Tie break: priority Shortcut priority: 2 Gen(956), TOS $(0\texttt{x} 0 / 0\texttt{x} 0)$ , Protocol(0): src(1->65535):dst(1->65535), Mode(sla), link-costfactorpacket-loss), link-cost-threshold(1), sla-compare-order Service role: standalone Members(6): 1:Seq_num(5 H3_T11 PoP2 active), alive, sla(0x1),gid(0),cfg_order(1),local cost(0), packet loss: $0.000\%$ , selected 2:Seq_num(6 H3_T22 PoP2 active), alive, sla(0x1),gid(0),cfg_order(1), local cost(0), packet loss: $0.000\%$ , selected 3:Seq_num(4 H2_T22 PoP1 standby), alive, sla(0x0),gid(0),cfg_order(0),local cost(0), packet loss: $1.000\%$ , selected 4:Seq_num(3 H2_T11 PoP1 standby), alive, sla(0x0),gid(0),cfg_order(0),local cost(0), packet loss: $4.000\%$ , selected 5:Seq_num(2 H1_T22 PoP1 standby), alive, sla(0x0),gid(0),cfg_order(0),local cost(0), packet loss: $6.000\%$ , selected 6:Seq_num(1 H1_T11 PoP1 standby), alive, sla(0x0),gid(0),cfg_order(0),local cost(0), packet loss: $9.000\%$ , selected Src address(1): 

```txt
10.0.0.0-10.255.255.255  
Dst address(1): 0.0.0.0-255.255.255.255 
```

Traffic matching service 1 selects H3_T11 as outgoing interface: 

```txt
# diagnose sniffer packet any 'host 172.31.200.200' 4  
interfaces=[any]  
filters=[host 172.31.200.200]  
3.611593 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
3.611685 H3_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
3.611972 H3_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
3.612009 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
4.611686 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
4.611746 H3_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
4.611916 H3_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
4.611948 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply 
```

# SDN dynamic connector addresses in SD-WAN rules

SDN dynamic connector addresses can be used in SD-WAN rules. FortiGate supports both public (AWS, Azure, GCP, OCI, AliCloud) and private (Kubernetes, VMware ESXi and NSX, OpenStack, ACI, Nuage) SDN connectors. 

The configuration procedure for all of the supported SDN connector types is the same. This example uses an Azure public SDN connector. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/d1139384908fd4afa0a34f620da0e477cb27aff1e9e6d809a858a85abb52c854.jpg)


There are four steps to create and use an SDN connector address in an SD-WAN rule: 

1. Configure the FortiGate IP address and network gateway so that it can reach the Internet. 

2. Create an Azure SDN connector. 

3. Create a firewall address to associate with the configured SDN connector. 

4. Use the firewall address in an SD-WAN service rule. 

# To create an Azure SDN connector:

1. Go to Security Fabric $>$ External Connectors. 

2. Click Create New. 

3. In the Public SDN section, click Microsoft Azure. 

4. Enter the following: 

<table><tr><td>Name</td><td>azure1</td></tr><tr><td>Status</td><td>Enabled</td></tr><tr><td>Update Interval</td><td>Use Default</td></tr><tr><td>Server region</td><td>Global</td></tr><tr><td>Directory ID</td><td>942b80cd-1b14-42a1-8DCF-4b21dece61ba</td></tr><tr><td>Application ID</td><td>14dbd5c5-307e-4ea4-8133-68738141feb1</td></tr><tr><td>Client secret</td><td>xxxxxxxx</td></tr><tr><td>Resource path</td><td>disabled</td></tr></table>

5. Click OK. 

# To create a firewall address to associate with the configured SDN connector:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Enter the following: 

<table><tr><td>Name</td><td>azure-address</td></tr><tr><td>Type</td><td>Dynamic</td></tr><tr><td>Sub Type</td><td>Fabric Connector Address</td></tr><tr><td>SDN Connector</td><td>azure1</td></tr><tr><td>Addresses to collect</td><td>Private</td></tr><tr><td>Filter</td><td>SecurityGroup=edsouza-centos</td></tr><tr><td>Interface</td><td>Any</td></tr></table>

New Address 

Name 

Interface 

Type 

Sub Type 

SDN Connector 

Addresses to collect 

Filter 

Comments 

azure-address 

米 Change

Dynamic 

Fabric Connector Address 

AnyPrivatePublic 

Y SecurityGroup=edsouze-centos 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/baab5031633b2597faef939153f82601a75de4b681d3499b97533cacab8f3466.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/86bca2a44321459d01994cab624faec91977379df4b7abf909bbada89dfb218a.jpg)


Cancel 

4. Click OK. 

# To use the firewall address in an SD-WAN service rule:

1. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

2. Set the Name to Azure1. 

3. For the Destination Address select azure-address. 

4. Configure the remaining settings as needed. See SD-WAN rules on page 1022 for details. 

# 5. Click OK.

# Diagnostics

Use the following CLI commands to check the status of and troubleshoot the connector. 

# To see the status of the SDN connector:

```csv
# diagnose sys sdn status
SDN Connector Type Status Updating Last update
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
 ...
.
...
...
 ...
.
...
 ...
.
...
 ...
.
...
 ...
.
...
 ...
.
...
 ...
.
...
 ...
.
...
 ...
.
...
 ...
.
...
 ...
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
?
.
.
....
.
...
..
?
...
?
...
?
...
?
...
?
... 
...
...
...
...
...
...
...
...
...
...
...
...
 ...
...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
 ...
?
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
.
....
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
?
;
-
;
.
;
.
.
.
.
.
.
.
....
.
....
#
....
#
....
#
....
#
....
#
......
....
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
..
....
..
....
....
....
....
>
....
....
=
....
=
....
=
....
=
....
= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		= =
		-<nl> 
```

# To debug the SDN connector to resolve the firewall address:

```txt
diagnose debug application azd -1 Debug messages will be on for 30 minutes.   
azd sdn connector azure1 start updating IP addresses azd checking firewall address object azure-address-1, vd 0 IP address change, new list: 10.18.0.4 10.18.0.12 
```

```txt
# diagnose sys sdwan service4  
Service(2): Address Mode(IPV4) flags=0x0  
TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)  
Service role: standalone  
Member sub interface:  
Members:  
1: Seq_num(1), alive, selected  
Dst address:  
10.18.0.4 - 10.18.0.4  
10.18.0.12 - 10.18.0.12  
... ...  
... ...  
... ... 
```

# Application steering using SD-WAN rules

This topic covers how to use application steering in a topology with multiple WAN links. The following examples illustrate how to use different strategies to perform application steering to accommodate different business needs: 

l Application matching on page 1064 

l Static application steering with a manual strategy on page 1065 

l Dynamic application steering with lowest cost and best quality strategies on page 1068 

By default, individual applications and application groups cannot be selected in SD-WAN rules. To enable this functionality in the GUI, go to System $>$ Feature Visibility and enable Application Detection Based SD-WAN. In the CLI, enter: 

```txt
config system global set gui-app-detection-sdwan enable end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/dcaf388ed333ee63e3a497d8dd3fc0152fa04145be9ec279a793d8fd123c0393.jpg)


For application based steering to work, application control must be enabled in a policy. See Application control on page 2257. 

# Application matching

To apply application steering, SD-WAN service rules match traffic based on the applications that are in the application signature database. To view the signatures, go to Security Profiles $>$ Application Signatures and select Signature. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/866df05ab96231dcd306ba73e9bbaad1f9f712e23d32e80f6bd2a98cfb5a788c.jpg)


On the first session that passes through, the IPS engine processes the traffic in the application layer to match it to a signature in the application signature database. The first session does not match any SD-WAN rules because the signature has not been recognized yet. When the IPS engine recognizes the application, it records the 3-tuple IP address, protocol, and port in the application control Internet Service ID list. To view the application and corresponding 3-tuple: 

```markdown
# diagnose sys sdwan internet-service-app-ctrl-list [app ID]
52.114.142.254
MicrosoftTeams(43541 4294837333): 52.114.142.254 6 443 Fri Jun 18 13:52:18 2021 
```

The recognized application and 3-tuple stay in the application control list for future matches to occur. If there are no hits on the entry for eight hours, the entry is deleted. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/61985e1ca22b90bdfff5c16e4dc421632bade00a0908ecdee9d574fdca35af06.jpg)


For services with multiple IP addresses, traffic might not match the expected SD-WAN rule because the traffic is destined for an IP address that hat no previously been recognized by the FortiGate. The diagnose sys sdwan internet-service-appctrl-list command can be used to help troubleshoot such situations. 

# Static application steering with a manual strategy

This example covers a typical usage scenario where the SD-WAN has two members: MPLS and DIA. DIA is primarily used for direct internet access to internet applications, such as Office365, Google applications, Amazon, and Dropbox. MPLS is primarily used for SIP, and works as a backup when DIA is not working. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/fe8073c8a9ac454fad2a43489602d90b1e572725de47fecd4c76ebd955721270.jpg)


This example configures all SIP traffic to use MPLS while all other traffic uses DIA. If DIA is not working, the traffic will use MPLS. 

By default, individual applications and application groups cannot be selected in SD-WAN rules. To enable this functionality in the GUI, go to System $>$ Feature Visibility and enable Application Detection Based SD-WAN. In the CLI, enter: 

```txt
config system global set gui-app-detection-sdwan enable end 
```

# To configure an SD-WAN rule to use SIP and DIA in the GUI:

1. Add port1 (DIA) and port2 (MPLS) as SD-WAN members, and configure a static route. See Underlay on page 959 for details. 

2. Create a firewall policy with an Application Control profile configured. See Security on page 961 for details. 

3. Go to Network > SD-WAN, select the SD-WAN Rules tab, and click Create New. 

4. Enter a name for the rule, such as SIP. 

5. Click the Application field and select the applicable SIP applications from the Select Entries panel. 

6. Under Outgoing Interfaces, select Manual. 

7. For Interface preference, select MPLS. 

8. Click OK. 

9. Click Create New to create another rule. 

10. Enter a name for the rule, such as Internet. 

11. Click the Address field and select all from the panel. 

12. Under Outgoing Interfaces, select Manual. 

13. For Interface preference, select DIA. 

14. Click OK. 

# To configure the firewall policy using the CLI:

```txt
config firewall policy edit 1 set name "1" set srcintf "dmz" set dstintf "virtual-wan-link" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set utm-status enable set fsso disable set application-list "default" set ssl-ssh-profile "certificate-inspection" set nat enable next end 
```

# To configure an SD-WAN rule to use SIP and DIA using the CLI:

```txt
config system sdwan   
set status enable   
config members edit 1 set interface "MPLS" next edit 2 set interface "DIA" next end config service edit 1 set name "SIP" set internet-service enable set internet-service-app-ctrl 34640 152305677 38938 26180 26179 30251 next edit 2 set name "Internet" set dst "all" set priority-members 1 next 
```

end 

end 

All SIP traffic uses MPLS. All other traffic goes to DIA. If DIA is broken, the traffic uses MPLS. If you use VPN instead of MPLS to run SIP traffic, you must configure a VPN interface, for example vpn1, and then replace member 1 from MPLS to vpn1 for SD-WAN member. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/6e47bfd8be55af9f0ef62fbfc71eb06f63c3ad851edea2d190515e31e4e0a5f2.jpg)


If no SD-WAN zone is specified, members are added to the default virtual-wan-link zone. 

# To use the diagnose command to check performance SLA status using the CLI:

# diagnose sys sdwan service4 1 

Service(1): Address Mode(IPV4) flags=0x0 

TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual) Members:<<BR>> 

1: Seq_num(1), alive, selected 

Internet Service: SIP(4294836224 34640) SIP.Method(4294836225 152305677) SIP.Via.NAT(4294836226 38938) SIP_Media.Type.Application(4294836227 26180) SIP_Message(4294836228 26179) SIP_Voice (4294836229 30251) 

# diagnose sys sdwan service4 2 

Service(2): Address Mode(IPV4) flags=0x0 

TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual) Members:<<BR>> 

1: Seq_num(2), alive, selected 

Dst address: 0.0.0.0-255.255.255.255 

# diagnose sys sdwan internet-service-app-ctrl-list 

Ctrl application(SIP 34640):Internet Service ID(4294836224) 

Ctrl application(SIP.Method 152305677):Internet Service ID(4294836225) 

Ctrl application(SIP.Via.NAT 38938):Internet Service ID(4294836226) 

Ctrl application(SIP_Media.Type.Application 26180):Internet Service ID(4294836227) 

Ctrl application(SIP_Message 26179):Internet Service ID(4294836228) 

Ctrl application(SIP_Voice 30251):Internet Service ID(4294836229) 

# Dynamic application steering with lowest cost and best quality strategies

In this example, the SD-WAN has three members: two ISPs (DIA_1 and DIA_2) that are used for access to internet applications, and an MPLS link that is used exclusively as a backup for business critical applications. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/5815716b27e467c4debba17b7a3b82cadf94c9801409cfe8c497d1890dac234c.jpg)


Business applications, such as Office365, Google, Dropbox, and SIP, use the Lowest Cost (SLA) strategy to provide application steering, and traffic falls back to MPLS only if both ISP1 and ISP2 are down. Nonbusiness applications, such as Facebook and Youtube, use the Best Quality strategy to choose between the ISPs. 

By default, individual applications and application groups cannot be selected in SD-WAN rules. To enable this functionality in the GUI, go to System $>$ Feature Visibility and enable Application Detection Based SD-WAN. In the CLI, enter: 

```txt
config system global set gui-app-detection-sdwan enable end 
```

# To configure the SD-WAN members, static route, and firewall policy in the GUI:

1. Add port1 (DIA_1), port2 (DIA_2), and port3 (MPLS) as SD-WAN members. Set the cost of DIA_1 and DIA_2 to 0, and MPLS to 20. See Underlay on page 959 for details. 

2. Configure a static route. See Routing on page 960 for details. 

3. Create a firewall policy to allow traffic out on SD-WAN, with an Application Control profile configured. See Security on page 961 for details. 

# To configure the SD-WAN rule and performance SLA checks for business critical application in the GUI:

1. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

2. Set the name to BusinessCriticalApps. 

This rule will steer your business critical traffic to the appropriate link based on the Lowest Cost (SLA). 

3. Set Source address to all. 

4. Under Destination, set Application to your required applications. In this example: Microsoft.Office.365, Microsoft.Office.Online, Google.Docs, Dropbox, and SIP. 

5. Under Outgoing Interfaces, select Lowest Cost (SLA). 

The lowest cost is defined in the SD-WAN member interface settings (see Underlay on page 959). The lowest possible cost is 0, which represents the most preferred link. In this example, DIA_1 and DIA_2 both have a cost of 0, while MPLS has a cost of 20 because it is used for backup. 

6. In Interface preference, add the interfaces in order of preference when the cost of the links is tied. In this example, DIA_1, DIA_2, then MPLS. 

MPLS will always be chosen last, because it has the highest cost. DIA_1 and DIA_2 have the same cost, so an interface is selected based on their order in the Interface preference list. 

7. Set Required SLA target to ensure that only links that pass your SLA target are chosen in this SD-WAN rule: 

a. Click in the Required SLA target field. 

b. In the Select Entries pane, click Create. The New Performace SLA pane opens. 

c. Set Name to BusinessCriticalApps_HC. 

This health check is used for business critical applications in your SD-WAN rule. 

d. Leave Protocol set to Ping, and add up to two servers, such as office.com and google.com. 

e. Set Participants to Specify, and add all three interfaces: DIA_1, DIA_2, and MPLS. 

f. Enable SLA Target. 

The attributes in your target determine the quality of your link. The SLA target of each link is compared when determining which link to use based on the lowest cost. Links that meet the SLA target are preferred over links that fail, and move to the next step of selection based on cost. If no links meet the SLA target, then they all move to the next step. 

In this example, disable Latency threshold and Jitter threshold, and set Packet loss threshold to 1. 

g. Click OK. 

h. Select the new performance SLA to set it as the Required SLA target. 

When multiple SLA targets are added, you can choose which target to use in the SD-WAN rule. 

# Priority Rule

Name BusinessSCriticalApps 

Source address 

all 

User group 

Destination 

Address 

Internet Service 

+ 

Application 

G 

Microsoft.Office.365 fce.365 

Microsoft.Office.Online fice.Or 

Outgoing Interfaces 

Select a strategy for how outgoing interfaces willbe chosen. 

O Manual 

The interface with the best measured performance is selected 

O Lowest Cost (SLA) 

The interface that meets SLA targets is selected.When there is a tie, the interface with the 

lowest assigned cost is selected. 

. Maximize Bandwidth (SLA) 

Traffic is load balanced among interfaces that meet SLA targets 

Interface preference 

DIA_1(port1) 

DlA 2 (port2) 

MPLS (port3) 

Zone preference 

Required SLA target 

BusinessCriticalApps_HC 

Forward DSCP 

Reverse DSCP 

Status 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a9aab0bb8b6d37f950084770235dedf220526303550a658bb130c1f039847022.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/90e3b2fb20d4455bd11c592c972563cff8a7660071f29426239262d3a4706c1c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/b4ba04c1169a2a05a698656afaa8f7e055a5966fc0f7516ab4e5033429bb0bdd.jpg)


oK 

Cancel 

8. Click OK to create the SD-WAN rule. 

<table><tr><td></td><td>Packet Loss</td><td>Latency</td><td>Jitter</td></tr><tr><td>BusinessCriticalApps_HC</td><td>1.00%</td><td></td><td></td></tr><tr><td>DIA_1 (port1)</td><td>0.00%</td><td>12.52ms</td><td>1.29ms</td></tr><tr><td>DIA_2 (port2)</td><td>0.00%</td><td>12.76ms</td><td>1.45ms</td></tr><tr><td>MPLS (port3)</td><td>0.00%</td><td>12.72ms</td><td>1.45ms</td></tr></table>

API Preview 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/571460469f2972050e71fbfdb7a04f3ea4dc412c8c0c637a7e3338279f389145.jpg)


Implicit Rule 

BestQuality 

Lowest Cost (SLA) 

Maximize Bandwidth (SLA) 

Online Help 

Video Tutorials 

# To configure the SD-WAN rule and performance SLA checks for non-business critical application in the GUI:

1. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

2. Set the name to NonBusinessCriticalApps. 

This rule will steer your non-business critical traffic to the appropriate link based on the Best Quality. No SLA target must be met, as the best link is selected based on the configured quality criteria and interface preference order. 

3. Set Source address to all. 

4. Under Destination, set Application to your required applications. In this example: Facebook, and Youtube. 

5. Under Outgoing Interfaces, select Best Quality. 

6. In Interface preference, add the interfaces in order of preference. 

By default, a more preferred link has an advantage of $10 \%$ over a less preferred link. For example, when latency is used, the preferred link’s calculated latency $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ real latency $1 ( 1 + 1 0 \% )$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/9d1f38308b8ec87cf38e9d7ced6063270d2af81787f4b4d8b9f22c16b8ac5b94.jpg)


The preferred link advantage can be customized in the CLI when the mode is priority (Best Quality) or auto: 

```txt
config system sdwan  
config service  
edit <id>  
set link-cost-threshold <integer>  
next  
end  
end 
```

7. Create and apply a new performance SLA profile: 

a. Click in the Measured SLA field. 

b. In the drop-down list, click Create. The New Performace SLA pane opens. 

c. Set Name to NonBusinessCritical_HC. 

This health check is used for non-business critical applications in your SD-WAN rule. 

d. Leave Protocol set to Ping, and add up to two servers, such as youtube.com and facebook.com. 

e. Set Participants to Specify, and add the DIA_1 and DIA_2 interfaces. In this example, MPLS is not used for non-business critical applications. 

f. Leave SLA Target disabled. 

g. Click OK. 

h. Select the new performance SLA from the list to set it as the Measured SLA. 

8. Set Quality criteria as required. In this example, Latency is selected. 

For bandwidth related criteria, such as Downstream, Upstream, and Bandwidth (bi-directional), the selection is based on available bandwidth. An estimated bandwidth should be configured on the interface to provide a baseline, maximum available bandwidth. 

# Priority Rule

N 

NonBusinessCriticalApps 

API Preview 

Source 

Source address 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/30e023a3c9be68ad08a8f3e2c8d42f0f708b0dedf69cc5181ac7f0aff1b20a40.jpg)


User group 

Destination 

Address 

Internet Service 

Application 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/0f4a573081d42264ce0bcfb0ac9b4da70b7a77c70b609fb86f732da3016ffb6a.jpg)


fFacebook 

YouTube 

X 

X 

Implicit Rule 

Best Quality 

Lowtest Cost (SLA) 

Maximizeost(dwidth (SLA) 

Online Help 

Video Tutorials 

# Outgoing Interfaces

Select a strategy for how outgoing interfaces willbe chosen. 

OManual 

. Best Quality 

The interface with the best measured performance is selected. 

O Lowest Cost (SLA) 

lowest assigned cost is selected. 

OMaximize Bandwidth (SLA) 

Traffic is load balanced among interfaces that meet SLA targets. 

Interface preference 

DIA_1(port1) 

DIA_2(port2) 

Zone preference 

Measured SLA 

Quality criteria 

Forward DSCP 

Reverse DSCP 

Enable 

Disable 

# 9. Click OK to create the SD-WAN rule.

# To configure the SD-WAN members, static route, and firewall policy in the CLI:

# 1. Configure the interfaces:

```tcl
config system interface
edit "port1"
set ip <class_ip&net_netmask>
set alias "DIA_1"
set role wan
next
edit "port2"
set ip <class_ip&net_netmask>
set alias "DIA_2"
set role wan
next
edit "port3"
set ip <class_ip&net_netmask>
set alias "MPLS"
set role wan
next
end 
```

# 2. Configure the SD-WAN members:

```txt
config system sdwan  
set status enable  
config members  
edit 1  
    set interface "port1"  
    set gateway 172.16.20.2  
next  
edit 2  
    set interface "port2"  
    set gateway 172.17.80.2  
next  
edit 3  
    set interface "port3"  
    set gateway 10.100.20.2  
    set cost 20  
next  
end  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a5e53f81fa369432ce653c92db670c2b57717ffd21eca878650265adeb1a0e1d.jpg)


If no SD-WAN zone is specified, members are added to the default virtual-wanlink zone. 

3. Configure a static route. See Routing on page 960 for details. 

4. Create a firewall policy to allow traffic out on SD-WAN, with an Application Control profile configured. See Security on page 961 for details. 

# To configure the SD-WAN rule and performance SLA checks for business critical application in the CLI:

1. Configure the BusinessCriticalApps_HC health-check: 

```txt
config system sdwan  
config health-check  
edit "BusinessCriticalApps_HC"  
set server "office.com" "google.com"  
set members 1 2 3  
config ssl  
edit 1  
set link-cost-factor packet-loss  
set packetloss-threshold 1  
next  
end  
next  
end 
```

2. Configure the BusinessCriticalApps service to use Lowest Cost (SLA): 

```txt
config system sdwan config service edit 1 
```

```txt
set name "BusinessCriticalApps"  
set mode sla  
set src "all"  
set internet-service enable  
set internet-service-app-ctrl 17459 16541 33182 16177 34640  
config sla  
edit "BusinessCriticalApps_HC"  
set id 1  
next  
end  
set priority-members 1 2 3  
next  
end 
```

# To configure the SD-WAN rule and performance SLA checks for non-business critical application in the CLI:

1. Configure the nonBusinessCriticalApps_HC health-check: 

```txt
config system sdwan  
config health-check  
edit "NonBusinessCriticalApps_HC"  
set server "youtube.com" "facebook.com"  
set members 1 2  
next  
end  
end 
```

2. Configure the NonBusinessCriticalApps service to use Lowest Cost (SLA): 

```txt
config system sdwan   
config service edit 4 set name "NonBusinessCriticalApps" set mode priority set src "all" set internet-service enable set internet-service-app-ctrl 15832 31077 set health-check "NonBusinessCriticalApps_HC" set priority-members 1 2 next end   
end 
```

# Verification

Check the following GUI pages, and run the following CLI commands to confirm that your traffic is being steered by the SD-WAN rules. 

# Health checks

# To verify the status of each of the health checks in the GUI:

1. Go to Network > SD-WAN, select the Performance SLAs tab, and select each of the health checks from the list. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/9420e5aafebb395e2ca0c04f89a25dbd7fb3385b85da7d1056d63614b5d9f807.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/d464280497fc6be1298afb7ba4d5809a41c46da1277cdb6272251a7dbc07599a.jpg)


# To verify the status of each of the health checks in the CLI:

```python
# diagnose sys sdwan health-check
Health Check(BusinessCritical_HC):
Seq(1 port1): state(alive), packet-loss(0.000%) latency(12.884), jitter(0.919) sla_map=0x1
Seq(2 port2): state(alive), packet-loss(0.000%) latency(13.018), jitter(0.723) sla_map=0x1
Seq(3 port3): state(alive), packet-loss(0.000%) latency(13.018), jitter(0.923) sla_map=0x1
Health Check(NonBusinessCritical_HC):
Seq(1 port1): state(alive), packet-loss(0.000%) latency(6.888), jitter(0.953) sla_map=0x0
Seq(2 port2): state(alive), packet-loss(0.000%) latency(6.805), jitter(0.830) sla_map=0x0 
```

# Rule members and hit count

# To verify the active members and hit count of the SD-WAN rule in the GUI:

1. Go to Network > SD-WAN and select the SD-WAN Rules tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/e281c6d268bd38b80a0d039cd4571662f77c102cb92c119ebb4deac51f8dcdb4.jpg)


The interface that is currently selected by the rule has a checkmark next to its name in the Members column. Hover the cursor over the checkmark to open a tooltip that gives the reason why that member is selected. If multiple members are selected, only the highest ranked member is highlighted (unless the mode is Maximize Bandwidth (SLA)). 

# To verify the active members and hit count of the SD-WAN rule in the CLI:

# diagnose sys sdwan service4   
Service(3):Address Mode(IPV4) flags $= 0\mathrm{x}0$ Gen(13)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(0:1->65535)，Mode(sla)，sla-compare-order Members: 1:Seq_num(1 port1),alive，sla(0x1)，cfg_order(0)，cost(0)，selected 2:Seq_num(2 port2)，alive，sla(0x1)，cfg_order(1)，cost(0)，selected 3:Seq_num(3 port3)，alive，sla(0x1)，cfg_order(2)，cost(20)，selected Internet Service:Dropbox(4294836727,0,0,017459）Google.Docs(4294836992,0,0,016541) Microsoft.Office.365(4294837472,0,0,033182）Microsoft.Office.Offine(4294837475,0,0,016177）SIP (4294837918,0,0,034640) Src address: 0.0.0.0-255.255.255.255   
Service(4):Address Mode(IPV4) flags $= 0\mathrm{x}0$ Gen(211)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(0：1->65535)，Mode(priority)，link-cost-factor(latency)，linkcost-threshold(1O)，health-check(NonBusinessCritical_HC) Members: 1:Seq_num(1 port1)，alive，latency:5.712，selected 2:Seq_num(2 port2)，alive，latency:5.511，selected Internet Service:Facebook(4294836806,0,0,015832）YouTube(4294838537,0,0,031077) Src address: 0.0.0.0-255.255.255.255 

# Applications and sessions

# To verify sessions in FortiView:

1. Go to a dashboard and add the FortiView Cloud Applications widget sorted by bytes. See Cloud application view on page 185 for details. 

2. Drill down on an application, such as YouTube, then select the Sessions tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/0af17e36789a5a805a4d4fd3d2d63e1d7086566178a8cb200ccfd5e1d76b742b.jpg)


# To verify applications identified by Application Control in SD-WAN:

# diagnose sys sdwan internet-service-app-ctrl-list 

```txt
Steam(16518 4294838108): 23.6.148.10 6 443 Thu Apr 15 08:51:54 2021  
Netflix(18155 4294837589): 54.160.93.182 6 443 Thu Apr 15 09:13:25 2021  
Netflix(18155 4294837589): 54.237.226.164 6 443 Thu Apr 15 10:04:37 2021  
Minecraft(27922 4294837491): 65.8.232.41 6 443 Thu Apr 15 09:12:19 2021  
Minecraft(27922 4294837491): 65.8.232.46 6 443 Thu Apr 15 09:02:07 2021  
Minecraft(27922 4294837491): 99.84.244.51 6 443 Thu Apr 15 10:23:57 2021  
Minecraft(27922 4294837491): 99.84.244.63 6 443 Thu Apr 15 10:03:30 2021  
YouTube(31077 4294838537): 74.125.69.93 6 443 Thu Apr 15 08:52:59 2021  
YouTube(31077 4294838537): 108.177.112.136 6 443 Thu Apr 15 09:33:53 2021  
YouTube(31077 4294838537): 142.250.1.93 6 443 Thu Apr 15 10:35:13 2021 
```

# DSCP tag-based traffic steering in SD-WAN

Differentiated Services Code Point (DSCP) tags can be used to categorize traffic for quality of service (QoS). SD-WAN traffic steering on an edge device can be provided based on the DSCP tags. 

This section provides an example of using DSCP tag-based traffic steering using secure SD-WAN. Traffic from the customer service and marketing departments at a headquarters are marked with separate DSCP tags by the core switch and passed to the edge FortiGate. The edge FortiGate reads the tags, then steers traffic to the preferred interfaces based on the defined SD-WAN rules. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/c90e0df7807b52857e026beba1b3eda27e3582ce66dd746648c8b57aa7ced177.jpg)


VoIP and social media traffic are steered. VoIP traffic from the customer service department is more important than social media traffic. The edge FortiGate identifies the tagged traffic based on SD-WAN rules then steers the traffic: 

l VoIP traffic is marked with DSCP tag 011100 and steered to the VPN overlay with the lowest jitter, to provide the best quality voice communication with the remote PBX server. 

l Social media traffic is marked with the DSCP tag 001100 and steered to the internet connection with the lowest cost. 

The following is assumed to be already configured: 

l Two IPsec tunnels (IPsec VPN on page 2583): 

l Branch-HQ-A on Internet_A (port 1) 

l Branch-HQ-B on Internet_B (port 5) 

l Four SD-WAN members in two zones (Underlay on page 959): 

l Overlay zone includes members Branch-HQ-A and Branch-HQ-B 

l virtual-wan-link zone includes members Internet_A and Internet_B Internet_A has a cost of 0 and Internet_B has a cost of 10. When using the lowest cost strategy, Internet_A will be preferred. Both members are participants in the Default_DNS performance SLA. 

l A static route that points to the SD-WAN interface (Routing on page 960). 

l Two firewall policies: 

Name 

SD-WAN-OUT 

Overlay-OUT 

<table><tr><td>From</td><td>port3</td><td>port3</td></tr><tr><td>To</td><td>virtual-wan-link</td><td>Overlay</td></tr><tr><td>Source</td><td>all</td><td>all</td></tr><tr><td>Destination</td><td>all</td><td>all</td></tr><tr><td>Schedule</td><td>always</td><td>always</td></tr><tr><td>Service</td><td>all</td><td>all</td></tr><tr><td>Action</td><td>Accept</td><td>Accept</td></tr><tr><td>NAT</td><td>enabled</td><td>enabled</td></tr></table>

After the topology is configured, you can proceed with the configuration of the edge FortiGate: 

l Configuring SD-WAN rules on page 1079 

l Results on page 1081 

# Configuring SD-WAN rules

Configure SD-WAN rules to govern the steering of DSCP tag-based traffic to the appropriate interfaces. Traffic is steered based on the criteria that are configured in the SD-WAN rules. 

In this example, three SD-WAN rules are configured to govern DSCP tagged traffic: 

l VoIP-Steer for VoIP traffic. 

l Facebook-DSCP-steer for Social media traffic. 

l All-traffic for all of the Other web traffic. 

After configuring the rules, go to Network $>$ SD-WAN and select the SD-WAN Rules tab to check the rules. 

# VoIP traffic

VoIP traffic is steered to the Overlay zone. 

DSCP values are usually 6-bit binary numbers that are padded with zeros at the end. VoIP traffic with DSCP tag 011100 will become 01110000. This 8-bit binary number is represented in its hexadecimal form, 0x70, as the type of service bit pattern (tos) value. The type of service evaluated bits (tos-mask) hexadecimal value of 0xf0 (11110000 in binary) is used to check the four most significant bits in the tos value. The four most significant bits of the tos (0111) are used to match the first four bits of the DSCP tag. Only the nonzero bit positions in the tos-mask are used for comparison; the zero bit positions are ignored. 

The Best quality (priority mode) strategy is used to select the preferred interface, with the Quality criteria (link-cost-members) set to Jitter. The interface with the lowest amount of jitter is selected. For more information about configuring SD-WAN rules with the Best Quality strategy, see Best quality strategy on page 1040. 

# To configure the rule for DSCP tagged VoIP traffic using the CLI:

config sys sdwan config service 

```txt
edit 5 set name "VoIP-Steer" set mode priority set tos 0x70 set tos-mask 0xf0 set dst "all" set health-check "Default_DNS" set link-cost-factor jitter set priority-members 4 3 next end end 
```

# Social media traffic

Social media traffic is steered to the virtual-wan-link zone. 

DSCP values are usually 6-bit binary numbers that are padded with zeros at the end. Social media traffic traffic with DSCP tag 001100 will become 00110000. This 8-bit binary number is represented in its hexadecimal form, 0x30, as the tos value. The tos-mask hexadecimal value of 0xf0 (11110000 in binary) is used to check the four most significant bits in the tos value. The four most significant bits of the tos (0011) are used to match the first four bits of the DSCP tag. Only the non-zero bit positions in the tos-mask are used for comparison; the zero bit positions are ignored. 

The Manual (manual mode) strategy is used to select the preferred interface. Internet_B (port5, priority member 2) is set as the preferred interface to steer all social media traffic to. For more information about configuring SD-WAN rules with the manual strategy, see Manual strategy on page 1037. 

# To configure SD-WAN rule for DSCP tagged social media traffic using the CLI:

```txt
config system sdwan  
config service  
edit 3  
set name "Facebook-DSCP-steer"  
set mode manual  
set tos 0x30  
set tos-mask 0xf0  
set dst "all"  
set priority-members 2 1  
next  
end 
```

# Other web traffic

Other web traffic is steered to the virtual-wan-link zone. 

The Lowest Cost (SLA) strategy (sla mode) is used to select the preferred interface. The interface that meets the defined SLA targets (Default_DNS in this case) is selected. If there is a tie, the interface with the lowest cost is selected, Internet_A (port1) in this case. 

For more information about configuring SD-WAN rules with the Lowest Cost (SLA) strategy, see Lowest cost (SLA) strategy on page 1044. 


To configure SD-WAN rule for all other web traffic using the CLI:


```txt
config system sdwan  
config service  
edit 2  
set name "All-traffic"  
set mode sla  
set dst "all"  
config sla  
edit "Default_DNS"  
set id 1  
next  
end  
set priority-members 1 2  
next  
end 
```

# Results

These sections show the function of SD-WAN with respect to DSCP tagged traffic steering, and can help confirm that it is running as expected: 

l Verifying the DSCP tagged traffic on FortiGate on page 1081 

l Verifying the service rules on page 1082 

l Verifying traffic steering on the SD-WAN rules on page 1083 

l Verifying that steered traffic is leaving from the expected interface on page 1083 

# Verifying the DSCP tagged traffic on FortiGate

Packet sniffing is used to verify the incoming DSCP tagged traffic. See Using the FortiOS built-in packet sniffer for more information. 

Wireshark is used to verify that VoIP traffic is tagged with the expected DSCP tag, 0x70 or 0x30. 

VoIP traffic marked with DSCP tag 0x70: 

```txt
# diagnose sniffer packet any '(ip and ip[1] & 0xfc == 0x70)' 6 0 l 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a5beef9b5c2d08db4998b8307cfafc18db619c195964e29e905611c436a44ce3.jpg)


# Web traffic marked with DSCP tag 0x30:

# diagnose sniffer packet any '(ip and ip[1] & 0xfc == 0x30)' 6 0 l 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/806065be1e064ea6c0b352095cde1ebfa68f2a415336f687e87fa70aae320b27.jpg)


# Verifying the service rules

To check that the expected DSCP tags and corresponding interfaces are used by the SD-WAN rules to steer traffic: 

```txt
# diagnose sys sdwan service4
Service(5): Address Mode(IPV4) flags=0x0
    Gen(1), TOS(<b>0x70</b>/0xf0), Protocol(0: 1.&gt;65535), Mode(manual)
Members: 
```

1:Seq_num(4 <b>Branch-HQ-B</b>), alive, selected  
Dst address: 0.0.0.0-255.255.255.255  
Service(3): Address Mode(IPV4) flags $= 0x0$ Gen(1),TOS(<b>0x30</b>/0xf0),Protocol(0:1-&gt;65535),Mode(manual) Members: 1:Seq_num(2 <b>port5</b>), alive, selected  
Dst address: 0.0.0.0-255.255.255.255  
Service(2): Address Mode(IPV4) flags $= 0x0$ Gen(1),TOS(<b>0x0</b>/0x0),Protocol(0:1-&gt;65535),Mode(sla),sla compare-order Members: 1:Seq_num(1 <b>port1</b>), alive,sla(0x1),cfg_order(0),cost(0),selected 2:Seq_num(2 <b>port5</b>), alive,sla(0x1),cfg_order(1),cost(10),selected  
Dst address: 0.0.0.0-255.255.255.255 

# Verifying traffic steering on the SD-WAN rules

Go to Network $>$ SD-WAN and select the SD-WAN Rules tab to check the Hit Count on the SD-WAN interfaces. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/caca15e22019fc646db967be03dee6bb5339a8250facfc3326ee119ee6418a1c.jpg)


# Verifying that steered traffic is leaving from the expected interface

To confirm that web traffic (port 443) flows through the correct underlay interface members, and VoIP traffic flows through the correct overlay interface members, go to Dashboard $>$ FortiView Policies and double click on the policy name. 

Web traffic is expected to leave on Interface_A (port1) or Interface_B (port5): 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/33b689fb495a3b1ed9f6425e2ed62e3f84fbc06619ca88fe69760bd11a849566.jpg)


VoIP traffic is expected to leave on the preferred VPN_B_Tunnel (Branch-HQ-B) interface: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/ffb03f9e2e4ecffe94dc1b86b0660596b2b2184d88326af5fa4dcff9e7baeabf.jpg)


# ECMP support for the longest match in SD-WAN rule matching

The longest match SD-WAN rule can match ECMP best routes. The rule will select the egress ports on ECMP specific routes, and not the less specific routes, to transport traffic. 

The service mode determines which egress port on the ECMP specific routes is selected to forward traffic: 

l Manual (manual): The first configured alive port is selected. 

l Best Quality (priority): The best quality port is selected. 

l Lowest Cost (sla): The first configured or lower cost port in SLA is selected. 

# Example

By default, SD-WAN selects the outgoing interface from all of the links that have valid routes to the destination. In some cases, it is required that only the links that have the best (or longest match) routes 

(single or ECMP) to the destination are considered. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/309c97907522f73f7af64ff1d0c64e6681ddf70ad9b5fd348eb54534af1d8460.jpg)


In this example, four SD-WAN members in two zones are configured. The remote PC (PC_2 - 10.1.100.22) is accessible on port15 and port16, even though there are valid routes for all of the SD-WAN members. A single SD-WAN service rule is configured that allows traffic to balanced between all four of the members, but only chooses between port15 and port16 for the specific 10.1.100.22 address. 

A performance SLA health check is configured to monitor 10.1.100.2. An SD-WAN service rule in Lowest Cost (SLA) mode is configured to select the best interface to steer the traffic. In the rule, the method of selecting a member if more than one meets the SLA (tie-break) is configured to select members that meet the SLA and match the longest prefix in the routing table (fib-best-match). If there are multiple ECMP routes with the same destination, the FortiGate will take the longest (or best) match in the routing table, and choose from those interface members. 

# To configure the SD-WAN:

```tcl
config system sdwan  
config zone  
edit "virtual-wan-link"  
next  
edit "z1"  
next  
end  
config members  
edit 1  
set interface "port1"  
set gateway 172.16.200.2  
next  
edit 2  
set interface "dmz"  
set gateway 172.16.208.2  
next  
edit 3  
set interface "port15"  
set zone "z1"  
set gateway 172.16.209.2  
next  
edit 4  
set interface "port16"  
set zone "z1"  
set gateway 172.16.210.2  
next  
end  
config health-check  
edit "1"  
set server "10.1.100.2" 
```

```txt
set members 0   
config sla edit 1 next end   
next   
end   
config service edit 1 set name "1" set mode sla set dst "all" set src "172.16.205.0" config sla edit "1" set id 1 next end set priority-members 1 2 3 4 set tie-break fib-best-match next   
end 
```

# To check the results:

1. The debug shows the SD-WAN service rule. All of the members meet SLA, and because no specific costs are attached to the members, the egress interface is selected based on the interface priority order that is configured in the rule: 

```txt
FGT_A(root) # diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla  
Gen(4), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla compare-order  
Members(4):  
1: Seq_num(1 port1), alive, sla(0x1), gid(0),cfg_order(0), cost(0), selected  
2: Seq_num(2 dmz), alive, sla(0x1), gid(0),cfg_order(1), cost(0), selected  
3: Seq_num(3 port15), alive, sla(0x1), gid(0),cfg_order(2), cost(0), selected  
4: Seq_num(4 port16), alive, sla(0x1), gid(0),cfg_order(3), cost(0), selected  
Src address(1):  
172.16.205.0-172.16.205.255  
Dst address(1):  
0.0.0.0-255.255.255.255 
```

2. The routing table shows that there are ECMP default routes on all of the members, and ECMP specific (or best) routes only on port15 and port16: 

```txt
FGT_A(root) # get router info routing-table static  
Routing table for VRF=0  
S* 0.0.0.0/0 [1/0] via 172.16.200.2, port1  
[1/0] via 172.16.208.2, dmz  
[1/0] via 172.16.209.2, port15 
```

```txt
[1/0] via 172.16.210.2, port16  
S 10.1.100.22/32 [10/0] via 172.16.209.2, port15  
[10/0] via 172.16.210.2, port16 
```

Because tie-break is set to fib-best-match, the first configured member from port15 and port16 is selected to forward traffic to PC_2. For all other traffic, the first configured member from all four of the interfaces is selected to forward traffic. 

3. On PC-1, generate traffic to PC-2: 

```batch
ping 10.1.100.22 
```

4. On FGT_A, sniff for traffic sent to PC_2: 

```markdown
# diagnose sniffer packet any 'host 10.1.100.22' 4  
interfaces=[any]  
filters=[host 10.1.100.22]  
2.831299 port5 in 172.16.205.11 -> 10.1.100.22: icmp: echo request  
2.831400 port15 out 172.16.205.11 -> 10.1.100.22: icmp: echo request 
```

Traffic is leaving on port15, the first configured member from port15 and port16. 

# Override quality comparisons in SD-WAN longest match rule matching

In SD-WAN rules, the longest match routes will override the quality comparisons when all of the specific routes are out of SLA. 

With this feature in an SD-WAN rule: 

l Lowest Cost (sla): Even though all of the egress ports on specific routes (longest matched routes) are out of SLA, the SD-WAN rule still selects the first configured or lower-cost port from the egress ports to forward traffic. 

l Best Quality (priority): Even though the egress ports on specific routes (longest matched routes) have worse quality that all other ports on less specific routes, the SD-WAN rule still selects the best quality port from the ports on specific routes to forward traffic. 

This features avoids a situation where, if the members on specific routes (longest matched routes) are out of SLA or have worse quality, the traffic might be forwarded to the wrong members in SLA (higher quality) on the default or aggregate routes. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/1adf87d077313baa3188afd90b791d5ce02cfacc0f081c5da2d157702d24b87e.jpg)


In this example, four SD-WAN members in two zones are configured. The remote PC (PC_2 - 10.1.100.22) is accessible on port15 and port16, even though there are valid routes for all of the SD-WAN members. A single SD-WAN service rule is configured that allows traffic to balanced between all four of the members, but only chooses between port15 and port16 for the specific 10.1.100.22 address. If neither port15 nor port16 meet the SLAs, traffic will be forwarded on one of these interfaces, instead of on port1 or dmz. 

A performance SLA health check is configured to monitor 10.1.100.2. An SD-WAN service rule in Lowest Cost (SLA) mode is configured to select the best interface to steer the traffic. In the rule, the method of selecting a member if more than one meets the SLA (tie-break) is configured to select members that meet the SLA and match the longest prefix in the routing table (fib-best-match). If there are multiple ECMP routes with the same destination, the FortiGate will take the longest (or best) match in the routing table, and choose from those interface members. 

# To configure the SD-WAN:

```tcl
config system sdwan  
config zone  
edit "virtual-wan-link"  
next  
edit "z1"  
next  
end  
config members  
edit 1  
set interface "port1"  
set gateway 172.16.200.2  
next  
edit 2  
set interface "dmz"  
set gateway 172.16.208.2  
next  
edit 3  
set interface "port15"  
set zone "z1"  
set gateway 172.16.209.2  
next  
edit 4  
set interface "port16"  
set zone "z1"  
set gateway 172.16.210.2  
next  
end  
config health-check  
edit "1"  
set server "10.1.100.2"  
set members 0  
config ssl  
edit 1  
next  
end  
next 
```

```txt
config service  
edit 1  
set name "1"  
set mode rsa  
set dst "all"  
set src "172.16.205.0"  
config rsa  
edit "1"  
set id 1  
next  
end  
set priority-members 1 2 3 4  
set tie-break fib-best-match  
next  
end  
end 
```

# To check the results:

1. The debug shows the SD-WAN service rule. Both port15 and port16 are up, but out of SLA: 

```txt
FGT_A(root) # diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla  
Gen(3), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order  
Members(4):  
1: Seq_num(1 port1), alive, sla(0x1), gid(0),cfg_order(0), cost(0), selected  
2: Seq_num(2 dmz), alive, sla(0x1), gid(0),cfg_order(1), cost(0), selected  
3: Seq_num(3 port15), alive, sla(0x0), gid(0),cfg_order(2), cost(0), selected  
4: Seq_num(4 port16), alive, sla(0x0), gid(0),cfg_order(3), cost(0), selected  
Src address(1):  
172.16.205.0-172.16.205.255  
Dst address(1):  
0.0.0.0-255.255.255.255 
```

2. The routing table shows that there are ECMP default routes on all of the members, and ECMP specific (or best) routes only on port15 and port16: 

```txt
FGT_A(root) # get router info routing-table static  
Routing table for VRF=0  
S* 0.0.0.0/0 [1/0] via 172.16.200.2, port1  
[1/0] via 172.16.208.2, dmz  
[1/0] via 172.16.209.2, port15  
[1/0] via 172.16.210.2, port16  
S 10.1.100.22/32 [10/0] via 172.16.209.2, port15  
[10/0] via 172.16.210.2, port16 
```

Because tie-break is set to fib-best-match, even though both port15 and port16 are out of SLA, the first configured member of the two (port15) is selected to forward traffic to PC_2. For all other traffic, the first configured member from all of the interfaces that are in SLA is selected to forward traffic (port1). 

3. On PC-1, generate traffic to PC-2: 

```batch
ping 10.1.100.22 
```

4. On FGT_A, sniff for traffic sent to PC_2: 

```markdown
# diagnose sniffer packet any 'host 10.1.100.22' 4  
interfaces=[any]  
filters=[host 10.1.100.22]  
2.831299 port5 in 172.16.205.11 -> 10.1.100.22: icmp: echo request  
2.831400 port15 out 172.16.205.11 -> 10.1.100.22: icmp: echo request 
```

Traffic is leaving on port15, the first configured member from port15 and port16, even though both are out of SLA. 

# Internet service and application control steering

An application, application group, or application category can be selected as an SD-WAN service rule destination criterion for IPv4 and IPv6 address modes. 

To configure from the CLI: 

```txt
config system sdwan   
config service edit id> set internet-service enable set internet-service-app-ctrl [app id] set internet-service-app-ctrl-group [app group] set internet-service-app-ctrl-category [category id] next   
end 
```

To configure for IPv6 addressing mode from the CLI, enable addr-mode ipv6: 

```txt
config system sdwan  
config service  
edit <id>  
set addr-mode ipv6  
next  
end  
end 
```

To view the detected application category details based on category ID, use diagnose sys sdwan internet-service-app-ctrl-list cat-id <cat-id>. 

This topic includes a GUI and CLI Example for application category on page 1091 and a CLI Example for IPv6 on page 1095. 

# Example for application category

In this example, traffic steering is applied to traffic detected as video/audio (category ID 5) or email (category ID 21) and applies the lowest cost (SLA) strategy to this traffic. When costs are tied, the priority goes to member 1, dmz. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/287d3368786a1d69313cdd085dcd8e2c965d51c1cb105b689b065d72f5f94725.jpg)


# To configure application categories as an SD-WAN rule destination in the GUI:

1. Enable the feature visibility: 

a. Go to System $>$ Feature Visibility. 

b. In the Additional Features section, enable Application Detection Based SD-WAN. 

c. Click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/4173edaadb51e582c8d6c1e605db3f37ae0b3bad3e4be389a3f965eb4447f3fc.jpg)


To enable GUI visibility of application detection based SD-WAN in the CLI: 

config system global 

set gui-app-detection-sdwan enable 

end 

2. Configure the SD-WAN members: 

a. Go to Network $>$ SD-WAN, select the SD-WAN Zones tab, and click Create New $>$ SD-WAN Member. 

b. Set the Interface to dmz, and set the Gateway to 172.16.208.2. 

c. Click OK. 

d. Repeat these steps to create another member for the vlan100 interface with gateway 172.16.206.2. 

3. Configure the performance SLA (health check): 

a. Go to Network $>$ SD-WAN, and select the Performance SLAs tab, and click Create New. 

b. Configure the following settings: 

Name 1 

Protocol DNS 

Server 8.8.8.8 

SLA Target Enable 

c. Click OK. 

4. Configure the SD-WAN rule to use the video/audio and email application categories: 

a. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

b. In the Destination section, click the $^ +$ in the Application field. 

c. Click Category, and select Video/Audio and Email. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a26497528b33c354c7c3803507575276999c2674b347b4a8f9c818ba724d54f9.jpg)


d. Configure the other settings as needed. 

e. Click OK. 

5. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Configure the following settings: 

<table><tr><td>Incoming Interface</td><td>port5</td></tr><tr><td>Outgoing Interface</td><td>virtual-wan-link</td></tr><tr><td>Source</td><td>172.16.205.0</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Application Control</td><td>g-default</td></tr><tr><td>SSL Inspection</td><td>certificate-inspection</td></tr></table>

c. Click OK. 

# To configure application categories as an SD-WAN rule destination in the CLI:

1. Configure the SD-WAN settings: 

```txt
config system sdwan set status enable 
```

```txt
config zone edit "virtual-wan-link" next end config members edit 1 set interface "dmz" set gateway 172.16.208.2 next edit 2 set interface "vlan100" set gateway 172.16.206.2 next end config health-check edit "1" set server "8.8.8.8" set protocol dns set members 0 config sla edit 1 next end next end 
```

2. Configure the SD-WAN rule to use application categories 5 and 21: 

```txt
config system sdwan   
config service edit 1 set name "1" set mode sla set src "172.16.205.0" set internet-service enable set internet-service-app-ctrl-category 5 21 config sla edit "1" set id 1 next end set priority-members 1 2 next end 
```

3. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set srcintf "port5" 
```

```txt
set dstintf "virtual-wan-link"  
set action accept  
set srcaddr 172.16.205.0  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set ssl-ssh-profile "certificate-inspection"  
set application-list "g-default"  
next  
end 
```

# To test the configuration:

1. Verify that the traffic is sent over dmz: 

# diagnose firewall proute list   
list route policy info(vf=root):   
id=2133590017(0x7f2c0001) vwl_service $\coloneqq$ 1(1) vw1_mbr_seq $\coloneqq$ 1 2 dscp_tag $=$ 0xff 0xff flags $=$ 0x0   
tos $= 0\times 00$ tos_mask $= 0\times 00$ protocol $= 0$ sport $= 0$ -65535 iif $= 0$ dport $= 1$ -65535 path(2) oif $= 5$ (dmz) oif $= 95$ (vlan100)   
source(1): 172.16.205.0-172.16.205.255   
destination wildcard(1): 0.0.0.0/0.0.0.0   
internet service(2): (null)(0,5,0,0,0) (null)(0,21,0,0,0)   
hit_count=469 last_used=2021-12-15 15:06:05 

2. View some videos and emails on the PC, then verify the detected application details for each category: 

```txt
diagnose sys sdwan internet-service-app-ctrl-list cat-id 5  
List App Ctrl Database Entry(IPv4) in Kernel:  
Max_APP_Ctrl_Size=32768 Num_APP_Ctrl_Entry=4  
YouTube(31077 4294838537): IP=142.250.217.110 6 443  
YouTube(31077 4294838537): IP=173.194.152.89 6 443  
YouTube(31077 4294838537): IP=173.194.152.170 6 443  
YouTube(31077 4294838537): IP=209.52.146.205 6 443 
```

```txt
diagnose sys sdwan internet-service-app-ctrl-list cat-id 21  
List App Ctrl Database Entry(IPv4) in Kernel:  
Max_APP_Ctrl_Size=32768 Num_APP_Ctrl_Entry=1  
Gmail(15817 4294836957): IP=172.217.14.197 6 443 
```

3. Verify that the captured email traffic is sent over dmz: 

```txt
# diagnose sniffer packet any 'host 172.217.14.197' 4  
interfaces=[any]  
filters=[host 172.217.14.197]  
5.079814 dmz out 172.16.205.100.60592 -> 172.217.14.197.443: psh 2961561240 ack 2277134591 
```

4. Edit the SD-WAN rule so that dmz has a higher cost and vlan100 is preferred. 

5. Verify that the traffic is now sent over vlan100: 

# diagnose firewall proute list   
list route policy info(vf=root):   
id=2134048769(0x7f330001) vwl_service $\equiv$ 1(1) vw1_mbr_seq $= 2$ 1 dscp_tag $\equiv$ 0xff 0xff flags $\equiv$ 0x0   
tos $\equiv$ 0x00 tos_mask $\equiv$ 0x00 protocol $\equiv$ 0 sport $\equiv$ 0-65535 iif $\equiv$ 0 dport $\equiv$ 1-65535 path(2) oif $\equiv$ 95(vlan100)   
oif $= 5$ (dmz)   
source(1): 172.16.205.0-172.16.205.255   
destination wildcard(1): 0.0.0.0/0.0.0.0   
internet service(2): (null)(0,5,0,0,0) (null)(0,21,0,0,0)   
hit_count=635 last_used=2021-12-15 15:55:43 

```txt
# diagnose sniffer packet any 'host 172.217.14.197' 4
interfaces=[any]
filters=[host 172.217.14.197]
304.625168 vlan100 in 172.16.205.100.60592 -> 172.217.14.197.443: psh 2961572711 ack
2277139565 
```

# Example for IPv6

In this example, SD-WAN is configured to use an IPv6 service rule to steer traffic from FGT_A to FGT_B based on the following application control options: 

l Application Telnet 

l An application group for ping 

l An application category that includes SSH 

When the rule is matched, traffic is steered based on the lowest cost SLA strategy. In this example, vlan100 is the preferred interface, and traffic is routed to vlan100 on FGT_B. 

# To view the configuration:

1. View the SD-WAN configuration on FGT_A: 

SD-WAN has four members in the default virtual-wan-link zone, each with an IPv4 and IPv6 gateway. The SD-WAN service rule includes internet-service-app-ctrl 16091 for the Telnet, internetservice-app-ctrl-group "network-Ping" for ping , and internet-service-app-ctrl-category 15 for SSH applications. 

```txt
(sdwan) # show  
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "dmz"  
set gateway 172.16.208.2  
set gateway6 2000:172:16:208::2 
```

```txt
next edit 2 set interface "IPSec-1"   
next edit 3 set interface "agg1" set gateway 172.16.203.2 set gateway6 2000:172:16:203::2   
next edit 4 set interface "vlan100" set gateway 172.16.206.2 set gateway6 2000:172:16:206::2   
next   
end config health-check edit "1" set addr-mode ipv6 set server "2000::2:2:2:2" set members 0 config sla edit 1 next end   
next   
end config service edit 1 set name "1" set addr-mode ipv6 set mode sla set internet-service enable set internet-service-app-ctrl 16091 set internet-service-app-ctrl-group "network-Ping" set internet-service-app-ctrl-category 15 config sla edit "1" set id 1 next end set priority-members 4 1 2 3   
next   
end 
```

2. View the default route for FGT_A: 

```batch
config router static edit 5 set distance 1 set sdwan-zone "virtual-wan-link" 
```

```txt
next end 
```

3. View the firewall policy for FGT_A: 

The utm-status option is enabled to learn application 3T (3 tuple) information, and the default application profile of g-default is selected. 

```txt
config firewall policy edit 1 set uuid f09bddc4-def3-51ed-8517-0d8b6bc18f35 set srcintf "any" set dstintf "any" set action accept set srcaddr6 "all" set dstaddr6 "all" set schedule "always" set service "ALL" set utm-status enable set ssl-ssh-profile "certificate-inspection" set application-list "g-default" next end 
```

# To verify the configuration:

1. On FGT_A, check the routing table: 

The routing table has ECMP applied to default gateways for each SD-WAN member. 

get router info routing-table static   
Routing table for VRF $\coloneqq 0$ $\mathsf{S}^{*}$ 0.0.0.0/0 [1/0] via 172.16.203.2, agg1, [1/0] [1/0] via 172.16.206.2, vlan100, [1/0] [1/0] via 172.16.208.2, dmz, [1/0] [1/0] via IPSec-1 tunnel 172.16.209.2, [1/0] 

2. Check the SD-WAN service: 

Based on the service rule, member 4 named vlan100 is preferred. Traffic must also match the highlighted internet services. 

# diagnose system sdwan service   
Service(1): Address Mode(IPV6) flags $= 0x4200$ use-shortcut-sla use-shortcut Tie break:cfg Gen(2),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0:1->65535),Mode(sla),sla compare-order Members(4): 1:Seq_num(4 vlan100), alive,sla(0x1),gid(0),cfg_order(0),local cost(0),selected   
2:Seq_num(1 dmz),alive,sla(0x1),gid(0),cfg_order(1),local cost(0), selected 3:Seq_num(2 IPSec-1),alive,sla(0x1),gid(0),cfg_order(2),local cost(0), selected 4:Seq_num(3 agg1),alive,sla(0x1),gid(0),cfg_order(3),local cost(0), selected Internet Service(3): Telnet(4294837974,0,0,0,0 16091) IPv6.ICMP(4294837087,0,0,0,0 16321) Network Service(0,15,0,0,0) 

3. Initiate traffic for ping, Telnet, and SSH to FGT_B, then FGT_A will learn 3T information for these applications, and use the SD-WAN rule to route traffic for the applications to the preferred interface of vlan100. 

l Following is the sniffer traffic for ping application. The ping traffic flows out of DMZ before 3T information is recognized, then out from vlan100 after T3 traffic is recognized: 

# diagnose sniffer packet any 'host 2000::2:0:0:4' 4
interfaces=[any]
filters=[host 2000::2:0:0:4]
16.952138 port5 in 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 1
[flowlabel 0x5080d]
16.954571 dmz out 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 1
[flowlabel 0x5080d]
16.954920 dmz in 2000::2:0:0:4 -> 2000:172:16:205::100: icmp6: echo reply seq 1
16.955086 port5 out 2000::2:0:0:4 -> 2000:172:16:205::100: icmp6: echo reply seq 1
17.953277 port5 in 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 2
[flowlabel 0x5080d]
17.953455 dmz out 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 2
[flowlabel 0x5080d]
17.953622 dmz in 2000::2:0:0:4 -> 2000:172:16:205::100: icmp6: echo reply seq 2
17.953722 port5 out 2000::2:0:0:4 -> 2000:172:16:205::100: icmp6: echo reply seq 2
18.959823 port5 in 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 3
[flowlabel 0x5080d]
18.960005 vlan100 out 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 3
[flowlabel 0x5080d]
18.960015 agg1 out 2000:172:16:205::100 -> 2000::2:0:0:4: icmp6: echo request seq 3
[flowlabel 0x508D]
18.960024 port4 out 2000:172:16:205::1Oo -> 2Ooo::2OoO4 icmp6: echo request seq 3
[flowlabel $\mathbf{O}\mathbf{x}$ 5O8D]
18.96OZ95 vlan1Oo in 2Ooo::2OoO4 -> 2Ooo:172:16:2O5::1Oo icmp6: echo reply seq 3
18.96O449 port5 out 2Ooo::2OoO4 -> 2Ooo:172:16:2O5::1Oo icmp6: echo reply seq 3
19.9838O2 port5 in 2Ooo:172:16:2O5::1Oo -> 2Ooo::2OoO4 icmp6: echo request seq 4
[flowlabel $\mathbf{O}\mathbf{x}$ 5O8D] 

l Following is the sniffer traffic for Telnet application group. The Telnet traffic flows out of agg1 before 3T information is recognized, then out from vlan100 after T3 traffic is recognized: 

```txt
# diagnose sniffer packet any 'host 2000::2:0:0:4 and dst port 23' 4 interfaces=[any] filters=[host 2000::2:0:0:4 and dst port 23]  
4.096393 port5 in 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: syn 2723132265 [flowlabel 0xd4e65] 4.096739 agg1 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: syn 2723132265 [flowlabel 0xd4e65]  
4.096752 port4 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: syn 2723132265 [flowlabel 0xd4e65]  
5.503679 port5 in 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: psh 2723132345 ack  
544895389 [flowlabel 0xd4e65]  
5.503894 vlan100 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: psh 2723132345 ack  
544895389 [flowlabel 0xd4e65]  
5.503907 agg1 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: psh 2723132345 ack  
544895389 [flowlabel 0xd4e65]  
5.503918 port4 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: psh 2723132345 ack 
```

```txt
544895389 [flowlabel 0xd4e65]  
5.504641 port5 in 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: ack 544895390  
[flowlabel 0xd4e65]  
5.504713 vlan100 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: ack 544895390  
[flowlabel 0xd4e65]  
5.504721 agg1 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: ack 544895390  
[flowlabel 0xd4e65]  
5.504728 port4 out 2000:172:16:205::100.43128 -> 2000::2:0:0:4.23: ack 544895390  
[flowlabel 0xd4e65] 
```

l Following is the sniffer traffic for SSH application category. The SSH traffic flows out of dmz before 3T information is recognized, then out from vlan100 after T3 traffic is recognized: 

```txt
# diagnose sniffer packet any 'host 2000::2:0:0:4 and dst port 22' 4 interfaces=[any] filters=[host 2000::2:0:0:4 and dst port 22] 5.910752 port5 in 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: syn 980547187 [flowlabel 0xf1403] 5.911002 dmz out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: syn 980547187 [flowlabel 0xf1403] 5.914550 port5 in 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: ack 583860244 [flowlabel 0xf1403] 5.914651 dmz out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: ack 583860244 [flowlabel 0xf1403] ....... 8.116507 port5 in 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: psh 980549261 ack 583862554 [class 0x10] [flowlabel 0xf1403] 8.116663 vlan100 out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: psh 980549261 ack 583862554 [class 0x10] [flowlabel 0xf1403] 8.116674 agg1 out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: psh 980549261 ack 583862554 [class 0x10] [flowlabel 0xf1403] 8.116685 port4 out 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: psh 980549261 ack 583862554 [class 0x10] [flowlabel 0xf1403] 8.118135 port5 in 2000:172:16:205::100.35146 -> 2000::2:0:0:4.22: ack 583862598 [class 0x10] [flowlabel 0xf1403] ....... 8.118171 vlan1oo out 2oOo:172:16:2O5::1oO.35i46 -> 2oOo::2:Oo:O4.22: ack 583862598 [class 0x1o] [flowlabel 0xf14O3] ....... 
```

4. View the IPv6 application control internet service ID list: 

```txt
diagnose system sdwan internet-service-app-ctrl6-list Telnet(16091 4294837974): 2000::2:0:0:4 6 23 Thu Apr 20 17:43:00 2023 IPv6.ICMP(16321 4294837087): 2000::2:0:0:4 58 0 Thu Apr 20 17:43:00 2023 
```

5. View the IPv6 application control internet service ID list by category: 

```txt
diagnose system sdwan internet-service-app-ctrl6-category-list SSH(16060 4294837772): 2000::2:0:0:4 6 22 Thu Apr 20 17:43:00 2023 
```

# Use maximize bandwidth to load balance traffic between ADVPN shortcuts

When ADVPN is configured on a FortiGate spoke along with an SD-WAN rule set to Maximize Bandwidth SLA (GUI) or load balance mode (CLI) as well as tie-break set to fib-best-match, then spoke-to-spoke traffic is load balanced between multiple ADVPN shortcuts when the shortcuts are within the configured SLA conditions. 

Following is an example configuration with load-balance enabled and tie-break set to fib-best-match: 

```txt
config system sdwan  
config service  
edit 3  
set mode sla  
set load-balance enable  
set dst "all"  
config sla  
edit "ping"  
set id 1  
next  
end  
set priority-members 1 2  
set tie-break fib-best-match  
next  
end 
```

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/67ca6c9d04f9b17a98a2cab0fa03798653ea4af4d7faa7cf872d186b1652ce2e.jpg)


In this example SD-WAN is configured between one hub and multiple spokes, and the SD-WAN configuration shows SD-WAN rule 3 with the following required settings to enable spoke-to-spoke traffic between multiple ADVPN shortcuts: 

l set load-balance enable 

l set tie-break fib-best-match 

```batch
show system sdwan   
config system sdwan   
set status enable   
config zone edit "virtual-wan-link" next edit "zon2" next   
end   
config members edit 1 set interface "vd2-1" set cost 10 next edit 2 set interface "vd2-2" set cost 20 next   
end   
config health-check edit "ping" set server "11.11.11.11" set members 1 2 config bla edit 1 set latency-threshold 200 set jitter-threshold 50 next edit 2 next end next edit "1" next   
end   
config service edit 1 set dst "033" set priority-members 1 next edit 2 set dst "133" set priority-members 2 next edit 3 set mode sala 
```

```txt
set load-balance enable  
set dst "all"  
config sla  
edit "ping"  
set id 1  
next  
end  
set priority-members 1 2  
set tie-break fib-best-match  
next  
end  
end 
```

To trigger spoke-to-spoke communication, run an ICMP ping on PC A with IP address 22.1.1.22 behind spoke 1 that is destined for PC B with IP address 33.1.1.33 behind spoke 2. The spoke-to-spoke traffic will be used to demonstrate load balancing between shortcuts in the CLI output of this topic. 

# To verify the configuration:

1. Confirm the ADVPN shortcuts are within the SLA conditions: 

# diagnose system sdwan health-check   
Health Check(ping):   
Seq(1 vd2-1): state(alive), packet-loss $(0.000\%)$ latency(0.029), jitter(0.002), mos(4.404),   
bandwidth-up(1999), bandwidth-dw(0), bandwidth-bi(1999) sla_map $= 0x3$ Seq(1 vd2-1_0): state(alive), packet-loss $(0.000\%)$ latency(0.026), jitter(0.001), mos(4.404),   
bandwidth-up(2000), bandwidth-dw(0), bandwidth-bi(2000) sla_map $= 0x3$ Seq(2 vd2-2): state(alive), packet-loss $(0.000\%)$ latency(0.055), jitter(0.064), mos(4.404),   
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map $= 0x3$ Seq(2 vd2-2_0): state(alive), packet-loss $(0.000\%)$ latency(0.060), jitter(0.058), mos(4.404),   
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map $= 0x3$ 

2. Confirm the settings for SD-WAN rule 3: 

# diagnose system sdwan service 3   
Service(3): Address Mode(IPV4) flags $= 0\times 4200$ use-shortcut-sla use-shortcut Tie break: fib Gen(1), TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ , Protocol(0: 1->65535), Mode(load-balance hash-mode=round-robin) Member sub interface(4): 1: seq_num(1), interface(vd2-1): 1: vd2-1_0(125) 3: seq_num(2), interface(vd2-2): 1: vd2-2_0(127) Members(4): 1: Seq_num(1 vd2-1), alive, sla(0x1),gid(2), num of pass(1), selected 2: Seq_num(1 vd2-1_0), alive, sla(0x1),gid(2), num of pass(1), selected 3: Seq_num(2 vd2-2), alive, sla(0x1),gid(2), num of pass(1), selected 4: Seq_num(2 vd2-2_0), alive, sla(0x1),gid(2), num of pass(1), selected Dst address(1): 0.0.0.0-255.255.255.255 

3. Confirm firewall policing routing list: 

# diagnose firewall proute list 2131230723 

list route policy info $v \mathsf { f } = \mathsf { v } d 2$ ): 

```txt
id=2131230723(0x7f080003) vw1.service=3 vw1_mbr_seq=1 1 2 2 dscp_tag=0xfc 0xfc flags=0x90  
load-balance hash-mode=round-robin fib-best-match tos=0x00 tos_mask=0x00 protocol=0 sport=0-65535 iif=0(any) dport=1-65535 path(4) oif=116(vd2-1) num_pass=1 oif=125(vd2-1_0) num_pass=1 oif=117(vd2-2) num_pass=1 oif=127(vd2-2_0) num_pass=1  
destination(1): 0.0.0.0-255.255.255.255  
source wildcard(1): 0.0.0.0/0.0.0.0  
hit_count=117 last_used=2023-04-21 15:49:59 
```


4. Confirm the routing table:


get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B\* 0.0.0.0/0 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11), 01:26:14, [1/0] [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11), 01:26:14, [1/0]   
B 1.1.1.1/32 [200/0] via 11.1.1.1 [2] (recursive via 12.1.1.1, vd2-vlan12), 01:26:14, [1/0]   
B 11.11.11.11/32 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11), 01:26:14, [1/0] [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11), 0i:26:14, [1/0]   
B 33.1.1.0/24 [200/0] via 10.10.100.3 [2] (recursive is directly connected, vd2-1_0), 01:19:41, [1/0] [200/0] via 10.10.200.3 [2] (recursive is directly connected, vd2-2_0), 0i:19:41, [1/0]   
B 100.1.1.0/24 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11), 0i:26:14, [1/0] [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11), 0i:26:14, [1/0] 

5. Check the packet sniffer output for the default setting. 

This step demonstrates routing for the default setting of set tie-break zone. The following packet sniffer output of ICMP pings demonstrates how spoke-to-spoke traffic (ping from 22.1.1.22 to 33.1.1.13) is load balanced between all parent tunnels and shortcuts, and is not limited to shortcuts within SLA. 

```markdown
# diagnose sniffer packet any "host 33.1.1.13" 4
interfaces=[any]
filters=[host 33.1.1.13]
14.665232 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665234 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665240 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665262 vd2-1_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665274 vd3-1_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665284 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665285 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665289 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
14.665299 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
14.665300 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

```txt
14.665306 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
14.665314 vd3-1_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
14.665326 vd2-1_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
14.665331 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
14.665332 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
14.665337 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

```txt
24.190955 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.190957 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.190963 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.190982 vd2-2 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.190993 p2 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.191002 p2 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.191020 vd3-2 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.191031 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.191032 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.191036 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.191046 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.191047 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.191053 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.191063 vd3-2 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.191074 p2 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.191079 p2 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.191090 vd2-2 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.191094 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.191095 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.191100 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

```txt
51.064984 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
51.064985 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
51.064991 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
51.065011 vd2-2_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
51.065022 vd3-2_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
51.065031 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
51.065032 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
51.065036 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
51.065046 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
51.065047 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
51.065054 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
51.065063 vd3-2_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
51.065075 vd2-2_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
51.065082 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
51.065082 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
51.065087 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

```txt
67.257123 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
67.257125 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
67.257131 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
67.257150 vd2-1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
67.257162 p1 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
67.257170 p1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
67.257189 vd3-1 in 22.1.1.22 -> 33.1.1.13: icmp: echo request 
```

```txt
67.257199 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
67.257200 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
67.257205 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
67.257216 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
67.257217 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
67.257223 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
67.257234 vd3-1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
67.257245 p1 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
67.257250 p1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
67.257261 vd2-1 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
67.257266 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
67.257267 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
67.257272 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

```txt
^C  
84 packets received by filter  
0 packets dropped by kernel 
```

6. Check the sniffer packet output after changing the setting to set tie-break fib-best-match. 

The following packet sniffer output of ICMP pings demonstrates how load balancing of spoke-to-spoke is limited and only occurs between shortcuts vd2-1_0 and vd2-2_0, which are within SLA. 

```txt
# diagnose sniffer packet any "host 33.1.1.13" 4  
interfaces=[any]  
filters=[host 33.1.1.13]  
2.592392 vd2-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
2.592394 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
2.592400 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
2.592420 vd2-1_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
2.592432 vd3-1_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
2.592441 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
2.592442 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
2.592447 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
2.592484 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
2.592485 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
2.592491 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
2.592498 vd3-1_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
2.592510 vd2-1_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
2.592515 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
2.592516 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
2.592520 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

```txt
8.808792 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
8.808793 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
8.808799 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
8.808816 vd2-2_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
8.808827 vd3-2_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
8.808838 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
8.808838 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
8.808842 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
8.808852 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

```txt
8.808853 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
8.808858 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
8.808866 vd3-2_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
8.808877 vd2-2_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
8.808882 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
8.808883 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
8.808887 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

```txt
18.024377 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
18.024379 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
18.024385 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
18.024400 vd2-1_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
18.024411 vd3-1_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
18.024421 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
18.024422 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
18.024427 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
18.024436 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
18.024437 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
18.024443 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
18.024449 vd3-1_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
18.024459 vd2-1_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
18.024463 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
18.024464 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
18.024468 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

```txt
24.216469 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.216470 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.216477 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.216493 vd2-2_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.216506 vd3-2_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.216518 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.216519 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.216525 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
24.216535 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.216536 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.216542 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.216548 vd3-2_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.216559 vd2-2_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.216563 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.216564 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
24.216568 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply ^C  
70 packets received by filter  
0 packets dropped by kernel 
```

# 7. Check SD-WAN health.

When an ADVPN shortcut is out of SLA, traffic does not run on it. Shortcut vd2-1_0 is out of SLA. 

# diagnose system sdwan health-check   
Health Check(ping):   
Seq(1 vd2-1): state(alive), packet-loss $(6.000\%)$ latency(0.026), jitter(0.001), mos(4.401),   
bandwidth-up(1999), bandwidth-dw(0), bandwidth-bi(1999) sla_map $= 0x0$ Seq(1 vd2-1_0): state(alive), packet-loss(18.182%) latency(0.033), jitter(0.003), mos(4.395), 

```txt
bandwidth-up(2000), bandwidth-dw(0), bandwidth-bi(2000) sla_map=0x0  
Seq(2 vd2-2): state(alive), packet-loss(0.000%) latency(0.024), jitter(0.001), mos(4.404),  
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x3  
Seq(2 vd2-2_0): state(alive), packet-loss(0.000%) latency(0.033), jitter(0.005), mos(4.404),  
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x3 
```

8. Check the sniffer packet: 

No traffic runs on Shortcut vd2-1_0 because it is out of SLA. 

```txt
# diagnose sniffer packet any "host 33.1.1.13" 4
interfaces=[any]
filters=[host 33.1.1.13]
8.723075 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723077 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723084 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723103 vd2-2_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723115 vd3-2_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723148 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723149 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723154 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request
8.723166 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723166 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723171 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723179 vd3-2_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723190 vd2-2_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723195 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723195 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply
8.723199 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

```txt
17.202681 vd22-vlan22 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
17.202683 npu0_vlink1 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
17.202688 vd2-vlan22 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
17.202704 vd2-2_0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
17.202716 vd3-2_0 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
17.202727 vd3-vlan33 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
17.202728 npu0_vlink0 out 22.1.1.22 -> 33.1.1.13: icmp: echo request  
17.202733 vd33-vlan33 in 22.1.1.22 -> 33.1.1.13: icmp: echo request  
17.202742 vd33-vlan33 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
17.202743 npu0_vlink1 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
17.202749 vd3-vlan33 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
17.202755 vd3-2_0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
17.202767 vd2-2_0 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
17.202771 vd2-vlan22 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
17.202772 npu0_vlink0 out 33.1.1.13 -> 22.1.1.22: icmp: echo reply  
17.202777 vd22-vlan22 in 33.1.1.13 -> 22.1.1.22: icmp: echo reply 
```

# Use SD-WAN rules to steer multicast traffic

SD-WAN rules can steer IPv4 and IPv6 multicast traffic. When an SD-WAN member is out of SLA, multicast traffic can fail over to another SD-WAN member, and switch back when SLA recovers. 

The pim-use-sdwan option enables or disables the use of SD-WAN for PIM (Protocol Independent Multicast) when checking RP (Rendezvous Point) neighbors and sending packets. 

```ruby
config router multicast
    config pim-sm-global
    set pim-use-sdwan {enable | disable}
    end
end 
```


or


```ruby
config router multicast6
    config pim-sm-global
    set pim-use-sdwan {enable | disable}
    end
end 
```

When SD-WAN steers multicast traffic, ADVPN is not supported. Use the set shortcut option to disable shortcuts for the service: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/cbb562b2d5e7dd0376bfe501bb642b4afab8be855154cfdec7671fbe777893dc.jpg)


```txt
config system sdwan  
config service  
edit <id>  
set shortcut {enable | disable}  
next  
end  
end 
```

# Example 1

In this hub and spoke example for IPv4 multicast traffic, the PIM source is behind the hub FortiGate, and the RP is set to internal port (port2) of the hub firewall. Each spoke connects to the two WAN interfaces on the hub by using an overlay tunnel. The overlay tunnels are members of SD-WAN. 

Receivers behind the spoke FortiGates request a stream from the source to receive traffic on tunnel1 by default. When the overlay tunnel goes out of SLA, the multicast traffic fails over to tunnel2 and continues to flow. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/805d5e687f327d34ef1617619a869ff1104f870a37baf12af1e99ff12dad5a95.jpg)


Following is an overview of how to configure the topology: 

1. Configure the hub FortiGate in front of the PIM source. The RP is configured on internal port (port2) of the hub FortiGate. 

2. Configure the spoke FortiGates. 

3. Verify traffic failover. 

# To configure the hub:

1. On the hub, enable multicast routing, configure the multicast RP, and enable PIM sparse mode on each interface: 

```tcl
config router multicast  
set multicast-routing enable  
config pim-sm-global  
config rp-address  
edit 1  
set ip-address 172.16.205.1  
next  
end  
end  
config interface  
edit "tport1"  
set pim-mode sparse-mode  
next  
edit "tagg1"  
set pim-mode sparse-mode  
next  
edit "port2"  
set pim-mode sparse-mode 
```

```txt
next end end 
```

# To configure each spoke:

1. Enable SD-WAN with the following settings: 

l Configure the overlay tunnels as member of the SD-WAN zone. 

l Configure a performance SLA health-check using ping. 

l Configure a service rule for the PIM protocol with the following settings: 

l Use the lowest cost (SLA) strategy. 

l Monitor with the ping health-check. 

l Disable ADVPN shortcut. 

```tcl
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "tunnel1"  
next  
edit 2  
set interface "tunnel2"  
next  
end  
config health-check  
edit "ping"  
set server "172.16.205.1"  
set update-static-route disable  
set members 0  
config rsa  
edit 1  
next  
end  
next  
end  
config service  
edit 1  
set mode rsa  
set protocol 103  
set dst "all"  
config rsa  
edit "ping"  
set id 1  
next  
end  
set priority-members 1 2 
```

```batch
set use-shortcut-sla disable set shortcut disable next edit 2 set mode sla set dst "all" config sla edit "ping" set id 1 next end set priority-members 1 2 next end 
```

2. Enable multicast routing and configure the multicast RP. Enable PIM sparse-mode on each interface: 

```txt
config router multicast  
set multicast-routing enable  
config pim-sm-global  
set spt-threshold disable  
set pim-use-sdwan enable  
config rp-address  
edit 1  
set ip-address 172.16.205.1  
next  
end  
end  
config interface  
edit "tunnel1"  
set pim-mode sparse-mode  
next  
edit "tunnel2"  
set pim-mode sparse-mode  
next  
edit "port4"  
set pim-mode sparse-mode  
next  
end 
```

# To verify traffic failover:

With this configuration, multicast traffic starts on tunnel1. When tunnel1 becomes out of SLA, traffic switches to tunnel2. When tunnel1 is in SLA again, the traffic switches back to tunnel1. 

The following health-check capture on the spokes shows tunnel1 in SLA with packet-loss $( 1 . 0 0 0 \% )$ : 

```txt
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel1): state(alive), packet-loss(0.000%) latency(0.056), jitter(0.002), mos(4.404), 
```

```txt
bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x1  
Seq(2 tunnel2): state(alive), packet-loss(0.000%) latency(0.100), jitter(0.002), mos(4.404),  
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1 
```

# diagnose sys sdwan health-check   
Health Check(ping):   
Seq(1 tunnel1): state(alive), packet-loss(1.000%) latency(0.056), jitter(0.002), mos(4.404),   
bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map $\coloneqq$ 0x1   
Seq(2 tunnel2): state(alive), packet-loss(0.000%) latency(0.100), jitter(0.002), mos(4.404),   
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map $\coloneqq$ 0x1 

The following example shows tunnel1 out of SLA with packet-loss $( 3 . 0 0 0 \% )$ ): 

```txt
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel1): state(alive), packet-loss(3.000%) latency(0.057), jitter(0.003), mos(4.403), bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x0
Seq(2 tunnel2): state(alive), packet-loss(0.000%) latency(0.101), jitter(0.002), mos(4.404), bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1 
```

The following example shows tunnel1 back in SLA again: 

```txt
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel1): state(alive), packet-loss(1.000%) latency(0.061), jitter(0.004), mos(4.404), bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x0
Seq(2 tunnel2): state(alive), packet-loss(0.000%) latency(0.102), jitter(0.002), mos(4.404), bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1 
```

```txt
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel1): state(alive), packet-loss(0.000%) latency(0.061), jitter(0.004), mos(4.404), bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x0
Seq(2 tunnel2): state(alive), packet-loss(0.000%) latency(0.102), jitter(0.002), mos(4.404), bandwidth-up(θ), bandwidth-dw(θ), bandwidth-bi(θ) sla_map=0x1 
```

The following example how traffic switches to tunnel2 while tunnel1 health-check is out of SLA. Source (172.16.205.11) sends traffic to the multicast group. Later the traffic switches back to tunnel1 once SLA returns to normal: 

```txt
195.060797 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
195.060805 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
196.060744 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
196.060752 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
197.060728 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
197.060740 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
198.060720 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
198.060736 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
199.060647 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
199.060655 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
200.060598 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
200.060604 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request 
```

... ... 

```txt
264.060974 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
265.060950 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
265.060958 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
266.060867 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
266.060877 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
267.060828 tunnel2 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
267.060835 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
268.060836 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
268.060854 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
269.060757 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
269.060767 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request  
270.060645 tunnel1 in 172.16.205.11 -> 225.1.1.1: icmp: echo request  
270.060653 port4 out 172.16.205.11 -> 225.1.1.1: icmp: echo request 
```

# Example 2

In this hub and spoke example for IPv4 multicast traffic, the PIM source is behind spoke 1, and the RP is configured on the hub FortiGate. BGP is used for routing. The hub uses embedded SLA in ICMP probes to determine the health of each tunnel, allowing it to prioritize healthy IKE routes. 

The receiver is on another spoke. Upon requesting a stream, source passes the traffic to the RP on the hub FortiGate, and routes the traffic to the receiver over tunnel1. If a tunnel falls out of SLA, the multicast traffic fails over to the other tunnel. 

In this configuration, SD-WAN steers multicast traffic by using embedded SLA information in ICMP probes. See also Embedded SD-WAN SLA information in ICMP probes. With this feature, the hub FortiGate can use the SLA information of the spoke's health-check to control BGP and IKE routes over tunnels. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/553291c23df5f40b5a4bd284b7a4cf04ccb0ed3ad0b7b982503ab035cdd8cee1.jpg)


Following is an overview of how to configure the topology: 

1. Configure the hub FortiGate. The RP is configured on the hub FortiGate. 

2. Configure the spoke FortiGate in front of the traffic receiver. 

3. Configure the spoke FortiGate in front of the PIM source. 

# To configure the hub:

1. Configure loopbacks hub-lo1 172.31.0.1 for BGP and hub-lo100 172.31.100.100 for health-check: 

```txt
config system interface  
edit "hub-lo1"  
set vdom "hub"  
set ip 172.31.0.1 255.255.255.255  
set allowaccess ping  
set type loopback  
set snmp-index 82  
next  
edit "hub-lo100"  
set vdom "hub"  
set ip 172.31.100.100 255.255.255.255  
set allowaccess ping  
set type loopback  
set snmp-index 81  
next  
end 
```

2. Enable multicast routing with the following settings: 

l Configure internal interface p25-v90 as RP. 

l Enable interfaces for PIM sparse-mode. 

```txt
config router multicast  
set multicast-routing enable  
config pim-sm-global  
config rp-address  
edit 1  
set ip-address 192.90.1.11  
next  
end  
end  
config interface  
edit "p11"  
set pim-mode sparse-mode  
next  
edit "p101"  
set pim-mode sparse-mode  
next  
edit "p25-v90"  
set pim-mode sparse-mode  
next  
end  
end 
```

3. Enable SD-WAN with the following settings: 

l Add interfaces p11 and p101 as members. 

l Configure embedded SLA health-checks to detect ICMP probes from each overlay tunnel. Prioritize based on the health of each tunnel. 

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "p11"  
next  
edit 2  
set interface "p101"  
next  
end  
config health-check  
edit "1"  
set detect-mode remote  
set remote-probe-timeout 60000  
set recoverytime 1  
set sla-id-redistribute 1  
set members 1  
configsla  
edit 1  
set link-cost-factor latency  
set latency-threshold 100  
set priority-in-sla 10  
set priority-out-sla 20  
next  
end  
next  
edit "2"  
set detect-mode remote  
set remote-probe-timeout 60000  
set recoverytime 1  
set sla-id-redistribute 1  
set members 2  
configsla  
edit 1  
set link-cost-factor latency  
set latency-threshold 100  
set priority-in-sla 15  
set priority-out-sla 25  
next  
end  
next  
end 
```

4. Configure BGP to peer with neighbors. Neighbor group is configured for tunnel interface IP addresses: 

```txt
config router bgp  
set as 65505  
set router-id 172.31.0.1  
set ibgp-multipath enable  
set additional-path enable  
set recursive-inherit-priority enable  
config neighbor-group  
edit "gr1"  
    set remote-as 65505  
    set update-source "hub-lo1"  
    set additional-path both  
    set route-reflector-client enable  
next  
end  
config neighbor-range  
edit 1  
    set prefix 10.10.0.0 255.255.0.0  
    set neighbor-group "gr1"  
next  
edit 66  
    set prefix 172.31.0.66 255.255.255.255  
    set neighbor-group "gr1"  
next  
end  
config network  
    ....  
    edit 90  
    set prefix 192.90.0.0 255.255.0.0  
    next  
end 
```

# To configure the spoke (in front of the receiver):

1. Enable multicast routing to use SD-WAN. Configure the RP address. Enable interfaces for PIM sparsemode. 

```tcl
config router multicast  
set multicast-routing enable  
config pim-sm-global  
set spi-threshold disable  
set pim-use-sdwan enable  
config rp-address  
edit 1  
set ip-address 192.90.1.11  
next  
end  
end  
config interface  
edit "p195"  
set pim-mode sparse-mode  
next 
```

```txt
edit "p196" set pim-mode sparse-mode next edit "internal4" set pim-mode sparse-mode set static-group "225-1-1-122" next end end 
```

2. Configure SD-WAN with the following settings: 

l Add overlay tunnel interfaces as members. 

l Configure a performance SLA health-check to send ping probes to the hub. 

l Configure a service rule for the PIM protocol. Use the lowest cost (SLA) strategy, and monitor with the ping health-check. 

l Disable ADVPN shortcuts. 

```shell
config system sdwan   
set status enable   
config zone edit "virtual-wan-link" next   
end   
config members edit 6 set interface "p196" next edit 5 set interface "p195" next   
end   
config health-check edit "ping" set server "172.31.100.100" set update-static-route disable set members 0 config sla edit 1 set link-cost-factor latency set latency-threshold 100 next end   
next   
end   
config service edit 1 set mode sla set protocol 103 set dst "all" config sla edit "ping" 
```

```batch
set id 1 next end set priority-members 56 set use-shortcut-sla disable set shortcut disable next edit 2 set mode sla set dst "all" config sla edit "ping" set id 1 next end set priority-members 56 next end 
```

3. Configure BGP and set neighbors to the overlay gateway IP address on the hub: 

```tcl
config router bgp  
set as 65505  
set router-id 122.1.1.122  
set ibgp-multipath enable  
set additional-path enable  
config neighbor  
edit "10.10.100.254"  
set soft-reconfiguration enable  
set remote-as 65505  
set connect-timer 10  
set additional-path both  
next  
edit "10.10.101.254"  
set soft-reconfiguration enable  
set remote-as 65505  
set connect-timer 10  
set additional-path both  
next  
end  
config network  
edit 3  
set prefix 192.84.0.0 255.255.0.0  
next  
end 
```

4. Configure the default gateway to use the SD-WAN zone. Other routes are for the underlay to route traffic to the hub's WAN interfaces: 

```txt
config router static  
edit 10  
set distance 1  
set sdwan-zone "virtual-wan-link"  
next  
...  
next  
end 
```

# To configure the spoke (in front of the source):

1. Enable multicast routing to use SD-WAN. Configure the RP address. Enable interfaces for PIM sparsemode: 

```txt
config router multicast  
set multicast-routing enable  
config pim-sm-global  
set pim-use-sdwan enable  
config rp-address  
edit 1  
set ip-address 192.90.1.11  
next  
end  
end  
config interface  
edit "p198"  
set pim-mode sparse-mode  
next  
edit "p200"  
set pim-mode sparse-mode  
next  
edit "npu0_vlink0"  
set pim-mode sparse-mode  
next  
end 
```

2. Configure loopback interface lo66 for BGP and sourcing SD-WAN traffic: 

```txt
config system interface  
edit "1066"  
set vdom "root"  
set ip 172.31.0.66 255.255.255.255  
set allowaccess ping  
set type loopback  
set snmp-index 21  
next  
end 
```

3. Configure SD-WAN: 

l Add overlay tunnel interfaces as members. 

l Configure a performance SLA health-check to send ping probes to the hub. 

l Configure a service rule for the PIM protocol. Use the lowest cost (SLA) strategy, and monitor with the ping health-check. 

l Disable the use of an ADVPN shortcut. 

In the following example, 11.11.11.11 is the underlay address for one of the WAN links on the hub, and 172.31.100.100 is the loopback address on the server. 

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
edit "overlay"  
next  
end  
config members  
edit 1  
set interface "p198"  
set zone "overlay"  
set source 172.31.0.66  
next  
edit 2  
set interface "p200"  
set zone "overlay"  
set source 172.31.0.66  
next  
end  
config health-check  
edit "ping"  
set server "11.11.11.11"  
set members 0  
config ssl  
edit 1  
set link-cost-factor latency  
set latency-threshold 100  
next  
end  
next  
edit "HUB"  
set server "172.31.100.100"  
set embed-measured-health enable  
set members 0  
config ssl  
edit 1  
set link-cost-factor latency  
set latency-threshold 100  
next  
end  
next  
end  
config service  
edit 1  
set mode ssl 
```

```batch
set protocol 103 set dst "all" config sla edit "ping" set id 1 next end set priority-members 1 2 set use-shortcut-sla disable set shortcut disable next edit 2 set mode sla set dst "all" config sla edit "ping" set id 1 next end set priority-members 1 2 next end 
```

4. Configure BGP: 

```txt
config router bgp  
set as 65505  
set router-id 123.1.1.123  
set ibgp-multipath enable  
set additional-path enable  
config neighbor  
edit "172.31.0.1"  
set next-hop-self enable  
set soft-reconfiguration enable  
set remote-as 65505  
set update-source "lo66"  
next  
end  
config network  
edit 3  
set prefix 192.87.0.0 255.255.0.0  
next  
end 
```

5. Configure the default gateway to use the SD-WAN zone. Other routes are for the underlay to route to the hub's WAN interfaces: 

```txt
config router static edit 10 set distance 1 
```

```txt
set sdwan-zone "virtual-wan-link" "overlay" next ... next end 
```

# Example 3

In the following example for using SD-WAN rules to steer IPv6 multicast traffic, three PIM-SM enabled tunnels are configured between Spoke-1 and the Hub. The multicast source is located at Hub, and the multicast receiver is attached to Spoke-1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/36f14d965a5bb55ddc7887f815a5d24352b907f501fd6f39168b465103ca3476.jpg)


This example focuses on configuration related allowing SD-WAN rules to steer IPv6 multicast traffic. Following is an overview of the configuration steps: 

1. On the hub FortiGate, configure multicast routing for the source and the multicast RP. 

2. On the spoke FortiGate, configuring multicast routing and enable SD-WAN for steering. 

3. Verify traffic failover for the following scenarios: 

l When the cost of an SD-WAN member changes 

l When a link is in SLA 

l When a link is out of SLA 

# To configure the Hub:

1. On Hub, configure multicast routing for the source and the multicast RP: 

In this example, port5 is used for the multicast source, and 20000:172:16:205::1 is the IPv6 address for the RP. 

```txt
config router multicast6   
set multicast-routing enable   
config interface edit "hub-phase1" next edit "hub2-phase1" next edit "port5" next edit "hub3-phase1" next end   
config pim-sm-global config rp-address edit 1 set ip6-address 2000:172:16:205::1 
```

```txt
next end end end end 
```

2. Configure the firewall policy: 

```txt
config firewallmulticast-policy6 edit1 set srcintf"port5" set dstintf"any" set srcaddr"all" set dstaddr"all" next   
end 
```

3. Verify that all PIM-SM neighbors are established: 

```txt
get router info6 multicast pim sparse-mode neighbor  
Neighbor Interface Uptime/Expires Ver DR  
Address Prio/Mode  
fe80::1 hub-phase1 06:49:35/00:01:39 v2 1 /  
fe80::2 hub2-phase1 06:49:34/00:01:42 v2 1 /  
fe80::1 hub3-phase1 02:41:17/00:01:31 v2 1 / 
```

# To configure Spoke-1:

1. On Spoke-1, configure multicast routing and enable SD-WAN for steering: 

In this example, port5 is used for the multicast receiver, the use of SD-WAN for steering is enabled, and 20000:172:16:205::1 is the IPv6 address for the RP. 

```shell
config router multicast6  
set multicast-routing enable  
config interface  
edit "spoke11-p1"  
next  
edit "spoke12-p1"  
next  
edit "port2"  
next  
edit "spoke13-p1"  
next  
end  
config pim-sm-global  
set pim-use-sdwan enable  
config rp-address  
edit 1  
set ip6-address 2000:172:16:205::1  
next  
end  
end 
```

2. Configure the firewall policy: 

```txt
config firewallmulticast-policy6 edit1 set srcintf"any" set dstintf"any" set srcaddr"all" set dstaddr"all" next   
end 
```

3. Configure SD-WAN: 

In this example, the protocol is set to 103 to match PIM-SM join/register messages. 

```tcl
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "spoke11-p1"  
next  
edit 2  
set interface "spoke12-p1"  
next  
edit 3  
set interface "spoke13-p1"  
next  
end  
config health-check  
edit "1"  
set addr-mode ipv6  
set server "2000::9:0:0:1"  
set update-static-route disable  
set members 1  
config sla  
edit 1  
next  
end  
next  
edit "2"  
set addr-mode ipv6  
set server "2000::9:0:0:2"  
set update-static-route disable  
set members 2  
config sla  
edit 1  
next  
end  
next 
```

```txt
edit "3" set addr-mode ipv6 set server "2000::9:0:0:3" set update-static-route disable set members 3 config sla edit 1 next end next end config service edit 1 set name "1" set addr-mode ipv6 set mode sla set protocol 103 config sla edit "1" set id 1 next edit "2" set id 1 next edit "3" set id 1 next end set priority-members 1 2 3 set sla-compare-method number set dst6 "all" next end end 
```

4. Verify that all PIM-SM neighbors are established: 

```txt
get router info6 multicast pim sparse-mode neighbor  
Neighbor Interface Uptime/Expires Ver DR  
Address Prio/Mode  
fe80:10:10:15::253 spoke11-p1 06:49:50/00:01:16 v2 1 / DR  
fe80:10:10:16::253 spoke12-p1 06:49:50/00:01:26 v2 1 / DR  
fe80:10:10:17::253 spoke13-p1 02:41:32/00:01:43 v2 1 / DR 
```

# To verify traffic failover:

1. On Spoke-1, diagnose the SD-WAN service. The preferred route is spoke11-p1 to hub-phase1: 

```txt
# diagnose sys sdwan service6
Service(1): Address Mode(IPV6) flags=0x4200 use-shortcut-sla use-shortcut
Tie break:cfg 
```

```txt
Shortcut priority: 2  
Gen(1), TOS(0x0/0x0), Protocol(103): src(1->65535):dst(1->65535), Mode(sla), sha-compare-number  
Members(3):  
1: Seq_num(1 spoke11-p1 virtual-wan-link), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), selected >>>>>> spoke11-p1 which is connected to hub-phase1 is preferred  
2: Seq_num(2 spoke12-p1 virtual-wan-link), alive, sla(0x2), gid(0),cfg_order(1), local cost(0), selected  
3: Seq_num(3 spoke13-p1 virtual-wan-link), alive, sla(0x4), gid(0),cfg_order(2), local cost(0), selected  
Dst6 address(1): ::/0 
```

2. When the receiver initiates IGMP to join group ff15::10, view mroute on Spoke-1 and Hub: 

l On Spoke-1: 

The RPF idx is connected to hub-phase1, indicating that PIM-SM join message follows SD-WAN service and is sent to spoke11-p1, and port2 is connected to the receiver. 

```txt
FGT_B(root)# get router info6 multicast pim sparse-mode mroute ff15::10  
IP Multicast Routing Table  
......  
(*, ff15::10)  
RP: 2000:172:16:205::1  
RPF nbr: fe80:10:10:15::253  
RPF idx: spoke11-p1  
Upstream State: JOINED  
Local: port2  
Joined:  
Asserted:  
FCR:  
Source: 2000:172:16:205::100  
Outgoing: port2  
KAT timer running, 196 seconds remaining  
Packet count 168  
... 
```

l On the Hub: 

We see that hub-phase1 is connected to spoke11-p1 on Spoke-1. 

```txt
FGT_A(root) (Interim)# get router info6 multicast pim sparse-mode mroute ff15::10  
IP Multicast Routing Table  
...  
(*, ff15::10)  
RP: 2000:172:16:205::1  
RPF nbr: ::  
RPF idx: None 
```

```yaml
Upstream State: JOINED Local: Joined: hub-phase1 Asserted: FCR: 
```

3. The server starts to send multicast traffic to group ff15::10, and Hub forwards the traffic to Spoke-1 through hub-phase1. 

```txt
FGT_A(root) (Interim)# diagnose sniffer packet any 'host ff15::10' 4 interfaces=[any] filters=[host ff15::10] 0.637174 port5 in 2000:172:16:205::100.38823 -> ff15::10.12345: udp 46 [flowlabel 0x8ea58] 0.637228 hub-phase1 out 2000:172:16:205::100.38823 -> ff15::10.12345: udp 46 [flowlabel 0x8ea58] 
```

4. When the cost of member spoke11-p1 and spoke12-p1 is increased, SD-WAN prefers spoke13-p1. The PIM-SM join message from Spoke-1 to RP is sent to member spoke13-p1, and multicast traffic fails over to hub3-phase1 on the Hub accordingly. 

l On Spoke-1: 

In this example, spoke13-p1, which is connected to hub-phase3, is preferred. 

FGT_B(root) (Interim)# diagnose sys sdwan service6   
Service(1): Address Mode(IPV6) flags $= 0x4200$ use-shortcut-sla use-shortcut Tie break:cfg Shortcut priority:2 Gen(1), TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ , Protocol(103): src(1->65535):dst(1->65535), Mode(sla), sla compare-number Members(3): 1:Seq_num(3 spoke13-p1 virtual-wan-link), alive,sla $(0\times 4)$ ,gid(0),cfg_order(2), local cost(0), selected 2:Seq_num(1 spoke11-p1 virtual-wan-link), alive,sla $(0\times 1)$ ,gid(0),cfg_order(0), local cost(20), selected 3:Seq_num(2 spoke12-p1 virtual-wan-link), alive,sla $(0\times 2)$ ,gid(0),cfg_order(1), local cost(20), selected Dst6 address(1): ::/0 

l On the Hub: 

Once the cost of spoke11-p1 is increased, multicast traffic fails over to hub2-phase1. Once the cost of spoke12-p1 is increased, multicast traffic fails over to hub3-phase1. 

```python
FGT_A(root) (Interim)# diagnose sniffer packet any 'host ff15::10' 4 interfaces=[any] filters=[host ff15::10] 385.497887 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel 
```

```txt
0xa5e3d]   
385.497927 hub-phase1 out 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
0xa5e3d]   
386.497967 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
0xa5e3d]   
386.498258 hub2-phase1 out 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
0xa5e3d]   
387.498044 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
0xa5e3d]   
...   
400.499075 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
0xa5e3d]   
400.499120 hub2-phase1 out 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
0xa5e3d]   
401.499180 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
0xa5e3d]   
401.499515 hub3-phase1 out 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
0xa5e3d]   
402.499254 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
0xa5e3d]   
402.499319 hub3-phase1 out 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
0xa5e3d]   
403.499330 port5 in 2000:172:16:205::100.41944 -> ff15::10.12345: udp 46 [flowlabel   
Oxa5e3d]   
... 
```

5. When spoke13-p1 becomes out of SLA, SD-WAN selects spoke11-p1 as the preferred member. This change redirects the PIM-SM join message from Spoke-1 to RP towards spoke11-p1, causing the multicast traffic to failover to hub-phase1 on the Hub. 

6. Conversely, when spoke13-p1 is in SLA again, it is prioritized by SD-WAN. This adjustment redirects the PIM-SM join message from Spoke-1 to RP towards spoke13-p1, triggering a failover of the multicast traffic to hub3-phase1 on the Hub. 

# Use SD-WAN rules for WAN link selection with load balancing

This example covers a use case where a user has multiple WAN links and wants to optimize the WAN link selection and performance while limiting the use of more expensive and bandwidth intensive interfaces, such as 5G or LTE. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/9685bc8c2d25357a4dbc500fa5e479bf3912d72d709fa29943debabe3056cff8.jpg)


In this scenario, the user has three WAN links. The goal is to balance the load between wan1 and wan2; however, wan3, which is quite costly to operate, should only be used if both wan1 and wan2 are unavailable. 

# This configuration involves the following steps:

1. Configuring the SD-WAN members 

2. Configuring the manual SD-WAN rule 

3. Configuring a static route 

4. Configuring a firewall policy for SD-WAN 

5. Verifying the configuration 

# Configuring the SD-WAN members

SD-WAN must be enabled first, and member interfaces must be selected and added to a zone. See Underlay on page 959 for more information. 

# To configure the SD-WAN members in the GUI:

1. Configure the wan1, wan2, and wan3 interfaces (see Interface settings on page 202 for more details). 

a. Set the wan1 interface IP/Netmask to 172.16.200.1 255.255.255.0. 

b. Set the wan2 interface IP/Netmask to 10.1.100.1 255.255.255.0. 

c. Set the wan3 interface IP/Netmask to 13.13.13.1 255.255.255.0. 

2. Go to Network $>$ SD-WAN, select the SD-WAN Zones tab, and click Create New $>$ SD-WAN Member. 

3. Configure the wan1 SD-WAN member: 

a. Set the Interface to wan1. 

b. Leave the SD-WAN Zone as virtual-wan-link. 

c. Set the Gateway to 172.16.200.254. 

d. Set the Status to Enable 

e. Click OK. 

4. Repeat step 3 for wan2 and wan3. 

a. For wan2, set the Gateway to the ISP’s gateway, 10.1.100.254. 

b. For wan3, set the Gateway to the ISP’s gateway, 13.13.13.254. 


To configure the SD-WAN members in the CLI:


```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "wan1"  
set gateway 172.16.200.254  
next  
edit 2  
set interface "wan2"  
set gateway 10.1.100.254  
next  
edit 3  
set interface "wan3"  
set gateway 13.13.13.254  
next  
end  
end 
```

# Configuring the manual SD-WAN rule

SD-WAN rules define specific routing options to route traffic to an SD-WAN member. See SD-WAN rules on page 1022 and Manual strategy on page 1037 for more information. 

# To configure a manual SD-WAN rule in the GUI:

1. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

2. Configure the following settings: 

```txt
Name test  
Source > Address all  
Destination > Address all  
Interface selection strategy Manual  
Interface preference wan1, wan2  
Load balancing Enable this setting. 
```

3. Configure the other settings as needed. 

4. Click OK. 

# To configure a manual SD-WAN rule in the CLI:

```txt
config system sdwan  
config service  
edit 1  
set name "test"  
set load-balance enable  
set dst "all"  
set src "all"  
set priority-members 1 2  
next  
end  
end 
```

# Configuring a static route

A default route for SD-WAN must be configured. See Routing on page 960 for more information. 

# To configure a static route for SD-WAN in the GUI:

1. Go to Network $>$ Static Routes and click Create New. The New Static Route page opens. 

2. Set the Destination to Subnet, and leave the IP address and subnet mask as 0.0.0.0/0.0.0.0. 

3. Set the Interface to the SD-WAN zone, virtual-wan-link. 

4. Set the Status to Enabled. 

5. Click OK. 

# To configure a static route for SD-WAN in the CLI:

```txt
config router static  
edit 1  
set distance 1  
set sdwan-zone "virtual-wan-link"  
next  
end 
```

# Configuring a firewall policy for SD-WAN

A firewall policy must be configured that allows traffic from the organization's internal network to the SD-WAN zone. See Security on page 961 for more information. 

# To configure the firewall policy for SD-WAN in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the following settings: 

Name 

sd-wan 

<table><tr><td>Incoming interface</td><td>port1</td></tr><tr><td>Outgoing interface</td><td>virtual-wan-link</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Enable and select NAT.</td></tr><tr><td>IP Pool Configuration</td><td>Use Outgoing Interface Address</td></tr><tr><td>Enable this policy</td><td>Enable this setting.</td></tr></table>

3. Configure the other settings as needed. 

4. Click OK. 

# To configure the firewall policy for SD-WAN in the CLI:

```txt
config firewall policy  
edit 1  
set name "sd-wan"  
set srcintf "port1"  
set dstintf "virtual-wan-link"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
end 
```

# Verifying the configuration

# To verify the SD-WAN member status:

```yaml
# diagnose sys sdwan member
Member(1): interface: wan1, flags=0x0, gateway: 172.16.200.254, priority: 1 1024, weight: 0
Member(2): interface: wan2, flags=0x0, gateway: 10.1.100.254, priority: 1 1024, weight: 0
Member(3): interface: wan3, flags=0x0, gateway: 13.13.13.254, priority: 1 1024, weight: 0 
```

# To verify the configuration when both wan1 and wan2 are up:

1. Verify the SD-WAN service rules status: 

```txt
# diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut  
Tie break:cfg  
Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(manual hash-mode=round-robin)  
Members(2):  
1: Seq_num(2 wan2 virtual-wan-link), alive, gid(1), selected  
2: Seq_num(1 wan1 virtual-wan-link), alive, gid(1), selected  
Src address(1):  
0.0.0.0-255.255.255.255  
Dst address(1):  
0.0.0.0-255.255.255.255 
```

This output indicates that both wan1 and wan2 are operational. 

2. Verify the policy route list: 

# diagnose firewallproute list   
list route policy info(vf=root):   
id=2130706433(0x7f000001) vwl_service $\equiv$ 1(test) vw1_mbr_seq $= 1$ 2 dscp_tag $\equiv$ 0xfc 0xfc flags $\equiv$ 0x10   
load-balance hash-mode $\equiv$ round-robin tos $\equiv$ 0x00 tos_mask $\equiv$ 0x00 protocol $\equiv$ 0 port $\equiv$ src(0->0):dst(0->0)   
iif $\equiv$ 0(any)   
path(2): oif $\equiv$ 3(wan1) num_pass $\equiv$ 0,oif $\equiv$ 6(wan2) num_pass $\equiv$ 0   
source(1): 0.0.0.0-255.255.255.255   
destination(1): 0.0.0.0-255.255.255.255   
hit_count=154 last_used=2023-11-09 06:16: 

This output indicates that both wan1 and wan2 are used to steer traffic. 

# To verify the configuration when wan2 is down and wan1 is up:

1. Verify the SD-WAN service rules status: 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x24200$ use-shortcut-sla use-shortcut Tie break:cfg Gen(1),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(manual hashmode=round-robin) Members(2): 1:Seq_num(1 wan1 virtual-wan-link), alive, gid(1), selected 2:Seq_num(2 wan2 virtual-wan-link), dead, gid(1) Src address(1): 0.0.0.0-255.255.255.255 Dst address(1): 0.0.0.0-255.255.255.255 

This output indicates that wan1 is operational, and wan2 is not. 

2. Verify the policy route list: 

# diagnose firewall proute list   
list route policy info(vf=root):   
id=2130706433(0x7f000001) vwl_service $\coloneqq$ 1(test) vw1_mbr_seq $=$ 1 dscp_tag $\coloneqq$ 0xfc 0xfc flags $= 0\times 10$ load-balance hash-mode $\equiv$ round-robin tos $= 0\times 00$ tos_mask $= 0\times 00$ protocol $= 0$ port $\equiv$ src(0->0):dst(0->0)   
iif $\equiv 0$ (any)   
path(1): oif $= 3$ (wan1) num_pass $= 0$ source(1): 0.0.0.0-255.255.255.255   
destination(1): 0.0.0.0-255.255.255.255   
hit_count=482 last_used=2023-11-09 06:27:08 

This output indicates that wan1 is used to steer traffic. 

# To verify the configuration when wan1 is down and wan2 is up:

1. Verify the SD-WAN service rules status: 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x24200$ use-shortcut-sla use-shortcut Tie break:cfg Gen(1),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(manual hashmode=round-robin) Members(2): 1:Seq_num(2 wan2 virtual-wan-link), alive, gid(1), selected 2:Seq_num(1 wan1 virtual-wan-link), dead, gid(1) Src address(1): 0.0.0.0-255.255.255.255 Dst address(1): 0.0.0.0-255.255.255.255 

This output indicates that wan2 is operational, and wan1 is not. 

2. Verify the policy route list: 

# diagnose firewall proute list   
list route policy info(vf=root):   
id=2130706433(0x7f000001) vwl_service $\coloneqq$ 1(test) vw1_mbr_seq $=$ 2 dscp_tag $\coloneqq$ 0xfc 0xfc flags $= 0\times 10$ load-balance has   
h-mode=round-robin tos $\coloneqq$ 0x00 tos_mask $\coloneqq$ 0x00 protocol $\coloneqq$ 0 port $\coloneqq$ src(0->0):dst(0->0) iif $\coloneqq$ 0(any)   
path(1): oif $\coloneqq$ 6(wan2) num_pass $\coloneqq$ 0   
source(1): 0.0.0.0-255.255.255.255   
destination(1): 0.0.0.0-255.255.255.255   
hit_count=903 last_used=2023-11-09 06:41:55 

This output indicates that wan2 is used to steer traffic. 

# To verify the configuration when both wan1 and wan2 down, and traffic is steered using wan3:

```txt
diagnose sniffer packet wan3   
Using Original Sniffing Mode   
interfaces=[wan3]   
filters=[none]   
3.144417 13.13.13.1.52665 -> 204.79.197.239.443: 1610731732 ack 236747780   
3.155250 204.79.197.239.443 -> 13.13.13.1.52665: ack 1610731733   
5.047264 13.13.13.1.52613 -> 20.185.212.106.443: 1421254032 ack 3784884456   
5.126008 20.185.212.106.443 -> 13.13.13.1.52613: ack 1421254033 
```

This output indicates that wan3 is used to steer traffic. 

# To verify the configuration when either wan1 or wan2 is restored, and traffic ceases to be steered through wan3:

1. Verify the SD-WAN service rules status: 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x24200$ use-shortcut-sla use-shortcut Tie break:cfg Gen(1),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(manual hashmode=round-robin) Members(2): 1:Seq_num(1 wan1 virtual-wan-link), alive, gid(1), selected 2:Seq_num(2 wan2 virtual-wan-link), dead, gid(1) Src address(1): 0.0.0.0-255.255.255.255 Dst address(1): 0.0.0.0-255.255.255.255 

This output indicates that wan1 is operational. 

2. Verify the policy route list: 

diagnose firewallproute list   
list route policy info(vf=root):   
id=2130706433(0x7f000001)vwl_service $\coloneqq$ 1(test)vwl_mbr_seq $=$ 1 dscp_tag $\coloneqq$ 0xfc 0xfc flags $\coloneqq$ 0x10 load-balance has   
h-mode=round-robintos $\coloneqq$ 0x00tos_mask $\coloneqq$ 0x00protocol $\coloneqq$ 0port $\coloneqq$ src(0->0):dst(0->0）iif $\coloneqq$ 0(any)   
path(1):oif $\coloneqq$ 3(wan1）num_pass $\coloneqq$ 0   
source(1):0.0.0.0-255.255.255.255   
destination(1):0.0.0.0-255.255.255.255   
hit_count=986last_used=2023-11-09 06:45:13 

This output indicates that wan1 is used to steer traffic. 

# SD-WAN Underlay Bandwidth and Quality Monitoring service

The SD-WAN Underlay Bandwidth and Quality Monitoring Service bundles a set of tools and services designed to enhance the experience of deploying SD-WAN on the FortiGate. The tools can be sorted into two categories: 

# Application performance and configuration

<table><tr><td>Service</td><td>Overview</td><td>License</td></tr><tr><td>Application performance monitoring</td><td>Provides passive monitoring of common TCP metrics for each application and calculates application-level network performance metrics over multiple traffic sessions.</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr><tr><td>SD-WAN Setup wizard</td><td>Step through the configurations needed to provision a basic SD-WAN setup, including interface, networking, performance SLA, and SD-WAN rule settings</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr><tr><td>FortiGuard SLA database for SD-WAN performance SLA</td><td>Includes popular SaaS and Internet destinations, as well as recommended settings that you can select as probe servers for SD-WAN Performance SLA configurations</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr></table>

# Speed tests

Speed tests can be conducted either on-demand or according to a predetermined schedule, measuring upload and download speeds of up to 1 Gbps. The results of the tests can be used as reference for various applications, including the following: 

l Configuring the estimated bandwidth of an interface, which can be employed in conjunction with various WAN intelligence strategies. See Using speed test results with SD-WAN for more information. 

l Configuring the inbandwidth and outbandwidth of an interface for use in traffic shaping. See Using speed test results with traffic shaping for more information. 

l Applying the speed test to dialup VPN tunnels in a hub and spoke deployment to conduct traffic shaping. 

FortiOS offers a variety of methods for testing SD-WAN speed. The following table provides a brief overview of each method and guidance on when it might be most advantageous to use one method over the others. 

<table><tr><td>Service</td><td>Overview</td><td>License</td></tr><tr><td>CLI speed test</td><td>• Provides the most flexibility and options, which enables the speed test to operate with user-defined parameters.• Results can be used as reference to manually add to the interface's estimated bandwidth, or inbandwidth. 
• Server is on the cloud, which is maintained by Fortinet.</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr><tr><td>GUI speed test</td><td>• Downloads the speed test server list automatically.• Results can be added to the interface's estimated bandwidth with one click.• Results are automatically updated in the interface measured-upstream-bandwidth and measured-downstream-bandwidth fields.• Results can be used as a reference to manually configure an interface's inbandwidth and outbandwidth. 
• Easier to use. 
• Server is on the cloud, which is maintained by Fortinet.</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr><tr><td>Scheduled interface speed test</td><td>• Speed tests can be scheduled to run automatically.• Results are automatically updated in the interface measured-upstream-bandwidth and measured-downstream-bandwidth fields.• Results can be used as a reference to manually configure an interface's inbandwidth and outbandwidth. 
• Possible to temporarily bypass the bandwidth limits set on the interface and configure custom maximum bandwidth limits. 
• Server is on the cloud, which is maintained by Fortinet.</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr><tr><td>Speed test from hub to spoke</td><td>• Server is the spoke.• Tests initiated from the hub.• Results are cached for future use.• Results can be dynamically applied to the dialup tunnel for egress traffic shaping.• Results can be used as a reference to manually configure an interface's inbandwidth and outbandwidth.</td><td>License not required.</td></tr><tr><td>Speed test from spokes to hub</td><td>• Server is the hub.
• Tests initiated from spokes, even when a spoke is behind a NAT device.
• Results are cached on the spoke for future use and sent to the hub.
• Results can be dynamically applied to the dialup tunnel for egress traffic shaping.
• Results can be used as a reference to manually configure an interface's inbandwidth and outbandwidth.</td><td>License not required.</td></tr></table>

# Application performance and configuration

Fortinet’s SD-WAN solution includes several features designed to improve network visibility and simplify setup. The FortiGuard performance SLA database streamlines SLA creation by offering hundreds of preconfigured thresholds for popular SaaS and cloud services, helping reduce setup time and errors while optimizing application performance. Application Performance Monitoring provides end-to-end visibility into user experience by passively analyzing TCP metrics, enabling quick identification of network bottlenecks and issues. To facilitate rapid deployment and utilization of the above features, a guided underlay setup wizard walks users through provisioning steps using Fortinet best practices. 

<table><tr><td>Service</td><td>Overview</td><td>License</td></tr><tr><td>Application performance monitoring</td><td>Provides passive monitoring of common TCP metrics for each application and calculates application-level network performance metrics over multiple traffic sessions.</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr><tr><td>SD-WAN Setup wizard</td><td>Step through the configurations needed to provision a basic SD-WAN setup, including interface, networking, performance SLA, and SD-WAN rule settings</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr><tr><td>FortiGuard SLA database for SD-WAN performance SLA</td><td>Includes popular SaaS and Internet destinations, as well as recommended settings that you can select as probe servers for SD-WAN Performance SLA configurations</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr></table>

# Application performance monitoring

FortiOS includes application performance monitoring (APM), which passively monitors common TCP metrics for each application and calculates application-level network performance metrics over multiple traffic sessions. 

By leveraging these APM metrics, administrators can: 

l Pinpoint latency and find issues quicker and proactively. 

l Troubleshoot application performance through detailed network metrics. 

l Simplify configuration and management of applications. 

l Monitor trends over time of business-critical end user applications within your FortiGate LAN environment. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/4588a246745337a2059a4d30d950f125a6e63d7f5a4ef4e9628202123e34caf4.jpg)


Starting in FortiOS 7.6.4, an SD-WAN passive health check does not need to be configured for APM to work. 

# Considerations

l When app-monitor is enabled in a firewall policy, NPU offloading for the firewall policy is automatically disabled. 

l You can display TCP metrics using the diagnose sys session list command, or you can view traffic logs in the CLI or GUI. 

l SD-WAN traffic steering remains independent from the measured TCP session metrics. 


The new metrics include:


<table><tr><td>Metric</td><td>Description</td></tr><tr><td>Server Response Time</td><td>Latency between the time a packet is sent from the origin and the time a response is sent back from the destination (milliseconds).</td></tr><tr><td>Network Transfer Time</td><td>Latency between the time a packet is sent to the origin and the time to get a response from the origin (milliseconds). Also known as TCP connection time.</td></tr><tr><td>Latency</td><td>Overall latency between origin and destination (milliseconds).</td></tr><tr><td>RTT Sample</td><td>Number of sessions used to determine server response time, network transfer time, and latency metrics.</td></tr><tr><td>Origin Jitter</td><td>Jitter at the origin (milliseconds).</td></tr><tr><td>Reply Jitter</td><td>Jitter at the destination (milliseconds).</td></tr><tr><td>Jitter</td><td>Jitter between origin and destination (milliseconds).</td></tr><tr><td>Origin Packet Loss</td><td>Packet loss at the origin (percentage).</td></tr><tr><td>Reply Packet Loss</td><td>Packet loss at the destination (percentage).</td></tr><tr><td>Packet Loss</td><td>Overall packet loss between origin and destination (percentage).</td></tr><tr><td>Retransmission Sample</td><td>Number of sessions used to determine packet loss and retransmission metrics.</td></tr><tr><td>Origin Retransmission</td><td>Total number of retransmits that occurred in the origin to the destination traffic flow.</td></tr><tr><td>Reply Retransmission</td><td>Total number of retransmits that occurred in the destination to the origin traffic flow.</td></tr><tr><td>SYN Retransmission</td><td>Total number of SYN retransmits that occurred from the origin.</td></tr><tr><td>SYN-ACK Retransmission</td><td>Total number of SYN-ACK retransmits that occurred from the origin.</td></tr><tr><td>Origin Reset</td><td>Total number of origin resets that occurred.</td></tr><tr><td>Reply Reset</td><td>Total number of destination resets that occurred.</td></tr></table>

The main network metrics used to quantify application-level performance are latency, jitter, and packet loss. 

l Latency is the delay in seconds for packets to travel across the network, measured in milliseconds. 

l Jitter is the variation in delay in seconds for packets to travel across the network, measured in milliseconds. 

l Packet loss is the percentage of packets from the origin that fail to arrive at the destination when attempting to travel across the network. 

# To enable passive monitoring of applications:

```txt
config firewall policy edit<entry> setapp-monitorenable set passive-wan-health-measurement enable next   
end 
```

# Example

In this example, SD-WAN is configured with a zone named virtual-wan-link, and it contains two members (vlan100 and vd1-p1). A firewall policy is configured for the SD-WAN zonemetrics with application performance monitoring from the PC to a server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/c8a29e843224f60ad125e064cb6b72207b25f16ba518dfe902f81ad7ab50ba46.jpg)


# To configure SD-WAN:

# 1. Configure SD-WAN:

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "vd1-p1"  
next  
edit 2  
set interface "vlan100"  
set gateway 172.16.206.2  
next  
end  
config service  
edit 1  
set name "1"  
set dst "all"  
set src "172.16.205.0"  
set priority-members 1 2  
next  
end  
end 
```

# 2. Identify the preferred interface:

In this example vd1-p1 is the preferred SD-WAN member. 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0\times 4200$ use-shortcut-sla use-shortcut Tie break:cfg   
Shortcut priority:2 Gen(1),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(manual) Members(2): 1:Seq_num(1 vd1-p1 virtual-wan-link), alive, selected 2:Seq_num(2 vlan100 virtual-wan-link), alive, selected Src address(1): 172.16.205.0-172.16.205.255 Dst address(1): 0.0.0.0-255.255.255.255 

# 3. Configure a firewall policy for the SD-WAN zone to monitor traffic from the PC:

In this example, the dstintf option is set to the SD-WAN zone (virtual-wan-link), the srcaddr option identifies the PC (172.16.205.0), and application performance monitoring is enabled. 

```txt
config firewall policy edit 1 
```

```txt
set name "APM"  
set srcintf "any"  
set dstintf "virtual-wan-link"  
set action accept  
set srcaddr "172.16.205.0"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set app-monitor enable  
set passive-wan-health-measurement enable  
set utm-status enable  
set ssl-ssh-profile "certificate-inspection"  
set application-list "g-default"  
set logtraffic all  
set auto-asic-offload disable  
next  
end 
```

4. As traffic passes from the PC through FortiGate to the server, TCP traffic is measured and logged, and you can view a session list: 

```ini
# diagnose sys session list  
session info: proto=6 proto_state=11 duration=172 expire=3577 timeout=3600 refresh_dir=both  
flags=00000000 socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/ tun_id=172.16.209.2/0.0.0.0 vlan_cos=0/255  
state=log may_dirty f00 f02 app_valid  
statistic(bytes/packets/allow_err): org=59961/864/1 reply=2663311/2103/1 tuples=2  
tx speed(Bps/kbps): 2/0 rx speed(Bps/kbps): 3/0  
origin->sink: org pre->post, reply pre->post dev=15->115/115->15  
gwy=172.16.209.2/172.16.205.100  
hook=pre dir=org act=noop 172.16.205.100:51128->172.16.202.2:22(0.0.0.0:0)  
hook=post dir=reply act=noop 172.16.202.2:22->172.16.205.100:51128(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=1 pol_uuid idx=843 auth_info=0 chk_client_info=0 vd=0  
serial=00006eb8 tos=ff/ff app_list=6000 app=16060 url_cat=0  
sdwan_mbr_seq=1 sdwan_service_id=1  
rpdb_link_id=ff000001 ngfwid=n/a  
tcp_srt=240 tcp_nrt=0 tcp-org_rtrs=17 tcp_rpl_rtrs=273 tcp_syn_rtrs=0 tcp_syn_ACK_rtrs=0 tcp_  
rst=00  
npu_state=0x1041001 no_offload  
no_ofld_reason: disabled-by-policy non-npu-intf  
total session: 1 
```

5. View detailed application performance metrics in SD-WAN logs: 

```txt
# execute log display
1: date=2025-03-06 time=09:40:33 eventtime=1741210833244790449 tz="+1200" logid="0113022941" 
```

type="event" subtype="sdwan" level $\mathbf { \Psi } _ { \cdot } =$ "information" vd="root" logdesc $=$ "SDWAN application performance metrics via kernel" eventtype $\mid =$ "Application Performance Metrics" appid=16091 interface="vd1-p1" serverresponsetime="162.0" networktransfertime="0.0" latency="162.0" rttsample $\mathord { \mathtt { = 5 } }$ originjitter="0" replyjitter="100" jitter="100.0" originpktloss $=$ "21.8" replypktloss="2.6" packetloss="3.7" retransample=6 originretransmission $\mathbf { \lambda } = \mathbf { 1 3 }$ replyretransmission $\mathbf { = } \mathbf { 1 7 }$ synretransmission=0 synackretransmission=0 originreset $\mathtt { \mathtt { = } } \mathtt { \mathtt { 0 } }$ replyreset=0 msg="Application Performance Metrics via kernel" 

To interpret this log: the application 16091 - Telnet is experiencing a latency of 162 ms on 5 session samples. Some packet losses were experienced in both origin and reply directions, leading to some retransmissions. Details are listed in the table. 

<table><tr><td>Metric</td><td>Value</td></tr><tr><td>Server Response Time (ms)</td><td>162.0</td></tr><tr><td>Network Transfer Time (ms)</td><td>0.0</td></tr><tr><td>Latency (ms)</td><td>162.0</td></tr><tr><td>RTT Sample</td><td>5</td></tr><tr><td>Origin Jitter (ms)</td><td>0</td></tr><tr><td>Reply Jitter (ms)</td><td>100</td></tr><tr><td>Jitter (ms)</td><td>100.0</td></tr><tr><td>Origin Packet Loss (%)</td><td>21.8</td></tr><tr><td>Reply Packet Loss (%)</td><td>2.6</td></tr><tr><td>Packet Loss (%)</td><td>3.7</td></tr><tr><td>Retransmission Sample</td><td>6</td></tr><tr><td>Origin Retransmission</td><td>13</td></tr><tr><td>Reply Retransmission</td><td>17</td></tr><tr><td>SYN Retransmission</td><td>0</td></tr><tr><td>SYN-ACK Retransmission</td><td>0</td></tr><tr><td>Origin Reset</td><td>0</td></tr><tr><td>Reply Reset</td><td>0</td></tr></table>

# SD-WAN Setup wizard

The SD-WAN Setup wizard helps you configure the following settings for a simple SD-WAN setup: 

l Interface 

The wizard supports a maximum of two interfaces. 

l Networking 

l Performance SLA 

l SD-WAN Rule 

After completing the wizard, configure a default static route for the newly created SD-WAN interface. 

FortiGate requires a valid SD-WAN Underlay and Application Monitoring license before the SD-WAN Setup wizard is visible. 

See also FortiGuard SLA database for SD-WAN performance SLA on page 1151. 

# Example

This example describes how to use the SD-WAN Setup wizard to create an SD-WAN configuration with one SD-WAN zone (named Test) and two SD-WAN members (agg1 and vlan100). The wizard also guides you to complete the networking, performance SLA, and SD-WAN rule. After the wizard completes, configure a default static route for the SD-WAN interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/c4e50d8ab572dbeeaa01649ca07d382575af470e1ec9d6a1dd799b01ac1314d7.jpg)


# To use the SD-WAN Setup wizard to configure SD-WAN:

1. Go to the Network $>$ SD-WAN > SD-WAN Zones page to access the wizard: 

l When no SD-WAN configuration exists, the following message is displayed. Click Begin SD-WAN setup wizard to access the wizard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/478f0eadb8e84cfb1cf65478efaf07d5a37f0216073b020f13dbd76c394733be.jpg)


l When an SD-WAN configuration exists, click Create New $>$ SD-WAN Wizard to access the wizard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/11ef18c4aaf259d043c5497d8edb77af9024e53a22a089bd9c3288a6310c076b.jpg)


The SD-WAN Setup wizard opens on the Interface step. 

2. For the Interface step, identify a zone, and select one or two interfaces for the underlay: 

The selected interfaces become members of the SD-WAN zone. This example creates a zone named Test and uses two interfaces (agg1 and vlan100). 

a. Set SD-WAN Zone to: 

l Use Existing and select an existing SD-WAN zone. 

Or: 

l Create New and type a name for the new SD-WAN zone. In this example, a new zone named Test is created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/e67bd85d01378fcd465cabc371f705a9b01ee7f28f7c0fe17d46b31e26cbe64e.jpg)


b. Click Add a new WAN underlay, select an interface, and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/e782258d6f91cf58cba6799dddee6a1059b202b6e0fdf2f826ed6350529e51cd.jpg)


c. Click Add a new WAN underlay again, select an interface, and click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/f5939c560969c5499df0d2090e7a3eade8d5543fbb2bc672407972a236c8ff14.jpg)


You have added two interfaces to the SD-WAN zone. 

d. Click Next to proceed to the Networking step. 

3. For the Networking step, set the gateway and priority for each interface, and click Next: 

<table><tr><td>Gateway</td><td>Select one of the following methods to assign a gateway IP address to the interface:
·Dynamic: Select to leave the gateway undefined and proceed to the next screen. Can be used with interfaces set to use DHCP as a client.
·Specify: Select to specify an IPv4 or IPv6 address for the gateway.</td></tr><tr><td>Cost</td><td>Used by the lowest-cost SLA strategy. The link with the lowest cost is chosen to pass traffic. The lowest possible cost is 0</td></tr></table>

# Fallback priority

Select one of the following methods to define the priority of SD-WAN members: 

l Default: Select to use the default, which is the same priority for all SD-WAN members. 

l Specify: Select to specify a priority for the SD-WAN member in the Priority box. 

The priority is used in the static route created for the SD-WAN member interface and in SD-WAN rules (including the implicit rule). When priority is used to determine the best route, the lower value takes precedence. 

# Priority

Available when Fallback priority is set to Specify. 

Specify a priority for the SD-WAN member (1 - 65535, default $= 1$ ). 

# SD-WAN Setup Wizard

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/5cf15b8942632a2396f39d25495167384ebf893f1f0f5df5ddfa8f9cc6d9bb52.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/550e3da1dc7f1225cd35d7a4a03de94048e4f10ca78cce599cb70680f3cfa206.jpg)


The wizard moves to the Performance SLA step. 

4. For the Performance SLA step, configure health-check for SD-WAN members, and click Next: Only the fields that you must set before you can proceed are described. 

# Performance SLA

Select one of the following to choose how to define performance SLA: 

l FortiGuard: Select to use the FortiGuard SLA database. Select a predefined server from the Server list, and specify the protocol to use. 

l Manual: Select to manually define a server for the SLA. 

SD-WAN Setup Wizard 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/2474cd4af82f014b7c971ba6f55fc603c8a0d34f42e50bbd7d83c42b06fde2c8.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/74e2a0ce73240eafbbf32ea00829db7548a5b72ca7a5310717fe6649f4ed7d29.jpg)


The wizard moves to the Rule step. 

5. For the Rule step, create a service rule, and click Next: 

Skip creation of SD-WAN rule and use implicit rule 

Enable to use the implicit rule instead of creating an SD-WAN rule. 

Interface selection strategy 

Available when Skip creation of SD-WAN rule and use implicit rule is disabled. 

Specify how SD-WAN should select an interface: 

l Best quality: Select to use the interface with the best measured performance. 

l Lowest cost (SLA): Select to use the interface that meets the defined performance SLA targets. When a tie occurs, the interface with the lowest assigned cost is selected. 

l Maximize bandwidth: Traffic is load balanced among interfaces that meet SLA targets. 

SD-WAN Setup Wizard 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/3916193ae39c85ef615207e1091d07df3059c78eed179e4e987c3fb593ae92ae.jpg)


Skip creation of SD-WAN rule and use implicit rule O 

Interface selection strategy 

OBest quality 

O Lowest cost (SLA) 

OMaximize bandwidth (SLA) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/2330adc635abf76bf5e0d6ebf5c1612cbc2869a4823f22826f34cd489169cdbe.jpg)


Back 

Cancel 

The wizard moves to the Review step. 

6. For the Review step, review the entries, and click Apply to create them: 

Zone Displays the name of the SD-WAN zone that will be created. 

Members Displays the name of the interface members that will be added to the SD-WAN zone. 

Performance SLA Displays the name of the performance SLA configuration that will be used for the SD-WAN configuration. 

Rule Displays the name of the SD-WAN rule that will be used for the SD-WAN configuration 

SD-WAN Setup Wizard 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/b21afd17c70129c4ad124de17dbacb188f95b0ebcb9165625e96d2b505c0cfcb.jpg)


Members 

Performance SLA 

Rule 

test 

agg1 

vlan100 

m3wi2rlz 

test_rule 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/3d564bf7ea9fbea4ec09d3dfa7cb8da634b76da4fb071dd967debfc275bafa93.jpg)


Back 

Apply 

The entries are created, and the wizard completes. 

7. Create a static route for the SD-WAN interface (that is the SD-WAN zone): 

a. Go to Network $>$ Static Routes, and click Create new. 

b. Complete the options, and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a45f25de1bb6e1fd403c6fb4aaa77672ce62d1487c46a8d1333460e3045b3306.jpg)


# 8. Review the SD-WAN configuration:

a. Go to Network $>$ SD-WAN > SD-WAN Zones, and view the zone and members that you created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/a1055470397a9347c7ee612135dafa9a8ebc020954716d659c3d8b070d563386.jpg)


b. On the SD-WAN Rule tab, view the rule that you created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/ed5f9900c1d07d42a5f586c79ad4658f09d414141870979890ad7d0daa3eabe6.jpg)


c. On the Performance SLAs tab, view the SLA configuration that you created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/7228c30e257c3e71d4dec0f79cf75a1d63afd862bb6862284bec326e50cfa8d7.jpg)


# FortiGuard SLA database for SD-WAN performance SLA

A FortiGuard SLA database includes popular SaaS and Internet destinations as well as recommended settings that you can select as probe servers for SD-WAN Performance SLA configurations in the GUI or CLI. 

In the GUI, go to Network $>$ SD-WAN > Performance SLA, and click Create New to access the new database. 

In the CLI, use the following options: 

```txt
config system sdwan config health-check edit <health-check name> set fortiguard {enable | disable} set fortiguard-name <string> next end   
end 
```

fortiguard {enable | Enable/disable use of FortiGuard SLA database. disable} 

fortiguard-name <string> Name of the predefined health-check target from the FortiGuard SLA database. 

The FortiGate requires a valid SD-WAN Underlay and Application Monitoring license before the FortiGuard SLA Database can be downloaded or updated. 

See also SD-WAN Setup wizard on page 1143. 

# Example

In this example, an SD-WAN performance SLA is configured to use the FortiGuard SLA database and its Amazon target. 

# To configure a performance SLA in the GUI:

1. Go to Network $>$ SD-WAN $>$ Performance SLA, and click Create New. The New Performance SLA pane is displayed. 

2. Set Performance SLA to FortiGuard to select the database, and set SLA Target to the www.amazon.com target from the database. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/b5d719e25a34c78dd12a81a7ddf04c0adc04113feb6cf048fb53dc31114d519c.jpg)


3. Complete the remaining options, and click OK. The configuration is displayed on the Performance SLAs pane. 

4. On the Performance SLAs pane, select the configuration to view the health-check status. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/cfe308d2cf7e3f42d05a8b3fcac6b6d8c2d163d66546235194551b039aee2e58.jpg)


# To configure performance SLA in the CLI:

1. Configure an SD-WAN health-check to use the SLA database and its Amazon target: 

```tcl
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "agg1"  
set gateway 172.16.203.2  
next  
edit 2  
set interface "vlan100" 
```

```ruby
set gateway 172.16.206.2   
next   
end   
config health-check edit "test" set fortiguard enable set fortiguard-name "Amazon" set server "www.amazon.com" set members 0 config sla edit 1 next end next   
end 
```

2. Check the health status: 

In this example, the SLA database is enabled and Amazon is configured. 

```python
# diagnose sys sdwan health-check  
Health Check(test):  
Seq(1 agg1): state(alive), packet-loss(1.000%), latency(55.557), jitter(1.245), mos(4.373), bandwidth-up(999993), bandwidth-dw(999982), bandwidth-bi(1999975), sla_map=0x0  
Seq(2 vlan100): state(alive), packet-loss(4.000%), latency(55.534), jitter(1.211), mos(4.372), bandwidth-up(697383), bandwidth-dw(437492), bandwidth-bi(1134875), sla_map=0x0 
```

# To view the performance SLA database in the CLI:

1. View the SLA database version: 

```txt
diagnose autoupdate version   
SLA Database   
Version: 1.00003   
Contract Expiry Date: Wed Apr 30 2025   
Last Updated using scheduled update on Mon Nov 25 09:46:47 2024   
Last Update Attempt: Wed Nov 27 14:36:01 2024   
Result: No Updates   
Timezone Database   
Version: 1.0006 
```

2. List the targets predefined by FortiGuard in the SLA database: 

```txt
diagnose sladb target-list   
target-name:8X8   
deprecated:0   
sz_domain:6 
```

```txt
target-name:ADP  
deprecated:0  
sz_domain:5 
```

```txt
target-name:AOL  
deprecated:0  
sz_domain:9 
```

```txt
target-name:AWS dynamodb  
deprecated:0  
sz_domain:27 
```

```txt
target-name:AWS ec2  
deprecated:0  
sz_domain:27 
```

```txt
target-name:AWSecs  
deprecated:0  
sz_domain:27 
```

```txt
target-name:AWS es  
deprecated:0  
sz_domain:27 
```

```txt
target-name:AWS lambda  
deprecated:0  
sz_domain:27  
... 
```

3. List the domains under a specific target predefined by FortiGuard in the SLA database: 

```yaml
# diagnose sladb domain-list ADP  
domain-name: www.adp.com  
desc: ADP (www.adp.com)  
deprecated: 0  
sz_protocol: 2  
domain-name: ipay.adp.com  
desc: Online payroll management and payment platform.  
deprecated: 0  
sz_protocol: 2  
domain-name: workforcenow.adp.com  
desc: Human resource management platform.  
deprecated: 0  
sz_protocol: 2  
domain-name: globalview.adp.com 
```

```txt
desc:Global HR management platform.   
deprecated:0   
sz_protocol:2   
domain-name:mobile.adp.com   
desc:Mobile app for ADP services.   
deprecated:0   
sz_protocol:2 
```

4. List the protocols under a specific target and domain predefined by FortiGuard in the SLA database: 

```txt
diagnose sladb protocol-list ADP www.adp.com   
target-name:ADP   
domain-name:www.adp.com protocol: ping protocol: https 
```

5. View the communication method between FortiGate and servers predefined by FortiGuard for SD-WAN health-checks. 

```txt
show system health-check-fortiguard   
config system health-check-fortiguard edit "8X8" set server "www.8x8.com" set protocol https next edit "ADP" set server "www.adp.com" next edit "AOL" set server "www.aol.com" next edit "AWS dynamodb" set server "dynamodb.me-central-1.amazon.com" next edit "AWS ec2" set server "ec2.us-east-1.amazon.com" next edit "AWSecs" set server "ecs.me-central-1.amazon.com" next edit "AWS es" set server "es.us-east-1.amazon.com" next edit "AWS lambda" set server "lambda.us-east-1.amazon.com" next 
```

# Speed tests

Speed tests can be conducted either on-demand or according to a predetermined schedule, measuring upload and download speeds of up to 1 Gbps. The results of the tests can be used as reference for various applications, including the following: 

l Configuring the estimated bandwidth of an interface, which can be employed in conjunction with various WAN intelligence strategies. See Using speed test results with SD-WAN on page 1193 for more information. 

l Configuring the inbandwidth and outbandwidth of an interface for use in traffic shaping. See Using speed test results with traffic shaping on page 1195. 

l Applying the speed test to dialup VPN tunnels in a hub and spoke deployment to conduct traffic shaping. 

FortiOS offers a variety of methods for testing SD-WAN speed. The following table provides a brief overview of each method and guidance on when it might be most advantageous to use one method over the others. 

<table><tr><td>Service</td><td>Overview</td><td>License</td></tr><tr><td>CLI speed test on page 1158</td><td>• Provides the most flexibility and options, which enables the speed test to operate with user-defined parameters.• Results can be used as reference to manually add to the interface's estimated bandwidth, or inbandwidth and outbandwidth.• Server is on the cloud, which is maintained by Fortinet. The nearest cloud servers are selected as the default server group to perform speed-test.• If the speed-test against a cloud server fails due to some issues, FortiGate will repeat the test in 5 minute intervals until it is successful or 30 minutes has elapsed.</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr><tr><td>GUI speed test on page 1159</td><td>• Downloads the speed test server list automatically.• Results can be added to the interface's estimated bandwidth with one click.• Results are automatically updated in the interface measured-upstream-bandwidth and measured-downstream-bandwidth fields.• Results can be used as a reference to manually configure an interface's inbandwidth and outbandwidth.• Easier to use.• Server is on the cloud, which is maintained by Fortinet. The nearest cloud servers are</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr><tr><td></td><td>selected as the default server group to perform speed-test.
·If the speed-test against a cloud server fails due to some issues, FortiGate will repeat the test in 5 minute intervals until it is successful or 30 minutes has elapsed.</td><td></td></tr><tr><td>Scheduled interface speed test on page 1160</td><td>·Speed tests can be scheduled to run automatically.
·Results are automatically updated in the interface measured-upstream-bandwidth and measured-downstream-bandwidth fields.
·Results can be automatically applied to an interface's inbandwidth and outbandwidth, enabling dynamic QoS application. Minimum and maximum values may be applied to overwrite these results.
·Possible to temporarily bypass the bandwidth limits set on the interface and configure custom maximum bandwidth limits.
·Server is on the cloud, which is maintained by Fortinet. The nearest cloud servers are selected as the default server group to perform speed-test.
·If the speed-test against a cloud server fails due to some issues, FortiGate will repeat the test in 5 minute intervals until it is successful or 30 minutes has elapsed.</td><td>Requires a valid SD-WAN Underlay and Application Monitoring license.</td></tr><tr><td>Hub and spoke speed tests on page 1161</td><td>·Server is the spoke.
·Tests initiated from the hub.
·Results are cached for future use.
·Results can be dynamically applied to the dialup tunnel for egress traffic shaping.
·Results can be used as a reference to manually configure an interface's inbandwidth and outbandwidth.</td><td>License not required.</td></tr><tr><td>Speed test from spokes to hub</td><td>·Server is the hub.
·Tests initiated from spokes, even when a spoke is behind a NAT device.
·Results are cached on the spoke for future use and sent to the hub.
·Results can be dynamically applied to the dialup tunnel for egress traffic shaping.
·Results can be used as a reference to manually</td><td>License not required.</td></tr><tr><td></td><td>configure an interface's inbandwidth and outbandwidth.</td><td></td></tr></table>

# CLI speed test

The speed test tool is compatible with iPerf3.6 with SSL support. It can test the upload bandwidth to the FortiGate Cloud speed test service. It can initiate the server connection and send download requests to the server. The tool can be run up to 10 times a day. 

The FortiGate downloads the speed test server list. The list expires after 24 hours. One of the speed test servers is selected based on user input. 

# To configure the speed test settings:

```txt
config system speed-test-setting set latency-threshold <integer> set multiple-tcp-stream <integer> end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>latency-threshold &lt;integer&gt;</td><td>Set the speed test threshold for the auto mode, in milliseconds (0 - 2000, default = 60). If the latency exceeds this threshold, the speed test will use the UDP protocol; otherwise, it will use the TCP protocol.</td></tr><tr><td>multiple-tcp-stream &lt;integer&gt;</td><td>Set the number of parallel client streams for the TCP protocol to run during the speed test (1 - 64, default = 4).</td></tr></table>

# To download the server list of speed tests:

1. Download the server list from FortiCloud: 

```txt
execute speed-test-server download Download completed. 
```

2. Verify the list: 

```txt
execute speed-test-server list   
FTNT_CA_Toronto valid Host:154.52.23.67 5200fortinet   
FTNT_CA_Vancouver valid Host:154.52.20.65200fortinet   
FTNT_Global valid Host:154.52.6.955203fortinet 
```

# To run the speed test:

A speed test can be run with or without specifying a server. The system will automatically choose one server from the list and run the speed test. The test results are shown in the command terminal. 

```txt
execute speed-test <interface> <server> {Auto | TCP | UDP} 
```

```txt
diagnose netlink interface speed-test <interface> <server> {Auto | TCP | UDP} 
```

See Speed test examples on page 1196 for a sample configurations. 

# GUI speed test

An interface speed test can be manually performed on WAN interfaces in the GUI. The results of the test can be added to the interface's Estimated bandwidth. The estimated upstream and downstream bandwidths can be used in SD-WAN service rules to determine the best link to use when either load balancing or best quality strategies are selected. 

# To run an interface speed test on a WAN interface:

1. Go to Network $>$ Interfaces. 

2. Edit a WAN interface. The interfaces can be grouped by role using the grouping dropdown on the right side of the toolbar. 

3. Click Execute speed test in the right pane. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/c906eceaa2ad290d8500d703b520202af912be36f869a51b1f38fcf95fa615d5.jpg)


The CLI equivalent to running a speed test in the GUI is execute speed-test <interface>. 

4. When the test completes, click OK in the Confirm pane to apply the results to the estimated bandwidth. 

The results can also be applied later by clicking Apply results to estimated bandwidth. 

The speed test results are used to populate the Estimated bandwidth fields. 

5. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/b0c166cfb3508f744f1a8881b416fe806defe1173df767f263045bbeb60a017c.jpg)


The FortiGate must be connected to FortiGuard, and able to reach either the AWS or Google speed test servers. 

# Scheduled interface speed test

The SD-WAN Underlay and Quality Monitoring service supports running a speed test based on a schedule. The test results are automatically updated in the interface measured-upstream-bandwidth and measureddownstream-bandwidth fields. These fields do not impact the interface inbound bandwidth, outbound bandwidth, estimated upstream bandwidth, or estimated downstream bandwidth settings. 

When the scheduled speed tests run, it is possible to temporarily bypass the bandwidth limits set on the interface and configure custom maximum or minimum bandwidth limits. These configurations are optional. 

```txt
config system speed-test-schedule edit <interface> set mode{Auto|TCP|UDP} set schedules <schedule> ... set server-name <name> set update-inbandwidth enable{enable|disable} set update-outbandwidth enable{enable|disable} set update-inbandwidth-maximum <integer> set update-outbandwidth-maximum <integer> set retries <integer> set retry-pause <integer> next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>mode {Auto | TCP | UDP}</td><td>Set the protocol used for the speed test: 
• Auto (default): dynamically select TCP or UDP based on the speed test setting. 
• UDP: use UDP. 
• TCP: use TCP.</td></tr><tr><td>schedules &lt;schedule_name&gt;</td><td>Select the name of a firewall recurring schedule.</td></tr><tr><td>server-name &lt;name&gt;</td><td>Select the speedtest server from a list. Use show system speed-test-server to display the list.</td></tr><tr><td>update-inbandwidth enable {enable | disable}</td><td>Enable/disable bypassing the interface's inbound bandwidth setting.</td></tr><tr><td>update-outbandwidth enable {enable | disable}</td><td>Enable/disable bypassing the interface's outbound bandwidth setting.</td></tr><tr><td>update-inbandwidth-maximum &lt;integer&gt;</td><td>Set the maximum downloading bandwidth to be used in a speed test, in Kbps (0 - 16776000).</td></tr><tr><td>update-outbandwidth-maximum &lt;integer&gt;</td><td>Set the maximum uploading bandwidth to be used in a speed test, in Kbps (0 - 16776000).</td></tr><tr><td>retries &lt;integer&gt;</td><td>Maximum retry times for the same server when speed test fails.</td></tr><tr><td>retry-pause &lt;integer&gt;</td><td>Pause in seconds when switching servers due to speed failing.</td></tr></table>

See Example 4 for a sample configuration. 

# Hub and spoke speed tests

In an SD-WAN hub and spoke topology, connections between sites are typically made through VPN overlays. The hub usually acts as the VPN gateway with spokes connecting as dial-up VPN clients. In order to estimate the speed of the connection to each spoke, speed tests can be performed between the hub and each spoke. The results of the speed test can be used for egress traffic shaping on the VPN overlay tunnel. Hub and spoke speed test can only be used when ADVPN is enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/4cd9fe53c11c7b4ba84305dee076227ec63f4716878f8a5ebbbdf968ee418d53.jpg)


A speed test server can be enabled on the hub or spoke with custom speed-test listening ports. The test measures the speeds of the link to each spoke so that QoS can be applied on the hub to the egress traffic shaping profile assigned to the IPsec overlay tunnel interface and the respective tunnel. An egress-shaping profile can be applied to local, remote, or both local and remote IPsec tunnels or no IPsec tunnels. Tests can be in upload or download direction and support both TCP and UDP protocols. 

Speed test results are cached for future use. When speed tests are initiated from the hub, the results are cached on the hub. When speed tests are initiated from the spoke, the results are cached on the spoke, but sent to the hub. 

When a speed-test server is enabled on a hub or spoke, two speed test daemons are started and listen on different ports for different purposes: 

l The controller speed test daemon listens on the IPsec overlay interfaces to assign an access token to each incoming speed test for authentication. 

l The speed test daemon listens on the IPsec underlay interfaces to handle the speed tests. 

Each incoming speed test request must present the obtained access token to prevent random, unauthorized requests. Otherwise, the connection is closed immediately. As such, speed test access must be enabled on both the underlay and the IPsec overlay tunnel interfaces. 

```txt
config system interface edit <interface> set allowaccess speed-test [other access] ... next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/754dd1f4862ce8c4f0b6ca73665cba5eaedde08c8b6e4ccd7d24c2a0d87b0ab3.jpg)


If the IPsec tunnel has a configured exchange-ip, speed test access must also be configured on the associated interface, such as the loopback interface. 

The speed test client can be a hub or a spoke and must have system speed-test-schedule configured and the dynamic-server setting enabled. The speed-test schedule initiates the test. 

On the speed test client, specify whether and how to apply the test results in a shaping profile. The shaping profile must be configured in the phase1 interface before it can be used with a speed test. 

```txt
config system speed-test-schedule edit <interface> set server-port <integer> set ctrl-port <integer> set update-shaper {disable | local | remote | both} next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>server-port &lt;integer&gt;</td><td>Specify the port number for the speed-test server used for speed tests (1 - 65535, default = 5201).</td></tr><tr><td>ctrl-port &lt;integer&gt;</td><td>Specify the port number for the controller on the speed-test server used for authentication (1 - 65535, default = 5200).</td></tr><tr><td>update-shaper {disable | local | remote | both}</td><td>Set the egress shaper to use the speed test results:
· disable: Disable updating the egress shaper (default).
· local: Update the speed-test client egress shaper.
· remote: Update the speed-test server egress shaper.
· both: Update both the local and remote egress shapers.</td></tr></table>

# CLI commands

# Enable the speed-test server:

```txt
config system global set speedtest-server {enable | disable} 
```

```html
set speedtestd-server-port <integer> set speedtestd-ctrl-port <integer> end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>speedtest-server {enable | disable}</td><td>Enable/disable the speed test server on the hub or spoke (default = disable).This enables iPerf in server mode, which listens on the default iPerf TCP port 5201.</td></tr><tr><td>speedtestd-server-port &lt;integer&gt;</td><td>Specify a custom port number (1024 - 65535, default = 5201) for the speed test daemon. The port is used to perform the speed test.</td></tr><tr><td>speedtestd-ctrl-port &lt;integer&gt;</td><td>Specify a custom port number (1024 - 65535. default = 5200) for the controller speed test daemon. The port is used to assign access tokens for authentication prior to performing the speed test.</td></tr></table>


Enable the speed test client:


```typescript
config system speed-test-schedule edit <interface> set dynamic-server {enable | disable} set ctrl-port <integer> set server-port <integer> set update-shaper {disable | local | remote | both} next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>&lt;interface&gt;</td><td>The dial-up IPsec tunnel interface on the speed test client. The speed test client can be the hub or the spokes.</td></tr><tr><td>dynamic-server {enable | disable}</td><td>Enable/disable the dynamic speed test server (default = disable).</td></tr><tr><td>ctrl-port &lt;integer&gt;</td><td>Specify the port number for the controller on the speed-test server used for authentication (1 - 65535, default = 5200).</td></tr><tr><td>server-port &lt;integer&gt;</td><td>Specify the port number for the speed-test server used for speed tests (1 - 65535, default = 5201).</td></tr><tr><td>update-shaper {disable | local | remote | both}</td><td>Set the egress shaper to use the speed test results: 
· disable: Disable updating the egress shaper (default). 
· local: Update the speed-test client egress shaper. 
· remote: Update the speed-test server egress shaper. 
· both: Update both the local and remote egress shapers.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/26b9a844f37f69e35dbe75f1789ed7d2abf186e40fcd8968a705e955349aa02a.jpg)


To limit the maximum bandwidth used in the speed test, enable set updateinbandwidth and set update-outbandwidth. See Scheduled interface speed test on page 1160 for more information. 

Enable speed test access on both the underlay and the IPsec overlay tunnel interfaces on the speed test server: 

```txt
config system interface edit <interface> set allowaccess speed-test [other access] ... next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>&lt;interface&gt;</td><td>The dial-up IPsec tunnel interface on the speed test server.</td></tr><tr><td>allowaccess {speed-test | [other access]}</td><td>Enable speed-test access on the underlay and IPsec overlay interfaces.</td></tr></table>

Allow an SD-WAN member on the spoke to switch routes when on speed test from the hub to spokes: 

```tcl
config system sdwan
set speedtest-bypass-routing {enable | disable}
config neighbor
edit <bgp neighbor>
set mode speedtest
next
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>speedtest-bypass-routing
{enable | disable}</td><td>Enable/disable bypass routing when doing a speed test on an SD-WAN member (default = disable).</td></tr><tr><td>mode speedtest</td><td>Use the speed test to select the neighbor.</td></tr></table>

Manually run uploading speed test on the physical interfaces of each tunnel of a dial-up IPsec interface: 

```txt
execute speed-test-ipsec <interface> <tunnel_name> 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>&lt;interface&gt;</td><td>IPsec phase1 interface name.</td></tr><tr><td>&lt; tunnel_name&gt;</td><td>The tunnel name, or all for all tunnels.</td></tr></table>

Manually run a non-blocking uploading speed test: 

```txt
diagnose netlink interface speed-test-tunnel <interface> <tunnel_name> 
```

# Debug and test commands:

<table><tr><td>diagnose debug application speedtest &lt;int&gt;</td><td>Enable debug of the speed test module in the forticron daemon.</td></tr><tr><td>diagnose debug application speedtestd &lt;int&gt;</td><td>Enable debug of the speed test server daemon.</td></tr><tr><td>diagnose test application forticron 9</td><td>List the scheduled speed tests.</td></tr><tr><td>diagnose test application forticron 10</td><td>Show the cached speed test results.</td></tr><tr><td>diagnose test application forticron 11</td><td>Write the cached speed test results to disk.</td></tr><tr><td>diagnose test application forticron 12</td><td>Load the speed test results from disk.</td></tr><tr><td>diagnose test application forticron 99</td><td>Cancel all pending speed tests.</td></tr></table>

# Running speed tests from the hub to the spokes in dial-up IPsec tunnels

In this example, the hub is configured as a VPN dial-up server, and both of the spokes are connected to the hub. It is assumed that the VPN configuration is already done, with a dynamic gateway type and kernel device creation (net-device) disabled. Speed tests are configured on only one interface for the branch devices. Speed tests may be configured for all underlay interfaces, but care must be taken to avoid tests running at the same time when utilizing speedtest-bypass-routing to ensure there remains a viable path from Hub to Spokes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/48ebbcaf4f2eb37a7a687da2a2272d5ec9ad0799a9b4345aa40b25d30c20ef4b.jpg)


The VPN interfaces and IP addresses are: 

<table><tr><td>FortiGate</td><td>Interface</td><td>IP Address</td></tr><tr><td rowspan="2">FGT_A (Hub)</td><td>hub-phase1</td><td>10.10.100.254</td></tr><tr><td>hub-phase11</td><td>10.10.100.253</td></tr><tr><td>FGT_B (Spoke)</td><td>spoke11-p1</td><td>10.10.100.2</td></tr><tr><td></td><td>spoke12-p1</td><td>10.10.100.3</td></tr><tr><td>FGT_D (Spoke)</td><td>spoke21-p1</td><td>10.10.100.4</td></tr><tr><td></td><td>spoke22-p1</td><td>10.10.100.5</td></tr></table>

A recurring speed test is configured that runs on the hub over the dial-up interfaces. The speed tests are performed over the underlay interface from the hub to the spoke. Each spoke is configured to operate as a speed test server and to allow the speed test to run on its underlay interface. The spokes establish a BGP peering with the hub (can be BGP per overlay or BGP on loopback) and advertises its loopback network to the hub. The specific configuration is only shown for FGT_B. 

# To configure the spoke FortiGate (FGT_B) as a speed test server:

1. Enable a speed test server with custom speed-test listening ports: 

A speed test server is enabled on the hub. Port 7000 will run speed tests, and port 6000 will be the controller used to issue access tokens for speed test authentication. 

```txt
config system global set speedtest-server enable set speedtestd-ctrl-port 6000 set speedtestd-server-port 7000 end 
```

2. Allow speed tests on one underlay: 

```txt
config system interface edit "port1" append allowaccess speed-test next end 
```

3. Allow speed tests on one overlay: 

```txt
config system interface edit "hub-spoke11-p1" set allowaccess ping speed-test ... set interface "port1" next end 
```

4. Configure SD-WAN with bypass routing enabled for speed tests on member spoke11-p1: 

```shell
config system sdwan  
set speedtest-bypass-routing enable  
config members  
edit 1  
set interface "spoke11-p1"  
next  
edit 2 
```

```txt
set interface "spoke12-p1" next end config neighbor edit "10.10.100.254" set member 1 set mode speedtest next edit "10.10.100.253" set member 2 next end end 
```


5. Configure BGP routing:


```txt
config router route-map  
edit "No_Speed-Test"  
    config rule  
    edit 1  
        set action permit  
    next  
    end  
    next  
edit "Start_Speed-Test"  
    config rule  
    edit 1  
        set action deny  
    next  
    end  
    next  
end  
config router bgp  
set as 65412  
config neighbor  
edit "10.10.100.254"  
    set advertisement-interval 1  
    set remote-as 65412  
    set route-map-out "Start_Speed-Test"  
    set route-map-out-preferable "No_Speed-Test"  
    next  
end  
config network  
edit 1  
    set prefix 2.2.2.2 255.255.255.255  
    next  
edit 2  
    set prefix 10.1.100.0 255.255.255.0  
    next  
end 
```

# Results

1. Before the speed test starts, FGT_A can receive the route from FGT_B by BGP from both overlays: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 2.2.2.2/32 [200/0] via 10.10.100.2 (recursive via 172.16.200.2, hub-phase1), 00:00:10 [200/0] via 10.10.100.3 (recursive via 172.16.200.3, hub-phase11), 00:00:10   
B 10.1.100.0/24 [200/0] via 10.10.100.2 (recursive via 172.16.200.2, hub-phase1),   
00:00:10 [200/0] via 10.10.100.3 (recursive via 172.16.200.3, hub-phase11),   
00:00:10 

2. At the scheduled time, the speed test starts for the hub-phase1 interface from hub to spoke: 

```txt
# diagnose test application forticron 9
Speed test schedules:
Interface Server Update Up/Down-limit (kbps) Days H:M
TOS Schedule
...
hub-phase1 dynamic 1111111 14:41
0x00 speedtest_recurring
Active schedules:
64002f: hub-phase1 port1) 172.16.200.2 hub-phase1_1
64002e: hub-phase1 port1) 172.16.200.4 hub-phase1_0 
```

The diagnose debug application speedtest -1 command can be used on both the hub and spokes to check the speed test execution. 

3. While the speed test is running, FGT_A does not receive the route from FGT_B over that interface by BGP: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 2.2.2.2/32 [200/0] via 10.10.100.3 (recursive via 172.16.200.3, hub-phase11), 00:00:20   
B 10.1.100.0/24 [200/0] via 10.10.100.3 (recursive via 172.16.200.3, hub-phase11),   
00:00:20 

4. Speed tests results can be dynamically applied to the dial-up tunnel for egress traffic shaping: 

# diagnose vpn tunnel list   
name=hub-phase1_0 ver=2 serial=c 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 dst_ mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1   
egress traffic control: bandwidth=737210(kbps) lock_hit $= 0$ default_class $= 2$ n.active_class $= 3$ class-id=2 allocated-bandwidth=73720(kbps) guaranteed-bandwidth=73720 (kbps) max-bandwidth=73720(kbps) current-bandwidth $\coloneqq 0$ (kbps) priority $=$ low forwarded_bytes $= 52$ dropped_packets $= 0$ dropped_bytes $= 0$ class-id=3 allocated-bandwidth=221163(kbps) guaranteed-bandwidth=221162 

(kbps) max-bandwidth=294883(kbps) current-bandwidth $\coloneqq$ 0 (kbps) priority $=$ medium forwarded_bytes $= 0$ dropped_packets $= 0$ dropped_bytes $= 0$ class-id=4 allocated-bandwidth=442325(kbps) guaranteed-bandwidth=147441   
(kbps) max-bandwidth=442325(kbps) current-bandwidth $\coloneqq$ 0 (kbps) priority $=$ high forwarded_bytes $= 0$ dropped_packets $= 0$ dropped_bytes $= 0$ name=hub-phase1_1 ver=2 serial $\coloneqq$ d 172.16.200.1:0->172.16.200.2:0 tun_id=172.16.200.2 dst_ mtu=1500 dpd-link $\equiv$ on remote_location $= 0.0.0.0$ weight $= 1$ ...   
egress traffic control: bandwidth=726813(kbps) lock_hit $\coloneqq$ 0 default_class $\coloneqq$ 2 n.active_class $\coloneqq$ 3   
(kbps) class-id=2 allocated-bandwidth=72681(kbps) guaranteed-bandwidth=72681   
max-bandwidth=72681(kbps) current-bandwidth $\coloneqq$ 0 (kbps) priority $=$ low forwarded_bytes $= 123$ dropped_packets $= 0$ dropped_bytes $= 0$ class-id=3 allocated-bandwidth=218044(kbps) guaranteed-bandwidth=218043   
(kbps) max-bandwidth=290725(kbps) current-bandwidth $\coloneqq$ 0 (kbps) priority $=$ medium forwarded_bytes $= 0$ dropped_packets $= 0$ dropped_bytes $= 0$ class-id=4 allocated-bandwidth=436087(kbps) guaranteed-bandwidth=145362   
(kbps) max-bandwidth=436087(kbps) current-bandwidth $\coloneqq$ 0 (kbps) priority $=$ high forwarded_bytes $= 0$ dropped_packets $= 0$ dropped_bytes $= 0$ 

5. Speed test results can be cached, indexed, and written to disk: 

```python
# diagnose test application forticron 10
Speed test results:
1: vdom=root, phase1intf=hub-phase1, peer-id='spoke11-p1', bandwidth=737210, last_log=1624226603
2: vdom=root, phase1intf=hub-phase1, peer-id='spoke21-p1', bandwidth=726813, last_log=1624226614 
```

```txt
diagnose test application forticron 11 Write 2 logs to disk. 
```

```txt
diagnose test application forticron 12 load 2 results. 
```

Disable then reenable the IPsec VPN tunnel and the cached speed test results can be applied to the tunnel again: 

```gitattributes
# diagnose vpn tunnel list
...
name=hub-phase1_0 ver=2 serial=c 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 dst_ 
```

```txt
mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1  
...  
egress traffic control:  
    bandwidth=737210(kbps) lock_hit=0 default_class=2 n.active_class=3  
name=hub-phase1_1 ver=2 serial=d 172.16.200.1:0->172.16.200.2:0 tun_id=172.16.200.2 dst  
mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1  
...  
egress traffic control:  
    bandwidth=726813(kbps) lock_hit=0 default_class=2 n.active_class=3 
```

# Running speed tests from spokes to the hub in dial-up IPsec tunnels

In this hub and spoke example, the hub is configured as an IPsec VPN dial-up server with two IPsec tunnels, and each tunnel is connected to a spoke. The VPN interfaces and IP addresses are: 

<table><tr><td>FortiGate</td><td>Interface</td><td>IP Address</td></tr><tr><td>FGT_A (Hub)</td><td>hub-phase1</td><td>10.10.15.253</td></tr><tr><td>FGT_B (Spoke)</td><td>spoke11-p1</td><td>10.10.15.2</td></tr><tr><td>FGT_D (Spoke)</td><td>spoke21-p1</td><td>10.10.15.1</td></tr></table>

The hub (FGT_A) is configured as a speed-test server to listen on custom ports (6000 and 7000), and the spokes (FGT_B and FGT_D) are configured as speed-test clients. This setup allows speed tests to successfully perform when spokes are behind NAT devices. The results of the speed test will be applied to the hub-phase1 overlay tunnel(s) as specified by the speed-test clients. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/b6caf3853fc309e121bff453aecf05363bf31875ccb6ec5d869cdc9fcd6ffb9c.jpg)


The spokes are configured to initiate speed tests on a schedule on UDP. After the speed test completes, the results are sent to the hub, and the hub applies the results on its IPsec tunnels as egress traffic shaping. The results are also cached and can be used if an IPsec tunnel is disconnected and reconnected again. 

# To configure the hub FortiGate (FGT_A) as the speed test server:

# 1. Configure a shaping profile:

In this example, the shaping profile is named profile_1. 

```txt
config firewallshaping-profile edit"profile_1" set default-class-id 2 config shaping-entries edit 1 set class-id 2 set priority low set guaranteed-bandwidth-percentage 10 set maximum-bandwidth-percentage 10 next edit 2 set class-id 3 set priority medium set guaranteed-bandwidth-percentage 30 set maximum-bandwidth-percentage 40 next edit 3 set class-id 4 set guaranteed-bandwidth-percentage 20 set maximum-bandwidth-percentage 60 next end end end 
```

Three classes are used in the profile for low, medium, and high priority traffic. Each class is assigned a guaranteed and maximum bandwidth as a percentage of the measured bandwidth from the speed test. 

# 2. Configure a shaping policy to assign certain traffic as a class ID:

In this example, all traffic destined to the dialup tunnels are assigned class 3. 

```txt
config firewallshaping-policy edit2 set service"ALL" set schedule"always" set dstintf"hub-phase1" "hub2-phase1" set class-id3 set srcaddr"all" set dstaddr"all" next   
end 
```

# 3. Enable a speed test server with custom speed-test listening ports:

A speed test server is enabled on the hub. Port 7000 will run speed tests, and port 6000 will be the controller used to issue access tokens for speed test authentication. 

```txt
config system global 
```

```txt
set speedtest-server enable set speedtestd-ctrl-port 6000 set speedtestd-server-port 7000 end 
```

4. Allow the speed test on the underlay: 

```txt
config system interface edit "port1" set ip 172.16.200.1 255.255.255.0 set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric speed-test ... next end 
```

5. Allow the speed test on the overlay and use the shaping profile in the interface: 

In this example, speed tests are allowed on the overlay, and the shaping profile (profile_1) is used on the hub phase1 interface (port1). 

```txt
config system interface edit "hub-phase1" set ip 10.10.15.253 255.255.255.255 set allowaccess ping speed-test set egress-shaping-profile "profile_1" ... set interface "port1" next end 
```

# To configure the first spoke FortiGate (FGT_B) as a speed test client:

1. Configure system speed-test-schedule: 

The protocol mode is set to UDP. The custom controller port used for authentication is set to 6000, and the custom port used to run the speed tests is set to 7000. The shaping profile is set to remote. 

```txt
config system speed-test-schedule edit "spoke11-p1" set mode UDP set schedules "1" set dynamic-server enable set ctrl-port 6000 set server-port 7000 set update-shaper remote next end 
```

2. Configure a recurring schedule for the speed tests: 

Schedule 1 is set to start at 08:37 every day of the week. 

```txt
config firewall schedule recurring edit"1" set start 08:37 set day sunday monday tuesday wednesday thursday friday saturday next   
end 
```

# To configure the second spoke FortiGate (FGT_D) as a speed test client:

1. Configure a speed test schedule: 

The protocol mode is set to UDP. The custom controller port used for authentication is set to 6000, and the custom port used to run the speed tests is set to 7000. The shaping profile is set to remote. 

```txt
config system speed-test-schedule edit "spoke21-p1" set mode UDP set schedules "1" set dynamic-server enable set ctrl-port 6000 set server-port 7000 set update-shaper remote next end 
```

2. Configure a recurring schedule for the speed tests: 

Schedule 1 is set to start at 08:37 every day of the week. 

```txt
config firewall schedule recurring edit "1" set start 08:37 set day sunday monday tuesday wednesday thursday friday saturday next end 
```

# To view the speed test results:

1. After the speed test schedule runs, view the result on spoke FGT_B: 

On spoke FGT_B, authentication succeeds through port 6000, and the test runs on port 7000. 

UDP mode is used, and the test is successful. 

```markdown
# diagnose debug application speedtest -1   
......   
fcron_speedtest_ipsec_request_init()-464: root: spoke11-p1(spoke11-p1) id=003900d5 fd=24, init request=0.0.0.0:0 -> 10.10.15.253:6000, test=172.16.200.2:0 -> 172.16.200.1:7000: succeed.   
[speedtest(2181)] start uploading test.   
[speedtest(2181)] Connecting to host 172.16.200.1, port 7000   
[speedtest(2181)] [ 26] local 172.16.200.2 port 17553 connected to 172.16.200.1 port 7000   
[speedtest(2181)] [ ID] Interval Transfer Bitrate Total Datagrams   
[speedtest(2181)] [ 26] 0.00-1.00 sec 150 MBytes 1.26 Gbits/sec 107570 
```

```ini
[speedtest(2181)] [ 26] 1.00-2.00 sec 149 MBytes 1.25 Gbits/sec 107120   
[speedtest(2181)] [ 26] 2.00-3.00 sec 149 MBytes 1.25 Gbits/sec 107030   
[speedtest(2181)] [ 26] 3.00-4.00 sec 149 MBytes 1.25 Gbits/sec 107210   
[speedtest(2181)] [ 26] 4.00-5.00 sec 149 MBytes 1.25 Gbits/sec 107260   
[speedtest(2181)] [ ID] Interval Transfer Bitrate Jitter Lost/Total   
Datagrams   
[speedtest(2181)] [ 26] 0.00-5.00 sec 747 MBytes 1.25 Gbits/sec 0.000 ms 0/536190   
(0%) sender   
[speedtest(2181)] [ 26] 0.00-5.00 sec 271 MBytes 454 Mbits/sec 0.000 ms   
341627/535995 (64%) receiver   
[speedtest(2181)] client(sender): bytes_recv=283777280, bytes_sent=782837400, sender_   
time=5.000, recver_time=5.000   
[speedtest(2181)] client(sender): up_speed: 454 Mbits/sec   
[speedtest(2181)]   
[speedtest(2181)] speed test Done..   
[speedtest(2181)] start downloading test..   
[speedtest(2181)] Connecting to host 172.16.200.1, port 7000   
[speedtest(2181)] Reverse mode, remote host 172.16.200.1 is sending   
[speedtest(2181)] [ 26] local 172.16.200.2 port 7998 connected to 172.16.200.1 port 7000   
[speedtest(2181)] [ ID] Interval Transfer Bitrate Jitter Lost/Total   
Datagrams   
[speedtest(2181)] [ 26] 0.00-1.00 sec 54.6 MBytes 458 Mbits/sec 0.007 ms 70745/109978   
(64%)   
[speedtest(2181)] [ 26] 1.00-2.00 sec 54.8 MBytes 460 Mbits/sec 0.008 ms 67547/106917   
(63%)   
[speedtest(2181)] [ 26] 2.00-3.00 sec 54.9 MBytes 460 Mbits/sec 0.010 ms 67543/106940   
(63%)   
[speedtest(2181)] [ 26] 3.00-4.00 sec 54.8 MBytes 460 Mbits/sec 0.006 ms 67636/107024   
(63%)   
[speedtest(2181)] [ 26] 4.00-5.00 sec 54.9 MBytes 460 Mbits/sec 0.004 ms 67421/106842   
(63%)   
[speedtest(2181)] [ ID] Interval Transfer Bitrate Jitter Lost/Total   
Datagrams   
[speedtest(2181)] [ 26] 0.00-5.00 sec 750 MBytes 1.26 Gbits/sec 0.000 ms 0/53854O   
(oo) sender   
[speedtest(2181)] [ 26] 0.00-5.0o sec 274 MBytes 46O Mbits/sec O.0o4 ms   
34O892/5377O1 (63%) receiver   
[speedtest(2181)] client(recver): bytes_recv=28734I14O, bytes_sent=7862684Oo, sender_   
time=5.0Oo, recver_time=5.ooi   
[speedtest(2181)] client(recver): down_speed: 46O Mbits/sec   
[speedtest(2181)]   
[speedtest(2181)] speed test Done..   
fcron_speedtest_notify_func(-) -1275: Speed test pid=2181 done   
fcron_speedtest_on_test_finish(-) -12lI: Test 39OoD5 for 'spokeI-I-p' succeed with up=454O43,   
down=459694   
fcron_speedtest_save_results(-) -I44: Write logs to disk: succ=I, fail=O   
fcron_speedtest_SYNC_results(-) -I I72: Sync cached results to secondary devices.. 
```

2. After the speed test schedule runs, view the result on the spoke FGT_D: 

On spoke FGT_D, authentication succeeds through port 6000, and the test runs on port 7000. UDP mode is used, and the test is successful. 

# diagnose debug application speedtest -1 

```txt
......  
fcron_speedtest_ipsec_request_init()-464: root: spoke21-p1(spoke21-p1) id=00380011 fd=25, init request=0.0.0.0:0 -> 10.10.15.253:6000, test=172.16.200.4:0 -> 172.16.200.1:7000: succeed. 
```

...... 

[speedtest(4309)] start uploading test. 

[speedtest(4309)] Connecting to host 172.16.200.1, port 7000 

[speedtest(4309)] [ 27] local 172.16.200.4 port 15349 connected to 172.16.200.1 port 7000 

[speedtest(4309)] [ ID] Interval Transfer Bitrate Total Datagrams 

[speedtest(4309)] [ 27] 0.00-1.00 sec 148 MBytes  1.24 Gbits/sec  105940 

[speedtest(4309)] [ 27] 1.00-2.00 sec 148 MBytes  1.24 Gbits/sec  105990 

[speedtest(4309)] [ 27] 2.00-3.00 sec 147 MBytes  1.24 Gbits/sec  105860 

[speedtest(4309)] [ 27] 3.00-4.00 sec 148 MBytes  1.24 Gbits/sec  105960 

[speedtest(4309)] [ 27] 4.00-5.00 sec 148 MBytes  1.24 Gbits/sec  106090 

[speedtest(4309)] [ ID] Interval Transfer Bitrate Jitter Lost/Total 

Datagrams 

[speedtest(4309)] [ 27] 0.00-5.00 sec 738 MBytes  1.24 Gbits/sec  0.000 ms  0/529840 

(0%)  sender 

[speedtest(4309)] [ 27] 0.00-5.00 sec 271 MBytes 454 Mbits/sec  0.000 ms 

335130/529650 (63%)  receiver 

[speedtest(4309)] client(sender): bytes_recv=283999200, bytes_sent $\mathbf { \sigma } =$ 773566400, sender_ 

time=5.000, recver_time $^ { = 5 }$ .000 

[speedtest(4309)] client(sender): up_speed:  454 Mbits/sec 

[speedtest(4309)] 

[speedtest(4309)] speed test Done. 

[speedtest(4309)] start downloading test. 

[speedtest(4309)] Connecting to host 172.16.200.1, port 7000 

[speedtest(4309)] Reverse mode, remote host 172.16.200.1 is sending 

[speedtest(4309)] [ 27] local 172.16.200.4 port 19586 connected to 172.16.200.1 port 7000 

[speedtest(4309)] [ ID] Interval Transfer Bitrate Jitter Lost/Total 

Datagrams 

[speedtest(4309)] [ 27] 0.00-1.00 sec 56.1 MBytes 471 Mbits/sec  0.005 ms 70258/110574 (64%) 

[speedtest(4309)] [ 27] 1.00-2.00 sec 56.0 MBytes 470 Mbits/sec 0.006 ms 66496/106740 $( 6 2 \% )$ 

[speedtest(4309)] [ 27] 2.00-3.00 sec 56.0 MBytes 470 Mbits/sec 0.005 ms 66481/106736 (62%) 

[speedtest(4309)] [ 27] 3.00-4.00 sec 56.1 MBytes 471 Mbits/sec  0.007 ms 66403/106690 (62%) 

[speedtest(4309)] [ 27] 4.00-5.00 sec 56.3 MBytes 473 Mbits/sec 0.008 ms 65991/106454 (62%) 

[speedtest(4309)] [ ID] Interval Transfer Bitrate Jitter Lost/Total 

Datagrams 

[speedtest(4309)] [ 27] 0.00-5.00 sec 749 MBytes  1.26 Gbits/sec  0.000 ms  0/538110 

(0%)  sender 

[speedtest(4309)] [ 27] 0.00-5.00 sec 281 MBytes 471 Mbits/sec  0.008 ms 335629/537194 (62%)  receiver 

[speedtest(4309)] client(recver): bytes_recv=294284900, bytes_sent $\mathbf { \sigma } =$ 785640600, sender_ time=5.000, recver_time $^ { = 5 }$ .001 

[speedtest(4309)] client(recver): down_speed:  471 Mbits/sec 

[speedtest(4309)] 

```txt
[speedtest(4309)] speed test Done.  
fcron_speedtest_notify_func()-1275: Speed test pid=4309 done  
fcron_speedtest_on_test_finish()-1211: Test 380011 for 'spoke21-p1' succeed with up=454398, down=470794  
fcron_speedtest_save_results()-1144: Write logs to disk: succ=1, fail=0  
fcron_speedtest_SYNC_results()-1172: Sync cached results to secondary devices. 
```

3. After the speed test schedule runs, view the result on the hub (FGT_A): 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/bd806b7ad3049bc9de74c08cadb85642d49c3c84f677a174e41a698b6a14cce0.jpg)


The server side uses speedtestd, while the client side uses speedtest. 

The speed test results are applied on hub-phase1_0 and hub_phase1_1 as egress traffic shaping. 

```txt
diagnose debug application speedtestd -1   
[speedtest(2771)] [ 7] local 172.16.200.1 port 7000 connected to 172.16.200.2 port 17553   
[speedtest(2771)] [ 7] local 172.16.200.1 port 7000 connected to 172.16.200.2 port 7998   
[sptestd::ctrl(0377):root] set shaper: if=hub-phase1, tun=hub-phase1_0, sp=profile_1, bw=459745   
[speedtest(2771)] [ 7] local 172.16.200.1 port 7000 connected to 172.16.200.4 port 15349   
[speedtest(2771)] [ 7] local 172.16.200.1 port 7000 connected to 172.16.200.4 port 19586   
[sptestd::ctrl(0377):root] set shaper: if=hub-phase1, tun=hub-phase1_1, sp=profile_1, bw=470855 
```

4. Verify the result is cached on the spokes. 

l On FGT_B, the speed test results are cached: 

```txt
# diagnose test application forticron 10
Speed test results:
1: vdom=root, phase1intf=spoke11-p1, peer-id='172.16.200.1', up=454043, dw=459694, time=12/13 12:32:19 
```

l On FGT_D, the speed test results are cached: 

```markdown
# diagnose test application forticron 10
Speed test results:
1: vdom=root, phase1intf=spoke21-p1, peer-id='172.16.200.1', up=454398, dw=470794, time=12/12 16:33:18 
```

5. On the hub (FGT_A), verify the speed test results are applied to the hub's IPsec tunnels as egress traffic shaping: 

On hub-phase1_0 and hub-phase1_1, the correct traffic control is displayed. 

# diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
name=hub-phase1_0 ver=2 serial=16 172.16.200.1:0->172.16.200.2:0 tun_id=10.10.15.1 tun_ id6=2000:10:10:15::1 dst_mtu=1500 dpd-link=on weight=1   
bound_if=11 lgwy-static/1 tun=intf mode=dial_inst/3 encaps=none/74408 options[122a8]=npu rgwy- chg frag-rfc run_state $\equiv 0$ role $\equiv$ primary acceptTraffic $| = 1$ overlay_id $| = 10$ parent=hub-phase1 index $\equiv 0$ egress traffic control:   
bandwidth=459745(kbps) lock_hit $\equiv 0$ default_class $\equiv 2$ n.active_class $\equiv 3$ <class-id=2 allocated-bandwidth=45974(kbps) guaranteed-bandwidth=45974   
(kbps) max-bandwidth=45974(kbps) current-bandwidth $\equiv 0$ (kbps) priority $=$ lowforwarded_bytes $= 86K$ dropped_packets $= 0$ dropped_bytes $= 0$ <class-id=3 allocated-bandwidth=137923(kbps) guaranteed-bandwidth=137923   
(kbps) max-bandwidth=183897(kbps) current-bandwidth $\equiv 0$ (kbps) priority $=$ mediumforwarded_bytes $= 0$ dropped_packets $= 0$ dropped_bytes $= 0$ <class-id=4 allocated-bandwidth=275846(kbps) guaranteed-bandwidth=91948   
(kbps) max-bandwidth=275846(kbps) current-bandwidth $\equiv 0$ (kbps) priority $=$ highforwarded_bytes $= 0$ dropped_packets $= 0$ dropped_bytes $= 0$ name=hub-phase1_1 ver=2 serial=17 172.16.200.1:0->172.16.200.4:0 tun_id=10.10.15.2 tun_ id6=2000:10:10:15::2 dst_mtu=1500 dpd-link $\equiv$ on weight $\equiv 1$ bound_if=11 lgwy-static/1 tun=intf mode=dial_inst/3 encaps $\equiv$ none/74408 options[122a8]=npu rgwy- chg frag-rfc run_state $\equiv 0$ role $\equiv$ primary acceptTraffic $\equiv 1$ overlay_id $| = 10$ parent=hub-phase1 index $\equiv 1$ egress traffic control:   
bandwidth=470855(kbps) lock_hit $\equiv 0$ default_class $\equiv 2$ n.active_class $\equiv 3$ <class-id=2 allocated-bandwidth=47085(kbps) guaranteed-bandwidth=47085   
(kbps) max-bandwidth=47085(kbps) current-bandwidth $\equiv 0$ (kbps) priority $=$ lowforwarded_bytes $= 81K$ dropped_packets $= 0$ dropped_bytes $= 0$ <class-id=3 allocated-bandwidth=141256(kbps) guaranteed-bandwidth=141256   
(kbps) max-bandwidth=188341(kbps) current-bandwidth $\equiv 0$ (kbps) priority $=$ mediumforwarded_bytes $= 0$ dropped_packets $= 0$ dropped_bytes $= 0$ <class-id=4 allocated-bandwidth=282512(kbps) guaranteed-bandwidth $\equiv 94170$ (kbps) max-bandwidth=282512(kbps) current-bandwidth $\equiv 0$ (kbps) priority $=$ highforwarded_bytes $= 0$ 

# Hub learns egress shaping value from spoke over IKE

With peer egress shaping for IPsec tunnels enabled, IKE bandwidth negotiation is used for traffic shaping. This configuration is useful for speed tests of large-scale SD-WAN deployments with thousands of sites using diverse connections (4G/5G, satellite, broadband). 

A static configuration of per-tunnel egress shaping values on spokes is automatically communicated to hubs during IKEv2 negotiation. The hub then immediately applies persistent policing based on these spokedefined values, ensuring consistent QoS without performance overhead for variable-connectivity scenarios. 

```txt
config vpn ipsec phase1-interface edit <tunnel_name> set ike-version 2 set peer-egress-shaping {enable | disable} set peer-egress-shaping-value <integer> next end 
```

# Command

# Description

peer-egress-shaping {enable disable} 

Enable/disable peer egress shaping. 

peer-egress-shaping-value <integer> 

Configure outbound bandwidth to use for peer egress shaping, in kbps (0 - 80000000, default $= 0$ ). 

# Example

In this hub and spoke example, a peer-egress-shaping-value is configured on the spoke, and the hub learns the value through IKE negotiations. Subsequently, the hub applies the shaping value to its shaping profile, which enforces egress traffic policing on the overlay tunnel to the spoke. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/12eadb05d44f9009a2f007027dffa7951da0fdafe8b5c6081e65810f16183888.jpg)


The IP addresses are: 

<table><tr><td>FortiGate</td><td>Interface</td><td>IP Address</td></tr><tr><td rowspan="2">Spoke</td><td>Port2</td><td>10.1.100.1</td></tr><tr><td>Port1</td><td>172.16.200.1</td></tr><tr><td rowspan="2">Hub</td><td>Port1</td><td>172.16.200.4</td></tr><tr><td>Port2</td><td>192.168.5.4</td></tr></table>

The basic configuration steps are: 

1. Configure the hub: 

a. Configure IPsec VPN 

b. Configure a static route 

c. Configure firewall policies 

d. Configure the shaping class 

e. Configure the shaping profile 

f. Apply the shaping profile to the hub's tunnel interface 

2. Configure the spoke: 

a. Configure IPsec VPN 

b. Configure a static route 

c. Configure firewall policies 

# Configure the hub

# To configure IPsec VPN on the hub:

```txt
config vpn ipsec phase1-interface edit "tospokes" set type dynamic set interface "port1" set IKE-version 2 set peertype any set net-device disable set peer-egress-shaping enable set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set dpd on-idle set npu-offload disable set auto-discovery-sender enable set transport auto set ipv4-start-ip 100.100.100.10 set ipv4-end-ip 100.100.100.20 set ipv4-netmask 255.255.255.0 set psksecret \*\*\*\*\* set dpd-retryinterval 60 next end config vpn ipsec phase2-interface edit "tospokes" set phase1name "tospokes" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

# To configure a static route on the hub:

```txt
config router static edit 1 set device "tospokes" next end 
```

# To configure firewall policies on the hub:

```tcl
config firewall policy  
edit 1  
set srcinf "port2"  
set dstinf "tospokes"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set srcinf "tospokes"  
set dstinf "port2"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
end 
```

# To configure the shaping class on the hub:

```txt
config firewalltraffic-classedit2setclass-name"class_id_2"nextend 
```

# To configure the shaping profile on the hub:

```txt
config firewallshaping-profile edit"hub_spoke" set type policing set default-class-id 2 config shaping-entries edit1 set class-id 2 set guaranteed-bandwidth-percentage 100 set maximum-bandwidth-percentage 100 
```

```txt
next end next end 
```

To apply the shaping profile to the hub's tunnel interface: 

```txt
config system interface edit "tospokes" set egress-shaping-profile "hub_spoke" set outbandwidth 0 next end 
```

When configuring egress shaping on a tunnel interface, do not manually set the outbandwidth value. It is dynamically obtained from the PEER_EGRESS_SHAPING_VALUE for each tunnel and should be left at its default value of 0. 

# Configure the spoke

To configure IPsec VPN on the spoke: 

```typescript
config vpn ipsec phase1-interface edit "tohub-d" set interface "port1" set ike-version 2 set peertype any set net-device disable set peer-egress-shaping enable set peer-egress-shaping-value 500 set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set auto-discovery-receiver enable set auto-discovery-shortcuts dependent set transport auto set remote-gw 172.16.200.4 set psksecret \*\*\*\*\* next end config vpn ipsec phase2-interface edit "tohub-d" set phase1name "tohub-d" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

# To configure a static route on the spoke:

```txt
config router static edit 1 set device "tohub-d" next end 
```

# To configure firewall policies on the spoke:

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "tohub-d"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set srcintf "tohub-d"  
set dstintf "port2"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
end 
```

# Verification

1. Verify that traffic can be sent from Site A to Site B: 

```txt
# ping 192.168.5.55  
Pinging 192.168.5.55 with 32 bytes of data:  
Reply from 192.168.5.55: bytes=32 time=2ms TTL=62  
Reply from 192.168.5.55: bytes=32 time=2ms TTL=62  
Reply from 192.168.5.55: bytes=32 time=1ms TTL=62  
Reply from 192.168.5.55: bytes=32 time<1ms TTL=62  
Ping statistics for 192.168.5.55:  
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),  
Approximate round trip times in milli-seconds:  
    Minimum = 0ms, Maximum = 2ms, Average = 1ms 
```

2. Check the hub tunnel shaping: 

```txt
# diagnose vpn tunnel list | grep -A 5 "egress traffic control"  
egress traffic control: 
```

```txt
bandwidth=500(kbps) lock_hit=0 default_class=2 n.active_class=1  
class-id=2 allocated-bandwidth=500(kbps) guaranteed-bandwidth=500(kbps)  
max-bandwidth=500(kbps) current-bandwidth=1(kbps)  
priority=high forwarded_bytes=1512  
dropped_packets=0 dropped_bytes=0 
```

3. Confirm IKE negotiation on the hub: 

# diagnose debug application ike -1  
ike V=root:0:ac59d6f4e4dc005e/000000000000000:6: responder received SA_INIT msg  
ike V=root:0:ac59d6f4e4dc005e/000000000000000:6: received notify type NAT_DETECTION_SOURCE_IP  
ike V=root:0:ac59d6f4e4dc005e/000000000000000:6: received notify type NAT_DETECTION_  
DESTINATION_IP  
ike V=root:0:ac59d6f4e4dc005e/000000000000000:6: received notify type FRAGMENTATIONSupported  
ike V=root:0:ac59d6f4e4dc005e/000000000000000:6: received notify type AUTO_DISCOVERY RECEIVER  
ike V=root:0:ac59d6f4e4dc005e/000000000000000:6: received notify type PEER_EGRESS_SHAPING  
ike V=root:0:ac59d6f4e4dc005e/000000000000000:6: incoming proposal:  
ike V=root:0:ac59d6f4e4dc005e/000000000000000:6: proposal id = 1:  
...  
ike V=root:0:tospokes:6: processing notify type NAT_DETECTION_SOURCE_IP  
ike V=root:0:tospokes:6: processing NAT-D payload  
ike V=root:0:tospokes:6: NAT not detected  
ike V=root:0:tospokes:6: process NAT-D ike V=root: $^{\circ}o$ :tospokes:6: processing notify type type NAT_  
DETECTION_DESTINATION_IP  
ike V=root: $^{\circ}o$ :tospokes:6: processing NAT-D payload  
ike V=root: $^{\circ}o$ :tospokes:6: NAT not detected ike V=root: $^{\circ}o$ :tospokes:6: process NAT-D  
ike V=root: $^{\circ}o$ :tospokes:6: processing notify type FRAGMENTATIONSupported  
ike V=root: $^{\circ}o$ :tospokes:6: processing notify type AUTO_DISCOVERY RECEIVER  
ike V=root: $^{\circ}o$ :tospokes:6: processing notify type PEER_EGRESS_SHAPING  
ike V=root: $^{\circ}o$ :tospokes:6: received peer egress shaping  
ike V=root: $^{\circ}o$ :tospokes:6: responder preparing SA_INIT msg  
...  
ike V=root: $^{\circ}o$ :tospokes:6: processing notify type INITIAL CONTACT  
ike V=root: $^{\circ}o$ :tospokes:6: processing notify typeMESSAGE_ID_SYNC_SUPPORTED  
ike V=root: $^{\circ}o$ :tospokes:6: processing notify type PEER_EGRESS_SHAPING_VALUE  
ike V=root: $^{\circ}o$ :tospokes:6: received peer egress shaping value=5Oo  
ike V=root: $^{\circ}o$ :tospokes:6: peer identifier IPV4_ADDR 172.16.2Oo.1  
ike V=root: $^{\circ}o$ :tospokes:6: revalidate gw ID  
ike V=root: $^{\circ}o$ :tospokes:6: gw validation OK 

4. Confirm IKE negotiation on the spoke: 

```txt
# diagnose debug application Ike -1  
ike V=root:0:tohub-d:3: processing notify type FRAGMENTATIONSupported  
ike V=root:0:tohub-d:3: processing notify type AUTO_DISCOVERY_SERVER  
ike V=root:0:tohub-d:3: processing notify type PEER_EGRESS_SHAPING  
ike V=root:0:tohub-d:3: received peer egress shaping  
ike V=root:0:tohub-d:3: incoming proposal: Ike V=root:0:tohub-d:3: proposal id = 1:  
...  
ike V=root:0:tohub-d:3: authentication succeeded  
ike V=root:0:tohub-d:3: processing notify typeMESSAGE_ID_SYNC_SUPPORTED 
```

```txt
ike V=root:0:tohub-d:3: processing notify type INTERFACE_ADDR4  
ike V=root:0:tohub-d:3: INTERFACE-ADDR4 100.100.100.4  
ike V=root:0:tohub-d:3: processing notify type PEER_EGRESS_SHAPING_VALUE  
ike V=root:0:tohub-d:3: received peer egress shaping value=0  
ike V=root:0:tohub-d:3: processing notify type ADVPN_EXT_IP4  
ike V=root:0:tohub-d:3: ext IP = 172.16.200.1 
```

# Spoke learns egress shaping value from other spoke over ADVPN shortcut

With peer egress shaping for IPsec tunnels enabled, IKE bandwidth negotiation is used for traffic shaping. This configuration is useful for speed tests of large-scale SD-WAN deployments with thousands of sites using diverse connections (4G/5G, satellite, broadband). 

ADVPN spoke-to-spoke shaping evaluates both the local and remote peers' egress shaping values and applies the lower of the two to optimize traffic flow. Additionally, this update enables the synchronization of the peer-egress-shaping-value during ADVPN shortcut reply messages sent to the shortcut initiator. Subsequently, during the regular IPsec negotiation, the initiator shares its shaping value with the responder, allowing shaping to be applied accordingly. 

```txt
config vpn ipsec phase1-interface edit <tunnel_name> set ike-version 2 set peer-egress-shaping {enable | disable} set peer-egress-shaping-value <integer> next end 
```

# Command

# Description

```txt
peer-egress-shaping{enable | disable}   
peer-egress-shaping-value <integer> 
```

Enable/disable peer egress shaping. 

Configure outbound bandwidth to use for peer egress shaping, in kbps (0 - 80000000, default $= 0$ ). 

# Example

This example shows the configuration of a hub with two spokes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/6ba921a07e7a14a7bed5fd02b87aef7dff0f80784441ff233992238b9b2086f5.jpg)


A peer-egress-shaping-value is configured on both Spoke 1 and Spoke 2, and the peer spoke learns the value through ADVPN's shortcut-reply. Subsequently, each spoke applies the egress bandwidth limit to their overlay tunnel. 

The IP addresses are as follows: 

<table><tr><td>FortiGate</td><td>Interface</td><td>IP adress</td></tr><tr><td>Spoke1</td><td>Port1</td><td>172.16.200.1</td></tr><tr><td>Spoke1 PC</td><td>Port2</td><td>10.1.100.1</td></tr><tr><td>Spoke2</td><td>Port1</td><td>172.16.200.3</td></tr><tr><td>Spoke2 PC</td><td>Port2</td><td>192.168.4.3</td></tr><tr><td>Hub</td><td>Port1</td><td>172.16.200.4</td></tr><tr><td>Hub PC</td><td>Port2</td><td>192.168.5.4</td></tr></table>

The configuration steps are: 

1. Configure the Hub: 

a. Configure the IPsec VPN 

b. Configure the static route 

c. Configure the firewall policies 

2. Configure Spoke1: 

a. Configure the IPsec VPN 

b. Configure the static route 

c. Configure the firewall policies 

d. Configure the shaping class 

e. Configure the shaping profile 

f. Apply shaping profile to Spoke1’s tunnel interface 

3. Configure Spoke2: 

a. Configure the IPsec VPN 

b. Configure the static route 

c. Configure the firewall policies 

d. Configure the shaping class 

e. Configure the shaping profile 

f. Apply shaping profile to Spoke2’s tunnel interface 

# To configure the hub:

# 1. Configure the IPsec VPN:

```txt
config vpn ipsec phase1-interface edit "tospokes" set type dynamic set interface "port1" set Ike-version 2 set peertype any set net-device disable set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set dpd on-idle set npu-offload disable set auto-discovery-sender enable set transport auto set ipv4-start-ip 100.100.100.10 set ipv4-end-ip 100.100.100.20 set ipv4-netmask 255.255.255.0 set psksecret \*\*\*\*\* set dpd-retryinterval 60 next end 
```

```txt
config vpn ipsec phase2-interface edit "tospokes" set phase1name "tospokes" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

# 2. Configure the static route:

```txt
config router static edit 1 set device "tospokes" next end 
```

# 3. Configure the firewall policies:

```txt
config firewall policy  
edit1 set srcintf"port2" set dstintf"tospokes" set action accept set srcaddr"all" set dstaddr"all" set schedule"always" set service "ALL" next  
edit2 set srcintf"tospokes" set dstintf"port2" set action accept set srcaddr"all" set dstaddr"all" set schedule"always" set service "ALL" next  
edit3 set srcintf"tospokes" set dstintf"tospokes" set action accept set srcaddr"all" set dstaddr"all" set schedule"always" set service "ALL" next  
end 
```

# To configure spoke1:

1. Configure the IPsec VPN: 

```batch
config vpn ipsec phase1-interface edit "tohub-d" set interface "port1" set ike-version 2 set peertype any set net-device disable set peer-egress-shaping enable set peer-egress-shaping-value 500 set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set auto-discovery-shortcuts enable set auto-discovery-receiver enable set transport auto set remote-gw 172.16.200.4 set psksecret \*\*\*\*\* 
```

```txt
next   
end   
config vpn_ipsec phase2-interface edit "tohub-d" set phase1name "tohub-d" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next   
end 
```

2. Configure the static route: 

```txt
config router static edit 1 set device "tohub-d" next end 
```

3. Configure the firewall policies: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "tohub-d"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set srcintf "tohub-d"  
set dstintf "port2"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
end 
```

4. Configure the shaping class: 

```txt
config firewalltraffic-classedit2setclass-name"class_id_2"nextend 
```

5. Configure the shaping profile: 

```txt
config firewallshaping-profile edit"spoke_spoke" set type policing set default-class-id 2 config shaping-entries edit1 set class-id 2 set guaranteed-bandwidth-percentage 100 set maximum-bandwidth-percentage 100 next end next end 
```

6. Apply shaping profile to Spoke1’s tunnel interface: 

```txt
config system interface edit "tospokes" set egress-shaping-profile "hub_spoke" next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/184ae8f57fdbfa2c13e7dc415fab0ee7ff0d0a5fbce153279877c922b6b072ec.jpg)


When configuring egress shaping on a tunnel interface, do not manually set the outbandwidth value. This value is dynamically obtained from the PEER_EGRESS_ SHAPING_VALUE for each tunnel and should be left at its default value of 0. 

# To configure spoke2:

1. Configure the IPsec VPN: 

```txt
config vpn ipsec phase1-interface edit "tohub-d" set interface "port1" set ike-version 2 set peertype any set net-device disable set peer-egress-shaping enable set peer-egress-shaping-value 500 set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set auto-discovery-receiver enable set auto-discovery-shortcuts dependent set transport auto set remote-gw 172.16.200.4 set psksecret \*\*\*\*\* next end 
```

```txt
config vpn ipsec phase2-interface edit "tohub-d" set phase1name "tohub-d" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

2. Configure the static route: 

```txt
config router static edit 1 set device "tohub-d" next end 
```

3. Configure the firewall policies: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "tohub-d"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set srcintf "tohub-d"  
set dstintf "port2"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
end 
```

4. Configure the shaping class: 

```txt
config firewalltraffic-classedit2setclass-name"class_id_2"nextend 
```

5. Configure the shaping profile: 

```txt
config firewallshaping-profileedit"spoke_spoke" 
```

```txt
set type policing  
set default-class-id 2  
config shaping-entries  
edit 1  
    set class-id 2  
    set guaranteed-bandwidth-percentage 100  
    set maximum-bandwidth-percentage 100  
    next  
end  
next  
end 
```

6. Apply shaping profile to Spoke2’s tunnel interface: 

```txt
config system interface edit "tospokes" set egress-shaping-profile "hub_spoke" next end 
```

# To verify the configuration:

1. Verify that traffic can be send from Spoke1 to Spoke2: 

```txt
# ping 192.168.4.3  
Pinging 192.168.4.3 with 32 bytes of data:  
Reply from 192.168.4.3: bytes=32 time=2ms TTL=62  
Reply from 192.168.4.3: bytes=32 time=2ms TTL=62  
Reply from 192.168.4.3: bytes=32 time=1ms TTL=62  
Reply from 192.168.4.3: bytes=32 time<1ms TTL=62  
Ping statistics for 192.168.4.3:  
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),  
Approximate round trip times in milli-seconds:  
    Minimum = 0ms, Maximum = 2ms, Average = 1ms 
```

2. Check Spoke1 tunnel shaping: 

```txt
# diagnose vpn tunnel list | grep -A 5 "egress traffic control"  
egress traffic control:  
bandwidth=500(kbps) lock_hit=1 default_class=2 n.active_class=1  
class-id=2 allocated-bandwidth=500(kbps) guaranteed-bandwidth=500(kbps)  
max-bandwidth=500(kbps) current-bandwidth=1(kbps)  
priority=high forwarded_bytes=84  
dropped_packets=0 dropped_bytes=0 
```

3. Check Spoke2 tunnel shaping: 

```txt
# diagnose vpn tunnel list | grep -A 5 "egress traffic control"  
egress traffic control:  
    bandwidth=500(kbps) lock_hit=0 default_class=2 n.active_class=1  
    class-id=2 allocated-bandwidth=500(kbps) guaranteed-bandwidth=500(kbps) 
```

```python
max-bandwidth=500(kbps) current-bandwidth=1(kbps)  
priority=high forwarded_bytes=824  
dropped_packets=0 dropped_bytes=0 
```


4. Confirm IKE negotiation on Spoke1:


```txt
# diagnose debug application ike -1  
ike V=root:0:tohub-d:7: received informational request  
ike V=root:0:tohub-d:7: processing notify type SHORTCUT_REPLY  
ike V=root:0:tohub-d: recv shortcut-reply 3150081142027665143  
6cb78f05ef0079bc/11b6b9160e729839 172.16.200.3 to 10.1.100.11 0 psk 64 ppk 0 ver 2 mode 0 ext-mapping 172.16.200.3:0, network-id 0/0 shaping=500  
ike V=root:0:tohub-d: iif 48 192.168.4.33->10.1.100.11 0 route lookup oif 8 port2 gwy 0.0.0.0  
ike V=root:0:tohub-d: shortcut-reply received from 172.16.200.3:500, local-nat=no, peer-nat=no  
ike V=root:0:tohub-d: tohub-d: created connection: 0x55c5c21d3860 7 172.16.200.1- >172.16.200.3:500. Ike V=root:0:tohub-d: adding new dynamic tunnel for 172.16.200.3:500  
ike V=root:0:tohub-d_0: tunnel created tun_id 172.16.200.3/:::172.16.200.3 remote_location  
0.0.0.0  
ike V=root:0:tohub-d_0: added new dynamic tunnel for 172.16.200.3:500  
ike V=root:0:tohub-d_0: shortcut selector added new 1 a203  
...  
ike V=root:0:tohub-d_0:10: initiator received AUTH msg  
ike V=root:0:tohub-d_0:10: peer identifier IPV4_ADDR 172.16.200.3  
ike V=root:0:tohub-d_0:10: auth verify done  
ike V=root:0:tohub-d_0:10: initiator AUTH continuation  
ike V=root:0:tohub-d_0:10: authentication succeeded  
ike V=root:0:tohub-d_0:10: processing notify typeMESSAGE_ID_SYNCSupported  
ike V=root:0:tohub-d_0:10: processing notify type INTERFACE_ADDR4  
ike V=root:0:tohub-d_0:10: INTERFACE-ADDR4 100.100.100.11  
ike V=root:0:tohub-d_0:10: processing notify type PEER_EGRESS_SHAPING_VALUE  
ike V=root:0:tohub-d_0:10: received peer egress shaping value=500  
ike V=root:0:tohub-d_0:10: established IKE SA 6cb78f05ef0079bc/11b6b9160e729839  
ike V=root:0:tohub-d_0:10: auto-discovery receiver  
ike V=root:0:tohub-d_0:10: auto-discovery 2  
ike V=root:0:tohub-d_0:10: check peer route: if_addr4_rcvd=1, if_addr6_rcvd=0, mode_cfg=0  
ike V=root:0:tohub-d_0:10: update peer route 0.0.0.0 -> 100.100.100.11  
ike V=root:0:tohub-d_0: add peer static route 100.100.100.11 via 172.16.200.3 dev tohub-d_0  
ike V=root:0:tohub-d: schedule auto-negotiate  
... 
```


5. Confirm IKE negotiation on Spoke2:


```dockerfile
# diagnose debug application ike -1  
ike V=root:0:tohub-d:7: processing notify type SHORTCUT_QUERY  
ike V=root:0:tohub-d: recv shortcut-query 3150081142027665143  
6cb78f05ef0079bc/0000000000000000 172.16.200.1 10.1.100.11:2048->192.168.4.33:0 0 psk 64 ppk 0  
ttl 31 nat 0 ver 2 mode 0 network-id 0 ike V=root:0:tohub-d: iif 46 10.1.100.11->192.168.4.33  
0 route lookup oif 8 port2 gwy 0.0.0.0 ike V=root:0:tohub-d: shortcut-query received from  
172.16.200.1:500, local-nat=no, peer-nat=no  
ike 0:6cb78f05ef0079bc/11b6b9160e729839:8: out FF  
ike V=root:0:ff0000000000000/21000000000000: f32a0000:8: sent  
IKE msg (keepalive): 172.16.200.3:500->172.16.200.1:500, len=1, vrf=0, 
```

```txt
id=ff000000000000/21000000000000: f32a0000, oif=7  
ike V=root:0: tohub-d: send vwl advpn-info request (0x763f04e2) for intf tohub-d ike  
V=root:0: tohub-d: send vwl request error: No such file or directory  
ike V=root:0: tohub-d: send shortcut-reply 3150081142027665143  
6cb78f05ef0079bc/11b6b9160e729839 172.16.200.3 to 10.1.100.11 0 psk 64 ppp 0 ver 2 mode 0 network-id 0/0 shaping=500  
...  
ike V=root:0: tohub-d:8: responder received AUTH msg  
ike V=root:0: tohub-d:8: processing notify type INITIAL CONTACT  
ike V=root:0: tohub-d:8: processing notify type INTERFACE_ADDR4  
ike V=root:0: tohub-d:8: INTERFACE-ADDR4 100.100.100.10  
ike V=root:0: tohub-d:8: processing notify typeMESSAGE_ID_SYNCSupported  
ike V=root:0: tohub-d:8: processing notify type PEER_EGRESS_SHAPING_VALUE  
ike V=root:0: tohub-d:8: received peer egress shaping value=500  
ike V=root:0: tohub-d:8: peer identifier IPV4_ADDR 172.16.200.1  
ike V=root:0: tohub-d:8: auth verify done  
ike V=root:0: tohub-d:8: responder AUTH continuation  
ike V=root:0: tohub-d:8: authentication succeeded  
ike V=root:0: tohub-d:8: responder creating new child 
```

# Speed test usage

# Using speed test results with SD-WAN

The interface speed test can be used to populate the bandwidth values based on the results. 

# To manually configure the upstream and downstream interface bandwidth values in the GUI:

1. Go to Network $>$ Interfaces. 

2. Edit a WAN interface. 

3. Input the results from the speed test in the Estimated bandwidth section, specifically into the appropriate kbps Upstream or kbps Downstream fields. 

4. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/f16640b5eebe826432de5fe4e998272d3ae3a2ce470338724d042eeb5036d5a8.jpg)


Alternatively, use the GUI speed test on page 1159 to add the speed test results to the interface's estimated bandwidth with one click. 

# To manually configure the upstream and downstream interface bandwidth values in the CLI:

```txt
config system interface  
edit <interface>  
set estimated-upstream-bandwidth <speed in kbps>  
set estimated-downstream-bandwidth <speed in kbps>  
next  
end 
```

The populated bandwidth values can be employed in conjunction with various WAN intelligence strategies such as load balancing without SLA targets, load balancing with SLA targets, and best quality. These strategies are used to select an SD-WAN interface in SD-WAN service rules. 

# Example

In this example, SD-WAN interfaces, wan1 and wan2, are connected to two different internet service providers (ISPs), both providing access to the public internet. The preference is for Gmail services to use the link with the highest bandwidth. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/e5080dd1680b9d72e48c5ad01cbfe0dc269932c86be9cfdd1a1db97e768118ae.jpg)


# To apply speed test results to a best quality SD-WAN rule:

1. Run theGUI speed test on page 1159 on wan1 and wan2: 

a. When the test is complete, click OK in the Confirm pane to apply the results to the estimated bandwidth. 

2. Add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 958 for more information. 

3. Configure the health check: 

a. Go to Network $>$ SD-WAN, select the Performance SLAs tab, and click Create New. 

b. Enter a name for the performance SLA, such as google, and set the Server to google.com. See Health checks for more information. 

c. Click OK. 

4. Configure an SD-WAN rule to use best quality with bandwidth set as the quality criteria: 

a. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

b. Enter a name for the rule, such as gmail. 

c. Configure the following settings: 

<table><tr><td>Internet service</td><td>Google-Gmail</td></tr><tr><td>Interface selection strategy</td><td>Best quality</td></tr><tr><td>Interface preference</td><td>wan1 and wan2</td></tr><tr><td>Measured SLA</td><td>google</td></tr><tr><td>Quality criteria</td><td>Bandwidth</td></tr></table>

d. Click OK. 

5. Verify that the Estimated bandwidth values are used to select an SD-WAN interface in SD-WAN service rules. 

a. Verify the health check status: 

```txt
# diagnose sys sdwan health-check status
Health Check google):
Seq(1 wan1): state(alive), packet-loss(0.000%) latency(4.996), jitter(0.824), mos(4.401), bandwidth-up(414400), bandwidth-dw(405115), bandwidth-bi(819515) sla_map=0x0
Seq(2 wan2): state(alive), packet-loss(0.000%) latency(4.634), jitter(0.340), mos(4.402), bandwidth-up(443975), bandwidth-dw(699264), bandwidth-bi(1143239) sla_map=0x0 
```

b. Verify the service rule 1 diagnostics: 

# diagnose sys sdwan service4 1   
Service(1): Address Mode(IPV4) flags $= 0x4200$ use-shortcut-sla use-shortcut Tie break:cfg Gen(1),TOS $(0\text{x} 0 / 0\times 0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(priority),linkcost-factor(bibandwidth), link-cost-threshold(10), health-check google) Members(2): 1:Seq_num(2 wan2 virtual-wan-link), alive,bandwidth:1143239Kbps, selected 2:Seq_num(1 wan1 virtual-wan-link), alive,bandwidth:819506Kbps, selected Internet Service(1):Google-Gmail(65646,0,0,0,0) 

Since wan2 has superior bandwidth, SD-WAN will prioritize Seq_num(2) over Seq_num(1), and wan2 will be utilized to route Gmail traffic. The bandwidth is automatically determined by the Estimated bandwidth values, which were populated by running a speed test in the GUI. 

# Using speed test results with traffic shaping

The interface speed test can be used to populate the bandwidth values based on the results. 

# To configure the outbandwidth value in the GUI:

1. Go to Network $>$ Interfaces. 

2. Edit an interface. 

3. In the Traffic Shaping section, enable Outbound bandwidth and enter the result obtained from the speed test’s uploading mode. 

4. Click OK. 

# To configure the outbandwidth and inbandwidth values in the CLI:

```txt
config system interface  
edit <interface>  
set outbandwidth <speed_in_kbps>  
set inbandwidth <speed_in_kbps>  
next  
end 
```

The populated bandwidth values can be used in conjunction with either an egress or ingress traffic shaping profile. 

# Speed test examples

This topic includes examples that show various tests based on different modes (auto, TCP, UDP), latency thresholds, and test servers. Some test protocols and servers are manually configured, while others are chosen by the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/f60c7ff7b5c003bc2ebf68a7e16584ebe7a04548460b2e2d71d2e174970a668f.jpg)


These examples assume the FortiGate is connected to the internet, has a valid SD-WAN Underlay and Application Monitoring license, and has downloaded the server list of speed tests from FortiCloud. See CLI speed test on page 1158 for more information. 

l Example 1: executing a speed test without specifying the interface, server, and mode 

l Example 2: executing a speed test with a lower latency threshold setting 

l Example 3: executing the speed test with diagnose netlink interface speed-test 

l Example 4: executing the speed test according to the schedule 

l Example 5: executing multiple speed tests with TCP and UDP connections 

l Example 6: executing a manual speed test for debugging 

# Example 1: executing a speed test without specifying the interface, server, and mode

Geographically, the Vancouver server (154.52.20.6) has the smallest latency (around 7 ms) to FGT_A, so it will be automatically selected for the speed test because the latency 7 ms to 154.52.20.6 is less than the default latency-threshold of 60 ms. Meanwhile, four TCP connections will be initiated to perform the test since the default multiple-tcp-stream is 4. 

# To execute the speed test without specifying parameters:

1. Configure the speed test settings: 

```txt
config system speed-test-setting set latency-threshold 60 set multiple-tcp-stream 4 end 
```

2. Execute a ping to the closest test server, 154.52.20.6, to learn the latency for the connection: 

```txt
execute ping 154.52.20.6  
PING 154.52.20.6 (154.52.20.6): 56 data bytes 
```

64 bytes from 154.52.20.6: icmp_seq=0 ttl=50 time=7.5 ms  
64 bytes from 154.52.20.6: icmp_seq=1 ttl=50 time=7.2 ms  
64 bytes from 154.52.20.6: icmp_seq=2 ttl=50 time=7.1 ms  
64 bytes from 154.52.20.6: icmp_seq=3 ttl=50 time=7.1 ms  
64 bytes from 154.52.20.6: icmp_seq=4 ttl=50 time=9.1 ms  
--- 154.52.20.6 ping statistics ---  
5 packets transmitted, 5 packets received, $0\%$ packet loss  
round-trip min/avg/max = 7.1/7.6/9.1 ms 

3. Run the speed test with no parameters: 

```txt
execute speed-test   
Initializing speed test.   
current vdom=root   
Run in uploading mode.   
Connecting to host 154.52.20.6, port 5203   
[7] local 172.16.200.1 port 21219 connected to 154.52.20.6 port 5203   
[9] local 172.16.200.1 port 21220 connected to 154.52.20.6 port 5203   
[11] local 172.16.200.1 port 21221 connected to 154.52.20.6 port 5203   
[13] local 172.16.200.1 port 21222 connected to 154.52.20.6 port 5203   
[ ID] Interval Transfer Bitrate Retr Cwnd   
[7] 0.00-1.00 sec 22.4 MBytes 188 Mbits/sec 17 140 KBytes   
[9] 0.00-1.00 sec 9.71 MBytes 81.4 Mbits/sec 6 73.5 KBytes   
[11] 0.00-1.00 sec 18.5 MBytes 155 Mbits/sec 12 117 KBytes   
...   
[SUM] 0.00-5.02 sec 321 MBytes 536 Mbits/sec receiver   
speed test Done..   
Run in reverse downloading mode..   
Connecting to host 154.52.20.6, port 5203   
Reverse mode, remote host 154.52.20.6 is sending   
[7] local 172.16.200.1 port 21228 connected to 154.52.20.6 port 5203   
[11] local 172.16.200.1 port 21229 connected to 154.52.20.6 port 5203   
...   
[SUM] 0.00-5.00 sec 331 MBytes 555 Mbits/sec receiver   
speed test Done.. 
```

The tested upload/download speed for port1 is 536 Mbps/555 Mbps when connecting to the closest server with four TCP connections. 

# Example 2: executing a speed test with a lower latency threshold setting

The latency-threshold setting is changed to 5 ms, which is less than the latency 7 ms to 154.52.20.6. When executing the speed test, one UDP connection will be initiated as expected. 

# To execute the speed test with a lower latency threshold setting:

# 1. Edit the speed test settings:

```txt
config system speed-test-setting set latency-threshold 5 end 
```

# 2. Run the speed test:

```txt
execute speed-test Speed test quota for 7/19 is 4 current vdom=root Run in uploading mode. Connecting to host 154.52.20.6, port 5202 [7] local 172.16.200.1 port 5315 connected to 154.52.20.6 port 5202 [ID] Interval Transfer Bitrate Total Datagrams [7] 0.00-1.00 sec 111 MBytes 931 Mbits/sec 80337 [7] 1.00-2.00 sec 111 MBytes 932 Mbits/sec 80476 [7] 2.00-3.00 sec 111 MBytes 932 Mbits/sec 80451 [7] 3.00-4.00 sec 111 MBytes 932 Mbits/sec 80460 [7] 4.00-5.00 sec 111 MBytes 934 Mbits/sec 80640 [ID] Interval Transfer Bitrate Jitter Lost/Total Datagrams [7] 0.00-5.00 sec 556 MBytes 932 Mbits/sec 0.000 ms 0/402364 (0%) sender [7] 0.00-5.04 sec 550 MBytes 917 Mbits/sec 0.017 ms 3787/402339 (0.94%) receiver speed test Done. Run in reverse downloading mode. Connecting to host 154.52.20.6, port 5202 Reverse mode, remote host 154.52.20.6 is sending [7] local 172.16.200.1 port 19940 connected to 154.52.20.6 port 5202 [ID] Interval Transfer Bitrate Jitter Lost/Total Datagrams [7] 0.00-1.00 sec 72.4 MBytes 607 Mbits/sec 0.013 ms 59813/112240 (53%) [7] 1.00-2.00 sec 70.9 MBytes 595 Mbits/sec 0.015 ms 58130/109486 (53%) [7] 2.00-3.00 sec 69.2 MBytes 581 Mbits/sec 0.012 ms 60192/110329 (55%) [7] 3.00-4.00 sec 71.3 MBytes 598 Mbits/sec 0.012 ms 58107/109710 (53%) [7] 4.00-5.00 sec 71.1 MBytes 596 Mbits/sec 0.014 ms 58786/110260 (53%) [ID] Interval Transfer Bitrate Jitter Lost/Total Datagrams [7] 0.00-5.04 sec 764 MBytes 1.27 Gbits/sec 0.000 ms 0/553023 (0%) sender [SUM] 0.0-5.0 sec 2 datagrams received out-of-order [7] 0.00-5.00 sec 355 MBytes 595 Mbits/sec 0.014 ms 295028/552025 (53%) receiver speed test Done. 
```

The tested upload/download speed for port1 is 917 Mbps/595 Mbps when connecting to the closest server with one UDP connection. 

# Example 3: executing the speed test with diagnose netlink interface speed-test

After running this diagnose command, the results are recorded in the interface settings for reference as measured-upstream-bandwidth and measured-downstream-bandwidth. 

# To execute the speed test:

```txt
diagnose netlink interface speed-test port1 FTNT_CA_Vancouver TCP speed-test test ID is b0066 
```

# To view the interface settings:

```txt
show system interface port1   
config system interface edit "port1" set measured-upstream-bandwidth 735682 set measured-downstream-bandwidth 746573 set bandwidth-measure-time 1689811319 next   
end 
```

# Example 4: executing the speed test according to the schedule

In this example, a speed test is configure to occur within a three hour window, with a specific server group selected to prioritize that server (the default is FTNT_Auto). A retry mechanism is configured for failed speed tests, and minimum in and out bandwidths are specified for the speed test results. The results of the speed test are then applied to the in and out bandwidths in memory so that QoS can use them. 

# To execute the speed test according to the schedule:

1. Configure the recurring schedule: 

```txt
config firewall schedule recurring edit"speedtest_recurring" set start 17:07 set day sunday monday tuesday wednesday thursday friday saturday set label-day midday next   
end 
```

Midday is configured as the three hour window to run the speed test. The test will be initiated between 10 AM and 1 PM. 

2. Configure the speed test schedule: 

```batch
config system speed-test-schedule edit "port1" set server-name "FTNT_CA_Burnaby" set schedules "speedtest_recurring" set retries 2 set retry-pause 60 set update-interface-shaping enable set update-inbandwidth-minimum 80000 
```

```txt
setupdate-outbandwidth-minimum400000 next end 
```

The speed test server FTNT_CA_Burnaby is configured as the first server that the speed test will be performed against. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/24e83a3c-97cb-4e0d-9ee9-475bb78bccf2/3c083cc0271c3d182cd4f01059d3ea7aeebee610db4e6a1810454573c7351c3b.jpg)


Use the diagnose test app forticron 9 command to display the list of speedtest servers and the order in which they will be tested. 

The speed test will attempt 2 connections (retries), then wait 60 seconds (retry-pause). This repeats 3 times for a total of 6 connection attempts. If all 6 connections fail, select the next server from the list and repeat the 6 attempts, then continue to the next server if that server fails all tests. 

3. Check the results of the speed test applied to the interface: 

```txt
show sys interface port1   
config system interface edit "port1" set measured-upstream-bandwidth 425252 set measured-downstream-bandwidth 97319 set bandwidth-measure-time 1689811759 next   
end 
```

The interface reflects the results of the speed test. The actual test results are applied because they are more than the minimum considered downloading/uploading bandwidth. 

4. Verify that the bandwidth is applied in memory so that QoS can utilize the values: 

```ini
# diagnose netlink interface list port1
...
inbandwidth=97319(kbps) total_bytes=587645K drop_bytes=522341K
outbandwidth=425252(kbps)
priority=0 allocated-bandwidth=13(kbps) total_bytes=517765K drop_
bytes=235786K
priority=1 allocated-bandwidth=0(kbps) total_bytes=0 drop_bytes=0
priority=2 allocated-bandwidth=0(kbps) total_bytes=0 drop_bytes=0
priority=3 allocated-bandwidth=0(kbps) total_bytes=1330 drop_bytes=0
priority=4 allocated-bandwidth=425238(kbps) total_bytes=0 drop_bytes=0 
```

# Example 5: executing multiple speed tests with TCP and UDP connections

A speed test is executed to the closest server using 64 TCP connections and another speed test is executed using one UDP connection. The results can be checked with a third-party platform (such as Ookla), which returns comparable results. 