3. Set the Inspection Mode to Proxy-based. A flow-based firewall policy can only accept TCP/UDP/IP type virtual servers. 

4. Set the following: 

l Name to LB-policy 

l Incoming Interface to wan1 

l Outgoing Interface to internal 

l Source to all 

l Destination to Vserver-HTTP-1 

l Schedule to always 

l Service to ALL 

l Action to ACCEPT 

5. Enable NAT and set IP Pool Configuration to Use Outgoing Interface Address. 

6. Enable AntiVirus and select an antivirus profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/156973a375fce585d3494df584fe42dfa871677be5f799cd4b175e99f8a39a99.jpg)


7. Click OK. 

# Configure a load balancing virtual server in the CLI

# To configure HTTP load balancing to three real web servers in the CLI:

1. Create a health check monitor: 

```txt
config firewallldb-monitoredit"Ping-mon-1" 
```

```txt
set type ping set interval 10 set timeout 2 set retry 3 next end 
```

2. Create a virtual server: 

```txt
config firewallvip edit"Vserver-HTTP-1" set type server-load-balance setextip172.20.120.121 setextinf "any" set server-type http set monitor "Ping-mon-1" set ldb-method round-robin set persistence http cookie set export 8080 config realservers edit 1 set type ip set ip 10.31.101.30 set port 80 next edit 2 set type ip set ip 10.31.101.40 set port 80 next edit 3 set type ip set ip 10.31.101.50 set port 80 next end next end 
```

3. Add the load balancing virtual server to a policy as the destination address: 

```tcl
config firewall policy  
edit 2  
set name "LB-policy"  
set inspection-mode proxy  
set srcintf "wan1"  
set dstintf "internal"  
set srcaddr "all"  
set dstaddr "Vserver-HTTP-1"  
set action accept  
set schedule "always"  
set service "ALL" 
```

```batch
set utm-status enable  
set ssl-ssh-profile "certificate-inspection"  
set av-profile "default"  
set fsso disable  
set nat enable  
next  
end 
```

# Results

Traffic accessing 172.20.120.121:8080 is forwarded in turn to the three real servers. 

If the access request has an http-cookie, FortiGate forwards the access to the corresponding real server according to the cookie. 

# Virtual server load balance multiplexing

HTTP2 connection coalescing and concurrent multiplexing allows multiple HTTP2 requests to share the same TLS connection when the destination IP is the same. 


To configure the load balanced virtual server:


config firewallvip edit <name> set type server-load-balance set server-type{http|https} set http-multiplex{enable| disable} set http-multiplex-ttl <integer> set http-multiplex-max-request <integer> set h2-support{enable| disable} next end   
http-multiplex{enable| disable} Enable/disable HTTP multiplexing.   
http-multiplex-ttl <integer> Set the time-to-live for idle connections to servers (in seconds,0- 2147483647，default $= 15$ ).   
http-multiplex-max-request <integer> Set the maximum number of requests that the multiplex server can handle before disconnecting(0-2147483647，default $= 0$ ).   
h2-support{enable| disable} Enable/disable HTTP2 support (default $=$ enable). 

# Example

In this example, multiple clients submit requests in HTTP2. The requests hit the VIP address, and then FortiGate opens a session between itself (172.16.200.6) and the server (172.16.200.99). The coalescing occurs in this session as the multiple streams share the same TLS session to connect to the same destination server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/91ac2ff6d25b7f1e77387415e8fe0788caf899ce2b5a4377768bc16286591d47.jpg)


To configure connection coalescing and concurrent multiplexing with virtual server load balancing: 

1. Configure the virtual server: 

```txt
config firewallvip edit"vip-test" set type server-load-balance setextip10.1.100.222 setextinf"port2" set server-type https setexport443 config realservers edit 1 set ip 172.16.200.99 set port 443 next end set http-multiplex enable setssl-mode full setssl-certificate "Fortinet_SSL" next end 
```

2. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port3"  
set action accept  
set srcaddr "all"  
set dstaddr "vip-test"  
set schedule "always"  
set service "ALL"  
set utm-status enable 
```

```txt
set inspection-mode proxy  
set ssl-ssh-profile "deep-inspection-clone"  
set av-profile "av"  
set logtraffic all  
set nat enable  
next  
end 
```

3. Get the clients to access the VIP address (10.1.100.222). The FortiGate shares the first TLS connection with second TLS connection. 

4. Verify the sniffer packet capture on the FortiGate server side. There is one client hello. 

<table><tr><td>No</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td><td>Info</td></tr><tr><td>1</td><td>0.000000</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="2">74 7688 → 443 [SYN] Seq=0 Win=65535 Len=0 MS=1460 SACK_PERM=1 Tvarsal=806055 TSecR=0 WS=4096</td></tr><tr><td>2</td><td>0.000115</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TCP</td><td colspan="2">74 443 → 7688 [SYN, ACK] Seq=0 Ack=1 Win=65160 Len=0 MS=1460 SACK_PERM=1 Tvarsal=834657448 TSecR=0806055 WS=128</td></tr><tr><td>3</td><td>0.000127</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="2">66 7688 → 443 [ACK] Seq=1 Ack=1 Win=176128 Len=0 Tvarsal=806055 TSecR=834657448</td></tr><tr><td>4</td><td>0.000162</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="2">344 [Client Hello]</td></tr><tr><td>5</td><td>0.000262</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TCP</td><td colspan="2">66 443 → 7688 [ACK] Seq=1 Ack=279 Win=64896 Len=0 Tvarsal=834657448 TSecR=806055</td></tr><tr><td>6</td><td>0.006887</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="2">1514 Server Hello</td></tr><tr><td>7</td><td>0.006882</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="2">66 7688 → 443 [ACK] Seq=279 Ack=1449 Win=176128 Len=0 Tvarsal=806055 TSecR=834657455</td></tr><tr><td>8</td><td>0.006883</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="2">825 Certificate, Server Key Exchange, Server Hello Done</td></tr><tr><td>9</td><td>0.006890</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="2">66 7688 → 443 [ACK] Seq=279 Ack=2208 Win=176128 Len=0 Tvarsal=806055 TSecR=834657455</td></tr><tr><td>10</td><td>0.017158</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="2">215 Client Key Exchange, Change Cipher Spec</td></tr><tr><td>11</td><td>0.017171</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="2">111 Encrypted Handshake Message</td></tr><tr><td>12</td><td>0.017266</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TCP</td><td colspan="2">66 443 → 7688 [ACK] Seq=2208 Ack=473 Win=64768 Len=0 Tvarsal=834657465 TSecR=806056</td></tr><tr><td>13</td><td>0.017686</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="2">117 Change Cipher Spec, Encrypted Handshake Message</td></tr><tr><td>14</td><td>0.017773</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="2">123 Application Data</td></tr><tr><td>15</td><td>0.022509</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="2">66 7688 → 443 [ACK] Seq=473 Ack=2316 Win=176128 Len=0 Tvarsal=806057 TSecR=834657466</td></tr><tr><td>16</td><td>0.022582</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="2">177 Application Data</td></tr><tr><td>17</td><td>0.022590</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="2">145 Application Data</td></tr><tr><td>18</td><td>0.022686</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TCP</td><td colspan="2">66 443 → 7688 [ACK] Seq=2316 Ack=663 Win=64640 Len=0 Tvarsal=834657471 TSecR=806057</td></tr><tr><td>19</td><td>0.022935</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="2">122 Application Data</td></tr><tr><td>20</td><td>0.022987</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="2">260 Application Data</td></tr><tr><td>21</td><td>0.022993</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="2">66 7688 → 443 [ACK] Seq=663 Ack=2566 Win=176128 Len=0 Tvarsal=806057 TSecR=834657471</td></tr><tr><td>22</td><td>0.023285</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="2">108 Application Data</td></tr><tr><td>23</td><td>0.065172</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TCP</td><td colspan="2">66 443 → 7688 [ACK] Seq=2566 Ack=705 Win=64640 Len=0 Tvarsal=834657513 TSecR=806057</td></tr></table>

5. Disable HTTP multiplexing: 

```txt
config firewallvip edit"vip-test" config realservers edit 1 set type ip set ip 172.16.200.99 set port 443 next end set http-multiplex disable next end 
```

6. Verify the sniffer packet capture. This time, the FortiGate does reuse the TLS connection, so there are two client hellos sent to the real server. 

<table><tr><td>No.</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td><td>Info</td></tr><tr><td>28</td><td>2.569066</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.3</td><td>339 Application Data</td><td></td></tr><tr><td>29</td><td>2.569218</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.3</td><td>364 Application Data</td><td></td></tr><tr><td>31</td><td>2.569816</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.3</td><td>92 Application Data</td><td></td></tr><tr><td>33</td><td>2.569938</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.3</td><td>92 Application Data</td><td></td></tr><tr><td>10</td><td>0.006286</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.3</td><td>225 Application Data, Application Data</td><td></td></tr><tr><td>27</td><td>2.568901</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.3</td><td>225 Application Data, Application Data</td><td></td></tr><tr><td>8</td><td>0.006006</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.3</td><td>799 Application Data, Application Data, Application Data</td><td></td></tr><tr><td>4</td><td>0.000139</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.3</td><td>458 Client Hello</td><td></td></tr><tr><td>23</td><td>2.568209</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.3</td><td>729 Client Hello</td><td></td></tr><tr><td>6</td><td>0.006000</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.3</td><td>1516 Server Hello, Change Cipher Spec, Application Data</td><td></td></tr><tr><td>25</td><td>2.568715</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.3</td><td>308 Server Hello, Change Cipher Spec, Application Data, Application Data</td><td></td></tr></table>

# Configure FQDN-based VIPs

In public cloud environments, sometimes it is necessary to map a VIP to an FQDN address. 

# To configure an FQDN-based VIP in the GUI:

1. Go to Policy & Objects $>$ Virtual IPs and select the Virtual IP tab. 

2. Click Create new. 

3. Enter a name for the VIP. 

4. Select an interface. 

5. For Type, select FQDN. 

6. For External, select IP and enter the external IP address. 

7. For Mapped address, select an FQDN address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/61d6f415c897c04bac9505a96eb1fb23a3d58b9284b8f986a13ed3599d7e029f.jpg)


8. Click OK. 

# To configure an FQDN-based VIP in the CLI:

```txt
config firewallvip edit"FQDN-vip-1" set type fqdn setextip10.2.2.199 setextinf"any" setmapped-addr"destination" next   
end 
```

# Central DNAT

Central NAT allows for the central configuration of SNAT (source NAT) and DNAT (destination NAT). 

# To enable central NAT in the GUI:

1. Go to System $>$ Settings. 

2. In the System Operation Settings, enable Central SNAT. 

3. Click Apply. 

# To enable central NAT in the CLI:

```txt
config system settings set central-nat {enable | disable} end 
```

When central NAT is enabled, virtual IPs (VIPs) are not configured in the firewall policy. The VIPs are configured as separate objects where their status must be enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/c21fbc1f40577a8247d8a5e504d59cce218c6d54044a906395d9a23e7cb78e38.jpg)


This option is only available for IPv4 VIP and VIP46 objects. 

Configuring a DNAT and VIP object in central NAT mode is similar to configuring a VIP when central NAT is disabled. See Static virtual IPs on page 1788 for more information on each setting. 

VIP objects can carry over when switching from non-central NAT mode to central NAT mode or vice-versa. However, if a VIP is assigned to a firewall policy in non-central NAT mode, it must be unassigned before switching to central NAT mode. 

In this example, a DNAT and VIP are configured to forward traffic from 10.1.100.130 to 172.16.200.44. This example assumes that the firewall address, Addr_172.16.200.44/32, has already been configured. 

# To configure DNAT and a VIP in the GUI:

1. Configure the VIP: 

a. Go to Policy & Objects $>$ DNAT & Virtual IPs and on the Virtual IP tab, click Create New. 

b. Enter a name (test-vip44-1). 

c. Set the External IP address/range to 10.1.100.130. 

d. Set the Map to IPv4 address/range to 172.16.200.44. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/a57ff6e1391ad3fd042402978c25584a6098085b7eb928af8a8160dbeabbd7a1.jpg)


e. Click OK. 

2. Configure a firewall policy that allows traffic in the direction of the VIP: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Configure the following settings: 

<table><tr><td>Name</td><td>VIP-port2toport3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>Addr_172.16.200.44</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

c. Configure the other settings as needed. There is no SNAT configuration section, so central SNAT policies will be applied. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/d76c45723599570660d8abfe80e409ef3e4e49cb206859ecffd277372859f7df.jpg)


d. Click OK. 

# To configure DNAT and a VIP in the CLI:

1. Configure the VIP: 

```batch
config firewallvip edit"test-vip44-1" setextip10.1.100.130 setmappedip"172.16.200.44" 
```

```txt
setextintf"any" setstatus enable next end 
```

2. Configure a firewall policy that allows traffic in the direction of the VIP: 

```tcl
config firewall policy  
edit 3  
set name"VIP-port2toport3"  
set srcintf"port2"  
set dstintf"port3"  
set action accept  
set srcaddr "all"  
set dstaddr "Addr_172.16.200.44"  
set schedule "always"  
set service "ALL"  
next  
end 
```

# To verify the DNAT and VIP:

If the VIP status is enabled, it will appear in the VIP table: 

# diagnose firewall iprobe list 100000   
policy index $= 7$ uuid_idx $\coloneqq$ 625 action $\equiv$ accept   
flag (8000104): f_p nat pol.stats   
cos_fwd $\coloneqq 0$ cos_rev $\coloneqq 0$ group $= 00100000$ av $= 00000000$ au $= 00000000$ split $= 00000000$ host $= 0$ chk_client_info $= 0\times 0$ app_list $= 0$ ips_view $= 0$ misc $= 0$ zone(1): 0 -> zone(1): 0   
source(1): 0.0.0.0-255.255.255.255, uuid_idx $\coloneqq 0$ dest(1): 10.1.100.130-10.1.100.130, uuid_idx $\coloneqq 625$ service(1): [O:OxO:O/ (O,O) -> (O,O)] helper:auto   
nat(1): flag $= 0$ base $= 10.1.100.130:0$ 172.16.200.44-172.16.200.44(0:O) 

If the VIP status is disabled, it will not appear in the VIP table. 

In this example, a one-to-one static NAT is enabled. Send a ping to 10.1.100.130, and the traffic will be forwarded to the destination 172.16.200.44. 

# Examples and policy actions

The following topics provide examples and instructions on policy actions: 

l NAT46 and NAT64 policy and routing configurations on page 1810 

l Hairpin NAT on page 1821 

l Mirroring SSL traffic in policies on page 1825 

l Recognize anycast addresses in geo-IP blocking on page 1828 

l Matching GeoIP by registered and physical location on page 1829 

l HTTP to HTTPS redirect for load balancing on page 1830 

l Use Active Directory objects directly in policies on page 1832 

l No session timeout on page 1836 

l MAP-E support on page 1838 

l DHCP-PD support for MAP-E on page 1843 

l Seven-day rolling counter for policy hit counters on page 1849 

l Cisco Security Group Tag as policy matching criteria on page 1850 

l Virtual patching on the local-in management interface on page 1854 

l Configuring PCP port mapping with SNAT and DNAT on page 1859 

l Refreshing active sessions for specific protocols and port ranges per VDOM in a specified direction on page 1864 

l Per-policy disclaimer messages on page 1867 

l Full cone NAT for fixed port range IP pools on page 1870 

# NAT46 and NAT64 policy and routing configurations

Multiple NAT46 and NAT64 related objects are consolidated into regular objects. A per-VDOM virtual interface, naf.<vdom>, is automatically added to process NAT46/NAT64 traffic. The features include: 

l vip46 and vip64 settings are consolidated in vip and vip6 configurations. 

l policy46 and policy64 settings are consolidated in firewall policy settings. 

l nat46/nat64 are included in firewall policy settings. 

l ippool and ippool6 support NAT46 and NAT64 (when enabled, the IP pool should match a subnet). 

l Central SNAT supports NAT46 and NAT64. 

l add-nat46-route in ippool6 and add-nat64-route in ippool are enabled by default. The FortiGate generates a static route that matches the IP range in ippool6 or ippool for the naf tunnel interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/945e9ca0a8ff61b1ec3bc5d83e5ef74513414772590038d708feb3a2107d6a40.jpg)


Automatic processing of the naf tunnel interface is not supported in security policies. 

To configure NAT46/NAT64 translation, use the standard vip/vip6 setting, apply it in a firewall policy, enable NAT46/NAT64, and enter the IP pool to complete the configuration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/a5fe0532e4727ff7029a9a14011e105313b784685d30010b749051d5be8fe318.jpg)


The external IP address cannot be the same as the external interface IP address. 

# Examples

IPv6 must be enabled to configure these examples. In the GUI, so go to System $>$ Feature Visibility and enable IPv6. In the CLI, enter the following: 

```txt
config system global set gui-ipv6 enable end 
```

# NAT46 policy

In this example, a client PC is using IPv4 and an IPv4 VIP to access a server that is using IPv6. The FortiGate uses NAT46 to translate the request from IPv4 to IPv6 using the virtual interface naf.root. An ippool6 is applied so that the request is SNATed to the ippool6 address (2000:172:16:101::1 - 2000:172:16:101::1). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/a9d84f28d486cda24cd46de5711268fc1ce0f8526259cb03a13ae160f503b802.jpg)


# To create a NAT46 policy in the GUI:

1. Configure the VIP: 

a. Go to Policy & Objects $>$ Virtual IPs and select the Virtual IP tab. 

b. Click Create new. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/bf12d6bf7980a4812c2d82e44264d90a0d9d8d1f59730d2654151510be5c9382.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/1665d3312dddf87805c286537ef86e69141970c03fc3aa87109380e8dcb4118a.jpg)


Click OK. 

2. Configure the IPv6 pool: 

a. Go to Policy & Objects > IP Pools and select the IPv6 IP Pool tab. 

b. Click Create new. 

c. Enter the following: 

<table><tr><td>Name</td><td>test-ippool6-1</td></tr><tr><td>External IP address/range</td><td>2000:172:16:101::1-2000:172:16:101::1</td></tr><tr><td>NAT46</td><td>Enable</td></tr></table>

d. Click OK. 

3. Configure the firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New or edit an existing policy. 

b. Enter the following: 

<table><tr><td>Name</td><td>policy46-1</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Incoming Interface</td><td>To_vlan20</td></tr><tr><td>Outgoing Interface</td><td>To_vlan30</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>test-vip46-1</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>NAT46</td></tr><tr><td>IP Pool Configuration</td><td>test-ippool6-1</td></tr></table>

c. Configure the other settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/13e10a9b33e752705cb1ffa91038f705679bdcb11a3a169ca91dd72c4b293a7a.jpg)



d. Click OK.


# To create a NAT46 policy in the CLI:

1. Configure the VIP: 

```ruby
config firewallvip edit"test-vip46-1" setextip10.1.100.150 set nat44 disable set nat46 enable setextinf"port24" setarp-reply enable set ipv6-mappedip 2000:172:16:200::156 next   
end 
```

2. Configure the IPv6 pool: 

```ruby
config firewall1ppool6 edit"test-ippool6-1" set startup 2000:172:16:101::1 set endip 2000:172:16:101::1 set nat46 enable set add-nat46-route enable next   
end 
```

3. Configure the firewall policy: 

```txt
config firewall policy edit 2 set name"policy46-1" set srcintf"port24" set dstintf"port17" set action accept set nat46 enable set srcaddr "all" set dstaddr "test-vip46-1" set srcaddr6 "all" set dstaddr6 "all" set schedule "always" set service "ALL" set logtraffic all set auto-asic-offload disable set ippool enable set poolname6 "test-ippool6-1" next end 
```

# To verify the traffic and session tables:

1. Verify the traffic by the sniffer packets: 

```txt
(root) # diagnose sniffer packet any 'icmp or icmp6' 4  
interfaces=[any]  
filters=[icmp or icmp6]  
2.593302 port24 in 10.1.100.41 -> 10.1.100.150: icmp: echo request  
2.593344 naf.root out 10.1.100.41 -> 10.1.100.150: icmp: echo request  
2.593347 naf.root in 2000:172:16:101::1 -> 2000:172:16:200::156: icmp6: echo request seq 1  
2.593383 port17 out 2000:172:16:101::1 -> 2000:172:16:200::156: icmp6: echo request seq 1  
2.593772 port17 in 2000:172:16:200::156 -> 2000:172:16:101::1: icmp6: echo reply seq 1  
2.593788 naf.root out 2000:172:16:200::156 -> 2000:172:16:101::1: icmp6: echo reply seq 1  
2.593790 naf.root in 10.1.100.150 -> 10.1.100.41: icmp: echo reply  
2.593804 port24 out 10.1.100.150 -> 10.1.100.41: icmp: echo reply  
11 packets received by filter  
0 packets dropped by kernel 
```

2. Verify the session tables for IPv4 and IPv6: 

```ini
(root) # diagnose sys session list  
session info: proto=1 proto_state=00 duration=2 expire=59 timeout=0 flags=00000000 socktype=0  
sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty f00 netflow-origin netflow-reply  
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2  
tx speed(Bps/kbps): 106/0 rx speed(Bps/kbps): 106/0 
```

```txt
orgin->sink: org pre->post, reply pre->post dev=24->53/53->24 gwy=10.1.100.150/10.1.100.41
hook=pre dir=org act=noop 10.1.100.41:29388->10.1.100.150:8(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.150:29388->10.1.100.41:0(0.0.0.0:0)
peer=2000:172:16:101::1:29388->2000:172:16:200::156:128 naf=1
hook=pre dir=org act=noop 2000:172:16:101::1:29388->2000:172:16:200::156:128(||:0)
hook=post dir=reply act=noop 2000:172:16:200::156:29388->2000:172:16:101::1:129(||:0)
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=0
serial=00012b77 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x040001 no_offload
no_ofld_reason: disabled-by-policy non-npu-intf
total session 1 
```

```txt
(root) # diagnose sys session6 list  
session6 info: proto=58 proto_state=00 duration=5 expire=56 timeout=0 flags=00000000  
sockport=0 socketype=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=log may_dirty  
statistic(bytes/packets/allow_err): org=312/3/0 reply=312/3/0 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=53->17/17->53  
hook=pre dir=org act=noop 2000:172:16:101::1:29388->2000:172:16:200::156:128(:::0)  
hook=post dir-reply act=noop 2000:172:16:200::156:29388->2000:172:16:101::1:129(:::0)  
peer=10.1.100.150:29388->10.1.100.41:0 naf=2  
hook=pre dir=org act=noop 10.1.100.41:29388->10.1.100.150:8(0.0.0.0:0)  
hook=post dir-reply act=noop 10.1.100.150:29388->10.1.100.41:0(0.0.0.0:0)  
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=0  
serial=00001bbc tos=ff/ff ips_view=1024 app_list=0 app=0 url_cat=0  
rpdb_link_id = 0000000 ngfwid=n/a  
npu_state=0x000001 no_offload  
no_ofld_reason: disabled-by-policy  
total session 1 
```

The IPv4 session is between the incoming physical interface port24 and naf.root. The IPv6 session is between the naf.root and the outgoing physical interface port17. 

# NAT64 policy

In this example, a client PC is using IPv6 and an IPv6 VIP to access a server that is using IPv4. The FortiGate uses NAT64 to translate the request from IPv6 to IPv4 using the virtual interface naf.root. An ippool is applied so that the request is SNATed to the ippool address (172.16.101.2 - 172.16.101.3). 

An embedded VIP64 object is used in this configuration so a specific IPv4 mapped IP does not need to be set. The lower 32 bits of the external IPv6 address are used to map to the IPv4 address. Only an IPv6 prefix is defined. In this example, the IPv6 prefix is 2001:10:1:100::, so the IPv6 address 2001:10:1:100::ac10:c89c will be translated to 172.16.200.156. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ef3b848d326cf878370cc181e6d4858012f054d710a3ad01458a3c33fb077941.jpg)


# To create a NAT64 policy in the GUI:

# 1. Configure the VIP:

a. Go to Policy & Objects $>$ Virtual IPs and select the IPv6 Virtual IP tab. 

b. Click Create new. 

c. Enter the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/e203e682e43815db87534a8d0295accbc5fcbeb818fc243523c1d0e3a050e941.jpg)


d. Click OK. 

2. Configure the VIP with the embedded IPv4 address enabled: 

a. Go to Policy & Objects $>$ Virtual IPs and select the IPv6 Virtual IP tab. 

b. Click Create new. 

c. Enter the following: 

<table><tr><td>Name</td><td>test-vip64-2</td></tr><tr><td>External IP address/range</td><td>2001:10:1:100::-2001:10:1:100::ffff:ffff</td></tr><tr><td>Map to IPv4 address/range</td><td>Use Embedded</td></tr></table>

d. Click OK. 

3. Configure the IP pool: 

a. Go to Policy & Objects $>$ IP Pools and select the IP Pool tab. 

b. Click Create new. 

# c. Enter the following:

<table><tr><td>Name</td><td>test-ippool4-1</td></tr><tr><td>Type</td><td>Overload</td></tr><tr><td>External IP address/range</td><td>172.16.101.2-172.16.101.3</td></tr><tr><td>NAT64</td><td>Enable</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/67f0e830d83b8ebbd8b6d24d85fc015f7328c245ae9d797e8ffaebae88e9d2bb.jpg)


# d. Click OK.

# 4. Configure the firewall policy:

a. Go to Policy & Objects $>$ Firewall Policy and click Create New or edit an existing policy. 

b. Enter the following: 

<table><tr><td rowspan="11">c.</td><td>Name</td><td>policy64-1</td></tr><tr><td>Incoming Interface</td><td>To_vlan20</td></tr><tr><td>Outgoing Interface</td><td>To_vlan30</td></tr><tr><td>Source</td><td>all</td></tr><tr><td rowspan="2">Destination</td><td>test-vip64-1</td></tr><tr><td>test-vip64-2</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>NAT64</td></tr><tr><td>IP Pool Configuration</td><td>test-ippool4-1</td></tr></table>

d. Configure the other settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/cb0118fa1ada015652637bf979f18f8b154246ef86589994b9326cf3a69a28dc.jpg)


e. Click OK. 

# To create a NAT64 policy in the CLI:

1. Configure the VIP: 

```txt
config firewallvip6 edit"test-vip64-1" setextip2000:10:1:100::150 set nat66 disable set nat64 enable set ipv4-mappedip 172.16.200.156 next end 
```

2. Configure the VIP with the embedded IPv4 address enabled: 

```txt
config firewall1vip6 edit"test-vip64-2" setextip2001:10:1:100::-2001:10:1:100::ffff:ffff set nat66 disable set nat64 enable set embedded-ipv4-address enable next   
end 
```

3. Configure the IP pool: 

```txt
config firewall1ppool edit"test-ippool4-1" set startup 172.16.101.2 set endip 172.16.101.3 set nat64 enable set add-nat64-route enable next end 
```

4. Configure the firewall policy: 

```txt
config firewall policy edit 1 set name "policy64-1" set srcintf "port24" set dstintf "port17" set action accept set nat64 enable set srcaddr "all" set dstaddr "all" set srcaddr6 "all" set dstaddr6 "test-vip64-1" "test-vip64-2" set schedule "always" set service "ALL" set logtraffic all set auto-asic-offload disable set ippool enable set poolname "test-ippool4-1" next end 
```

# To verify the traffic and session tables:

1. Verify the VIP64 traffic by the sniffer packets: 

```txt
(root) # diagnose sniffer packet any 'icmp or icmp6' 4  
interfaces=[any]  
filters=[icmp or icmp6]  
20.578417 port24 in 2000:10:1:100::41 -> 2000:10:1:100::150: icmp6: echo request seq 1  
20.578495 naf.root out 2000:10:1:100::41 -> 2000:10:1:100::150: icmp6: echo request seq 1  
20.578497 naf.root in 172.16.101.2 -> 172.16.200.156: icmp: echo request  
20.578854 port17 out 172.16.101.2 -> 172.16.200.156: icmp: echo request  
20.579083 port17 in 172.16.200.156 -> 172.16.101.2: icmp: echo reply  
20.579093 naf.root out 172.16.200.156 -> 172.16.101.2: icmp: echo reply  
20.579095 naf.root in 2000:10:1:100::150 -> 2000:10:1:100::41: icmp6: echo reply seq 1  
20.579377 port24 out 2000:10:1:100::150 -> 2000:10:1:100::41: icmp6: echo reply seq 1  
11 packets received by filter  
0 packets dropped by kernel 
```

# 2. Verify the session tables for IPv6 and IPv4:

```txt
(root) # diagnose sys session6 list  
session6 info: proto=58 proto_state=00 duration=5 expire=56 timeout=0 flags=00000000  
socketport=0 socktype=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0  
state=log may_dirty  
statistic(bytes/packets/allow_err): org=312/3/0 reply=312/3/0 tuples=2  
tx speed(Bps/kbps): 55/0 rx speed(Bps/kbps): 55/0  
origin->sink: org pre->post, reply pre->post dev=24->53/53->24  
hook=pre dir=org act=noop 2000:10:1:100::41:29949->2000:10:1:100::150:128(::::0)  
hook=post dir-reply act=noop 2000:10:1:100::150:29949->2000:10:1:100::41:129(::::0)  
peer=172.16.101.2:45392->172.16.200.156:8 naf=1  
hook=pre dir=org act=noop 172.16.101.2:45392->172.16.200.156:8(0.0.0.0:0)  
hook=post dir-reply act=noop 172.16.200.156:45392->172.16.101.2:0(0.0.0.0:0)  
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=0  
serial=000021ec tos=ff/ff ips_view=1024 app_list=0 app=0 url_cat=0  
rpdb_link_id = 0000000 ngfwid=n/a  
npu_state=0x040001 no_offload  
no_ofld_reason: disabled-by-policy non-npu-intf  
total session 1 
```

```txt
(root) # diagnose sys session list  
session info: proto=1 proto_state=00 duration=7 expire=54 timeout=0 flags=0000000 socktype=0  
socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty f00  
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
org->sink: org pre->post, reply pre->post dev=53->17/17->53 gwy=172.16.200.156/172.16.101.2  
hook=pre dir=org act=noop 172.16.101.2:45392->172.16.200.156:8(0.0.0.0:0)  
hook=post dir-reply act=noop 172.16.200.156:45392->172.16.101.2:0(0.0.0.0:0)  
peer=2000:10:1:100::150:29949->2000:10:1:100::41:129 naf=2  
hook=pre dir=org act=noop 2000:10:1:100::41:29949->2000:10:1:100::150:128(:::::0)  
hook=post dir-reply act=noop 2000:10:1:100::150:29949->2000:10:1:100::41:129(:::::0)  
misc=0 policy_id=1 auth_info=0CHK_client_info=0 vd=0  
serial=0001347f tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
total session 1 
```

The IPv6 session is between the incoming physical interface port24 and naf.root. The IPv4 session is between the naf.root and the outgoing physical interface port17. 

3. Verify the embedded VIP64 traffic by the sniffer packets: 

```txt
(root) # diagnose sniffer packet any 'icmp or icmp6' 4   
interfaces=[any]   
filters=[icmp or icmp6]   
7.696010 port24 in 2000:10:1:100::41 -> 2001:10:1:100::ac10:c89c: icmp6: echo request seq 1   
7.696057 naf.root out 2000:10:1:100::41 -> 2001:10:1:100::ac10:c89c: icmp6: echo request seq 1   
7.696060 naf.root in 172.16.101.2 -> 172.16.200.156: icmp: echo request   
7.696544 port17 out 172.16.101.2 -> 172.16.200.156: icmp: echo request   
7.696821 port17 in 172.16.200.156 -> 172.16.101.2: icmp: echo reply   
7.696839 naf.root out 172.16.200.156 -> 172.16.101.2: icmp: echo reply   
7.696841 naf.root in 2001:10:1:100::ac10:c89c -> 2000:10:1:100::41: icmp6: echo reply seq 1   
7.697167 port24 out 2001:10:1:100::ac10:c89c -> 2000:10:1:100::41: icmp6: echo reply seq 1   
11 packets received by filter   
O packets dropped by kernel 
```

# Hairpin NAT

Hairpin NAT, also known as NAT loopback or U-turn NAT, allows devices on the same internal network to communicate using their external IP addresses. This simplifies network configurations and enhances connectivity. 

How hairpin NAT works: 

1. Request initiation: An employee within the office network attempts to access an internal resource using its external IP address. 

2. NAT processing: The request is sent to the FortiGate, which recognizes that the destination IP address is its own external IP on the WAN interface. 

3. Hairpin NAT: The FortiGate redirects the request back into the internal network, forwarding it to the web server’s internal IP address and allowing the employee to access the internal web server using the external address. 

# Example

This configuration allows both internal and remote employees to use the same domain name to access the server. Hairpin NAT ensures consistency, avoiding confusion and complications in network configurations. This setup is particularly useful for companies that save bookmarks to internal web servers using public domain names in users’ profiles, ensuring access whether connected to the internal LAN or the internet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/16516af4cd94f7bda06859a19638d9b3bac2636563f5bbf1c1539deddef38897.jpg)


In this scenario, the user can access saved bookmarks containing public domain names from both their office computer on the internal network and their personal computer over the internet. 

Before continuing, make sure that the port1 and wan interfaces have been configured with valid IP addresses and some publicly accessible domain names are saved as bookmarks in the user profile. 

It is assumed that you have administrative access, the FortiGate is incorporated into your network, and the external IP address is the same as the FortiGate wan interface. 

The configuration has four steps: 

1. Create a VIP: Map the external IP address to the internal IP address. 

2. Create a firewall policy for DNAT: Attach the VIP to a firewall policy, allowing external users to access the internal server using the external IP address. See Static virtual IPs on page 1788 for more information. 

3. Create a firewall policy for SNAT: Allow internal users to access the external servers using the external IP address. See Static SNAT on page 1758 for more information. 

4. Verify the result: Confirm that the employee can access the internal web server using the external address. 

# To create a VIP in the GUI:

1. Go to Policy & Objects $>$ Virtual IPs or, if Central NAT is enabled, Policy & Objects $>$ DNAT & Virtual IPs. 

2. Select the Virtual IP and click Create new. 

3. Configure the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Internal_PeServer</td></tr><tr><td>Interface</td><td>any</td></tr><tr><td>Type</td><td>Static NAT</td></tr><tr><td>External IP address/range</td><td>13.13.13.13</td></tr><tr><td>IPv4 address/range</td><td>172.16.200.55</td></tr></table>

4. Click OK. 

# To create a firewall policy for DNAT in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

2. Configure the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>wan-lan</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Type</td><td>Standard</td></tr><tr><td>Incoming interface</td><td>wan</td></tr><tr><td>Outgoing interface</td><td>port1</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>Internal_PeServer</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Enabled</td></tr><tr><td>IP pool configuration</td><td>Use Outgoing Interface Address</td></tr><tr><td>Log allowed traffic</td><td>All sessions</td></tr></table>

3. Click OK. 

# To create a firewall policy for SNAT in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

2. Configure the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>lan-wan</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Type</td><td>Standard</td></tr><tr><td>Incoming interface</td><td>port1</td></tr><tr><td>Outgoing interface</td><td>wan</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>NAT</td><td>Enabled</td></tr><tr><td>IP pool configuration</td><td>Use Outgoing Interface Address</td></tr><tr><td>Log allowed traffic</td><td>All sessions</td></tr></table>

3. Click OK. 

# To configure the VIP and policies in the CLI:

1. Create the VIP: 

```matlab
config firewallvip edit"Internal_PeWebServer " setextip13.13.13.13 setmappedip"172.16.200.55" setextinf"any" next   
end 
```

2. Create firewall policies for DNAT (wan-lan) and SNAT (lan-wan): 

```txt
config firewall policy  
edit2 set name"wan-lan" set srcintf"wan" set dstintf"port1" set action accept set srcaddr "all" set dstaddr "Internal_PeWebServer" set schedule"always" set service"ALL" set logtraffic all set nat enable next edit3 set name"lan-wan" set srcintf"port1" set dstintf"wan" set action accept set srcaddr "all" set dstaddr "all" set schedule"always" set service"ALL" set logtraffic all set nat enable next end 
```

# To verify the results:

1. Access the internal machine and use the saved bookmark or the external IP address of the internal web server to access it. This should be successful, and the web server should load correctly. On the FortiGate, this can be verified using the logs and session list 

2. On the FortiGate, go to Log & Report $>$ Forward Traffic and double click the desired log entry to view its details, or use the CLI to view the logs: 

```txt
execute log filter category 0  
#execute log display  
1: date=2024-12-05 time=11:43:58 eventtime=1733427838055576829 tz=-0800" logid="000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=172.16.200.13 srcport=54134 srcintf="port1" srcintfrole="undefined" dstip=13.13.13.13 dstport=443 dstintf="wan" dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=5797 proto=6 action="close" policyid=2 policytype="policy" poluid="1dbc281e-b32c-51ef-f783-7b95542c1baf" policymname="wan-lan" service="HTTPS" trandisp="snat+dnat" tranip=172.16.200.55 tranport=443 transip=172.16.200.1 transport=54134 appcat="unscanned" duration=2 sentbyte=2063 rcvbyte=1748 sentpkt=8 rcvdpkt=5 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/8ce73a820b9053ec66699cbb324af66f4048a58cd5fe1595fc8c2c971149761a.jpg)


If the logs are missing, go to Log & Report $>$ Forward Traffic and increase the time frame to ensure that all pertinent log entries are available. 

# 3. Check session list:

#get system session list | grep 13.13.13.13 

PROTO EXPIRE SOURCE 

SOURCE-NAT 

DESTINATION 

DESTINATION-NAT 

tcp 59 

172.16.200.13:3 

172.16.200.1:3 

13.13.13.13:8 

172.16.200.55:3 

# Mirroring SSL traffic in policies

SSL mirroring allows the FortiGate to decrypt and mirror traffic to a designated port. A new decrypted traffic mirror profile can be applied to IPv4, IPv6, and explicit proxy firewall policies in both flow and proxy mode. 

Full SSL inspection and in flow mode, a security profile, must be used in the policy for the traffic mirroring to occur. Proxy mode must be used if a security profile cannot be applied. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/da62ba83ac5ec30ab46d576486e17ffecb77ec2e3362e43d9441258f8ba9c827.jpg)


# To configure SSL mirroring in a policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Create a new policy, or edit an existing one. 

3. Configure the interfaces, sources, and other required information. 

4. In the Security Profiles section, for SSL Inspection, select deep-inspection, or another profile that uses Full SSL Inspection. 

5. If using flow mode, apply a security profile. 

6. Enable Decrypted Traffic Mirror . The terms of use agreement opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/8eb4877ad7d02480054b5f52fde6506ad699b7953852ca390ee2636c6c528a89.jpg)


7. Click Agree to accept the terms. 

8. In the drop-down list, select a decrypted traffic mirror, or click Create to create a new one. In this example, a new decrypted traffic mirror is created using the port3 interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/513bf62fec2eefd3d2a13b8dd7c17c1e97b884f0fe7c675623825d33a84a8e9e.jpg)


9. Click OK to save the policy. 

# To configure SSL mirroring in proxy mode in the CLI:

1. Create the decrypted traffic mirror profile: 

```txt
config firewall1 decrypted-traffic-mirror edit SSL-to-port3 set dstmac ff:ff:ff:ff:ff set traffic-type ssl set traffic-source client set interface port3 next end 
```

2. Configure the policy to enable SSL traffic mirroring. If using flow mode, a security profile must also be applied. 

```tcl
config firewall policy  
edit 1  
set name "mirror-policy"  
set srcintf "port1"  
set dstintf "port2"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set nat enable  
set ssl-ssh-profile "deep-inspection"  
set decrypted-traffic-mirror "SSL-to-port3" 
```

THIS IS A LEGALLY BINDING AGREEMENT BETWEEN YOU, THE USER AND ITS ORGANIZATION ("CUSTOMER"), AND FORTINET. BEFORE YOU CONTINUE WITH THE TERMS AND CONDITIONS OF THIS CONTRACT (THE "FEATURE ENABLEMENT") CAREFULLY READ THE TERMS AND CONDITIONS OF THIS AGREEMENT. BY ENTERING YES, YOU, AS AN AUTHORIZED REPRESENTATIVE ON BEHALF OF CUSTOMER, CONSENT TO BE BOUND BY AND BECOME A PARTY TO THIS AGREEMENT ("AGREEMENT") AND YOU REPRESENT THAT YOU HAVE READ AND UNDERSTAND THIS AGREEMENT AND HAVE HAD SUFFICIENT OPPORTUNITY TO CONSULT WITH COUNSEL, PRIOR TO AGREEING TO THE TERMS HEREIN AND ENABLING THIS FEATURE. IF YOU HAVE ANY QUESTIONS OR CONCERNS, OR DESIRE TO SUGGEST ANY MODIFICATIONS TO THIS AGREEMENT, PLEASE CONTACT YOUR FORTINET SUPPORT REPRESENTATIVE TO BE REFERRED TO FORTINET LEGAL. IF YOU DO NOT AGREE TO ALL OF THE TERMS OF THIS AGREEMENT, DO NOT CONTINUE WITH THE ACCEPTANCE PROCESS. BY ACCEPTING THE TERMS AND CONDITIONS HEREIN, CUSTOMER HEREBY AGREES THAT: 

1. Customer represents and warrants that Customer, not Fortinet, is engaging this feature. 

2. Customer represents and warrants that Customer has provided the requisite notice(s) and obtained the required consent(s) to utilize this feature. 

3. Customer represents and warrants that Customer will only access data as necessary in a good faith manner to detect malicious traffic and will put in place processes and controls to ensure this occurs. 

4. Customer represents and warrants that Customer has the right to enable and utilize this feature, and Customer is fully in compliance with all applicable laws in so doing. 

5. Customer shall indemnify Fortinet in full for any of the above certifications being untrue. 

6. Customer shall promptly notify Fortinet Legal in writing of any breach of these Terms and Conditions and shall indemnify Fortinet in full for any failure by Customer or any of its employees or representatives to abide in full by the Terms and Conditions above. 

7. Customer agrees that these Terms and Conditions shall be governed by the laws of the State of California, without regards to the choice of laws provisions thereof and Customer hereby agrees that any dispute related to these Terms and Conditions shall be resolved in Santa Clara County, California, USA, and Customer hereby consents to personal jurisdiction in Santa Clara County, California, USA. 

```txt
Do you want to continue? (y/n) y next end 
```

# Recognize anycast addresses in geo-IP blocking

An anycast IP can be advertised from multiple locations and the router selects a path based on latency, distance, cost, number of hops, and so on. This technique is widely used by providers to route users to the closest server. Since the IP is hosted in multiple geographic locations, there is no way to specify one single location to that IP. 

Anycast IP address ranges can be bypassed in geo-IP blocking. The ISDB contains a list of confirmed anycast IP ranges that can be used for this purpose. 

When the source or destination is set to geoip, you can enable the geoip-anycast option. Once enabled, IPs where the anycast option is set to 1 in geoip_db are bypassed in country matching and blocking. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/a617275660e83885c7c8f607a63c57c1d5423f9c4e29c45b45f33f4350c3933e.jpg)


You can only use the CLI to configure this feature. 


To enable the geoip-anycast option using the CLI:


```tcl
config firewall policy  
edit 1  
set name "policyid-1"  
set srcintf "wan2"  
set dstintf "wan1"  
set srcaddr "all"  
set dstaddr "test-geoip-CA_1"  
set action accept  
set schedule "always"  
set service "ALL"  
set geoip-anycast enable  
set logtraffic all  
set nat enable  
next  
end 
```


To check the geoip-anycast option for an IP address using the CLI:


```txt
diagnose geoip ip2country 1.0.0.1 1.0.0.1 - Australia, is anycast ip 
```

The anycast IP is 1.0.0.1. 

# Matching GeoIP by registered and physical location

IP addresses have both a physical and registered location in the geography IP database. Sometimes these two locations are different. The geoip-match command allows users to match an IPv4 address in an firewall policy to its physical or registered location when a GeoIP is used as a source or destination address. IPv6 policies currently support geography address objects but do not support geoip-match. 

In the following example, the physical location of 220.243.219.10 is CA (Canada), the registered location is CN (China), and it is not an anycast IP. 

# To configure GeoIP matching based on registered location:

1. Create a firewall policy to match the IP: 

```tcl
config firewall policy  
edit 1  
set name "policy_id_1"  
set srcintf "wan2"  
set dstintf "wan1"  
set srcaddr "all"  
set dstaddr "test-geoip-CA"  
set action accept  
set schedule "always"  
set service "ALL"  
set geoip-match registered-location  
set logtraffic all  
set auto-asic-offload disable  
set nat enable  
next  
end 
```

Since CA is applied as a destination address and registered location IP matching is enabled, if the destination IP of the traffic is 220.243.219.10, then the traffic will be blocked because the registered location is CN. 

2. Verify that the policy is blocking traffic from the IP address: 

```txt
diagnose sniffer packet any icmp 4   
interfaces=[any]   
filters=[icmp]   
5.383798 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request   
6.381982 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request   
7.382608 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request   
^C   
3 packets received by filter   
0 packets dropped by kernel 
```

# To configure GeoIP matching based on physical location:

1. Create a firewall policy to match the IP: 

```txt
config firewall policy  
edit 1  
set name "policy_id_1"  
set srcintf "wan2"  
set dstintf "wan1"  
set srcaddr "all"  
set dstaddr "test-geoip-CA"  
set action accept  
set schedule "always"  
set service "ALL"  
set geoip-match physical-location  
set logtraffic all  
set auto-asic-offload disable  
set nat enable  
next  
end 
```

Since CA is applied as a destination address and physical location IP matching is enabled, if the destination IP of the traffic is 220.243.219.10, then the traffic will pass through. 

2. Verify that the policy is allowing traffic from the IP address: 

```txt
diagnose sniffer packet any icmp 4   
interfaces=[any]   
filters=[icmp]   
5.273985 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request   
5.274176 wan1 out 172.16.200.10 -> 220.243.219.10: icmp: echo request   
6.274426 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request   
6.274438 wan1 out 172.16.200.10 -> 220.243.219.10: icmp: echo request   
7.273978 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request   
7.273987 wan1 out 172.16.200.10 -> 220.243.219.10: icmp: echo request   
^C   
6 packets received by filter   
0 packets dropped by kernel 
```

# HTTP to HTTPS redirect for load balancing

You can configure a virtual server with HTTP to HTTPS redirect enabled. When enabled, a virtual server can convert a client's HTTP requests to HTTPS requests. Through this mandatory conversion, HTTP traffic is converted to HTTPS traffic. This conversion improves the security of the user network. 

You can only enable this feature by using the CLI. After you enable this feature, traffic flows as follows: 

l When FortiGate receives an HTTP request for an external IP, such as 10.1.100.201 in the following example, FortiGate sends an HTTP 303 response back to the original client and redirects HTTP to HTTPS, instead of forwarding the HTTP request to the real backend servers. 

l The client browser restarts the TCP session to HTTPS. 

l The HTTPS session comes to the FortiGate where a matching firewall policy allows the HTTPS traffic and establishes a secure SSL connection, and then forwards the request to the real backend servers. 

# To configure virtual server with HTTPS redirect enabled:

1. Create a virtual server with server-type set to http: 

```batch
config firewallvip edit"virtual-server-http" set type server-load-balance setextip10.1.100.201 setextinf "wan2" setserver-typehttp setldb-method round-robin setexport80 config realservers edit 1 set ip 172.16.200.44 set port80 next edit 2 set ip 172.16.200.55 set port80 next end next end 
```

2. Create a virtual server with server-type set to https and with the same external IP address: 

```txt
config firewallvip edit"virtual-server-https" set type server-load-balance setextip10.1.100.201 setextinf"wan2" setserver-type https set ldb-method round-robin setexport443 config realservers edit 1 set ip 172.16.200.44 set port 443 next edit 2 set ip 172.16.200.55 set port 443 next end setssl-certificate"Fortinet_SSL" next end 
```

3. Enable the http-redirect option for the virtual server with server-type set to http: 

```txt
config firewallvip edit"virtual-server-http" <b>set http-redirect enable</b> next end 
```

4. Add the two virtual servers to a policy: 

```txt
config firewall policy edit9 set srcintf"wan2" set dstintf"wan1" set srcaddr"all" set dstaddr "virtual-server-http" "virtual-server-https" set action accept set schedule"always" set service "ALL" set inspection-mode proxy set logtraffic all set auto-asic-offload disable set nat enable next end 
```

# Use Active Directory objects directly in policies

Active Directory (AD) groups can be used directly in identity-based firewall policies. You do not need to add remote AD groups to local FSSO groups before using them in policies. 

FortiGate administrators can define how often group information is updated from AD LDAP servers. 

# To retrieve and use AD user groups in policies:

1. Set the FSSO Collector Agent AD access mode on page 1832 

2. Add an LDAP server on page 1833 

3. Create the FSSO collector that updates the AD user groups list on page 1834 

4. Use the AD user groups in a policy on page 1836 

# Set the FSSO Collector Agent AD access mode

To use this feature, you must set FSSO Collector Agent to Advanced AD access mode. If the FSSO Collector Agent is running in the default mode, FortiGate cannot correctly match user group memberships. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/286b650a0a33199036db66859f4ba53702b1d8d5f42fad629127b8300c6d4b51.jpg)


# Add an LDAP server

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/07605615e359c01b6d745b178bfa27bb5619e111f3e9369d1a341bb407ae0a1c.jpg)


When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials. 

l To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3225 and Configuring client certificate authentication on the LDAP server on page 3240. 

l Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3233. 

# To add an LDAP server in the GUI:

1. Go to User & Authentication $>$ LDAP Servers. 

2. Click Create New. 

3. Configure the settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/dfa64193357cfb5c7b15cab2459e3d8936c5054e1816e8115362f71a8ae99909.jpg)


4. If secure communication over TLS is supported by the remote AD LDAP server: 

a. Enable Secure Connection . 

b. Select the protocol. 

c. Select the certificate from the CA that issued the AD LDAP server certificate. If the protocol is LDAPS, the port will automatically change to 636. 

5. Click OK. 

# To add an LDAP server in the CLI:

```txt
config user ldap  
edit "AD-ldap"  
set server "10.1.100.131"  
set cnid "cn"  
set dn "dc=fortinet-fsso,dc=com"  
set type regular  
set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"  
set passwordXXXXXXXXXXXXXXX  
next  
end 
```

# Create the FSSO collector that updates the AD user groups list

# To create an FSSO agent connector in the GUI:

1. Go to Security Fabric $>$ External Connectors. 

2. Click Create New. 

3. In the Endpoint/Identity section, click FSSO Agent on Windows AD. 

4. Fill in the Name 

5. Set the Primary FSSO Agent to the IP address of the FSSO Collector Agent, and enter its password. 

6. Set the User group source to Local. 

7. Set the LDAP server to the just created AD-ldap server. 

8. Enable Proactively retrieve from LDAP server. 

9. Set the Search filter to (&(objectClass=group)(cn=group*)). 

The default search filter retrieves all groups, including Microsoft system groups. In this example, the filter is configured to retrieve group1, group2, etc, and not groups like grp199. 

The filter syntax is not automatically checked; if it is incorrect, the FortiGate might not retrieve any groups. 

10. Set the Interval (minutes) to configure how often the FortiGate contacts the remote AD LDAP server to update the group information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2ab9973905c6b46cd21a31df6d819fd97972e0254e1a0a31adff52ad21ddbd04.jpg)


11. Click OK. 

12. To view the AD user groups that are retrieved by the FSSO agent, hover the cursor over the group icon on the fabric connector listing. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/1060c4f00518f8e28469098ff7599c48251e157de32a7a790166802dc22b8bea.jpg)


# To create an FSSO agent connector in the CLI:

```txt
config user fsso  
edit "ad-advanced"  
set server "10.1.100.131"  
set passwordXXXXXXXXXX  
set ldap-server "AD-ldap"  
set ldap-poll enable  
set ldap-poll-interval 2 
```

setldap-poll-filter"(&amp;(objectClass $\equiv$ group)(cn=group\*))" next end 

You can view the retrieved AD user groups with the show user adgrp command. 

# Use the AD user groups in a policy

The AD user groups retrieved by the FortiGate can be used directly in firewall policies. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/56cdfcb7ec25afe0af27a0899c8965f999547132774af16ed20cc96e69987f03.jpg)


# No session timeout

To allow clients to permanently connect with legacy medical applications and systems that do not have keepalive or auto-reconnect features, the session timeout can be set to never for firewall services, policies, and VDOMs. 

The options to disable session timeout are hidden in the CLI. 

To set the session TTL value of a custom service to never: 

```txt
config firewallservicecustomedit"tcp_23"set tcp-portrange 23setsession-ttl nevernextend 
```


To set the session TTL value of a policy to never:


```txt
config firewall policy edit 201 set srcintf"wan1" set dstintf"wan2" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "TCP_8080" set logtraffic disable set session-ttl never set nat enable next end 
```


To set the session TTL value of a VDOM to never:


```tcl
config system session-ttl  
set default never  
config port  
edit 1  
set protocol 6  
set timeout never  
set start-port 8080  
set end-port 8080  
next  
end  
end 
```


To view a session list with the timeout set to never:


# diagnose sys session list   
session info: proto=6 proto_state=01 duration=9 expire=never timeout=never flags=00000000 sockflag=00000000 sockport=0 avidx=0 use=3   
origin-shaper=   
reply-shaper=   
per_ip_shaper=   
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255   
state $\equiv$ log may_dirty f00   
statistic(bytes/packets/allow_err): org $= 2290 / 42 / 1$ reply $= 2895 / 34 / 1$ tuples $= 2$ tx speed(Bps/kbps): 238/1 rx speed(Bps/kbps): 301/2   
orgin->sink: org pre->post, reply pre->post dev $= 18\rightarrow 17 / 17\rightarrow 18$ gwy $= 172.16.200.55 / 10.1.100.41$ hook $\equiv$ post dir $\equiv$ org act $\equiv$ snat 10.1.100.41:34256->172.16.200.55:23(172.16.200.10:34256)   
hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 172.16.200.55:23->172.16.200.10:34256(10.1.100.41:34256)   
pos/(before,after) $0 / (0,0)$ , $0 / (0,0)$ misc $= 0$ policy_id $= 9$ auth_info $= 0$ chk_client_info $= 0$ vd $= 1$ serial $= 00000b27$ tos $=$ ff/ff app_list $= 0$ app $= 0$ url_cat $= 0$ sdwan_mbr_seq $= 0$ sdwan_service_id $= 0$ 

```txt
rpdb_link_id = 00000000 ngfwid=n/a  
dd_type=0 dd_mode=0  
npu_state=0x000001 no_offload  
no_ofld_reason: disabled-by-policy  
total session 1 
```

# MAP-E support

On a customer edge (CE) FortiGate, an IPv4-over-IPv6 (MAP-E) tunnel can be created between the FortiGate and the border relay (BR) operating in an IPv6 network. A tunnel interface is created between the FortiGate and BR, which can be applied to firewall policies and IPsec VPN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/39d36ead65ac3ec125a078940e7a0d2e64787a34515943b58161d4a3d4259353.jpg)


# To configure a MAP-E tunnel between the FortiGate and the BR:

1. Configure fixed IP mode. 

a. Configure IPv6 on the interface: 

```txt
config system interface edit "wan1" config ipv6 set autoconf enable 
```

```txt
set unique-autoconf-addr enable set interface-identifier ::6f:6c1f:3400:0 end next end 
```

The interface-identifier is an IPv6 address. Its last 64-bit will be kept and the rest will be cleared automatically. It will combine with the IPv6 prefix it gets from the IPv6 router to generate the IPv6 address of the interface. 

By default, unique-autoconf-addr is disabled. It must be enabled so it can handle IPv6 prefix changing. 

b. Configure the VNE tunnel: 

```txt
config system vne-interface edit vne1 set interface "wan1" set mode fixed-ip set ipv4-address 10.10.81.81 255.255.255.255 set br 2001:160::82 set update-uri http://qa.forosqa.com/update?user=xxxx&pass=yyyy next end 
```

Initial sequence overview of VNE tunnel under fixed IP mode: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ea9052cabcc357f5f4c8a9b6a498af2acafdb40f121263f8530d3712d7790b6a.jpg)


Once the IPv6 address of the FortiGate changes, the tunnel will be down because the BR does not know the FortiGate's new IPv6 address. The FortiGate uses update-url to update the new IPv6 address to the provisioning server. The provisioning server updates the FortiGate’s IPv6 address to the BR so the VNE tunnel can be re-established. 

Communication sequence overview of re-establishing VNE tunnel: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/e352dae4510a7c69ca9eaf7a802f92c58ff8053cbd2daaff2adb5edf727e7dac.jpg)


2. Configure the VNE tunnel to use MAP-E mode: 

```txt
config system vne-interface edit vne1 set interface 'wan1' set ssl-certificates "Fortinet_Factory" set bmr-hostname \*\*\*\*\*\* set auto-asic-offload enable set mode map-e next end 
```

Initial sequence overview of VNE tunnel under MAP-E mode: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/c9acfadd47709e0c5de8e98cac56cd46bc45624b0ec290a2284a8e5e14cf04c6.jpg)


The FortiGate sends a MAP rule request to the MAP distribution server once the IPv6 address is configured on the FortiGate by RS/RA. Next, the FortiGate will send an AAAA query to get the IPv6 address of the MAP distribution server. After sending the BMR request to the MAP distribution server, the FortiGate will get the IPv4 address, port set, BR IPv6 address, and hostname of the address resolution server from the BMR reply. The VNE tunnel between the FortiGate and BR is now established. 

The address resolution server is actually a dynamic DNS. The hostname is used for the FortiGate to maintain an IPv6 address when it changes. 

The FortiGate updates the DDNS server with its IPv6 address whenever it updates, which in turn provides the update to the MAP distribution server and BR so they know how to resolve the FortiGate by hostname. 

Once the VNE tunnel is established, an IPv4-over-IPv6 tunnel is set up between the FortiGate and BR. The route, firewall policy, and DNS server can now be configured to let the traffic go through the VNE tunnel and protect the end-user. The VNE tunnel can also be used in IPsec phase 1. 

3. Configure the route: 

```txt
config router static edit 1 set device "vne1" next end 
```

4. Configure the firewall policy: 

```txt
config firewall policy  
edit 111  
set name"ff"  
set srcintf"port2"  
set dstintf"vne1"  
set srcaddr"all"  
set dstaddr"all"  
set action accept  
set schedule"always"  
set service"ALL"  
set utm-status enable  
set ssl-ssh-profile "certificate-inspection"  
set av-profile "default"  
set nat enable  
next  
end 
```

5. Configure the DNS server: 

```txt
config system dns-server edit "port2" next end 
```

MAP-E can also operate in DHCPv6-PD environments; see DHCP-PD support for MAP-E on page 1843 for more information. 

# IPsec over VNE and offloading

In some scenarios, after the VNE tunnel is established, users might want to build IPsec tunnels over VNE for end-to-end encryption. This allows IPsec traffic to be encapsulated within the VNE tunnel to pass through the IPv6 ISP infrastructure and stay encrypted as it reaches the VPN Gateway and final destination. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/f185f5243d57dd1b8eada717032f4d2475f2b6b87946f8627d5eef96df21d58f.jpg)


In these scenarios, NP-offloading (NP7 and NP7Lite) is supported over the IPsec tunnel when the following criteria are met: 

1. The interface settings of the IPsec phase1-interface must be either a physical, trunk, or npu-vlink interface, or a VLAN on one of these interfaces. 

2. The interface setting of the IPsec phase1-interface cannot be set to the VNE tunnel interface. 

3. If the npu-vlink is used, the VNE and IPsec tunnels must be in different VDOMs. 

# DHCP-PD support for MAP-E

Mapping of address and port with encapsulation (MAP-E) can operate in DHCPv6 prefix delegation (DHCPv6-PD) environments, providing greater flexibility, improved automation, and scalability in network configurations. Previously, MAP-E utilized the RA IPv6 prefix for deployment; see MAP-E support on page 1838. 

# MAP-E mode

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ac50909febeb9f9af9b215210cc3a65e5f3203000cc41559b6a61b9e2db23e28.jpg)


# To configure MAP-E mode:

1. Configure the border relay FortiGate: 

```txt
config system interface edit "core-br21" set vdom "br2" set type vdom-link set snmp-index 27 config ipv6 set ip6-address 2001:db8:b2c::b/64 set ip6-allowaccess ping end next end config system ipv6-tunnel edit "6" set source 2001:db8:b2c::b set destination 2400:4050:6:0:c0:2:2200:0 next end 
```

2. Configure the CPE FortiGate: 

a. Configure port6 to get an IPv6 address through the delegate: 

```txt
config system interface edit "port6" 
```

```tcl
set vdom "root"  
set type physical  
set snmp-index 6  
config ipv6  
    set ip6-mode delegated  
    set ip6-allowaccess ping  
    set dhcp6-prefix-delegation enable  
    set ip6-delegated-prefix-iaid 1  
    set ip6-upstream-interface "port6"  
    set ip6-subnet ::1/64  
    config dhcp6-iapd-list  
        edit 1  
        set prefix-hint ::/56  
        next  
    end  
end 
```

```python
dianose ipv ad list | grep port6  
dev=7 devname=port6 flag= scope=0 prefix=64 addr=2400:4050:6::1 preferred=22 valid=45  
cstamp=9913 tstamp=6047755  
dev=7 devname=port6 flag=P scope=253 prefix=64 addr=fe80::20c:29ff:fe7b:d83b  
preferred=4294967295 valid=4294967295 cstamp=6263 tstamp=6263 
```

b. Configure the virtual network enabler (VNE) tunnel: 

```txt
config system vne-interface edit "vne.port6" set interface "port6" next end 
```

```yaml
# diagnose test application vned 1
...
vdom: root/0, is master, devname=port6 link=1 tun=vne.port6 mode=map-e ssl_cert=Fortinet_Factory
end user ipv6 perfix: 2400:4050:6::/56
interface ipv6 addr: 2400:4050:6::1
bmr rule ipv6 perfix: 2400:4050:6::/56
bmr rule ipv4 perfix: 192.0.2.34/32
bmr rule br: 2001:db8:b2c::b
bmr rule hostname: Testbed6 dhcpv6-pd-IP1
saved hostname: Testbed6 dhcpv6-pd-IP1
tunnel br: 2001:db8:b2c::b
tunnel ipv6 addr: 2400:4050:6:0:c0:2:2200:0
tunnel ipv4 addr: 192.0.2.34/255.255.255.255
update result: good
Map-e rule client: state=succeed retries=0 interval=60 expiry=23634 reply_code=200
fqdn=rule.map.ocn.ad.jp num=1 cur=0 ttl=86400 expiry=0
2001:db8:c::1 
```

```yaml
Map-e DDNS client: state=succeed retries=0 interval=120 expiry=61372 reply_code=200  
fqdn=ipoe-static.ocn.ad.jp num=1 cur=0 ttl=86400 expiry=0  
2001:db8:c::2 
```

vne.port6 is automatically configured after the VNE tunnel is set up: 

```txt
config system interface  
edit "vne.port6"  
set vdom "root"  
set ip 192.0.2.34 255.255.255.255  
set type tunnel  
set snmp-index 16  
set interface "port6"  
next  
end 
```

```txt
# diagnose ipv ad li | grep port6
dev=7 devname=port6 flag=Pn scope=0 prefix=128 addr=2400:4050:6:0:c0:2:2200:0
preferred=4294967295 valid=4294967295 cstamp=10620 tstamp=10620
dev=7 devname=port6 flag= scope=0 prefix=64 addr=2400:4050:6::1 preferred=37 valid=60
cstamp=9913 tstamp=6108593
dev=7 devname=port6 flag=P scope=253 prefix=64 addr=fe80::20c:29ff:fe7b:d83b
preferred=4294967295 valid=4294967295 cstamp=6263 tstamp=6263 
```

c. Traffic can now pass through the VNE tunnel: 

```txt
config router static edit 1 set device "vne.port6" next end 
```

```txt
execute ping 8.8.8.8  
PING 8.8.8.8 (8.8.8.8): 56 data bytes  
64 bytes from 8.8.8.8: icmp_seq=0 ttl=116 time=5.3 ms  
64 bytes from 8.8.8.8: icmp_seq=1 ttl=116 time=4.1 ms  
64 bytes from 8.8.8.8: icmp_seq=2 ttl=116 time=3.7 ms  
64 bytes from 8.8.8.8: icmp_seq=3 ttl=116 time=4.2 ms  
64 bytes from 8.8.8.8: icmp_seq=4 ttl=116 time=4.0 ms  
--- 8.8.8.8 ping statistics ---  
5 packets transmitted, 5 packets received, 0% packet loss  
round-trip min/avg/max = 3.7/4.2/5.3 ms 
```

```yaml
# diagnose sniffer packet port6 'ip6'  
Using Original Sniffing Mode  
interfaces=[port6]  
filters=[ip6]  
pcapLOOKUPnet: port6: no IPv4 address assigned  
3.091513 2400:4050:6:0:c0:2:2200:0 -> 2001:db8:b2c::b: 192.0.2.34 -> 8.8.8.8: icmp: echo request  
3.096651 2001:db8:b2c::b -> 2400:4050:6:0:c0:2:2200:0: 8.8.8.8 -> 192.0.2.34: icmp: echo 
```

```txt
reply   
4.091842 2400:4050:6:0:c0:2:2200:0 -> 2001:db8:b2c::b: 192.0.2.34 -> 8.8.8.8: icmp: echo request   
4.095918 2001:db8:b2c::b -> 2400:4050:6:0:c0:2:2200:0: 8.8.8.8 -> 192.0.2.34: icmp: echo reply   
5.092029 2400:4050:6:0:c0:2:2200:0 -> 2001:db8:b2c::b: 192.0.2.34 -> 8.8.8.8: icmp: echo request   
5.095576 2001:db8:b2c::b -> 2400:4050:6:0:c0:2:2200:0: 8.8.8.8 -> 192.0.2.34: icmp: echo reply   
6.092221 2400:4050:6:0:c0:2:2200:0 -> 2001:db8:b2c::b: 192.0.2.34 -> 8.8.8.8: icmp: echo request   
6.096358 2001:db8:b2c::b -> 2400:4050:6:0:c0:2:2200:0: 8.8.8.8 -> 192.0.2.34: icmp: echo reply   
7.092372 2400:4050:6:0:c0:2:2200:0 -> 2001:db8:b2c::b: 192.0.2.34 -> 8.8.8.8: icmp: echo request   
7.096299 2001:db8:b2c::b -> 2400:4050:6:0:c0:2:2200:0: 8.8.8.8 -> 192.0.2.34: icmp: echo reply 
```


Fixed IP mode


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/7e8a3d62061b329a197cb52612671ecbff8c94a19fa2420fd01531569de41cb7.jpg)


# To configure fixed IP mode:

1. Configure the border relay FortiGate: 

```tcl
config system ipv6-tunnel  
edit "VNE-IPV6-2"  
set source 2606:f900:8102:302::2  
set destination 2606:f900:8102:301:8000::  
set interface "port3"  
next  
end  
config system interface  
edit "port3"  
set vdom "root"  
set type physical  
set snmp-index 9  
config ipv6  
set ip6-address 2606:f900:8102:302::2/64  
set ip6-allowaccess ping  
end  
next  
end 
```

2. Configure the CPE FortiGate: 

a. Configure port3 to get an IPv6 address through the delegate: 

```tcl
config system interface
edit "port3"
set vdom "root"
set type physical
set snmp-index 9
config ipv6
set ip6-mode delegated
set ip6-allowaccess ping
set dhcp6-prefix-delegation enable
set ip6-delegated-prefix-iaid 1
set ip6-upstream-interface "port3"
set ip6-subnet ::8000:0:0:0/64
config dhcp6-iapd-list
edit 1
set prefix-hint 2606:f900:8102:301::/64
next
edit 2
set prefix-hint 2606:f900:8102:303::/64
next
end
end
next 
```

```txt
# diagnose ipv ad list | grep port3
dev=13 devname=port3 flag=P scope=0 prefix=64 addr=2606:f900:8102:301:8000:::
preferred=4294967295 valid=4294967295 cstamp=61106 tstamp=61106
dev=13 devname=port3 flag=P scope=253 prefix=64 addr=fe80::e223:ffff:fe67:8e6e
preferred=4294967295 valid=4294967295 cstamp=56882 tstamp=56882 
```

b. Configure the VNE tunnel: 

```txt
config system vne-interface edit "VNE" set interface "port3" set ipv4-address 10.100.100.1 255.255.255.255 set br "2606:f900:8102:302::2" set update-uri "http://test.com" set mode fixed-ip next end 
```

```txt
# diagnose test application vned 1
--  
vdom: root/0, is master, devname=port3 link=1 tun=VNE mode=fixed-ip ssl_cert=Fortinet_Factory
end user ipv6 perfix: 2606:f900:8102:301::/64
interface ipv6 addr: 2606:f900:8102:301:8000:: 
```

HTTP username:   
update url: http://test.com   
host: test.com path: / port:80 ssl: 0   
tunnel br: 2606:f900:8102:302::2   
tunnel ipv6 addr: 2606:f900:8102:301:8000::   
tunnel ipv4 addr: 10.100.100.1/255.255.255.0   
update result:   
Fixed IP rule client: state $\equiv$ succeed retries $= 0$ interval $= 0$ expiry $= 0$ reply_code $= 0$ fqdn=2606:f900:8102:302::2 num $= 1$ cur $= 0$ ttl $= 4294967295$ expiry $= 0$ 2606:f900:8102:302::2   
Fixed IP DDNS client: state $\equiv$ init retries $= 0$ interval $= 10$ expiry $= 4$ reply_code $= 0$ fqdn $\equiv$ test.com num $= 0$ cur $= 0$ ttl $= 0$ expiry $= 0$ 


c. Traffic can now pass through the VNE tunnel:


```txt
execute ping 8.8.8.8  
PING 8.8.8.8 (8.8.8.8): 56 data bytes  
64 bytes from 8.8.8.8: icmp_seq=0 ttl=52 time=5.0 ms  
64 bytes from 8.8.8.8: icmp_seq=1 ttl=52 time=6.4 ms  
64 bytes from 8.8.8.8: icmp_seq=2 ttl=52 time=4.7 ms  
64 bytes from 8.8.8.8: icmp_seq=3 ttl=52 time=4.6 ms  
64 bytes from 8.8.8.8: icmp_seq=4 ttl=52 time=4.6 ms  
--- 8.8.8.8 ping statistics ---  
5 packets transmitted, 5 packets received, 0% packet loss  
round-trip min/avg/max = 4.6/5.0/6.4 mss 
```

```txt
# diagnose sniffer packet port3 'ip6'  
interfaces=[port3]  
filters=[ip6]  
4.319283 2606:f900:8102:301:8000:: -> 2606:f900:8102:302::2: 10.100.100.1 -> 8.8.8.8: icmp: echo request  
4.324193 2606:f900:8102:302::2 -> 2606:f900:8102:301:8000::: 8.8.8.8 -> 10.100.100.1: icmp: echo reply  
5.331276 2606:f900:8102:301:8000:: -> 2606:f900:8102:302::2: 10.100.100.1 -> 8.8.8.8: icmp: echo request  
5.337550 2606:f900:8102:302::2 -> 2606:f900:8102:301:8000::: 8.8.8.8 -> 10.100.100.1: icmp: echo reply  
6.341289 2606:f900:8102:301:8000:: -> 2606:f900:8102:302::2: 10.100.100.1 -> 8.8.8.8: icmp: echo request  
6.345900 2606:f900:8102:302::2 -> 2606:f900:8102:301:8000::: 8.8.8.8 -> 10.100.100.1: icmp: echo reply  
7.351258 2606:f900:8102:301:8000:: -> 2606:f900:8102:302::2: 10.100.100.1 -> 8.8.8.8: icmp: echo request  
7.355743 2606:f900:8102:302::2 -> 2606:f900:8102:301:8000::: 8.8.8.8 -> 10.100.100.1: icmp: echo reply  
8.361257 2606:f900:8102:301:8000:: -> 2606:f900:8102:302::2: 10.100.100.1 -> 8.8.8.8: icmp: echo request  
8.365788 2606:f900:8102:302::2 -> 2606:f900:8102:301:8000::: 8.8.8.8 -> 10.100.100.1: icmp: echo reply 
```

# Seven-day rolling counter for policy hit counters

Instead of storing a single number for the hit count and byte count collected since the inception of each policy, seven numbers for the last seven days and an active counter for the current day are stored. The past seven-day hit count is displayed in the policy list and policy pages. A seven-day bar chart shows statistics on each policy page. This feature is currently supported in firewall and multicast policies, but not security policies. 

# To view the rolling counter information in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy or Policy & Objects $>$ Multicast Policy. 

2. Select a policy and hover over the Bytes, Packets, or Hit Count values to view the tooltip with the corresponding traffic statistics and bar graph (this example uses firewall policies). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/4a74387359a3c8ff5101a1357431c0a626030e2af469538b4ccbfd96b549185f.jpg)


3. Click Edit. The policy traffic statistics appear in the right-hand side of the page. 

4. Use the dropdowns to filter the bar graph data by counter (Bytes, Packets, or Hit Count) and policy type (IPv4, IPv6, or $I P v 4 + I P v 6 )$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/dce003680b43e074179fab6c31c567ec117124ba61fea31557d7625b23617ea4.jpg)


5. Optionally, click Clear Counters to delete the traffic statistics for the policy. 

6. Click OK. 


To view the rolling counter information in the CLI:


```txt
# diagnose firewall iprobe show 100004 2  
idx=2 pkts/bytes=14709/18777329 ASIC_pkts/asic_bytes=8087/10413737 nturbo_pkts/nturbo_bytes=8087/10413737 flag=0x0 hit count:19 (4 7 0 1 1 3 3 0)  
    first:2021-03-02 17:09:00 last:2021-03-08 17:23:40  
established session count:0  
    first est:2021-03-02 17:11:20 last est:2021-03-08 17:23:40 
```

```txt
# diagnose firewall iprote6 show 100004 2
idx=2 pkts/bytes=15698/19307164 ASIC_pkts/asic_bytes=7006/8578911 nt turbo_pkts/nt turbo_
bytes=7006/8578911 flag=0x0 hit count:19 (4 7 0 1 3 2 2 0)
first:2021-03-02 17:10:32 last:2021-03-08 17:23:33
established session count:0
first est:2021-03-02 17:11:43 last est:2021-03-08 17:23:33 
```

# Cisco Security Group Tag as policy matching criteria

The FortiGate can read the Cisco Security Group Tag (SGT) in Ethernet frames, and use them as matching criteria in firewall policies. A policy can match based on the presence of an SGT, or the detection of a specific ID or IDs. 

When a packet with a SGT passes through and a session is established, the ext_header_type=0xc5:0xc5 flag is included in the session table. 

This feature is available in flow mode policies for virtual wire pair policies only. 

# To configure a firewall policy to detect SGTs in Ethernet frames:

```txt
config firewall policy  
edit 1  
set sgt-check {enable | disable}  
set sgt <ID numbers>  
next  
end 
```

# Examples

In these examples, wan1 and wan2 are in a virtual wire pair. Firewall policies are created that pass traffic with SGTs with a specific ID number, any ID number, or either of two specific ID numbers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/39c3103edfa855616ffae30f2e6aec44e328872934e39ec657dd9c31ad28a3df.jpg)


# To configure the virtual wire pair:

```txt
config system virtual-wire-pair edit "test-vwp-1" set member "wan1" "wan2" set wildcard-vlan enable next end 
```

# To configure a firewall policy to match frames that have an SGT with ID 20 and allow them through:

```txt
config firewall policy  
edit 1  
set srcintf "wan1"  
set dstintf "wan2"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set sgt-check enable  
set sgt 20  
next  
end 
```

To configure a firewall policy to match frames that have an SGT with any ID: 

```txt
config firewall policy edit 1 set srcintf"wan1" set dstintf"wan2" set action accept set srcaddr "all" set dstaddr "all" set schedule "always" set service "ALL" set sgt-check enable next end 
```

To configure a firewall policy to match frames that have the SGT with IDs 20 or 21: 

```tcl
config firewall policy  
edit 1  
set srcintf "wan1"  
set dstintf "wan2"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set sgt-check enable  
set sgt 20 21  
next  
end 
```

# Processing only Ethernet frames with a Cisco Security Group Tag

In this example, an Ethernet frame is sent from PC01 with an SGT tag (ID 20), which can pass through to PC05 based on any of the firewall policies in the previous examples. 

# To verify the configuration:

```python
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=10 expire=3593 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=log may_dirty br dst-vis f00  
statistic(bytes/packets/allow_err): org=112/2/1 reply=60/1/1 tuples=2  
tx speed(Bps/kbps): 10/0 rx speed(Bps/kbps): 5/0  
origin->sink: org pre->post, reply pre->post dev=13->10/10->13 gwy=0.0.0.0/0.0.0.0 
```

```txt
hook=pre dir=org act=noop 10.1.1.11:36970->10.1.2.11:80(0.0.0.0:0)  
hook=post dir=reply act=noop 10.1.2.11:80->10.1.1.11:36970(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0)  
dst_mac=00:b0:e1:22:cf:e4  
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=1  
serial=0000183c tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x000001 no_offload  
no_ofld_reason: disabled-by-policy  
ext_header_type=0xc5:0xc5  
total session 1 
```

# Processing Ethernet frames with a Cisco Security Group Tag and VLAN tag

The FortiGate has the ability to process Ethernet frames with both the Cisco Security Group Tag and VLAN tag. 

In this example, PC02 is connected to a switch port configured for VLAN 2. An Ethernet frame is sent from PC02 with an SGT tag (ID 20) and VLAN ID (2), which can pass through to PC05 based on any of the firewall policies in the previous examples. 

# To verify the configuration:

1. Check the session list: 

```txt
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=2007 expire=3482 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=may_dirty br  
statistic(bytes/packets/allow_err): org=164/3/1 reply=120/2/1 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0  
hook=pre dir=org act=noop 10.1.1.11:36970->10.1.2.11:80(0.0.0.0:0)  
hook=post dir=reply act=noop 10.1.2.11:80->10.1.1.11:36970(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=1 pol_uuididx=572 auth_info=0 chk_client_info=0 vd=0  
serial=0432fb8f tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
vlanid=2  
npu_state=0x400001 no_offload  
no_ofld_reason: disabled-by-policy  
ext_header_type=0xc5:0xc5 
```

2. Perform a packet capture on PC05 (Wireshark is used in this example) and check that the packet includes the VLAN ID and Cisco SGT fields. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ac39538077db5aeee04ee1c6418d03ab53768b43f20e894f57bdf184d166067f.jpg)


# Virtual patching on the local-in management interface

Virtual patching is a method of mitigating vulnerability exploits by using the FortiGate’s IPS engine to block known vulnerabilities. Virtual patching can be applied to traffic destined to the FortiGate by applying the FMWP (Firmware Virtual Patch) database to the local-in interface using local-in policies. Attacks geared towards GUI and SSH management access, for example, can be mitigated using the FMWP database pushed from FortiGuard, thereby virtually patching these vulnerabilities. 

When the virtual-patch option is enabled in a local-in policy, the IPS engine queries the FortiGuard API server to: 

l Obtain a list of vulnerabilities targeting the FortiGate on a particular version 

Determine whether the session destined to the local-in interface on the FortiGate requires a scan by identifying and tagging services in the session. The session's port number and protocol are used to identify the services. Currently only Agentless VPN and web GUI services are tagged in a session. 

If a tagged session lacks vulnerability signatures for the FortiOS version, then the IPS engine bypasses the session. This optimizes performance by only scanning and dropping sessions that are exploiting a vulnerability. 

# To configure virtual patching:

```txt
config firewalllocal-in-policy editid> setactionaccept setvirtual-patch{enable|disable} next   
end 
```

The FortiGate must have a valid FMWR (Firmware) license to install the FMWP database. The FMWP database can be viewed by running the diagnose autoupdate versions command. 

```txt
diagnose autoupdate versions   
FMWP Definitions   
Version: 23.00084 signed   
Contract Expiry Date: Wed Jan 1 2031   
Last Updated using manual update on Wed Sep 6 15:19:11 2023   
Last Update Attempt: Wed Sep 6 15:40:08 2023   
Result: No Updates 
```

Once virtual-patch is enabled, the WAD process will periodically query vulnerability items from the FortiGuard API server at "productapi.corp.fortinet.com" and forward it to IPS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/292fcebeae6987a7d23679753c292f6cf843d8a5655e54a41ed5cc9c63ffcb9f.jpg)


For Agentless VPN and ZTNA connections that terminate on the FortiGate from a client that is using a client certificate, enabling virtual-patch will cause the connection to fail. Do not enable virtual-patch if you are using either of these configurations. 

# Sample vulnerability item found on the FortiGuard API server

```json
{"ID":918630,"product":"fortios","vendor":"fortinet","max_version":"7.2.5","min_version":"7.2.0","severity":"high","vuln_type":"Format String","refs":"https://www.fortiguard.com/psirt/FG-IR-23-137"],"description":"This indicates detection of a Zero-Day vulnerability protected by a signature from Fortinet's FortiGuard Labs. This signature should help mitigate the threat proactively both prior to, and after an official statement is available from the vendor. Once an official advisory or statement is available from the vendor, the signature name and its description will be updated to provide more details regarding this vulnerability. Further details may also be made available in an advisory on FortiGuard Center (http://www.fortiguard.com),"patch_sig_id":10004065,"patch_sig_ids":[], "detection_sig_ids":null,"date-added":"2023-08-22T13:09:11","date UPDATED":"2023-08-22T13:09:11"} 
```

FortiGuard can be queried from the FortiOS CLI for a list of vulnerability rules while specifying parameters for the vendor, version, product, and model by running the diagnose wad dev-vuln query command. For example, to query Fortinet Inc.'s FortiOS 7.2.5: 

```python
# diagnose wad dev-vuln query vendor=fortinet&version=7.2.5&product=fortios
Dev-Vuln Lookup result: success, cache: found, fgd: unknown, item: 0x7fb474e0b4a0
Vulnerability details:
info entry (1):
    'vendor' = fortinet
    'product' = fortios
    'model' = N/A
    'version.min' = 7.2.0
    'version.max' = 7.2.5
    'firmware' = N/A
    'build' = N/A
    'date-added' = 2023-08-22T13:09:11
    'date UPDATED' = 2023-08-22T13:09:11
    'sig_id' = 10004065
    'vuln_id' = 918630
    'severity' = 3 
```

After receiving the vulnerability rules from the WAD process, the IPS engine marks them as virtual patch rules mapped to each CVE vulnerability signature. For example: 

FortiOS.NodeJS.Proxy.Authentication.Bypass(CVE-2022-40684) 

FortiOS.SSL.VPN.Web.Portal.Password.Improper.Authentication(CVE-2018-13382) 

FortiOS.SSL.VPN.Web.Protoal.Pathname.Information.Disclosure(CVE-2018-13379) 

# To show the list of available FMWP signatures from the FMWP database:

```yaml
get rule fmwp status  
rule-name: "FortiOS.Fclicense.Daemon.Format.String."  
rule-id: 10004067  
rev: 23.082  
date: 1697644800  
action: block  
status: enable  
log: disable  
log-packet: disable  
severity: 3.high  
service: TCP, HTTP  
location: server  
os: Linux  
application: Other  
rate-count: 0  
rate-duration: 0  
rate-track: none  
rate-mode: continuous  
vuln_type: Format String  
CVE: 202329181  
fos_comp: Web-GUI 
```

The following are the diagnose commands: 

```markdown
# diagnose ips vpatch {fmwp-status | fmwp-enable-all | fmwp-reset} 
```

```txt
fmwp-status Shows the current status of enabled FMWP signatures.  
fmwp-enable-all Enable all FMWP signatures in FMWP database.  
fmwp-reset Revert the results of fmwp-enable-all. 
```

# Example

In this example, virtual patching is enabled for the local-in policy and the following scenarios are described: 

l FortiGate with an Agentless VPN vulnerability 

l FortiGate with a web GUI vulnerability 

l FortiGate with both an Agentless VPN and web GUI vulnerability 

# To enable virtual patching:

1. Enable virtual patching in the local-in policy: 

```txt
config firewall local-in-policy edit 1 set intf "port2" set srcaddr "all" set dstaddr "all" 
```

```ocaml
set action accept set service "ALL" set schedule "always" set virtual-patch enable next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/58a54a270b48d7a8ce889fb07e763abdc6b8c26a53f4eb3ab5d47a61399b1d4a.jpg)


For enabling virtual patching in a local-in policy in the GUI, see Local-in policy on page 1729. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/72d8358c615135f70549a9e5c53b39e9edb6c18a82494cb921c7c8b1eb54fec6.jpg)


Because the IPS engine can currently only tag services related to Agentless VPN and web GUI signatures, all other protocols are scanned when service is set to ALL. However, you can bypass scanning of other protocols, such as SSH and FTP, by setting service to only HTTPS. 

2. Observe the outcome of the following scenarios: 

l In this example, FortiOS has an Agentless VPN vulnerability. The IPS engine drops Agentless VPN traffic to the local-in interface on the FortiGate and bypasses web GUI traffic. Traffic for other services is scanned and passed to the interface. 

Following is a log of the Agentless VPN traffic that was dropped because of the vulnerability. Bypassed web GUI traffic did not generate any logs. 

```txt
diagnose ips vpatch fmwp-status  
Enabled FMWP signatures: 3  
10002887 FortiOS SSL-VPN.Heap.Bufferer.Overflow.  
1: date=2023-11-07 time=14:53:44 eventtime=1699325624346021995 tz="+1200"  
logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="critical" srcip=10.1.100.22 srccountry="Reserved" dstip=10.1.100.1  
dstcountry="Reserved" srcintf="port2" srcintfrole="undefined" dstintf="root"  
dstintfrole="undefined" sessionid=284 action="dropped" proto=6 service="HTTPS" policyid=1  
attack="FortiOS SSL-VPN.Heap buffers.Overflow." srcport=53250 dstport=11443  
hostname="myfortigate.example" url="/error" httpmethod="POST" direction="outgoing"  
attackid=10002887 ref="http://www.fortinet.com/ids/VID10002887" incidentserialno=99614721  
msg="vPatch: FortiOS SSL-VPN.HeapBuffer.Overflow." crscore=50 caction=4096  
crlevel="critical" 
```

l In this example, FortiOS has a web GUI vulnerability. The IPS engine drops web GUI traffic to the local-in interface on the FortiGate and bypasses Agentless VPN traffic. Traffic for other services is scanned and passed to the interface. 

Following is a log of the web GUI traffic that was dropped because of the vulnerability. Bypassed Agentless VPN traffic did not generate any logs. 

```txt
diagnose ips vpatch fmwp-status Enabled FMWP signatures: 2 
```

```txt
10002156 FortiOS NodeJS. Proxy. Authentication. Bypass. 
```

10002890 FortiOS.HTTPD.Content-Length.Memory.Corruption. 

1: date=2023-11-07 time=14:55:15 eventtime=1699325715311370215 tz="+1200" logid="0419016384" type $^ { \ast = }$ "utm" subtype $=$ "ips" eventtype $=$ "signature" level $=$ "alert" vd="root" severity="critical" srcip=10.1.100.22 srccountry $\mathbf { \equiv } =$ "Reserved" dstip=10.1.100.1 dstcountry="Reserved" srcintf="port2" srcintfrole $=$ "undefined" dstintf="root" dstintfrole $=$ "undefined" sessionid $\scriptstyle = 3 6 4$ action="dropped" proto ${ \ = } 6$ service $=$ "HTTPS" policyid=1 attack="FortiOS.NodeJS.Proxy.Authentication.Bypass." srcport=53622 dstport $= 4 4 3$ hostname="127.0.0.1:9980" url ${ . } =$ "/api/v2/cmdb/system/admin" agent $=$ "Node.js" httpmethod $=$ "GET" direction="outgoing" attackid=10002156 ref="http://www.fortinet.com/ids/VID10002156" incidentserialno=99614722 msg="vPatch: FortiOS.NodeJS.Proxy.Authentication.Bypass." crscore $\mathtt { \Gamma } = 5 \mathtt { \theta }$ craction=4096 crlevel="critical" 

l In this example, FortiOS has an Agentless VPN and a web GUI vulnerability. The IPS engine drops both Agentless VPN and web GUI traffic to the local-in interface on the FortiGate. Traffic for other services is scanned and passed to the interface. 

Following is a log of the Agentless VPN and web GUI traffic that was dropped because of the vulnerability. 

# diagnose ips vpatch fmwp-status Enabled FMWP signatures: 3 

10002156 FortiOS.NodeJS.Proxy.Authentication.Bypass. 10002887 FortiOS.SSL-VPN.Heap.Buffer.Overflow. 10002890 FortiOS.HTTPD.Content-Length.Memory.Corruption. 

1: date=2023-11-07 time=06:42:44 eventtime=1699296164649894963 $\scriptstyle \mathbf { t } z = { \mathbf { " } } + 1 2 { \boldsymbol { \theta } } { \boldsymbol { \theta } } { \mathrm { ' } }$ " logid="0419016384" type $=$ "utm" subtype $^ { \prime = }$ "ips" eventtype $=$ "signature" level $=$ "alert" vd="root" severity="critical" srcip=10.1.100.22 srccountry $\mathbf { \equiv } =$ "Reserved" dstip=10.1.100.1 dstcountry $^ { \prime } =$ "Reserved" srcintf="port2" srcintfrole $=$ "undefined" dstintf="root" dstintfrole $=$ "undefined" sessionid=1094 action $\mid =$ "dropped" proto ${ } = 6$ service $=$ "HTTPS" policyid=1 attack="FortiOS.SSL-VPN.Heap.Buffer.Overflow." srcport=44164 dstport=10443 hostname $^ { \ast = }$ "myfortigate.example" url $=$ "/error" httpmethod $=$ "POST" direction $=$ "outgoing" attackid=10002887 ref="http://www.fortinet.com/ids/VID10002887" incidentserialno $=$ 116392250 msg="vPatch: FortiOS.SSL-VPN.Heap.Buffer.Overflow." crscore $= 5 0$ craction=4096 crlevel $=$ "critical" 

2: date $^ { \ast = }$ 2023-11-07 time=06:42:09 eventtime=1699296129458704870 tz="+1200" logid="0419016384" type $=$ "utm" subtype $^ { \prime = }$ "ips" eventtype $=$ "signature" level $=$ "alert" vd="root" severity $^ { \prime } =$ "critical" srcip=10.1.100.22 srccountry $\mathbf { \equiv } =$ "Reserved" dstip=10.1.100.1 dstcountry $^ { \prime } =$ "Reserved" srcintf="port2" srcintfrole $=$ "undefined" dstintf="root" dstintfrole $^ { \ast = }$ "undefined" sessionid=1066 action $\mid =$ "dropped" proto ${ } = 6$ service $=$ "HTTPS" policyid=1 attack="FortiOS.NodeJS.Proxy.Authentication.Bypass." srcport=42352 dstport=443 hostname="127.0.0.1:9980" url="/api/v2/cmdb/system/admin" agent="Node.js" httpmethod="GET" direction="outgoing" attackid=10002156 ref="http://www.fortinet.com/ids/VID10002156" incidentserialno=116392236 msg="vPatch: FortiOS.NodeJS.Proxy.Authentication.Bypass." crscore $\mathtt { \Gamma } = 5 \mathtt { \theta }$ craction=4096 crlevel $=$ "critical" 

# Air-gapped and closed networks

In air-gapped and closed networks, it is possible to bypass direct queries to the FortiGuard server for vulnerability items by using a FortiManager as an override server. This defers the FortiGuard queries to the 

FortiManager, and FortiGate only talks to the FortiManager inside the closed network. 

For information about how this is configured, see Using FortiManager as an override server for IoT query services on page 3840. 

# Configuring PCP port mapping with SNAT and DNAT

FortiOS supports the Port Control Protocol (PCP) by allowing the FortiGate to act as a PCP server, and dynamically manage network addresses and port translations for PCP clients. The PCP server must be enabled with a pool (config system pcp-server). In the firewall policy, enable either pcp-outbound or pcpinbound mode and assign the pool. 

```txt
config system pcp-server  
set status {enable | disable}  
config pools  
edit <name>  
    set client-subnet <ip_address/subnet>  
    set ext-uintf <string>  
    set extip ip)[-<ip>]  
    set exitport <port></port]  
    set minimal-l lifetime <integer>  
    set maximal-l lifetime <integer>  
    set client-mapping-limit <integer>  
    set mapping-filter-limit <integer>  
    set allow-opcode {map peer announce}  
    set third-party {allow | disallow}  
    set multicast-announcement {enable | disable}  
    set announcement-count <integer>  
    set int1-uintf <string>  
    set recycle-delay <integer>  
    next  
end  
end 
```

<table><tr><td>client-subnet &lt;ip_address/subnet&gt;</td><td>Enter the IP address with subnet from which PCP requests are accepted.</td></tr><tr><td>ext-ntf &lt;string&gt;</td><td>Enter the external interface name.</td></tr><tr><td>extip &lt;ip&gt;[-&lt;ip&gt;]</td><td>Enter the IP address or address range on the external interface to map to an address on the internal network.</td></tr><tr><td>exportport &lt;port&gt;[-&lt;port&gt;]</td><td>Enter the incoming port number or port range to map to a port number on the internal network.</td></tr><tr><td>minimal-l lifetime &lt;integer&gt;</td><td>Set the minimal lifetime of a PCP mapping, in seconds (60 - 300, default = 120).</td></tr><tr><td>maximal-l lifetime &lt;integer&gt;</td><td>Set the maximal lifetime of a PCP mapping, in seconds (3600 - 604800, default = 86400).</td></tr><tr><td>client-mapping-limit &lt;integer&gt;</td><td>Mapping limit per client (0 - 65535, default = 0, 0 = unlimited).</td></tr><tr><td>mapping-filter-limit
&lt;integer&gt;</td><td>Filter limit per mapping (0 - 5, default = 1).</td></tr><tr><td>allow-opcode {map peer announce}</td><td>Set the allowed PCP Opcode:
• map: allow MAP Opcode
• peer: allow PEER Opcode
• announce: allow ANNOUNCE Opcode</td></tr><tr><td>third-party {allow | disallow}</td><td>Allow/disallow the third-party option.</td></tr><tr><td>multicast-announcement {enable | disable}</td><td>Enable/disable multicast announcements.</td></tr><tr><td>announcement-count &lt;integer&gt;</td><td>Set the number of multicast announcements (3 - 10, default = 3).</td></tr><tr><td>int1-intf &lt;string&gt;</td><td>Enter the internal interface name.</td></tr><tr><td>recycle-delay &lt;integer&gt;</td><td>Set the minimum delay the PCP server will wait before recycling mappings that have expired, in seconds (0 - 3600, default = 0).</td></tr></table>

The following topology is used to demonstrate two use cases of PCP mapping: with SNAT and DNAT. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/8e0392fa12c4e9409543d0dfdde1da8616f76093e1bc10e0dcb12ed55c801db8.jpg)


# Example 1: PCP mapping with SNAT

This example demonstrates how PCP mapping works with SNAT. In the FortiGate PCP server settings, the pcp-pool1 pool is applied in the firewall policy with pcp-outbound mode. A PCP request is sent from Client-1 to the FortiGate to create PCP outbound mapping. When traffic is sent from Client-1 to Client-2, SNAT is performed by the PCP outbound mapping. 

# To configure the FortiGate as a PCP server:

1. Configure the PCP server settings: 

```txt
config system pcp-server  
set status enable  
config pools  
edit "pcp-pool1"  
set client-subnet "10.1.100.41/32"  
set ext-intf "wan1"  
set extip 172.16.200.231  
set extport 50000-51000  
set int1-intf "wan2"  
next  
end  
end 
```

2. Configure the firewall policy: 

```txt
config firewall policy edit 999 set name "Outbound-pcp-policy999" set srcintf "wan2" set dstintf "wan1" set action accept set srcaddr "all" set dstaddr "all" set srcaddr6 "all" set dstaddr6 "all" set schedule "always" set service "ALL" set logtraffic all set auto-asic-offload disable set nat enable set pcp-outbound enable set pcp-poolname "pcp-pool1" next end 
```

# To verify the configuration:

1. Generate a PCP peer request from Client-1 (10.1.100.41) to the FortiGate. 

2. Verify the client's PCP request to the PCP server. In this example, an PCP client was installed on Ubuntu: 

```batch
root@pc41:~# pcp -i 10.1.100.41:41111 -p 172.16.200.55:80 -s 10.1.100.8 
```

3. On the FortiGate, verify the PCP outbound mappings list: 

```txt
# diagnose firewall pcp-mapping list outbound  
PCP outbound mappings (vdom=root):  
pool:1 nonce:04307eb4037e0448317dc8b7 protocol:6 duration:8 lifetime:900 expiry:893  
int1:10.1.100.41:41111 ext:172.16.200.231:50000 remote:172.16.200.55:80 
```

4. Send HTTP traffic that passes through the FortiGate and access Client-2 (172.16.200.55:80) from Client-1. 

5. On the FortiGate, verify the session list. The source IP address of  Client-1 is translated to 172.16.200.231:50000, which follows the PCP outbound mapping: 

```txt
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=8 expire=3599 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty f00 pcp_outbound  
statistic(bytes/packets/allow_err): org=1812/33/1 reply=124168/92/1 tuples=2  
tx speed(Bps/kbps): 204/1 rx speed(Bps/kbps): 13998/111  
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=172.16.200.55/10.1.100.41 
```

```txt
hook = post dir = org act = smat 10.1.100.41:41111 -> 172.16.200.55:80(172.16.200.231:50000)
hook = pre dir = reply act = smat 172.16.200.55:80 -> 172.16.200.231:50000(10.1.100.41:41111)
pos / (before, after) 0 / (0, 0), 0 / (0, 0)
misc = 0 policy_id = 999 pol_uuididx = 677 auth_info = 0 chk_client_info = 0 vd = 0
serial = 0000b4f8 tos = ff/ff app_list = 0 app = 0 url_cat = 0
rpdb_link_id = 0000000 ngfwid = n/a
npu_state = 0x400001 no_offload
no_ofld_reason: disabled-by-policy
total session 1 
```

6. Send HTTP traffic that passes through the FortiGate and access another server from Client-1. 

7. On the FortiGate, verify the session list. This time, the source IP address of  Client-1 is not translated to 172.16.200.231:50000, since the traffic does not match the existing PCP outbound mapping: 

```txt
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=6 expire=3596 timeout=3600 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty f00  
statistic(bytes/packets/allow_err): org=1449/26/1 reply=98808/72/1 tuples=2  
tx speed(Bps/kbps): 215/1 rx speed(Bps/kbps): 14703/117  
origin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=172.16.200.155/10.1.100.41  
hook=post dir=org act=snat 10.1.100.41:41111->172.16.200.155:80(172.16.200.8:41111)  
hook=pre dir=reply act=dnat 172.16.200.155:80->172.16.200.8:41111(10.1.100.41:41111)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=999 pol_uuid_idx=677 auth_info=0 chk_client_info=0 vd=0  
serial=0000b596 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x400001 no_offload  
no_ofld_reason: disabled-by-policy  
total session 1 
```

# Example 2: PCP mapping with DNAT

This example demonstrates how PCP mapping works with DNAT. In the FortiGate PCP server settings, the pcp-pool1 pool is applied in the firewall policy with pcp-inbound mode. A PCP request is sent from Client-1 to the FortiGate to create PCP inbound mapping. When traffic is sent from Client-2 to access the external IP of Client-1 (172.16.200.231:50000), traffic passes by due to the PCP inbound mapping. 

# To configure the FortiGate as a PCP server:

1. Configure the PCP server settings: 

```tcl
config system pcp-server  
set status enable  
config pools  
edit "pcp-pool1"  
set client-subnet "10.1.100.41/32" 
```

```batch
setext-intf"wan1" setextip172.16.200.231 setexport50000-51000 setint1-intf"wan2" next end end 
```

2. Configure the firewall policy: 

```txt
config firewall policy edit 998 set name"Inbound-pcp-policy998" set srcintf "wan1" set dstintf "wan2" set action accept set srcaddr "all" set dstaddr "all" set srcaddr6 "all" set dstaddr6 "all" set schedule "always" set service "ALL" set logtraffic all set auto-asic-offload disable set nat enable set pcp-inbound enable set pcp-poolname "pcp-pool1" next end 
```

# To verify the configuration:

1. Generate a PCP peer request from Client-1 (10.1.100.41) to the FortiGate. 

2. Verify the client's PCP request to the PCP server. In this example, an PCP client was installed on Ubuntu: 

```batch
root@pc41:~# pcp -i 10.1.100.41:80 -s 10.1.100.8 
```

3. On the FortiGate, verify the PCP inbound mappings list: 

```txt
# diagnose firewall pcp-mapping list inbound  
PCP inbound mappings (vdom=root):  
pool:1 nonce:35e2ff035b959f7a4e669791 protocol:6 duration:3 lifetime:900 expiry:900  
int1:10.1.100.41:80 ext:172.16.200.231:50000 
```

4. From Client-2 (172.16.200.55:80), send traffic that passes through the FortiGate and access the external IP of Client-1 (172.16.200.231:50000). 

5. On the FortiGate, run a sniffer trace. The traffic is allowed through policy 998, and the destination IP:port is translated from 172.16.200.231:50000 to 10.1.100.41:80, which follows the PCP inbound mapping: 

```csv
# diagnose sniffer packet any 'tcp and port 50000 or port 80' 4
interfaces=[any]
filters=[tcp and port 50000 or port 80]
2.959915 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: syn 3480016601
2.960051 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: syn 3480016601
2.960390 wan2 in 10.1.100.41.80 -> 10.1.100.8.43284: syn 2813145613 ack 3480016602
2.960447 wan1 out 172.16.200.231.50000 -> 172.16.200.55.43284: syn 2813145613 ack 3480016602
2.960644 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: ack 2813145614
2.960664 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: ack 2813145614
2.961194 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: psh 3480016602 ack 2813145614
2.961209 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: psh 3480016602 ack 2813145614
2.961516 wan2 in 10.1.100.41.80 -> 10.1.100.8.43284: ack 3480016686
2.961533 wan1 out 172.16.200.231.50000 -> 172.16.200.55.43284: ack 3480016686
2.993623 wan2 in 10.1.100.41.80 -> 10.1.100.8.43284: psh 2813145614 ack 3480016686
2.993637 wan1 out 172.16.200.231.50000 -> 172.16.200.55.43284: psh 2813145614 ack 3480016686
2.993947 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: ack 2813145875
2.993962 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: ack 2813145875
2.995677 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: fin 3480016686 ack 2813145875
2.995691 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: fin 3480016686 ack 2813145875
2.996059 wan2 in 10.1.100.41.8O -> 1O.l.IOO.O.O.O.O: fin 28I3I4587S ack 348OoI6687
2,996O75 wanl out 172, Ie . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ..
2,996Z3O wanl in 172, Ie . . . . . . . . . . . . . . . . . . . . .
2,996Z45 wanl out 1O.l.Ioo.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o o 
```

Only traffic matching the PCP inbound mapping will be forwarded by policy 998. Any other traffic is dropped. 

# Refreshing active sessions for specific protocols and port ranges per VDOM in a specified direction

Active sessions can be refreshed for specific protocols and port ranges per VDOM in a specified direction. This option can help prevent potential denial of service (DoS) attacks by controlling the direction of traffic that refreshes existing sessions. 

```ruby
config system session-ttl
    config port
        edit <id>
            set protocol <integer>
                set timeout <timeout_value>
                    set refresh-direction {both | outgoing | incoming}
    next
    end
end 
```

Setting the refresh-direction to outgoing will use the original direction, while incoming will use the reply direction. To refresh in both directions, select both. 

# Example

In this example, active sessions for UDP port 5001 will be refreshed in the incoming direction. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/5af12409aa14c22c95f4ed2847f5f8558bdff8b07d454dd1e79747f8494169b3.jpg)


# To refresh active sessions for UDP port 5001 in the incoming direction:

1. Configure the global session TTL timer: 

```txt
config system session-ttl  
set default 3600  
config port  
edit 5001  
set protocol 17  
set timeout 5001  
set refresh-direction incoming  
set start-port 5001  
set end-port 5001  
next  
end  
end 
```

2. Send UDP 5001 traffic from the client to the server. 

3. Verify the session table: 

```python
# diagnose sys session list  
session info: proto=17 proto_state=00 duration=77 expire=4923 timeout=5001 refresh_dir=reply  
flags=00000000 socktype=0 socketport=0 av_idx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=log may_dirty f00  
statistic(bytes/packets/allow_err): org=58/2/1 reply=0/0/0 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=18->17/17->18 gwy=172.16.200.55/0.0.0.0  
hook=post dir=org act=snat 10.1.100.41:2041->172.16.200.55:5001(172.16.200.10:62458)  
hook=pre dir=reply act=dnat 172.16.200.55:5001->172.16.200.10:62458(10.1.100.41:2041)  
src_mac=00:0c:29:b6:e8:be dst_mac=00:0c:29:92:89:96  
misc=0 policy_id=99 pol_uuid_idx=1501 auth_info=0 chk_client_info=0 vd=0  
serial=00005071 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
total session: 1 
```

The timeout and refresh for the reply direction are attached to the session. 

4. Send UDP 5001 traffic again from the client to the server. 

5. Verify the diagnostics. 

a. Run the sniffer trace: 

```markdown
# diagnose sniffer packet any 'udp and port 5001' 4   
interfaces=[any]   
filters=[udp and port 5001]   
3.387747 wan2 in 10.1.100.41.2041 -> 172.16.200.55.5001: udp 1   
3.387757 wan1 out 172.16.200.10.62458 -> 172.16.200.55.5001: udp 1 ^C   
2 packets received by filter   
0 packets dropped by kernel 
```

b. Verify the session table: 

```python
# diagnose sys session list  
session info: proto=17 proto_state=00 duration=119 expire=4881 timeout=5001 refresh_dir-reply flags=00000000 socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=log may_dirty f00  
statistic(bytes/packets/allow_err): org=116/4/1 reply=0/0/0 tuples=2  
tx speed(Bps/kbps): 1/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=18->17/17->18 gwy=172.16.200.55/0.0.0.0  
hook=post dir=org act=snat 10.1.100.41:2041->172.16.200.55:5001(172.16.200.10:62458)  
hook=pre dir-reply act=dnat 172.16.200.55:5001->172.16.200.10:62458(10.1.100.41:2041)  
src_mac=00:0c:29:b6:e8:be dst_mac=00:0c:29:92:89:96  
misc=0 policy_id=99 pol_uuid idx=1501 auth_info=0 chk_client_info=0 vd=0  
serial=00005071 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
total session: 1 
```

As the traffic flows from the client to the server (outgoing), the expiration timer continues to count down and is not refreshed. 

6. Send reverse UDP 5001 traffic from the server to the client. 

7. Verify the diagnostics again. 

a. Run the sniffer trace: 

```txt
# diagnose sniffer packet any 'udp and port 62458 or port 2041' 4 interfaces=[any] filters=[udp and port 62458 or port 2041] 3.237328 wan1 in 172.16.200.55.5001 -> 172.16.200.10.62458: udp 1 3.237339 wan2 out 172.16.200.55.5001 -> 10.1.100.41.2041: udp 1 ^C 2 packets received by filter 0 packets dropped by kernel 
```

b. Verify the session table: 

```txt
# diagnose sys session list  
session info: proto=17 proto_state=01 duration=1710 expire=4995 timeout=5001 refresh_dir-reply flags=00000000 socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=log may_dirty f00  
statistic(bytes/packets/allow_err): org=116/4/1 reply=116/4/1 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=18->17/17->18  
gwy=172.16.200.55/10.1.100.41  
hook=post dir=org act=snat 10.1.100.41:2041->172.16.200.55:5001(172.16.200.10:62458)  
hook=pre dir-reply act=dnat 172.16.200.55:5001->172.16.200.10:62458(10.1.100.41:2041)  
src_mac=00:0c:29:b6:e8:be dst_mac=00:0c:29:92:89:96  
misc=0 policy_id=99 pol_uuididx=1501 auth_info=0 chk_client_info=0 vd=0  
serial=00005071 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=00000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
total session: 1 
```

As the traffic flows from the server to the client (incoming), the expiration timer is refreshed. 

# Per-policy disclaimer messages

FortiOS supports a customizable captive portal to direct users to install or enable required software. 

Per-policy custom disclaimers in each VDOM are supported. For example, you may want to configure three firewall policies, each of which matches traffic from endpoints with different FortiClient statuses: 

<table><tr><td>Endpoint status</td><td>FortiOS behavior</td></tr><tr><td>Endpoint does not have FortiClient installed.</td><td>Traffic matches a firewall policy that displays an in-browser warning to install FortiClient from the provided link.</td></tr><tr><td>Endpoint has FortiClient installed, registered to EMS, and connected to the FortiGate.</td><td>Traffic matches a dynamic firewall policy which allows the endpoint to reach its destination via this policy.</td></tr><tr><td>Endpoint is deregistered from EMS and disconnected from the FortiGate.</td><td>Traffic matches another dynamic firewall policy that displays warning to register FortiClient to EMS.</td></tr></table>

The replacement message groups and policy disclaimer settings must be enabled. 

# To enable per-policy disclaimer messages in the GUI:

1. Go to System $>$ Feature Visibility. 

2. Enable Replacement Message Groups and Policy Disclaimer. 

3. Click Apply. 

# To enable per-policy disclaimer messages in the CLI:

```txt
config system global set gui-replacement-message-groups enable end 
```

```txt
config system settings set gui-policy-disclaimer enable end 
```

# To configure per-policy disclaimers in the GUI:

1. Ensure the per-policy disclaimer messages option is enabled. 

2. Go to Policy & Objects $>$ Firewall Policy. 

3. Edit the policy that applies when an endpoint does not have FortiClient installed. 

4. Under Disclaimer Options, enable Display Disclaimer and Customize Messages. 

5. Add a replacement message group: 

a. Select an existing replacement message group from the dropdown and click Edit Disclaimer Message. 

b. Click Create, enter a name, and click OK. Select the replacement message group and click Edit Disclaimer Message. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/18a52a49df1c1373dfca9dfa8bd8bb2a883a99c1c44a890a475fe279abea73e0.jpg)


6. Edit the message to warn users to install FortiClient, and provide the FortiClient download link. 

7. Click Save. 

8. Repeat the above steps for each policy that requires a custom disclaimer message. 


To configure per-policy disclaimers in the CLI:


```txt
config firewall policy edit 1 set name "111" set srcintf "port12" set dstintf "port11" set srcaddr "all" set dstaddr "pc155_address" set action accept set schedule "always" set service "ALL" set wsso disable set groups "ems_03_group" set disclaimer enable set replacmsg-override-group "test" set nat enable next edit 4 set name "44" set srcintf "port12" set dstintf "port11" set srcaddr "all" set dstaddr "pc5-address" set action accept set schedule "always" set service "ALL" set wsso disable set groups "ems_03_group" set disclaimer enable set replacmsg-override-group "test2" set nat enable next edit 6 set name "66" set srcintf "port12" set dstintf "port11" set srcaddr "all" set dstaddr "all" set status disable set schedule "always" set service "ALL" set logtraffic all set fsso disable set block-notification enable set replacmsg-override-group "endpoint-override" next end 
```

# Full cone NAT for fixed port range IP pools

Full cone Network Address Translation (NAT) support is added for Fixed Port Range (FPR) IP pools. It allows all external hosts to send packets to internal hosts through a mapped external IP address and port, enhancing connectivity and communication efficiency. Full cone NAT is also known as Endpoint Independent Filtering (EIF). 

To enable full cone NAT, enable the permit-any-host command when configuring the FPR IP pool. 

```txt
config firewall1 ippool
edit <name>
    set type fixed-port-range
    set permit-any-host {enable | disable}
    next
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/b6e9441fede2c503cc921b949f119ef6de26751e0f8a3375ff45ce94531b3260.jpg)


Only UDP is supported for full cone NAT. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/b8d2cd96a2b69aa65824758c1883b0efad6bfcb9b85aca2f3a176f2876334218.jpg)


In this example, a NAT44 FPR IP pool with permit-any-host enabled is created and applied to a policy. The packet is sent from Client1 to Server1 that hits the policy. The session list is checked for the NAT IP address and port, 172.16.201.3 and 1033. The expectation session list is checked to see that the session will be used to allow access to the NAT IP address and port from any other external host, such as Server2. The packet sent from Server2 to the NAT IP address and port is forwarded to Client1. 

# To configure and check the full cone IP pool:

1. Create an IP pool with full cone NAT: 

```txt
config firewall1ppool edit"test-new-fpr-ippool-1" set type fixed-port-range set startup 172.16.201.3 set endip 172.16.201.4 set startport 1024 set endpoint 1087 set source-startip 10.1.100.41 set source-endip 10.1.100.42 set port-per-user 64 set permit-any-host enable set comments "test" 
```

```txt
next end 
```

2. Use the IP pool with full cone NAT in a policy: 

```tcl
config firewall policy  
edit 7  
set name "policy-fpr-ippool"  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set auto-asic-offload disable  
set nat enable  
set ippool enable  
set poolname "test-new-fpr-ippool-1"  
next  
end 
```

3. Check the session list: 

```txt
# diagnose sys session list  
session info: proto=17 proto_state=00 duration=65 expire=175 timeout=0 refresh_dir=both  
flags=00000000 socktype=0 socketport=0 avidx=0 use=5  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty f00  
statistic(bytes/packets/allow_err): org=58/2/1 reply=0/0/0 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0  
hook=post dir=org act=snat 10.1.100.41:20041->172.16.200.155:2156(172.16.201.3:1033)  
hook=pre dir-reply act=dnat 172.16.200.155:2156->172.16.201.3:1033(10.1.100.41:20041)  
misc=0 policy_id=7 pol_uuididx=8173 auth_info=0 chk_client_info=0 vd=0  
serial=0001fb57 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
total session: 1 
```

4. Check the expectation session list: 

```ini
# diagnose sys session list expectation  
session info: proto=17 proto_state=00 duration=74 expire=-44 timeout=0 refresh_dir=both  
flags=00000000 socktype=0 sockport=0 avidx=0 use=2  
origin-shaper=  
reply-shaper= 
```

```txt
per_ip_shaper=   
class_id \(= 0\) ha_id \(= 0\) policy_dir \(= 0\) tunnel=/vlan_cos \(= 255 / 255\)   
state \(\equiv\) new log f31   
statistic(bytes/packets/allow_err): org \(= 0 / 0 / 0\) reply \(= 0 / 0 / 0\) tuples \(= 2\)   
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0   
orgin->sink: org pre->post, reply pre->post dev \(= 8 - > 7 / 7 - > 8\) gwy \(= 0.0.0.0 / 0.0.0.0\)   
hook \(\equiv\) pre dir \(\equiv\) org act \(\equiv\) dnat 10.1.100.41:0->172.16.201.3:1033(10.1.100.41:0)   
hook \(\equiv\) pre dir \(\equiv\) org act \(\equiv\)noop 0.0.0.0: \(>0.0.0.0:0(0.0.0.0:0)\)   
misc \(= 0\) policy_id \(= 7\) pol_uuid idx \(= 8173\) auth_info \(= 0\) chk_client_info \(= 0\) vd \(= 0\)   
serial \(= 0001fb57\) tos \(\equiv\) ff/ff app_list \(\equiv\) 0 app \(\equiv\) 0 url_cat \(\equiv\) 0   
rpdb_link_id \(= 0000000\) ngfwid=n/a   
npu_state \(= 0\times 000001\) no_offload   
no_ofld_reason: new disabled-by-policy   
session info: proto \(= 17\) proto_state \(= 00\) duration \(= 74\) expire \(= -44\) timeout \(= 0\) refresh_dir \(\equiv\) both flags \(= 0000000\) socktype \(= 0\) sockport \(= 0\) avidx \(= 0\) use \(= 2\)   
origin-shaper=   
reply-shaper=   
per_ip_shaper=   
class_id \(= 0\) ha_id \(= 0\) policy_dir \(= 1\) tunnel=/ vlan_cos \(= 255 / 255\)   
state \(\equiv\) new log f31   
statistic(bytes/packets/allow_err): org \(= 0 / 0 / 0\) reply \(= 0 / 0 / 0\) tuples \(= 2\)   
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0   
orgin->sink: org pre->post, replypre->post dev \(= 0 - > 8 / 8 - > 0\) gwy \(= 0.0.0.0 / 0.0.0.0\)   
hook \(\equiv\) pre dir \(\equiv\) org act \(\equiv\) dnat 0.0.0.0: \(> = > 172.16.201.3:1033(10.1.100.41:20041)\)   
hook \(\equiv\) pre dir \(\equiv\) org act \(\equiv\)noop 0.0.0.0: \(> = > 0.0.0.0:0(0.0.0.0:0)\)   
misc \(= 0\) policy_id \(= 7\) pol_uuid idx \(= 8173\) auth_info \(= 0\) chk_client_info \(= 0\) vd \(= 0\)   
serial \(= 0\bar{9} 991fb57\) tos \(\equiv\) ff/ff app_list \(\equiv\) 0 app \(\equiv\) 0 url_cat \(\equiv\) O   
rpdb_link_id \(= 0\% 9999999999999999999999999999999999999999999999999999999999999999999999999999999999999 
```

5. Check that the packet sent from Server2 to the NAT IP address and port number is forwarded to Client1: 

```markdown
# diagnose sniffer packet any 'udp and port 1033 or 20041' 4 interfaces=[any] filters=[udp and port 1033 or 20041] 12.001145 port1 in 172.16.200.55.4155 -> 172.16.201.3.1033: udp 4 12.001180 port2 out 172.16.200.55.4155 -> 10.1.100.41.20041: udp 4 2 packets received by filter 0 packets dropped by kernel 
```

```ini
# diagnose sys session list  
session info: proto=17 proto_state=00 duration=234 expire=1734 timeout=0 refresh_dir=both  
flags=00000000 socktype=0 socketport=0 avidx=0 use=4  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=1 tunnel=/vlan_cos=255/255  
state=log intree 
```

```txt
statistic(bytes/packets/allow_err): org=32/1/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
origin->sink: org pre->post, reply pre->post dev=7->8/8->7 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=dnat 172.16.200.55:4155->172.16.201.3:1033(10.1.100.41:20041)
hook=post dir=reply act=snat 10.1.100.41:20041->172.16.200.55:4155(172.16.201.3:1033)
misc=0 policy_id=7 pol_uuididx=8173 auth_info=0 chk_client_info=0 vd=0
serial=0001fb57 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason: disabled-by-policy 
```

# Address objects

Addresses define sources and destinations of network traffic and can be used in many functions such as firewall policies, ZTNA, etc. 

# To view the possible uses list of address object usage:

1. Go to Policy & Objects $>$ Addresses. 

2. Click the number under Ref. The Usage of Address:<Predefined address> pane opens, where <Predefined address> is one of the predefined addresses, such as SSLVPN_TUNNEL_ADDR1. 

3. In the Usage of Address:<Predefined address> pane, click Possible Uses to view the list. 

When properly set up, these address objects can be used with great flexibility to make the configuration of different functions simpler and more intuitive. When used in a firewall policy, the FortiGate compares the IP addresses contained in packet headers with a policy’s source and destination addresses to determine if the policy matches the traffic. The matching of IP addresses in packet headers is also performed for other FortiGate functions configured with address objects. 

# Address Types

When creating an IPv4 address, there are several different types of addresses that can be specified. Which one is chosen will depend on which method most easily yet accurately describes the addresses that you are trying to include with as few entries as possible based on the information that you have. For instance, if you are trying to describe the addresses of a specific company’s web server but do not know how extensive their web server farm is, you would be more likely to use a Fully Qualified Domain Name (FQDN) rather than a specific IP address. On the other hand, some computers do not have FQDNs and a specific IP address must be used. 

The following table provides a short description of the different types of addresses: 

<table><tr><td>Address type</td><td>Description</td></tr><tr><td>Subnet</td><td>The subnet type of address is expressed using a host address and a subnet mask. This is the most flexible of the address types because the address can refer to as little as one individual address (x.x.x.x/32) or as many as all of the available addresses (0.0.0.0/0).See Subnet on page 1876 and Dynamic policy — Fabric devices on page 1877 for more information.</td></tr><tr><td>IP range</td><td>The IP range type can be used to define a continuous set of IP addresses between one specific IP address and another (inclusive). It is a flexible way to describe a continuous set of addresses while being specific and granular, without needing to fall within the boundaries of standard subnets.See IP range on page 1879 for more information.</td></tr><tr><td>FQDN</td><td>The Fully Qualified Domain Name (FQDN) address type accepts an address string and resolves it to one or more IP addresses. It relies on DNS to keep up with address changes without having to manually change the IP addresses on the FortiGate.See FQDN addresses on page 1880 for more information.FQDN can also be specified as wildcard addresses such as *.example.com. See Using wildcard FQDN addresses in firewall policies on page 1881 for more information.</td></tr><tr><td>Geography</td><td>Geography addresses are those determined by the country/region of origin. The IPs for the country/region is automatically determined from the Geography IP database.See Geography based addresses on page 1884 and IPv6 geography-based addresses on page 1887 for more information.</td></tr><tr><td>Dynamic</td><td>Dynamic address objects are collections of addresses that are integrated from different external sources or other modules within the FortiGate. They can be used in policies that support the dynamic address type and come in different subtypes.ClearPass: IP addresses gathered from the ClearPass Policy Manager. See ClearPass integration for dynamic address objects on page 1901 for more information.Device &amp; OS Identification: MAC addresses gathered from device detection that can be filtered by hardware vendor, model, OS, and OS version. See MAC address-based policies on page 1908 for more information.Fabric Connector Address: IP addresses retrieved from SDN connectors, such as public and private cloud connectors. See Getting started with public and private SDN connectors on page 4265 for more information.FortiNAC Tag: IP addresses collected from FortiNAC. See FortiNAC tag dynamic address on page 1905 for more information.FortiVoice Tag: IP and MAC addresses collected from FortiVoice. See</td></tr><tr><td></td><td>FortiVoice tag dynamic address on page 1905 for more information.Fortinet Single Sign-On (FSSO): IP addresses of authenticated users from a FSSO collector agent, CPPM by FortiManager, or FortiNAC.See FSSO dynamic address subtype on page 1898 for more information.RADIUS Single Sign-On (RSSO): IP address of the RADIUS single sign-on user matching the group value. See RSSO dynamic address subtype on page 1914 for more informationSwitch Controller NAC Policy Tag: MAC addresses collected from NAC policies.</td></tr><tr><td>Device (Mac address)</td><td>A MAC address is a link layer-based address type and it cannot be forwarded across different IP segments. In FortiOS, you can configure a firewall address object with a singular MAC, wildcard MAC, multiple MACs, or a MAC range.See MAC address-based policies on page 1908, Adding MAC-based addresses to devices on page 157, ISDB well-known MAC address list on page 1911, and IPv6 MAC addresses and usage in firewall policies on page 1912 for more information.</td></tr><tr><td>Wildcard (CLI only)</td><td>Wildcard addresses are addresses that identify ranges of IP addresses, reducing the amount of firewall addresses and security policies required to match some of the traffic on your network.See Wildcard addressing on page 1889 for more information.</td></tr><tr><td>Interface subnet (CLI only)</td><td>For all interfaces set to a LAN or DMZ role, an option is available and enabled by default to automatically create an address object for the connected network. If the interface's subnet changes, the address object subnet changes too.See Interface subnet on page 1891 for more information.</td></tr></table>

# Address Group

Address groups are designed for ease of use in the administration of the device. If you have several addresses or address ranges that will commonly be treated the same or require the same security policies, you can put them into address groups, rather than entering multiple individual addresses in each policy that refers to them. 

There are two different types of address groups and the following table provides a short description of each type: 

<table><tr><td>Address group type</td><td>Description</td></tr><tr><td>Group</td><td>Members of an address group type group can belong to multiple address groups.
See Address group on page 1893, Allow empty address groups on page 1896, and Address group exclusions on page 1896 for more information.</td></tr><tr><td>Folder</td><td>Members or an address group type folder can only belong to a single address folder.
See Address folders on page 1894 for more information.</td></tr><tr><td></td><td></td></tr><tr><td colspan="2">When an address group with no members is configured in a firewall policy, the policy will not match any traffic and will just match the implicit deny policy. See Allow empty address groups on page 1896 for more information.</td></tr></table>

# Subnet

A subnet address object is usually used to refer internal networks or addresses which are defined by the network administrator. 

A subnet address usually consists of a network address and a netmask, for example, 192.168.1.0 255.255.255.0. In this example, the network address is 192.168.1.0 and the netmask is 255.255.255.0. The network address defines the network to match and the netmask specify the IP address to match on the network. 

In the above example, the subnet address 192.168.1.0 255.255.255.0 would match the following IP addresses: 

```txt
192.168.1.1   
192.168.1.2   
192.168.1.3   
192.168.1.255 
```

For defining a subnet address object the valid format of IP address and netmask could be either: 

x.x.x.x/x.x.x.x, such as 192.168.1.0/255.255.255.0 

or 

x.x.x.x/x, such as 192.168.1.0/24 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/5b27fe0dff5cc5c90e1316f83b83c68c256d0288d964932d4f1a2e1fe0c19323.jpg)


To define a single address using subnet, use the netmask 255.255.255.255 or /32. A warning message will be shown if any other netmask is used and will not let the user save the address object. 

# To create a subnet address:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Select Create new. 

3. Enter a Name for the address object. 

4. In the Type field, select Subnet from the dropdown menu. 

5. In the IP/Netmask field, enter the address and subnet mask according to the format x.x.x.x/x.x.x.x or the short hand format of x.x.x.x/x 

6. In the Interface field, leave as the default any or select a specific interface from the dropdown menu. 

7. Enable/disable Static route configuration. 

8. Enter any additional information in the Comments field. 

9. Click OK. 

# Dynamic policy — Fabric devices

The dynamic address group represents the configured IP addresses of all Fortinet devices connected to the Security Fabric. It currently includes FortiManager, FortiAnalyzer, FortiClient EMS, FortiMail, FortiAP(s), and FortiSwitch(es). Like other dynamic address groups for fabric connectors, it can be used as an IPv4 address in firewall policies and objects. 

The list of firewall addresses includes a default address object called FABRIC_DEVICE. You can apply the FABRIC_DEVICE object to the following types of policies: 

l Firewall policy, including virtual wire pairs, NAT 46, and NAT 64 (IPv4 only) 

l IPv4 shaping policy 

l IPv4 ACL policy 

l Security policy (NGFW mode) 

You cannot apply the FABRIC_DEVICE object to the following types of policies: 

l IPv4 explicit proxy policy 

You also cannot use the FABRIC_DEVICE object with the following settings: 

l Custom extension on internet-service 

l Exclusion of addrgrp 

Initially the FABRIC_DEVICE object does not have an address value. The address value is populated dynamically as things change. As a result, you cannot edit the FABRIC_DEVICE object, add any addresses to the object, or remove any addresses from the object. The Edit Address pane in the GUI only has a Return button because the object is read-only: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/1e76dbf326ca64f0503eb7f7b0f3aeeeb88dbd2f271789862aaf94a4bbae63a9.jpg)


The FABRIC_DEVICE object address values are populated based on: 

l FortiAnalyzer IP (from the Fabric Settings pane) 

l FortiManager IP (from the Fabric Settings pane) 

l FortiMail IP (from the Fabric Settings pane) 

l FortiClient EMS IP (from the Fabric Settings pane) 

l FortiAP IPs (from the FortiAP Setup pane or DHCP) 

l FortiSwitch IPs (from the FortiSwitch Setup page or DHCP) 

# To apply the FABRIC_DEVICE object to a firewall policy using the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Create a new policy or edit an existing policy. 

3. For the Destination field, select FABRIC_DEVICE from the list of address entries. 

4. Configure the rest of the policy as needed. 

5. Click OK. 

# To apply the FABRIC_DEVICE object to a firewall policy using the CLI:

```txt
config firewalladdress edit"FABRIC_DEVICE" set type ipmask setcomment"IPv4addressesofFabricDevices." set visibility enable setassociated-interface'' set color0 set allow-routing disable set subnet0.0.0.00.0.0.0 next   
end 
```

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "FABRIC_DEVICE"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set fsso disable  
set nat enable  
next  
end 
```

# Diagnose commands

You can run diagnose commands to list IP addresses of Fortinet devices that are configured in the Security Fabric or used in a security policy. 

# To view the IP addresses of Fabric devices:

(root) # diagnose firewall sf-addresses list 

```txt
FabricDevices: 172.18.64.48  
FortiAnalyzer: 172.18.60.25  
FortiSandbox: 172.18.52.154  
FortiManager: 172.18.28.31  
FortiClientEMS: 172.18.62.6  
FortiAP:  
FortiSwitch:  
FortiAP/SW-DHCP: 
```

# To view which IP addresses are used in a security policy:

```txt
(root) # diagnose ips pmf fabric-address list  
VDOM 0:  
- builtin [mask=0x1e]:  
    - type=4: 172.18.62.213  
    - type=4: 172.18.62.219  
    - type=2: 172.18.70.82  
- query:  
    - 168.254.1.2  
    - 0.0.0.0  
    - 168.254.1.2 
```

# IP range

The IP range type of address can describe a group of addresses while being specific and granular. It does this by specifying a continuous set of IP addresses between one specific IP address and another. 

The format would be: 

```txt
x.x.x.x-x.x.x.x, such as 192.168.110.100-192.168.110.120 
```

# To create an IP range address:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Select Create new. 

3. Enter a Name for the address object. 

4. In the Type field, select IP Range from the dropdown menu. 

5. In the IP Range field, enter the range of addresses in the following format: x.x.x.x-x.x.x.x (no spaces) 

6. In the Interface field, leave as the default any or select a specific interface from the drop down menu. 

7. Enter any additional information in the Comments field. 

8. Click OK. 

# FQDN addresses

By using Fully Qualified Domain Name (FQDN) addressing you can take advantage of the dynamic ability of DNS to keep up with address changes without having to manually change the addresses on the FortiGate. FQDN addresses are most often used with external web sites but they can be used for internal web sites as well if there is a trusted DNS server that can be accessed. FQDN addressing also comes in handy for large web sites that may use multiple addresses and load balancers for their web sites. The FortiGate firewall automatically maintains a cached record of all the addresses resolved by the DNS for the FQDN addresses used. 

For example, if you were doing this manually and you wanted to have a security policy that involved Google, you could track down all of the IP addresses that they use across multiple countries. Using the FQDN address is simpler and more convenient. 

When representing hosts by an FQDN, the domain name can also be a subdomain, such as mail.example.com. 

Valid FQDN formats include: 

l <host_name>.<top_level_domain_name>, such as example.com 

l <host_name>.<second_level_domain_name>.<top_level_domain_name>, such as mail.example.com. 

The FortiGate firewall keeps track of the DNS TTLs so as the entries change on the DNS servers the IP address will effectively be updated for the FortiGate. As long as the FQDN address is used in a security policy, it stores the address in the DNS cache. 

# To create a Fully Qualified Domain Name address:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Select Create new. 

3. Enter a Name for the address object. 

4. In the Type field, select FQDN from the dropdown menu. 

5. Enter the domain name in the FQDN field. 

6. In the Interface field, leave as the default any or select a specific interface from the dropdown menu. 

7. Enable/disable Static route configuration. 

8. Enter any additional information in the Comments field. 

9. Click OK. 

# Address learning

FQDN addresses are learned in one of two ways: 

1. FortiGate periodically queries its DNS server to resolve the FQDNs. 

2. FortiGate passively learns the IP addresses by sniffing DNS traffic from the clients. 

Using the second method, there is a possible security downside to using FQDN addresses. Using a fully qualified domain name in a security policy means that your policies are relying on the DNS server of the client to be accurate and correct. Should the DNS server be compromised, security policies requiring domain name resolution may no longer function properly. 

You can manually override and disable passive learning of FQDN addresses by disabling the following command on the firewall address object: 

```txt
config firewallall address
edit <address>
    set passive-fqdn-learning {disable | enable}
    next
end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>disable</td><td>Disable passive learning of FQDNs.</td></tr><tr><td>enable</td><td>Enable passive learning of FQDNs (default).</td></tr></table>

# Troubleshooting and diagnosis

To view the address objects and IPs resolved: 

```markdown
# diagnose firewall fqdn list-ip 
```

```txt
diagnose firewalllfqdnget-ip<fqdnaddress> 
```

To dump the DNS FQDN and DNS cache: 

```txt
# diagnose test application dnsproxy 6 
```

```txt
# diagnose test application dnsproxy 7 
```

# Using wildcard FQDN addresses in firewall policies

You can use wildcard FQDN addresses in firewall policies. IPv4, IPv6, ACL, local, shaping, NAT64, NAT46, and NGFW policy types support wildcard FQDN addresses. Wildcard FQDN addresses can also be used in Web and FTP proxy policies for FortiGate firewalls. 

For wildcard FQDN addresses to work, the FortiGate should allow DNS traffic to pass through. 

Initially, the wildcard FQDN object is empty and contains no addresses. When the client tries to resolve a FQDN address, the FortiGate will analyze the DNS response. The IP address(es) contained in the answer section of the DNS response will be added to the corresponding wildcard FQDN object. It is therefore necessary to have the DNS session-helpers defined in the config system session-helper setting. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/99406d1649995171cbe787d311bba7ba7791ded67697884549a1056b12789535.jpg)


Since FortiGate must analyze the DNS response, it does not work with DNS over HTTPS. 

In FortiOS 7.0 and later, FortiGate supports DNS over TLS. It is possible to analyze DNS responses sent over DoT, as long as there is a firewall policy that allows the DNS traffic from the client and is configured with a DNS filter that supports DoT. For information on configuring this, see DNS inspection with DoT and DoH on page 2241. 

When the wildcard FQDN gets the resolved IP addresses, FortiOS loads the addresses into the firewall policy for traffic matching. 

The FortiGate will keep the IP addresses in the FQDN object table as long as the DNS entry itself has not expired. Once it expires, the IP address is removed from the wildcard FQDN object until another query is made. At any given time, a single wildcard FQDN object may have up to 1000 IP addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/461bb94ce5ba87273ae2d42212e276acf2ef938db91666b3f74c8118f3f7a3ca.jpg)


The DNS expiry TTL value is set by the authoritative name server for that DNS record. If the TTL for a specific DNS record is very short and you would like to cache the IP address longer, then you can extend it with the CLI. See To extend the TTL for a DNS record in the CLI: on page 1884 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/d2feb6776f375118cf23838380e86d3950ea1e6c2b2b9fa3bf47bdb80f7c3826.jpg)


Wildcard FQDN IPs are synchronized to other autoscale members whenever a peer learns of a wildcard FQDN address. 

# To create a wildcard FQDN using the GUI:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Specify a Name. 

4. For Type, select FQDN. 

5. For FQDN, enter a wildcard FQDN address, for example, *.fortinet.com. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/fc99f2e877227b7bb5b9aeb8b81160230d0e26411c19ae3c412c02f0d33ce621.jpg)


6. Click OK. 

# To use a wildcard FQDN in a firewall policy using the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. For Destination, select the wildcard FQDN. 

3. Configure the rest of the policy as needed. 

# 4. Click OK.


To create a wildcard FQDN using the CLI:


```txt
config firewalladdress edit"test-wildcardfqdn-1" set type fqdn set fqdn\*.fortinet.com" next   
end 
```


To use wildcard FQDN in a firewall policy using the CLI:


```txt
config firewall policy  
edit 2  
set srcintf "port3"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "test-wildcardfqdn-1"  
set action accept  
set schedule "always"  
set service "ALL"  
set auto-asic-offload disable  
set nat enable  
next  
end 
```


To use the diagnose command to list resolved IP addresses of wildcard FQDN objects:


```txt
# diagnose firewall fqdn list
List all FQDN:
*.fortinet.com: ID(48) ADDR(96.45.36.159) ADDR(192.168.100.161) ADDR(65.39.139.161) 
```


Alternatively:


```markdown
# diagnose test application dnsproxy 6  
worker idx: 0  
vfid=0 name=*.fortinet.com ver=IPv4 min ttl=3266:0, cache ttl=0, slot=-1, num=3, wildcard=1  
96.45.36.159 (ttl=68862:68311:68311) 192.168.100.161 (ttl=3600:3146:3146) 65.39.139.161  
(ttl=3600:3481:3481) 
```


To use the diagnose command for firewall policies which use wildcard FQDN:


```txt
# diagnose firewall iprobe list 100004
...
destination fqdn or dynamic address (1):*.fortinet.com ID(48) uuididx=57 ADDR(208.91.114.104)
ADDR(208.91.114.142) ADDR(173.243.137.143) ADDR(65.104.9.196) ADDR(96.45.36.210)
...
`` 
```

# To extend the TTL for a DNS record in the CLI:

The TTL for DNS records can be configured globally, or for a specific FQDN address. If it is configured for an FQDN address, that setting will supersede the global setting for that address. See Important DNS CLI commands on page 316 for information about configuring a global TTL. 

In this the example the set cache-ttl value has been extended to 3600 seconds. 

```txt
config firewalladdress edit"fortinet.com" set type fqdn set fqdn"www.fortinet.com" set cache-ttl 3600 next   
end 
```

# Geography based addresses

Geography addresses are those determined by country of origin. The IP for the country or region is automatically determined from the Geography IP database. The geoip-full-db option controls whether the full geographic database is loaded into the kernel. 

# To view IP Geography database:

```txt
# diagnose autoupdate versions | grep -A 6 "IP Geography DB"
IP Geography DB
Version: 3.00152
Contract Expiry Date: n/a
Last Updated using manual update on Thu Nov 17 17:52:00 2022
Last Update Attempt: Wed Nov 23 10:56:46 2022
Result: No Updates 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2427f1ee9667d03e7447b1d16092036861ed6d2846d47168162c1fb5254e451b.jpg)


Without a valid license, local IP geography database will continue to work. However the FortiGate will stop receiving geography IP updates from the FortiGuard servers and the geography IP database will no longer be updated. IP geolocation service is part of base services included with all FortiCare support contracts. See FortiGuard Security Services for more information. 

# To control if the full database is loaded:

```txt
config sys global
    set geoip-full-db {enable | disable}
end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>enable</td><td>The full Geography IP database is downloaded, and geographic information is available in traffic logs. The FortiView Countries/Regions widget and monitor are available.</td></tr><tr><td>disable</td><td>The full Geography IP database is not downloaded, conserving memory. The FortiView Countries/Regions widget and monitor cannot be used.</td></tr></table>

By default, after upgrading to FortiOS 7.6.5: 

l On devices with 4GB RAM or more, geoip-full-db is enabled. 

l On devices with 2GB RAM, geoip-full-db is disabled. If required, it must be enabled manually after upgrading, but note that doing so will increase memory usage and may affect device performance. 

# To create a geography address:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Select Create new. 

3. Enter a Name for the address object. 

4. In the Type field, select Geography from the dropdown menu. 

5. In the Country/Region field, select a single country from the dropdown menu. 

6. In the Interface field, leave as the default any or select a specific interface from the dropdown menu. 

7. Enter any additional information in the Comments field. 

8. Click OK. 

# Overrides

It is possible to assign a specific IP address range to a customized country ID. Generally, geographic addressing is done at the VDOM level; it could be considered global if you are using the root VDOM, but the geoip-override setting is a global setting. 

# To configure a geography IP override:

1. Assign a specific IP address range to a customized country ID: 

```batch
config system geoip-override  
edit "MyCustomCountry"  
config ip-range  
edit 1  
set start-ip 1.1.1.1  
set end-ip 1.1.1.2  
next  
end  
next 
```

2. Use get sys geoip-country XX to determine the name corresponding to the custom 2-digit country code A0: 

```txt
get sys geoip-country A0 id : A0 name : MyCustomCountry 
```

3. Show the full configuration of the geography IP override just created to show that it corresponds to country code A0: 

```txt
show full sys geoip-override config system geoip-override edit "MyCustomCountry" set description ' set country-id"A0" config ip-range edit 1 set start-ip 1.1.1.1 set end-ip 1.1.1.2 next end next end 
```

# To configure a geography address:

1. Enable debug to display the CLI commands running on the backend in response to certain GUI configuration: 

```txt
# diagnose debug enable
# diagnose debug cli 7
Debug messages will be on for 30 minutes. 
```

2. Go to Policy & Objects $>$ Addresses and create a geography address using the previously created custom country code: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/6b37be2cf7225fe4fbef62dd082f189c4d26f18c01410869961bc7eb1eb938ad.jpg)


3. Observe the corresponding CLI commands run on the backend: 

```txt
FGT # 0: config firewall address  
0: edit "TestGeoAddress"  
0: set type geography  
0: set country "A0"  
0: end 
```

# Diagnose commands

There are a few diagnose commands used with geographic addresses: 

<table><tr><td colspan="2">diagnose firewall ipgeo [country-list | ip-list | ip2country | override | copyright NOTICE]</td></tr><tr><td>Diagnose command</td><td>Description</td></tr><tr><td>country-list</td><td>List of all countries.</td></tr><tr><td>ip-list</td><td>List of the IP addresses associated with the country.</td></tr><tr><td>ip2country</td><td>Used to determine the physical and registered locations of the IP address as well and if the type is anycast.</td></tr><tr><td>override</td><td>List of user defined geography data; items configured with the config system geoip-override command.</td></tr><tr><td>copyright-notice</td><td>Shows the copyright notice.</td></tr><tr><td colspan="2">diagnose geoip [geoip-query | ip2country | iprange]</td></tr><tr><td>Diagnose command</td><td>Description</td></tr><tr><td>geoip-query</td><td>Used to determine the complete geolocation of a specific IP address from the FortiGuard IP Geography DB.</td></tr><tr><td>ip2country</td><td>Used to determine which country a specific IP address is assigned to.</td></tr><tr><td>Iprange</td><td>List the IP addresses or IP ranges associated with the country.</td></tr></table>


For more details and examples using these diagnose commands, see the Fortinet Community article Technical Tip: Commands to verify GeoIP information and troubleshoot GeoIP database. 


# IPv6 geography-based addresses

Geography-based IPv6 addresses can be created and applied to IPv6 firewall policies. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/8aab2d809c611d357eaef5c2d718bea69ef50e7041dd2263ebf40ffbc783533a.jpg)


IPv6 geography-based addresses do not support geoip-override or geoip-anycast. 

# To create an IPv6 geography-based address in the GUI:

1. Go to Policy and Objects $>$ Addresses and select IPv6 Address. 

2. Click Create new. 

3. Enter a name for the address. 

4. Set Type to IPv6 Geography. 

5. Select the Country/Region from the list. 

# 6. Optionally, enter comments.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/8725bc77432628e758fa763c0f852e824ceb959a62ffd0177161a8bb5559d15f.jpg)


# 7. Click OK.

# To use the IPv6 geography address in a policy:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Edit an existing policy, or create a new one, using the IPv6 geography address as the Source or Destination Address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/1d3541ebb8c39cdc43d3624cc1690c2d9425d20e1bab5127047625aef289b205.jpg)


# 3. In the policy list, hover over the address to view details.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/eef518756fa7b5e9058323e5a3e9e0c085ce435c278b489e9021dda0f769e23a.jpg)


# To configure an IPv6 geography-based address in the CLI:

1. Create an IPv6 geography-based address: 

```txt
config firewall1address6 edit"test-ipv6-geoip" set type geography set color 6 setcomment"IPv6Geography address" set country "CA" next   
end 
```

2. Use the IPv6 geography-based address in a policy: 

```tcl
config firewall policy  
edit 1  
set name "test-policy6-1"  
set srcintf "port6"  
set dstintf "port5"  
set srcaddr6 "all"  
set dstaddr6 "test-ipv6-geoip"  
set action accept  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
end 
```

# Wildcard addressing

Wildcard addresses are addresses that identify ranges of IP addresses, reducing the amount of firewall addresses and security policies required to match some of the traffic on your network. Wildcard addresses are an advanced feature, usually required only for complex networks with complex firewall filtering requirements. By using these wildcard addresses in the firewall configuration, administrators can eliminate creating multiple, separate IP-based address objects and then grouping them to then apply to multiple security policies. 

A wildcard address consists of an IP address and a wildcard netmask, for example, 192.168.0.56 255.255.0.255 or 2000:172:16:200::55 ffff:ffff:ffff:ffff::ffff. The IP address defines the networks to match and the wildcard netmask defines the specific addresses to match on these networks. 

In a wildcard netmask, zero denotes ignoring the value of the octet in the IP address. This means that the wildcard firewall address matches any number in this address octet. This also means that the number included in this octet of IP address is ignored and can be any number. Usually, if the octet in the wildcard netmask is zero, the corresponding octet in the IP address is also zero. 

In a wildcard netmask, a number denotes matching addresses according to how the numbers translate into binary addresses. For example, the wildcard netmask is 255; the wildcard address will only match addresses with the value for this octet that is in the IP address part of the wildcard address. So, if the first 

octet of the IP address is 192 and the first octet of the wildcard netmask is 255, the wildcard address will only match addresses with 192 in the first octet. 

For example, if the IP address is 192.168.0.56 and the wildcard netmask is 255.255.0.255, then the wildcard address would match the following IP addresses: 

```txt
192.168.0.56  
192.168.1.56  
192.168.2.56  
...  
192.168.255.56 
```

The wildcard addresses 192.168.0.56 255.255.0.255 and 192.168.1.56 255.255.0.255 define the same thing since the 0 in the wildcard mask means to match any address in the third octet. 

# To configure an IPv4 wildcard address in the GUI:

1. Go to Policy & Objects $>$ Addresses and, on the Address tab, click Create New. 

2. Enter a name for the address. 

3. Set Type to Wildcard. 

4. Set IP/Wildcard Mask to the IPv4 address and wildcard netmask. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ace1c6b8ff3b9daa115cb49598ca48c3c84fc9d42b3d611a0a51ca6f253d1f43.jpg)


5. Click OK. 

# To configure an IPv4 wildcard address in the CLI:

```txt
config firewalladdress edit"test-wildcard4-1" set type wildcard set wildcard 192.168.0.56 255.255.0.255 next   
end 
```

# To configure an IPv6 wildcard address in the GUI:

1. Go to Policy & Objects $>$ Addresses and, on the IPv6 Address tab, click Create New. 

2. Enter a name for the address. 

3. Set Type to IPv6 Wildcard. 

4. Set IPv6 address/mask to the IPv6 address and wildcard netmask. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/5a5b0192432a58c7b1bb9494d52fc893664af449ee77143e2a41b0585f1fe633.jpg)


5. Click OK. 

# To configure an IPv6 wildcard address in the CLI:

```txt
config firewallalladdress6 edit"test-wildcard6-1" set type wildcard set wildcard2000:172:16:200::55 fffff:ffff:ffff::ffff next end 
```

# Interface subnet

Interface subnet address type enables an address object to be created automatically for the interface with which it is associated. Once created, the address object is updated when the interface IP/netmask changes on the associated interface. 

To create the interface subnet address type object, create or edit an interface under Network $>$ Interfaces, and enable the Create address object matching subnet option. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/0e1534e2c3566ac7831124b17b862695193a1d1c3a5307acaf7d9e05a1d8a78d.jpg)


The Create address object matching subnet option is automatically enabled and displayed in the GUI when Role is set to LAN or DMZ. 

When you disable the Create address object matching subnet option, the feature is disabled, and the associated firewall address is deleted. 

# To create an interface subnet:

1. Go to Network $>$ Interfaces. 

2. Select Create New $>$ Interface or select existing interface and Edit. 

3. Set Role to either LAN or DMZ. 

4. Verify that Create address object matching subnet is available and automatically enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/33c2991b7749fd02a78eefa9615c4a9b4348262b5329e3a360202d3b17798618.jpg)


# 5. Click OK.

The following is an example of how to configure an interface subnet firewall address on the CLI: 

```txt
config firewalladdressedit"port1address"settypeinterface-subnet setinterface"port1" next   
end 
```

Interface subnet addresses are automatically created when Role is set to LAN or DMZ in the Interface page, or you can manually configure interface subnet addresses in the CLI. You cannot choose Interface Subnet in the GUI when creating the address, but after the address is created, Interface Subnet displays in the GUI. However, all the settings are grayed out, except Name and Comments, which can be edited. 

When Role is set to LAN or DMZ in the Interface page, the new address object displays on the Policy & Objects $>$ Address page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ea6762af2e62f6df60d725140a9eb96c341f9446b04a832b55aa817867822e55.jpg)


After the address is created, the subnet is dynamically assigned to the address object, which can be seen in both GUI and CLI. If the interface address changes, the subnet will update dynamically. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/084bff8618cb6a79426a1efd4bd5d233488163eeb943baeca8ab9e314705fba8.jpg)


```txt
config firewalladdress edit"port1address" set typeinterface-subnet set subnet 172.16.200.0255.255.255.0 set interface "port1" next   
end 
```

# Address group

The use of groups is not mandatory. However, adding individual addresses to a policy sometimes becomes tedious. If you use several different addresses with a given policy, these address objects can be grouped into an address group as it is much easier to add or subtract addresses from the group. 

Security policies require addresses with homogenous network interfaces. Therefore, address groups should contain only addresses bound to the same network interface or Any. 

For example, if address 1.1.1.1 is associated with port1, and address 2.2.2.2 is associated with port2, they cannot be in the same group. However, if 1.1.1.1 and 2.2.2.2 are configured with an interface of Any, they can be grouped, even if the addresses involve different networks. 

# To create an address group:

1. Go to Policy & Objects $>$ Addresses and select Address Group. 

2. Go to Create new. 

3. Enter a Name for the address object. 

4. In the Type field, select Group. 

5. Select the $^ +$ in the Members field. The Select Entries pane opens. 

6. Select members of the group. It is possible to select more than one entry. Select the x icon in the field to remove an entry. 

7. Enable/disable Static route configuration. 

8. Enter any additional information in the Comments field. 

9. Click OK. 

# Address folders

Some address objects logically belong to the same device, such as two IPs from the same computer. These address objects can be grouped into an address folder, which is an exclusive list of address objects that do not appear in other address groups or folders. 

In the CLI, the folder type can be set after the member list is already populated. If the member list contains an incompatible entry, then the setting will be discarded when the next/end command is issued. If the folder type is set before the member list is populated, then the possible member entry list will be filtered according to the selected type. 

# To create an address folder in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Address Group. 

2. Click Create new and enter a name. 

3. For Type, select Folder. 

4. For Members, click the $^ +$ to add the addresses. Address folders and groups are exclusive, so the Select Entries window filters out address objects that are a member of an existing group or folder. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2b874177b92c9367a40fbff43d0daeef10a4e023376997573aaea89927df5bec.jpg)


5. Click OK. 

6. In the address group table, the folders' members are shown in the Members column: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/829ab9f502abebf46e24086a8abf6c55d003fe13027179569936e91662ab37e5.jpg)


# To configure an address folder in the CLI:

```txt
config firewallalladdrgrp edit"dev1-addr-comb" set type folder set member "dev1-IP-nic1" "dev1-IP-nic2" "dev1-mac" set comment' ' set exclude disable set color 18 next   
end 
```

```txt
config firewall1addrgrp edit"dev2-addr-comb" set type folder set member "dev2-IP-nic1" "dev2-IP-nic2" "dev2-IP-nic3" "dev2-mac" set comment'' set exclude disable set color 5 next   
end 
```

```ruby
config firewall1 addrgrp edit"safe-network1-devices" set type folder set member "dev1-addr-comb" "dev2-addr-comb" set comment '' set exclude disable set color 13 next   
end 
```

# Allow empty address groups

Address groups with no members can be configured in the GUI, CLI, and through the API. In previous versions of FortiOS, error messages appear for empty address groups and they cannot be configured. 

When an address group with no members is configured in a firewall policy, the policy will not match any traffic. In this case, policy matching logic will proceed down the list of firewall policies until matching the implicit deny policy. 

# To create an empty address group in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Address Group. 

2. Click Create new . 

3. Enter a name. 

4. Click OK. The This field is required error is not displayed under the Members field, and the group is listed in the Address Group list with no members: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/d2133014b55e6ebcc8720fe5ed65ebb5c31f0cbfa5aea32a0c28aa8c375613cf.jpg)


# To create an empty address group in the CLI:

```txt
config firewall addrgrp edit "test-empty-addrgrp4-1" next end 
```

No error message is returned in the console. 

# Address group exclusions

Specific IP addresses or ranges can be subtracted from the address group with the Exclude Members setting in IPv4 address groups. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/e90204b0bcc42b079b4e137b4b761b060f10a287a798953146cee788489d9efb.jpg)


This feature is only supported for IPv4 address groups, and only for addresses with a Type of IP Range or Subnet. 

# To exclude addresses from an address group using the GUI:

1. Go to Policy & Objects $>$ Addresses and select Address Group. 

2. Create a new address group, or edit an existing address group. 

3. Enable Exclude Members and click the $^ +$ to add entries. 

4. Configure the other settings as needed. 

5. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/609b89dc66550aea0e55a5c83238f84a0f56c24ac0c0435d9896aff69fb99f0c.jpg)


The excluded members are listed in the Exclude Members column. Note that the Exclude Members column is not shown by default, see Column settings on page 55. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/a4ea08da49def6a964f9cc3cfc474e63e4e92f9dd21c3faead67edd895d497b6.jpg)


# To exclude addresses from an address group using the CLI:

```html
config firewallalladdrgrp edit <address group> set exclude enable set exclude-member <address> <address> ... <address> next end 
```

# FSSO dynamic address subtype

The Fortinet Single Sign-ON (FSSO) dynamic firewall address subtype can be used in policies that support dynamic address types. The FortiGate will update the dynamic address used in firewall policies based on the source IP information for the authenticated FSSO users. 

It can also be used with FSSO group information that is forwarded by ClearPass Policy Manager (CPPM) via FortiManager, and other FSSO groups provided by the FSSO collector agent or FortiNAC. Up to 3000 dynamic FSSO IP addresses are supported per dynamic FSSO group. 

# To configure FSSO dynamic addresses with CPPM and FortiManager in the GUI:

1. Create the dynamic address object: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. For Type, select Dynamic. 

d. For Sub Type, select Fortinet Single Sign-On (FSSO). 

e. Select one or more groups. 

f. Click OK to save the configuration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/279c1a9b1307203965f0bcdb7895b618863c1b9cbb8e5f16e74c27e7d11f87cc.jpg)


In the address table, there will be an error message for the address you just created (Unresolved dynamic address: fsso). This is expected because there are currently no authenticated FSSO users (based on source IP) in the local FSSO user list. 

2. Add the dynamic address object to a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy. 

b. Create a new policy or edit an existing policy. 

c. For Source, select Address from the dropdown list and add the dynamic FSSO address object you just created. 

d. Configure the rest of the policy as needed. 

e. Click OK to save your changes. 

3. Test the authentication to add a source IP address to the FSSO user list: 

a. Log in as user and use CPPM for user authentication to connect to an external web server. After successful authentication, CPPM forwards the user name, source IP address, and group membership to the FortiGate via FortiManager. 

b. Go to Monitor $>$ Firewall User Monitor to view the user name (fsso1) and IP address. 

<table><tr><td>Refresh</td><td>De authenticate</td><td>Show all FSSO Logos</td><td>Search</td><td colspan="3">Q</td></tr><tr><td>User Name</td><td></td><td>User Group</td><td>Duration</td><td>IP Address</td><td>Traffic Volume</td><td>Method</td></tr><tr><td>fss01</td><td>FSSO-CPPM
cp_test_FSSORLE</td><td colspan="2">44 minute(s) and 36 second(s)</td><td>10.1.100.185</td><td>0 B</td><td>Fortinet Single Sign-On</td></tr></table>

c. Go to Policy & Objects $>$ Addresses to view the updated address table. The error message no longer appears. 

d. Hover over the dynamic FSSO address to view the IP address (fsso resolves to: 10.1.100.185). 

<table><tr><td>Name</td><td>Type</td><td>Details</td><td>Interface</td><td>Visibility</td><td>Ref.</td></tr><tr><td>FABRIC_DEVICE</td><td>Subnet</td><td>0.0.0.0/0</td><td></td><td>Visible</td><td>0</td></tr><tr><td>FIREwall_AUTH_PORTAddress</td><td>Subnet</td><td>0.0.0.0/0</td><td></td><td>Hidden</td><td>0</td></tr><tr><td>SSL fssro resolves to:</td><td>IP Range</td><td>10.212.134.200 - 10.212.134.210</td><td>SSL-VPN tunnel interface (ssl:root)</td><td>Visible</td><td>0</td></tr><tr><td>all • 10.1.100.185</td><td>Subnet</td><td>0.0.0.0/0</td><td></td><td>Visible</td><td>1</td></tr><tr><td>fssro</td><td>Dynamic (FSSO)</td><td>cp.test_FSSORULE</td><td></td><td>Visible</td><td>1</td></tr></table>

# To verify user traffic in the GUI:

# 1. Go to Log & Report $>$ Forward Traffic.

Details for the user fsso1 are visible in the traffic log: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/e095c11b39b64bad6a96e08b242074b8a7ece4d29ac94ff0f04b005797988db2.jpg)


l If another user is authenticated by CPPM, then the dynamic address fsso entry in the address table will be updated. The IP address for user fsso2 (10.1.100.188) is now visible: 

<table><tr><td>Name</td><td>Type</td><td>Details</td><td>Interface</td><td>Visibility</td><td>Ref.</td></tr><tr><td>FABRIC_DEVICE</td><td>Subnet</td><td>0.0.0.0/</td><td></td><td>Visible</td><td>0</td></tr><tr><td>FIREwall AUTH_PORT_ADDRESS</td><td>Subnet</td><td>0.0.0.0/</td><td></td><td>Hidden</td><td>0</td></tr><tr><td>fso resolves to:</td><td>IP Range</td><td>10.212.134.200 - 10.212.134.210</td><td>SSL-VPN tunnel interface (ssl:root)</td><td>Visible</td><td>0</td></tr><tr><td>all</td><td>Subnet</td><td>0.0.0.0/</td><td></td><td>Visible</td><td>1</td></tr><tr><td>fs80</td><td>Dynamic (FSSO)</td><td>cp_test_FSSROLE</td><td></td><td>Visible</td><td>1</td></tr></table>

# 2. Go to FortiView $>$ Sources to verify that the users were able to successfully pass the firewall policy.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/a1a1c473c0541a569cc25778a0d8547ae75b2f130c2616ae988f010819f828e3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/dd989c48c4533fdf8c342f95c7980d2f4b81e980b6bce249a03b437315f3b893.jpg)


If a user logs off and CPPM receives log off confirmation, then CPPS updates the FortiGate FSSO user list via FortiManager. The user IP address is deleted from the dynamic FSSO address, and the user is no longer be able to pass the firewall policy. 

# To configure FSSO dynamic addresses with CPPM and FortiManager in the CLI:

1. Create the dynamic address object: 

```txt
config firewalladdress edit"fsso" settypedynamic set sub-type fsso set fsso-group"cp_test_FSSOROLE" next   
end 
```

2. Add the dynamic address object to a policy: 

```txt
config firewall policy edit 1 set name "pol1" set srcintf "port2" set dstintf "port3" set srcaddr "fsso" set dstaddr "all" set action accept set schedule "always" set service "ALL" set logtraffic all set fsso disable set nat enable next end 
```

# To verify user traffic in the CLI:

1. Check the FSSO user list: 

```txt
diagnose debug authd fsso list ----FSSO logons----   
IP: 10.1.100.185 User: fsso1 Groups: cp_test_FSSOROLE Workstation:MemberOf:FSSO-CPPM cp_ test_FSSOROLE   
Total number of logons listed: 1, filtered: 0   
---end of FSSO logons---- 
```

2. Check the authenticated firewall users list: 

```txt
diagnose firewallauthlist   
10.1.100.185，fsso1   
type：fsso，id:0,duration：2928,idled：2928   
server：FortiManager   
packets：in0out0,bytes：in0out0   
group_id:233554433   
group_name:FSSO-CPPM cp_test_FSSOROLE   
-----1listed,0filtered------ 
```

After user traffic passes through the firewall, the nu 

```csv
diagnose firewallauthlist   
10.1.100.185,fsso1   
type:fsso,id:0,duration:3802,idled:143   
server:FortiManager   
packets:in 1629 out 1817,bytes: in 2203319 out 133312   
group_id:233554433   
group_name:FSSO-CPPM cp_test_FSSOROLE   
----1listed,0filtered 
```

# ClearPass integration for dynamic address objects

ClearPass Policy Manager (CPPM) can gather information about the statuses of network hosts, for example, the latest patches or virus infections. Based on this information, CPPM send the IP addresses and current states, such as Healthy or Infected, to the FortiGate. 

On the FortiGate, the IP addresses received from CPPM are added to a dynamic firewall address with the clearpass-spt subtype. This address can be used in any policy that supports dynamic addresses, such as Firewall. 

In this example, you create two dynamic IP addresses that are used in two firewall policies (deny and allow). One policy allows traffic (host state $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ Healthy), and the other denies traffic (host state $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ Infected). When CPPM sends the information, the IP addresses are assigned according to their host state: Healthy or Infected. 

You can then verify that traffic from the Infected host is denied access by the deny policy, and traffic from the Healthy host is allowed access by the allow policy. 

# Create a REST API administrator

A REST API administrator is required to generate an authorization token for REST API messages, and to limit hosts that can send REST API messages to the FortiGate. 

# To create a REST API administrator in the GUI:

1. Go to System $>$ Administrators. 

2. Click Create New $>$ REST API Admin. 

3. Configure the Username and other information as needed. 

4. Disable PKI Group. 

5. In the Trusted Hosts field, enter 10.1.100.0/24. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/45ee089a46676891b134a8f25b0e82fd1ca33a28799a2a56d872305593913ead.jpg)


For this example, an administrator profile called clearpass was created with full read/write access. See Administrator profiles on page 3454 for details. 

6. Click OK. 

The New API key pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/fc7afe6f6b1e1efd324c4c198811147dbce535fc247ca50952ede102983203a6.jpg)


The API key is the REST API authorization token that is used in REST API messages sent by CPPM to the FortiGate. 

7. Copy the API key to a secure location. A new key can be generated if this one is lost or compromised. 

8. Click Close. 


To create a REST API administrator in the CLI:


```txt
config system api-user  
edit "cpi-back"  
set accprofile "clearpass"  
config trusthost  
edit 1  
set ipv4-trusthost 10.1.100.0 255.255.255.0  
next  
end  
next 
```

```txt
execute api-user generate-key cp-api New API key: 0f1HxGHh9r9p74k7qgfHNNH40p51bjs 
```

NOTE: The bearer of this API key will be granted all access privileges assigned to the apiuser cp-api. 

# Create dynamic IP addresses with the clearpass subtype

Two dynamic IP addresses are required, one for the allow policy, and the other for the deny policy. 

# To create the dynamic IP addresses:

```txt
config firewalladdress edit"cppm" set type dynamic set sub-type clearpass-spt set clearpass-spt healthy set comment'' set visibility enable set associated-interface'' set color0 next edit"cppm-deny" set type dynamic set sub-type clearpass-spt set clearpass-spt infected set comment'' set visibility enable set associated-interface'' set color0 next end 
```

# Create firewall policies

Two firewall policies are required, one to accept traffic (cppm-allow), and the other to deny traffic (cppmdeny). 

# To create the firewall policies in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Configure the allow policy: 

a. Click Create New. 

b. Enter a name for the policy. 

c. Set Source set to cppm. 

d. Set Action to ACCEPT. 

e. Configure the remaining settings as needed. 

f. Click OK. 

3. Configure the deny policy: 

a. Click Create New. 

b. Enter a name for the policy. 

c. Set Source set to cppm-deny. 

d. Set Action to DENY. 

e. Configure the remaining settings as needed. 

f. Click OK. 


To create the firewall policies in the CLI:


```txt
config firewalladdress edit"cppm" set type dynamic set sub-type clearpass-spt set clearpass-spt healthy set comment'' set visibility enable set associated-interface'' set color0 next edit"cppm-deny" set type dynamic set sub-type clearpass-spt set clearpass-spt infected set comment'' set visibility enable set associated-interface'' set color0 next end 
```

# Verification

Go to Log & Report $>$ Forward Traffic to review traffic logs and ensure that traffic is allowed or denied as expected. 

To verify that FortiGate addresses are assigned correctly, enter the following: 

```txt
# diagnose firewall dynamic list   
List all dynamic addresses:   
cppm-deny: ID(141) ADDR(10.1.100.188)   
cppm:ID(176) ADDR(10.1.100.185) ADDR(10.1.100.186) 
```

# FortiNAC tag dynamic address

The FortiNAC tag dynamic firewall address type is used to store the device IP, FortiNAC firewall tags, and FortiNAC group information sent from FortiNAC by the REST API when user logon and logoff events are registered. 

For more information see Dynamic Address Tag in the FortiNAC-F Security Fabric SSO guide. 

# FortiVoice tag dynamic address

When a FortiVoice-supplied MAC or IP address is used in a firewall policy, a FortiVoice tag (MAC/IP) dynamic address is automatically created on the FortiGate that contains all the provisioned FortiFones registered with FortiVoice. The dynamic address can be used in firewall policies to restrict rules to authorized FortiFones only. This is useful for large voice deployments that require security and efficiency. See Example of a firewall policy on page 1905. 

FortiVoice tag dynamic addresses can also be applied to a NAC policy. See Example of a NAC policy on page 1906. 

# Example of a firewall policy

In this example, two FortiFones are registered to FortiVoice and are assigned names and extension numbers. A FortiVoice Fabric connector has been authorized to join the Security Fabric. The dynamic FortiVoice tags are applied to a firewall policy. 

# To use a FortiVoice tag dynamic firewall address in a policy:

1. Configure and authorize the FortiVoice Fabric connector (see Configuring FortiVoice on page 4062 for more information). 

2. Go to Policy & Objects $>$ Addresses to view the newly created dynamic firewall address objects: 

a. Expand the FortiVoice Tag (IP Address) section. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/357ea03c149916a5c612099c022530e03e17c1debbee2842a2ec519092ef032b.jpg)


There is one entry, FOV-500000002732_Registered_Phones, which matches 192.168.12.10 to 192.168.12.11. 

b. Expand the FortiVoice Tag (MAC Address) section. There is one entry, MAC_FOV-500000002732_ Registered_Phones, which matches two devices. Hover over the device serial number to view the tooltip that contains the MAC address and additional information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/4a01cd6e9fa36f06960dca74c3acda291fad651dfccb80a52a14c33aac51d5e8.jpg)


3. Go to Policy & Objects $>$ Firewall Policy and click Create new or edit an existing policy. 

4. In the Source field, click the $^ +$ and add the FOV-500000002732_Registered_Phones and MAC_FOV-500000002732_Registered_Phones addresses. 

5. In the Destination field, click the $^ +$ and add the FOV-500000002732_Registered_Phones address. 

6. Configure the other settings as needed. 

7. Click OK. 

# Example of a NAC policy

In this example, a dynamic FortiVoice tag MAC address (MAC_FOV-500000003139_Registered_Phones) is applied to a NAC policy on the FortiGate. Subsequently, the connected FortiSwitch port is moved to vlan12, where traffic can be controlled for registered FortiFones. For more information about NAC policies, see Defining a FortiSwitch NAC policy in the FortiLink Administration Guide. This example assumes that the FortiVoice Fabric connector is authorized to join the Security Fabric and vlan12 is already configured. See Configuring FortiVoice on page 4062 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/a9b806e70540fb42427a62f43b25918b8d6621f6a9858ada28733a21cb411989.jpg)


# To configure FortiVoice Tag MAC address on NAC policies:

1. Configure the NAC policy: 

a. Go to WiFi & Switch Controller $>$ NAC Policies and click Create New, or edit an existing policy. 

b. In the Device Patterns section: 

l Set Category to FortiVoice tag. 

l Set FortiVoice tag to MAC_FOV-500000003139_Registered_Phones. 

c. In the Switch Controller Action section, enable Assign VLAN and select vlan12. 

d. Configure the other settings as needed. 

e. Click OK. 

2. Enable NAC mode on the desired FortiSwitch ports (port6 in this example): 

a. Go to WiFi & Switch Controller $>$ FortiSwitch Ports. 

b. Select port6, then right-click and set the Mode to NAC. 

3. Configure firewall policy that is used to control outbound internet access for FortiFones (vlan12 to wan1): 

a. Go to Policy & Objects $>$ Firewall Policy. 

b. Click Create New. 

c. Name the policy and configure the following parameters: 

<table><tr><td>Incoming Interface</td><td>vlan12</td></tr><tr><td>Outgoing Interface</td><td>wan1</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

d. Configure the other settings as needed. 

e. Click OK. 

4. Generate traffic from the FortiFone. 

5. Once the NAC policy is matched, go to WiFi & Switch Controller $>$ NAC Policies to view the device matched to the policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/4a6e5b113fbe7e6dead97e5729b25b7422a3a54467e026616cf76bee31afc35a.jpg)


FortiFone is also shown on Dashboards $>$ Assets & Identities in the Matched NAC Devices widget. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ef2178a8a875f51e47fa617afdeaa816cd225847626133ad0c40bab511694537.jpg)


6. Go to WiFi & Switch Controller $>$ FortiSwitch Ports and locate the port that the FortiFone is connected to. The port has been dynamically assigned vlan12. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/06312cc55b23495c70dc925cf013aa692730795e58908e56bdac6cd73b066c72.jpg)


# To configure FortiVoice Tag MAC address on NAC policies in the CLI:

1. Configure the NAC policy: 

```tcl
config user nac-policy  
edit "nac-policy-1"  
set category fortivoice-tag  
set fortivoice-tag "MAC_FOV-500000003139_Registered_Phone" 
```

```txt
set switch-fortilink "fortilink" set switch-mac-policy "mac-policy- next end 
```

2. Configure the VLAN in the MAC policy: 

```txt
config switch-controller mac-policy edit "mac-policy-1" set fortilink "fortilink" set vlan "vlan12" next end 
```

3. Enable NAC mode on the desired FortiSwitch ports: 

```txt
config switch-controller managed-switch edit "Access-FSW-C" config ports edit "port6" set access-mode nac next end next 
```

4. Configure the firewall policy: 

```txt
config firewall policy  
edit 1  
set name"c_fov_fon"  
set srcintf"vlan12"  
set dstintf"wan1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service"ALL"  
set logtraffic all  
set nat enable  
next  
end 
```

# MAC address-based policies

MAC addresses can be added to the following IPv4 policies: 

l Firewall 

l Virtual wire pair 

l ACL 

l Central SNAT 

l DoS 

A MAC address is a link layer-based address type and it cannot be forwarded across different IP segments. In FortiOS, you can configure a firewall address object with a singular MAC, wildcard MAC, multiple MACs, or a MAC range. 

FortiOS only supports the MAC address type as source address for policies in NAT mode VDOM. When you use the MAC address type in a policy as source address in NAT mode VDOM, IP address translation (NAT) is still performed according to the rules defined in the policy. The MAC address type only works for source address matching. It does not have any association with NAT actions. 

For policies in transparent mode or the virtual wire pair interface, you can use the MAC address type as source or destination address. 

# To configure a MAC address using the GUI:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Enter a name. 

4. For Category, select Address. 

5. For Type, select Device (MAC Address). 

6. Enter the MAC address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/3bfb6a64b03811084e31073359741b28d06d95e11877b5918af0247ce14a6c17.jpg)


7. Click OK. 

8. Go to Policy & Objects $>$ Firewall Policy to apply the address type to a policy in NAT mode VDOM: 

a. For Source, select the MAC address you just configured. 

b. For Destination, select an address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/15f63edd5a7ea8093fdad749a62063d36967259f1ddead06b80eebcb6d4e9309.jpg)


In NAT mode VDOM, this address type cannot be used as destination address. 

c. Configure the other settings as needed. 

d. Click OK. 

# To configure a MAC address using the CLI:

1. Create a new MAC address: 

```txt
config firewalladdress edit"test-mac-addr-1" set type mac set macaddr00:0c:29:41:98:88 next   
end 
```

2. Apply the address type to a policy. In transparent mode or the virtual wire pair interface, this address type can be mixed with other address types in the policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port2"  
set dstintf "port1"  
set srcaddr "test-mac-addr-1" "10-1-100-42"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set nat enable  
next  
end 
```

# Device & OS Identification dynamic address subtype

Another type of MAC address object is the dynamic Device & OS identification subtype. This firewall address subtype is an advanced feature that can be used in policies that support dynamic address subtypes, and it relies on device detection configured on the interface connected to user devices to determine device information. 

The FortiGate will update the dynamic address used in firewall policies based on the MAC address and other device and OS information for devices matching configured criteria. The criteria could be hardware vendor, hardware model, software OS, software version, or a combination of these parameters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/f7412aea04b6e8b3a32819679c2513f33d1c1cbea8dec79283b5f58cd107bff6.jpg)


Only existing devices whose device information has already been detected by the FortiGate and is known can be added to this dynamic address subtype. 

Similar to MAC address-based objects, the dynamic address subtype can be used as a source address for firewall policies, proxy policies, and ZTNA rules. The dynamic address subtype can be used as a source or destination address for transparent mode policies or a virtual wire pair policy. 

To use the dynamic Device & OS Identification subtype, go to System $>$ Feature Visibility and enable Dynamic Device & OS Identification. Once enabled, the dynamic address subtype can be configured on the Policy & Objects $>$ Addresses page. 

# ISDB well-known MAC address list

The Internet Service Database (ISDB) includes well-known vendor MAC address range lists. The lists can only be used for source MAC addresses in IPv4 policies, and include the vendor name and the MAC address ranges that the vendor belongs to. 

# To view the vendor list:

# diagnose vendor-mac id 

Please input Vendor MAC ID. 

ID: 1 name: "Asus" 

ID: 2 name: "Acer" 

ID: 3 name: "Amazon" 

ID: 4 name: "Apple" 

ID: 5 name: "Xiaomi" 

ID: 6 name: "BlackBerry" 

ID: 7 name: "Canon" 

ID: 8 name: "Cisco" 

ID: 9 name: "Linksys" 

ID: 10 name: "D-Link" 

ID: 11 name: "Dell" 

ID: 12 name: "Ericsson" 

ID: 13 name: "LG" 

ID: 14 name: "Fujitsu" 

ID: 15 name: "Fitbit" 

ID: 16 name: "Fortinet" 

ID: 17 name: "OPPO" 

ID: 18 name: "Hitachi" 

ID: 19 name: "HTC" 

ID: 20 name: "Huawei" 

ID: 21 name: "HP" 

ID: 22 name: "IBM" 

ID: 23 name: "Juniper" 

ID: 24 name: "Lenovo" 

ID: 25 name: "Microsoft" 

ID: 26 name: "Motorola" 

ID: 27 name: "Netgear" 

ID: 28 name: "Nokia" 

ID: 29 name: "Nintendo" 

ID: 30 name: "PaloAltoNetworks" 

ID: 31 name: "Polycom" 

ID: 32 name: "Samsung" 

ID: 33 name: "Sharp" 

ID: 34 name: "Sony" 

ID: 35 name: "Toshiba" 

ID: 36 name: "VMware" 

ID: 37 name: "Vivo" 

ID: 38 name: "Zyxel" 

ID: 39 name: "ZTE" 

# To view the MAC address ranges for a vendor:

```txt
# diagnose vendor-mac id 16  
Vendor MAC: 16(Fortinet)  
Version: 0000700021  
Timestamp: 201908081432  
Number of MAC ranges: 6  
00:09:0f:00:00:00 - 00:09:0f:ff:ff:ff  
04:d5:90:00:00:00 - 04:d5:90:ff:ff:ff  
08:5b:0e:00:00:00 - 08:5b:0e:ff:ff:ff  
70:4c:a5:00:00:00 - 70:4c:a5:ff:ff:ff  
90:6c:ac:00:00:00 - 90:6c:ac:ff:ff:ff  
e8:1c:ba:00:00:00 - e8:1c:ba:ff:ff 
```

# To query the vendor of a specific MAC address or range:

```txt
diagnose vendor-mac match 00:09:0f:ff:ff:48 Vendor MAC: 16(Fortinet), matched num: 1 
```

# To use the vendor ID in a firewall policy:

```txt
config firewall policy  
edit9 set name"policy_id_9" set uuid 6150cf30-308d-51e9-a7a3-bcbd05d61f93 set srcintf "wan2" set dstintf "wan1" set srcaddr "all" set dstaddr "all" set vendor-mac 36 16 set action accept set schedule "always" set service "ALL" set logtraffic all set auto-asic-offload disable set nat enable next end 
```

Only packets whose source MAC address belong to Fortinet or VMware are passed by the policy. 

# IPv6 MAC addresses and usage in firewall policies

Users can define IPv6 MAC addresses that can be applied to the following policies: 

l Firewall 

l Virtual wire pair 

l ACL/DoS 

l Central NAT 

l NAT64 

l Local-in 

In FortiOS, you can configure a firewall address object with a singular MAC, wildcard MAC, multiple MACs, or a MAC range. In this example, a firewall policy is configured in a NAT mode VDOM with the IPv6 MAC address as a source address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/c19bd4a057931b4c87c2a4bc91f45d94a9f4a5f5928e1392f35e062149ff9f8c.jpg)


IPv6 MAC addresses cannot be used as destination addresses in VDOMs when in NAT operation mode. 

# To configure IPv6 MAC addresses in a policy in the GUI:

# 1. Create the MAC address:

a. Go to Policy & Objects $>$ Addresses and select IPv6 Address. 

b. Click Create New. 

c. Enter an address name. 

d. For Type, select Device (MAC Address). 

e. Enter the the MAC address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/c3b8a6e8e3f80f597e4636b2c650a9b497c1b7962209ea8738bf24b404025111.jpg)


f. Click OK. 

# 2. Configure the policy:

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. For Source, select the IPv6 MAC address object. 

c. Configure the other settings as needed. 

d. Click OK. 

# To configure IPv6 MAC addresses in a policy in the CLI:

# 1. Create the MAC address:

```txt
config firewall1address6 edit"test-ipv6-mac-addr-1" set type mac set macaddr00:0c:29:b5:92:8d next   
end 
```

# 2. Configure the policy:

```txt
config firewall policy edit 2 set srcintf"wan2" set dstintf"wan1" set srcaddr "all" set dstaddr "all" set srcaddr6 "test-ipv6-mac-addr-1" "2000-10-1-100-0" set dstaddr6 "all" set action accept set schedule "always" set service "ALL" set logtraffic all set auto-asic-offload disable set nat enable next end 
```

# RSSO dynamic address subtype

The RSSO dynamic address object subtype can be used in a firewall policy's source and destination fields. It allows for more granular and precise policies based on RSSO group membership, enhancing security and flexibility when managing network traffic and enforcing policies. 

When the sub-type is rsso, the sso-attribute-value must be set. The IP address of the RADIUS single sign-on user matching the group value will be loaded to the address object. 

# To configure the RSSO dynamic address subtype:

```txt
config firewall address edit"test-rsso-addr-1" set type dynamic set sub-type rsso set sso-attribute-value <name(s)> next end 
```

# Variable

# Description

sub-type rsso 

RSSO address sub-type. 

sso-attribute-value <name (s)> 

RADIUS attributes value. 

# To check the RADIUS dynamic address database information :

```txt
diagnose test application radiusd {6 | 66} 
```

<table><tr><td>Test level</td><td>Description</td></tr><tr><td>6</td><td>Show RADIUS dynamic address database summary information.</td></tr><tr><td>66</td><td>Show RADIUS dynamic address database information.</td></tr></table>

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/8717803cfc50eab6a9042f88a3aa1dae5dcc352d789ce8d79ad5003288929964.jpg)


# To configure and use an RSSO dynamic address object:

1. Enable RADIUS account access on port 1. 

When the RADIUS server sends an RSSO message to the FortiGate on port 1, which includes an IP address, the FortiGate will add it to the RSSO dynamic address list. 

```txt
config system interface edit port1 append allowaccess radius-acct next end 
```

2. Configure the RADIUS user and user group for the RSSO address: 

```ruby
config user radius edit "rsso_server" set rsso enable set rsso-radius-response enable set rsso-secret \*\*\*\*\*\*\*\*\*\* set rsso-flush-ip-session enable next   
end   
config user group edit "rsso_g1" set group-type rsso set sso-attribute-value "rsso_group_1" next   
end 
```

3. Configure a dynamic address with RSSO subtype: 

```txt
config firewalladdress edit"test-rsso-addr-1" set type dynamic set sub-type rsso set sso-attribute-value "rsso_group_1" next   
end 
```

4. Apply the RSSO dynamic address as a destination in the firewall policy: 

```tcl
config firewall policy  
edit 44  
set name "nat44_policy"  
set srcinf "port2"  
set dstinf "port1"  
set action accept  
set srcaddr "10-1-100-0"  
set dstaddr "test-rsso-addr-1"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set auto-asic-offload disable  
set nat enable  
next  
end 
```

5. Check the RSSO dynamic address. In this case, 172.16.200.155 is loaded into the RSSO dynamic address: 

```txt
diagnose test application radiusd 6  
dynamic addresses total[vd:root]:0.  
dynamic addresses total[vd:vdom1]:1.  
name, ip_db-total  
test-rsso-addr-1, 1 
```

```txt
diagnose test application radiusd 66  
dynamic addresses total[vd:root]:0.  
dynamic addresses total[vd:vdom1]:1.  
name:test-rsso-addr-1, ip_db total:1.  
ip, installed  
172.16.200.155, 1. 
```

```txt
diagnose firewalldynamictest-rsso-addr-1 CMDBname:test-rsso-addr-1 test-rsso-addr-1:ID(90) ADDR(172.16.200.155) Total IP dynamic range blocks:0. Total IP dynamic addresses:1. 
```

6. Send a packet that hits the policy, then check the session to see that the RSSO dynamic address works as a destination in the firewall policy: 

```txt
# diagnose sys session list  
session info: proto=6 proto_state=07 duration=6 expire=115 timeout=3600 refresh_dir=both  
flags=00000000 socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
dst_user=dynamic_user_1 dst_authsrvr=vdom1 state=log may_dirty f00 
```

```txt
statistic(bytes/packets/allow_err): org=269/5/1 reply=715/4/1 tuples=2
tx speed(Bps/kbps): 42/0 rx speed(Bps/kbps): 112/0
origin->sink: org pre->post, reply pre->post dev=10->9/9->10 gwy=172.16.200.155/10.1.100.42
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:80(172.16.200.6:20042)
hook=pre dir=reply act=dnat 172.16.200.155:80->172.16.200.6:20042(10.1.100.42:20042)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=44 pol_uuididx=2522 auth_info=0 chk_client_info=0 vd=1
serial=0000254c tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=0000000 ngfwid=n/a
npu_state=0x00001 no_offload
no_ofld_reason: disabled-by-policy
total session: 1 
```

# ISDB record for SOCaaS

The Fortinet-FortiGuard.SOCaaS Internet service database (ISDB) entry for Fortinet SOCaaS enables policies to be configured for devices to forward data to SOCaaS collectors without relying on DNS. Eliminating the dependency on DNS reduces the risk of DNS mapping failures and helps ensure a more reliable and seamless data forwarding processing. 

# To check that the new entry is added to the ISDB:

1. Update the object versions: 

```txt
diagnose autoupdate versions   
Internet-service Full Database   
Version: 7.03917 signed   
Contract Expiry Date: n/a   
Last Updated using manual update on Wed Oct 30 10:33:22 2024   
Last Update Attempt: Wed Oct 30 10:33:22 2024   
Result: Updates Installed 
```

2. Check the Internet service database for the entry: 

```txt
# diagnose internet-service id 1245514   
Internet Service: 1245514(Fortinet-FortiGuard.SOCaaS)   
Version: 00007.03917   
Timestamp: 202410291605   
Number of Entries: 14   
66.35.19.120-66.35.19.120 country(840) region(283) city(23352) blocklist(0x0) reputation(5), popularity(5) domain(5225) botnet(0) proto(6) port(514)   
149.5.234.172-149.5.234.172 country(250) region(1509) city(24955) blocklist(0x0) reputation (5), popularity(5) domain(0) botnet(0) proto(6) port(514)   
154.52.2.164-154.52.2.164 country(276) region(697) city(7844) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514)   
154.52.2.169-154.52.2.169 country(276) region(697) city(7844) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514) 
```

```txt
154.52.2.182-154.52.2.182 country(276) region(697) city(7844) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514)  
154.52.4.160-154.52.4.160 country(840) region(283) city(21092) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514)  
154.52.4.192-154.52.4.192 country(840) region(283) city(21092) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514)  
154.52.4.195-154.52.4.195 country(840) region(283) city(21092) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514)  
154.52.4.197-154.52.4.197 country(840) region(283) city(21092) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514)  
154.52.4.204-154.52.4.204 country(840) region(283) city(21092) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514)  
154.52.4.224-154.52.4.224 country(840) region(283) city(21092) blocklist(0x0) reputation(5), popularity(5) domain(5225) botnet(0) proto(6) port(514)  
154.52.6.181-154.52.6.181 country(840) region(2039) city(1106) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514)  
154.52.22.161-154.52.22.161 country(36) region(1287) city(23487) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514)  
154.52.29.66-154.52.29.66 country(840) region(482) city(25915) blocklist(0x0) reputation(5), popularity(5) domain(0) botnet(0) proto(6) port(514) 
```

3. Check the entry in the GUI: 

a. Go to Policy & Objects $>$ Internet Service Database and select the Internet Service tab. 

b. Search for Fortinet-FortiGuard.SOCaaS. 

c. Hover over the result, and click View/Edit Entries. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/1d8414859e3d911e3b07bbfb8b2cc419541f45079fd55038a79faefdfee210d4.jpg)


# To use the new entry in a firewall policy:

1. Configure a firewall policy: 

```tcl
config firewall policy  
edit 99  
set name "ISDB_Policy"  
set srcintf "wan2"  
set dstintf "wan1"  
set action accept  
set srcaddr "all" 
```

```txt
set internet-service enable   
set internet-service-name "Fortinet-FortiGuard.SOCaaS"   
set schedule "always"   
set logtraffic all   
set auto-asic-offload disable   
set nat enable   
next   
end 
```

2. Generate and then check a log generated by traffic hitting the policy: 

```ini
1: date=2024-10-29 time=17:52:49 eventtime=1730249569310005321 tz=-0700" logid="000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.42 srcport=38380
srcintf="wan2" srcintfrole="lan" dstip=66.35.19.120 dstport=514 dstintf="wan1"
dstintfrole="undefined" srcuuid="70a3388c-dfec-51ea-f8dd-88267a721f36" srccountry="Reserved"
dstinetsvc="Fortinet-FortiGuard.SOCaaS" dstcountry="United States" dstregion="California"
dstcity="Sunnyvale" dstreputation=5 sessionid=474401 proto=6 action="close" policyid=99
policytype="policy" poluuid="ac8e35a2-dffd-51ea-9df6-e3860c663d3b" policyname="ISDB_Policy"
service="Fortinet-FortiGuard.SOCaaS" trandisp="snat" transip=172.16.200.10 transport=38380
appcat="unscanned" duration=2 sentbyte=300 rcvbyte=172 sentpkt=5 rcvpkt=4
mastersrcmac="00:0c:29:6e:3a:47" srcmac="00:0c:29:6e:3a:47" srcserver=0 
```

# Telemetry addresses and address groups

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with FortiTelemetry enabled on the System $>$ Feature Visibility page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 123. See also FortiTelemetry Administration Guide. 

After a FortiTelemetry agent is authorized in FortiOS, a dynamic telemetry address is automatically created. The name of the telemetry address is the serial number of the FortiTelemetry agent. See Connecting to FortiTelemetry agents on page 4037 for more information. 

A static telemetry address group named TELEMETRY is also available. The telemetry address from each approved FortiTelemetry agent is automatically added to the TELEMETRY group. 

You can view telemetry addresses and address groups in the GUI or CLI. 

In the GUI, go to the Policy & Objects $>$ Addresses pane, and click the Telemetry tab to view telemetry addresses and telemetry address groups. 

In the CLI, use the config firewall address command for telemetry addresses: 

```txt
config firewalladdress edit<FortiTelemetryagent serial number> set type dynamic set sub-type{telemetry} set agent-id<FortiTelemetryagent serial number> next   
end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>sub-type {telemetry}</td><td>Dynamic telemetry address.</td></tr><tr><td>agent-id &lt;FortiTelemetry agent serial number&gt;</td><td>Serial number of the FortiTelemetry agent, for example, FT100GTK24000001.</td></tr></table>

Use the config firewall addrgrp command for telemetry address groups: 

```batch
config firewall addrgrp edit"telemetry-group" set category telemetry set memberFT100GTK24000001 next end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>category {telemetry}</td><td>Members must be telemetry groups or telemetry addresses. Can be used to determine telemetry policy.</td></tr></table>

Use the config telemetry-controller global command to control whether telemetry addresses are automatically added to the TELEMETRY address group: 

```txt
config telemetry-controller global set auto-group-telemetry-addr {enable | disable} end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>auto-group-telemetry-addr {enable | disable}</td><td>Enable/disable automatically adding the telemetry address to the default address group named TELEMETERY (default = enable). 
• enable: Automatically add telemetry address to the default addgrp TELEMETRY. 
• disable: Do not automatically add telemetry address to the default addgrp TELEMETRY.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/676c6f6004f76da4d8561617e4012af5a0494db8522001f688dda4a3a7298d64.jpg)


In FortiOS 7.6.3, FortiTelemetry agents were represented as firewall addresses of type ipmask. The firewall address name started with the reserved prefixes "FT100G" or "FTLWIN" and included the agent's serial number. The telemetry address could not be renamed, and the firewall addresses were dynamically updated by telemetryd. 

When upgrading from FortiOS 7.6.3 to 7.6.4 or later: 

l The ipmask firewall address is automatically migrated to the new address type. Starting in FortiOS 7.6.4, telemetry firewall objects no longer require the "FT100G" or "FTLWIN" prefixes. Although the telemetry firewall objects can be renamed in the CLI, it is not recommended to rename the objects. 

l All existing telemetry addresses are added to the TELEMETRY address group. 

This topic includes the following examples: 

l Viewing telemetry addresses on page 1921 

l Adding telemetry addresses to TELEMETRY address group on page 1923 

l Creating telemetry address groups on page 1923 

l Viewing telemetry addresses before and after upgrade on page 1925 

# Viewing telemetry addresses

# To view telemetry addresses in the GUI:

1. Go to Policy & Objects $>$ Addresses $>$ Telemetry. The Telemetry Address pane is displayed. 

This example lists three telemetry addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/f350ce8a31e0d884114ad0096708bc4bd2e47b008fa690a6a5ba3069dbce5bcd.jpg)


<table><tr><td>Name</td><td>Name of the address is the serial number of the FortiTelemetry agent. Hover over the name to display a toolbar of additional information and buttons, such as Edit, Show in list, and View Matched Addresses.</td></tr><tr><td>Type</td><td>Displays Dynamic-Telemetry to indicate a dynamic type of address with sub-type telemetry.</td></tr><tr><td>Ref.</td><td>Displays the number of references to the address. Click the number to view current usage details and possible uses.</td></tr></table>

2. Click a telemetry address to display a tooltip of additional information and more buttons. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/56942820c0d2c1661f200778537a4f71f49f08a487b91394cc35ba35d1162ebf.jpg)


Edit 

Click to display the Edit Address pane and edit the address object. 

More 

Click to select >_Edit in the CLI. 

View Matched Addresses 

Click to view the resolved IP address for the FortiTelemetry agent. 

3. Click the View Matched Addresses button to view the resolved IP address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/7ce18891d4d161481d70498114374a3d4847375ee37f92f78d00674a65fa809b.jpg)


The Resolved Addresses pane is displayed and shows the IP address (10.1.100.106) of the FortiTelemetry agent. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/b1f296d4c22d678485bb48f2635808ae7cf6a08ec0461566e57c45610f1525ad.jpg)


# To view a telemetry address in the CLI:

1. View the telemetry address. 

The type is dynamic, the sub-type is telemetry, and the agent-id is the serial number of the FortiTelemetry agent: 

```txt
show full firewall address FTLWIN5798911362  
config firewall address  
edit"FTLWIN5798911362"  
set uuid 8e6e691a-4ba6-51f0-5a93-9e03e58c5a19  
set type dynamic  
set sub-type telemetry  
set comment''  
set associated-interface'' 
```

```txt
set color 0   
set fabric-object disable   
set agent-id "FTLWIN5798911362"   
next   
end 
```

2. View the IP address (10.1.100.106) of the FortiTelemetry agent. 

```txt
diagnose firewalldynamicaddressFTLWIN5798911362 CMDBname:FTLWIN5798911362 FTLWIN5798911362:ID(250) ADDR(10.1.100.106) Total IP dynamic range blocks:0. Total IP dynamic addresses:1. 
```

# Adding telemetry addresses to TELEMETRY address group

By default, FortiOS automatically adds the telemetry address from each approved FortiTelemetry agent to the default, static TELEMETRY group. Then you can select the TELEMETRY address group in a firewall policy to use all approved agents. 

To automatically add telemetry addresses to the TELEMETRY address group: 

```txt
config telemetry-controller global set auto-group-telemetry-addr enable end 
```

# Creating telemetry address groups

You can create telemetry address groups in the GUI or CLI. 

# To create a telemetry address group in the GUI:

1. Go to Policy & Objects $>$ Addresses $>$ Telemetry $>$ Telemetry Address Group. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/a90fc9c25ef305aa5db13c4fc00aca909cd8705de795259c1dad830b3d54b5d9.jpg)


# Create new

# Name

Click to create a new telemetry address group. 

Name of the telemetry address group. A default TELEMETRY address group is provided. 

Hover over the name to display a tooltip of additional information and buttons, such as Edit and Show in list. 

By default, FortiOS adds the telemetry address for each approved FortiTelemetry agent to the TELEMETRY address group. 

<table><tr><td>Type</td><td>Displays Group to indicate a group of telemetry addresses.</td></tr><tr><td>Members</td><td>Lists the members of the group. Members must be telemetry addresses or telemetry address groups.</td></tr><tr><td>Ref.</td><td>Displays the number of references to the address group. Click the number to view current usage details and possible uses.</td></tr></table>

2. Click the Create new button. The New Address Group pane is displayed. 

3. Set the following options and click OK. 

l Set Name to a unique name. 

l Set Type to Group. 

l Click Members, select Telemetry Address, and select one or more telemetry addresses or telemetry address groups. Click Close when done. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/31ac804376db918a32a4176964fd3f1a6ee40ba1c7656097e396286590a00996.jpg)


The telemetry group contains the selected telemetry addresses. 

4. Click OK to save the new address group. 

# To create a telemetry address group in the CLI:

1. Create a telemetry address group. 

The example Telemetry-group-1 is for a hardware agent. The type can be default or folder, and the category is telemetry. The member is the FT100GTK24000007 telemetry address: 

```txt
config firewall addrgrp edit"Telemetry-group-1" set type default set category telemetry set member "FT100GTK24000007" set comment '' set uuid 4f197cee-4d65-51f0-2942-8214af708a17 set exclude disable set color 0 set fabric-object disable next end 
```

2. Create a new telemetry address group. 

The example Telemetry-group-2 is for a software agent. The category is telemetry, and the member is the FTLWIN5798911362 telemetry address: 

```txt
config firewall addrgrp edit Telemetry-group-2 set category telemetry 
```

```batch
set member FTLWIN5798911362 next end 
```

# Viewing telemetry addresses before and after upgrade

During upgrade from FortiOS 7.6.3 to 7.6.4 or later, the ipmask telemetry address is migrated to the new telemetry type. 

# To view the telemetry address:

1. In FortiOS 7.6.3, view the configuration before upgrading to 7.6.4: 

```batch
show firewalladdress   
configfirewalladdress edit"FTLWIN5798911362" set uuid adfe7cd2-4d6f-51f0-5f30-08450239a4e7 set subnet 10.1.100.106 255.255.255.255 next edit"FTLWIN8662451639" set uuid ae9083b6-4d6f-51f0-b13d-a61ffcd634e9 set subnet 10.1.100.108 255.255.255.255 next edit"FT100GTK24000007" set uuid cd9c80f2-4d6f-51f0-4d5a-b160e44881d1 set subnet 192.168.14.8 255.255.255.255 next end 
```

2. Upgrade FortiOS to 7.6.4 or later. 

3. In FortiOS 7.6.4, view the configuration. 

For each address, the type is dynamic, the sub-type is telemetry, and the agent-id is the serial number for the FortiTelemetry agent. 

```txt
show firewalladdress   
configfirewalladdress edit"FTLWIN5798911362" set uuid 8489a542-4d70-51f0-327e-e91bd439cf25 set type dynamic set sub-type telemetry set agent-id "FTLWIN5798911362" next edit"FTLWIN8662451639" set uuid 8489a9d4-4d70-51f0-153f-e36cde5329d0 set type dynamic set sub-type telemetry set agent-id "FTLWIN8662451639" next edit"FT100GTK24000007" set uuid 8489ae5c-4d70-51f0-1617-716c6bd9df2a 
```

```txt
set type dynamic   
set sub-type telemetry   
set agent-id "FT100GTK24000007"   
next   
end 
```

# Protocol options

Firewall policies contain a Protocol Options field that defines the parameters for handling protocol-specific traffic. Multiple protocol options profiles can be configured in FortiOS since the requirements may differ between policies. A single protocol options profile is applied per policy, but the profile can be used in multiple policies. 

To create a protocol options profile, go to Policy & Objects $>$ Protocol Options. The following settings can be configured. 

# Log oversized files

Enable this option to log the occurrence of oversized files being processed. This does not change how they are processed. It only allows the FortiGate to log that they were either blocked or allowed through. 

It is common practice to allow larger files through without antivirus processing. Monitor the logs for the frequency of oversized file processing to determine whether or not to alter the settings for treating oversized files. The threshold setting for oversized files and emails is located in the Common Options section. 

# RPC over HTTP

This protocol is used by Microsoft Exchange Servers to perform virus scanning on emails that use RPC over HTTP. 

# Protocol port mapping

To optimize the FortiGate’s resources, the mapping and inspection of the following protocols can be enabled or disabled: 

l HTTP 

l IMAP 

l MAPI 

l SMTP 

l FTP 

l DNS 

l POP3 

l NNTP 

l CIFS 

Each protocol has a default TCP port. The ports can be modified to inspect any port with flowing traffic. The packet headers indicate which protocol generated the packet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/f83828900f3fbbef8b43b10a8d9b809ee5b0931f0aef2da02169ca52495ba897.jpg)


Protocol port mapping only works with proxy-based inspection. Flow-based inspection inspects all ports regardless of the protocol port mapping configuration. 

# Common options

The Comfort Clients and Block Oversized File/Email options apply to multiple protocols. 

# Comfort clients

When proxy-based antivirus scanning is enabled, the FortiGate buffers files as they are downloaded. Once the entire file is captured, the FortiGate begins scanning the file. The user must wait during the buffering and scanning procedure. After the scan is completed and if no infection is found, the file is sent to the next step in the process flow. If the file is large, this part of the process can take some time. In some cases, enough time that some users may get impatient and cancel the download. 

The Comfort Clients option mitigates this potential issue by feeding a trickle of data while waiting for the scan to complete. The user is aware that processing is taking place, and that there has not been a failure in the transmission. The slow transfer rate continues until the antivirus scan is complete. The transfer will proceed at full speed once the file is scanned successfully and does not contain any viruses. 

If there is evidence of an infection, the FortiGate caches the URL and drops the connection. The client does not receive any notification of what happened because the download to the client has already started. Instead, the download stops and the user is left with a partially downloaded file. If the user tries to download the same file again within a short period of time, the cached URL is matched and the download is blocked. A notification is displayed that the download was blocked. The number of URLs in the cache is limited by the size of the cache. 

Client comforting is available for HTTP and FTP traffic. If the FortiGate supports SSL content scanning and inspection, client comforting can be configured for HTTPS and FTPS traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/3bbb98e0c860e0a0618f2c49b8366d3c086c071c6ad8bfd5eff9aed9f3b48c9f.jpg)


Buffering the entire file allows the FortiGate to eliminate the danger of missing an infection due to fragmentation because the file is reassembled before examination. This buffering is performed whenever the Comfort Clients option is disabled. 

Client comforting can send unscanned and potentially infected content to the client, so only enable this option if you are prepared to accept this risk. Keeping the client comforting interval high and the amount low will reduce the amount of potentially infected data that is downloaded. 

# Block oversized files and emails

This option is related to antivirus scanning. The FortiGate has a finite amount of resources to buffer and scan a file. If a large file (such as an ISO image or video file) is downloaded, this could overwhelm or exceed the FortiGate’s memory, especially if other large files are being downloaded at the same time. 

A threshold is assigned to identify an oversize file or email. The default is 10 MB. The range varies per model, and the minimum is 1 MB. Any file or email over this threshold will not be processed by policies applying the antivirus security profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/240addce2c786e9c2872de74ec5d9cdb2257f3cedd5d9d0e70bc93d04f01b521.jpg)


If the FortiGate enters conserve mode on a regular basis, lowering the threshold can lessen the impact of processing the files on memory. This can increase risk, even though malware is more likely to be in smaller files. 

# Web options

The Chunked Bypass option applies to traffic containing web protocols. 

# Chunked bypass

Chunked bypass is a mechanism in HTTP 1.1 that allows a web server to start sending chunks of dynamically generated output in response to a request before actually knowing the actual size of the content. For dynamically generated content, enabling chunked bypass speeds up the initial response to HTTP requests, but the content is not held in the proxy as an entire file before proceeding. 

# Email options

The Allow Fragmented Messages and Append Signature (SMTP) options apply to email protocols. 

# Allow fragmented messages

The specifications of RFC 2046 allow for the breaking up of emails and sending the fragments in parallel to be rebuilt and read at the other end by the mail server. It was originally designed to increase the performance over slower connections where larger email messages were involved. Feasibility of using this function depends on the mail configuration. Outside of Microsoft Outlook, not many email clients are set up to break up messages like this. The drawback of this feature is that if malware is broken up between multiple fragments of the message, there is a risk that it will not be detected by some antivirus configurations because all the code may not be present at the same time to identify the malware. 

# Append signature

This option adds a plain text email signature to SMTP email messages as they pass through the FortiGate. The message maximum is 1023 characters. 

This feature works best in an environment where there is some standardization of what goes into the senders' personal signatures so that there is no duplication or contradiction of information. For example: 

l This email should not be forwarded without prior approval. 

l Please consider the environment before printing this email. 

l For questions regarding purchasing our products, please call ... 

# Stripping the X-Forwarded-For value in the HTTP header

The X-Forwarded-For value in the HTTP header can be stripped when the strip-x-forwarded-for option is enabled under firewall profile-protocol-options. This feature sets the value to empty using the IPS engine. 

The following types of traffic support X-Forwarded-For stripping: 

l HTTP/1.1, HTTP/2, and HTTP/3 traffic that matches an NGFW mode security policy with flow-based inspection. 

l Plain HTTP/1.1 traffic that matches a firewall policy with proxy-based inspection. 

The following types of traffic do not support X-Forwarded-For stripping: 

l HTTPS traffic that matches a firewall policy with proxy-based inspection. 

l HTTP and HTTPS traffic that matches an explicit web proxy policy. 

# Example

In this example, FGT-A is configured with strip-x-forwarded-for enabled for HTTP. On FGT-B, the IPS sensor is configured to monitor the Eicar.Virus.Test.File signature. The IPS logs on FGT-B are used to verify the traffic sent from FGT-A to FGT-B, namely the forwardedfor value in the rawdata field. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/90a24ce50f7ce4fdfd7990fa7da6f39f5349fc74b5054f183332816b5dfe59be.jpg)


# To configure X-Forwarded-For stripping:

1. Configure FGT-A: 

a. Configure the protocol options for HTTP: 

```txt
config firewallprofile-protocol-options edit"protocol-xff" config http set ports80 unset options set strip-x-forwarded-for enable unset post-lang end next   
end 
```

b. Configure the firewall policy (ensure that an IPS sensor is applied): 

```txt
config firewall policy edit1 
```

```txt
set srcintf "port2"  
set dstintf "port5"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set profile-protocol-options "protocol-xff"  
set ssl-ssl-profile "ssl-deep"  
set ips-sensor "default"  
set nat enable  
next  
end 
```

2. Configure FGT-B: 

a. Configure the IPS sensor with extended logging: 

```txt
configips sensor edit"monitor-eicar" setextended-log enable configentries edit1 set rule 29844 setstatus enable set action pass next end next   
end 
```

b. Configure the firewall policy (ensure that an IPS sensor is applied): 

```txt
config firewall policy  
edit 3  
set srcintf "port5"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set ssl-ssh-profile "ssl-deep"  
set ips-sensor "monitor-eicar"  
set nat enable  
next  
end 
```

# To verify the configuration:

1. Use a cURL request to send HTTPS traffic with HTTP header X-Forwarded-For from the Client PC to the Server PC: 

```batch
curl -vk -H "X-Forwarded-For: 10.22.22.22" https://172.16.200.52/eicar.com 
```

2. On FGT-B, verify the corresponding IPS logs. 

a. For HTTP/1.1, the X-Forwarded-For value is removed from the rawdata field, and the forwardedfor value is not included: 

```txt
1: date=2023-09-21 time=14:05:34 eventtime=1695330334919589600 logid="0419016384"
type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="info"
srcip=10.1.1.1 srccountry="Reserved" dstip=172.16.200.42 dstcountry="Reserved"
srcintf="port5" srcintfrole="undefined" dstintf="port1" dstintfrole="undefined"
sessionid=2471 action="detected" proto=6 service="HTTPS" policyid=3 poluuid="782b9e86-58a3-51ee-8e0f-79c7682223dd" policytype="policy" attack="Eicar.Virus.Test.File"
srcport=36018 dstport=443 hostname="172.16.200.42" url="/eicar.com" agent="curl/7.61.1"
httpmethod="GET" direction="incoming" attackid=29844 profile="monitor-eicar"
ref="http://www.fortinet.com/ids/VID29844" incidentserialno=75497475 msg="file_transfer:Eicar.Virus.Test.File" rawdataid="1/1" rawdata="Response-Content-Type=application/x-msdos-program" crscore=5 craction=65536 crlevel="low" 
```

b. For HTTP/2 and HTTP/3, the X-Forwarded-For value is removed from the rawdata field, and forwardedfor is included: 

```txt
1: date=2023-09-21 time=14:05:56 eventtime=1695330356543624871 logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="info" srcip=10.1.1.1 srccountry="Reserved" dstip=172.16.200.52 dstcountry="Reserved" srcintf="port5" srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" sessionid=2474 action="detected" proto=6 service="HTTPS" policyid=3 poluid="782b9e86-58a3-51ee-8e0f-79c7682223dd" policytype="policy" attack="Eicar.Virus.Test.File" srcport=37786 dstport=443 hostname="172.16.200.52" url="/eicar.com" agent="curl/7.61.1" httpmethod="GET" direction="incoming" attackid=29844 profile="monitor-eicar" ref="http://www.fortinet.com/ids/VID29844" incidentserialno=75497476 msg="file_transfer:Eicar.Virus.Test.File" rawdataid="1/1" forwardedfor("\\r\n" rawdata="Response-Content-Type=application/x-msdos-program" crscore=5 craction=65536 crlevel="low" 
```

3. On FGT-A, disable strip-x-forwarded-for for HTTP: 

```txt
config firewallprofile-protocol-optionsedit"protocol-xff"config httpset strip-x-forwarded-for disableendnextend 
```

4. Send the same HTTPS traffic with HTTP header X-Forwarded-For from the Client PC to the Server PC. 

5. On FGT-B, verify the corresponding IPS log, which includes forwardedfor and X-Forwarded-For values in the rawdata field: 

```txt
1: date=2023-09-21 time=16:33:06 eventtime=1695339187144132034 logid="0419016384" type="utm"
subtype="ips" eventtype="signature" level="alert" vd="root" severity="info" srcip=10.1.1.1
srccountry="Reserved" dstip=172.16.200.52 dstcountry="Reserved" srcintf="port5"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" sessionid=3776
action="detected" proto=6 service="HTTPS" policyid=3 poluuid="782b9e86-58a3-51ee-8e0f-
79c7682223dd" policytype="policy" attack="Eicar.Virus.Test.File" srcport=37788 dstport=443
hostname="172.16.200.52" url="/eicar.com" agent="curl/7.61.1" httpmethod="GET"
direction="incoming" attackid=29844 profile="monitor-eicar"
ref="http://www.fortinet.com/ids/VID29844" incidentserialno=75497478 msg="file_transfer:
Eicar.Virus.Test.File" rawdataid="1/1" forwardedfor="10.22.22.22" rawdata="Response-Content-
Type=application/x-msdos-program|X-Forwarded-For=10.22.22.22" crscore=5 craction=65536
crlevel="low" 
```

# Traffic shaping

A FortiGate provides quality of service (QoS) by applying bandwidth limits and prioritization to network traffic. Traffic shaping is one technique used by the FortiGate to provide QoS. A basic approach to traffic shaping is to prioritize higher priority traffic over lower priority traffic during periods of traffic congestion. This provides a stabilizing effect for important traffic while throttling less important traffic. 

The FortiGate can be configured to deliver traffic shaping with policing or traffic shaping with queuing. The general difference between the two is as follows: 

<table><tr><td>Technique</td><td>Description</td></tr><tr><td>Traffic shaping with policing</td><td>When traffic exceeds the configured bandwidth limits, traffic is dropped.</td></tr><tr><td>Traffic shaping with queuing</td><td>When traffic exceeds the configured bandwidth limits, traffic is delayed for transport until bandwidth frees up. Traffic may be dropped if the queues are full.</td></tr></table>

Policing and queuing can both prioritize traffic and deliver guaranteed bandwidth and maximum bandwidth by setting bandwidth limits. The implementation differs though, since queuing uses queues, and policing does not. In queuing, before a packet egresses an interface, it is first enqueued to a queue using an algorithm such as RED or FIFO. The kernel dequeues the packet based on the HTB algorithm before sending it out. In policing, traffic simply drops if it is over the allocated bandwidth. 

The following topics provide information about configuring traffic shaping: 

l Traffic shaping policies on page 1935 

l Traffic shaping profiles on page 1944 

l Traffic shapers on page 1955 

l Global traffic prioritization on page 1972 

l DSCP matching and DSCP marking on page 1976 

l Examples on page 1983 

# Configuration methods

There are different methods to configure traffic shaping on the FortiGate. The following table lists the methods and their capabilities in order of preference. If all three methods are configured, the first will be preferred over the second, which is preferred over the third. 

<table><tr><td rowspan="2">Method</td><td colspan="2">Policing</td><td>Queuing</td></tr><tr><td>Traffic prioritization</td><td>Guaranteed and maximum bandwidth limits</td><td>Traffic queuing</td></tr><tr><td>Traffic shaping profile*</td><td>Yes</td><td>Yes, based on percentage of outbandwidth</td><td>Yes</td></tr><tr><td>Traffic shaper</td><td>Yes</td><td>Yes, based on rate</td><td>No</td></tr><tr><td>Global traffic prioritization</td><td>Yes</td><td>No</td><td>No</td></tr></table>


* Traffic shaping profiles are configured as either policing or queuing types. Queuing allows for additional options when configuring a shaping class entry. 


The features of each method’s implementation are slightly different. The following is a brief summary of the traffic policing features and the approach each method takes. 

# Traffic prioritization

The FortiGate can place packets into different priority levels in order to prioritize certain traffic over others. 

<table><tr><td>Method</td><td>Description</td></tr><tr><td>Traffic shaping profile</td><td>Traffic is placed into classes. A total of 30 classes are available. For each class, traffic can be configured into five priority levels.</td></tr><tr><td>Traffic shaper</td><td>Traffic can be prioritized into the high (2), medium (3), or low (4) levels. When traffic is below the guaranteed bandwidth of the shaper, the traffic is automatically applied the critical level (1).</td></tr><tr><td>Global traffic prioritization</td><td>Traffic is prioritized into high (2), medium (3), or low (4) based on ToS (type of service) or DSCP.</td></tr></table>

# Guaranteed and maximum bandwidth limits

The general purpose for configuring guaranteed bandwidth is to allocate a certain proportion of the total outbandwidth to guarantee transport for a certain type of traffic. This is configured and handled differently in each method. 

A traffic shaping profile, when applied to an interface’s egress shaping profile, can be configured to use up to $100 \%$ of the interface’s configured bandwidth between all the classes. It does not matter what priority is configured in each class. The guaranteed bandwidth is always honored. 

Traffic shapers, however, do not have a hard limit on the guaranteed bandwidth. Administrators need to be aware how much guaranteed bandwidth has been allocated to all their traffic shapers, so that they do not exceed the total outbandwidth of an interface. Traffic under the guaranteed bandwidth of a traffic shaper is given a priority of one. If the total traffic with priority one exceeds the total outbandwidth, traffic can be dropped. 

The maximum bandwidth limit caps the maximum bandwidth that can be used. This is configured as a percentage of the outbandwidth in a traffic shaping profile. It is configured as a rate for traffic shapers. 

# Configuring outbandwidth

Traffic shaping is generally configured for egress traffic leaving the FortiGate. Therefore, it is necessary for the interface outbandwidth to be defined for traffic prioritization to take place in all of the traffic shaping configuration methods. Interface outbandwidth is also needed when defining the guaranteed and maximum bandwidth in a traffic shaping profile. 

For traffic shapers, configuring outbandwidth is not necessary to apply maximum bandwidth limits; however, outbandwidth is necessary for guaranteed bandwidth. Traffic under the guaranteed bandwidth limit on a traffic shaper is given priority 1. If outbandwidth is not configured, traffic prioritization does not take place and the priority is meaningless. 

# Traffic shaping policy

Traffic shaping profiles and traffic shapers are methods of policing traffic. Traffic shaping policies are used to map traffic to a traffic shaper or assign them to a class. 

A traffic shaping policy is a rule that matches traffic based on certain IP header fields and/or upper layer criteria. For example, it can match traffic based on source and destination IP, service, application, and URL category. One common use case is to match traffic based on the ToS or DS (differentiated services) field in the IP header. This allows Type of Service or Differentiated Services (DiffServ) tags to be read from traffic from a downstream device and prioritized accordingly on the FortiGate. 

# DSCP matching and DSCP marking

DSCP matching and DSCP marking can be performed on a firewall shaping policy and a regular firewall policy. DSCP matching is used to match DSCP tags from ingress traffic, and DSCP marking is used to change the DSCP tag on egress traffic. 

In a firewall shaping policy and regular firewall policy, use the tos and tos-mask fields to perform DSCP matching. Use the diffserv-forward and diffserv-reverse fields to perform DSCP marking. 

# Traffic shaping policies

As mentioned in Traffic shaping on page 1932, traffic shaping starts with the traffic shaping policy. Traffic shaping policies are used to map traffic to a traffic shaper or assign them to a class. Traffic is then shaped by the shaper or the shaping profile that is applied on an interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/e9475571547be562b1e435b3836142e2595c07ed440a2b48aa0ca48d6e5f1cd3.jpg)


Traffic can also be shaped by applying traffic shapers directly on a firewall policy. However, this legacy approach can only be configured from the CLI, and is not a preferred method for applying traffic shaping. As the number of firewall policies increases, managing shaping on each individual policy becomes increasingly difficult. For the same reason, it is also not recommended to mix the legacy approach with traffic shaping policies to avoid the added complexity. 

# Overview

A traffic shaping policy is a rule that matches traffic based on certain IP header fields and/or upper layer criteria. When traffic hits the firewall, the FortiGate will first look up a firewall policy, and then match a shaping policy. The matching traffic will apply a traffic shaper, class ID, or assign a DSCP DiffServ tag to the outgoing traffic. 

The traffic shaping policies must be placed in the correct order in the traffic shaping policy list page to obtain the desired results. Policies are matched from top-down, so the traffic shaping policies should be arranged in a sequence that places the more granular policies above general policies. 

The policy can be configured by going to Policy & Objects $>$ Traffic Shaping and selecting the Traffic Shaping Policy tab. If the menu does not display the traffic shaping settings, go to System $>$ Feature Visibility and enable Traffic Shaping. 

# Configuring traffic shaping policies

A traffic shaping policy can be split into two parts: 

l Options used to match the traffic 

l Options used to apply actions to the matched traffic 

In the GUI, the options are configured in the If Traffic Matches and Then sections. In the CLI, all options are configured under config firewall shaping-policy. Some options can only be configured from the CLI. 

The following options can be configured for traffic matching criteria: 

<table><tr><td>GUI option</td><td>CLI option</td><td>Description</td></tr><tr><td>Source</td><td></td><td></td></tr><tr><td>Address</td><td>set srcaddr &lt;address_object&gt;</td><td>Select the address object to match the source IP.</td></tr><tr><td>User</td><td>set users &lt;user_object&gt;</td><td>Select the user object to match the user authenticated for the session.</td></tr><tr><td>Internet Service</td><td>set internet-service-src enable 
set internet-service-src-name &lt;name&gt; 
set internet-service-src-group &lt;group&gt; 
set internet-service-src-custom &lt;custom&gt; 
set internet-service-src-custom-group &lt;custom_group&gt;</td><td>Select the internet service to match the source of the incoming traffic. Internet service currently cannot be used with source address.</td></tr><tr><td>Destination</td><td></td><td></td></tr><tr><td>Address</td><td>set dstaddr &lt;address_object&gt;</td><td>Select the address object to match the destination IP.</td></tr><tr><td>Internet Service</td><td>set internet-service enable set internet-service-name &lt;name&gt; set internet-service-group &lt;group&gt; set internet-service-custom &lt;custom&gt; set internet-service-custom-group &lt;custom_group&gt;</td><td>Select the internet service to match the destination of the incoming traffic. Internet service currently cannot be used with destination address and service.</td></tr><tr><td>Schedule</td><td>set schedule &lt;schedule&gt;</td><td>Enable to select a schedule (one-time, recurring, or group).</td></tr><tr><td>Service</td><td>set service &lt;service&gt;</td><td>Select the service or service group for the traffic.</td></tr><tr><td>Application</td><td></td><td>Application control must be enabled in the related firewall policy to learn the application of the traffic.</td></tr><tr><td>Application</td><td>set application &lt;application&gt;</td><td>Select the application to match the application of the traffic.</td></tr><tr><td>Category</td><td>set app-category &lt;category&gt;</td><td>Select the application category to match the application of the traffic.</td></tr><tr><td>Group</td><td>set app-group &lt;groups&gt;</td><td>Select the application group to match the application of the traffic.</td></tr><tr><td>URL Category</td><td>set url-category &lt;category&gt;</td><td>Select the URL category to match the URL of the traffic. A web filter profile must be enabled in the related firewall policy to know the URL of the traffic (see Web filter on page 2138).</td></tr><tr><td>n/a</td><td>set tos-mask &lt;hexadecimalMASK&gt; set tos &lt;value&gt; set tos-negate {enable | disable}</td><td>Specify the type of service (ToS) and mask to match. These options can only be configured in the CLI.</td></tr></table>

The following options can be configured for actions to apply to the matched traffic: 

<table><tr><td>GUI option</td><td>CLI option</td><td>Description</td></tr><tr><td>Outgoing interface</td><td>set dstintf &lt;interface&gt;</td><td>Select the destination interface that the traffic shaping applies to (required).</td></tr><tr><td>Apply shaper</td><td></td><td></td></tr><tr><td>Shared shaper</td><td>set traffic-shaper &lt;shaper&gt;</td><td>Select the shared shaper to be applied to traffic in the ingress-to-egress direction. For example, on traffic that egresses on the wan interface, the shaper is applied to upload or outbound traffic.</td></tr><tr><td>Reverse shaper</td><td>set traffic-shaper-reverse &lt;shaper&gt;</td><td>Select the reverse shaper to be applied to traffic in the egress-to-ingress direction. For example, on traffic that egresses on the wan interface, the shaper is applied to download or inbound traffic.</td></tr><tr><td>Per-IP shaper</td><td>set per-ip-shaper &lt;shaper&gt;</td><td>Select the per-IP shaper. Per-IP shapers affect downloads and uploads. The allotted bandwidth applies to each individual IP. In a shared shaper, the allotted bandwidth applies to all IPs.</td></tr><tr><td colspan="3">Assign shaping class ID</td></tr><tr><td>Traffic shaping class ID</td><td>set class-id &lt;class&gt;</td><td>Set the class ID to apply the matching traffic. Class IDs are further prioritized within a traffic shaping profile and applied to an interface.</td></tr><tr><td>n/a</td><td>set diffserv-forward {enable | disable} 
set diffservcode-forward &lt;code&gt; 
set diffserv-reverse {enable | disable} 
set diffservcode-reverse &lt;code&gt;</td><td>Specify the settings to apply a DSCP tag to the forward or reverse traffic. The DiffServ code is in 6-bit binary format. These options can only be configured in the CLI.</td></tr></table>

Traffic shapers and class IDs can be applied at the same time when configuring traffic shaping policies. However, to reduce the complexity, it is recommended to use one method over the other. 

The following topics include examples with traffic shaping policies: 

l Local-in and local-out traffic matching on page 1938 

l VLAN CoS matching on a traffic shaping policy on page 1941 

l Interface-based traffic shaping profile on page 1983 

l Shared traffic shaper on page 1955 

l Per-IP traffic shaper on page 1960 

# Local-in and local-out traffic matching

A FortiGate can apply shaping policies to local traffic entering or leaving the firewall interface based on source and destination IP addresses, ports, protocols, and applications. 

```txt
config firewallshaping-policy
edit <id>
    set traffic-type {forwarding | local-in | local-out}
    next
end 
```

This topic contains the following examples: 

l Example 1: local-in traffic shaping 

l Example 2: local-out traffic shaping 

# Example 1: local-in traffic shaping

In this example, the traffic shaping policy applies to local-in traffic. The local-in traffic originates from the Linux client and is destined to port1 on the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/53e9af3b6303b82a6e6b6192aa3f052bccfcdb115eec4486af1ae70fdc9a3a3f.jpg)


# To configure the traffic shaping policy:

```txt
config firewallshaping-policy edit2 settraffic-typelocal-in set service"ALL" set schedule"always" set class-id3 set srcaddr"all" set dstaddr"all" next   
end 
```

# To verify the configuration:

1. Check the shaping policy information for local-in traffic to verify that the correct class ID (3) is applied: 

```txt
# diagnose firewall iprote list 100018
policy index=2 uuid_idx=1300 action=accept
flag (0):
schedule(always)
cos_fwd=0 cos_rev=0
group=00100018 av=00000000 au=00000000 split=00000000
host=1 chk_client_info=0x0 app_list=0 ips_view=0
misc=0
zone(1): 0 -> zone(1): 0
source(1): 0.0.0.0-255.255.255.255, uuid_idx=1106,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=1106,
service(1):
[0:0x0:0/(0,65535)-(0,65535)] flags:0 helper:auto
class_id: 3 
```

2. Check the session list to verify that the class ID (3) matches the shaping policy ID (2): 

```python
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=1195 expire=3574 timeout=3600 flags=00000000  
socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=3 shaping_policy_id=2 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=log local may_dirty  
statistic(bytes/packets/allow_err): org=18274/350/1 reply=826037/603/1 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 1/0  
orgin->sink: org pre->in, reply out->post dev=17->34/34->17 gwy=172.16.200.2/0.0.0.0  
hook=pre dir=org act=noop 172.16.200.254:55432->172.16.200.2:443(0.0.0.0:0)  
hook=post dir=reply act=noop 172.16.200.2:443->172.16.200.254:55432(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0)  
src_mac=08:5b:0e:7d:42:db  
misc=0 policy_id=4294967295 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=1  
serial=0000009d tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0000000  
no_ofld_reason: local 
```

# Example 2: local-out traffic shaping

In this example, the traffic shaping policy applies to local-out traffic. The local-out traffic originates from port2 on the FortiGate and is destined to an external web server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/236c470b7c8c5d5109c53592f0030c95676d07f2d0477ec01b8c9061da657be8.jpg)


# To configure the traffic shaping policy:

```txt
config firewallshaping-policy edit3 settraffic-typelocal-out set service"ALL" set schedule"always" set class-id2 set srcaddr"all" set dstaddr"all" next   
end 
```

# To verify the configuration:

1. Check the shaping policy information for local-out traffic to verify that the correct class ID (2) is applied: 

```python
# diagnose firewall iprote list 100019  
policy index=3 uuid_idx=1301 action=accept  
flag (0):  
schedule(always)  
cos_fwd=0 cos_rev=0  
group=00100019 av=00000000 au=00000000 split=00000000  
host=1 chk_client_info=0x0 app_list=0 ips_view=0  
misc=0  
zone(1): 0 -> zone(1): 0  
source(1): 0.0.0.0-255.255.255.255, uuid_idx=1106,  
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=1106,  
service(1): [0:0x0:0/(0,65535)->(0,65535)] flags:0 helper:auto  
class_id: 2 
```

2. Check the session list to verify that the class ID (2) matches the shaping policy ID (3): 

```python
# diagnose sys session list  
session info: proto=6 proto_state=05 duration=40 expire=110 timeout=3600 flags=00000000  
socketype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=2 shaping_policy_id=3 ha_id=0 policy_dir=0 tunnel=/vlan_cos=255/255  
state=log local  
statistic(bytes/packets/allow_err): org=3676/14/1 reply=3848/11/1 tuples=2  
tx speed(Bps/kbps): 90/0 rx speed(Bps/kbps): 94/0  
origin->sink: org out->post, reply pre->in dev=34->17/17->34 gwy=0.0.0.0/172.16.200.2  
hook=out dir=org act=noop 172.16.200.2:19178->140.174.22.68:443(0.0.0.0:0)  
hook=in dir-reply act=noop 140.174.22.68:443->172.16.200.2:19178(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0)  
dst_mac=08:5b:0e:7d:42:db  
misc=0 policy_id=0 pol_uuididx=0 auth_info=0 chk_client_info=0 vd=1  
serial=00000f1b tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0000000  
no_ofld_reason: local 
```

# VLAN CoS matching on a traffic shaping policy

A FortiGate can use the class of service (CoS) value of VLAN packets as a matching criterion for shaping policies. This enables the FortiGate to prioritize traffic based on the CoS value assigned by the switch or router. 

```txt
config firewallshaping-policy editid> settraffic-type{forwarding|local-in|local-out} setcos-mask<3-bit_binary> setcos<3-bit_binary> next   
end 
```

<table><tr><td>traffic-type {forwarding | local-in | local-out}</td><td>Set the traffic type.
· forwarding: use forwarding traffic (default)
· local-in: local-in traffic
· local-out: local-out traffic</td></tr><tr><td>cos-mask &lt;3-bit_binary&gt;</td><td>Set the VLAN CoS evaluated bits, 3-bit binary (000 - 111). This setting is only available for forwarding traffic.</td></tr><tr><td>cos &lt;3-bit_binary&gt;</td><td>Set the VLAN CoS bit pattern, 3-bit binary (000 - 111). This setting is available once cos-mask is configured.</td></tr></table>

# Example

In this example, FortiGate A forwards traffic to FortiGate B with VLAN CoS 3, which matches firewall policy 6. When FortiGate B receives traffic, it applies the traffic shaping policy and will prioritize based on the CoS value. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/af502225879b827772ebfb48ff5ccb73dff78efdbb281f631bec2cf57f4740f2.jpg)


The VLAN CoS range is 000 to 111 (0 - 7), which includes the following values: 000, 001, 010, 011, 100, 101, 110, and 111. The cos and cos-mask settings can be used to match multiple vlan_cos values with a single shaping policy. The following matching logic is used: (vlan_cos AND  cos-mask) $= =$ (cos AND cos-mask). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ac0fad8d1ca77fc6a88694eb30d7f497b85890d4594d90384f4abea379d920ac.jpg)


To match all possible vlan_cos values, set the cos-mask to 000. 

# To configure VLAN CoS marking with traffic shaping:

1. Configure the firewall policy on FortiGate A with VLAN CoS forwarding: 

```tcl
config firewall policy  
edit 6  
set srcintf "port1"  
set dstintf "vlan100"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set vlan-cos-fwd 3  
next  
end 
```

Traffic marked with CoS 3 will be forwarded to FortiGate B. 

2. On FortiGate A, check the session list to verify that CoS 3 is marked: 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=1 expire=59 timeout=0 flags=00000000 socktype=0  
socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=3/255  
state=log may_dirty npu f00  
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=19->47/47->19 gwy=20.20.20.2/10.1.100.11  
hook=pre dir=org act=noop 10.1.100.11:28489->192.168.4.33:8(0.0.0.0:0)  
hook=post dir=reply act=noop 192.168.4.33:28489->10.1.100.11:0(0.0.0.0:0)  
src_mac=00:0c:29:57:2a:01 dst_mac=70:4c:a5:7d:d4:95  
misc=0 policy_id=6 pol_uuid_idx=1128 auth_info=0 chk_client_info=0 vd=2  
serial=000717ca tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x4000c00 ofld-0 offld-R  
npu info: flag=0x81/0x81, offload=8/8, ips_offload=0/0, epid=79/78, ipid=78/79,  
vlan=0x0000/0x0064  
vlifid=78/79, vtag_in=0x0000/0x0064 in_npu=2/2, out_npu=2/2, fwd_en=0/0, qid=0/1 
```

3. Configure the traffic shaping policy to match VLAN CoS 3: 

```txt
config firewall shaping-policy edit 1 set traffic-type forwarding set name "vlan-cos-matching" set service "ALL" set srcintf "vlan100" set dstintf "vlan200" set class-id 2 set cos-mask 111 set cos 011 set srcaddr "all" set dstaddr "all" next end 
```

Based on this shaping policy: 

```txt
- vlan_cos = 3, which corresponds to 011
cos-mask = 111
AND both get 011 
```

```txt
- cos-mask = 111
cos = 011
AND both get 0 
```

```txt
- (vlan_cos AND cos-mask) == (cos AND cos-mask), so traffic will pass. The shaping policy will match vlan_cos3. 
```

4. Configure the firewall policy on FortiGate B: 

```tcl
config firewall policy  
edit 3  
set srcintf "vlan100"  
set dstintf "vlan200"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
next  
end 
```

5. On FortiGate B, check the session list to verify that the class ID (2) matches the shaping policy ID (1): 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=672 expire=59 timeout=0 flags=00000000  
socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=2 shaping_policy_id=1 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=log may_dirty f00  
statistic(bytes/packets/allow_err): org=56532/673/1 reply=56532/673/1 tuples=2  
tx speed(Bps/kbps): 82/0 rx speed(Bps/kbps): 82/0  
origin->sink: org pre->post, reply pre->post dev=59->61/61->59 gwy=20.20.200.3/20.20.20.1  
hook=pre dir=org act=noop 10.1.100.11:28735->192.168.4.33:8(0.0.0.0:0)  
hook=post dir-reply act=noop 192.168.4.33:28735->10.1.100.11:0(0.0.0.0:0)  
src_mac=90:6c:ac:fb:bb:97 dst_mac=04:d5:90:36:73:3f  
misc=0 policy_id=3 pol_uuididx=1245 auth_info=0 chk_client_info=0 vd=1  
serial=0000160b tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x040000  
no_ofld_reason: non-npu-intf 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/f103699b14f3a31bd99416c13453d369a0c1743ec701526cce6a28845be41848.jpg)


If a particular session matches both the firewall policy and firewall shapingpolicy, then anything configured in the firewall shaping-policy overrides whatever was configured in the firewall policy. 

# Traffic shaping profiles

As mentioned in Traffic shaping on page 1932, the three main methods of configuring traffic shaping are: 

l Traffic shaping profiles 

l Traffic shapers 

l Global traffic prioritization 

A traffic shaping profile allows traffic shaping to be configured with policing or queuing. Up to 30 classes can be defined, with prioritization and bandwidth limits configured for each class. When queuing is enabled, metrics can be configured for traffic queuing in each class. 

# Traffic shaping with policing

At the most basic level, policing involves traffic prioritization and bandwidth limits. Traffic prioritization helps categorize traffic into different priority levels: low, medium, high, critical, and top. When bandwidth is limited, traffic with higher priority levels will take precedence over lower priority traffic. Traffic with lower priority levels that exceeds available bandwidth will be dropped. These levels are only applicable in the context of traffic shaping profiles and should not be confused with global traffic prioritization levels. 

Bandwidth limits define the guaranteed and maximum bandwidth allotted to each traffic class. These limits are configured as a percentage of the outbandwidth, which is the outbound bandwidth configured on an interface. 

Guaranteed bandwidth limits guarantee the minimum bandwidth that is allotted to a given class of traffic. The sum of all guaranteed bandwidth of all classes within a traffic shaping profile cannot exceed $100 \%$ . However, the sum of all guaranteed bandwidth does not need to add up to $100 \%$ . The guaranteed bandwidth is always respected, even if one class has lower priority than another. 

Maximum bandwidth limits define the maximum percentage of the outbandwidth that a traffic class can use up. This value often will be $100 \%$ , given that when there is no other traffic going through other classes, you would want to fully utilize the bandwidth of the outbound link. Traffic throughput exceeding the maximum bandwidth will be dropped. 

The following diagram illustrates ingress traffic and how the FortiGate assigns classes and bandwidth to each class. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/f02ef01bc94cb9300f98b0136d34c05426c4de0df7937c97158dad673a8429c3.jpg)


When comparing traffic shaping profiles and traffic shapers, it is important to remember that guaranteed and maximum bandwidth in a traffic shaping profile is a percentage of the outbandwidth, while guaranteed and maximum bandwidth in a traffic shaper is a rate (Kbps, Mbps, and so on). As long as the outbandwidth is true to its measurement, the bandwidth usage should not exceed the available bandwidth of a link when using a traffic shaping profile. 

Congestion occurs when actual traffic surpasses the outbandwidth limit. At this point, traffic prioritization helps determine which traffic will be prioritized over others. First, the guaranteed bandwidth limit is allocated for each class. The left over bandwidth is allocated to traffic classes based on priority. The traffic classes with the highest priority can use as much of the remaining bandwidth as needed. Then, the remaining bandwidth can be allocated to classes at the next priority level, and so forth. 

To see examples of applied traffic prioritization and bandwidth limits, see the debugs in Verifying that the traffic is being shaped on page 1949. 

# Traffic shaping with queuing

When traffic congestion occurs and if there is no queuing, then the excess packets are dropped. With queuing, when traffic exceeds the configured bandwidth limits, the traffic is delayed for transport until bandwidth frees up. Traffic may still be dropped if the queues are full. 

In queuing, before a packet egresses an interface, it is first enqueued using an algorithm, such as random early detection (RED) or first in, first out (FIFO). The kernel then dequeues the packet based on the HTB algorithm before sending it out. Queuing can be configured per shaping profile, and it can be customized per class. 

The following diagram shows how traffic policing differs from traffic queuing by comparing the bandwidth limit, projected bandwidth utilization, and actual bandwidth utilization. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/00feb5c8b9256e62bdf2650360fc1e5966aa94e7f87a9d1a1c8854831445586c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/bc15b5de3f58b284eded3bc228a272e944e05c10e2197785f925f150f857d3a4.jpg)


For more information about traffic shaping with queuing, see Traffic shaping with queuing using a traffic shaping profile on page 1951. 

# Configuring traffic shaping profiles

The main steps to configure traffic shaping are: 

1. Configure the traffic shaping policy, and assign matched traffic to a class (see Traffic shaping policies on page 1935). 

2. Configure the traffic shaping profile and apply traffic bandwidth, prioritization and/or queuing per class. 

3. Configure the interface outbandwidth and apply an egress shaping profile to the interface. 

# Configuring the traffic shaping profile

A traffic shaping profile consists of the class ID and the settings per class ID. It also defines the type of traffic shaping to apply (policing or queuing) and the default class ID for traffic that does not match any traffic shaping policies. 

A class can be configured in the GUI as part of a traffic shaping profile or policy. In the CLI, a traffic class must be defined before it can be assigned within a traffic shaping profile. Class IDs range from 2 - 31, and they can be reused between different traffic shaping profiles. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/1f9d24b3d96ea12f37ed74155884a96ea280861a8c9cce58d55a6a772c9fd2e2.jpg)


l When NPU offloading is enabled on the NP6, SoC3, or SoC4 platforms, the class ID limit for egress traffic is 2 - 15. 

l When NPU offloading is enabled on the NP7 platform, the class ID limit for egress traffic is 2 - 11. 

l When NPU offloading is disabled, the class ID limit for egress traffic is 2 - 31. 

Setting the egress traffic class ID outside of these limits can result in unexpected behavior. 

When configuring a traffic shaping profile, the settings can be defined per class. 

The following options can be configured for traffic shaping classes: 

<table><tr><td>GUI option</td><td>CLI option</td><td>Description</td></tr><tr><td>Default</td><td>set default-class-id &lt;class-id&gt;</td><td>Set the default class ID. Each profile must have one default class ID. The default class ID can be changed at any time.</td></tr><tr><td>Traffic shaping class ID</td><td>set class-id &lt;integer&gt;</td><td>Set the class ID (2 - 31).</td></tr><tr><td>Guaranteed bandwidth</td><td>set guaranteed-bandwidth-percentage &lt;integer&gt;</td><td>Set the percentage of the outbandwidth that will be guaranteed for the class ID.</td></tr><tr><td>Maximum bandwidth</td><td>set maximum-bandwidth-percentage &lt;integer&gt;</td><td>Set the percentage of the outbandwidth that will be the maximum bandwidth for the class ID.</td></tr><tr><td>Priority</td><td>set priority {top | critical | high | medium | low}</td><td>Select the priority level for the class ID.</td></tr></table>

# To configure a traffic shaping profile in the GUI:

1. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaping Profile tab, and click Create New. 

2. Enter the profile name, and optionally enter a comment. 

3. In the Traffic Shaping Classes section, click Create New. 

4. Configure the traffic shaping class ID settings (Traffic shaping class ID, Guaranteed bandwidth, Maximum bandwidth, and Priority). 

5. Click OK. 

6. Create more shaping classes as needed (the total guaranteed bandwidth of all classes cannot exceed $100 \%$ ). 

7. Click OK. 

# To configure a traffic shaping profile in the CLI:

1. Configure the shaping class: 

```txt
config firewalltraffic-classedit <integer>setclass-name <string> 
```

```txt
next end 
```

2. Configure the shaping profile: 

```typescript
config firewallshaping-profile edit<name> set type{policing|queuing} set default-class-id<class-id> config shaping-entries edit <id> set class-id <integer> setpriority{top|critical|high|medium|low} set guaranteed-bandwidth-percentage <integer> set maximum-bandwidth-percentage <integer> next end next end 
```

# Configuring the interface outbandwidth

There are two settings that must be configured on an interface that has traffic shaping applied to egressing traffic: a traffic shaping profile must be assigned, and the outbound bandwidth must be configured. 

Since traffic shaping is often configured on the WAN interface for egressing traffic, the outbound bandwidth is effectively the upstream bandwidth allowed by your ISP. On the FortiGate, it is possible to perform a speed test on interfaces are assigned a WAN role assigned (see GUI speed test on page 1159). The speed test performs measurements against public cloud servers, and provides an accurate measurement of the upstream bandwidth. After the test is complete, the results can be used to populate the Outbound bandwidth field. 

# To configure traffic shaping on an interface:

1. Go to Network $>$ Interfaces and double-click an interface to edit it. 

2. For interfaces assigned a WAN role, in the right-side of the screen, click Execute speed test. 

3. When the test completes, click OK in the Confirm pane to apply the results to the estimated bandwidth. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2c509f69c06feb4dcbc8efc2ba3ebcf96e2a4b998118d0477c4274925d5f38f9.jpg)


The speed test results are populated in the Estimated bandwidth fields for kbps Upstream and kbps Downstream. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/7c88f3c7bfec70dd86f43620faac23b0bf23b2f0f9ee386ccbba81866c218fb0.jpg)


4. In the Traffic Shaping section, enable Outbound shaping profile and select a profile. 

5. Enable Outbound bandwidth and copy the kbps Upstream value from the speed test, or enter a custom value. 

6. Click OK. 

# Verifying that the traffic is being shaped

In this example, three traffic classes are defined in the traffic shaping profile assigned to port1. The outbandwidth configured on port1 is 1000 Kbps. Each class has an allocated-bandwidth, guaranteedbandwidth, max-bandwidth, and current-bandwidth value. 

l The guaranteed-bandwidth and max-bandwidth are rates that are converted from the percentage of outbandwidth configured for each class. For example, class-id 2 has $10 \%$ guaranteed-bandwidth, equivalent to 100 Kbps, and $100 \%$ max-bandwidth equivalent to 1000 Kbps. 

l The allocated-bandwidth displays the real-time bandwidth allocation for the traffic class based on all available factors. This value changes as traffic demand changes. 

l The current-bandwidth displays the real-time bandwidth usage detected for the traffic class. 

# To verify that traffic is being shaped by the traffic shaping profile:

1. Enable debug flow to view the live traffic as it matches a traffic shaping policy: 

```txt
# diagnose debug flow show function-name enable
# diagnose debug flow show iprobe enable
# diagnose debug flow filter <filters>
# diagnose debug flow trace start <repeat_number>
# diagnose debug enable 
```

The iprope_shaping_check function outputs the shaping policy matched for any given traffic: 

```txt
...
id=20085 trace_id=21 func=iprope_shaping_check line=934 msg="in-[port3], out-[port1], skb_flags-02000000, vid-0"
id=20085 trace_id=21 func=__iprope_check line=2277 msg="gnum-100015, check-FFFFFFfa002a8fe" 
```

```txt
id=20085 trace_id=21 func\_iprope_check_one_policy line=2029 msg="checked gnum-100015 policy-3, ret-matched, act-accept"  
id=20085 trace_id=21 func\_iprope_check_one_policy line=2247 msg="policy-3 is matched, act-accept"  
id=20085 trace_id=21 func\_iprope_check line=2294 msg="gnum-100015 check result: ret-matched, act-accept, flag-00000000, flag2-00000000" 
```

2. Display the session list: 

```txt
diagnose sys session filter <filters> # diagnose sys session list 
```

Sessions that match a shaping policy will display class_id and shaping_policy_id fields: 

...   
session info: proto $= 6$ proto_state $= 05$ duration $= 32$ expire $= 0$ timeout $= 3600$ flags $= 00000000$ socktype $\equiv 0$ sockport $= 0$ av_idx $= 0$ use $= 4$ origin-shaper $=$ reply-shaper $=$ per_ip_shaper $=$ class_id $= 4$ shaping_policy_id $= 3$ ha_id $= 0$ policy_dir $= 0$ tunnel=/vlan_cos $= 0 / 255$ 

3. Display the interface statistics: 

```ini
# diagnose netlink interface list port1  
if=port1 family=00 type=1 index=3 mtu=1500 link=0 master=0  
ref=95 state=start present fw_flags=2001b800 flags=up broadcast run allmulti multicast  
Qdisc=pfifo_fast hw_addr=52:54:00:7e:af:a6 broadcast_addr=ff:ff:ff:ff:ff  
inbandwidth=10000(kbps) total_bytes=2098887K drop_bytes=7854K  
egress traffic control:  
bandwidth=1000(kbps) lock_hit=241 default_class=3 n.active_class=3  
class-id=2 allocated-bandwidth=140(kbps) guaranteed-bandwidth=100(kbps)  
max-bandwidth=1000(kbps) current-bandwidth=147(kbps)  
priority=low forwarded_bytes=8161K dropped_packets=2032 dropped_bytes=3074K  
class-id=3 allocated-bandwidth=30(kbps) guaranteed-bandwidth=300(kbps)  
max-bandwidth=1000(kbps) current-bandwidth=10(kbps)  
priority=medium forwarded_bytes=501K dropped_packets=1 dropped_bytes=1195  
class-id=4 allocated-bandwidth=830(kbps) guaranteed-bandwidth=500(kbps)  
max-bandwidth=1000(kbps) current-bandwidth=810(kbps)  
priority=high forwarded_bytes=1393K dropped_packets=379 dropped_bytes=572K  
stat: rxp=8349728 txp=11101735 rxb=2216101183 txb=1394077978 rxe=0 txe=0 rxd=0 txd=0 mc=0  
collision=0 @ time=1654202868  
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0  
te: txa=0 txc=0 txfi=0 txh=0 tsw=0  
misc rxc=0 txc=0  
input_type=0 state=3 arp_entry=0 refcnt=95 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ce4ec3cf6378e65d02f8a1ecbc1adc14ef16d19d33dfe6131809694f82e4fb9b.jpg)


If the debug output does not display egress traffic control by class and displays them by priority, it is likely that global traffic prioritization is configured. The global traffic prioritization settings must be disabled to view the preceding debug output (see Global traffic prioritization on page 1972). 

# Traffic shaping with queuing using a traffic shaping profile

You can use the weighted random early detection (WRED) queuing function within traffic shaping. 

This topic includes two parts: 

l Traffic shaping with queuing on page 1951 

l Burst control in queuing mode on page 1952 

You cannot configure or view WRED in the GUI; you must use the CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/944dd8d58930d1c1014041f43195b6c35687cc8e68ed296793a352416ba49099.jpg)


WRED is not supported when traffic is offloaded to an NPU. 

# Traffic shaping with queuing

Traffic shaping has a queuing option. Use this option to fine-tune the queue by setting the profile queue size or performing random early drop (RED) according to queue usage. 

This example shows setting the profile queue size limit to 5 so that the queue can contain a maximum of five packets and more packets are dropped. 

# To set the profile queue size limit:

```html
config firewallshaping-profile edit"profile" set typequeuing set default-class-id31 config shaping-entries edit 31 set class-id31 set guaranteed-bandwidth-percentage5 set maximum-bandwidth-percentage10 set limit5 <rangefrom5to10000;default:1000> next end next end 
```

This example shows performing RED according to queue usage by setting red-probability, min, and max. Setting red-probability to 10 means start to drop packets when queue usage reaches the min setting. When queue usage reaches the max setting, drop $10 \%$ of the packets. 

l Level 1: when queue is less than min packets, drop $0 \%$ of packets. 

l Level 2: when queue reaches min packets, start to drop packets. 

l Level 3: when queue usage is between min and max packets, drop $0 - 1 0 \%$ of packets by proportion. 

l Level 4: when queue (average queue size) is more than max packets, drop $100 \%$ of packets. 

# To set RED according to queue usage:

```html
config firewallshaping-profile edit"profile" set typequeuing set default-class-id31 config shaping-entries edit 31 set class-id 31 set guaranteed-bandwidth-percentage5 set maximum-bandwidth-percentage10 set red-probability10<range from0to20;default:0no drop> set min100<rangefrom3to3000> set max300<rangefrom3to3000> next end next end 
```

# To troubleshoot this function, use the following diagnose commands:

```txt
diagnose netlink intf-class list <intf>  
diagnose netlink intf-qdisc list <intf> 
```

# Burst control in queuing mode

In a hierarchical token bucket (HTB) algorithm, each traffic class has buckets to allow a burst of traffic. The maximum burst is determined by the bucket size burst (for guaranteed bandwidth) and cburst (for maximum bandwidth). The shaping profile has burst-in-msec and cburst-in-msec parameters for each shaping entry (class id) to control the bucket size. 

This example uses the outbandwidth of the interface as 1 Mbps and the maximum bandwidth of class is $50 \%$ . 

burst $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ burst-in-msec * guaranteed bandwidth $= 1 0 0 \mathrm { \ m s \times 1 \ M b p s \times 5 0 \% } = 5 0 0 0 0 \mathrm { \ b } = 6 2 5 0 \mathrm { \ B }$ 

cburst $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ cburst-in-msec * maximum bandwidth = 200 ms × 1 Mbps x 50% = 100000 b = 12500 B 

The following example sets burst-in-msec to 100 and cburst-in-msec to 200. 

# To set burst control in queuing mode:

```txt
config firewallshaping-profileedit"profile"settypequeuingsetdefault-class-id31 
```

```txt
config shaping-entries edit 31 set class-id 31 set guaranteed-bandwidth-percentage 5 set maximum-bandwidth-percentage 50 set burst-in-msec 100 <range from 0 to 2000> set cburst-in-msec 200 <range from 0 to 2000> next end next end 
```

# Example

# Enabling RED for FTP traffic from QA

This example shows how to enable RED for FTP traffic from QA. This example sets a maximum of $10 \%$ of the packets to be dropped when queue usage reaches the maximum value. 

# To configure the firewall address:

```ruby
config firewalladdress editQA-team set subnet10.1.100.0/24 next   
end 
```

# To set the shaping policy to classify traffic into different class IDs:

```tcl
config firewall shaping-policy  
edit 1  
set service HTTPS HTTP  
set dstintf port1  
set srcaddr QA-team  
set dstaddr all  
set class-id 10  
next  
edit 2  
set service FTP  
set dstintf port1  
set srcaddr QA-team  
set dstaddr all  
set class-id 20  
next  
end 
```


To set the shaping policy to define the speed of each class ID:


```txt
config firewallshaping-profileeditQA-team_profileset typequeuingset default-class-id30config shaping-entriesedit1setclass-id10setguaranteed-bandwidth-percentage50set maximum-bandwidth-percentage100nextedit2setclass-id20setguaranteed-bandwidth-percentage30set maximum-bandwidth-percentage60set red-probability10nextedit3setclass-id30setguaranteed-bandwidth-percentage20set maximum-bandwidth-percentage50nextendnextend 
```


To apply the shaping policy to the interface:


```txt
config sys interface
edit port1
    set outbandwidth 10000
    set egress-shaping-profile QA-team_profile
    next
end 
```


To use diagnose commands to troubleshoot:


```txt
# diagnose netlink intf-class list port1  
class htb 1:1 root rate 1250000Bps ceil 1250000Bps burst 1600B/8 mpu 0B overhead 0B cburst 1600B/8  
mpu 0B overhead 0B level 7 buffer [00004e20] cbuffer [00004e20]  
Sent 11709 bytes 69 pkt (dropped 0, overlimits 0 requeues 0)  
rate 226Bps 2pps backlog 0B 0p  
lended: 3 borrowed: 0 giants: 0  
tokens: 18500 ctokens: 18500  
class htb 1:10 parent 1:1 leaf 10: prio 1 quantum 62500 rate 625000Bps ceil 1250000Bps burst  
1600B/8 mpu 0B overhead 0B cburst 1600B/8 mpu 0B overhead 0B level 0 buffer [00009c40] cbuffer [00004e20]  
Sent 0 bytes 0 pkt (dropped 0, overlimits 0 requeues 0)  
rate 0Bps 0pps backlog 0B 0p  
lended: 0 borrowed: 0 giants: 0 
```

tokens: 40000 ctokens: 20000 

class htb 1:20 parent 1:1 leaf 20: prio 1 quantum 37500 rate 375000Bps ceil 750000Bps burst 1599B/8 mpu 0B overhead 0B cburst 1599B/8 mpu 0B overhead 0B level 0 buffer [0001046a] cbuffer [00008235] 

Sent 0 bytes 0 pkt (dropped 0, overlimits 0 requeues 0) 

rate 0Bps 0pps backlog 0B 0p 

lended: 0 borrowed: 0 giants: 0 

tokens: 66666 ctokens: 33333 

class htb 1:30 parent 1:1 leaf 30: prio 1 quantum 25000 rate 250000Bps ceil 625000Bps burst 

1600B/8 mpu 0B overhead 0B cburst 1600B/8 mpu 0B overhead 0B level 0 buffer [000186a0] cbuffer [00009c40] 

Sent 11709 bytes 69 pkt (dropped 0, overlimits 0 requeues 0) 

rate 226Bps 2pps backlog 0B 0p 

lended: 66 borrowed: 3 giants: 0 

tokens: 92500 ctokens: 37000 

class red 20:1 parent 20:0 

# diagnose netlink intf-qdisc list port1 

qdisc htb 1: root refcnt 5 r2q 10 default 30 direct_packets_stat 0 ver 3.17 

Sent 18874 bytes 109 pkt (dropped 0, overlimits 5 requeues 0) 

backlog 0B 0p 

qdisc pfifo 10: parent 1:10 refcnt 1 limit 1000p 

Sent 0 bytes 0 pkt (dropped 0, overlimits 0 requeues 0) 

backlog 0B 0p 

qdisc red 20: parent 1:20 refcnt 1 limit 4000000B min 300000B max 1000000B ewma 9 Plog 23 Scell_ 

log 20 flags 0 

Sent 0 bytes 0 pkt (dropped 0, overlimits 0 requeues 0) 

backlog 0B 0p 

marked 0 early 0 pdrop 0 other 0 

qdisc pfifo 30: parent 1:30 refcnt 1 limit 1000p 

Sent 18874 bytes 109 pkt (dropped 0, overlimits 0 requeues 0) 

backlog 0B 0p 

# Traffic shapers

The following topics provide more information about traffic shapers: 

l Shared traffic shaper on page 1955 

l Per-IP traffic shaper on page 1960 

l Changing traffic shaper bandwidth unit of measurement on page 1964 

l Multi-stage DSCP marking and class ID in traffic shapers on page 1965 

l Multi-stage VLAN CoS marking on page 1967 

l Adding traffic shapers to multicast policies on page 1971 

# Shared traffic shaper

Shared traffic shaper is used in a firewall shaping policy to indicate the priority and guaranteed and maximum bandwidth for a specified type of traffic use. 

The maximum bandwidth indicates the largest amount of traffic allowed when using the policy. You can set the maximum bandwidth to a value between 1 and 16776000 Kbps. The GUI displays an error if any value outside this range is used. If you want to allow unlimited bandwidth, use the CLI to enter a value of 0. 

The guaranteed bandwidth ensures that there is a consistent reserved bandwidth available. When setting the guaranteed bandwidth, ensure that the value is significantly less than the interface's bandwidth capacity. Otherwise, the interface will allow very little or no other traffic to pass through, potentially causing unwanted latency. 

In a shared traffic shaper, the administrator can prioritize certain traffic as high, medium, or low. FortiOS provides bandwidth to low priority connections only when high priority connections do not need the bandwidth. For example, you should assign a high traffic priority to a policy for connecting a secure web server that needs to support e-commerce traffic. You should assign less important services a low priority. 

When you configure a shared traffic shaper, you can apply bandwidth shaping per policy or for all policies. By default, a shared traffic shaper applies traffic shaping evenly to all policies that use the shared traffic shaper. 

When configuring a per-policy traffic shaper, FortiOS applies the traffic shaping rules defined for each security policy individually. For example, if a per-policy traffic shaper is configured with a maximum bandwidth of 1000 Kbps, any security policies that have that traffic shaper enabled get 1000 Kbps of bandwidth each. 

If a traffic shaper for all policies is configured with a maximum bandwidth of 1000 Kbps, all policies share the 1000 Kbps on a first-come, first-served basis. 

The configuration is as follows: 

```txt
config firewallshapertraffic-shaperedit"traffic_shaper_name"setper-policy enablenextend 
```

The shared traffic shaper selected in the traffic shaping policy affects traffic in the direction defined in the policy. For example, if the source port is LAN and the destination is WAN1, the traffic shaping affects the flow in this direction only, affecting the outbound traffic's upload speed. You can define the traffic shaper for the policy in the opposite direction (reverse shaper) to affect the inbound traffic's download speed. In this example, that would be from WAN1 to LAN. 

Only traffic through forward traffic shapers will be included in FortiView; reverse and per-IP shapers are not included. 

Traffic shapers can be added to a multicast policy when multicast routing is enabled. 

The following example shows how to apply different speeds to different types of service. The example configures two shared traffic shapers to use in two firewall shaping policies. One policy guarantees a speed of 10 Mbps for VoIP traffic. The other policy guarantees a speed of 1 Mbps for other traffic. In the example, FortiOS communicates with a PC using port10 and the Internet using port9. 

# To configure shared traffic shapers in the GUI:

1. Create a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Set the Name to Internet Access. 

c. Set the Incoming Interface to port10. 

d. Set the Outgoing Interface to port9. 

e. Set the Source and Destination to all. 

f. Set the Schedule to always. 

g. Set the Service to ALL. 

h. Click OK. 

# 2. Create the shared traffic shapers:

a. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaper tab, then click Create New. 

b. Set the Name to 10Mbps. This shaper is for VoIP traffic. 

c. Set the Traffic Priority to High. 

d. Enable Max Bandwidth and enter 20000. 

e. Enable Guaranteed Bandwidth and enter 10000. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/a8efaf41ee3fc259c38d786f18de17382466f9a5c70e1d2184969b26beb7a812.jpg)


f. Click OK. 

g. Repeat the above steps to create another traffic shaper named 1Mbps with the Traffic Priority set to Low, the Max Bandwidth set to 10000, and the Guaranteed Bandwidth set to 1000. 

# 3. Create a firewall shaping policy:

a. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaping Policy tab, and click Create New. 

b. Set the Name to VoIP_10Mbps_High. This policy is for VoIP traffic. 

c. Set the Source and Destination to all. 

d. Set the Service to all VoIP services. 

e. Set the Outgoing Interface to port9. 

f. Enable Shared shaper and select 10Mbps. 

g. Enable Reverse shaper and select 10Mbps. 

h. Click OK. 

i. Repeat the above steps to create another firewall shaping policy named Other_1Mbps_Low for other traffic, with the Source and Destination set to all, Service set to ALL, Outgoing Interface set to port9, and Shared shaper and Reverse shaper set to 1Mbps. 

# To configure shared traffic shapers in the CLI:

1. Create a firewall policy: 

```tcl
config firewall policy  
edit1  
set name"InternetAccess"  
set srcinf "port10"  
set dstinf "port9"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule"always"  
set service"ALL"  
set fsso disable  
set nat enable  
next  
end 
```

2. Create the shared traffic shapers: 

```txt
config firewall shapertraffic-shaper edit"10Mbps" setguaranteed-bandwidth10000 set maximum-bandwidth20000 next edit "1Mbps" setguaranteed-bandwidth1000 set maximum-bandwidth10000 setprioritylow next end 
```

3. Create a firewall shaping policy: 

```batch
config firewallshaping-policy   
edit1 set name"V0IP_10Mbps_High" set service"H323" "IRC" "MS-SQL" "MYSQL" "RTSP" "SCCP" "SIP" "SIP-MSNmessenger" set dstintf "port9" set traffic-shaper "10Mbps" set traffic-shaper-reverse "10Mbps" set srcaddr "all" set dstaddr "all"   
next   
edit2 set name "Other_1Mbps_Low" set service"All" set dstintf "port9" set traffic-shaper "1Mbps" set traffic-shaper-reverse "1Mbps" set srcaddr "all" set dstaddr "all" 
```

```txt
next end 
```

# To troubleshoot shared traffic shapers:

1. Check if specific traffic is attached to the correct traffic shaper. The example output shows the traffic attached to the 10Mbps and 1Mbps shapers: 

# diagnose firewall iprobe list 100015   
policy index $= 1$ uuid_idx $\coloneqq 0$ action $\equiv$ accept   
flag (0): shapers: origin $= 10$ Mbps(2/1280000/2560000) cos_fwd $= 0$ cos_rev $= 0$ group $= 00100015$ av $= 00000000$ au $= 00000000$ split $= 00000000$ host $= 4$ chk_client_info $= 0\times 0$ app_list $= 0$ ips_view $= 0$ misc $= 0$ dd_type $= 0$ dd_mode $= 0$ zone(1): 0 -> zone(1): 38   
source(1): 0.0.0.0-255.255.255.255, uuid_idx $= 0$ dest(1): 0.0.0.0-255.255.255.255, uuid_idx $= 0$ service(15): [6:0x0:0/(1,65535)->(1720,1720)] helper:auto [6:0x0:0/(1,65535)->(1503,1503)] helper:auto [17:0x0:0/(1,65535)->(1719,1719)] helper:auto [6:0x0:0/(1,65535)->(6660,6669)] helper:auto [6:0x0:0/(1,65535)->(1433,1433)] helper:auto [6:0x0:0/(1,65535)->(1434,1434)] helper:auto [6:0x0:0/(1,65535)->(3306,3306)] helper:auto [6:0x0:0/(1,65535)->(554,554)] helper:auto [6:0x0:0/(1,65535)->(7070,7070)] helper:auto [6:0xO:O/(1,65535)->(8554,8554)] helper:auto [17:OxO:O/(1,65535)->(554,554)] helper:auto [6:OxO:O/(1,65535)->(2OOO,2OOO)] helper:auto [6:OxO:O/(1,65535)->(5O6O,5O6O)] helper:auto [17:OxO:O/(1,65535)->(5O6O,5O6O)] helper:auto [6:OxO:O/(1,65535)->(1863,1863)] helper:auto   
policy index $= 2$ uuid_idx $= 0$ action $\equiv$ accept   
flag (o): shapers: orig $= 1$ Mbps(4/128Ooo/128Ooo) cos_fwd $= 0$ cos_rev $= 0$ group $= 0\dot{0} 1\dot{0} 0\dot{1} 5$ av $= 0\dot{0} 0\dot{0}\dot{0}\dot{0}\dot{0}\dot{u}$ au $= 0\dot{0} 0\dot{0}\dot{0}\dot{U}$ split $= 0\dot{O} 0\dot{O} 0\dot{O}\dot{U}$ host $= 4$ chk_client_info $= 0\times 0$ app_list $= 0$ ips_view $= 0$ misc $= 0$ dd_type $= 0$ dd_mode $= 0$ zone(1): O -> zone(1): 38   
source(1): O. O. O. O -255.255.255.255, uuid_idx $= 0$ dest(1): O. O. O. O -255.255.255.255, uuid_idx $= 0$ service(1): [O:OxO:O/(O,O)->(O,O)] helper:auto 

2. Check if the correct traffic shaper is applied to the session. The example output shows that the 1Mbps shaper is applied to the session: 

```txt
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=11 expire=3599 timeout=3600 flags=00000000  
sockflag=00000000 sockport=0 avidx=0 use=5  
origin-shaper=1Mbps prio=4 guarantee 128000Bps max 1280000Bps traffic 1050Bps drops 0B  
reply-shaper=  
per_ip_shaper=  
class_id=0 shaping_policy_id=2 ha_id=0 policy_dir=0 tunnel=/ helper=ftp vlan_cost=0/255  
state=may_dirty npu npd os mif route Preserve  
statistic(bytes/packets/allow_err): org=868/15/1 reply=752/10/1 tuples=2  
tx speed(Bps/kbps): 76/0 rx speed(Bps/kbps): 66/0  
orgin->sink: org pre->post, reply pre->post dev=39->38/38->39 gwy=172.16.200.55/0.0.0.0  
hook=post dir=org act=snat 10.1.100.11:58241->172.16.200.55:21(172.16.200.1:58241)  
hook=pre dir-reply act=dnat 172.16.200.55:21->172.16.200.1:58241(10.1.100.11:58241)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=4  
serial=0003255f tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id = 0000000  
dd_type=0 dd_mode=0  
npu_state=0x10000  
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000  
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0  
no_ofld_reason: offload-denied helper  
total session 1 
```

3. Check the statuses of shared traffic shapers: 

```shell
# diagnose firewall shaper traffic-shaper list   
name 10Mbps   
maximum-bandwidth 2500 KB/sec   
guaranteed-bandwidth 1250 KB/sec   
current-bandwidth 0 B/sec   
priority 2   
tos ff   
packets dropped 0   
bytes dropped 0   
name 1Mbps   
maximum-bandwidth 1250 KB/sec   
guaranteed-bandwidth 125 KB/sec   
current-bandwidth 0 B/sec   
priority 4   
tos ff   
packets dropped 0   
bytes dropped 0 
```

# Per-IP traffic shaper

With per-IP traffic shaping, you can limit each IP address's behavior to avoid a situation where one user uses all of the available bandwidth. In addition to controlling the maximum bandwidth used per IP address, you can also define the maximum number of concurrent sessions for an IP address. For example, if you 

apply a per-IP shaper of 1 Mbps to your entire network, FortiOS allocates each user/IP address 1 Mbps of bandwidth. Even if the network consists of a single user, FortiOS allocates them 1 Mbps. If there are ten users, each user gets 1 Mbps of bandwidth, totaling 10 Mbps of outgoing traffic. 

For shared shapers, all users share the set guaranteed and maximum bandwidths. For example, if you set a shared shaper for all PCs using an FTP service to 10 Mbps, all users uploading to the FTP server share the 10 Mbps. 

Shared shapers affect upload speed. If you want to limit the download speed from the FTP server in the example, you must configure the shared shaper as a reverse shaper. Per-IP shapers apply the speed limit on both upload and download operations. Only traffic through forward traffic shapers will be included in FortiView; reverse and per-IP shapers are not included. 

The following example shows how to apply a per-IP shaper to a traffic shaping policy. This shaper assigns each user a maximum bandwidth of 1 Mbps and allows each user to have a maximum of ten concurrent connections to the FTP server. In the example, FortiOS communicates with users using port10 and the FTP server using port9. 

# To configure a per-IP traffic shaper in the GUI:

1. Create a firewall policy: 

a. Go to Policy & Objects > IPv4 Policy and click Create New. 

b. Set the Name to FTP Access. 

c. Set the Incoming Interface to port10. 

d. Set the Outgoing Interface to port9. 

e. Set the Source to all. 

f. Set the Destination to FTP_Server. 

g. Set the Schedule to always. 

h. Set the Service to ALL. 

i. Click OK. 

2. Create the per-IP traffic shaper: 

a. Go to Policy & Objects $>$ Traffic Shaping and select the Traffic Shaper tab. 

b. Select Per-IP in the type drop-down, then click Create new. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/046024315c156cee639dde82dde2fa513c45164a918791df8720c3f8b8f3cafe.jpg)


c. Enter the Name (FTP_Max_1M). This shaper is for VoIP traffic. 

d. Enable Max Bandwidth and enter 1000. 

e. Enable Max Concurrent Connections and enter 10. This means that each user can have up to ten concurrent connections to the FTP server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/9e5f506e8c1de00b807945785649c363faa0465b2d4a4f12e42f836235063450.jpg)


f. Click OK. 

3. Create a firewall shaping policy: 

a. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaping Policy tab, and click Create New. 

b. Enter the Name (FTP speed 1M). 

c. Set the Source to the addresses and users that require access to the FTP server. 

d. Set the Destination to FTP_Server. 

e. Set the Service to ALL. 

f. Set the Outgoing Interface to port9. 

g. Enable Per-IP shaper and select FTP_Max_1M. 

h. Click OK. 

# To configure a per-IP traffic shaper in the CLI:

1. Create a firewall policy: 

```txt
config firewall policy  
edit 1  
set name"FTPAccess"  
set srcinf "port10"  
set dstinf "port9"  
set srcaddr "all"  
set dstaddr"FTP_PServer"  
set action accept  
set schedule"always"  
set service"ALL"  
set fsso disable  
set nat enable  
next  
end 
```

2. Create the per-IP traffic shaper: 

```txt
config firewall1shaperper-ip-shaperedit"FTP_Max_1M" 
```

```txt
set max-bandwidth 1000 set max-concurrent-session 10 next end 
```

3. Create a firewall shaping policy: 

```txt
config firewallshaping-policy edit1 setname"FTP speed 1M" set service "ALL" set dstintf"port9" set per-ip-shaper"FTP_Max_1M" set srcaddr"PC1"WinPC"PC2" set dstaddr"FTP Servers next end 
```

# To troubleshoot per-IP traffic shapers:

1. Check if specific traffic is attached to the correct traffic shaper. The example output shows the traffic attached to the FTP_Max_1M shaper: 

```ini
# diagnose firewall iprobe list 100015
policy index=3 uuid_idx=0 action=accept
flag (0):
shapers: per-ip=FTP_Max_1M
cos_fwd=0 cos_rev=0
group=00100015 av=00000000 au=00000000 split=00000000
host=2 chk_client_info=0x0 app_list=0 ips_view=0
misc=0 dd_type=0 dd_mode=0
zone(1): 0 -&gt; zone(1): 38
source(3): 10.1.100.11-10.1.100.11, uuid_idx=30, 10.1.100.143-10.1.100.143, uuid_idx=32,
10.1.100.22-10.1.100.22, uuid_idx=31,
dest(1): 172.16.200.55-172.16.200.55, uuid_idx=89,
service(1):
[0:0x0:0/(0,65535)-&gt; (0,65535)] helper:auto 
```

2. Check if the correct traffic shaper is applied to the session. The example output shows that the FTP_ Max_1M shaper is applied to the session: 

```ini
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=36 expire=3567 timeout=3600 flags=00000000  
sockflag=00000000 sockport=0 av_idx=0 use=4  
origin-shaper=  
reply-shaper=  
per_ip_shaper=FTP_Max_1M  
class_id=0 shaping_policy_id=3 ha_id=0 policy_dir=0 tunnel=/ helper=ftp vlan_cos=0/255  
state=may_dirty per_ip npu npd mif route Preserve  
statistic(bytes/packets/allow_err): org=506/9/1 reply=416/6/1 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin-&gt;sink: org pre-&gt;post, reply pre-&gt;post dev=39-&gt;38/38-&gt;39 
```

gwy=172.16.200.55/0.0.0.0   
hook $=$ post dir $\equiv$ org act $\equiv$ snat 10.1.100.11:58275-&gt;172.16.200.55:21(172.16.200.1:58275)   
hook $=$ pre dir $\equiv$ reply act $\equiv$ dnat 172.16.200.55:21-&gt;172.16.200.1:58275(10.1.100.11:58275)   
pos/(before,after) $0 / (0,0)$ , $0 / (0,0)$ misc $= 0$ policy_id $= 1$ auth_info $= 0$ chk_client_info $= 0$ vd $= 2$ serial $= 0000211a$ tos $= \mathrm{ff} / \mathrm{ff}$ app_list $= 0$ app $= 0$ url_cat $= 0$ sdwan_mbr_seq $= 0$ sdwan_service_id $= 0$ rpdb_link_id $= 0$ 0000000   
dd_type $= 0$ dd_mode $= 0$ npu_state $= 0x100000$ npu info: flag $= 0\times 00 / 0\times 00$ , offload $= 0 / 0$ , ips_offload $= 0 / 0$ , epid $= 0 / 0$ , ipid $= 0 / 0$ , vlan $= 0x0000 / 0x0000$ vlifid $= 0 / 0$ , vtag_in $= 0\times 0000 / 0\times 0000$ in_npu $= 0 / 0$ , out_npu $= 0 / 0$ , fwd_en $= 0 / 0$ , qid $= 0 / 0$ no_ofld_reason: offload-denied helper 

3. Check the statuses of per-IP traffic shapers. The output should resemble the following: 

```txt
# diagnose firewall shaper per-ip-shaper list
name FTP_Max_1M
maximum-bandwidth 125 KB/sec
maximum-concurrent-session 10
tos ff/ff
packets dropped 0
bytes dropped 0
addr=10.1.100.11 status: bps=0 ses=3 
```

# Changing traffic shaper bandwidth unit of measurement

Bandwidth speeds are measured in kilobits per second (Kbps), and bytes that are sent and received are measured in megabytes (MB). In some cases, this can cause confusion depending on whether your ISP uses kilobits per second (Kbps), kilobytes per second (KBps), megabits per second (Mbps), or gigabits per second (Gbps). 

You can change the unit of measurement for traffic shapers in the CLI. 

To change the bandwidth unit of measurement for a shared traffic shaper: 

```txt
config firewalll shaper traffic-shaper edit<traffic_shaper_name> setbandwidth-unit{kbps|mbps|gbps} next   
end 
```

To change the bandwidth unit of measurement for a per-IP traffic shaper: 

```ruby
config firewall1shaperper-ip-shaper edit<traffic_shaper_name> setbandwidth-unit{kbps|mbps|gbps} next   
end 
```

# Multi-stage DSCP marking and class ID in traffic shapers

Traffic shapers have a multi-stage method so that packets are marked with a different differentiated services code point (DSCP) and class id at different traffic speeds. Marking packets with a different DSCP code is for the next hop to classify the packets. The FortiGate benefits by marking packets with a different class id. Combined with the egress interface shaping profile, the FortiGate can handle the traffic differently according to its class id. 

<table><tr><td>Rule</td><td>DSCP code</td><td>Class ID</td></tr><tr><td>speed &lt; guarantee bandwidth</td><td>diffservcode</td><td>class id in shaping policy</td></tr><tr><td>guarantee bandwidth &lt; speed &lt; exceed bandwidth</td><td>exceed-dscp</td><td>exceed-class-id</td></tr><tr><td>exceed bandwidth &lt; speed</td><td>maximum-dscp</td><td>exceed-class-id</td></tr></table>

This example sets the following parameters: 

l When the current bandwidth is less than 50 Kbps, mark packets with diffservcode 100000 and set class id to 10. 

l When the current bandwidth is between 50 Kbps and 100 Kbps, mark packets with exceed-dscp 111000 and set exceed-class-id to 20. 

l When the current bandwidth is more than 100 Kbps, mark packets with maximum-dscp 111111 and set exceed-class-id to 20. 

# To set multi-stage DSCP marking and class ID in a traffic shaper:

```txt
config firewall shapertraffic-shaper edit"50k-100k-150k" setguaranteed-bandwidth50 set maximum-bandwidth 150 set diffserv enable set dscp-marking-method multi-stage setexceed-bandwidth100 setexceed-dscp111000 setexceed-class-id20 set maximum-dscp111111 setdiffservcode100000 next   
end 
```

```txt
config firewall shaping-policy edit 1 set service "ALL" set dstintf PORT2 set srcaddr "all" set dstaddr "all" set class-id 10 next end 
```

Traffic shapers also have an overhead option that defines the per-packet size overhead used in rate computation. 


To set the traffic shaper overhead option:


```txt
config firewall shaper traffic-shaper edit "testing" set guaranteed-bandwidth 50 set maximum-bandwidth 150 set overhead 14 <range from 0 to 100> next end 
```

# Example

This example shows how to mark QA traffic with a different DSCP according to real-time traffic speed. 


To configure the firewall address:


```ruby
config firewalladdress editQA-team set subnet10.1.100.0/24 next   
end 
```


To configure the firewall shaper traffic shaper:


```txt
config firewallshapertraffic-shaper edit"500k-1000k-1500k" setguaranteed-bandwidth500 set maximum-bandwidth 1500 set diffserv enable set dscp-marking-method multi-stage setexceed-bandwidth1000 setexceed-dscp111000 setmaximum-dscp111111 setdiffservcode100000 next   
end 
```

config firewallshaping-policy editQA-team set service"ALL" set dstintf port1 set traffic-shaper $^ { \text{不} } 5 0 0 k$ -1000k-1500k" set traffic-shaper-reverse $^ { \text{不} } 5 0 0 k$ -1000k-1500k" set srcaddr"QA-team" set dstaddr"all" next   
end 

# Multi-stage VLAN CoS marking

A FortiGate can configure the traffic shaper to dynamically change the CoS value of outgoing VLAN packets based on the shaper profile. This allows the FortiGate to mark traffic with different CoS values at different stages of the shaping process. 

```txt
config firewalllshapertraffic-shaper edit<name> setbandwidth-unit{kbps|mbps|gbps} setguaranteed-bandwidth<integer> setmaximum-bandwidth<integer> setcos-marking{enable| disable} setcos-marking-method{static|multi-stage} setcos<3-bit_binary> setexceed-cos<3-bit_binary> setmaximum-cos<3-bit_binary> setexceed-bandwidth<integer> next end 
```

```txt
cos-marking {enable | disable} Enable/disable VLAN CoS marking (default = disable).  
cos-marking-method {static | multi-stage} Set the VLAN CoS marking method.  
    · static: use static VLAN CoS marking (default)  
    · multi-stage: multi-stage VLAN CoS marking  
cos <3-bit_binary> Set the VLAN CoS mark, 3-bit binary (000 - 111).  
exceed-cos <3-bit_binary> Set the VLAN CoS mark for traffic in guaranteed-bandwidth and exceed-bandwidth, 3-bit binary (000 - 111).  
maximum-cos <3-bit_binary> Set the VLAN CoS mark for traffic in exceed-bandwidth and maximum-bandwidth, 3-bit binary (000 - 111).  
exceed-bandwidth <integer> Set the exceed bandwidth used for DSCP or VLAN CoS multi-stage marking. The integer value range depends on the bandwidth-unit setting. This setting is only available for CoS multi-stage marking. 
```

# Example

In this example, mutli-stage VLAN CoS marking is configured using traffic shapers on FortiGate A and FortiGate B. FortiGate A applies multi-stage CoS marking with the following traffic shaper settings: 

l Traffic below the guaranteed bandwidth will apply CoS 6. 

l Traffic greater than the guaranteed bandwidth will apply CoS 6 and 5. 

l Traffic greater than the exceed bandwidth will apply CoS 6, 5, and 4. 

A traffic shaper and shaping policy are configured on FortiGate B. When traffic comes from FortiGate A with CoS 6, the traffic shaping policy will be applied because the CoS matches. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/b434bb4b35e7f6a4c0e5210311a0f863fd4c7676d276610dc0aad424b8082614.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2d2ede8d7fff2d6acdcc9fefae5d48a730a86b91a0958bcc181b51cc62aa306f.jpg)


Multi-stage VLAN CoS marking is not supported on NP models. Traffic is not offloaded when it is enabled. 

# To configure mutli-stage VLAN CoS marking on FortiGate A:

# 1. Configure the firewall policy:

```txt
config firewall policy edit 7 set srcintf"port1" set dstintf"vlan100" set action accept set srcaddr "all" set dstaddr "all" set srcaddr6 "all" set dstaddr6 "all" set schedule "always" set service "ALL" set logtraffic all set traffic-shaper "multi-stage-cos-fgta" set traffic-shaper-reverse "multi-stage-cos-fgta" next end 
```

# 2. Configure the traffic shaper:

```txt
config firewall shapertraffic-shaper edit"multi-stage-cos-fgta" setguaranteed-bandwidth1000 set maximum-bandwidth4000 setper-policy enable setexceed-bandwidth2000 setcos-marking enable setcos-marking-method multi-stage setcos110 setexceed-cos101 setmaximum-cos100 next   
end 
```

# 3. Check the session list to verify that CoS 6 is marked:

```txt
# diagnose sys session list  
session info: proto=17 proto_state=00 duration=6 expire=180 timeout=0 flags=00000000  
socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=multi-stage-cos-fgta prio=2 guarantee 125000Bps max 500000Bps traffic 504900Bps 
```

```txt
drops 163905268B
reply-shaper=multi-stage-cos-fgta prio=2 guarantee 125000Bps max 500000Bps traffic 504900Bps
drops 0B
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=6/6
state=log may_dirty npu npd os rs f00
statistic(bytes/packets/allow_err): org=3804176/292/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 583462/4667 rx speed(Bps/kbps): 0/0
origin->sink: org pre->post, reply pre->post dev=19->47/47->19 gwy=20.20.20.2/0.0.0.0
hook=pre dir=org act=noop 10.1.100.11:37586->192.168.4.33:5001(0.0.0.0:0)
hook=post dir=reply act=noop 192.168.4.33:5001->10.1.100.11:37586(0.0.0.0:0)
src_mac=00:0c:29:57:2a:01 dst_mac=70:4c:a5:7d:d4:95
misc=0 policy_id=7 pol_uuididx=1129 auth_info=0 chk_client_info=0 vd=2
serial=0006613c tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=0000000 ngfwid=n/a
npu_state=0x400000
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason: offload-denied 
```

# To configure mutli-stage VLAN CoS marking on FortiGate B:

1. Configure the firewall policy: 

```tcl
config firewall policy  
edit 4  
set srcintf "vlan100"  
set dstintf "vlan200"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
next  
end 
```

2. Configure the traffic shaper: 

```txt
config firewall shapertraffic-shaper edit"multi-stage-cos-fgtb" setguaranteed-bandwidth250 set maximum-bandwidth1000 setper-policy enable setcos-marking enable setcos-marking-method multi-stage setcos100 setexceed-cos101 setmaximum-cos110 setexceed-bandwidth500 
```

```txt
next end 
```

Based on this traffic shaper, the following CoS marking rules will be applied: 

l If all traffic is less than the guaranteed bandwidth, then the traffic will be marked with CoS 4. 

l If all traffic is greater than the guaranteed bandwidth but less than the exceed bandwidth, then $50 \%$ of the traffic will be marked as CoS 4 and $50 \%$ as CoS 5. 

l If traffic is greater than the guaranteed bandwidth but less than the maximum bandwidth, then $50 \%$ of the traffic will be marked as CoS 6; CoS 4 and 5 will have another $50 \%$ . 

l If traffic is greater than the maximum bandwidth, then $50 \%$ of the traffic will be marked as CoS 6, $25 \%$ will be marked as CoS 4, and $25 \%$ will be marked as CoS 5. Packet drops will be visible in the debug output. 

3. Configure the traffic shaping policy: 

```txt
config firewall shaping-policy edit 1 set service "ALL" set srcintf "vlan100" set dstintf "vlan200" set traffic-shaper "multi-stage-cos-fgtb" set traffic-shaper-reverse "multi-stage-cos-fgtb" set class-id 2 set cos-mask 111 set cos 110 set srcaddr "all" set dstaddr "all" next end 
```

4. Check the session list to verify that the shaping ID (1) applied and CoS 4 is marked: 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=1 expire=59 timeout=0 flags=00000000 socktype=0  
socketport=0 av_idx=0 use=3  
origin-shaper=multi-stage-cos-fgtb prio=2 guarantee 31250Bps max 125000Bps traffic 236Bps  
drops OB  
reply-shaper=multi-stage-cos-fgtb prio=2 guarantee 31250Bps max 125000Bps traffic 236Bps drops OB  
per_ip_shaper=  
class_id=2 shaping_policy_id=1 ha_id=0 policy_dir=0 tunnel=/vlan_cos=4/4  
state=log may_dirty os rs f00  
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2  
tx speed(Bps/kbps): 120/0 rx speed(Bps/kbps): 120/0  
org->sink: org pre->post, reply pre->post dev=59->61/61->59 gwy=20.20.200.3/20.20.20.1  
hook=pre dir=org act=noop 10.1.100.11:29899->192.168.4.33:8(0.0.0.0:0)  
hook=post dir-reply act=noop 192.168.4.33:29899->10.1.100.11:0(0.0.0.0:0)  
src_mac=90:6c:ac:fb:bb:97 dst MacDonald=04:d5:90:36:73:3f  
misc=0 policy_id=3 pol_uuid_idx=1377 auth_info=0 chk_client_info=0 vd=4  
serial=00024329 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x040000 
```

```txt
no_ofld_reason: non-npu-intf  
total session 1 
```

# Adding traffic shapers to multicast policies

When multicast routing is enabled, a traffic shaper can be added to a multicast policy. 

Only a shared traffic shaper with the per-policy option disabled can be used. This is the default state of the per-policy option. The auto-asic-offload option must also be disabled on the multicast policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ffd51513f96d79b05e91fdbacad31992f50ba07d85a1b82b4fdcb5fa9fd1e49a.jpg)


This feature is currently not supported on IPv6 multicast policies or on transparent mode VDOMs. 

# Example

In this example, a traffic shaper is applied to the multicast policy. A multicast flow sender sends the multicast data stream. The shaper attached to the multicast session is checked, and the shaping of the data stream is confirmed in the multicast session. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/434296aebe487b111a680726ffbd89bf16aa72c5f8b3b6fd37f586b507406960.jpg)


# To apply traffic shaping to a multicast policy:

1. Enable multicast routing on the VDOM: 

```txt
config router multicast  
set multicast-routing enable  
config pim-sm-global  
    config rp-address  
    edit 1  
    set ip-address 10.1.100.10  
    next  
end  
end  
config interface  
edit "wan2"  
    set pim-mode sparse-mode  
    next  
edit "wan1"  
    set pim-mode sparse-mode  
    next  
end 
```

2. Create a traffic shaper: 

```txt
config firewallshapertraffic-shaper edit"shaper128kbps-high" setguaranteed-bandwidth128 set maximum-bandwidth 128 setper-policy disable set diffserv enable set diffservcode010101 next   
end 
```

3. Apply the traffic shaper to the multicast policy and disable NPU offloading: 

```txt
config firewallmulticast-policy edit1 setname"testMULTicast-policy" set logtraffic enable set srcintf"wan2" set dstintf"wan1" set srcaddr"all" set dstaddr"all" set snat enable set auto-asic-offload disable set traffic-shaper"shaper128kbps-high" next end 
```

4. Check the shaper and DSCP in the multicast session: 

```txt
# diagnose sys mcast-session list
session info: id=26 vf=0 proto=17 10.1.100.41.35537->230.0.0.1.7878
used=2 path=1 duration=118 expire=179 index=18 pkts=119 bytes=64260
state=00000000:
session-npu-info: ipid/vlifid=0/0 vlanid/vtag_in=0/0 in_npuid=0 tae_index=0 qid=0 fwd_
map=0x0000000
path: log snat npu-deny nsaddr=172.16.200.10 policy=1, outdev=17, tos=0x15
origin-shaper=shaper128kbps-high prio=2 tos=0x15 guarantee 16000Bps max 16000Bps
traffic 620Bps drops 0pkt/0B
Total 1 sessions 
```

# Global traffic prioritization

Global traffic prioritization allows your traffic to be prioritized as high (2), medium (3), or low (4) based on ToS (type of service) or DSCP. When using ToS-based priority, integers 0 to 15 can be used, which correspond to the definitions of the ToS field values in RFC 1349. When using DSCP, values 0 to 63 can be used, which correspond to the six bits in the DSCP value. 

The outbandwidth must be defined in order for global prioritization to take effect. When the outbandwidth is defined on an interface without an applied egress-shaping-profile, the interface has a total of five priority levels: 

<table><tr><td>Priority level</td><td>Description</td></tr><tr><td>0</td><td>Top</td></tr><tr><td>1</td><td>Critical</td></tr><tr><td>2</td><td>High</td></tr><tr><td>3</td><td>Medium</td></tr><tr><td>4</td><td>Low</td></tr></table>

Priority level 0 is reserved for administrative and local out traffic. Priority level 1 is used for traffic that is below guaranteed bandwidth when using a traffic shaper. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ce8646e2cb20214d6a790b9887bfd964245323f53da9a2bf06a6f00e2555abca.jpg)


Traffic shaper and traffic shaping profile configurations take precedence over global traffic prioritization. 

# CLI commands

The following commands are used to configure the prioritization either by ToS or DSCP. 

To configure the traffic prioritization type and level: 

```txt
config system global
    set traffic-priority {tos | dscp}
    set traffic-priority-level {high | medium | low}
end 
```

To configure the ToS-based priority table: 

config system tos-based-priority edit <id> set tos $<  \theta -15>$ set priority (high | medium | low) next   
end 

To configure the DSCP-based priority table: 

config system dscp-based-priority edit <id> set ds $<  0 - 63>$ set priority (high | medium | low) next   
end 

# To configure the interface outbandwidth:

```txt
config system interface edit <name> set outbandwidth <bandwidth in kbps> next end 
```

# Example

In the following configuration, packets with DSCP markings of 1 are prioritized as high, and packets with DSCP markings of 2 are prioritized as medium. All the other traffic is prioritized as low. The outbandwidth on interface port3 is set to 1000 kbps. 

# To configure DSCP-based traffic prioritization:

1. Configure DSCP-based prioritization in the global settings: 

```txt
config system global set traffic-priority dscp set traffic-priority-level low end 
```

2. Configure the DSCP-based priority table: 

```txt
config system dscp-based-priority  
edit 1  
set ds 1  
set priority high  
next  
edit 2  
set ds 2  
set priority medium  
next  
end 
```

3. Configure the outbandwidth on port3: 

```txt
config system interface edit "port3" set outbandwidth 1000 next end 
```

# Verifying the traffic prioritization

When traffic exceeds the outbandwidth of 1000 kbps, traffic prioritization will take effect. Since the form of traffic shaping applied here is policing, excess packets above the outbandwidth are dropped. 

In scenario 1, approximately 300 kbps of high priority traffic and 300 kbps of medium priority traffic passes through the FortiGate on port3. 


To debug the bandwidth allocation:


```txt
# diagnose netlink interface list port3  
if=port3 family=00 type=1 index=5 mtu=1500 link=0 master=0  
ref=35 state=start present fw_flags=3800 flags=up broadcast run allmulti multicast  
Qdisc=pfifo_fast hw_addr=52:54:00:fb:81:0c broadcast_addr=ff:ff:ff:ff:ff  
outbandwidth=1000(kbps)  
priority=0 allocated-bandwidth=0(kbps) total_bytes=9311K drop_bytes=197K  
priority=1 allocated-bandwidth=0(kbps) total_bytes=0 drop_bytes=0  
priority=2 allocated-bandwidth=354(kbps) total_bytes=20407K drop_bytes=48K  
priority=3 allocated-bandwidth=354(kbps) total_bytes=7093K drop_bytes=1262K  
priority=4 allocated-bandwidth=290(kbps) total_bytes=266018K drop_bytes=7743K  
stat: rxp=15450901 txp=25933756 rxb=5456860515 txb=17257309292 rxe=0 txe=0 rxd=0 txd=0 mc=0  
collision=0 @ time=1629439926  
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0  
te: txa=0 txc=0 txfi=0 txh=0 txw=0  
misc rxc=0 txc=0  
input_type=0 state=3 arp_entry=0 refcnt=35 
```

High priority (2) traffic is allocated 354 kbps of bandwidth. Medium priority (3) traffic is also allocated 354 kbps of bandwidth. The remaining bandwidth is allocated to low priority (4) traffic. 

In scenario 2, approximately 400 kbps of high priority traffic and 800 kbps of medium priority traffic passes through the FortiGate on port3. 


To debug the bandwidth allocation:


```txt
# diagnose netlink interface list port3
if=port3 family=00 type=1 index=5 mtu=1500 link=0 master=0
ref=36 state=start present fw_flags=3800 flags=up broadcast run allmulti multicast
Qdisc=pfifo_fast hw_addr=52:54:00:fb:81:0c broadcast_addr=ff:ff:ff:ff:ff
outbandwidth=1000(kbps)
priority=0 allocated-bandwidth=7(kbps) total_bytes=9981K drop_bytes=240K
priority=1 allocated-bandwidth=0(kbps) total_bytes=0 drop_bytes=0
priority=2 allocated-bandwidth=425(kbps) total_bytes=31478K drop_bytes=101K
priority=3 allocated-bandwidth=567(kbps) total_bytes=12056K drop_bytes=1984K
priority=4 allocated-bandwidth=0(kbps) total_bytes=266795K drop_bytes=7771K
stat: rxp=15461740 txp=25950805 rxb=5459688950 txb=17273940560 rxe=0 txe=0 rxd=0 txd=0 mc=0
collision=0 @ time=1629440553
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 tхh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=36 
```

High priority (2) traffic is allocated 425 kbps of bandwidth. Medium priority (3) traffic is allocated 567 kbps of bandwidth. Since the total bandwidth required exceeds 1000 kbps, the remaining medium priority (3) traffic is dropped. In comparing the successive debug outputs, the drop_bytes counter for medium priority (3) traffic gets bigger. 

# DSCP matching and DSCP marking

This section includes: 

l DSCP matching in firewall policies 

l DSCP matching in firewall shaping policies 

l DSCP marking in firewall shaping policies 

l DSCP marking for self-generated traffic on page 1980 

# DSCP matching in firewall policies

Traffic is allowed or blocked according to the Differentiated Services Code Point (DSCP) values in the incoming packets. 

The following CLI variables are available in the config firewall policy command: 

<table><tr><td>tos-mask &lt;mask_value&gt;</td><td>Non-zero bit positions are used for comparison. Zero bit positions are ignored (default = 0x00). This variable replaces the dscp-match variable.</td></tr><tr><td>tos &lt;tos_value&gt;</td><td>Type of Service (ToC) value that is used for comparison (default = 0x00). This variable is only available when tos-mask is not zero. This variable replaces the dscp-value variable.</td></tr><tr><td>tos-negate {enable | disable}</td><td>Enable/disable negated ToS match (default = disable). This variable is only available when tos-mask is not zero. This variable replaces the dscp-negate variable.</td></tr></table>

# DSCP matching in firewall shaping policies

Shaping is applied to the session or not according to the DSCP values in the incoming packets. The same logic and commands as in firewall policies are used. 

# DSCP marking in firewall shaping policies

Traffic is allowed or blocked according to the DSCP values in the incoming packets. DSCP marking in firewall shaping policies uses the same logic and commands as in firewall policy and traffic-shaper. 

When DSCP marking on firewall shaper traffic-shaper, firewall shaping-policy, and firewall policy all apply to the same session, shaping-policy overrides policy, and shaper traffic-shaper overrides both shaping-policy and policy. 

The following CLI variables in config firewall policy are used to mark the packets: 

diffserv-forward {enable | disable} 

Enable/disable changing a packet's DiffServ values to the value specified in diffservcode-forward (default $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ disable). 

<table><tr><td>diffservcode-forward &lt;dscpvalue&gt;</td><td>The value that packet&#x27;s DiffServ is set to (default = 000000). This variable is only available when diffserv-forward is enabled.</td></tr><tr><td>diffserv-reverse {enable | disable}</td><td>Enable/disable changing a packet&#x27;s reverse (reply) DiffServ values to the value specified in diffservcode-rev (default = disable).</td></tr><tr><td>diffservcode-rev &lt;dscpvalue&gt;</td><td>The value that packet&#x27;s reverse (reply) DiffServ is set to (default = 000000). This variable is only available when diffserv-rev is enabled.</td></tr></table>

The following topology is used in the examples: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/90eabb7e6fcc639802a416706bf15daad14e507b63d0dc86177adbe1fe870fd3.jpg)


# Example 1

FortiGate A marks traffic from the sales and QA teams with different DSCP values. FortiGate B does DSCP matching, allowing only the sales team to access the database. 

1. Configure FortiGate A: 

```tcl
config firewall policy  
edit 1  
set srcintf"port2"  
set dstintf"port3"  
set srcaddr"QA"  
set dstaddr"all"  
set action accept  
set schedule"always"  
set service"ALL"  
set diffserv-forward enable  
set diffservcode-forward 110000  
set nat enable  
next  
edit 5  
set srcintf"port2"  
set dstintf"port3"  
set srcaddr"Sales"  
set dstaddr"All"  
set action accept  
set schedule"always"  
set service"ALL"  
set diffserv-forward enable  
set diffservcode-forward 111011  
set nat enable  
next  
end 
```

2. Configure FortiGate B: 

```txt
config firewall policy  
edit 2  
set srcinf "port3"  
set dstinf "port1"  
set srcaddr "all"  
set dstaddr "Database"  
set action accept  
set schedule "always"  
set service "ALL"  
set tos-mask 0xf0  
set tos 0xe0  
set fsso disable  
set nat enable  
next  
end 
```

# Example 2

FortiGate A marks traffic from the sales and QA teams with different DSCP values. FortiGate B uses a firewall shaping policy to do the DSCP matching, limiting the connection speed of the sales team to the database to 10MB/s. 

1. Configure FortiGate A: 

```tcl
config firewall policy  
edit 1  
set srcintf"port2"  
set dstintf"port3"  
set srcaddr"QA"  
set dstaddr"All"  
set action accept  
set schedule"always"  
set service"ALL"  
set diffserv-forward enable  
set diffservcode-forward 110000  
set nat enable  
next  
edit 5  
set srcintf"port2"  
set dstintf"port3"  
set srcaddr"Sales"  
set dstaddr"All"  
set action accept  
set schedule"always"  
set service"ALL"  
set diffserv-forward enable  
set diffservcode-forward 111011  
set nat enable  
next  
end 
```

2. Configure FortiGate B: 

```tcl
config firewall policy  
edit 2  
set srcintf "port3"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
end  
config firewall shaper traffic-shaper  
edit "10MB/s"  
set guaranteed-bandwidth 60000  
set maximum-bandwidth 80000  
next  
end  
config firewall shaping-policy  
edit 1  
set service "ALL"  
set dstintf "port1"  
set tos-mask 0xf0  
set tos 0xe0  
set traffic-shaper "10MB/s"  
set srcaddr "all"  
set dstaddr "all"  
next  
end 
```

# Example 3

FortiGate A has a traffic shaping policy to mark traffic from the QA team with a DSCP value of 100000, while reverse traffic is marked with 000011. 

1. Configure FortiGate A: 

```txt
config firewall shaping-policy edit 1 set name"QA Team50MB" set service "ALL" set dstintf "port3" set traffic-shaper "50MB/s" set traffic-shaper-reverse "50MB/s" set diffserv-forward enable set diffserv-reverse enable set srcaddr "QA" set dstaddr "all" set diffservcode-forward 100000 set diffservcode-rev 000011 next end 
```

# DSCP marking for self-generated traffic

FortiOS supports DSCP and VLAN CoS marking for both local-in and local-out traffic. 

Most network providers often require that both application traffic and FortiGate self-generated traffic must be marked with specific DSCP values to ensure efficient traffic management and quality of service (QoS). FortiOS DSCP marking ensures that self-generated traffic complies with the network's standards. This enables the FortiGate to operate as a fully functional Customer Premises Equipment (CPE) that is capable of directly connecting to the provider's network without a CPE router. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/581002d3fa58c9c96214b6b62903b6ba9cb967b5ea7d81f05995f6407d60881f.jpg)


This feature does not apply to self-generated traffic like DHCP requests and ARP that do not go through the kernel IP stack and therefore do not generate a kernel session to apply the traffic shaping to. 

# To configure DSCP and VLAN CoS for local-in traffic:

1. Configure the traffic shaper with bandwidth settings and the DSCP and VLAN CoS mark: 

```txt
config firewall shaper traffic-shaper edit "test-shaper-300kbps" set guaranteed-bandwidth 30 set maximum-bandwidth 300 set per-policy enable set diffserv enable set cos-marking enable set cos 001 set diffservcode 000001 next end 
```

2. Configure the shaping policy for local-in traffic: 

```txt
config firewallshaping-policy edit2 settraffic-typelocal-in set service"ALL" set traffic-shaper-reverse "test-shaper-300kbps" set class-id 2 set srcaddr"all" set dstaddr"all" next   
end 
```

3. Verify that the shaper was successfully applied to the shaping policy: 

diagnose firewall iprope list 100018   
policy index $= 2$ uuididx $= 926$ action $\equiv$ accept   
flag (0):   
schedule(always)   
shapers: reply $\equiv$ test-shaper-300kbps(2/3750/37500)   
cos_fwd $= 255$ cos_rev $= 255$ 

group=00100018 av=00000000 au=0000000 split=0000000   
host $= 2$ chk_client_info $\coloneqq$ 0x0 app_list $\coloneqq$ 0 ips_view $\coloneqq$ 0 misc $\coloneqq$ 0 zone(1): 0 -> zone(1): 0 source(1): 0.0.0.0-255.255.255.255, uuididx $\coloneqq$ 799, dest(1): 0.0.0.0-255.255.255.255, uuididx $\coloneqq$ 799, service(1): [0:0x0:0/ (0,65535)->(0,65535)] flags:0 helper:auto class_id: 2 

4. Test local-in traffic from the PC to the FortiGate. 

a. Check the session list: 

# diagnose sys session list  
session info: proto=17 proto_state=01 duration=9 expire=179 timeout=0 refresh_dir=both  
flags=00000000 socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper $\equiv$ test-shaper-300kbps prio=2 guarantee 3750Bps max 37500Bps traffic 7881Bps  
drops 651B  
per_ip_shaper=  
class_id $=$ 2 shaping_policy_id $=$ 2 ha_id $=$ 0 policy_dir $=$ 0 tunnel=/ vlan_cost=0/1  
state $\equiv$ local may_dirty rs  
statistic(bytes/packets/allow_err): org $=$ 337599/4717/1 reply $=$ 342414/4708/1 tuples $=$ 2  
tx speed(Bps/kbps): 34948/279 rx speed(Bps/kbps): 35446/283  
orgin->sink: org pre->in, reply out->post dev $= 7 - > 48 / 48 - > 7$ gwy $= 0.0.0.0 / 0.0.0.0$ hook $\equiv$ pre dir $\equiv$ org act $\equiv$ noop 172.16.200.55:58382->172.16.200.2:161(0.0.0.0:0)  
hook $\equiv$ post dir $\equiv$ reply act $\equiv$ noop 172.16.200.2:161->172.16.200.55:58382(0.0.0.0:0)  
src_mac $\equiv$ 00:0c:29:d6:12:20  
misc $=$ 0 policy_id $=$ 4294967295 pol_uuid_idx $=$ 0 auth_info $=$ 0 chk_client_info $=$ 0 vd $=$ 2  
serial $=$ 0000249b tos $=$ ff/01 app_list $=$ 0 app $=$ 0 url_cat $=$ 0  
rpdb_link_id $=$ 0000000 ngfwid=n/a  
npu_state $=$ 0000000  
no_ofld_reason: local 

b. Check the shaper information to verify the DSCP mark and bandwidth limitation: 

```txt
diagnose firewalllshapertraffic-shaperlist|greptest- -A10   
name test-shaper-300kbps   
maximum-bandwidth37KB/sec   
guaranteed-bandwidth3 KB/sec   
current-bandwidth37 KB/sec   
priority2   
policy2   
overhead0   
tos01   
packetsdropped10   
bytesdropped725 
```

# To configure DSCP and VLAN CoS for local-out traffic:

1. Configure the traffic shaper with bandwidth settings and the DSCP and VLAN CoS mark: 

```txt
config firewall shaper traffic-shaper edit "test-shaper-600kbps" set guaranteed-bandwidth 60 set maximum-bandwidth 600 set per-policy enable set diffserv enable set cos-marking enable set cos 110 set diffservcode 110000 next end 
```

2. Configure the shaping policy for local-out traffic: 

```txt
config firewall shaping-policy edit 5 set traffic-type local-out set service "ALL" set traffic-shaper "test-shaper-600kbps" set class-id 5 set srcaddr "all" set dstaddr "all" next end 
```

3. Verify that the shaper was successfully applied to the shaping policy: 

# diagnose firewall iprope list 100019   
policy index $= 5$ uuid_idx $= 928$ action $\equiv$ accept   
flag (0):   
schedule()   
shapers:orig $\equiv$ test-shaper-600kbps(2/7500/75000)   
cos_fwd $= 255$ cos_rev $= 255$ group $= 00100019$ av $= 00000000$ au $= 00000000$ split $= 00000000$ host $= 2$ chk_client_info $= 0\times 0$ app_list $= 0$ ips_view $= 0$ misc $= 0$ zone(1): $0\rightarrow$ zone(1): $0$ source(1): $0.0.0.0 - 255.255.255.255$ ,uuid_idx $= 799$ dest(1): $0.0.0.0 - 255.255.255.255$ ,uuid_idx $= 799$ service(1): [O:OxO:O/(O,65535)->(O,65535)] flags:O helper:auto   
class_id:5 

4. Test local-in traffic from the FortiGate to the remote PC. 

a. Check the session list: 

```ini
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=4 expire=3599 timeout=3600 refresh_dir=both  
flags=00000000 socktype=0 socketport=0 avidx=0 use=3 
```

origin-shaper $\equiv$ test-shaper-600kbps prio $= 2$ guarantee 7500Bps max 75000Bps traffic 73557Bps   
drops 70500B   
reply-shaper=   
per_ip_shaper=   
class_id $= 5$ shaping_policy_id $= 5$ ha_id $= 0$ policy_dir $= 0$ tunnel=/ vlan_cos $= 6 / 255$ state $\equiv$ log local os   
statistic(bytes/packets/allow_err): org $\equiv$ 85701/60/1 reply $= 2140 / 41 / 1$ tuples $= 2$ tx speed(Bps/kbps): 19172/153 rx speed(Bps/kbps): 478/3   
orgin->sink: org out->post, reply pre->in dev $= 48\rightarrow >7 / 7\rightarrow 48$ gwy $= 0.0.0.0 / 0.0.0.0$ hook $\equiv$ out dir $\equiv$ org act $\equiv$ noop 172.16.200.2:23964->209.52.38.114:5201(0.0.0.0:0)   
hook $\equiv$ in dir $\equiv$ reply act $\equiv$ noop 209.52.38.114:5201->172.16.200.2:23964(0.0.0.0:0)   
pos/(before,after) $0 / (0,0)$ , $0 / (0,0)$ dst_mac $\equiv$ 04:d5:90:5d:ed:fe   
misc $= 0$ policy_id $= 0$ pol_uuididx $= 0$ auth_info $= 0$ chk_client_info $= 0$ vd $= 2$ serial $= 000152f5$ tos $= 30 / \text{ff}$ app_list $= 0$ app $= 0$ url_cat $= 0$ rpdb_link_id $= 00000000$ ngfwid=n/a   
npu_state $= 0000000$ no_ofld_reason: local 

b. Check the shaper information to verify the DSCP mark and bandwidth limitation: 

```txt
diagnose firewall shaper traffic-shaper list | grep test- -A 10   
name test-shaper-600kbps   
maximum-bandwidth 75 KB/sec   
guaranteed-bandwidth 7 KB/sec   
current-bandwidth 65 KB/sec   
priority2   
policy5   
overhead0   
tos30   
packets dropped 5086   
bytes dropped 1148949 
```

# Examples

This section includes the following traffic shaping configuration examples: 

l Interface-based traffic shaping profile on page 1983 

l Interface-based traffic shaping with NP acceleration on page 1993 

l QoS assignment and rate limiting for FortiSwitch quarantined VLANs on page 1995 

l Ingress traffic shaping profile on page 1996 

# Interface-based traffic shaping profile

A traffic shaping policy can be used for interface-based traffic shaping by organizing traffic into 30 class IDs. The shaping profile defines the percentage of the interface bandwidth that is allocated to each class. Each traffic class ID is shaped to the assigned speed according to the outgoing bandwidth limit configured to the interface. 

# Traffic classification

A shaping policy classifies traffic and organizes it into different class IDs, based on matching criteria. For traffic matching a criteria, you can choose to put it into 30 different shaping classes, identified by class ID 2 - 31. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/05caf11fdc97684bac478efdc3b0c0e80b40fb35d6ab69e789b5f76ac4528d67.jpg)


l When NPU offloading is enabled on the NP6, SoC3, or SoC4 platforms, the class ID limit for egress traffic is 2 - 15. 

l When NPU offloading is enabled on the NP7 platform, the class ID limit for egress traffic is 2 - 11. 

l When NPU offloading is disabled, the class ID limit for egress traffic is 2 - 31. 

Setting the egress traffic class ID outside of these limits can result in unexpected behavior. 

You must select an outgoing interface for the traffic. The shaping policy is only applied when the traffic goes to one of the selected outgoing interfaces. 

<table><tr><td>Criterion</td><td>Description</td></tr><tr><td>Source</td><td>·Address: match the source address of the traffic to the selected address or address group.
·User: use the user credentials of the traffic to match the selected user or user group. At least one address, address group, or internet service must also be selected.
·Internet service: match the traffic to the selected internet service. Internet services cannot be used if addresses or address or groups are used.</td></tr><tr><td>Destination</td><td>·Address: match the destination address of the traffic to the selected address or address group.
·Internet service: match the traffic to the selected internet service. Internet services cannot be used if addresses or address or groups are used.</td></tr><tr><td>Schedule</td><td>Match the current date and time to the selected schedule. You can select a one-time schedule, recurring schedule, or schedule group. This setting is optional.</td></tr><tr><td>Service</td><td>Match the service of the traffic to the selected service or service group.</td></tr><tr><td>Application</td><td>Match the application of the traffic to the selected application, application category, or application group.
Application control must be enabled in the related firewall policy to know the application of the traffic. See Application control on page 2257 for more information.</td></tr><tr><td>URL category</td><td>Match the URL of the traffic to the selected URL category.
Web filter must be enabled in the related firewall policy to know the URL of the traffic. See Web filter on page 2138 for more information.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/820dc5cf9c132a845aab55c3b128d87f8e922c038ae896d774ffc1df9f8440ab.jpg)


When multiple items are selected in one criterion, it is considered a match when traffic matches any one of them. 

# Traffic prioritization

Shaping profiles define how different shaping classes of traffic are prioritized. For each class, you can define three prioritization strategies: guaranteed bandwidth, maximum bandwidth, and priority. 

For each shaping profile, a default shaping class must be defined. Traffic is prioritized based on the default shaping group in the following two circumstances: 

l All traffic to the outgoing interface that does not match to any shaping policy 

l Traffic with a shaping group that is not defined in a shaping profile 

<table><tr><td>Prioritization strategy</td><td>Description</td></tr><tr><td>Guaranteed bandwidth</td><td>The percentage of the link speed that is reserved for the shaping group. The total guaranteed bandwidth for all shaping groups cannot exceed 100%.</td></tr><tr><td>Maximum bandwidth</td><td>The maximum percentage of the link speed that the shaping group can use.</td></tr><tr><td>Priority</td><td>The shaping class priority: top, critical, high, medium, or low. When groups are competing for bandwidth on the interface, the group with the higher priority wins.</td></tr></table>

# Applying a shaping profile to an interface

Traffic shaping is accomplished by configuring the outgoing bandwidth and outgoing shaping profile on an interface. The shaping profile uses the outgoing bandwidth of the interface as the maximum link speed, and it only works when the outgoing bandwidth is configured. 

This example shows how to apply interface-based traffic shaping to web and file accessing traffic according to a schedule: 

l The link speed of the wan1 interface is $1 0 \mathsf { M b } / \mathsf { s }$ 

l File access can use up to 2 Mb/s from 8:00 AM to 6:00 PM. 

l Web access can use 8 Mb/s from 8:00 AM to 6:00 PM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/8ae2cfff8ff0701f724bde03c48f6eb0e40faea7845fe0817d3d2f232e923b02.jpg)


# Putting the traffic into shaping classes

# To create a recurring schedule in the GUI:

1. Go to Policy & Objects $>$ Schedules and navigate to the Recurring Schedule tab. 

2. Click Create New. 

3. Configure a recurring schedule called Day_Hours for everyday from 8:00 AM to 6:00 PM. 

4. Click OK. 

# To create a traffic shaping policy and class ID for the web accessing traffic in the GUI:

1. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaping Policy tab, and click Create New. 

2. Enter a name for the policy, such as web_access_day_hours. 

3. Set Outgoing interface to wan1. 

4. Enable Schedule and select the schedule you just created. 

5. Set Service to web accessing services, such as HTTP and HTTPS. 

6. Enable Assign shaping class ID. 

7. Click the Traffic shaping class ID drop down then click Create. 

8. Enter an integer value for the ID (3) and a description for the Name, such as Web Access. 

9. Click OK. 

10. Select the class ID you just created for Traffic shaping class ID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/0dda20233dd19b1fcbea4dffd63ecc26d0425872fe6b9052106d267a4d0571d3.jpg)


11. Configure the remaining settings as required. 

12. Click OK. 

# To create a traffic shaping policy and class ID for the file accessing traffic in the GUI:

1. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaping Policy tab, and click Create New. 

2. Enter a name for the policy, such as file_access_day_hours. 

3. Set Outgoing interface to wan1. 

4. Enable Schedule and select the schedule you just created. 

5. Set Service to file accessing services, such as ASF3, FTP and SMB. 

6. Enable Assign shaping class ID. 

7. Click the Traffic shaping class ID drop down then click Create. 

8. Enter an integer value for the ID (4) and a description for the Name, such as File Access. 

9. Click OK. 

10. Select the class ID you just created for Traffic shaping class ID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2b5e79064b8f1f06368bfe7356c8f0818644d54aebecf11c4d6f19e379b3cd2f.jpg)


11. Configure the remaining settings as required. 

12. Click OK. 

# To put the traffic into shaping classes in the CLI:

1. Create a recurring schedule: 

```txt
config firewall schedule recurring edit "Day_Hours" set start 08:00 set end 18:00 set day saturday monday tuesday wednesday thursday friday saturday next end 
```

2. Create the traffic class IDs: 

```txt
config firewalltraffic-class edit3 setclass-name"WebAccess" next edit4 set class-name"FileAccess" next end 
```

3. Create the web and file accessing traffic shaping policies: 

```txt
config firewall shaping-policy edit 2 set name"web_access_day_hours" set comment "Limit web accessing traffic to 8Mb/s in day time" set service"HTTP""HTTPS" set schedule"Day_Hours" set dstintf"wan1" set class-id3 set srcaddr"all" set dstaddr"all" next edit 3 set name "file_access_day_hours" set comment "Limit file accessing traffic to 2Mb/s during the day" set service"AFS3""FTP""FTP_GET""FTPPUT""NFS""SAMBA""SMB""TFTP" set schedule"Day_Hours" set dstintf"wan1" set class-id4 set srcaddr"all" set dstaddr"all" next end 
```

# Allocating bandwidth to the shaping classes

A traffic shaping profile defines the guaranteed and maximum bandwidths each class receives. In this example, file access can use up to 2 Mb/s and web access can use 8 Mb/s from 8:00 AM to 6:00 PM. 

# To create a traffic shaping profile using the GUI:

1. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaping Profile tab, and click Create New. 

2. Enter a name for the profile, such as Day_Hours_Profile. 

3. Configure a default traffic shaping class: 

This class has a high priority, meaning that when the other classes have reached their guaranteed bandwidths, this default class will use the rest of the available bandwidth. 

a. In the Traffic Shaping Classes table click Create New. 

b. Click the Traffic shaping class ID drop down then click Create. 

c. Enter a name for the class, such as Default Access. 

d. Click OK. 

e. Select the class ID you just created for Traffic shaping class ID. 

f. Configure the following settings, then click OK: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ce7f22f826fa679992c2c7c1fa1d8782b4434d2bc7712f65d53cac1ad2e30e64.jpg)


4. Configure a web accessing traffic shaping class: 

When other types of traffic are competing for bandwidth, this class is guaranteed to 6 Mb/s, or $60 \%$ o f the bandwidth. 

a. In the Traffic Shaping Classes table click Create New. 

b. Configure the following settings, then click OK: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/6c8566ee58adace628c25c0454891cb40226fec7c3f381e5f60d7af7d3901b9e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/51bfae1c4515ee1de9185c524bb2b2505baefe277d796f73d1b216023512d24e.jpg)


# 5. Configure a file accessing traffic shaping class:

When other types of traffic are competing for bandwidth, this group is guaranteed to 1 Mb/s, or $10 \%$ o f the bandwidth. 

a. In the Traffic Shaping Classes table click Create New. 

b. Configure the following settings, then click OK: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/4724feae34122c26a29446c69a49b9248b7338d3219d9ea1b15d7db76294efa1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/781643f82e23ac3ea563a6d3f83365518c4e0b53a19887c70fc3f9f01b6c49df.jpg)


6. Click OK. 

# To create a traffic shaping profile using the CLI:

```txt
config firewallshaping-profile edit"Day_Hours_Profile" set default-class-id2 config shaping-entries edit1 set class-id 2 set guaranteed-bandwidth-percentage30 set maximum-bandwidth-percentage100 next edit2 setclass-id3 setpriority medium 
```

```batch
set guaranteed-bandwidth-percentage 60 set maximum-bandwidth-percentage 80 next edit 3 set class-id 4 set priority medium set guaranteed-bandwidth-percentage 10 set maximum-bandwidth-percentage 20 next end next end 
```

# Defining the available bandwidth on an interface

In this example, the link speed of the wan1 interface is $1 0 \mathsf { M b } / \mathsf { s }$ . 

# To set the bandwidth of the wan1 interface in the GUI:

1. Go to Network $>$ Interfaces. 

2. Edit the wan1 interface. 

3. Under Traffic Shaping, enable Outbound shaping profile and select the profile that you just created, Day_ Hours_Profile. 

4. Enable Outbound Bandwidth and set it to 10000 Kbps. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/8e0d59d6d5c2a881aebee2dd601ff7ed7a76ae5d9bb2f3290512d78e965fc92e.jpg)


5. Click OK. 

# To set the bandwidth of the wan1 interface in the CLI:

```txt
config system interface edit "wan1" set egress-shaping-profile "Day_Hours_Profile" set outbandwidth 10000 next end 
```

# Diagnose commands

To check that the specific traffic is put into the correct shaping group or class ID: 

# diagnose firewall iprope list 100015 

To check the speed limit for each class ID on an interface: 

# diagnose netlink interface list wan1 

# Interface-based traffic shaping with NP acceleration

Interface-based traffic shaping with NP acceleration is supported on some devices. 

An administrator configures the WAN interface's maximum outbound bandwidth and, based on that, creates a traffic shaping profile with a percentage based shaper. This allows for proper QoS and traffic shaping. VLAN interfaces are not supported. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/23ff2b8afc5632c0ac3222028acb82a7c4c8097a6e3e8f5af2212ab2e6c129a9.jpg)


This feature is supported on FortiGate 600E, 500E, 400E, and 300E models. 

# To configure interface-based traffic shaping:

1. Enable NPU offloading when doing interface-based traffic shaping according to the egress-shapingprofile: 

```txt
config system npu
set intf-shaping-offload enable
end 
```

2. Configure shaping profiles: 

```txt
config firewallshaping-profile edit"sdwan" set default-class-id 4 config shaping-entries edit1 set class-id 4 set guaranteed-bandwidth-percentage 3 set maximum-bandwidth-percentage 5 next edit2 set class-id 3 setpriority medium set guaranteed-bandwidth-percentage 50 set maximum-bandwidth-percentage 100 next 
```

```txt
edit 3 set class-id 2 set priority low set guaranteed-bandwidth-percentage 1 set maximum-bandwidth-percentage 5 next end next end 
```

The class number is limited to 16. 

3. Configure a traffic shaper and shaping policy: 

```txt
config firewallshapertraffic-shaperedit"Transactional"setpriority mediumnextend 
```

```txt
config firewall shaping-policy  
edit 1  
set service "ALL"  
set.dstif "any"  
settraffic-shaper"Transactional"  
setclass-id3  
setsrcaddr"all"  
setdstaddr"all"  
next  
end 
```

4. Apply the egress shaping profile on the interface: 

```txt
config system interface  
edit "port2"  
set vdom "root"  
set ip 10.1.100.23 255.255.255.0  
set allowaccess ping  
set type physical  
set outbandwidth 500  
set egress-shaping-profile "sdwan"  
set snmp-index 4  
next  
end 
```

5. Configure a firewall policy: 

```tcl
config firewall policy  
edit 3  
set srcintf "port2"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "all" 
```

```txt
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set nat enable  
next  
end 
```

# QoS assignment and rate limiting for FortiSwitch quarantined VLANs

When devices are quarantined, they are isolated from the rest of the network. However, they can still impact the network if not controlled beyond isolation. A quarantined host, which offers heavy traffic, could congest the network and create a DOS-style reduction in service to authorized hosts. 

Within the quarantined VLAN, two restrictions are available within the network: 

l Traffic policing (also known as rate limiting) 

l QoS (Quality of Service) assignment (also known as priority assignment) 

Each quarantined host's traffic can be subject to rate limiting and priority adjustment. This reduces the impact that any quarantined host can have on authorized traffic on the network. 

# To configure QoS assignment and rate limiting for quarantined VLANs:

1. Configure a traffic policy, or use the default "quarantine" policy: 

```txt
config switch-controller traffic-policy edit "quarantine" set description "Rate control for quarantined traffic" set guaranteed-bandwidth 163840 set guaranteed-burst 8192 set maximum-burst 163840 set cos-queue 0 next end 
```

2. Configure an interface: 

```txt
config system interface edit "qtn.aggr1" set vdom "root" set ip 10.254.254.254 255.255.255.0 set description "Quarantine VLAN" set security-mode captive-portal set replacemsg-override-group "auth-intf-qtn.aggr1" set device-identification enable set snmp-index 30 set switch-controller-access-vlan enable set switch-controller-traffic-policy "quarantine" set color 6 set interface "aggr1" 
```

```txt
set vlanid 4093 next end 
```

By default, switch-controller-traffic-policy is empty. You need to apply the necessary traffic policy (not only limited to "quarantine"). 

# Ingress traffic shaping profile

A traffic shaping profile can be applied to an interface for traffic in the ingress direction. Similar to an egress traffic shaping profile, the guaranteed bandwidth and priority of the profile will be respected when an interface receives inbound traffic. When congestion occurs, any remaining bandwidth will be allotted to classes based on priority. 

# Example

In this example, the port2 interface has a total inbound bandwidth of 100 Mbps. Traffic from certain clients to certain servers are assigned different classes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2523bf62259c89912c5bcbe7985e16e4c51e5b7e093a5f72f1e889fb4d1ab035.jpg)


IPv6 traffic from any client PCs to server PCs is assigned class 5. 

For each class, the priority, guaranteed bandwidth, and maximum bandwidth are as follows: 

<table><tr><td>Class</td><td>Priority</td><td>Guaranteed bandwidth</td><td>Maximum bandwidth</td></tr><tr><td>2</td><td>Low</td><td>10%</td><td>60%</td></tr><tr><td>3</td><td>High</td><td>20%</td><td>100%</td></tr><tr><td>4</td><td>High</td><td>30%</td><td>100%</td></tr><tr><td>5</td><td>Medium</td><td>10%</td><td>50%</td></tr></table>

Bandwidth will first be allotted to each class according to its guaranteed bandwidth. Then remaining available bandwidth will be allotted to class 3 and 4 first based on their priority. The allocation will be proportional to their guaranteed bandwidth ratio. 

# To configure ingress traffic shaping:

1. Configure the client and server addresses: 

```txt
config firewallalladdress edit"pc1" set subnet 10.1.100.11255.255.255.255 next edit"pc2" set subnet 10.1.100.22255.255.255.255 next edit"pc4" set subnet 172.16.200.44255.255.255.255 next edit"pc5" set subnet 172.16.200.55255.255.255.255 next end 
```

2. Configure the class IDs: 

```txt
config firewalltraffic-class edit2 setclass-name"class2" next edit3 setclass-name"class3" next edit4 setclass-name"class4" next edit4 setclass-name"class5" next end 
```

3. Configure traffic shaping policies to assign classes to each group of traffic. 

a. Configure a policy to assign traffic from PC1 to PC4 in class 2: 

```ruby
config firewallshaping-policy edit1 setname"shaping policy 1" set service "ALL" setdstintf"wan1" setclass-id2 setsrcaddr"pc1" setdstaddr"pc4" next   
end 
```

b. Configure a policy to assign traffic from PC2 to PC4 in class 3: 

```ruby
config firewallshaping-policy edit2 setname"shaping policy 2" set service "ALL" setdstintf"wan1" setclass-id3 setsrcaddr"pc2" setdstaddr"pc4" next   
end 
```

c. Configure a policy to assign traffic from PC2 to PC5 in class 4: 

```ruby
config firewallshaping-policy edit3 setname"shaping policy 3" set service "ALL" setdstintf"wan1" setclass-id4 setsrcaddr"pc2" setdstaddr"pc5" next   
end 
```

d. Configure a policy to assign all IPv6 traffic to class 5: 

```txt
config firewallshaping-policy edit4 setname"shaping policy 4" setip-version6 set service"ALL" setdstintf"wan1" setclass-id5 setsrcaddr6"all" setdstaddr6"all" next   
end 
```

4. Configure a shaping profile to set the priority, and the guaranteed and maximum bandwidth percentages for each class: 

```txt
config firewallshaping-profile edit"ingShapeProfile" set default-class-id 2 config shaping-entries edit2 set class-id 2 setpriority low set guaranteed-bandwidth-percentage 10 set maximum-bandwidth-percentage 60 next edit3 
```

```txt
set class-id 3 set guaranteed-bandwidth-percentage 20 set maximum-bandwidth-percentage 100 next edit 4 set class-id 4 set guaranteed-bandwidth-percentage 30 set maximum-bandwidth-percentage 100 next edit 5 set class-id 5 set priority medium set guaranteed-bandwidth-percentage 10 set maximum-bandwidth-percentage 50 next end next end 
```

5. Configure the inbandwidth and apply the ingress shaping profile on port2: 

```txt
config system interface
edit "port2"
set ip 10.1.100.1 255.255.255.0
set inbandwidth 100000
set ingress-shaping-profile "ingShapeProfile"
config ipv6
set ip6-address 2000:10:1:100::1/64
end
next
end 
```

Inbandwidth must be configured for traffic shaping to take effect. 

6. Configure a firewall policy to allow traffic to go through. Since traffic shaping is for inbound traffic on port2, the policy is defined from port2 to wan1: 

```txt
config firewall policy  
edit 2  
set srcintf "port2"  
set dstintf "wan1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set auto-asic-offload enable  
set nat enable  
next  
end 
```

Ingress traffic shaping supports NPU offloading and it is enabled by default. Set auto-asic-offload to disable to disable it. 

# Verifying that the traffic is being shaped

In each of the following cases, the server PCs (PC4 and PC5) are configured as iPerf servers. The client PCs (PC1 and PC2) are configured as iPerf clients. The client sends traffic to the server from the client to server direction, triggering inbound traffic shaping on the port2 interface. The inbound bandwidth on port2 is 100 Mbps. 

# Case 1: single stream, PC1 to PC4

Traffic is sent from PC1 to PC4. There is no other traffic. Traffic is marked with class ID 2 and allocated the maximum bandwidth 60 Mbps $( 6 0 \% )$ . 

```ini
# diagnose netlink interface list port2  
if=port2 family=00 type=1 index=20 mtu=1500 link=0 master=0  
ref=25 state=start present fw_flags=3800 flags.up broadcast run multicast  
Qdisc=mq hw_addr=70:4c:a5:7d:d4:95 broadcast_addr=ff:ff:ff:ff:ff  
ingress traffic control:  
bandwidth=100000(kbps) lock_hit=50 default_class=2 n.active_class=4  
class-id=2 allocated-bandwidth=60000(kbps) guaranteed-bandwidth=10000(kbps)  
max-bandwidth=60000(kbps) current-bandwidth=60002(kbps)  
priority=low forwarded_bytes=58157K  
dropped_packets=94K dropped_bytes=125385K  
class-id=5 allocated-bandwidth=1000(kbps) guaranteed-bandwidth=10000(kbps)  
max-bandwidth=50000(kbps) current-bandwidth=0(kbps)  
priority=medium forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
class-id=3 allocated-bandwidth=15000(kbps) guaranteed-bandwidth=20000(kbps)  
max-bandwidth=100000(kbps) current-bandwidth=0(kbps)  
priority=high forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
class-id=4 allocated-bandwidth=24000(kbps) guaranteed-bandwidth=30000(kbps)  
max-bandwidth=100000(kbps) current-bandwidth=0(kbps)  
priority=high forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
stat: rxp=173465879 txp=2430534 rxb=194665548609 txb=2767375732 rxe=0 txe=0 rxd=0 txd=0 mc=0  
collision=0 @ time=1628814469  
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0  
te: txa=0 txc=0 txfi=0 txh=0 txw=0  
misc rxc=0 txc=0  
input_type=0 state=3 arp_entry=0 refcnt=25 
```

# Case 2: dual stream, PC1 to PC4, PC2 to PC4

Traffic is sent from both PC1 and PC2 to PC4. PC1 to PC4 traffic is marked with class ID 2 and low priority, and PC2 to PC4 traffic is marked with class ID 3 and high priority. Both class 2 and 3 will be allocated their guaranteed bandwidth first, using up $10 \%$ and $20 \%$ respectively. The remaining available bandwidth is used by class 3 since it has a higher priority. Class 2 uses around 10 Mbps, and class 3 uses around 90 Mbps. 

```ini
# diagnose netlink interface list port2  
if=port2 family=00 type=1 index=20 mtu=1500 link=0 master=0  
ref=36 state=start present fw_flags=3800 flags=up broadcast run multicast  
Qdisc=mq hw_addr=70:4c:a5:7d:d4:95 broadcast_addr=ff:ff:ff:ff:ff  
ingress traffic control:  
bandwidth=100000(kbps) lock_hit=181 default_class=2 n.active_class=4  
class-id=2 allocated-bandwidth=10000(kbps) guaranteed-bandwidth=10000(kbps)  
max-bandwidth=60000(kbps) current-bandwidth=10001(kbps)  
priority=low forwarded_bytes=1799482K  
dropped_packets=5998K dropped_bytes=7965553K  
class-id=5 allocated-bandwidth=1000(kbps) guaranteed-bandwidth=10000(kbps)  
max-bandwidth=50000(kbps) current-bandwidth=0(kbps)  
priority=medium forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
class-id=3 allocated-bandwidth=88000(kbps) guaranteed-bandwidth=20000(kbps)  
max-bandwidth=100000(kbps) current-bandwidth=88000(kbps)  
priority=high forwarded_bytes=345039K  
dropped_packets=324K dropped_bytes=430862K  
class-id=4 allocated-bandwidth=1000(kbps) guaranteed-bandwidth=30000(kbps)  
max-bandwidth=100000(kbps) current-bandwidth=0(kbps)  
priority=high forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
stat: rxp=181269891 txp=2433428 rxb=205136511596 txb=2771214402 rxe=0 txe=0 rxd=0 txd=0 mc=0  
collision=0 @ time=1628815849  
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0  
te: txa=0 txc=0 txfi=0 txh=0 txw=0  
misc rxc=0 txc=0  
input_type=0 state=3 arp_entry=0 refcnt=36 
```

# Case 3: multiple streams

Multiple streams of traffic are sent at the same time: 

l PC1 to PC4 traffic is assigned class 2 with low priority, and a guaranteed bandwidth of 10 Mbps. 

l PC2 to PC4 traffic is assigned class 3 with high priority, and a guaranteed bandwidth of 20 Mbps. 

l PC2 to PC5 traffic is assigned class 4 with high priority, and a guaranteed bandwidth of 30 Mbps. 

All classes will be allocated their guaranteed bandwidth first, using up 10 Mbps, 20 Mbps, and 30 Mbps respectively. The remaining available bandwidth (40 Mbps) is shared by class 3 and class 4 based on their guaranteed bandwidth ratio of 20:30. 

l Class 3’s share of the remaining 40 Mbps traffic $= 4 0 \times 2 0 / ( 2 0 + 3 0 ) = 1 6$ Mpbs 

l Class 4’s share of the remaining 40 Mbps traffic $= 4 0 \times 3 0 / ( 2 0 + 3 0 ) = 2 4$ Mpbs 

Each class is allocated roughly the following bandwidth: 

l Class 2: 10 Mbps 

l Class 3: 20 Mbps $^ +$ 16 Mbps = 36 Mbps 

l Class 4: 30 Mbps + 24 Mbps = 54 Mbps 

```txt
diagnose netlink interface list port2  
if=port2 family=00 type=1 index=20 mtu=1500 link=0 master=0  
ref=27 state=start present fw_flags=3800 flags=up broadcast run multicast 
```

```txt
Qdisc=mq hw_addr=70:4c:a5:7d:d4:95 broadcast_addr=ff:ff:ff:ff:ff  
ingress traffic control:  
bandwidth=100000(kbps) lock_hit=148731 default_class=2 n.active_class=4  
class-id=2 allocated-bandwidth=10000(kbps) guaranteed-bandwidth=10000(kbps)  
max-bandwidth=60000(kbps) current-bandwidth=10004(kbps)  
priority=low forwarded_bytes=2267956K  
dropped_packets=10389K dropped_bytes=13796469K  
class-id=5 allocated-bandwidth=1000(kbps) guaranteed-bandwidth=10000(kbps)  
max-bandwidth=50000(kbps) current-bandwidth=0 (kbps)  
priority=medium forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
class-id=3 allocated-bandwidth=35000(kbps) guaranteed-bandwidth=20000(kbps)  
max-bandwidth=100000(kbps) current-bandwidth=35729(kbps)  
priority=high forwarded_bytes=2119502K  
dropped_packets=6020K dropped_bytes=7994926K  
class-id=4 allocated-bandwidth=54000(kbps) guaranteed-bandwidth=30000(kbps)  
max-bandwidth=100000(kbps) current-bandwidth=53907(kbps)  
priority=high forwarded_bytes=902415K  
dropped_packets=4141K dropped_bytes=5499248K  
stat: rxp=197827723 txp=2433885 rxb=227356779526 txb=2771602657 rxe=0 txe=0 rxd=0 txd=0 mc=0  
collision=0 @ time=1628816440  
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0  
te: txa=0 txc=0 txfi=0 txh=0 txw=0  
misc rxc=0 txc=0  
input_type=0 state=3 arp_entry=0 refcnt=27 
```

# Internet Services

The Internet Service Database (ISDB) data comes from the FortiGuard service system. Information is regularly added to this database, for example, geographic location, IP reputation, popularity & DNS, and so on. All this information helps users define Internet security more effectively. You can use the contents of the database as criteria for inclusion or exclusion in a policy. 

Internet Service can be applied both as source and destination objects in a policy. You can also apply Internet Services to shaping policy. 

The Internet Service Database can be configured with different numbers of addresses: 

```typescript
config system global set internet-service-database {mini | standard | full | on-demand} end 
```

<table><tr><td>Value</td><td>Description</td></tr><tr><td>mini</td><td>Small sized Internet Service database with very limited IP addresses.</td></tr><tr><td>standard</td><td>Medium sized Internet Service database with most IP addresses.</td></tr><tr><td>full</td><td>Full sized Internet Service database with all IP addresses.</td></tr><tr><td>on-demand</td><td>Internet Service database with customer selected IP addresses.</td></tr></table>

The default value varies between model. For FortiGate models that have 2GB of memory, it is recommended that the on-demand database be used. 

The following topics provide instructions on configuring policies with Internet Service: 

l Using Internet Service in a policy on page 2003 

l Using custom Internet Service in policy on page 2007 

l Using extension Internet Service in policy on page 2009 

l Global IP address information database on page 2012 

l IP reputation filtering on page 2014 

l Internet service groups in policies on page 2016 

l Allow creation of ISDB objects with regional information on page 2022 

l Internet service customization on page 2024 

l Look up IP address information from the Internet Service Database page on page 2025 

l Internet Service Database on-demand mode on page 2026 

l Enabling the ISDB cache in the FortiOS kernel on page 2029 

l ISDB FQDN groups on page 2030 

# Using Internet Service in a policy

This topic shows how to apply a predefined Internet Service entry into a policy. 

There are three types of Internet Services you can apply to a firewall policy: 

l Predefined Internet Services 

l Custom Internet Services 

l Extension Internet Services 

# Sample IPv4 configuration

To apply a predefined Internet Service entry to a policy using the GUI: 

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Click in the Destination field. 

3. In the Select Entries pane, select Internet Service from the dropdown list and select Google-Gmail. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/4d09a273b143eed55aa4a20e83d4bf99d812aed66bc868871387ee3ae78453fe.jpg)


4. Configure the remaining fields as needed. 

5. Click OK. 

# To apply a predefined Internet Service entry to a policy in the CLI:

In the CLI, enable the internet-service first and then use its ID to apply the policy. 

This example uses Google Gmail and its ID is 65646. Each Internet Service has a unique ID. 

```txt
config firewall policy edit 9 set name "Internet Service in Policy" set srcintf "wan2" set dstintf "wan1" set srcaddr "all" set internet-service enable set internet-service-id 65646 set action accept set schedule "always" set utm-status enable set av-profile "g-default" set ssl-ssh-profile "certificate-inspection" set nat enable next end 
```

# To diagnose an Internet Service entry in the CLI:

```txt
diagnose internet-service id-summary 65646   
Version:0000600096   
Timestamp:201902111802   
Total number of IP ranges:444727   
Number of Groups:7   
Group(0), Singularity(20), Number of IP ranges(142740)   
Group(1), Singularity(19), Number of IP ranges(1210) 
```

```txt
Group(2), Singularity(16), Number of IP ranges(241)  
Group(3), Singularity(15), Number of IP ranges(38723)  
Group(4), Singularity(10), Number of IP ranges(142586)  
Group(5), Singularity(8), Number of IP ranges(5336)  
Group(6), Singularity(6), Number of IP ranges(113891)  
Internet Service: 65646(Google.Gmail)  
Number of IP range: 60  
Number of IP numbers: 322845  
Singularity: 15  
Reputation: 5(Known and verified safe sites such as Gmail, Amazon, eBay, etc.)  
Icon Id: 510  
Second Level Domain: 53 gmail.com)  
Direction: dst  
Data source: isdb 
```

# Result

Because the IP and services related to Google Gmail on the Internet are included in this Internet Service (65646), all traffic to Google Gmail is forwarded by this policy. 

# Sample IPv6 configuration

In this example, the Google Gmail IPv6 ISDB address (ID 65646) is used as a destination in a firewall policy. 

# To apply a predefined IPv6 Internet Service entry to a policy using the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. In the Destination field, select Internet Service from the dropdown list. 

3. In the IPv6 Internet Service section, select Google-Gmail. 

4. Optionally, hover over the Google Gmail and click View/Edit Entries. A pane appears that displays the IPv6 address ranges for this Internet Service. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/eec40d99def2a0eb84882daa807502299f87cc7a79da3746c10913d776be65b5.jpg)


5. Click Return to close the pane. 

6. Configure the other settings as needed. 

7. Click OK. 


To apply a predefined IPv6 Internet Service entry to a policy using the CLI:


```txt
config firewall policy  
edit4  
set name "Internet Service6 policy"  
set srcintf "vlan100"  
set dstintf "wan1"  
set action accept  
set srcaddr6 "all"  
set internet-service6 enable  
set internet-service6-name "Google-Gmail"  
set schedule "always"  
set nat enable  
next  
end 
```


To diagnose an IPv6 Internet Service entry in the CLI:


```txt
diagnose internet-service6 id-summary 65646   
Version:00007.02907   
Timestamp:202212161345 
```

```txt
Total number of IP ranges: 36878  
Number of Groups: 12  
Group(0), Singularity(20), Number of IP ranges(60)  
Group(1), Singularity(18), Number of IP ranges(12)  
Group(2), Singularity(17), Number of IP ranges(2728)  
Group(3), Singularity(16), Number of IP ranges(2812)  
Group(4), Singularity(15), Number of IP ranges(4011)  
Group(5), Singularity(10), Number of IP ranges(2345)  
Group(6), Singularity(9), Number of IP ranges(14)  
Group(7), Singularity(8), Number of IP ranges(1555)  
Group(8), Singularity(7), Number of IP ranges(2704)  
Group(9), Singularity(6), Number of IP ranges(7300)  
Group(10), Singularity(5), Number of IP ranges(3154)  
Group(11), Singularity(4), Number of IP ranges(10183)  
Internet Service: 65646(Google-Gmail)  
Number of IP ranges: 482  
Singularity: 15  
Icon Id: 510  
Direction: both  
Data source: isdb  
Country: 32 36 56 76 124 152 158 203 208 246 250 276 344 348 356 372 376 380 392 404 458 484  
528 616 634 643 682 702 710 724 752 756 784 826 840  
Region: 65535  
City: 65535 
```

# Result

Because the IP and services related to Google Gmail on the Internet are included in this Internet Service (65646), all traffic to Google Gmail is forwarded by this policy. 

# Using custom Internet Service in policy

Custom Internet Services can be created and used in firewall policies. 

When creating a custom Internet Service, you must set following elements: 

l IP or IP ranges 

l Protocol number 

l Port or port ranges 

l Reputation 

You must use CLI to create a custom Internet Service, except for geographic based services (see Allow creation of ISDB objects with regional information on page 2022). 

# CLI syntax

```txt
config firewallinternet-service-customedit<name> 
```

```perl
set comment <comment>   
set reputation {1 | 2 | 3 | 4 | 5}   
config entry edit ID> set protocol <protocol #> set dst <object_name> config port-range edit ID> set start-port <port #> set end-port <port #> next end next end end end 
```

# Sample configuration


To configure a custom Internet Service:


```txt
config firewall internet-service-custom edit "test-isdb-1" set comment "Test Custom Internet Service" set reputation 4 config entry edit 1 set protocol 6 config port-range edit 1 set start-port 80 set end-port 443 next end set dst "10-1-100-0" next edit 2 set protocol 6 config port-range edit 1 set start-port 80 set end-port 80 next end set dst "172-16-200-0" next end next end 
```

# To apply a custom Internet Service into a policy:

```txt
config firewall policy edit 1 set name "Internet Service in Policy" set srcintf "wan2" set dstintf "wan1" set srcaddr "all" set internet-service enable set internet-service-id 65646 set internet-service-custom "test-isdb-1" set action accept set schedule "always" set utm-status enable set av-profile "g-default" set ssl-ssh-profile "certificate-inspection" set nat enable next end 
```

# Result

In addition to the IP address, IP address ranges, and services allowed by Google.Gmail, this policy also allows the traffic which access to 10.1.100.0/24 and TCP/80-443 and 172.16.200.0/24 and TCP/80. 

# Using extension Internet Service in policy

Extension Internet Service lets you add custom or remove existing IP address and port ranges to an existing predefined Internet Service entries. Using an extension type Internet Service is actually editing a predefined type Internet Service entry and adding IP address and port ranges to it. 

When creating an extension Internet Service and adding custom ranges, you must set following elements: 

l IP or IP ranges 

l Protocol number 

l Port or port ranges 

You must use CLI to add custom IP address and port entries into a predefined Internet Service. 

You must use GUI to remove entries from a predefined Internet Service. 

# Custom extension Internet Service CLI syntax

config firewall internet-service-extensioneditID#>setcomment<comment>config entryeditID#>setprotocol <number $\# >$ 

```ruby
set dst <object_name>
config port-range
edit <ID />
set start-port <number />
set end-port <number >
next
end
next
end
end 
```

# Sample configuration


To configure an extension Internet Service in the CLI:


```tcl
config firewall internet-service-extension  
edit 65646  
set comment "Test Extension Internet Service 65646"  
config entry  
edit 1  
set protocol 6  
config port-range  
edit 1  
set start-port 80  
set end-port 443  
next  
end  
set dst "172-16-200-0"  
next  
edit 2  
set protocol 17  
config port-range  
edit 1  
set start-port 53  
set end-port 53  
next  
end  
set dst "10-1-100-0"  
next  
end  
next 
```

# To remove IP address and port entries from an existing Internet Service in the GUI:

1. Go to Policy & Objects $>$ Internet Service Database. 

2. Search for google-gmail. 

3. Select Google-Gmail and click Edit. 

4. In the gutter, click View/Edit Entries. 

5. Select the $I P$ entry that you need to remove and click Disable. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/54bfd3aa2ef8140430562e12f93e6b9d993d780c0e4f141d258af4fdecb40b60.jpg)


6. Click Return twice. 

To remove IP address and port entries from an existing Internet Service in the CLI: 

```txt
config firewall internet-service-extension  
edit 65646  
config disable-entry  
edit 1  
set protocol 17  
config port-range  
edit 1  
next  
end  
config ip-range  
edit 1  
set start-ip 142.250.191.165  
set end-ip 142.250.191.165  
next  
end  
next  
end 
```

To apply an extension Internet Service into policy in the CLI: 

```txt
config firewall policy edit9 setname"InternetServiceinPolicy" setsrcintf"wan2" 
```

```txt
set dstintf "wan1"  
set srcaddr "all"  
set internet-service enable  
set internet-service-id 65646  
set action accept  
set schedule "always"  
set utm-status enable  
set av-profile "g-default"  
set ssl-ssh-profile "certificate-inspection"  
set nat enable  
next  
end 
```

# Result

In addition to the IP addresses, IP address ranges, and services allowed by Google.Gmail, this policy also allows the traffic which accesses 10.1.100.0/24 and UDP/53 and 172.16.200.0/24 and TCP/80-443. At the same time, the traffic that accesses 2.20.183.160 is dropped because this IP address and port is disabled from Google.Gmail. 

# Global IP address information database

The Internet Service and IP Reputation databases download details about public IP address, including: ownership, known services, geographic location, blocklisting information, and more. The details are available in drilldown information, tooltips, and other mechanisms in the FortiView and other pages. 

The global IP address database is an integrated database containing all public IP addresses, and is implemented in the Internet Service Database. 

# To view the owner of the IP address:

```txt
(global) # get firewall internet-service-owner ? id Internet Service owner ID. 1 Google 2 Facebook 3 Apple 4 Yahoo 5 Microsoft 115 Cybozu 116 VNC 
```

# To check for any known service running on an IP address:

```txt
(global) # diagnose internet-service info FG-traffic 6 80 8.8.8.8 Internet Service: 65537(Google.Web) 
```

# To check GeoIP location and blocklist information:

```python
(global) # diagnose internet-service id 65537 | grep 8.8.8.8
8.8.8.8-8.8.8.8 geo_id(11337) block list(0x0) proto(6) port(80 443)
8.8.8.8-8.8.8.8 geo_id(11337) block list(0x0) proto(17) port(443) 
```

# To check a known malicious server:

```txt
(global) # diagnose internet-service id-summary 3080383  
Version: 0000600096  
Timestamp: 201902111802  
Total number of IP ranges: 444727  
Number of Groups: 7  
Group(0), Singularity(20), Number of IP ranges(142740)  
Group(1), Singularity(19), Number of IP ranges(1210)  
Group(2), Singularity(16), Number of IP ranges(241)  
Group(3), Singularity(15), Number of IP ranges(38723)  
Group(4), Singularity(10), Number of IP ranges(142586)  
Group(5), Singularity(8), Number of IP ranges(5336)  
Group(6), Singularity(6), Number of IP ranges(113891)  
Internet Service: 3080383(Botnet.C&C.Server)  
Number of IP range: 111486  
Number of IP numbers: 111486  
Singularity: 20  
Reputation: 1(Known malicious sites related to botnet servers, phishing sites, etc.)  
Icon Id: 591  
Second Level Domain: 1(other)  
Direction: dst  
Data source: irdb 
```

# To check questionable usage:

```txt
(global) # diagnose internet-service id-summary 2818238  
Version: 0000600096  
Timestamp: 201902111802  
Total number of IP ranges: 444727  
Number of Groups: 7  
Group(0), Singularity(20), Number of IP ranges(142740)  
Group(1), Singularity(19), Number of IP ranges(1210)  
Group(2), Singularity(16), Number of IP ranges(241)  
Group(3), Singularity(15), Number of IP ranges(38723)  
Group(4), Singularity(10), Number of IP ranges(142586)  
Group(5), Singularity(8), Number of IP ranges(5336)  
Group(6), Singularity(6), Number of IP ranges(113891)  
Internet Service: 2818238(Tor.Relay-node)  
Number of IP range: 13718  
Number of IP numbers: 13718  
Singularity: 20  
Reputation: 2(Sites providing high risk services such as TOR, proxy, P2P, etc.)  
Icon Id: 43  
Second Level Domain: 1(other) 
```

```txt
Direction: dst  
Data source: irdb  
(global) # diagnose internet-service id-summary 2818243  
Version: 0000600096  
Timestamp: 201902111802  
Total number of IP ranges: 444727  
Number of Groups: 7  
Group(0), Singularity(20), Number of IP ranges(142740)  
Group(1), Singularity(19), Number of IP ranges(1210)  
Group(2), Singularity(16), Number of IP ranges(241)  
Group(3), Singularity(15), Number of IP ranges(38723)  
Group(4), Singularity(10), Number of IP ranges(142586)  
Group(5), Singularity(8), Number of IP ranges(5336)  
Group(6), Singularity(6), Number of IP ranges(113891)  
Internet Service: 2818243(Tor.Exit-node)  
Number of IP range: 1210  
Number of IP numbers: 1210  
Singularity: 19  
Reputation: 2(Sites providing high risk services such as TOR, proxy, P2P, etc.)  
Icon Id: 43  
Second Level Domain: 1(other)  
Direction: src  
Data source: irdb 
```

# IP reputation filtering

There are currently five reputation levels in the Internet Service Database (ISDB), and custom reputation levels can be defined in a custom internet service. You can configure firewall policies to filter traffic according to the desired reputation level. If the reputation level of either the source or destination IP address is equal to or greater than the level set in the policy, then the packet is forwarded, otherwise, the packet is dropped. 

The five default reputation levels are: 

```txt
1. Known malicious sites, such as phishing sites or sites related to botnet servers
2. High risk services sites, such as TOR, proxy, and P2P
3. Unverified sites
4. Reputable social media sites, such as Facebook and Twitter
5. Known and verified safe sites, such as Gmail, Amazon, and eBay 
```

The default minimum reputation level in a policy is zero, meaning that the reputation filter is disabled. 

For IP addresses that are not included in the ISDB, the default reputation level is three. 

The default reputation direction is destination. 

# Example 1

Packets from the source IP address with reputation levels three, four, or five will be forwarded by this policy. 

To set the reputation level and direction in a policy using the CLI: 

```tcl
config firewall policy  
edit 1  
set srcintf "wan2"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "all"  
set reputation-minimum 3  
set reputation-direction source  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set auto-asic-offload disable  
set nat enable  
next  
end 
```

Packets from the source IP address with reputation levels three, four, or five will be forwarded by this policy. 

# Example 2

This policy allows only outbound FTP traffic, if the destination server has a minimum reputation of 4. 

To set the reputation level and direction in a policy using the CLI: 

```tcl
config firewall policy  
edit 1  
set srcintf "port1"  
set dstintf "wan2"  
set srcaddr "all"  
set dstaddr "all"  
set reputation-minimum 4  
set reputation-direction destination  
set action accept  
set schedule "always"  
set service "FTP"  
set logtraffic all  
set auto-asic-offload disable  
set nat enable  
next  
end 
```

# Internet service groups in policies

Groups of internet services can be created using the GUI or CLI. Once created, you can use the group with traffic shaping and firewall policies as criteria to match and shape traffic. The shaper is applied when the traffic matches. 

Internet service groups can be used as the source and destination of the policy. When using the CLI, internet-service must be enabled to use an internet service group as a destination, and internetservice-src must be enabled to use an internet service group as a source. 

The following CLI variables are available in the firewall policy and firewall shaping-policy commands: 

<table><tr><td>Variable</td><td>Description</td></tr><tr><td>internet-service-group &lt;string&gt;</td><td>Internet service group name.</td></tr><tr><td>internet-service-custom-group &lt;string&gt;</td><td>Custom internet service group name.</td></tr><tr><td>internet-service-src-group &lt;string&gt;</td><td>Source internet service group name.</td></tr><tr><td>internet-service-src-custom-group &lt;string&gt;</td><td>Custom source internet service group name.</td></tr></table>

# To create an internet service group in the GUI:

1. Go to Policy & Objects $>$ Internet Service Database, select the Internet Service Group tab, and click Create New. 

2. Configure the settings as needed, and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/045d4dc027a20d14ad8d11a34c613738a35555dae421be4a75bbaa2bdd92a556.jpg)


# To clone an internet service group:

1. Go to Policy & Objects $>$ Internet Service Database, and click the Internet Service Group tab. 

2. Select an internet service group, and click Clone. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/3c18d66652c21cd195e4e0cd3fd728b4d35e52da2ba94f98d59d79aef2c96259.jpg)


The Edit Internet Service Group pane opens. 

# 3. Edit the options.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/e969055f1c521f5f735b22d3fd1f3303ec05e473e74addc498941b25800c8daf.jpg)


4. Click OK. The clone is created. 

# To apply the internet service group to a firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

2. Select the internet service group: 

a. Click the Source or Destination field. The Select Entries pane opens. 

b. Select Internet Service, and select one or more internet service groups, such as NS_Grp2. 

c. Click Close. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/cacf0444446f760e2f11b7ee257678f8e42ff5d872636c8211bdc2b928387bae.jpg)


3. Configure the remaining options as needed, then click OK. 

# Examples

The following examples use the below topology. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/b0dfc4d8ea512c10c593f37b10e73ff2d27f2ad2ed1542352c46c33d8e573b50.jpg)


# Example 1

In this example, the PC is allowed to access Google, so all Google services are put into an internet service group. 

# To configure access to Google services using an internet service group using the CLI:

1. Create an internet service group for Google services. 

In this example, the internet service group is named Google_Group. 

```powershell
config firewallinternet-service-group edit"Google_Group" set directiondestination set member Google-Other Google-Web Google-ICMP Google-DNS Google-Outbound_Email Google-SSH Google-FTP Google-NTP Google-Inbound_Email Google-LDAP Google-NetBIOS.Session和服务Google-RTMP Google-NetBIOS.Name-service Google-Google Cloud Google-Gmail next end
```

2. Create a firewall policy and select the internet service group to allow access to all Google services from the PC. 

In this example, internet-service is enabled, and the internet service group named Google_Group is selected to allow access to all Google services from the PC. 

```txt
config firewall policy edit 1 set name"PC to Google" set srcintf"port2" set dstintf"port1" set srcaddr "all" set internet-service enable set internet-service-group"Google_Group" set action accept set schedule"always" set fsso disable set nat enable next end 
```

# To configure access to Google services using an internet service group in the GUI:

1. On the FortiGate, create an internet service group. 

2. Go to Policy & Objects $>$ Firewall Policy, and create a new policy. 

3. Set the Destination to the internet service group. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/df763d678de03de8fa256d5c290eb6e165c06498bc8dfbe445526f012a9b3ad3.jpg)


4. Configure the remaining options, and click OK. 

5. Go to Policy & Objects $>$ Firewall Policy and hover over the group to view a list of its members. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/55f2af7779af7ea3e6d0f629755cc1c79f5826a59ef0dda3c5c91d54b180bd67.jpg)


# Example 2

In this example, two office FTP servers are put into a custom internet service group, and the PC connection to the FTP servers is limited to 1Mbps. 

# To put two FTP servers into a custom internet service group and limit the PC connection speed to them in the CLI:

1. Create a custom internet service group for the internal FTP servers in the CLI: 

```txt
config firewalll internet-service-custom
edit "FTP_PM"
    config entry
    edit 1
    config port-range
    edit 1 
```

```batch
set start-port 21 set end-port 21 next end set dst "PM_Server" next end next edit "FTP_QA" config entry edit 1 config port-range edit 1 set start-port 21 set end-port 21 next end set dst "QA_Server" next end next end 
```

2. Edit a firewall policy and add the custom internet service group to it: 

```ruby
config firewalll internet-service-custom-group edit"Internal FTP" set member"FTP_QA" "FTP_PM" next   
end 
```

3. Create a traffic shaper to limit the maximum bandwidth: 

```txt
config firewall shapertraffic-shaper edit"Internal FTP_Limit_1Mbps" setguaranteed-bandwidth500 set maximum-bandwidth 1000 setpriority medium next   
end 
```

4. Create a firewall shaping policy to limit the speed from the PC to the internal FTP servers: 

```txt
config firewallshaping-policy edit1 setname"ForInternalFTP" set internet-service enable set internet-service-custom-group"Internal FTP" set dstintf"port1" set traffic-shaper"Internal FTP_Limit_1Mbps" set traffic-shaper-reverse"Internal FTP_Limit_1Mbps" set srcaddr"PC" 
```

next end 

# To put two FTP servers into a custom service group and limit the PC connection speed to the in the GUI:

1. Create custom internet services for the internal FTP servers using the CLI. 

2. Create a custom internet server group and add the just created custom internet services to it using the CLI. 

3. Create a traffic shaper to limit the maximum bandwidth: 

a. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaper tab, and click Create New. 

b. Enter a Name for the shaper, such as Internal_FTP_Limit_1Mbps. 

c. Set the Traffic Priority to Medium. 

d. Enable Max Bandwidth and set it to 1000. 

e. Enable Guaranteed Bandwidth and set it to 500. 

f. Click OK. 

4. Create a firewall shaping policy to limit the speed from the PC to the internal FTP servers: 

a. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaping Policy tab, and click Create New. 

b. Enter a name for the policy. 

c. Set Source to the address of the PC. 

d. Set the Destination to the just created custom internet service group. 

e. Enable Apply shaper and apply the just create traffic shaper to the Shared shaper and Reverse shaper. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/5fab8a3bcd394f7d5a388d00ce8a8a4f1f947b236610d21c8086b8f087127666.jpg)


f. Configure the remaining options as required, then click OK. 

# Allow creation of ISDB objects with regional information

Geographic-based Internet Service Database (ISDB) objects allow users to define a country, region, and city. These objects can be used in firewall policies for more granular control over the location of the parent ISDB object. ISDB objects are now referenced in policies by name instead of ID. 

# To apply a location-based ISDB object to a policy in the GUI:

# 1. Create the ISDB object:

a. Go to Policy & Objects $>$ Internet Service Database and click Create New $>$ Geographic Based Internet Service. 

b. Configure the settings as required. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/0890e136bceeb667bf8ff14693dbed71bbef5c4dcb82ffb317c50a100f7458f3.jpg)


c. Click OK. 

2. View the IP ranges in the location-based internet service: 

a. Go to Policy & Objects $>$ Internet Service Database . 

b. In the table, hover over the object created in step 1 and click View/Edit Entries. The list of IPs is displayed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/873d6e78497226ff60680ed2aec4bd812ef22cb590850c83c564fbb7649de5fb.jpg)


c. Click Return. 

3. Add the ISDB object to a policy: 

a. Go to Policy & Objects $>$ Firewall Policy and create a new policy or edit an existing one. 

b. For Destination, select Internet Service from the dropdown list and select the ISDB object created in step 1. 

c. Configure the other settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/0766a8dcf644b827350afbcc08d24e1f171d7fb9a86df6481c9494143f703946.jpg)



d. Click OK.


# To apply a location-based ISDB object to a policy in the CLI:

# 1. Create the ISDB object:

```txt
config firewallinternet-service-name edit"test-location-isdb-1" set type location set internet-service-id 65536 set country-id 840 set region-id 283 set city-id 23352 next   
end 
```

# 2. View the IP ranges in the location-based internet service:

```txt
# diagnose internet-service id 65536 | grep "country(840) region(283) city(23352)"  
96.45.33.73-96.45.33.73 country(840) region(283) city(23352) blocklist(0x0) reputation(4),  
domain(5) popularity(0) botnet(0) proto(6) port(1-65535)  
96.45.33.73-96.45.33.73 country(840) region(283) city(23352) blocklist(0x0) reputation(4),  
domain(5) popularity(0) botnet(0) proto(17) port(1-65535)  
198.94.221.56-198.94.221.56 country(840) region(283) city(23352) blocklist(0x0) reputation(4),  
domain(5) popularity(4) botnet(0) proto(6) port(1-65535)  
198.94.221.56-198.94.221.56 country(840) region(283) city(23352) blocklist(0x0) reputation(4),  
domain(5) popularity(4) botnet(0) proto(17) port(1-65535) 
```

# 3. Add the ISDB object to a policy:

```tcl
config firewall policy  
edit 3  
set name "PC to Google"  
set srcintf "port2"  
set dstintf "port1" 
```

```tcl
set srcaddr "PC"  
set internet-service enable  
set internet-service-name "test-location-isdb-1"  
set action accept  
set schedule "always"  
set logtraffic all  
set logtraffic-start enable  
set auto-asic-offload disable  
set nat enable  
next  
end 
```

# Internet service customization

Internet Service Database (ISDB) entries can be tuned for their environments by adding custom ports and port ranges, as well as port mapping. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/85d030953233154d359a35d017a68957909abdde9b788bb7503075e6ece23a41.jpg)


If you are in multi-VDOM mode, Internet service customization can only occur at the Global level and not in a VDOM. See VDOM overview on page 3542 for more information. 

# To add a custom port range:

```txt
config firewall internet-service-addition edit 65646 set comment "Add custom port-range:tcp/8080-8090 into 65646" config entry edit 1 set protocol 6 config port-range edit 1 set start-port 8080 set end-port 8090 next end next end next end Warning:Configuration will only be applied after rebooting or using the 'execute internet-service refresh' command. 
```

# To verify that the change was applied:

```markdown
# diagnose internet-service info FG-traffic 6 8080 2.20.183.160  
Internet Service: 65646(Google.Gmail) 
```

# To configure additional port mapping:

```txt
config firewallinternet-service-add   
set match-port10   
set append-port20   
end   
Warning:Configurationwillonlybeappliedafterrebootingorusingthe'executeinternet-service refresh'command. 
```

# Look up IP address information from the Internet Service Database page

The IP Address Lookup button allows users to look up IP address information from the Internet Service Database and GeoIP Database. Returned IP address information includes the reverse IP address/domain lookup, location, reputation, and other internet service information. 

# To look up IP address information:

1. Go to Policy & Objects $>$ Internet Service Database. 

2. Click IP Address Lookup. The IP Address Lookup pane opens. 

3. In the IP Address Query field, enter the IP address and press Enter. 

Results of an IP address from the Internet Service Database: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/982b3a05c1cd2b804d8f5f4693fd156e2f5331eb4341350a48c7634ff7d37d78.jpg)


Results of an IP address from the GeoIP Database: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/81ed7aaad8d3da92da48e9ca7d0cedf5eefc3e598975cef36b7aa0af4713de18.jpg)


Results of an IPv6 address from the GeoIP Database: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/10382bfc7052412856ccbaa7f007051f75b73baf739a69e19878d5c4a229bff5.jpg)


4. Click Close. 

# Internet Service Database on-demand mode

Internet Service Database (ISDB) on-demand mode replaces the full-sized ISDB file with a much smaller file that is downloaded onto the flash drive. This file contains only the essential entries for Internet Services. When a service is used in a firewall policy, the FortiGate queries FortiGuard to download the IP addresses and stores them on the flash drive. The FortiGate also queries the local MAC Database (MADB) for corresponding MAC information. The content of the ISDB entries used in firewall policies persists through reboots. 

For FortiGate models that have 2GB of memory, it is recommended that the on-demand database be used. 

# To enable ISDB (FFDB) on-demand mode:

1. Configure the global setting: 

```txt
config system global set internet-service-database on-demand end 
```

All FFDB files are erased. 

2. Verify that there are no ISDB (FFDB) files: 

```txt
diagnose autoupdate versions | grep Internet -A 6   
Internet-service On-Demand Database   
Version:0.00000 
```

```txt
Contract Expiry Date: n/a  
Last Updated using manual update on Mon Jan 1 00:00:00 2001  
Last Update Attempt: n/a  
Result: Updates Installed 
```

Shortly after, the ISDB (FFDB) data structure is downloaded on the FortiGate. The following message appears in the debug messages: 

```txt
do_ffsr_update[1567]-Starting Update FFDB ondemand:(not final retry) 
```

3. Run diagnostics again to verify that the ISDB (FFDB) files are saved on the FortiGate flash drive: 

```txt
diagnose autoupdate versions | grep Internet -A 6   
Internet-service On-Demand Database   
Version: 7.02950   
Contract Expiry Date: n/a   
Last Updated using manual update on Fri Jan 6 06:45:00 2023   
Last Update Attempt: n/a   
Result: Updates Installed 
```

4. Since no services have been applied to a policy, the IP range and IP address values are blank in the the summary details. For example, check the summary details for ID 1245187, Fortinet DNS: 

```txt
diagnose internet-service id-summary 1245187   
Version:00007.02950   
Timestamp:202301060645   
Total number of IP ranges: 3085   
Number of Groups: 1   
Group(0), Singularity(90), Number of IP ranges(3085)   
Internet Service: 1245187(Fortinet-DNS)   
Number of IP ranges: 0   
Number of IP addresses: 0   
Singularity: 0   
Icon Id: 19   
Direction: dst   
Data source: isdb   
Country:   
Region:   
City: 
```

5. Apply the Fortinet DNS service in a firewall policy: 

```txt
config firewall policy  
edit 1  
set name "FDNS"  
set srcintf "port1"  
set dstintf "wan1"  
set action accept  
set srcaddr "all"  
set internet-service enable  
set internet-service-name "Fortinet-DNS" 
```

```txt
set schedule "always" set nat enable next end 
```

6. Verify the summary details again for ID 1245187 (Fortinet DNS). There is now data for the IP range and IP address values: 

```txt
# diagnose internet-service id-summary 1245187  
Version: 00007.02951  
Timestamp: 202301061144  
Total number of IP ranges: 3558  
Number of Groups: 2  
Group(0), Singularity(90), Number of IP ranges(3078)  
Group(1), Singularity(10), Number of IP ranges(480)  
Internet Service: 1245187(Fortinet-DNS)  
Number of IP ranges: 480  
Number of IP addresses: 55242  
Singularity: 10  
Icon Id: 19  
Direction: dst  
Data source: isdb  
Country: 12 32 36 40 56 124 158 170 203 222 250 276 320 332 344 356 360 372 380 392 458 484  
528 591 600 604 642 643 702 764 784 807 826 840  
Region: 55 132 159 169 251 261 283 444 501 509 529 565 596 634 697 709 721 742 744 758 776 860  
1002 1056 1073 1151 1180 1190 1195 1216 1264 1280 1283 1284 1287 1290 1315 1319 1348  
1363 1373 1380 1387  
1437 1457 1509 1536 1539 1660 1699 1740 1752 1776 1777 1826 1833 1874 1906 1965 2014  
2028 2039 2060 2063  
2147 2206 65535  
City: 615 679 818 1001 1106 1117 1180 1207 1330 1668 1986 2139 2812 2868 3380 3438 3485 3670  
4276 4588 4622 4904  
5334 5549 5654 5827 6322 6325 6330 6355 6652 7844 9055 10199 10333 11420 12930 13426  
13685 13769 14107 14813 15121  
15220 15507 15670 16347 16561 16564 16567 16631 17646 17746 17885 17975 17995 18071  
18476 19066 19285 20784 21065 21092 21136  
21146 21266 21337 21779 21993 22292 22414 22912 23352 23367 23487 23574 23635 23871  
23963 24076 24203 24298 24611 24955 25050  
25332 26854 27192 27350 28825 28866 65535 
```

# To verify MAC vendor information:

```txt
diagnose vendor-mac id 1   
Vendor MAC: 1(ASUS)   
Version: 0000100146   
Timestamp: 202301031100   
Number of MAC ranges: 85   
00:04:0f:00:00:00 - 00:04:0f:ff:ff:ff   
00:0c:6e:00:00:00 - 00:0c:6e:ff:ff:ff   
00:0e:a6:00:00:00 - 00:0e:a6:ff:ff:ff   
... 
```

# Troubleshooting

In on-demand mode, the ISDB will be updated automatically on schedule after a service is used in a firewall policy. However, to trigger an explicit download, use the following command: 

```txt
execute update-ffdb-on-demand 
```

To ensure ISDB can be updated, the following setting must be enabled: 

```txt
config system fortiguard set update-ffdb enable end 
```

To debug ISDB update issues in real-time, use the following real-time debugs: 

```txt
diagnose debug application update -1 # diagnose debug enable 
```

# Enabling the ISDB cache in the FortiOS kernel

A software ISDB cache can be enabled in the FortiOS kernel. This ISDB cache can be used to enhance lookup performance by circumventing the ISDB lookup penalty when revisiting the same resources. 

The ISDB cache can be enabled using the following command: 

```txt
config system settings set internet-service-database-cache {enable | disable} end 
```

# Example

In the following example, after enabling the software ISDB cache, traffic will be generated twice to the same resource. Since the ISDB cache is enabled, no new query will occur in the ISDB. Instead, the ISDB lookup in performed in the cache table. 

# To enable the software ISDB cache:

1. Enable the ISDB cache: 

```txt
config system settings set internet-service-database-cache enable end 
```

2. Create an ISDB firewall policy: 

```txt
config firewall policy edit1 set internet-service enable 
```

```batch
set internet-service-name "Google-DNS" "Google-Other" "Google-Web" set internet-service6 enable set internet-service6-name "Google-DNS" "Google-Other" "Google-Web" next end 
```

3. Generate traffic to access the resource which matches the ISDB ID in the firewall policy. 

4. Check the Internet Service cache lists: 

# diagnose firewalll internet-service-cache list   
List Internet Service (IPV4) Cache in Kernel:   
MAX_ISDB_CACHE_ENTRY_SIZE=1024 num_isdb_cache_entry=2 isdb_cache_hit_count $\equiv 0$ isdb_query_ count=2   
proto $= 6$ port $= 443$ IP $= 10.151.118.105$ id $= 1245185$ country_id $= 840$ region_id $= 283$ city_id $= 21065$ reputation $= 5$ insert_timestamp $= 4302579542$ cache_hit_count $= 0$ proto $= 6$ port $= 443$ IP $= 10.8.8.8$ id $= 65537$ country_id $= 840$ region_id $= 283$ city_id $= 15905$ reputation $= 5$ insert_timestamp $= 4302579760$ cache_hit_count $= 0$ # diagnose firewalll internet-service6-cache list   
List Internet Service (IPV6) Cache in Kernel:   
MAX_ISDB_CACHE_ENTRY_SIZE $= 1024$ num_isdb_cache_entry $= 1$ isdb_cache_hit_count $= 0$ isdb_query_ count $| = 1$ proto $= 6$ port $= 443$ IP $= 2600:140a:1000:196::b33$ id $= 7929993$ country_id $= 124$ region_id $= 65535$ city_ id $= 65535$ reputation $= 4$ insert_timestamp $= 4302580009$ cache_hit_count $= 0$ 

5. Generate traffic to access the same resource again. 

6. Check the Internet Service cache lists: 

# diagnose firewalll internet-service-cache list   
List Internet Service (IPV4) Cache in Kernel:   
MAX_ISDB_CACHE_ENTRY_SIZE=1024 num_isdb_cache_entry=2 isdb_cache_hit_count=1 isdb_query_ count=2   
proto=6 port=443 IP=10.151.118.105 id=1245185 country_id=840 region_id=283 city_id=21065   
reputation $=$ 5 insert_timestamp $= 4302579542$ cache_hit_count $= 0$ proto=6 port=443 IP=10.8.8.8 id=65537 country_id=840 region_id=283 city_id=15905 reputation $=$ 5 insert_timestamp $= 4302579760$ cache_hit_count $= 1$ # diagnose firewalll internet-service6-cache list   
List Internet Service (IPV6) Cache in Kernel:   
MAX_ISDB_CACHE_ENTRY_SIZE $= 1024$ num_isdb_cache_entry $= 1$ isdb_cache_hit_count $= 1$ isdb_query_ count $= 1$ proto $=$ 6 port $= 443$ IP $= 2600$ :140a:1000:196::b33 id $= 7929993$ country_id $= 124$ region_id $= 65535$ city_ id $= 65535$ reputation $= 4$ insert_timestamp $= 4302580009$ cache_hit_count $= 1$ 

The ISDB lookup is performed in the cache table so there is no new query in the full ISDB. 

# ISDB FQDN groups

ISDB Fully Qualified Domain Name (FQDN) groups are groups of well-known services like Amazon-AWS, Cisco-Webex, Google-Gmail, Microsoft-Update, and others that are comprised of various FDQNs that make up the service. 

For example, Microsoft-Microsoft.Update includes several FQDNs used for their updating service: 

l *.dsp.mp.microsoft.com 

l *.windowsupdate.com 

l windowsupdate.microsoft.com 

l *.update.microsoft.com 

l and others 

FortiGate can resolve these FDQN addresses to their respective IP addresses and groups. 

ISDB FQDN groups allow users to select well-known services as an FQDN group, as opposed to individual ISDB addresses that map directly to IP address and port entries. 

ISDB FQDN groups can be used in firewall policies and in security policies when FortiGate is in NGFW policybased mode. 

# Applying FQDN address groups within the ISDB in the GUI

The option to filter ISDB entries by FQDN group is available in the Policy & Objects $>$ Internet Service Database page. On the Internet Service tab, select Internet Service FQDN to view the list of FQDN entries. These address group entries can be applied to a policy in the GUI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/01d1fbf8dfccabc082254d481d60d39470f774928c56becd19f9460c97b3675d.jpg)


# To apply an ISDB FQDN group to a firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New or edit an existing policy. 

3. Assign the FQDN address group: 

a. Select the Source or Destination field. The Select Entries pane is displayed. 

b. Select Internet Service from the dropdown list. 

c. In the Internet Service FQDN section, select the FQDN address groups you would like to assign. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/f9b87aa6f22d837daa4ffba2940bfbdcff33126753f3d6bf34c2ea006a549798.jpg)


d. Click Close. 

4. Configure the other fields, as needed. 

5. Click OK. 

# To apply an ISDB FQDN group to an NGFW policy in the GUI:

1. Ensure policy-based NGFW mode is enabled. See NGFW policy on page 1712. 

2. Go to Policy & Objects $>$ Security Policy. 

3. Click Create New or edit an existing policy. 

4. Assign the FQDN address group: 

a. Select the Source or Destination field. The Select Entries pane is displayed. 

b. Select Internet Service from the dropdown list. 

c. In the Internet Service FQDN section, select the FQDN address groups you would like to assign. 

d. Click Close. 

5. Configure the other fields, as needed. 

6. Click OK. 

# Applying FQDN address groups within the ISDB in the CLI

FQDN address groups can be applied in the CLI. Likewise, the following diagnose commands identify predefined FQDNs: 

```txt
# diagnose fdb-fqdn group-list [<Built-in group name>]  
# diagnose fdb-fqdn group-get [<Built-in FQDN name>]  
# diagnose fdb-fqdn icon-get [<Built-in FQDN group name>] 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>ffdb-fqdn group-list</td><td>List all of the built-in ISDB FQDN groups.If the specific built-in FQDN name is appended to the end of the command, only that entry&#x27;s information is displayed. If the specific built-in FQDN name name is not defined, all entries in the current database will be listed.</td></tr><tr><td>ffdb-fqdn group-get</td><td>Determine which built-in FQDN group the given FQDN name belongs to.</td></tr><tr><td>ffdb-fqdn icon-get</td><td>Determine which icon ID the given FQDN group name belongs to.</td></tr></table>

# Example: firewall policy

In the following example, a predefined FQDN Internet service, g-BuiltIn-Microsoft-Microsoft.Update, is applied to a firewall policy. We will then review how the customer Internet service is loaded in the kernel and try to send packets to the FortiGate from the client to hit the policy. Finally, we will review the Internet service related fields in the traffic logs. 

# To apply an ISDB FQDN group to a firewall policy in the CLI:

1. Apply the built-in FQDN entry to the firewall policy: 

```txt
config firewall policy edit 1 set name "isdb-policy" set srcintf "port2" set dstintf "port1" set action accept set srcaddr "all" set internet-service enable set internet-service-fortiguard "FQDN-Microsoft-Microsoft.Update" set schedule "always" set logtraffic all set auto-asic-offload disable set nat enable next end 
```

2. Review how the built-in FQDN entry is loaded into the kernel: 

```txt
# diagnose firewall iprobe list 100004 | grep -A 16 index=1  
policy index=1 uuididx=8207 action=accept  
flag (8050109): log redir nat master use_src pol.stats  
flag2 (6200): no ASIC log_fail resolve_sso  
flag3 (a0): link-local best-route  
flag4 (200): port-preserve  
schedule(always)  
cos_fwd=255 cos_rev=255  
group=00100004 av=00004e20 au=0000000 split=00000000  
host=0 chk_client_info=0x0 app_list=0 ips_view=0 
```

```txt
misc=0  
zone(1): 8 -> zone(1): 7  
source(1): 0.0.0.0-255.255.255.255, uuididx=8050,  
dest(1): 0.0.0.0-255.255.255.255, uuididx=8050,  
service(1):  
[0:0x0:0/(0,65535)-(0,65535)] flags:0 helper:auto  
internet service(1): FQDN-Microsoft-Microsoft.Update(4278190087,0,0,0) 
```

3. Review the FQDN domain name and corresponding IP address information contained in the built-in FQDN entry are listed. The resolution of these domain names comes from the DNS server set by the FortiGate. 

# diagnose firewall internet-service-fortiguard list   
List internet service in kernel(fortiguard):   
name $\equiv$ FQDN-Microsoft-Microsoft.Update id $= 4278190087$ reputation $= 3$ Unverified site. singularity $= 0$ flags $\coloneqq 0x0$ protocol $= 0$ fqdn=(9): devicelistenerprod.microsoft.com ID(26)ADDR(4.255.252.37) *.download.microsoft.com ID(42) *.update.microsoft.com ID(79) *.dsp.mp.microsoft.com ID(83) ntservicepack.microsoft.com ID(147) ADDR(132.196.74.18) windowsupdate.microsoft.com ID(210) ADDR(20.72.235.82) wstat.windows.com ID(216) *.windowsupdate.com ID(241) *.delivery.mp.microsoft.com ID(339)   
dynamic $= (0)$ .. 

4. Send packets from the client to the FQDN domain windowsupdate.microsoft.com, which is one of the FQDN domains included in FQDN-Microsoft-Microsoft.Update. The traffic will hit and be forwarded by the firewall policy. 

```ini
1: date=2025-06-16 time=12:30:24 eventtime=1729107023938309279 tz=-0700" logid="000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.41
srcport=46900 srcintf="port2" srcintfrole="undefined" dstip=20.72.235.82 dstport=443
dstintf="port1" dstintfrole="undefined" srcuuid="5cfbeb4e-b05e-51ee-233c-5026f6bf6d00"
srccountry="Reserved" dstcountry="United States" dstreputation=3 sessionid=1243 proto=6
action="close" policyid=1 policytype="policy" poluuid="ea3d8560-ea62-51ee-fa88-
20dfc247a38c" policymname="isdb-policy" distinetsvc="FQDN-Microsoft-Microsoft.Update"
service="FQDN-Microsoft-Microsoft.Update" trandisp="snat" transip=172.16.200.6 transport=46900
appcat="unscanned" duration=2 sentbyte=1623 rcvbyte=5268
sentpkt=16 rcvdpkt=13 
```

# Example: NGFW policy

# To apply an ISDB FQDN group to an NGFW policy:

1. Ensure policy-based NGFW mode is enabled. See NGFW policy on page 1712. 

2. Apply the built-in FQDN entry to a security policy in NGFW policy-based mode: 

```txt
config firewall security-policy edit 100 set uuid 4473436c-9b01-51f0-eea3-44af202bf3a1 set srcintf "port3" set dstintf "port1" set srcaddr "all" set internet-service enable set internet-service-fortiguard "FQDN-Microsoft-Microsoft.Update" set action accept set schedule "always" set logtraffic all next end 
```

3. Send packets from the client to the FQDN domain windowsupdate.microsoft.com (IP address 128.85.102.70), which is one of the FQDN domains included in FQDN-Microsoft-Microsoft.Update. The traffic is affected, and FortiGate forwards the traffic according to the security policy. 

```ini
1: date=2025-09-26 time=10:54:25 eventtime=1758909265590012214 tz=-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 identifier=987
srcintf="port3" srcintfrole="undefined" dstip=128.85.102.70 dstintf="port1"
dstintfrole="undefined" srccountry="Reserved" dstinetsvc="FQDN-Microsoft-Microsoft.Update"
dstcountry="United States" dstregion="Washington" dstcity="Quincy" sessionid=10391 proto=1
action="accept" policyid=100 policytype="security-policy" poluuid="4473436c-9b01-51f0-eea3-44af202bf3a1" centralnatid=1 service="FQDN-Microsoft-Microsoft.Update" trandisp="snat"
transip=172.16.200.68 appid=24466 app="Ping" appcat="Network和服务" apprisk="elevated"
duration=119 sentbyte=4956 rcvbyte=0 sentpkt=59 rcvdpkt=0 srchwvendor="Fortinet"
devtype="Router" srcfamily="FortiGate" osname="FortiOS" srchwversion="200F"
mastersrcmac="d4:76:a0:03:23:38" srcmac="d4:76:a0:03:23:38" srcserver=0 dstdevtype="Unknown"
dstosname="Unknown" masterdstmac="90:6c:ac:c2:75:cb" dstmac="90:6c:ac:c2:75:cb" dstserver=0
```

# Security Profiles

This section contains information about configuring FortiGate security features, including: 

l Inspection modes on page 2037 

l AI protection on page 2049 

l Antivirus on page 2065 

l Web filter on page 2138 

l Video filter on page 2200 

l DNS filter on page 2214 

l Application control on page 2257 

l Inline CASB examples on page 2278 

l Intrusion prevention on page 2305 

l File filter on page 2346 

l Email filter on page 2355 

l VoIP solutions on page 2373 

l ICAP on page 2408 

l Web application firewall on page 2425 

l Data loss prevention on page 2427 

l Virtual patching on page 2501 

l SSL & SSH Inspection on page 2516 

l Custom signatures on page 2548 

l Overrides on page 2559 

l IP ban on page 2574 

l Profile groups on page 2580 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/00df4d382822893594f05c05b2abd08948c2809a86fcf09388c48cdc2b1d0a66.jpg)


If you are unable to view a security profile feature, go to System $>$ Feature Visibility to enable it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/797ffe495857b0af9f5c880a5850f60e9c6921e84ee30fc2519ff2ace34471e2.jpg)


Some profiles and features are not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 and Proxy-based inspection for email protocols supported on models with 2 GB RAM NEW on page 2042 for details. 

# Inspection modes

FortiOS supports flow-based and proxy-based inspection in firewall policies. You can select the inspection mode when configuring a policy. 

Flow-based inspection takes a snapshot of content packets and uses pattern matching to identify security threats in the content. 

Proxy-based inspection reconstructs content that passes through the FortiGate and inspects the content for security threats. 

Certain security profiles allows users to display flow-based or proxy-based feature sets. 

This following topics provide information about inspection modes for various security profile features: 

l Flow mode inspection (default mode) on page 2037 

l Proxy mode inspection on page 2037 

l Inspection mode feature comparison on page 2038 

See also Proxy-based inspection for email protocols supported on models with 2 GB RAM NEW on page 2042. 

# Flow mode inspection (default mode)

When a firewall policy's inspection mode is set to flow, traffic flowing through the policy will not be buffered by the FortiGate. Unlike proxy mode, the content payload passing through the policy will be inspected on a packet by packet basis with the very last packet held by the FortiGate until the scan returns a verdict. If a violation is detected in the traffic, a reset packet is issued to the receiver, which terminates the connection and prevents the payload from being sent successfully. 

Flow-based inspection identifies and blocks security threats in real time as they are identified. All applicable flow-based security modules are applied simultaneously in one single pass, using Direct Filter Approach (DFA) pattern matching to identify possible attacks or threats. Pattern matching is offloaded and accelerated by CP8 or CP9 processors. 

Flow-based inspection typically requires lower processing resources than proxy-based inspection and does not change packets, unless a threat is found and packets are blocked. Flow-based inspection is selected by default on new firewall policies. It is the recommended inspection mode, unless proxy-specific features are required. For more information, see Inspection mode feature comparison on page 2038. 

# Proxy mode inspection

When a firewall policy’s inspection mode is set to proxy, traffic flowing through the policy will be buffered by the FortiGate for inspection. This means that the packets for a file, email message, or web page will be held by the FortiGate until the entire payload is inspected for violations (virus, spam, or malicious web links). After FortiOS finishes the inspection, the payload is either released to the destination (if the traffic is clean) or dropped and replaced with a replacement message (if the traffic contains violations). 

To optimize inspection, the policy can be configured to block or ignore files or messages that exceed a certain size. To prevent the receiving end user from timing out, you can apply client comforting. This allows small portions of the payload to be sent while it is undergoing inspection. 

In proxy-based antivirus scanning, certain techniques are used to streamline scanning with either inprocess or stream-based scanning. For more information, see Proxy mode stream-based scanning on page 2085. 

Proxy mode provides some security profile capabilities that are not available to flow-based scanning: 

l Video Filter 

l Inline CASB 

l Web Application Firewall (WAF) 

l Content Disarm and Reconstruction (CDR) 

l Web quota 

l Sandbox Inline Scanning 

For a complete list, see Inspection mode feature comparison on page 2038. 

Some features are exclusively proxy-based: 

l SSL Offloading 

l Explicit Web Proxy 

l ZTNA 

Verify the capabilities that you need when deciding to use proxy-based or flow-based policy. Applying the same type of scan mode in all your policies also helps optimize your performance. 

FortiOS supports the Zstandard (ZSTD) compression algorithm for web content. FortiOS can use proxybased policies to decode ZSTD-encoded web content, scan it, and forward the web content to a browser. Then the web content can be passed to the user or blocked from the user based on UTM profile settings, ensuring a seamless and secure browsing experience. 

Most proxy features are not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 and Proxy-based inspection for email protocols supported on models with 2 GB RAM NEW on page 2042. 

# Inspection mode feature comparison

The following table shows which UTM profile can be configured on a flow mode or proxy mode inspection policy. 

Some UTM profiles are hidden in the GUI and can only be configured using the CLI. To configure profiles in a firewall policy in CLI, enable the utm-status setting. 

Some profiles might have feature differences between flow-based and proxy-based Inspection. From the GUI and CLI, you can set the Feature set option to be Flow-based or Proxy-based to display only the settings for that mode. 

Some profiles and features are not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for the list of models. See also Proxybased inspection for email protocols supported on models with 2 GB RAM NEW on page 2042. 

<table><tr><td rowspan="2">UTM Profile</td><td colspan="2">Flow Mode Inspection Policy</td><td colspan="2">Proxy Mode Inspection Policy</td><td rowspan="2">Feature set option</td></tr><tr><td>GUI</td><td>CLI</td><td>GUI</td><td>CLI</td></tr><tr><td>AntiVirus**</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>GUI/CLI</td></tr><tr><td>Web Filter**</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>GUI/CLI</td></tr><tr><td>Video Filter*</td><td>No</td><td>No</td><td>Yes</td><td>Yes</td><td>N/A</td></tr><tr><td>DNS Filter***</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>N/A</td></tr><tr><td>Application Control</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>N/A</td></tr><tr><td>Inline CASB*</td><td>No</td><td>No</td><td>Yes</td><td>Yes</td><td>N/A</td></tr><tr><td>Intrusion Prevention System</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>N/A</td></tr><tr><td>File Filter**</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>GUI/CLI</td></tr><tr><td>Email Filter**</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>GUI/CLI</td></tr><tr><td>VoIP</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>N/A</td></tr><tr><td>ICAP*</td><td>No</td><td>No</td><td>Yes</td><td>Yes</td><td>N/A</td></tr><tr><td>Web Application Firewall*</td><td>No</td><td>No</td><td>Yes</td><td>Yes</td><td>N/A</td></tr><tr><td>Data Loss Prevention**</td><td>No</td><td>Yes</td><td>Yes</td><td>Yes</td><td>CLI</td></tr><tr><td>Virtual Patching</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>N/A</td></tr><tr><td>SSL/SSH Inspection</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>N/A</td></tr><tr><td>SSH Filter*</td><td>No</td><td>No</td><td>No</td><td>Yes</td><td>N/A</td></tr></table>


* Proxy-only UTM profiles are not supported on FortiGate models with 2 GB RAM or less. 



** Feature set option is not available on FortiGate models with 2 GB RAM or less. Profile only supports flow mode. 



*** The transparent conditional DNS forwarder feature only works with a proxy-based firewall policy. The feature uses DNS filters with transparent-dns-database enabled and is not available on FortiGate models with 2 GB RAM or less. 


The following sections outline differences between flow-based and proxy-based inspection for a security profile. 

# Feature comparison between Antivirus inspection modes

The following table indicates which Antivirus features are supported by their designated scan modes. 

<table><tr><td>Part1</td><td>Replacement Message</td><td>Content Disarm</td><td>Mobile Malware</td><td>Virus Outbreak</td><td>Sandbox Post-Transfer Scanning</td><td>Sandbox Inline Scanning</td><td>NAC Quarantine</td></tr><tr><td>Proxy (2)</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>Flow</td><td>Yes (1)</td><td>No</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr></table>

1. IPS Engine caches the URL and a replacement message is presented after the second attempt. 

2. Not available on FortiGate models with 2 GB RAM or less, except when the firewall policy inspects email protocols SMTP(s), POP3(s), IMAP(s), and NNTP. 

<table><tr><td>Part 2</td><td>Archive Blocking</td><td>Emulator</td><td>Client Comforting</td><td>Infection Quarantine</td><td>Heuristics</td><td>Treat EXE as Virus</td></tr><tr><td>Proxy (3)</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes (1)</td><td>Yes</td><td>Yes (2)</td></tr><tr><td>Flow</td><td>Yes</td><td>Yes</td><td>No</td><td>Yes (1)</td><td>Yes</td><td>Yes (2)</td></tr></table>

1. Only available on FortiGate models with HDD or when FortiAnalyzer or FortiGate Cloud is connected and enabled. 

2. Only applies to inspection on IMAP, POP3, SMTP, and MAPI protocols. 

3. Not available on FortiGate models with 2 GB RAM or less, except when the firewall policy inspects email protocols SMTP(s), POP3(s), IMAP(s), and NNTP. 

<table><tr><td>Part 3</td><td>External Blocklist</td><td>EMS External Feed</td><td>AI/ML Based Detection</td><td>FortiNDR Inline Detection</td></tr><tr><td>Proxy (1)</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>Flow</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td></tr></table>

1. Not available on FortiGate models with 2 GB RAM or less, except when the firewall policy inspects email protocols SMTP(s), POP3(s), IMAP(s), and NNTP. 

# Feature comparison between Web Filter inspection modes

The following table indicates which Web Filter features are supported by their designated inspection modes. 

<table><tr><td></td><td>FortiGuard Category-Based Filter</td><td>Category Usage Quota</td><td>Override Restricted Categories</td><td>Search Engines</td><td>Static URL Filter</td><td>Rating Option</td><td>Proxy Option</td><td>Web Profile Override</td></tr><tr><td>Proxy (4)</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>Flow</td><td>Yes (1)</td><td>No</td><td>Yes (2)</td><td>Yes</td><td>Yes (5)</td><td>Yes</td><td>Limited (3)</td><td>No</td></tr></table>

1. Local Category and Remote Category filters do not support the warning and authenticate actions. 

2. Local Category and Remote Category filters cannot be overridden. 

3. Only HTTP POST Action and Remove Cookies are supported. 

4. Not available on FortiGate models with 2 GB RAM or less. 

5. File filter is not supported. See Configuring web filter to exempt URLs from other security profiles on page 2197. 

# Feature comparison between Email Filter inspection modes

The following tables indicate which Email Filters are supported by the specified inspection modes for local filtering and FortiGuard-assisted filtering. 

<table><tr><td>Local Filtering</td><td>Banned Word Check</td><td>Block/Allow List</td><td>HELO/ EHLO DNS Check</td><td>Return Address DNS Check</td><td>DNSBL/ ORBL Check</td><td>MIME Header Check</td></tr><tr><td>Proxy</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>Flow</td><td>Yes</td><td>Yes</td><td>No</td><td>No</td><td>No</td><td>Yes</td></tr></table>

<table><tr><td>FortiGuard-Assisted Filtering</td><td>Phishing URL Check</td><td>Anti-Spam IP Check</td><td>Submit Spam to FortiGuard</td><td>Spam Email Checksum Check</td><td>Spam URL Check</td></tr><tr><td>Proxy</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>Flow</td><td>No</td><td>No</td><td>No</td><td>No</td><td>No</td></tr></table>

# Feature comparison between DLP inspection modes

The following table indicates which DLP filters are supported by their designated inspection modes. 

<table><tr><td></td><td>Credit Card Filter</td><td>SSN Filter</td><td>Regex Filter</td><td>File-Type Filter</td><td>File-Pattern Filter</td><td>Fingerprint Filter</td><td>Watermark k Filter</td><td>Encrypted Filter</td><td>File-Size Filter</td></tr><tr><td>Proxy (2)</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>Flow</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td><td>No</td><td>Yes</td><td>Yes (1)</td></tr></table>

1. File-size filtering only works if file size is present in the protocol exchange. 

2. Not available on FortiGate models with 2 GB RAM or less, except when the firewall policy inspects email protocols SMTP(s), POP3(s), IMAP(s), and NNTP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/089652b3336152654efa24ee7c588114ef9b0010378ff7bcb11d32da8c2d0252.jpg)


Inspection of SMBv3 multichannel is not supported. To inspect SMBv3 traffic, it is advisable to disable multichannel support first. See the vendor specific documentation for more information on disabling multichannel support. 

# Proxy-based inspection for email protocols supported on models with 2 GB RAM NEW

Previously in FortiOS 7.4.4, proxy-related features were disabled on FortiGate models with 2 GB RAM or less. See Proxy-related features no longer supported on FortiGate 2 GB RAM models for more information. 

FortiOS 7.6.5 and later supports proxy-based inspection for email protocols on FortiGate models with 2 GB RAM for the following services: 

l SMTP(s) 

l POP3(s) 

l IMAP(s) 

l NNTP 

Firewall policies support proxy-based inspection mode when you select one or more of the supported services in a firewall policy. 

When configuring a firewall policy in the GUI, a warning is displayed when the selected services, protocol options, and SSL inspection profile contain non-mail protocols. Therefore, at least one of the services, protocol options, and SSL inspection profile must contain strictly mail protocols. 

Even if you select a non-mail protocol as a service and FortiOS allows the configuration, traffic hitting the policy for the non-mail protocol is dropped. Therefore, it is recommended to define only the mail protocols that you want to inspect in the proxy-based inspection policy under the services field. 

Furthermore, the following proxy-based UTM profiles are not supported in either proxy-based or flowbased policies: 

• casb-profile 

• waf-profile 

• videofilter-profile 

• icap-profile 

• ssh-filter-profile 

The following profiles are not supported in proxy-based policies, but are supported in flow-based policies: 

• dnsfilter-profile 

• webfilter-profile 

• voip-profile 

Other UTM profiles, such as AV, IPS, application control, file filter, DLP, and so on have no restrictions. 

Finally, if inspect-all is enabled in an SSL inspection profile, then the profile cannot be used in a proxybased firewall policy. 

These changes impact the FortiGate/FortiWiFi 40F, 60E, 60F, 80E, and 90E series of devices and their variants and FortiGate-Rugged 60F (2 GB versions only). 

The following screen shot shows a firewall policy correctly configured with email/NNTP services, proxybased inspection mode, and a proxy UTM profile: 

l Service is set to SMTP_POP3_IMAP_NNTP. 

l Inspection mode is set to Proxy-based. 

l Protocol Options is set to the default profile. 

l Under Security Profiles, AntiVirus is enabled, and the av profile is selected. 

l SSL Inspection is set to the deep-inspection profile. 

Conclusion: Because the Service defined contains only mail protocols, this configuration is accepted. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/cf886085752b83296c05fb0be8bb0a7ba32645ebefa47a81efb9e5ae94f3f789.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/5f2d6901e9cf89d25571639b2c54a8bd103a8af1eacb90c93dcbf5a66648d33b.jpg)


The following GUI example shows the warning message that displays with an unsupported firewall policy configuration: 

l Service is set to ALL. 

The ALL setting includes ports, such as 80 and 443, that are used for protocols other than the supported email protocols of SMTP, POP3, IMAP, and NNTP. 

l Inspection mode is set to Proxy-based. 

l Protocol Options is set to the default-clone profile, which inspects HTTP. 

l Under Security Profiles, AntiVirus is enabled, and the av profile is selected. 

l SSL Inspection is set to the deep-inspection-clone profile, which inspects HTTP. 

Conclusion: Between the Service selected, the Protocol Options, and SSL Inspection profile, all three include inspection on non-mail protocols. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/0fde530e2496d4d997b456e54d3e3f651d999be64b034e92a6f133a81b2fa9af.jpg)


# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/97bd2fdb621798d55a9f4821a4098194c540d90a8f506f3194cb9a4ee01af7ed.jpg)


In this example, a firewall policy is configured to scan email traffic sent from an email client through FortiGate to an email server. The firewall policy is configured with a proxy-based inspection mode and mail services and profiles. The FortiGate 61F has less than 2 GB RAM. 

# To configure a firewall policy:

1. Configure the service to include mail protocols in the TCP port range: 

```txt
config firewallservicecustom edit"SMTP_POP3_IMAP_NNTP" set uuid 8fa0520e-afcd-51f0-ecf3-f5bc0e446b3b set category "General" set tcp-portrange25110143119465995993 next   
end 
```

2. Configure the protocol profile: 

```txt
config firewallprofile-protocol-optionsedit"defaultClone"setcomment"All default services."confighttpset ports80808080 
```

```tcl
unset post-lang
end
config ftp
    set ports 21
    set options splice
end
config imap
    set ports 143
    set options fragmail
end
config pop3
    set ports 110
    set options fragmail
end
config smtp
    set ports 25
    set options fragmail splice
end
config nntp
    set ports 119
    set options splice
end
config dns
    set ports 53
end
config cifs
    set ports 445
    unset options
end
next 
```

3. Configure an SSL inspection profile: 

This example uses the default deep-inspection-clone profile. 

```tcl
config firewall SSL-ssh-profile  
edit "deep-inspectionClone"  
set comment "Read-only deep inspection profile."  
config https  
set ports 443  
set status deep-inspection  
end  
config ftps  
set ports 990  
set status deep-inspection  
end  
config imags  
set ports 993  
set status deep-inspection  
end  
config pop3s  
set ports 995 
```

```txt
set status deep-inspection end config smtps set ports 465 set status deep-inspection end config dot set status disable end set ssl-exemption-log enable set ssl-server-cert-log enable set ssl-handshake-log enable next end 
```

4. Configure an antivirus profile with proxy-only feature and content-disarm: 

```tcl
config antivirus profile
edit "av"
set feature-set proxy
config http
set av-scan block
end
config ftp
set av-scan block
end
config imag
set av-scan block
end
config pop3
set av-scan block
end
config smtp
set av-scan block
end
config content-disarm
set analytics-suspicious disable
end
next 
```

5. Configure the firewall policy: 

```tcl
config firewall policy  
edit 1  
set name "1"  
set uuid a85736ea-79dd-51ef-103d-0791ae4d6152  
set srcintf "internal"  
set dstintf "wan1"  
set action accept  
set srcaddr "all"  
set dstaddr "all" 
```

```txt
set schedule "always"  
set service "SMTP_POP3_IMAP_NNTP"  
set utm-status enable  
set inspection-mode proxy  
set profile-protocol-options "default-clone"  
set ssl-ssh-profile "deep-inspection-clone"  
set av-profile "av"  
set logtraffic all  
set nat enable  
next  
end 
```

When email traffic of SMTP(s), POP3(s), or IMAP(s) contains a virus and is sent through the firewall policy, the antivirus profile blocks the traffic. Following are examples of the generated utm-av logs for SMTP(s), POP3(s), and IMAP(s): 

l SMTP(s): 

```txt
3: date=2025-10-23 time=12:21:34 eventtime=1761178894206730660 tz="+1200" logid="0211008194"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="a85736ea-79dd-51ef-103d-0791ae4d6152" policytype="policy" msg="MIME data detected to
have a virus and blocked by Antivirus." action="blocked" service="SMTPS" sessionid=849
srcip=10.1.100.11 dstip=172.16.200.44 srcport=52746 dstport=465 srccountry="Reserved"
dstcountry="Reserved" srcintf="internal" srcintfrole="lan" dstintf="wan1" dstintfrole="wan"
srcuuid="427663be-79dd-51ef-b8ee-20c97371a015" dstuuid="427663be-79dd-51ef-b8ee-20c97371a015"
proto=6 direction="outgoing" filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_
TEST_FILE" virucat="Virus" dtype="av-engine" itype="infected"
ref="https://fortiguard.com/encyclopedia/virus/2172" virusid=2172 profile="av"
from="pc1smtp@kunal.com" to="pc4@kunal.com" sender="pc4user2@qa.fortinet.com"
recipient="pc4user1@qa.fortinet.com" messageid=<46095C0D.5000203@kunal.com>" 
subject="attachment with eicar.com" attachment="yes"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticsssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

l POP3(s): 

```batch
2: date=2025-10-23 time=12:21:48 eventtime=1761178908394447280 tz="+1200" logid="0211008194"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="a85736ea-79dd-51ef-103d-0791ae4d6152" policytype="policy" msg="MIME data detected to
have a virus and blocked by Antivirus." action="attachment-removed" service="POP3S"
sessionid=850 srcip=10.1.100.11 dstip=172.16.200.44 srcport=40020 dstport=995
srccountry="Reserved" dstcountry="Reserved" srcintf="internal" srcintfrole="lan"
dstintf="wan1" dstintfrole="wan" srcuuid="427663be-79dd-51ef-b8ee-20c97371a015"
dstuuid="427663be-79dd-51ef-b8ee-20c97371a015" proto=6 direction="incoming"
filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" viruscat="Virus"
dtype="av-engine" itype="infected" ref="https://fortiguard.com/encyclopedia/virus/2172"
virucid=2172 profile="av" from="test1@qa.fortinet.com" to="test1@qa.fortinet.com"
recipient="pc4user2" messageid=<1426193044.8910.11.camel@nan-desktop>" subject="eicar file"
attachment="yes"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

l IMAP(s): 

```txt
1: date=2025-10-23 time=12:22:04 eventtime=1761178923814916760 tz="+1200" logid="0211008194"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="a85736ea-79dd-51ef-103d-0791ae4d6152" policytype="policy" msg="MIME data detected to have a virus and blocked by Antivirus." action="attachment-removed" service="IMAPS"
sessionid=854 srcip=10.1.100.11 dstip=172.16.200.44 srcport=45458 dstport=993
srccountry="Reserved" dstcountry="Reserved" srcintf="internal" srcintfrole="lan"
dstintf="wan1" dstintfrole="wan" srcuuid="427663be-79dd-51ef-b8ee-20c97371a015"
dstuuid="427663be-79dd-51ef-b8ee-20c97371a015" proto=6 direction="incoming"
filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" viruscat="Virus"
dtype="av-engine" itype="infected" ref="https://fortiguard.com/encyclopedia/virus/2172"
virucid=2172 profile="av" from="test1@qa.fortinet.com" to="test1@qa.fortinet.com"
recipient="pc4user2" messageid=<1426193044.8910.11.camel@nan-desktop>" subject="eicar file"
attachment="yes"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticsssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

# AI protection

Artificial Intelligence (AI) is rapidly transforming business operations, cybersecurity, and digital infrastructure. Among its most prominent forms are Large Language Models (LLMs), such as GPT, which are a type of Generative AI (GenAI) widely used in chatbot applications, such as ChatGPT, DeepSeek, and others. As these chatbots become more common in corporate environments, new risks emerge. AI applications, including but not limited to chatbots, can inadvertently expose sensitive data. For instance, an employee might paste a confidential email into a chatbot to generate a customized reply, potentially exposing sensitive information. 

Securing GenAI has become critical in this evolving landscape. FortiGate offers several methods to restrict or block access to GenAI tools, helping prevent data leaks and protect company information. 

The following table outlines the techniques and highlights scenarios where each method may be most effective. 

<table><tr><td>Technique</td><td>Description</td></tr><tr><td>Web filter</td><td>Using a web filter profile with the FortiGuard Artificial Intelligence Technology category enables users to monitor and block access to sites in this category by matching the requested URL against FortiGuard's classification. See Protecting GenAI access using web filter on page 2050 for more information.</td></tr><tr><td>Application control</td><td>Using an application control profile with the Generative AI category enables users to monitor and block access to sites in this category by matching traffic patterns against FortiGuard's Generative AI signatures. This approach goes beyond URL matching by employing deep packet inspection to identify and control application-level traffic, offering enhanced visibility and insight into AI-related activities.See Protecting GenAI access using application control on page 2052 for more information.</td></tr><tr><td>Data Loss Prevention (DLP)</td><td>Using a DLP profile, administrators can block access to LLM applications when specific keywords are detected in user prompts. This technique uses keyword matching and FQDN filtering to prevent sensitive or restricted data from being sent to external AI services. This is particularly useful for enforcing compliance and protecting intellectual property. 
See Protecting GenAI Access using DLP on page 2057 for more information.</td></tr></table>

# Protecting GenAI access using web filter

By leveraging FortiGuard’s Artificial Intelligence Technology category within a web filter profile, organizations can proactively restrict access to sites offering AI-related solutions, insights, and resources. This capability is particularly valuable for enterprises aiming to mitigate risks associated with unauthorized AI tool usage. 

To confirm that the URL of the LLM application that you need to block is in the Artificial Intelligence Technology category, the URL category can be verified using the FortiGuard Web Filter Lookup. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/f5f95146f4ba501a94f59b57e2b44dce1c1c5155e6277b3e2da021e04facb25c.jpg)


The Artificial intelligence technology FortiGuard category has been added as category 100 in the CLI. 

This topic includes examples that incorporate several web filter use cases: 

l Example 1: block access to Artificial Intelligence Technology category on page 2050 

# Example 1: block access to Artificial Intelligence Technology category

In this example, access to all websites classified under the Artificial Intelligence Technology category is blocked using a web filter profile 

# To configure a web filter profile to block the AI category in the GUI:

1. Go to Security Profiles $>$ Web Filter and click Create New. 

2. Enter a name for the web filter profile. 

3. In the category table, locate the General Interest - Business section. Select the Artificial Intelligence Technology, and set the Action to Block. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/8dce74bf879bc2f09d587e12ff3a7fc9b6326fbcd6505265cd4be72d2de83704.jpg)


4. Configure the remaining settings as needed. 

5. Click OK. 


To configure a web filter profile to block the AI category in the CLI:


```tcl
config webfilter profile  
edit "webfilter"  
set feature-set proxy  
config ftgd-wf  
unset options  
config filters  
edit 100  
set category 100  
set action block  
next  
end  
end  
set log-allurl enable  
next 
```

# To verify that the categories are blocked:

1. Apply the web filter profile in a firewall policy. 

2. On a device that is connected through the FortiGate and uses the policy, visit the following test URL for the category: 

a. https://wfurltest.fortiguard.com/wftest/100.html The browser displays a replacement message that the URL is blocked based on the FortiGuard category. 

l Artificial intelligence technology: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/0e69cb9a08a27bd023e56210e4117ff92785e1bf452e48c262cbf65e30deae81.jpg)


# To verify the web filter logs:

1. In the GUI, go to Log & Report $>$ Security Events and click Web Filter. 

2. In the CLI, enter the following: 

```txt
2: date=2023-07-12 time=10:39:13 eventtime=1689183553021358734 tz=-0700" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1
poluuid="996b0a68-2055-51ee-b841-2b3f373c9b37" policytype="policy" sessionid=3255
srcip=10.1.100.31 srcport=35102 srccountry="Reserved" srcinf="port2" srcintfrole="undefined"
srcuuid="124f368a-2055-51ee-c7d6-857ab36dd6cb" dstip=154.52.5.202 dstport=443
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="124f368a-2055-
51ee-c7d6-857ab36dd6cb" proto=6 httpmethod="GET" service="HTTPS"
hostname="wfurltest.fortiguard.com" agent="curl/7.68.0" profile="webfilter" action="blocked"
reqtype="direct" url="https://wfurltest.fortiguard.com/wftest/100.html" sentbyte=849
rcvbyte=3633 direction="outgoing" msg="URL belongs to a denied category in policy"
ratemethod="domain" cat=100 catdesc="Artificial Intelligence Technology" 
```

# Protecting GenAI access using application control

By leveraging FortiGuard’s GenAI application category within security profiles, organizations can monitor and manage AI-related activities, such as ChatGPT usage, ensuring compliance and reducing risk. 

This technique offers visibility and insight to AI-related activities with deep packet inspection enabled. Following is a table of log fields available in the CLI and GUI for generative AI monitoring: 

<table><tr><td>CLI log field</td><td>GUI log field</td></tr><tr><td>aiuser</td><td>AI User</td></tr><tr><td>model</td><td>Model</td></tr><tr><td>d蜷geo</td><td>Data Center&#x27;s Geographical Location</td></tr><tr><td>usecase</td><td>Use Case</td></tr><tr><td>prompt</td><td>Prompt</td></tr><tr><td>cloudgenai</td><td>Generate AI Application</td></tr></table>

The following FortiView widgets are available to support real-time monitoring of AI traffic: 

l AI Applications: Displays top traffic sessions aggregated by AI application, including details such as Risk, AI model, Sessions, and more. Selecting Drill Down on an application reveals specific insights like Users, Use Cases, and Data Center Locations. 

l AI Use Cases: Categorizes AI activity based on business or operational context, showing top traffic sessions by use case along with related Application, Sessions, and other metrics. Drill Down provides further details such as Users, Applications, and Data Center Locations. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/8f241a65930d120662f45983658a0b919befa34cd6916dd133fdde16696b45d9.jpg)


These widgets provide security teams with actionable insights and help enforce governance over AI usage within the network. 

# To add the FortiView AI widgets to the Dashboard:

1. Go to Dashboard $>$ Status. 

2. Click Add Widget. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/24e16d260bec1fe1408909be95a62b2b550d024bb0c2b4edcd55c2c5ad9ba9c5.jpg)


3. Select FortiView AI Applications. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/7841b913f71d9aee3bd1cc39352e60163173174dbcdc67ad018da205b36cb82e.jpg)


4. Configure the widget. 

5. Click OK. The widget will be added to the Dashboard. 

6. Repeat the configuration steps for FortiView AI Use Cases. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/d15ba11f32f4162b7ed29e8b2bb32c3cea88873e13ed931a0da2c2be14c9479d.jpg)


7. Click OK. The widget will be added to the Dashboard. 

8. Click Close. 

# To review the generative AI database:

```txt
# diagnose autoupdate versions | grep -A 6 GenAI
GenAI Application Definitions
Version: 33.00033 signed
Contract Expiry Date: Thu Jan 3 2030
Last Updated using scheduled update on Tue Jun 24 20:59:43 2025
Last Update Attempt: Tue Jun 24 23:10:03 2025
Result: No Updates 
```

If you see Version: 0.00000, this implies that the AIAP database is not updated yet. For AIAP database to be updated, ensure that at least one firewall policy is utilizing an application control profile. Database updates require FMWR contract. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/bb3c14696f6172aa1fe47c56a32cc2adb6c380b1621ca331d4bcc71605c1b0ce.jpg)


The GenAI application category has been added as category 36 in the CLI. 

# Limitations and advanced configurations

Keep the following limitations and advanced configurations in mind when using Generative AI application control: 

l To work with proxy policies while using explicit proxy, for example, inline IPS must be disabled: 

```txt
configips settings setproxy-online-ips disable end 
```

l Some signatures require deep inspection and some do not. 

To identify which signatures require deep inspection: 

a. Go to Security Profiles $>$ Application Signatures, and locate the Generative AI signature. 

b. Hover over the signature to display the popup. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/b0fc805100d8e36ab1b0a22bba83873ce35e26f2504b0489b94077eae16b7057.jpg)


c. Locate the Requirements field to see whether SSL Deep Inspection is required. 

l Extended UTM log should be enabled to capture extra information in the log, such as model, message, GenAI user, DC location, and so on. This requires deep inspection. 

This topic includes examples that incorporate several application control use cases: 

l Example 1: monitor access to Generative AI category on page 2055 

# Example 1: monitor access to Generative AI category

In this example, access to all signatures classified under the Generative AI category are monitored using an application control profile. 

# To create an application control sensor to monitor generative AI in the GUI:

1. Monitor generative AI in an application control sensor: 

a. Go to Security Profiles $>$ Application Control. 

b. Click Create New. 

c. Enter a Name. 

d. Set the Generative AI category to Monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ca52b4f4c838029bf4c885bd8d0b4fa3b3832b271d3e70b2148b2d930f215911.jpg)


e. Configure other fields, as needed. 

f. Click OK. 

2. Apply the sensor to a firewall policy with deep inspection: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. In the Security Profiles section, enable Application control and select the profile that you previously created. In this example, the GenAI profile is selected. 

c. Set SSL Inspection to a profile where deep-inspection is enabled. In this example new-deepinspection is selected. 

d. Configure the other settings as needed. 

e. Click OK. 

3. On a Client Windows PC, log in to www.chatgpt.com and enter a test prompt. 

4. Review the application control UTM log for OpenAI.ChatGPT_Post: 

Logs are listed in Log & Report $>$ Security Events. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/1f4cebb8d5405b3a81903ec7245c6b51ec2b4736786150b5d3c99031b6c141c5.jpg)


# To implement generative AI application control in the CLI:

1. Monitor generative AI in an application control sensor: 

```txt
config application list edit "GenAI" config entries edit 1 set category 36 
```

```txt
set action pass next end next end 
```

2. Apply the sensor to a firewall policy with deep inspection: 

```txt
config firewall policy  
edit 1  
set name "1"  
set srcintf "port2"  
set dstintf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set ssl-ssh-profile "new-deep-inspection"  
set application-list "GenAI"  
set nat enable  
next  
end 
```

3. On a Client Windows PC, log into www.chatgpt.com and enter a test prompt. 

4. Review the application control UTM log for OpenAI.ChatGPT_Post: 

```txt
execute log display 1: date=2025-06-25 time=00:13:07 eventtime=1750810387445006017 logid="1059028704" type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="vd1" appid=53323 srcip=10.1.100.126 srccountry="Reserved" dstip=110.18.32.47 dstcountry="United States" srcport=59001 dstport=443 srcintf="port2" srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 service="HTTPS" direction="incoming" policyid=1 policytype="policy" sessionid=1299 applicant="GenAI" action="pass" appcat="GenAI" app="OpenAI.ChatGPT_Post" hostname="110.18.32.47" incidentserialno=61866712 url="/" httpmethod="POST" msg="GenAI: OpenAI.ChatGPT_Post" usecase="Conversational_Assistant" aiuser="fftntt@gmail.com" model="auto" dcgeo="US" prompt="generate test log for appctrl" cloudgenai="APP=OpenAI.ChatGPT, DCGEO=US, UseCase=Conversational_Assistant, User=fftntt@gmail.com, UserOrganization=org-F2ZasxjlpRvKPgeVfbXbPeM, HistoryTraining=true, Model=auto, Title='AppCtrl Test Log', Prompt='generate test log for appctrl'" apprisk="low" 
```

# Protecting GenAI Access using DLP

The FortiGate Data Loss Prevention (DLP) system helps safeguard your network by inspecting traffic for sensitive data patterns. It scans both inbound and outbound traffic, and based on predefined rules, it can block, log, allow, or quarantine data that matches these patterns. 

To prevent the upload of sensitive information to Large Language Model (LLM) applications over HTTPS, FortiGate can block traffic containing specific keywords using the predefined "keyword" data type in the DLP dictionary. 

Since web-based chatbot implementations are highly dynamic and can vary significantly, it is recommended to configure both message-based and file-based DLP rules to improve detection accuracy. While this approach enhances protection, it may not be completely foolproof. 

For stronger security, it is advisable to restrict access to LLM applications entirely. This can be achieved by: 

l Applying a web filter profile with the FortiGuard Artificial Intelligence Technology category set to block, or 

l Using an application control profile with the Generative AI category 

This topic includes examples that incorporate several DLP use cases: 

l Example 1: prevent sensitive LLM searches in the browser on page 2058 

# Example 1: prevent sensitive LLM searches in the browser

In this example, a user is conducting a search on an LLM application in the Chrome browser on an office computer, using a sensitive keyword that has been configured in the DLP dictionary. The FortiGate intercepts this traffic using deep inspection and prevents the search that contains sensitive keywords because it matches the DLP profile that has been set up on this FortiGate. 

When a sensitive keyword is included in HTTPS upload traffic, the request is blocked and a DLP log is generated. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/90de5a1bc8d2a0549cc5d54544ca8c26fdb52013d9a742cfc8c9dcdfc84c41c9.jpg)


# To block HTTPS upload traffic that includes sensitive keywords in the GUI:

1. Configure the DLP dictionary: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Dictionary tab, then click Create New. 

b. Set Name to llmapps. 

c. In the Dictionary Entries table click Create New: 

i. Set Type to keyword. 

ii. Set Pattern to fortinet. 

iii. Enable Case sensitive. 

iv. Click OK. 

d. Repeat step c and set Pattern to source code. 

e. Click OK. 

2. Configure the DLP sensor: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Sensor tab, then click Create New. 

b. Set Name to llmapps. 

c. In the Sensor Entries section, click Add. The Select Entries pane is displayed. 

d. Select Managed Locally from the dropdown menu. 

e. Select llmapps and click Apply. 

f. Click OK. 

3. Configure the DLP profile: 

a. Go to Security Profiles $>$ Data Loss Prevention, select the Profile tab, then click Create New. 

b. Set Name to llmapps. 

c. In the Rules section, click Create New: 

i. Configure the following settings: 

<table><tr><td>Name</td><td>IImaps1</td></tr><tr><td>Sensors</td><td>IImaps</td></tr><tr><td>Severity</td><td>Critical</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Type</td><td>File</td></tr><tr><td>File type</td><td>builtin-patterns</td></tr><tr><td>Protocol</td><td>HTTP-POST</td></tr></table>

ii. Click OK. 

d. In the Rules section, click Create New again: 

i. Configure the following settings: 

<table><tr><td>Name</td><td>IImaps2</td></tr><tr><td>Sensors</td><td>IImaps</td></tr><tr><td>Severity</td><td>Critical</td></tr><tr><td>Action</td><td>Block</td></tr><tr><td>Type</td><td>Message</td></tr><tr><td>Protocol</td><td>HTTP-POST</td></tr></table>

ii. Click OK. 

e. Click OK to save the profile. 

f. Unset the file type option to enable filtering of all file types, including unknown ones: 

```tcl
config dlp profile  
edit "llmaps"  
config rule  
edit 1  
unset file-type  
next  
end  
next 
```

4. Configure the firewall address for the LLM application: 

a. Go to Policy & Objects $>$ Addresses, select the Standard tab, then click Create New. 

b. Set the following: 

<table><tr><td>Name</td><td>&lt;name&gt;</td></tr><tr><td>Type</td><td>FQDN</td></tr><tr><td>FQDN</td><td>See FQDN on page 2062 for the FQDN on the specific LLM application.</td></tr></table>

c. Click OK. 

5. Add the firewall address to a group: 

a. Go to Policy & Objects $>$ Addresses, select the Address Group tab, then click Create New. 

b. Set the following: 

<table><tr><td>Group name</td><td>IImaps</td></tr><tr><td>Members</td><td>ChatGpt, Gemini, DeepSeek</td></tr></table>

6. Add the DLP profile and the address group to a firewall policy: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Set the Inspection Mode to Proxy-based. 

c. Set the Destination to llmapps. 

d. In the Security Profiles section: 

i. Enable Application control and select the profile that QUIC is blocked in. In this example, the default profile is selected. 

ii. Enable DLP Profile and select llmapps. 

e. Set SSL Inspection to deep-inspection. 

f. Configure the other settings as needed. 

g. Click OK. 

# To block HTTPS upload traffic that includes sensitive keywords in the CLI:

1. Configure the DLP dictionary: 

```tcl
config dlp dictionary  
edit "llmaps"  
config entries  
edit 1  
set type "keyword"  
set pattern "source code"  
set ignore-case enable  
next  
edit 2  
set type "keyword"  
set pattern "fortinet"  
set ignore-case enable  
next  
end 
```

```txt
next end 
```

2. Configure the DLP sensor: 

```txt
config dlp sensor  
edit "llmaps"  
config entries  
edit 1  
set dictionary "llmaps"  
next  
end  
next 
```

3. Configure the DLP profile: 

```tcl
config dlp profile  
edit "llmaps"  
set feature-set proxy  
config rule  
edit 1  
    set name "llmaps1"  
    set severity critical  
    set proto http-post  
    set filter-by sensor  
    set sensor "llmaps"  
    set action block  
next  
edit 2  
    set name "llmaps2"  
    set type message  
    set proto http-post  
    set filter-by sensor  
    set sensor "llmaps"  
    set action block  
next  
end  
next 
```

4. Configure the firewall address for the LLM application: 

```txt
config firewalladdress edit <name> set type fqdn set fqdn <string> next end 
```

See FQDN on page 2062 for the FQDN on the specific LLM application. 

5. Add the firewall addresses to a group: 

```txt
config firewallall addrgrp edit"llmaps" set member "ChatGpt" "Gemini" "DeepSeek" next   
end 
```

6. Add the DLP profile and the FQDN address to a firewall policy: 

```txt
config firewall policy edit 1 set name "llmaps" set srcintf "port2" set dstintf "port1" set action accept set srcaddr "all" set dstaddr "llmaps" set schedule "always" set service "ALL" set utm-status enable set inspection-mode proxy set ssl-ssh-profile "deep-inspection" set dlp-profile "llmaps" set application-list "default" set nat enable next end 
```

# FQDN

A firewall address should be created for each LLM application: 

<table><tr><td>LLM application</td><td>FQDN</td></tr><tr><td>ChatGPT</td><td>chat.openai.com</td></tr><tr><td>Gemini</td><td>gemini.google.com</td></tr><tr><td>DeepSeek</td><td>chat_deepseek.com</td></tr></table>

# Verification

# ChatGPT:

1. Visit https://chat.openai.com. 

2. Search for any phrase that includes keywords set up in the DLP dictionary. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/c17b4f0153d4cf78a8a4c01a667b08d8cd8c8de35c335edf1b25a6c9e1241138.jpg)


3. Verify that the request failed and an error was generated. 

4. Review the log that was generated when the attempt was made to send an HTTP POST request containing sensitive keywords: 

```html
1: date=2024-03-15 time=09:59:35 eventtime=1710453575538415503 tz="+1200" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1
rulename="llmaps1" dlpextra="Sensor 'llmaps' matching any: ('llmaps'=1) >= 1; match."
filtertype="sensor" filtercat="file" severity="critical" policyid=1 poluuid="eea32b46-db4e-51ee-92a9-b46e5580db33" policytype="policy" sessionid=69254 epoch=424445846 eventid=1
srcip=13.13.13.13 srcport=56747 srccountry="United States" srcintf="port2"
srcintfrole="undefined" srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=104.18.37.228
dstport=443 dstcountry="United States" dstintf="port1" dstintfrole="undefined" 
```

# Gemini:

1. Visit https://gemini.google.com . 

2. Search for any phrase that includes keywords set up in the DLP dictionary. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/6336d9ca771495b87d66089011f43068587673a15d068ee5cfcd90b857b16651.jpg)


3. Verify that the request failed and an error was generated. 

4. Review the log that was generated when the attempt was made to send an HTTP POST request containing sensitive keywords: 

```csv
1: date=2024-03-15 time=12:46:08 eventtime=1710463568053453203 tz="+1200" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1
rulename="llmaps1" dlpxtra="Sensor 'llmaps' matching any: ('llmaps'=1) >= 1; match."
filtertype="sensor" filtercat="file" severity="critical" policyid=1 poluuid="eea32b46-db4e-51ee-92a9-b46e5580db33" policytype="policy" sessionid=77832 epoch=424449372 eventid=1
srcip=13.13.13.13 srcport=58137 srccountry="United States" srcinf="port2"
srcintfrole="undefined" srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=142.251.33.110
dstport=443 dstcountry="United States" dstintf="port1" dstintfrole="undefined"
dstuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" proto=6 service="HTTPS" filetype="unknown"
direction="outgoing" action="block" hostname="gemini.google.com"
url=https://gemini.google.com/_/BardChatUi/data/assistant.lamda.BardFrontendService/StreamGenerate?bl=boqAssistant-bard-web-server_20240313.09_p0&f.pid=2103257702826212605&hl=en&reqid=1474614&rt=c" agent="Mozilla/5.0
(Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0
Safari/537.36" httpmethod="POST" referralurl="https://gemini.google.com/" 
```

# DeepSeek:

1. Visit https://chat.deepseek.com. 

2. Search for any phrase that includes keywords set up in the DLP dictionary. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ea6cedcc264ce55a8b306822f05cbe91a2e741dc42454ed6346fe5cc90e8febf.jpg)


Hi, I'm DeepSeek. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/d5c422300328fbc52a39f8a1f91205aa42f9fac08b66fecddf362573ac88cd82.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/bbf582e1d977fcdf87008c0995d54290397b1c5f9f055c9af34913000c45cf63.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ef9e60d30e9230ca87230a6e02b8670407844670aff3b5f2aed7f146d583519c.jpg)


3. Verify that the request failed and an error was generated. 

4. Review the log that was generated when the attempt was made to send an HTTP POST request containing sensitive keywords: 

```html
1: date=2025-03-13 time=05:42:35 eventtime=1741797755180776410 tz="+1200" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1
rulename="llmaps1" dlpxtra="Sensor 'lmaps' matching any: ('llmaps'=2) >= 1; match."
filtertype="sensor" filtercat="file" severity="critical" policyid=3 poluuid="27681982-ff5c-51ef-61f2-c3db5a98100c" policytype="policy" sessionid=22163 epoch=1199369450 eventid=1
srcip=10.10.10.13 srcport=65353 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=104.18.27.90 dstport=443
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="bb60c556-ff59-51ef-216d-86ad81ccf871" proto=6 service="HTTPS" filetype="unknown" direction="outgoing"
action="block" hostname="chat deepseek.com" 
```

```html
url="https://chat_deepseek.com/api/v0/chat/completion" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" httpmethod="POST" referralurl="https://chat_deepseek.com/a/chat/s/fcd6fce1-bdd8-4999-b49f-c27eacb1f960" filename="completion" filesize=187 profile="llmaps" 
```

# Antivirus

An antivirus software’s primary function is to detect and stop viruses that could cause harm to your system or compromise the security of your connected devices. It can be installed on individual endpoints or it can operate as an antivirus engine (AV engine) to perform traffic inspection inside a Next Generation Firewall (NGFW). 

The FortiGate’s AV engine operates by leveraging the information stored in signature databases that is updated in real-time by the FortiGuard AV services. These databases are essentially vast repositories that contain detailed profiles of known and previously unknown viruses. The AV engine cross-references these profiles with the activities and files on your system to determine if any known or previously unknown viruses are active or attempting to infiltrate your network. 

The scope of threats that the antivirus engine can neutralize extends beyond just viruses. It is equipped to deal with a wide array of malicious software, often called malware. This encompasses, but is not confined to, infected files that may carry harmful code, Trojans that disguise themselves as legitimate software, worms that can replicate themselves and spread across networks, and spyware that can collect and transmit your personal information without your consent. Furthermore, inline malware prevention powered by Sandboxing and AI extends protection to even new zero-day malware found in the wild. 

This section includes information about antivirus techniques and configurations: 

l Antivirus introduction on page 2065 

l Advanced configurations on page 2093 

l Configuration examples on page 2121 

# Antivirus introduction

FortiOS offers antivirus solutions in two modes: flow-based and proxy-based. Users can select the mode that best suits their needs. The default setting for a new antivirus profile is flow-based inspection, which is generally recommended unless there is a need for features specific to proxy. For more information, see Protocol comparison between antivirus inspection modes on page 2066. 

FortiOS includes two preloaded antivirus profiles: 

l default 

l wifi-default 

You can customize these profiles, or you can create your own to inspect certain protocols, remove viruses, analyze suspicious files with FortiSandbox, and apply botnet protection to network traffic. Once configured, you can add the antivirus profile to a firewall policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/3c1badcdff01321684c244970f11081036da0609802a8fd6c6666bb841b4b8cd.jpg)


This functionality requires a subscription to FortiGuard Antivirus. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/fb9d777059ab868204d746dbbe3f5a1cfaeeb343f7ba466281cba553f2670868.jpg)


In order to download updated AV definitions, at least 1 policy with a security profile that has Antivirus scanning must be enabled. 

# Protocol comparison between antivirus inspection modes

The following table indicates which protocols can be inspected by the designated antivirus scan modes. 

<table><tr><td></td><td>HTTP</td><td>FTP</td><td>IMAP</td><td>POP3</td><td>SMTP</td><td>NNTP</td><td>MAPI</td><td>CIFS</td><td>SSH</td></tr><tr><td>Proxy</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes*</td><td>Yes</td></tr><tr><td>Flow</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td><td>Yes</td><td>No</td></tr></table>


* Proxy mode antivirus inspection on CIFS protocol has the following limitations: 



l Cannot detect infections within some archive files. 



l Cannot detect oversized files. 


# Other antivirus differences between inspection modes

Starting from 6.4.0, the scan mode option is no longer available for flow-based AV. 

This means that AV no longer exclusively uses the default or legacy scan modes when handling traffic on flow-based firewall policies. Instead, AV in flow-based policies uses a hybrid of the two scan modes. Flow AV may use a pre-filtering database for malware detection in some circumstances as opposed to the full AV signature database in others. The scan method is determined by the IPS engine algorithm that is based on the type of file being scanned. When handling oversized files in flow-based AV, the action can either be pass (default) or block. When the action is pass, IPS appends to-be-scan data into the AV scan buffer. If the appended file size exceeds the oversize-limit that is defined in the protocol option profile, then the AV session is cleared and the file is bypassed from AV scanning. 

In contrast, proxy mode maintains the scan mode option, which can be toggled between default or legacy mode. In default mode, the WAD daemon receives the file and then decides if it can do an in-process scan of the file in simple AV configuration scenarios. If the file is in an oversized archive that is supported by the stream-based decompressor, then it is sent to stream-based scan for best effort inspection. Stream-based scan decompresses and scans the entire archive without archiving the file. If the file is not supported by stream-based scan, then it is buffered and then sent to the scanunit daemon for inspection on content that is under the oversize limit. 

In legacy mode, stream-based scanning is disabled, so oversized archive files and files that cannot be handled by WAD in-process scan are buffered and sent to the scanunit daemon for processing. 

# Antivirus techniques

The security of digital systems is a top priority for organizations. A range of techniques and tools are employed to ensure the integrity and reliability of these systems. 

The following table describes some of the industry standard techniques that are used for Antivirus protection, and if they can be configured in the GUI or CLI. 

<table><tr><td>Technique</td><td>Description</td><td>GUI</td><td>CLI</td></tr><tr><td>Signature-based detection</td><td>Antivirus scan detects and compares malicious file against virus signatures database. The FortiGuard Antivirus Service uses content pattern recognition language (CPRL), which is more efficient and accurate than traditional signature-based detection methods.</td><td>✓</td><td>✓</td></tr><tr><td>Content Disarm and Reconstruction (CDR)</td><td>CDR sanitizes Office, OpenOffice, PDF, RTF, and XLSB files by removing active content and active media, preserving only the text. See Content disarm and reconstruction on page 2068 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Virus Outbreak Prevention (VOS)</td><td>VOS enhances FortiGate's antivirus database with third-party malware hashes. It checks file hashes against FortiGuard's database. See Virus outbreak prevention on page 2068 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Zero-day malware stream scanning</td><td>Enables real-time delivery of malware IOCs (Indicators of Compromise) to FortiGate devices using the fortimq daemon and notifications, eliminating the need for frequent cloud polling and reducing server load. See Zero-day malware stream scanning on page 2125 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>External Malware Block List</td><td>Users can add their own malware signatures to an external list. See External malware block list on page 2068 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>EMS External Feed</td><td>FortiGate receives malware feeds from FortiClient EMS, which itself gathers detected malware hashes from FortiClients. See EMS external feed on page 2069 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Behavior-based detection</td><td>Submit suspected malicious files to FortiSandbox for inspection. See Using FortiSandbox post-transfer scanning with antivirus on page 2093 and Using FortiSandbox inline scanning with antivirus on page 2095 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>CIFS Scanning</td><td>File filtering and antivirus scanning on Common Internet File System (CIFS) traffic is supported. See CIFS support on page 2116 for more information.</td><td>✓</td><td>✓</td></tr><tr><td>Heuristic Analysis</td><td>Identify malicious files such as Windows Portable Executables (PEs) to combat zero-day attacks. See AI-based malware detection on page 2069 for more information.</td><td></td><td>✓</td></tr><tr><td rowspan="2">AI/ML, behavioral, and human analysis</td><td>Helps identify, classify, and respond to threats.</td><td>✓</td><td>✓</td></tr><tr><td>See Using FortiNDR inline scanning with antivirus on page 2110 for more information.</td><td></td><td></td></tr></table>

See Configuring an antivirus profile on page 2069 and Testing an antivirus profile on page 2073 for more information. 

# Content disarm and reconstruction

Content disarm and reconstruction (CDR) allows the FortiGate to sanitize Microsoft Office documents and PDF files (including those that are in ZIP archives) by removing active content, such as hyperlinks, embedded media, JavaScript, macros, and so on from the files (disarm) without affecting the integrity of its textual content (reconstruction). 

CDR is supported on HTTP, SMTP, POP3, and IMAP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/28c9d732e3da16d5fb069bfa5bf146c7d2696b32870a8420ae60cef32f1272be.jpg)


HTTP GET is supported, but not HTTP POST. 

SMTP splice and client-comfort mode are not supported. 

CDR does not support flow-based inspection modes. 

It allows network administrators to protect their users from malicious document files. See Content disarm and reconstruction on page 2122 for a configuration example. 

# Virus outbreak prevention

FortiGuard VOS allows the FortiGate antivirus database to be supplemented with third-party malware hash signatures curated by FortiGuard. This allows VOS to manage zero-day threats effectively. The hash signatures are obtained from FortiGuard's Global Threat Intelligence database. Any signature that is added to FortiGuard becomes immediately active, eliminating the need to wait for AVDB (antivirus database) update. The AVDB queries FortiGuard with the hash of a scanned file. If FortiGuard returns a match, the scanned file is deemed to be malicious. Enabling the AV engine scan is not required to use this feature. 

FortiGuard VOS can be used in both proxy-based and flow-based policy inspections across all supported protocols. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/21d48ba0dedc46913eb0022d67e6a65b1e440e1df2c9c822ad336d171025f062.jpg)


The FortiGate must be registered with a valid FortiGuard outbreak prevention license. 

See FortiGuard outbreak prevention on page 2123 for a configuration example. 

# External malware block list

The external malware block list allows users to add their own malware signatures in the form of MD5, SHA1, and SHA256 hashes. The FortiGate's antivirus database retrieves an external malware hash list from a remote server and polls the hash list every n minutes for updates. Enabling the AV engine scan is not required to use this feature. 

The external malware block list can be used in both proxy-based and flow-based policy inspections, but it is not supported in AV quick scan mode. 

Note that using different types of hashes simultaneously may slow down the performance of malware scanning. It is recommended to use one type of hash. 

See External malware block list on page 2133 and Malware hash external feed on page 4389 for more details and configuration examples. 

# EMS external feed

A FortiGate can pull malware external feeds from FortiClient EMS, which in turn receives malware hashes detected by FortiClients. The malware hash can be used in an antivirus profile when AV scanning is enabled with block or monitor actions. This feature is supported in proxy and flow mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2fc3268f57388724d4ed8fe1865bad39dbbe7e0de34327de85330504c1f7988e.jpg)


If an external malware blocklist and the FortiGuard outbreak prevention database are also enabled in the antivirus profile, the checking order is: AV local database, EMS external feed, external malware blocklist, FortiGuard outbreak prevention database. If the EMS external feed and external malware blocklist contain the same hash value, then the EMS infection will be reported if both of them are blocked. 

See Malware external feed from EMS on page 2113 for more details and configuration examples. 

# AI-based malware detection

The AV Engine AI malware detection model integrates into regular AV scanning to help detect potentially malicious files, such as malicious Windows Portable Executables or ELF files, in order to mitigate zero-day attacks. Previously, this type of detection was handled by heuristics that analyzed file behavior. With AV Engine AI, the module is trained by FortiGuard AV against many malware samples to identify file features that make up the malware. The AV Engine AI package can be downloaded by FortiOS via FortiGuard on devices with an active AV subscription. The machine-learning-detection setting is enabled by default at a per-VDOM level. Files detected by the AV Engine AI are identified with the W32/AI.Pallas.Suspicious virus signature. 

# To configure machine learning-based malware detection:

```txt
config antivirus settings
    set machine-learning-detection {enable|monitor|disable} end 
```

FortiGuard provides several sample files to test the AV configuration on the FortiGate, which are available to download from https://www.fortiguard.com/sample-files. Test the AI-based malware detection feature by downloading AI Sample file. See Example 2: AI sample file on page 2077. 

# Configuring an antivirus profile

In an antivirus profile, the FortiGate can be configured to apply antivirus protection to HTTP, FTP, IMAP, POP3, SMTP, CIFS, and NNTP sessions. Proxy-based profiles also support MAPI and SSH. Antivirus inspection prevents potentially unwanted and malicious files from entering the network. Antivirus profiles 

include multiple different functions, such as scanning files for virus signatures, scanning for advanced persistent threats, checking external malware hash lists and external feeds, and others. Malicious files can be blocked or monitored, and can be quarantined. Some antivirus profile options require a license and/or other Fortinet products. Some antivirus profile options can only be configured in the CLI (refer to the FortiOS CLI Reference). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/ea4974fa346af7e742c8a06af4f212541ac17a056ef652a12272fe98cd39d4e6.jpg)


The feature set setting (proxy or flow) in the antivirus profile must match the inspection mode setting (proxy or flow) in the associated firewall policy. For example, a flow-based antivirus profile must be used with a flow-based firewall policy. 

# To configure an antivirus profile:

1. Go to Security Profiles $>$ AntiVirus and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>Enter a unique name for the profile.</td></tr><tr><td>Comments</td><td>Enter a comment (optional).</td></tr><tr><td>AntiVirus scan</td><td>Enable one or more protocols for inspection, then enable AntiVirus scan for the selected protocols with a specified action.
• Block: block the malicious traffic.
• Monitor: log malicious traffic and allow it to pass inspection.</td></tr><tr><td>Feature set</td><td>Select the feature set for the profile. The feature set mode must match the inspection mode used in the associated firewall policy.
• Flow-based
• Proxy-based
Additional options are available in proxy-based mode and are identified in the GUI with a P icon. See Inspection mode feature comparison on page 2038 for more details.
If the Feature set option is not visible, enter the following in the CLI:
config system settings
set gui-proxy-inspection enable
end</td></tr><tr><td>Inspected Protocols</td><td>Enable to inspect the protocol for session inspection: HTTP, SMTP, POP3, IMAP, FTP, and CIFS. Disabled protocols are not inspected. MAPI and SSH can be inspected in proxy-based mode.</td></tr><tr><td>APT Protection Options</td><td>This section includes options available with FortiGuard to mitigate advanced persistent threats (APT) in file-based attacks.</td></tr><tr><td>Content Disarm and Reconstruction</td><td>This option is available in proxy-based mode when at least one protocol is enabled for inspection and AntiVirus scan is enabled.
See Content disarm and reconstruction on page 2068 for more details.</td></tr></table>

<table><tr><td></td><td>Allow transmission when an error occurs</td><td>Enable to allow traffic to pass when an inspection error occurs. 
Disable to block traffic when an inspection error occurs.</td></tr><tr><td></td><td>Original File Destination</td><td>Specify how to quarantine files processed by content disarm and reconstruction. 
• FortiSandbox: quarantine files on FortiSandbox. The FortiSandbox must be enabled. See Using FortiSandbox post-transfer scanning with antivirus on page 2093 for more details. 
• File Quarantine: quarantine files on FortiGate models with a hard disk. 
• Discard: discard suspicious files.</td></tr><tr><td colspan="2">Treat Windows executables in email attachments as viruses</td><td>Enable to deem all Windows executable files located in email traffic as viruses.</td></tr><tr><td colspan="2">Send Files to FortiSandbox for Inspection</td><td>Enable to send files to FortiSandbox for inspection. The FortiSandbox must be enabled.</td></tr><tr><td></td><td>Scan strategy</td><td>FortiSandbox scans files inline for flow-based mode (Inline) and after the file transfer is complete for proxy-based mode (Post Transfer). 
See Using FortiSandbox inline scanning with antivirus on page 2095 and Using FortiSandbox post-transfer scanning with antivirus on page 2093 for more details.</td></tr><tr><td></td><td>File types</td><td>Specify which files to FortiSandbox for inspection. 
• Suspicious Files Only: only send suspicious files to FortiSandbox for inspection. 
• All Supported Files: send all supported files to FortiSandbox for inspection.</td></tr><tr><td></td><td>Do not submit files matching types</td><td>Click the + to exclude certain file types from being sent to FortiSandbox.</td></tr><tr><td></td><td>Do not submit files matching file name patterns</td><td>Click the + to enter a wildcard pattern to exclude files from being sent to FortiSandbox.</td></tr><tr><td colspan="2">Use FortiSandbox database</td><td>Enable to use the signature database from FortiSandbox. The FortiSandbox must be enabled.</td></tr><tr><td colspan="2">Send files to FortiNDR for inspection</td><td>This option is available in proxy-based mode when at least one protocol is enabled for inspection, AntiVirus scan is enabled, and FortiNDR is enabled. See Using FortiNDR inline scanning with antivirus on page 2110 for more details.</td></tr><tr><td colspan="2">Include mobile malware protection</td><td>Enable to use the mobile malware protection database from FortiGuard for content scanning.</td></tr><tr><td colspan="2">Quarantine</td><td>This option is available when at least one protocol is enabled for inspection and AntiVirus scan is enabled. 
Enable to quarantine infected files.</td></tr><tr><td colspan="2"></td><td>See also Downloading quarantined files in archive format on page 2137.</td></tr><tr><td colspan="2">Virus Outbreak Prevention</td><td>This section includes options available with the FortiGuard Virus Outbreak Protection Service (VOS).See Virus outbreak prevention on page 2068 and FortiGuard outbreak prevention on page 2123 for more details.</td></tr><tr><td colspan="2">Use FortiGuard outbreak prevention database</td><td>Enable to use the outbreak prevention database that is available with Advanced Malware Protection on FortiGuard. A license is required.• Block: block the malicious traffic.• Monitor: log malicious traffic and allow it to pass inspection.</td></tr><tr><td colspan="2">Use 0-day malware stream scanning</td><td>Enable to use real-time delivery of malware IOCs to FortiGate devices using fortimq daemon.• Block: block the malicious traffic.• Monitor: log malicious traffic and allow it to pass inspection.See Zero-day malware stream scanning on page 2125 for more details.</td></tr><tr><td colspan="2">Use external malware block list</td><td>Enable to use one or more external blacklist file hashes.• Block: block the malicious traffic.• Monitor: log malicious traffic and allow it to pass inspection.• All: use all malware block lists.• Specify: select specific malware block lists.See External malware block list on page 2068and Malware hash external feed on page 4389 for more details.</td></tr><tr><td colspan="2">Use EMS external feed</td><td>This option is available when at least one protocol is enabled for inspection and AntiVirus scan is enabled.• Enable to use malware external feeds from FortiClient EMS. A FortiClient EMS Fabric connector with EMS external feed enabled is required. See EMS external feed on page 2069 for more details.</td></tr></table>

# 3. Click OK.

# Protocol options

When applying an antivirus profile to a firewall policy, the protocol options profile defines parameters for handling protocol-specific traffic. These parameters affect functions such as the port mapping for inspecting each protocol, whether to log or block oversized files when performing AV scanning, enabling comfort client, and more. Protocol options profiles are configured by going to Policy & Objects $>$ Protocol Options, or in the CLI under config firewall profile-protocol-options. See Protocol options on page 1926 for more information. 

# Scan mode

In proxy-based antivirus profiles, the scan mode can be set to either default or legacy. This setting can only be configured in the CLI. See Proxy mode stream-based scanning on page 2085 for more information. 

# To configure the scan mode:

```txt
config antivirus profile edit <name> set feature-set proxy set scan-mode {default | legacy} next end 
```

# Testing an antivirus profile

Antivirus (AV) profiles can be tested using various file samples to confirm whether AV is correctly configured. In this topic, an AV profile is configured, applied to a firewall policy, and a user attempts to download sample virus test files hosted on eicar.org and fortiguard.com. 

Different sample files are used to verify different features on the AV profile. The expectation is these files must be blocked by the AV profile, and the user should be presented with a block page. 

<table><tr><td>File</td><td>Test case</td></tr><tr><td>EICAR test file</td><td>A plain text EICAR test file (hosted on eicar.org over a HTTPS connection) to test basic AV scanning on the FortiGate using deep inspection.</td></tr><tr><td>AI sample file</td><td>A machine learning sample file to test AI-based malware detection on the FortiGate.</td></tr><tr><td>Virus outbreak (VO) sample file</td><td>A zero-day sample virus file to test the outbreak prevention feature of the AV profile.</td></tr><tr><td>Behavioral-based samples</td><td>Files that are detected by a sandbox. This requires Forti Sandbox integration with the FortiGate.</td></tr></table>

For the following AV test cases, the test PC has an IP of 192.168.1.110/24 and is connected to the internal1 interface. It accesses the internet through the wan1 interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2089e701cb2274bbc25b606bd8f8ee75f197b121918e73d3a901d20920a0c159.jpg)



192.168.1.110/24


# Configuring the AV profile

The default AV profile is used, and the Use FortiGuard outbreak prevention database setting is enabled with the action set to block. 

# To configure the AV profile:

1. Go to Security Profiles $>$ AntiVirus and edit the default profile. 

2. In the Virus Outbreak Prevention section, enable Use FortiGuard outbreak prevention database and select Block. See FortiGuard outbreak prevention on page 2123 for more information about this setting. 

3. Configure the other settings as needed (see Configuring an antivirus profile on page 2069). 

4. Click OK. 

By default, the FortiOS AV Engine has AI-based malware detection enabled (set machine-learningdetection enable) . The AV Engine AI malware detection model integrates into regular AV scanning to help detect potentially malicious Windows Portable Executables (PEs) in order to mitigate zero-day attacks. See AI-based malware detection on page 2069 for more information. 

# To verify the status of the AV Engine AI contract:

```txt
diagnose autoupdate versions | grep AI -A6   
AI/Machine Learning Malware Detection Model   
Version: 2.12588 signed   
Contract Expiry Date: Tue Jul 9 2024   
Last Updated using scheduled update on Tue Sep 5 08:23:15 2023   
Last Update Attempt: Tue Sep 5 09:23:00 2023   
Result: No Updates 
```

# Configuring the SSL SSH profile and firewall policy

The PC will be accessing and downloading the test files using HTTPS from the EICAR and the FortiGuard websites. Since HTTPS traffic is encrypted traffic, in order for the FortiGate to scan the encrypted traffic and inspect it for viruses and malware, it should act as the machine-in-the-middle to decrypt this communication and then re-encrypt it to send it to the website. Deep inspection must be enabled in the SSL SSH profile that will be applied to the firewall policy (see Deep inspection on page 2523). The custom-deepinspection profile is modified to remove the fortinet FQDN address from the exemption list. 

# To configure the SSL SSH profile:

1. Go to Security Profiles $>$ SSL/SSH Inspection and edit the custom-deep-inspection profile. 

2. In the Exempt from SSL Inspection section, locate the fortinet FQDN entry in the Addresses field, and click the X to delete it. 

3. Click OK. 

# To configure the firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the following settings: 

```txt
Name To Internet  
Incoming Interface internal1  
Outgoing Interface wan1  
AntiVirus Enable and select default.  
SSL Inspection Select custom-deep-inspection. 
```

3. Configure the other settings as needed (see Firewall policy on page 1686). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/0b70f2d45945ee4ab81bc34d9338156d1fe3d8607131f6f37b68674851f6044c.jpg)


The feature set setting (proxy or flow) in the antivirus profile must match the inspection mode setting (proxy or flow) in the associated firewall policy. For example, a flow-based antivirus profile must be used with a flow-based firewall policy. 

4. Click OK. 

# Example 1: EICAR test file

EICAR hosts anti-malware test files, which are available to download from https://www.eicar.org/downloadanti-malware-testfile. 

# To test the AV profile with the EICAR test file:

1. On the PC, go to the EICAR website and download the eicar.com file. 

2. The download attempt is blocked by the FortiGate’s default AV profile, and a block page appears in the PC's browser. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/0668b1cd5fd744a6ceb19ce4acca492ed7dcf22891d0bb4febc5a973eb1622ea.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/4278fa2bfb92d4a7f81e6d690c490e49d9296a5c2c2955d4e9730aa6b006dac7.jpg)


# High Security Alert

http://www.fortinet.com/ve?vn=EICAR_TEST_FILE 

3. Check the antivirus statistics on the FortiGate, HTTP virus detected increases by one: 

# diagnose ips av stats show 

AV stats: 

HTTP virus detected: 1 

HTTP virus blocked: 0 

SMTP virus detected: 0 

SMTP virus blocked: 0 

POP3 virus detected: 0 

POP3 virus blocked: 0 

IMAP virus detected: 0 

IMAP virus blocked: 0 

```txt
NNTP virus detected: 0  
NNTP virus blocked: 0  
FTP virus detected: 0  
FTP virus blocked: 0  
SMB virus detected: 0  
SMB virus blocked: 0 
```

4. Check the antivirus statistics using an SNMP walk: 

```txt
root:~# snmpwalk -c public -v 1 10.1.100.6 1.3.6.1.4.1.12356.101.8.2.1.1.1.1 = Counter32: 2 (fgAvVirusDetected)  
iso.3.6.1.4.1.12356.101.8.2.1.1.1.1 = Counter32: 1 (fgAvVirusBlocked)  
iso.3.6.1.4.1.12356.101.8.2.1.1.1.3.1 = Counter32: 1 (fgAvHTTPVirusDetected)  
iso.3.6.1.4.1.12356.101.8.2.1.1.4.1 = Counter32: 0  
iso.3.6.1.4.1.12356.101.8.2.1.1.5.1 = Counter32: 0  
iso.3.6.1.4.1.12356.101.8.2.1.1.6.1 = Counter32: 0  
iso.3.6.1.4.1.12356.101.8.2.1.1.7.1 = Counter32: 0  
iso.3.6.1.4.1.12356.101.8.2.1.1.8.1 = Counter32: 0  
iso.3.6.1.4.1.12356.101.8.2.1.1.9.1 = Counter32: 0  
iso.3.6.1.4.1.12356.101.8.2.1.1.10.1 = Counter32: 0  
iso.3.6.1.4.1.12356.101.8.2.1.1.11.1 = Counter32: 0  
iso.3.6.1.4.1.12356.101.8,2,1,1,12,1 = Counter32: 0  
iso.3.6.14, 1, 12356, 101, 8, 2, 1, 1, 13, 1 = Counter32: 0  
iso..6..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4..4.. 
```

5. Verify the AV log. 

a. In the GUI, go to Log & Report $>$ Security Events and select the AntiVirus card. Select the log entry and click Details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/0bbe61c708fe5ccb5210355c65a96b502cfc51e98594e52ad87fa75334cfeaa1.jpg)


b. In the CLI, enter the following: 

```txt
execute log filter category 2 # execute log display date=2023-08-30 time=14:51:26 eventtime=1693432286598227820 tz=-0700" logid="0211008192" type="utm" subtype="virus" eventtype="infected" level="warning" vd="root" policyid=1 poluuid="c65fa590-4758-51ee-4d28-f2cc75f14979" policytype="policy" msg="File is infected." action="blocked" service="HTTPS" sessionid=15797 srcip=192.168.1.110 dstip=89.238.73.97 srcport=64641 dstport=443 srccountry="Reserved" dstcountry="Germany" srcintf="internal1" srcintfrole="wan" dstintfrole="wan" srcuuid="ab8d1c24-30b1-51ee-138a-f7be846c205d" dstuuid="ab8d1c24-30b1-51ee-138a-f7be846c205d" proto=6 direction="incoming" filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" virucat="Virus" dtype="av-engine" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE" virusid=2172 url="https://secure.eicar.org/eicar.com" profile="default" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/116.0" httpmethod="GET" referralurl="https://www.eicar.org/" analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f" analyticsssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

6. Optionally, reset the antivirus statistics to zero: 

# diagnose ips av stats clear 

See CLI troubleshooting cheat sheet for log gathering, analysis, and troubleshooting. 

# Example 2: AI sample file

FortiGuard provides several sample files to test the AV configuration on the FortiGate, which are available to download from https://www.fortiguard.com/sample-files. 

# To test the AV profile with the AI sample file:

1. On the PC, go to the FortiGuard website and download the AI Sample file. 

2. The download attempt is blocked by the FortiGate’s default AV profile, and a block page appears in the PC's browser. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/715c8ea4e6d3251f42de619f140f52763be0bd69a2f5e6d115b4fa40e31e7761.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/4e96b70c63f6365464a763da8b8a8d9eee14bde48254678daccbaf0b98f89b3d.jpg)


# High Security Alert

thevirus"W32/AI.Pallas.Suspicious". 

http://w.fortinet.com 

/ve?vn=W32%2FAI.Pallas.Suspicious 

The file is blocked due to AI-based malware detection and will be logged. Files detected by the AV Engine AI are identified with the W32/AI.Pallas.Suspicious virus signature in the AV logs. 

# 3. Verify the AV log.

a. In the GUI, go to Log & Report $>$ Security Events and select the AntiVirus card. Select the log entry and click Details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/1e92a112e8179b0b6eefa347d08e6fcf011d2d6c8746a418f6153d154c344f4b.jpg)


b. In the CLI, enter the following: 

```txt
execute log filter category 2 # execute log display date=2023-08-30 time=17:28:57 eventtime=1693441737721077640 tz=-0700" logid="0211008192" type="utm" subtype="virus" eventtype="infected" level="warning" vd="root" policyid=1 poluuid="c65fa590-4758-51ee-4d28-f2cc75f14979" policytype="policy" msg="File is infected." action="blocked" service="HTTPS" sessionid=1179 srcip=192.168.1.110 dstip=209.52.38.129 srcport=63117 dstport=443 srccountry="Reserved" dstcountry="Canada" srcintf="internal1" srcintfrole="undefined" dstintf="wan1" dstintfrole="wan" srcuuid="6c43f8d6-478a-51ee-95d8-31177232e869" dstuuid="6c43f8d6-478a-51ee-95d8-31177232e869" proto=6 direction="incoming" filename="ai_sample1" quarskip="Quarantine-disabled" virus="W32/AI.Pallas.Suspicious" viruscat="Virus" dtype="av-engine" ref="http://www.fortinet.com/ve?vn=W32%2FAI.Pallas.Suspicious" virusid=8187637 url="https://filestore.fortinet.com/fortiguard/test-files/ml/ai_sample1" profile="default" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/117.0" httpmethod="GET" referralurl="https://www.fortiguard.com/" analyticscksum="7057e364dbf09b6de7a6cc152b8967e50ed86a0edf97cdf2e88b142ac41873f0" analyticsssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

4. Verify the AV (scanunit daemon) real-time debug: 

```asm
# diagnose sys scanunit debug all
# diagnose sys scanunit debug level verbose
su 4655 req vfid 0 id 2 ep 0 new request from ipsengine pid 4998, size 4096, fwd-pol 1,
oversize 0, url-exempt 0x0, ff-done 0, partial-data 0, dir sv->clt, http-block 0
su 4655 job 157 req vfid 0 id 2 ep 0 received; ack 157, data type: 2
su 4655 job 157 request info:
su 4655 job 157 client N/A server N/A
su 4655 job 157 object_name 'ai_sample1'
su 4655 job 157 heuristic scan enabled
su 4655 job 157 enable databases 0f (core avai mmdb extended)
su 4655 job 157 scan file 'ai_sample1' bytes 4096
su 4655 job 157 file-cache query, level 0, filename 'ai_sample1' size 4096
su 4655 job 157 sha1 'e027a991fd3f03961d05d25cd27617d2945be10b'
su 4655 job 157 scan return status 2
su 4655 job 157 scan status 2 infection 2 virus 8187637 'W32/AI.Pallas.Suspicious' s_type 4
cate 0 fsize 4096 hr 100 checksum 1619585399
su 4655 job 157 add quarantine file 'ai_sample1' virus 'W32/AI.Pallas.Suspicious' infection_
type 2
su 4655 job 157 settings are such that file won't be quarantined
su 4655 job 157 not wanted for analytics: post-transfer scan submission is disabled at
protocol level (m 2 r 2)
su 4655 job 157 report HEURISTIC infection priority 1
su 4655 job 157 insert infection HEURISTIC SUCCEEDED loc (nil) off 0 sz 0 at index 0 total
infections 1 error 0
su 4655 job 157 send result
su 4655 job 157 close
su 4654 open 
```

# Example 3: VO sample file

# To test the AV profile with the VO sample file:

1. On the PC, go to the FortiGuard website and download the VO Sample file. 

2. The download attempt is blocked by the FortiGate’s default AV profile, and a block page appears in the PC's browser. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/948450b71b7eb3202128f5d7a92f3fd8bdc3971f81ff28b16ded56854731e670.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/64e0e83c4324c84c8ebd7dbe2d493f0f22ff8c2bf63059f9059435986ec9dacc.jpg)


# High Security Alert

"503e99fe40ee120c45bc9a30835e7256ff3e46a" has been identified by the Virus 

files/outbreak-prevention/zhvo_test.com 

The file is blocked due to the virus outbreak protection service and database that is enabled in the default AV profile. 

3. Verify the AV log. 

a. In the GUI, go to Log & Report $>$ Security Events and select the AntiVirus card. Select the log entry and click Details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/5a3b9f3c32d406db8194a2539a055ca7d9dc6e0287f70209bc67e1016f0ec8f1.jpg)


b. In the CLI, enter the following: 

```txt
execute log filter category 2 # execute log display date=2023-08-30 time=17:50:33 eventtime=1693443033509250120 tz=-0700" logid="0204008202" type="utm" subtype="virus" eventtype="outbreak-prevention" level="warning" vd="root" policyid=1 poluuid="c65fa590-4758-51ee-4d28-f2cc75f14979" policytype="policy" msg="Blocked by Virus Outbreak Prevention service." action="blocked" service="HTTPS" sessionid=2501 srcip=192.168.1.110 dstip=209.52.38.129 srcport=63450 dstport=443 srccountry="Reserved" dstcountry="Canada" srcintf="internal1" srcintfrole="undefined" dstintf="wan1" dstintfrole="wan" srcuuid="6c43f8d6-478a-51ee-95d8-31177232e869" dstuuid="6c43f8d6-478a-51ee-95d8-31177232e869" proto=6 direction="incoming" filename="zhvo_test.com" quarskip="Quarantine-disabled" virus="503e99fe40ee120c45bc9a30835e7256fff3e46a" filehash="fortiguard" filehash="503e99fe40ee120c45bc9a30835e7256fff3e46a" filehashsrc="fortiguard" url="/filestore.fortinet.com/fortiguard/test-files/outbreak-prevention/zhvo_test.com" profile="default" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/117.0" httpmethod="GET" referralurl="https://www.fortiguard.com/" analyticssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

# Example 4: behavioral-based samples detected by a sandbox

The FortiGate can be integrated with FortiSandbox appliance (used in this example), FortiSandbox Cloud, or FortiGate Cloud Sandbox. See Configuring sandboxing on page 4027 for more information about configuring the different FortiSandbox sandbox solutions. 

There are two types of scan strategies that can be used in an AV profile. 

l Inline: files are sent to the FortiSandbox, and the FortiGate waits for a verdict before completing the file transfer to the client (see Using FortiSandbox inline scanning with antivirus on page 2095). 

l Post-transfer: files are sent to the FortiSandbox, but the FortiGate does not wait for a verdict and completes the file transfer to the client (see Using FortiSandbox post-transfer scanning with antivirus on page 2093). 

l After the FortiSandbox scans and presents a verdict, it updates its malware signature database and the FortiGate retrieves the malware signature database from FortiSandbox if the FortiSandbox database on page 2091 is enabled. 

l If a user attempts to download the file again, the FortiGate will either block or allow the download depending on the FortiSandbox verdict. 

This example uses the inline AV scan strategy with a Windows executable sample file, and assumes that the scan profile has already been configured in FortiSandbox. See Verify the FortiSandbox Analysis in the FortiSandbox Administration Guide for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/1409e8f884a0d9a08011434491e7e8f338706786aaa63edf480836d1e4a209cc.jpg)


# To test the AV profile with a Windows executable sample file:

1. Integrate the FortiGate with the FortiSandbox appliance using the Security Fabric (see Configuring sandboxing on page 4027). 

2. Update the AV profile to use inline scanning (see FortiSandbox appliance inline scanning). 

3. On the PC, go to the FortiGuard website, hover over the Windows Executable link, right-click, and select the browser’s option to copy the link. 

4. Open another browser tab, paste the URL, and append the URL with &s=<string>, such as https://filegen.fortinet.com/v1/sandbox-file?file_name=windows.exe&s=ftnt. 

Every file download attempt from the FortiGuard website downloads a new file. Downloading a file with same <string> ensures that the downloaded file is the same, and not a new file. A file named windows.exe starts to download. 

Since inline AV scanning is in use, the client's file is held while it is sent to FortiSandbox for inspection. During this time, the FortiGate may apply client comforting (see Protocol options on page 1926) by leaking a certain amount of bytes at a certain time interval to the client. 

Once a verdict is returned from FortiSandbox, the appropriate action (allow or block) is performed on the held file. If there is an error connecting to the FortiSandbox or a timeout on the FortiSandbox scanning the file within the default 50 seconds, the file can be passed, logged, or blocked based on FortiGate's configuration. In this example, the action is set to the default (log-only), which allows the file to be downloaded if FortiSandbox takes more than 50 seconds to present a verdict. 

In the first attempt, the windows.exe file is downloaded on the client’s PC if FortiSandbox takes more than 50 seconds for scanning the file, after which the FortiGate encounters a scan timeout. 

a. To change the FortiSandbox error and timeout settings in the AV profile, enter the following in the CLI: 

```txt
config antivirus profile edit <name> set fortisandbox-error-action {ignore | log-only | block} set fortisandbox-timeout-action {ignore | log-only | block} next end 
```

<table><tr><td>fortisandbox-error-action
{ignore | log-only | block}</td><td>Set the action to take if FortiSandbox inline scanning encounters an error reaching the FortiSandbox:
· ignore: take no action
· log-only: log the FortiSandbox inline scan error, but allow the file (default)
· block: block the file upon FortiSandbox inline scan error</td></tr><tr><td>fortisandbox-timeout-action {ignore | log-only | block}</td><td>Set the action to take if FortiSandbox inline scanning encounters a scan timeout:
· ignore: take no action
· log-only: log the FortiSandbox inline scan timeout, but allow the file (default)
· block: block the file upon FortiSandbox inline scan timeout</td></tr></table>

# 5. Verify the AV log:

```txt
execute log filter category 2 # execute log display date=2023-11-01 time=11:30:45 eventtime=1698863444363194189 tz=-0700" logid="0209008225" type="utm" subtype="virus" eventtype="inline-block" level="notice" vd="root" policyid=1 poluuid="6f2b2dee-478a-51ee-e9c3-b7218be554fe" policytype="policy" msg="Inline Block scan timeout." action="monitored" service="HTTPS" sessionid=946497 srcip=192.168.1.110 dstip=149.5.234.147 srcport=57497 dstport=443 srccountry="Reserved" dstcountry="France" srcintf="internal1" srcintfrole="undefined" dstintf="wan1" dstintfrole="wan" srcuuid="a051eeb2-5284-51ee-99d0-d8b19cb7439d" dstuuid="6c43f8d6-478a-51ee-95d8-31177232e869" proto=6 direction="incoming" filename="windows.exe" quarskip="No-quarantine-for-inline-block-error" url="https://filegen.fortinet.com/v1/sandbox-file?file_name=windows.exe&s=ftnt profile="default" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36" httpmethod="GET" analyticssubmit="false" icbaction="timeout" crscore=50 craction=2 crlevel="critical" 
```

6. After FortiSandbox finishes scanning the file (typically between one to three minutes), attempt to redownload the file using the same URL and separator (https://filegen.fortinet.com/v1/sandboxfile?file_name=windows.exe&s $=$ ftnt). 

7. The file is now blocked by the FortiGate, and a High Security Alert block page appears in the PC's browser. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/c2f035ea858704271855a80c0e63dc1be085d162183821a4c54263c58e36b2be.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/4dae32f8aec282128d2fbf6211a079503fbee06392bb3e1dc23f09f91bf13a27.jpg)


# High Security Alert

file?file name=windows.exe&s=ftnt 

http://www.fortinet.com/ve? 

vn=FSA%2FRISK MEDIUM 

# 8. Verify the AV log again.

a. In the GUI, go to Log & Report $>$ Security Events and select the AntiVirus card. Select the log entry and click Details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/0fcc2a1c3f89069fdda34ddc1c857bd2a9de2109a90b5202bdeb3c5ea4fc4a8e.jpg)


b. In the CLI, enter the following: 

```txt
execute log filter category 2 # execute log display date=2023-11-01 time=11:46:34 eventtime=1698864393856143209 tz=-0700" logid="0211009234" type="utm" subtype="virus" eventtype="infected" level="warning" vd="root" policyid=1 poluuid="6f2b2dee-478a-51ee-e9c3-b7218be554fe" policytype="policy" msg="File reported infected by Sandbox." action="blocked" service="HTTPS" sessionid=946497 srcip=192.168.1.110 dstip=149.5.234.147 srcport=57497 dstport=443 srccountry="Reserved" dstcountry="France" srcintf="internal1" srcintfrole="undefined" dstintf="wan1" dstintfrole="wan" srcuuid="a051eeb2-5284-51ee-99d0-d8b19cb7439d" dstuuid="6c43f8d6-478a-51ee-95d8-31177232e869" proto=6 direction="incoming" filename="windows.exe" 
```

```txt
checksum="b0693ac0" quarskip="No-skip" virus="FSA/RISK_MEDIUM" viruscat="Virus"
dtype="fortisandbox" ref="http://www.fortinet.com/ve?vn=FSA%2FRISK_MEDIUM" virusid=9
url="https://filegen.fortinet.com/v1/sandbox-file?file_name=windows.exe&s=ftnt"
profile="default" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36" httpmethod="GET"
analyticscksum="44c43fc7e1af2071d035bc50871c12bf03f207427ad7094090eb038490ccaa68"
analyticsssubmit="false" crscore=10 craction=2 crlevel="medium" 
```

# Proxy mode stream-based scanning

In proxy mode, AV scanning is processed as follows: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/9d35b276cacda7fafadc141b8f1eb24cc4c959d8f81454c437789b8102ac7bd0.jpg)


# Can the file be scanned by in-process scan?

l This is determined by the WAD daemon. 

l In-process scan can be used for simple AV configurations to quickly scan a file without handing it off to another process. 

l The following, more complex feature sets cannot be processed by in-process scan: 

l AV engine AI scan 

l DLP 

l Quarantine 

l FortiGuard outbreak prevention, external block list, and EMS external feed 

l Content disarm 

# Scan mode?

l To configure the scan mode: 

```txt
config antivirus profile  
edit <name>  
set feature-set proxy  
set scan-mode {default | legacy}  
next  
end 
```

```txt
default Enable stream-based scanning (default).   
legacy Disable stream-based scanning. 
```

# Is AV engine AI scan enabled?

l When enabled, supported files (such as EXE, PDF, and MS Office) are forwarded to the scanunit scan. 

l AV engine AI scan is enabled by default. To disable it: 

```txt
config antivirus settings set machine-learning-detection disable end 
```

# Is the file supported by stream-based scan?

l Stream-based scan supports the following archive file types: ZIP, GZIP, BZIP2, TAR, and ISO (ISO 9660). 

l In FortiOS 7.0, stream-based scan is supported in HTTP(S), FTP(S), and SCP/SFTP. 

l In FortiOS 6.4 and 6.2, stream-based scan is only supported in HTTP(S). 

l Stream-based scan does not support HTTP POST. 

l Stream-based scan is not supported when the following features are enabled: 

l DLP 

l Quarantine 

l FortiGuard outbreak prevention, external block list, and EMS external feed 

l Content Disarm 

l If a file is not supported, it is buffered and sent to scanunit for scanning. 

# Is the file an oversized archive file?

l An oversized archive file is a compressed file that is oversized according to the following setting: 

```ruby
config firewallprofile-protocol-options edit<profile> config<protocol> setoversize-limit <size> end next   
end 
```

l If the file is not oversized, it is buffered and sent to scanunit for scanning. 

# Notes

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

Stream-based scans: 

l Are performed with no oversize limits on a best effort basis. 

l Can inspect the contents of large archive files without buffering the entire file. 

l Decompress and scan the entire archive. 

l Can cache infected scan results and clean the scan results (this is enabled by default): 

```txt
config antivirus settings
    set cache-infection-result enable
    set cache-clean-result enable
end 
```

Legacy scan mode: 

l Used to disable stream-based scanning for troubleshooting purposes. 

l Limited by the oversize and uncompressed-oversize limits: 

```ruby
config firewallall profile-protocol-options
edit <profile>
    config <protocol>
        set oversize-limit <size>
            set uncompressed-oversize-limit <size>
        end
    next
end 
```

# TCP windows

Some file transfer applications can negotiate large TCP windows. For example, WinSCP can negotiate an initial TCP window size of about 2 GB. 

The TCP window options can be used to prevent overly large initial TCP window sizes, helping avoid channel flow control issues. It allows stream-based scan's flow control to limit peers from sending data that exceeds a policy's configured oversize limit. 


To configure TCP window size options:


config firewallprofile-protocol-optionsedit <string>config{http|ftp|ssh|cifs}set stream-based-uncompressed-limit <integer>set tcp-window-type {auto-tuning | system | static | dynamic}set tcp-window-size <integer>set tcp-window-minimum <integer>set tcp-window-maximum <integer>endnextend   
{http|ftp|ssh|cifs} ·http: Configure HTTP protocol options.ftp: Configure FTP protocol options.ssh: Configure SFTP and SCP protocol options.cifs: Configure CIFS protocol options.   
stream-based-uncompressedlimit <integer> The maximum stream-based uncompressed data size that will be scanned,in MB (default $= 0$ (unlimited)).Stream-based uncompression used only under certain conditions.).   
tcp-window-type {auto-tuning |system|static|dynamic} The TCP window type to use for this protocol. auto-tuning:Allow the system to auto-tune TCP window size (default). system:Use the system default TCP window size for this protocol. static:Manually specify the TCP window size. dynamic:Vary the TCP window size based on available memory within the limits configured in tcp-window-minimum and tcp-window-maximum.   
tcp-window-size <integer> The TCP static window size (65536 - 16777216, default = 262144). This option is only available when tcp-window-type is static.   
tcp-window-minimum <integer> The minimum TCP dynamic window size (65536 - 1048576, default = 131072). This option is only available when tcp-window-type is dynamic.   
tcp-window-maximum <integer> The maximum TCP dynamic window size (1048576 - 16777216, default = 8388608). This option is only available when tcp-window-type is dynamic. 

# Flow mode stream-based scanning

In flow mode with AV engine 7.0, FortiOS automatically uses stream-based antivirus scanning for HTML and Javascript files. The AV engine determines the necessary amount of file payload to buffer and scans the partial buffer in certain instances, eliminating the need to cache the entire file, and potentially improving memory usage. 

Prior to AV engine 7.0, flow AV operates in a hybrid mode where the IPS engine will attempt an in-process AV scan by default. If the built-in AV engine in the IPS process indicates a full scan is required, the file is sent to the scanunit process for a full scan. In this scenario, the whole file is cached before scanunit can begin scanning the file. 

With this stream-based AV scanning enhancement, the built-in AV engine in the IPS process can attempt to scan HTML and Javascript files as it buffers the file. This provides better performance and potentially less memory usage overall compared to a full scan. 

The full antivirus scanning method is retained for file types and configurations unsupported by streambased scanning. 

The following table summarizes the types of scans and when they are automatically used: 

Default antivirus l Automatically uses stream-based scanning in flow mode for HTML and scan Javascript files. 

l Automatically scans other supported files using the flow DB. 

l Triggers a legacy scan for unsupported configurations and file types. 

Full antivirus scan l Automatically used for files types unsupported by default antivirus scans. 

l Automatically used when any of the following antivirus scanning features are enabled: 

l Machine learning-based malware detection (set machine-learningdetection) 

l Extreme antivirus database (set use-extreme-db) 

l Antivirus PUP/PUA grayware checks 

l Mobile malware database (set mobile-malware-db) 

l External block list (set external-blocklist) 

l EMS external feed 

l FortiGuard outbreak prevention 

l Automatically used when any of the following scanning features are used: 

l Data loss prevention (DLP) 

l File filter 

# Example

When the default antivirus scan is used, the AV engine uses stream-based scanning to partially buffer the file and scan it: 

```txt
diagnose debug application ipsengine 0x1000  
diagnose sys scanunit debug all  
diagnose debug enable 
```

```txt
[flav-402] open file size: 68, ftype: 0  
[flav-402] flowav config allows quickscan: yes  
[flav-402] fsaenabled=0 fsa_mode=2  
[flav-402] heur=0 (0) bz2=1 fsa_ft=0 grayware=0 scantypes: 1  
[flav-402] av_flow_write_0 flavctx=0x7f35a61a1000, buflen=68, rc = 2  
[flav-402] file is infected or suspicious. Wait until file close due to av_exempt enabled  
[flav-402] ips_avscan_file_close  
[flav-402] [118]: quickscan_close() flavctx=0x7f35a61a1000, rc = 2  
[flav-402] [118]: cached length 0, flow_bytes 68  
[flav-402] [118]: virus EICAR_TEST_FILE detected!  
[flav-402] quickscandestroy(), flow Writes=1, flow_bytes=68, flavctx=0x7f35a61a1000  
[flav-402] [118]: quickscan finalized with action 1  
[flav-402] ips_avscan_file_close, action=1  
[flav-402] ips_avscan_filedestroy 
```

The above debug is taken while a user attempts to download an EICAR file. Partial buffering occurred and the file is scanned inside the IPS engine. 

When the default antivirus scan (stream-based scanning) cannot be used for a file, the full antivirus scan is used, and the IPS engine buffers the entire file before sending it to scanunit for scanning: 

```txt
# diagnose debug application ipsengine 0x1000
# diagnose sys scanunit debug all
# diagnose debug enable
...
[flav-496] [41]: quickscan_close() flavctx=0x7fdfc41a1000, rc = -7
[flav-496] [41]: file requires fullscan
[flav-496] attempting switch to fullscan
[flav-496] successfully switched to fullscan
[flav-496] got FlowAV fullscan request: query_id=41 view_id=3 file_size=12939
[flav-496] quickscandestroy(), flow Writes=10, flow_bytes=12939, flavctx=0x7fdfc41a1000
su 2388 open 
```

The Flow AV statistics monitor can be used to view whether the default or full (legacy) scan method was used: 

```yaml
# diagnose test app ipsmonitor 24
pid: 23498 from 20240404-09:23:05 to 20240404-09:23:59
av_failopen: enabled
FlowAV mmap : 0
FlowAV file open : 0
FlowAV timeout : 0
FlowAV req success : 0
FlowAV req fail : 0
FlowAV req retry success : 0
FlowAV req retry fail : 0
FlowAV bypassed scan : 0
FlowAV buffer scan : 0
FlowAV file scan : 0
FlowAV interface file open : 0
FlowAV interface file close : 0 
```

```txt
FlowAV interface file destroy : 0  
FlowAV ignored files : 0  
FlowAV legacy scan : 1  
FlowAV default scan : 1 
```

# Databases

The antivirus scanning engine uses a virus signatures database to record the unique attributes of each infection. The antivirus scan searches for these signatures and when one is discovered, the FortiGate determines if the file is infected and takes action. 

All FortiGates have the normal antivirus signature database. Some models have additional databases that you can use. The database you use depends on your network and security needs, and on your FortiGate model. 

The extended virus definitions database is the default setting and provides comprehensive antivirus protection. Entry-level and some mid-range FortiGates cannot support the extreme database. The FortiGate 200G is the lowest model that supports the extreme database. All VMs support the extreme database. The use-extreme-db setting is only available on models that support the extreme database. 

<table><tr><td>Extended</td><td>This is the default setting. This database includes currently spreading viruses, as determined by the FortiGuard Global Security Research Team, plus recent viruses that are no longer active. These viruses may have been spreading within the last year but have since nearly or completely disappeared.</td></tr><tr><td>Extreme</td><td>This includes the extended database, plus a large collection of zoo viruses. These are viruses that have not spread in a long time and are largely dormant. Some zoo viruses might rely on operating systems and hardware that are no longer widely used.</td></tr></table>

# To change the antivirus database:

```ruby
config antivirus settings
    set use-extreme-db {enable | disable}
end 
```

# FortiSandbox database

The Use FortiSandbox database setting in the Antivirus profile enables the FortiGate’s antivirus engine to receive the latest malware signatures discovered by FortiSandbox that is stored inside FortiSandbox’s malware database. By enabling Use FortiSandbox database, FortiGate uses these signatures from the malware database along with its existing antivirus signature database for scanning.The antivirus engine scan searches for the malware signature database and antivirus signature database in tandem to check for a match. Once a signature match is discovered, the FortiGate determines if the file is infected and takes action. 

The malware signature database supplements the existing antivirus signature database on the FortiGate. This setting is useful if a FortiSandbox solution (either FortiGate Sandbox Cloud, FortiSandbox Cloud, or the FortiSandbox appliance) is deployed. 

If you have multiple FortiGates deployed and FortiSandbox is in use, if Use FortiSandbox database is enabled in the Antivirus profile, it will enable all FortiGates to download the malware signature database from your FortiSandbox. This can prevent zero-day attacks discovered by the FortiSandbox. FortiSandbox can also be configured to submit its malware signature database with Fortinet Inc. Community by enabling the required Contribute settings under your scan profile. See Scan Profile Advanced Tab in the FortiSandbox Administration Guide for information on the scan profile. 

FortiGuard labs later release the required submitted signatures in the form of Antivirus updates which can be downloaded by the FortiGates worldwide through FortiGuard updates. See Configuring FortiGuard updates on page 3822. 

# To enable using the FortiSandbox database in an antivirus profile in the GUI:

1. Go to Security Profile $>$ AntiVirus. 

2. Select the default profile and click Edit. 

3. Under the APT Protection Options, enable Use FortiSandbox database. 

4. Click OK to save the changes. 

5. Apply this default profile to the respective firewall policy. 

# To enable using the FortiSandbox database in an antivirus profile in the CLI:

```txt
config antivirus profile edit "default" set analytics-db enable next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2a9ad99cd409e6ea2e84c52ca561ce67c0271c96f1bd041459767b4e94c5556b.jpg)


It is best practice to keep the analytics-db enabled. 

# To use the antivirus profile in a firewall policy:

```txt
config firewall policy edit 1 set name "policyid-1" set srcintf "lan" set dstintf "wan" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set ssl-ssh-profile "certificate-inspection" set av-profile "default" set nat enable next end 
```

Once the Antivirus profile is configured to use the FortiSandbox database and submit files to FortiSandbox, and the antivirus profile is used in a firewall policy, the sharing of malware database from the FortiSandbox to the FortiGate needs to be configured. For information on submitting files to FortiSandbox, see Using FortiSandbox post-transfer scanning with antivirus on page 2093. 

The configuration depends on the type of FortiSandbox in use. The table below shows key differences in configuration: 

<table><tr><td>Type of FortiSandbox</td><td>Malware database sharing with the FortiGate</td></tr><tr><td>FortiSandbox</td><td rowspan="2">Enabled using the Global network. See Global Network in the FortiSandbox Administration Guide.</td></tr><tr><td>Appliance/FortiSandbox VM (On-Premise)</td></tr><tr><td>FortiSandbox Cloud (PaaS)</td><td>Enabled by default.</td></tr><tr><td>FortiGate Cloud Sandbox (SaaS)</td><td>Enabled by default.</td></tr></table>

# Advanced configurations

This section includes the following: 

l Using FortiSandbox post-transfer scanning with antivirus on page 2093 

l Using FortiSandbox inline scanning with antivirus on page 2095 

l Using FortiNDR inline scanning with antivirus on page 2110 

l Malware external feed from EMS on page 2113 

l CIFS support on page 2116 

# Using FortiSandbox post-transfer scanning with antivirus

Antivirus profiles can submit potential zero-day viruses to FortiSandbox for inspection. Based on FortiSandbox's analysis, the FortiGate can supplement its own antivirus database with FortiSandbox's threat intelligence to detect files determined as malicious or suspicious. This augments the FortiGate antivirus with zero-day detection. 

FortiSandbox can be used with antivirus in both proxy-based and flow-based inspection modes. The FortiGate first examines the file for any known viruses. When a match is found, the file is tagged as known malware. If no match is found, the files are forwarded to FortiSandbox using the following options: 

l All Supported Files: all files matching the file types defined in the scan profile of the FortiSandbox are forwarded. 

l Suspicious Files Only: files classified by the antivirus as having any possibility of active content are forwarded to FortiSandbox. When using FortiGate Cloud Sandbox, we recommend selecting this option due to its submission limits. 

l None: files are not forwarded to FortiSandbox. 

For more information, see Configuring sandboxing on page 4027. 

# To enable FortiSandbox inspection in an antivirus profile:

1. Go to Security Profiles $>$ AntiVirus. 

2. Create, edit, or clone an antivirus profile. 

3. In the APT Protection Options section, set Send Files to FortiSandbox for Inspection to either Suspicious Files Only or All Supported Files. 

4. Optionally, for Do not submit files matching types, click the $^ +$ to exclude certain file types from being sent to FortiSandbox. 

5. Optionally, for Do not submit files matching file name patterns, click the $^ +$ to enter a wildcard pattern to exclude files from being sent to FortiSandbox. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/2bade2eba9552974fbaff511f452bd13d5a71421c9360156a94a1eed029d312c.jpg)


6. Enable Use FortiSandbox Database. 

7. Click OK. 

# FortiGate diagnostics

# To view the detection count:

```txt
# diagnose test application quarantined 7   
Total:0   
Statistics: vfid:0,detected:2,clean:1252,risk_low:6,risk_med:2,risk_high:1,limitReached:0 
```

# To verify the address is configured correctly:

```txt
# diagnose test application quarantined 1
...
fortisandbox-fsb1 is enabled: analytics, realtime=yes, taskfull=no
addr=172.18.52.154/514, source-ip=0.0.0.0, keep-alive=no. ssl_opt=3, hmac_alg=0 
```

# To run the diagnostics for real-time debugging:

```txt
diagnose debug application quarantined -1 # diagnose debug enable 
```

# To check the FortiGate Cloud server status:

```txt
diagnose test application forticldd 3 Active APTServer status: up 
```

# To view FortiGate Cloud Sandbox submission statistics for advanced debugging:

```markdown
# diagnose test application quarantined 2 
```

# FortiSandbox diagnostics

# To run the OFTP debug for advanced debugging:

```txt
diagnose-debug device <client serial number> 
```

# Using FortiSandbox inline scanning with antivirus

FortiSandbox inline scanning can be used in proxy and flow mode. When inline scanning is enabled, the client's file is held while it is sent to FortiSandbox for inspection. During this time, the FortiGate may apply client comforting (see Protocol options on page 1926). For example, leaking a certain amount of bytes at a certain time interval to the client. Once a verdict is returned, the appropriate action (allow or block) is performed on the held file. If there is an error connecting to the FortiSandbox or a timeout on the FortiSandbox scanning the file, the file can be passed, logged, or blocked based on FortiGate's configuration. For more information, see Configuring sandboxing on page 4027. 

When using FortiSandbox inline scanning in flow mode, you can utilize sandboxing alongside other flowmode features, such as IPS; streamlining security operations by improving threat detection capabilities without the need to switch to proxy mode. 

This topic describes how to configure the FortiSandbox inline scanning as follows: 

l FortiSandbox appliance inline scanning on page 2096 

l Configuring proxy-mode FortiSandbox inline scanning on page 2097 

l FortiGuard AI-based Inline Malware Prevention Service on page 2101 

l FortiSandbox scanning error and timeout actions on page 2105 

l Verifying flow-mode FortiSandbox inline scanning for HTTP actions on page 2106 

l Verifying flow-mode FortiSandbox inline scanning for FTP actions on page 2108 

l Verifying flow-mode FortiSandbox inline scanning for POP3 actions on page 2109 

# FortiSandbox appliance inline scanning

Inline scanning requires a FortiSandbox appliance running version 4.2 or later, and the FortiSandbox must be reachable by port 4443. See Understanding Inline Block feature in the FortiSandbox Best Practices for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/14fe8777f9dfc708bdf4c0a94b2d8a0b038e1c93bb86058e93a3c8e21a2537f3.jpg)


FortiSandbox inline scanning is disabled by default. FortiSandbox inline scanning is best used in conjunction with AV engine scanning since there is a higher rate of detection by using both at the same time. 

# To enable FortiSandbox inline scanning:

```txt
config system fortisandbox  
set status enable  
set inline-scan {enable | disable}  
set server <fortisandbox_server_ip>  
end 
```

# To configure the FortiSandbox scanning options in an antivirus profile:

```tcl
config antivirus profile
edit <name>
set feature-set {proxy | flow}
set fortisandbox-mode {inline | analytics-suspicious | analytics-everything}
set fortisandbox-error-action {ignore | log-only | block}
set fortisandbox-timeout-action {ignore | log-only | block}
set fortisandbox-max-upload <integer>
set fortisandbox-scan-timeout <integer>
config {http | ftp | imap | pop3 | smtp | mapi | cifs | ssh}
set av-scan {disable | block | monitor}
set fortisandbox {disable | block | monitor}
end
next
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>feature-set {proxy | flow}</td><td>Set the inline scanning mode type.</td></tr><tr><td>fortisandbox-mode {inline | analytics-suspicious | analytics-everything}</td><td>Set the FortiSandbox scan mode: 
• inline: FortiSandbox inline scanning 
• analytics-suspicious: FortiSandbox post-transfer scanning; submit supported files if heuristics or other methods determine they are suspicious 
• analytics-everything: FortiSandbox post-transfer scanning; submit supported files and known infected files (default)</td></tr><tr><td>fortisandbox-error-action {ignore | log-only | block}</td><td>Set the action to take if FortiSandbox inline scanning encounters an error reaching the FortiSandbox:</td></tr><tr><td></td><td>·ignore: Allow the file to pass, do not log the error.
·log-only: Allow the file to pass, but log the connection error.
(Default)
·block: Block the file if a sandboxing error occurs.</td></tr><tr><td>fortisandbox-timeout-action
{ignore | log-only | block}</td><td>Set the action to take if FortiSandbox inline scanning encounters a scan timeout:
·ignore: Allow the file to pass, do not log the timeout.
·log-only: Allow the file to pass, but log the timeout event. (Default)
·block: Block the file if the scan times out.</td></tr><tr><td>fortisandbox-max-upload
&lt;integer&gt;</td><td>Set the maximum size of files that can be uploaded to FortiSandbox (1 - 396, default = 10).</td></tr><tr><td>fortisandbox-scan-timeout
&lt;integer&gt;</td><td>FortiSandbox inline scan timeout, in seconds (30 - 180, default = 60).</td></tr><tr><td>av-scan {disable | block | monitor}</td><td>Enable the antivirus scan service. Set to block or monitor to work with FortiSandbox (default = disable).</td></tr><tr><td>fortisandbox {disable | block | monitor}</td><td>Set the protocol level parameter for FortiSandbox file scanning:
·disable (default), block, and monitor are available for inline scanning
·disable (default) and monitor are available for post-transfer scanning</td></tr></table>

# Configuring proxy-mode FortiSandbox inline scanning

This example assumes that Inline Block Policy is already enabled in FortiSandbox for the FortiGate with selected risk levels (see FortiGate devices in the FortiSandbox Administration Guide for more information). The inline block policy in this example blocks all risk levels: malicious, high risk, medium risk, and low risk. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/1468dea4f25c4c2a152484e9850ba775a1ee0370e0b94bc951dbf071909ac925.jpg)


# To configure proxy-mode FortiSandbox inline scanning in the GUI:

1. Enable FortiSandbox inline scanning globally: 

```txt
config system fortisandbox  
set status enable  
set inline-scan enable  
set server "172.18.70.76"  
end 
```

2. Configure the antivirus profile: 

a. Go to Security Profiles $>$ AntiVirus and click Create New. 

b. Set the Feature set to Proxy-based. 

c. Enable the protocols to inspect. 

d. Enable AntiVirus scan and set it to Block. 

e. Enable Send files to FortiSandbox for inspection and set the Action to Block. The Scan strategy appears as Inline because it was configured in the CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/e33f5346c585a830418eea42c7080367e511a867d6780e4cba320b12dc32651b.jpg)


f. Click OK. 

# To configure proxy-mode FortiSandbox inline scanning in the CLI:

1. Enable FortiSandbox inline scanning globally: 

```txt
config system fortisandbox  
set status enable  
set inline-scan enable  
set server "172.18.70.76"  
end 
```

2. Configure the antivirus profile: 

```txt
config antivirus profile  
edit "Inline_scan_demo"  
set feature-set proxy  
set fortisandbox-mode inline  
config http  
set av-scan block  
set fortisandbox block  
end  
config ftp  
set av-scan block  
set fortisandbox block  
end  
config imag  
set av-scan block  
set fortisandbox block 
```

```txt
end   
config pop3 set av-scan block set fortisandbox block   
end   
config smtp set av-scan block set fortisandbox block   
end   
config mapi set av-scan block set fortisandbox block   
end   
config cifs set av-scan block set fortisandbox block   
end   
config ssh set av-scan block set fortisandbox block   
end   
next   
end 
```

# To verify that infected files are blocked inline:

1. On a client, open a web browser and download an infected file. 

2. The file is held while being scanned by FortiSandbox. Once FortiSandbox determines that file's risk level is not tolerated by the inline block policy, the FortiGate drops the connection and displays a replacement message that the file cannot be downloaded. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a73e2ce6-e8a7-45bb-ae63-4310ce40abc1/173967aec122fc43eed9fe0ed9e895c431d55faa64d839265c2b8c687702c6c7.jpg)


# High Security Alert

http://www.fortinet.com/ve?vn=Trojan 

3. In FortiOS, view the antivirus log. 

l In the GUI, go to Log & Report $>$ Security Events and click the AntiVirus card. 

l In the CLI: 

```txt
execute log filter category 2  
# execute log display  
1 logs found. 
```