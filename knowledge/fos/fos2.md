```txt
set arp-suppression enable next end 
```

3. Configure the local interface and EVPN settings within the VXLAN settings: 

```txt
config system vxlan  
edit "vxlan1"  
set interface "loopback1"  
set vni 1000  
set evpn-id 100  
next  
end 
```

4. Configure the EVPN settings within the BGP settings: 

```txt
config router bgp  
set as 65001  
set router-id 1.1.1.1  
set ibgp-multipath enable  
set recursive next-hop enable  
set graceful_restart enable  
config neighbor  
edit "172.25.160.101"  
set ebgp-enforce-multihop enable  
set next-hop-self enable  
set next-hop-self-vpvv4 enable  
set soft-reconfiguration enable  
set soft-reconfiguration-evpn enable  
set remote-as 65001  
next  
end  
config network  
edit 1  
set prefix 1.1.1.1 255.255.255.255  
next  
end 
```

172.27.16.237 is the WAN IP address of the VTEP2 FortiGate. 

5. Configure the software switch: 

```txt
config system switch-interface edit "sw1" set vdom "root" set member "port2" "vxlan1" set intra-switch-policy explicit next end 
```

6. Configure the software switch interface settings: 

```txt
config system interface  
edit "sw1"  
set vdom "root"  
set ip 172.18.1.253 255.255.255.0  
set allowaccess ping  
set type switch  
next  
end 
```

7. Configure the firewall policies between the member interfaces in the software switch: 

```txt
config firewall policy  
edit1 set srcintf"port2" set dstintf"vxlan1" set action accept set srcaddr"all" set dstaddr"all" set schedule"always" set service"ALL" next  
edit2 set srcintf"vxlan1" set dstintf"port2" set action accept set srcaddr"all" set dstaddr"all" set schedule"always" set service"ALL" next  
end 
```

# To configure the VTEP2 FortiGate:

1. Configure the loopback interface: 

```txt
config system interface edit "loopback2" set vdom "root" set ip 2.2.2.2 255.255.255.255 set allowaccess ping https ssh http set type loopback next end 
```

2. Configure the EVPN settings: 

```tcl
config system evpn  
edit 100  
set rd "100:100"  
set import-rt "1:1"  
set export-rt "1:1" 
```

```txt
setip-local-learning enable setarp-suppression enable next end 
```

3. Configure the local interface and EVPN settings within the VXLAN settings: 

```txt
config system vxlan  
edit "vxlan1"  
set interface "loopback2"  
set vni 1000  
set evpn-id 100  
next  
end 
```

4. Configure the EVPN settings within the BGP settings: 

```txt
config router bgp  
set as 65001  
set router-id 2.2.2.2  
set ibgp-multipath enable  
set recursive next-hop enable  
set graceful_restart enable  
config neighbor  
edit "172.25.160.100"  
set ebgp-enforce-multihop enable  
set next-hop-self enable  
set next-hop-self-vpvv4 enable  
set soft-reconfiguration enable  
set soft-reconfiguration-evpn enable  
set remote-as 65001  
next  
end  
config network  
edit 1  
set prefix 2.2.2.2 255.255.255.255  
next  
end 
```

172.27.16.236 is the WAN IP address of the VTEP1 FortiGate. 

5. Configure the software switch: 

```txt
config system switch-interface edit "sw1" set vdom "root" set member "port2" "vxlan1" set intra-switch-policy explicit next end 
```

6. Configure the software switch interface settings: 

```txt
config system interface  
edit "sw1"  
set vdom "root"  
set ip 172.18.1.254 255.255.255.0  
set allowaccess ping  
set type switch  
next  
end 
```

7. Configure the firewall policies between the member interfaces in the software switch: 

```txt
config firewall policy  
edit1 set srcintf"port2" set dstintf"vxlan1" set action accept set srcaddr"all" set dstaddr"all" set schedule"always" set service"ALL" next  
edit2 set srcintf"vxlan1" set dstintf"port2" set action accept set srcaddr"all" set dstaddr"all" set schedule"always" set service"ALL" next  
end 
```

# To verify the MP-BGP EVPN status on the VTEP1 FortiGate:

1. From a host computer with IP address 172.18.1.11, perform the following. 

a. Check the ARP cache: 

```txt
arp Address 172.18.1.253 
```

```txt
HWtype HWaddress ether 50:00:00:03:00:01 
```

```txt
Flags Mask Iface C ens3 
```

b. Ping the host computer with IP address 172.18.1.33: 

```batch
ping 172.18.1.33 -c 4  
PING 172.18.1.33 (172.18.1.33) 56(84) bytes of data.  
64 bytes from 172.18.1.33: icmp_seq=1 ttl=64 time=1325 ms  
64 bytes from 172.18.1.33: icmp_seq=2 ttl=64 time=319 ms  
64 bytes from 172.18.1.33: icmp_seq=3 ttl=64 time=3.96 ms  
64 bytes from 172.18.1.33: icmp_seq=4 ttl=64 time=1.66 ms  
--- 172.18.1.33 ping statistics --- 
```

4 packets transmitted, 4 received, $0\%$ packet loss, time 3007ms rt t min/avg/max/mdev = 1.660/412.614/1325.209/542.530 ms 

c. Check the ARP cache again: 

```txt
arp Address HwType HwAddress Flags Mask Iface 172.18.1.33 ether 00:50:00:00:07:00 C ens3 172.18.1.253 ether 50:00:00:03:00:01 C ens3 
```

2. On the VTEP1 FortiGate, run the switch and VXLAN debug commands. 

a. Verify the forwarding database for vxlan1: 

```txt
# diagnose sys vxlanfdb list vxlan1  
mac=00:00:00:00:00:00 state=0x0082 remote_ip=2.2.2.2 port=4789 vni=1000 ifindex0  
mac=00:50:00:00:07:00 state=0x0082 remote_ip=2.2.2.2 port=4789 vni=1000 ifindex0  
totalfdb num: 2 
```

b. Verify the forwarding database statistics for vxlan1: 

```txt
# diagnose sys vxlan fdb stat vxlan1
fdb_table_size=256 fdb_table_used=2fdb_entry=2fdb_max_depth=1cleanupidx=0 c2 
```

c. Verify the bridging information for sw1: 

```txt
diagnose netlink brctl name host sw1 show bridge control interface sw1 host. fdb: hash size=32768, used=5, num=5, depth=1, gc_time=4, ageing_time=3, arp-sups Bridge sw1 host table port no device devname mac addr tl attributes 2 15 vxlan1 00:00:00:00:00:00 28 Hit(28) 2 15 vxlan1 00:50:00:00:07:00 18 Hit(18) 2 15 vxlan1 82:51:d1:44:bf:93 0 Local Static 1 4 port2 00:50:00:00:06:00 14 Hit(14) 1 4 port2 50:00:00:03:00:01 0 Local Static 
```

3. Run the BGP EVPN commands and observe the route type 2 (MAC/IP advertisement route) and route type 3 (inclusive multicast Ethernet tag route). 

a. Verify the BGP L2 VPN EVPN summary information: 

```txt
get router info bgp evpn summary VRF 0 BGP router identifier 1.1.1.1, local AS number 65001 BGP table version is 2 1 BGP AS-PATH entries 0 BGP community entries Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/Pd 172.25.160.1014 65001 9 9 1 0 0 00:04:02 3 Total number of neighbors 1 
```

b. Verify the BGP L2 VPN EVPN network information: 

get router info bgp evpn network Network Next Hop Metric LocPrf Weight RouteTag Path Route Distinguisher: 100:100 (Default for VRF 0) $\text{串} >$ [2][0][48][00:50:00:00:06:00][0]/72 1.1.1.1 0 100 32768 0 i<-/> $\text{串} >$ [2][0][48][00:50:00:00:06:00][32][172.18.1.11]/104 1.1.1.1 0 100 32768 0 i<-/> $\text{串} >$ i[2][0][48][00:50:00:00:07:00][0]/72 2.2.2.2 0 100 0 0 i<-/> $\text{串} >$ i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104 2.2.2.2 0 100 0 0 i<-/> $\text{串} >$ [3][0][32][1.1.1.1]/80 1.1.1.1 0 100 32768 0 i<-/> $\text{串} >$ i[3][0][32][2.2.2.2]/80 2.2.2.2 0 100 0 0 i<-/> Network Next Hop Metric LocPrf Weight RouteTag Path Route Distinguisher: 100:100 (received from VRF 0) $\text{串} >$ i[2][0][48][00:50:00:00:07:00][0]/72 2.2.2.2 0 100 0 0 i<-/> $\text{串} >$ i[2][0][48][00:50:00:00:07:00][32][192.18.1.33]/104 2.2.2.2 0 100 0 0 i<-/> $\text{串} >$ i[3][0][32][2.2.2.2]/80 2.2.2.2 0 100 0 0 i<-/> 

c. Verify the BGP L2 VPN EVPN context: 

```txt
get router info bgp evpn context L2VPN EVPN context for VRF 0  
ID 100 vlan-based, RD is [100:100]  
Import RT: RT:1:1  
Export RT: RT:1:1  
Bridge domain 0 VNI 1000  
Encapsulation 8(VXLAN)  
Source interface loopback1  
Source address 1.1.1.1 
```

d. Verify the BGP L2 VPN EVPN information for VRF 0: 

get router info bgp evpn vrf 0 Network Next Hop Metric LocPrf Weight RouteTag Path Route Distinguisher: 100:100 (Default for VRF 0) $\begin{array}{rlr}{\ast >[2][0][48][00:50:00:00:06:00][0]/72} & {} & {}\\ {1.1.1.1} & 0} & {100} & {32768} & {0i <   - / >}\\ {1.1.1.1} & 0} & {100} & {32768} & {0i <   - / >}\\ {\ast >i[2][0][48][00:50:00:00:07:00][0]/72} & {} & {}\\ {2.2.2.2} & 0} & {100} & 0 & {0i <   - / >}\\ {\ast >i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104} & {} & {}\\ {2.2.2.2} & 0} & {100} & 0 & {0i <   - / >}\\ {\ast >[3][0][32][1.1.1.1]/80} & {} & {} \end{array}$ 

<table><tr><td></td><td>1.1.1.1</td><td>0</td><td>100</td><td>32768</td><td>0 i&lt;-/&gt;</td><td></td></tr><tr><td colspan="6">*i[3][0][32][2.2.2.2]/80</td><td></td></tr><tr><td></td><td>2.2.2.2</td><td>0</td><td>100</td><td>0</td><td>0 i&lt;-/&gt;</td><td></td></tr><tr><td>Network</td><td>Next Hop</td><td>Metric</td><td>LocPrf</td><td>Weight</td><td>RouteTag</td><td>Path</td></tr><tr><td colspan="6">Route Distinguisher: 100:100 (received from VRF 0)</td><td></td></tr><tr><td colspan="6">*i[2][0][48][00:50:00:00:07:00][0]/72</td><td></td></tr><tr><td></td><td>2.2.2.2</td><td>0</td><td>100</td><td>0</td><td>0 i&lt;-/&gt;</td><td></td></tr><tr><td colspan="6">*i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104</td><td></td></tr><tr><td></td><td>2.2.2.2</td><td>0</td><td>100</td><td>0</td><td>0 i&lt;-/&gt;</td><td></td></tr><tr><td colspan="6">*i[3][0][32][2.2.2.2]/80</td><td></td></tr><tr><td></td><td>2.2.2.2</td><td>0</td><td>100</td><td>0</td><td>0 i&lt;-/&gt;</td><td></td></tr></table>

e. Verify the BGP L2 VPN EVPN information for RD 100:100: 

<table><tr><td colspan="6"># get router info bgp evpn rd 100:100</td></tr><tr><td>Network</td><td>Next Hop</td><td>Metric</td><td>LocPrf</td><td>Weight</td><td>RouteTag Path</td></tr><tr><td colspan="6">Route Distinguisher: 100:100 (Default for VRF 0)</td></tr><tr><td colspan="6">*&gt; [2][0][48][00:50:00:00:06:00][0]/72</td></tr><tr><td></td><td>1.1.1.1</td><td>0</td><td>100</td><td>32768</td><td>0 i &lt;-/&gt;</td></tr><tr><td colspan="6">*&gt; [2][0][48][00:50:00:00:06:00][32][172.18.1.11]/104</td></tr><tr><td></td><td>1.1.1.1</td><td>0</td><td>100</td><td>32768</td><td>0 i &lt;-/&gt;</td></tr><tr><td colspan="6">*&gt;i[2][0][48][00:50:00:00:07:00][0]/72</td></tr><tr><td></td><td>2.2.2.2</td><td>0</td><td>100</td><td>0</td><td>0 i &lt;-/&gt;</td></tr><tr><td colspan="6">*&gt;i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104</td></tr><tr><td></td><td>2.2.2.2</td><td>0</td><td>100</td><td>0</td><td>0 i &lt;-/&gt;</td></tr><tr><td colspan="6">*&gt; [3][0][32][1.1.1.1]/80</td></tr><tr><td></td><td>1.1.1.1</td><td>0</td><td>100</td><td>32768</td><td>0 i &lt;-/&gt;</td></tr><tr><td colspan="6">*&gt;i[3][0][32][2.2.2.2]/80</td></tr><tr><td></td><td>2.2.2.2</td><td>0</td><td>100</td><td>0</td><td>0 i &lt;-/&gt;</td></tr><tr><td>Network</td><td>Next Hop</td><td>Metric</td><td>LocPrf</td><td>Weight</td><td>RouteTag Path</td></tr><tr><td colspan="6">Route Distinguisher: 100:100 (received from VRF 0)</td></tr><tr><td colspan="6">*&gt;i[2][0][48][00:50:00:00:07:00][0]/72</td></tr><tr><td></td><td>2.2.2.2</td><td>0</td><td>100</td><td>0</td><td>0 i &lt;-/&gt;</td></tr><tr><td colspan="6">*&gt;i[2][0][48][00:50:00:00:07:00][31][172.18.1.33]/104</td></tr><tr><td></td><td>2.2.2.2</td><td>0</td><td>100</td><td>0</td><td>0 i &lt;-/&gt;</td></tr><tr><td colspan="6">*&gt;i[3][0][32][2.2.2.2]/80</td></tr><tr><td></td><td>2.2.2.2</td><td>0</td><td>100</td><td>0</td><td>0 i &lt;-/&gt;</td></tr></table>

f. Verify the neighbor EVPN advertised routes for 172.25.160.101: 

<table><tr><td>Network</td><td>Next Hop</td><td>Metric</td><td>LocPrf</td><td>Weight</td><td>RouteTag</td><td>Path</td></tr><tr><td colspan="7">Route Distinguisher: 100:100 (Default for VRF 0) (Default for VRF 0)</td></tr><tr><td colspan="7">*i[2][0][48][00:50:00:00:06:00][0]/72</td></tr><tr><td></td><td>1.1.1.1</td><td></td><td>100</td><td>32768</td><td></td><td>0 i &lt;-/&gt;</td></tr><tr><td colspan="7">*i[2][0][48][00:50:00:00:06:00][32][172.18.1.11]/104</td></tr><tr><td></td><td>1.1.1.1</td><td></td><td>100</td><td>32768</td><td></td><td>0 i &lt;-/&gt;</td></tr></table>

$\text{>i[3][0][32][1.1.1.1]/80}$ 1.1.1.1 100 32768 0 i<-/> Total number of prefixes 3 

g. Verify the neighbor EVPN received routes for 172.25.160.101: 

get router info bgp neighbors 172.25.160.101 received-routes evpn  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal, S Stale  
Origin codes: i - IGP, e - EGP, ? - incomplete  
Network Next Hop Metric LocPrf Weight RouteTag Path  
Route Distinguisher: 100:100 (received from VRF 0) (received from VRF 0) $\mathbf{\nabla}^{*}\mathbf{i}[2][0][48][00:50:00:00:07:00][0]/72$ 2.2.2.2 100 0 0 i<-/> $\mathbf{\nabla}^{*}\mathbf{i}[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104$ 2.2.2.2 100 0 0 i<-/> $\mathbf{\nabla}^{*}\mathbf{i}[3][0][32][2.2.2.2]/80$ 2.2.2.2 100 0 0 i<-/>  
Total number of prefixes 3 

h. Verify the neighbor EVPN routes: 

get router info bgp neighbors 172.25.160.101 routes evpn  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal, S Stale  
Origin codes: i - IGP, e - EGP, ? - incomplete  
Network Next Hop Metric LocPrf Weight RouteTag Path  
Route Distinguisher: 100:100 (Default for VRF 0) (Default for VRF 0) $\ast \mathrm{i}[2][0][48][00:50:00:00:07:00][0]/72$ 2.2.2.2 0 100 0 0 i<-/> $\ast \mathrm{i}[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104$ 2.2.2.2 0 100 0 0 i<-/> $\ast \mathrm{i}[3][0][32][2.2.2.2]/80$ 2.2.2.2 0 100 0 0 i<-/>  
Route Distinguisher: 100:100 (received from VRF 0) (received from VRF 0) $\ast \mathrm{i}[2][0][48][00:50:00:00:07:00][0]/72$ 2.2.2.2 0 100 0 0 i<-/> $\ast \mathrm{i}[2][0][48][00:50:00:00:07:00][32](172.18.1.33)/104$ 2.2.2.2 0 100 0 0 i<-/> $\ast \mathrm{i}[3][0][32][2.2.2.2]/80$ 2.2.2.2 0 100 0 0 i<-/>  
Total number of prefixes 6 

4. Run the following EVPN get commands. 

a. Verify the EVPN instances: 

```txt
get 12vpn evpn instance  
EVPN instance: 100  
IP local learning enabled  
ARP suppression enabled  
HA primary  
Number of bridge domain: 1  
Bridge domain: TAGID 0 VNI 1000 ADDR 1.1.1.1 VXLAN vxlan1 SWITCH sw1 
```

b. Verify the EVPN table: 

```batch
get 12vpn evpn table
EVPN instance 100
Broadcast domain VNI 1000 TAGID 0
EVPN instance 100
Broadcast domain VNI 1000 TAGID 0
EVPN MAC table:
MAC VNI Remote Addr Binded Address
00:50:00:00:07:00 1000 2.2.2.2 172.18.1.33
1000 2.2.2.2 -EVPN IP table:
Address VNI Remote Addr MAC
172.18.1.33 1000 2.2.2.2 00:50:00:00:07:00
EVPN Local MAC table:
"Inactive" means this MAC/IP pair will not be sent to peer.
Flag code: S - Static F - FDB. Trailing * means HA
MAC Flag Status Binded Address
00:50:00:00:06:00 Active 172.18.1.11
F Active -EVPN Local IP table:
Address MAC
172.18.1.11 00:50:00:00:06:00
EVPN PEER table:
VNI Remote Addr Binded Address
1000 2.2.2.2 2.2.2.2 
```

5. Run the proxy ARP diagnose command: 

```txt
diagnose ip parp list Address Hardware Addr Interface 172.18.1.33 00:50:00:00:07:00 sw1 
```

# VXLAN troubleshooting

The following commands can be used to troubleshoot VXLAN connectivity: 

diagnose sys vxlan fdb list <VXLAN_interface> 

diagnose sys vxlan fdb stat <VXLAN_interface> 

diagnose netlink brctl name host <switch_interface> 

diagnose sniffer packet any 'udp and port 4789' 4 0 l 

diagnose debug enable 

diagnose debug flow filter port 4789 

diagnose debug flow trace start <repeat_#> 

# Topology

The following topology is used as an example configuration to demonstrate VXLAN troubleshooting steps. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/033e4c7aa4b535045110a947048d8b742aa51c215c1fd0c2489f3d4ce812b686.jpg)


In this example, two FortiGates are configured as VXLAN tunnel endpoints (VTEPs). A VXLAN is configured to allow L2 connectivity between the networks behind each FortiGate. The VXLAN interface and port6 are placed on the same L2 network using a software switch (sw100). An L2 network is formed between PC1 and PC2. 

The VTEPs have the following MAC address tables: 

<table><tr><td>Interface/endpoint</td><td>VTEP 1</td><td>VTEP 2</td></tr><tr><td>vxlan100</td><td>7e:f2:d1:84:75:0f</td><td>ca:fa:31:23:8d:c1</td></tr><tr><td>port6</td><td>00:0c:29:4e:5c:1c</td><td>00:0c:29:d0:3e:0d</td></tr><tr><td>sw100</td><td>00:0c:29:4e:5c:1c</td><td>00:0c:29:d0:3e:0d</td></tr></table>

The MAC address of PC1 is 00:0c:29:90:4f:bf. The MAC address of PC2 is 00:0c:29:f0:88:2c. 

# To configure the VTEP 1 FortiGate:

1. Configure the local interface: 

```txt
config system vxlan  
edit "vxlan100"  
set interface "port2"  
set vni 100  
set remote-ip "192.168.2.87"  
next  
end 
```

2. Configure the interface settings: 

```txt
config system interface  
edit "port2"  
set vdom "root"  
set ip 192.168.2.86 255.255.255.0  
set allowaccess ping https ssh http fabric  
next  
edit "vxlan100"  
set vdom "root"  
set type vxlan  
set interface "port2"  
next  
end 
```

3. Configure the software switch: 

```txt
config system switch-interface edit "sw100" set vdom "root" set member "port6" "vxlan100" next end 
```

4. Configure the software switch interface settings: 

```txt
config system interface  
edit "sw100"  
set vdom "root"  
set ip 10.10.100.86 255.255.255.0  
set allowaccess ping  
set type switch  
set device-identification enable  
set lldp-transmission enable  
set role lan  
next  
end 
```

# To configure the VTEP 2 FortiGate:

1. Configure the local interface: 

```txt
config system vxlan edit "vxlan100" set interface "port2" set vni 100 set remote-ip "192.168.2.86" next end 
```

2. Configure the interface settings: 

```txt
config system interface  
edit "port2"  
set vdom "root"  
set ip 192.168.2.87 255.255.255.0  
set allowaccess ping https ssh snmp http  
next  
edit "vxlan100"  
set vdom "root"  
set type vxlan  
set interface "port2"  
next  
end 
```

3. Configure the software switch: 

```txt
config system switch-interface edit "sw100" set vdom "root" set member "port6" "vxlan100" next end 
```

4. Configure the software switch interface settings: 

```txt
config system interface  
edit "sw100"  
set vdom "root"  
set ip 10.10.100.87 255.255.255.0  
set allowaccess ping  
set type switch  
set device-identification enable  
set lldp-transmission enable  
set role lan  
set snmp-index 42  
next  
end 
```

# To run diagnostics and debugs:

1. Start a ping from PC1 10.10.100.10 to PC2 10.10.100.20: 

C:\Users\fortidocs>ping 10.10.100.20   
Pinging 10.10.100.20 with 32 bytes of data: Reply from 10.10.100.20: bytes $= 32$ time $= 2$ ms TTL $= 128$ Reply from 10.10.100.20: bytes $= 32$ time $= 1$ ms TTL $= 128$ Reply from 10.10.100.20: bytes $= 32$ time $= 1$ ms TTL $= 128$ Reply from 10.10.100.20: bytes $= 32$ time $<  1$ ms TTL $= 128$ Ping statistics for 10.10.100.20: Packets: Sent $= 4$ ,Received $= 4$ ,Lost $= 0$ $(0\%)$ loss), Approximate round trip times in milli-seconds: Minimum $= 0$ ms, Maximum $= 2$ ms, Average $= 1$ ms 

2. Verify the ARP table: 

```txt
C:\Users\fortidocs>arp /a   
Interface: 10.10.100.10 --- 0x21   
Internet Address Physical Address Type   
10.10.100.20 00-0c-29-f0-88-2c dynamic   
10.10.100.86 00-0c-29-4e-5c-1c dynamic   
10.10.100.255 ff-ff-ff-ff-ff static   
224.0.0.22 01-00-5e-00-00-16 static   
224.0.0.252 01-00-5e-00-00-fc static 
```

3. Run diagnostics on the VTEP 1 FortiGate. 

a. Verify the forwarding database of VXLAN interface vxlan100: 

```txt
# diagnose sys vxlanfdb list vxlan100  
mac=00:00:00:00:00:00 state=0x0082 remote_ip=192.168.2.87 port=4789 vni=100 ifindex=6  
mac=00:0c:29:f0:88:2c state=0x0002 remote_ip=192.168.2.87 port=4789 vni=100 ifindex=6  
totalfdb num: 2 
```

The MAC address 00:0c:29:f0:88:2c is learned from PC2 10.10.100.20. 

b. Verify the summary of statistics from the VXLAN’s forwarding database: 

```python
# diagnose sys vxlanfdb stat vxlan100  
fdb_table_size=256fdb_table_used=2fdb_entry=2fdb_max_depth=1cleanupidx=0 cleanup_timer=252 
```

c. Verify the software switch’s forwarding table: 

```txt
diagnose netlink brctl name host sw100 show bridge control interface sw100 host. fdb: hash size=32768, used=6, num=6, depth=1, gc_time=4, ageing_time=3, simple=switch Bridge sw100 host table port no device devname mac addr tl attributes 1 7 port6 00:0c:29:4e:5c:1c 0 Local Static 
```

```txt
2 33 vxlan100 7e:f2:d1:84:75:0f 0 Local Static  
2 33 vxlan100 00:00:00:00:00 26 Hit(26)  
1 7 port6 00:0c:29:90:4f:bf 0 Hit(0)  
1 7 port6 00:0c:29:d0:3e:ef 7 Hit(7)  
2 33 vxlan100 00:0c:29:f0:88:2c 0 Hit(0) 
```

The MAC address of port6 is 00:0c:29:4e:5c:1c. The MAC address of vxlan100 is 7e:f2:d1:84:75:0f. The MAC address 00:0c:29:f0:88:2c of PC2 is learned from the remote network. 

4. Run diagnostics on the VTEP 2 FortiGate. 

a. Verify the forwarding database of VXLAN interface vxlan100: 

```txt
# diagnose sys vxlanfdb list vxlan100  
mac=00:00:00:00:00:00 state=0x0082 remote_ip=192.168.2.86 port=4789 vni=100 ifindex=6  
mac=00:0c:29:90:4f:bf state=0x0002 remote_ip=192.168.2.86 port=4789 vni=100 ifindex=6  
totalfdb num: 2 
```

The MAC address 00:0c:29:90:4f:bf is learned from PC1 10.10.100.10. 

b. Verify the summary of statistics from the VXLAN’s forwarding database: 

```txt
# diagnose sys vxlanfdb stat vxlan100
fdb_table_size=256fdb_table_used=2fdb_entry=2fdb_max_depth=1cleanupidx=0cleanup_timer=304 
```

c. Verify the software switch’s forwarding table: 

```txt
diagnose netlink brct1 name host sw100 show bridge control interface sw100 host. fdb: hash size=32768, used=5, num=5, depth=1, gc_time=4, ageing_time=3, simple=switch Bridge sw100 host table port no device devname mac addr tl attributes 2 50 vxlan100 00:00:00:00:00:00 10 Hit(10) 2 50 vxlan100 00:0c:29:90:4f:bf 2 Hit(2) 1 7 port6 00:0c:29:d0:3e:0d 0 Local Static 2 50 vxlan100 ca:fa:31:23:8d:c1 0 Local Static 1 7 port6 00:0c:29:f0:88:2c 0 Hit(0) 
```

The MAC address of port6 is 00:0c:29:d0:3e:0d. The MAC address of vxlan100 is ca:fa:31:23:8d:c1. The MAC address 00:0c:29:90:4f:bf of PC1 is learned from the remote network. 

5. Perform a sniffer trace on the VTEP 1 FortiGate to view the life of the packets as they pass through the FortiGate: 

```markdown
# diagnose sniffer packet any 'host 10.10.100.20 or (udp and host 192.168.2.87)' 4 Using Original Sniffing Mode interfaces=[any] filters=[host 10.10.100.20 or (udp and host 192.168.2.87)]  
2022-11-04 14:35:18.567602 port6 in arp who-has 10.10.100.20 tell 10.10.100.10  
2022-11-04 14:35:18.567629 vxlan100 out arp who-has 10.10.100.20 tell 10.10.100.10  
2022-11-04 14:35:18.567642 port2 out 192.168.2.86.4804 -> 192.168.2.87.4789: udp 68  
2022-11-04 14:35:18.567658 sw100 in arp who-has 10.10.100.20 tell 10.10.100.10  
2022-11-04 14:35:18.568239 port2 in 192.168.2.87.4789 -> 192.168.2.86.4789: udp 68 
```

```txt
2022-11-04 14:35:18.568263 vxlan100 in arp reply 10.10.100.20 is-at 00:0c:29:f0:88:2c  
2022-11-04 14:35:18.568272 port6 out arp reply 10.10.100.20 is-at 00:0c:29:f0:88:2c  
2022-11-04 14:35:18.568425 port6 in 10.10.100.10 -> 10.10.100.20: icmp: echo request  
2022-11-04 14:35:18.568435 vxlan100 out 10.10.100.10 -> 10.10.100.20: icmp: echo request  
2022-11-04 14:35:18.568443 port2 out 192.168.2.86.4805 -> 192.168.2.87.4789: udp 82  
2022-11-04 14:35:18.568912 port2 in 192.168.2.87.4789 -> 192.168.2.86.4789: udp 68  
2022-11-04 14:35:18.568925 vxlan100 in arp who-has 10.10.100.10 tell 10.10.100.20  
2022-11-04 14:35:18.568935 port6 out arp who-has 10.10.100.10 tell 10.10.100.20  
2022-11-04 14:35:18.568945 sw100 in arp who-has 10.10.100.10 tell 10.10.100.20  
2022-11-04 14:35:18.569070 port6 in arp reply 10.10.100.10 is-at 00:0c:29:90:4f:bf  
2022-11-04 14:35:18.569076 vxlan100 out arp reply 10.10.100.10 is-at 00:0c:29:90:4f:bf  
2022-11-04 14:35:18.569081 port2 out 192.168.2.86.4806 -> 192.168.2.87.4789: udp 68  
2022-11-04 14:35:18.569417 port2 in 192.168.2.87.4789 -> 192.168.2.86.4789: udp 82  
2022-11-04 14:35:18.569427 vxlan100 in 10.10.100.20 -> 10.10.100.10: icmp: echo reply  
2022-11-04 14:35:18.569431 port6 out 10.10.100.20 -> 10.10.100.10: icmp: echo reply 
```

In the output, the following packet sequence is seen on the FortiGate: 

a. The FortiGate receives an ARP request from PC1 10.10.100.10 on port6. 

b. The ARP request is forwarded to vxlan100 on the same software switch, where it gets encapsulated and sent out as a UDP port 4789 packet on port2. 

c. A reply is received on port2 from the remote VTEP with the ARP response encapsulated in UDP port 4789 again. 

d. The ARP reply is forwarded back out of port6 to PC1. 

e. PC1 sends the ICMP request using the same steps. 

6. Perform the same sniffer trace filter with a level 6 verbose level. In this example, the packet capture is converted into a Wireshark file. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/854d686df0b8ea9bd62ca4579678616d773b0c20ddba3c2a4d8f38ec8a3dce68.jpg)


The packet that leaves the physical port2 is encapsulated in UDP and has a VXLAN header with VNI 100 as the identifier. There is an additional 50 B overhead of the UDP encapsulated VXLAN packets as opposed to the unencapsulated packets (for example, packet 4 versus packets 1 and 2). 

# DNS

Domain name system (DNS) is used by devices to locate websites by mapping a domain name to a website’s IP address. 

A FortiGate can serve different roles based on user requirements: 

l A FortiGate can control what DNS server a network uses. 

l A FortiGate can function as a DNS server. 

FortiGuard Dynamic DNS (DDNS) allows a remote administrator to access a FortiGate's Internet-facing interface using a domain name that remains constant even when its IP address changes. 

FortiOS supports DNS configuration for both IPv4 and IPv6 addressing. When a user requests a website, the FortiGate looks to the configured DNS servers to provide the IP address of the website in order to know which server to contact to complete the transaction. 

The FortiGate queries the DNS servers whenever it needs to resolve a domain name into an IP address, such as for NTP or web servers defined by their domain names. 

The following topics provide information about DNS: 

l Important DNS CLI commands on page 316 

l DNS domain list on page 321 

l FortiGate DNS server on page 323 

l DDNS on page 343 

l DNS latency information on page 348 

l DNS over TLS and HTTPS on page 350 

l Transparent conditional DNS forwarder on page 354 

l Interfaces in non-management VDOMs as the source IP address of the DNS conditional forwarding server on page 358 

l DNS session helpers on page 360 

l DNS troubleshooting on page 362 

# Important DNS CLI commands

DNS settings can be configured with the following CLI command: 

```tcl
config system dns
set primary <ip_address>
set secondary <ip_address>
set protocol {cleartext dot doh}
set ssl-certificates <string>
set server-hostname <hostname>
set domain <domains>
set ip6-primary <ip6_address>
set ip6-secondary <ip6_address>
set timeout <integer> 
```

```txt
set retry <integer>   
set dns-cache-limit <integer>   
set dns-cache-ttl <integer>   
set cache-notfound-responses {enable | disable}   
set interface-select-method {auto | sdwan | specify}   
set interface <interface>   
set source-ip <class_ip>   
set source-ip-interface <string>   
set root-servers <DNS root name server IP address>   
set server-select-method {least-rtt | failover}   
set alt-primary <ip_address>   
set alt-secondary <ip_address>   
set log {disable | error | all}   
set fqdn-cache-ttl <integer>   
set fqdn-min-refresh <integer>   
set fqdn-max-refresh <integer>   
end 
```

For a FortiGate with multiple logical CPUs, you can set the DNS process number from 1 to the number of logical CPUs. The default DNS process number is 1. 

```txt
config system global set dnsproxy-worker-count <integer> end 
```

# DNS protocols

The following DNS protocols can be enabled: 

l cleartext: Enable clear text DNS over port 53 (default). 

l dot: Enable DNS over TLS. 

l doh: Enable DNS over HTTPS. 

For more information, see DNS over TLS and HTTPS on page 350. 

# cache-notfound-responses

When enabled, any DNS requests that are returned with NOT FOUND can be stored in the cache. The DNS server is not asked to resolve the host name for NOT FOUND entries. By default, this option is disabled. 

# dns-cache-limit

Set the number of DNS entries that are stored in the cache (0 to 4294967295, default $= 5 0 0 0$ ). Entries that remain in the cache provide a quicker response to requests than going out to the Internet to get the same information. 

# dns-cache-ttl

The duration that the DNS cache retains information, in seconds (60 to 86400 (1 day), default = 1800). 

# fqdn-cache-ttl

FQDN cache time to live (TTL), in seconds (0 - 86400, default $= 0$ ). 

This is the amount of time an FQDN's address record can live if not refreshed. This setting applies globally, across all VDOMs, to FQDNs that have unspecified firewall address cache-ttl settings. If the cache-ttl value is configured for an FQDN address, it will supersede the fqdn-cache-ttl setting for that address. 

For example, configure the FQDN cache TTL on the global VDOM: 

```txt
config system dns set fqdn-cache-ttl 2000 end 
```

```txt
# diagnose test application dnsproxy 6 
```

```txt
...
vfid=0 name=test.bb.com ver=IPv4 wait_list=0 timer=985 min ttl=1000 cache ttl=2000 slot=-1 num=1
wildcard=0
1.1.1.1 (ttl=1000:991:1991)
vfid=0 name=*.google.com ver=IPv4 wait_list=0 timer=0 min ttl=0 cache ttl=2000 slot=-1 num=0
wildcard=
...
... 
```

Change the cache TTL in a VDOM for a specific address: 

```txt
config firewall address edit"test.bb.com" set cache-ttl 1000 next   
end 
```

```txt
sudo global diagnose test application dnsproxy 6  
...  
vfid=0 name=test.bb.com ver=IPv4 wait_list=0 timer=864 min ttl=1000 cache ttl=1000 slot=-1 num=1  
wildcard=0  
1.1.1.1 (ttl=1000:870:1870)  
vfid=0 name=*.google.com ver=IPv4 wait_list=0 timer=0 min ttl=0 cache ttl=2000 slot=-1 num=0  
wildcard=1  
... 
```

# fqdn-min-refresh

FQDN cache minimum refresh time, in seconds (10 - 3600, default $= 6 0$ ). 

An FQDN normally requeries for updates according to the lowest TTL interval returned from all the DNS records in a DNS response. The FortiGate has a default minimum refresh interval of 60 seconds; if a TTL interval is shorter than 60 seconds, it still requires a minimum of 60 seconds for the FortiGate to requery for new addresses. The fqdn-min-refresh setting changes the interval. The settings could be shortened if there are FQDNs that require fast resolutions based on a short TTL interval. 

For example, if fqdn_min_refresh is unspecified: 

# diagnose test application dnsproxy 3 worker idx:0 ... FQDN: min_refresh $= 60$ max_refresh $= 3600$ ... # diagnose test application dnsproxy 6 worker idx:0 vfid $\coloneqq 0$ name $\equiv$ aa.com ver $\equiv$ IPv4 wait_list $\equiv 0$ timer $= 28$ min ttl $= 20$ cache ttl $= 0$ slot $= -1$ num $= 1$ wildcard $= 0$ 23.202.195.114 (ttl $= 20:0:0$ 

The min_refresh is the default value of 60 seconds. Although the min_ttl (TTL returned) value is shorter, the FortiGate only requeries for updates based on the min_refresh value. the timer value is the countdown until the next refresh is triggered. The FortiGate triggers a refresh slightly earlier than the larger of the min_ refresh or min_ttl value. 

If fqdn_min_refresh is configured: 

config system dns set fqdn-min-refresh 20   
end   
# diagnose test application dnsproxy 3 worker idx:0 FQDN: min_refresh $= 20$ max_refresh $= 3600$ 

```txt
# diagnose test application dnsproxy 6  
worker idx: 0  
vfid=0 name=aa.com ver=IPv4 wait_list=0 timer=8 min ttl=20 cache ttl=0 slot=-1 num=1 wildcard=0  
23.202.195.114 (ttl=20:14:14) 
```

This setting can be used in combination with fqdn-cache-ttl and cache-ttl to send more frequent queries and store more resolved addresses in cache. This is useful in scenarios where the FQDN has many resolutions and changes very frequently. 

# fqdn-max-refresh

FQDN cache maximum refresh time, in seconds (3600 - 86400, default = 3600). 

The fqdn-max-refresh setting is used to control the global upper limit of the FQDN refresh timer. FQDN entries with a TTL interval that is longer than the fqdn-max-refresh value will have their refresh timer 

reduced to this upper limit. This allows the FortiGate to dictate the upper limit in querying for DNS updates for its FQDN addresses. 

# VDOM DNS

When the FortiGate is in multi-vdom mode, DNS is handled by the management VDOM. However in some cases, administrators may want to configure custom DNS settings on a non-management VDOM. For example, in a multi-tenant scenario, each VDOM might be occupied by a different tenant, and each tenant might require its own DNS server. For more information on VDOM DNS, see Interfaces in non-management VDOMs as the source IP address of the DNS conditional forwarding server on page 358. 


To configure a custom VDOM within a non-management VDOM:


```txt
config vdom  
edit <vdom>  
    config system vdom-dns  
    set vdom-dns enable  
    set primary <primary_DNS>  
    set secondary <secondary_DNS>  
    set protocol {cleartext dot doh}  
    set ip6-primary <primary_IPv6_DNS>  
    set ip6-secondary <secondary_IPv6_DNS>  
    set source-ip <IP_address>  
    set interface-select-method {auto | sdwan | specify}  
end  
next  
end 
```

# Source IP interface

Use the source-ip-interface option to synchronize the DNS setting across a cluster. 

In this example, a private DNS is used. Port2 is configured with an IP address, and the private DNS is configured to use the IP address for port2 as its source IP address. 

# To set the source IP interface for a private DNS:

1. Configure port2 with an IP address. You can either specify an IP address or configure the interface to receive an IP address from a DHCP server. 

Example fixed IP address configuration: 

```txt
config system interface  
edit "port2"  
set vdom "vdom1"  
set ip 10.1.100.1 255.255.255.0  
set allowaccess ping https ssh snmp http telnet  
set type physical  
set snmp-index 4 
```

```txt
set secondary-IP enable next end 
```

Example DHCP configuration: 

```txt
config system interface edit "port2" set mode dhcp next end 
```

2. Configure port2 as the source IP interface for DNS: 

```txt
config system dns set primary 172.17.254.148 set secondary 172.17.254.151 set source-ip-interface "port2" end 
```

3. Sniff port2: 

```txt
diagnose sniffer packet port2 "" 3.336987 10.1.100.1.2264 -> 172.17.254.148.53: udp 43 
```

# DNS domain list

You can configure up to eight domains in the DNS settings using the GUI or the CLI. 

When a FortiGate requests a URL that does not include an FQDN, FortiOS resolves the URL by traversing through the DNS domain list and performing a query for each domain until the first match is found. 

By default, FortiGates use FortiGuard's DNS servers: 

l Primary: 96.45.45.45 

l Secondary: 96.45.46.46 

You can also customize the DNS timeout time and the number of retry attempts. 

# To configure a DNS domain list in the GUI:

1. Go to Network $>$ DNS. 

2. Set DNS Servers to Specify. 

3. Configure the primary and secondary DNS servers as needed. 

4. In the Local Domain Name field, enter the first domain (sample.com in this example). 

5. Click the $^ +$ to add more domains (example.com and domainname.com in this example). You can enter up to eight domains. 

6. Configure additional DNS protocol and IPv6 settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/646bc839785efb67a9fe28a6577c3936013e0eb088b5a4d3adc820aef8abfe08.jpg)


# 7. Click Apply.

# To configure a DNS domain list in the CLI:

```batch
config system dns set primary 96.45.45.45 set secondary 96.45.46.46 set domain "sample.com" "example.com" "domainname.com" end 
```

# Verify the DNS configuration

In the following example, the local DNS server has the entry for host1 mapped to the FQDN of host1.sample.com, and the entry for host2 is mapped to the FQDN of host2.example.com. 

# To verify that the DNS domain list is configured:

1. Open the FortiGate CLI. 

2. Enter execute ping host1. 

The system returns the following response: 

PING host1.sample.com (1.1.1.1): 56 data bytes 

As the request does not include an FQDN, FortiOS traverses the configured DNS domain list to find a match. Because host1 is mapped to the host1.sample.com, FortiOS resolves host1 to sample.com, the first entry in the domain list. 

3. Enter execute ping host2. 

The system returns the following response: 

PING host2.example.com (2.2.2.2): 56 data bytes 

FortiOS traverses the domain list to find a match. It first queries sample.com, the first entry in the domain list, but does not find a match. It then queries the second entry in the domain list, example.com. Because host2 is mapped to the FQDN of host2.example.com, FortiOS resolves host2 to example.com. 

# DNS timeout and retry settings

The DNS timeout and retry settings can be customized using the CLI. 

```txt
config system dns
set timeout <integer>
set retry <integer>
end 
```

```txt
timeout <integer> The DNS query timeout interval, in seconds (1 - 10, default = 5).  
retry <integer> The number of times to retry the DNS query (0 - 5, default - 2). 
```

# FortiGate DNS server

You can create local DNS servers for your network. Depending on your requirements, you can either manually maintain your entries (primary DNS server), or use it to refer to an outside source (secondary DNS server). 

A local, primary DNS server requires that you to manually add all URL and IP address combinations. Using a primary DNS server for local services can minimize inbound and outbound traffic, and access time. Making it authoritative is not recommended, because IP addresses can change, and maintaining the list can become labor intensive. 

A secondary DNS server refers to an alternate source to obtain URL and IP address combinations. This is useful when there is a primary DNS server where the entry list is maintained. 

FortiGate as a DNS server also supports TLS and HTTPS connections to a DNS client. See DNS over TLS and HTTPS on page 350 for details. 

DNS over QUIC (DoQ) and DNS over HTTP3 (DoH3) are supported in proxy mode inspection for transparent and local-in explicit modes. See DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes on page 2245 for details. 

See Basic DNS server configuration example on page 327 for a sample configuration. 

By default, DNS server options are not available in the FortiGate GUI. 

# To enable DNS server options in the GUI:

1. Go to System $>$ Feature Visibility. 

2. Enable DNS Database in the Additional Features section. 

3. Click Apply. 

# To configure the FortiGate as a DNS server in the GUI:

1. Go to Network $>$ DNS Servers. 

2. Enable DNS services on an interface: 

a. In the DNS Service on Interface table, click Create New. 

b. Configure the following: 

<table><tr><td>Interface</td><td>Select the interface to enable DNS service on.</td></tr><tr><td>Mode</td><td>Set the DNS server mode: 
· Recursive: The system first checks for the requested record in the shadow DNS database. If the record is not found locally, the query is then forwarded to the system&#x27;s DNS server for further lookup. This mode ensures a comprehensive search for the requested record, utilizing both local and system DNS resources. 
· Non-Recursive: Search is restricted to the Public DNS database only. If the requested record is not found, the query will not be forwarded to the system&#x27;s DNS server. This mode is useful when you need to limit queries strictly to local resources. 
· Forward to System DNS: The local DNS database is bypassed and all queries are forwarded directly to the system&#x27;s DNS server. This is beneficial when you need to rely solely on system-level DNS resources for resolving queries. 
· Resolver: As a resolver, the FortiGate can directly interact with root name servers, TLD name servers, and finally authoritative name servers to resolve DNS queries. The FortiGate will iterate through these DNS servers to get the final IP address for the FQDN, as opposed to forwarding the request to external resolvers in forwarder mode for example. Clients can then use the FortiGate as their DNS server to perform DNS resolution. See FortiGate as a recursive DNS resolver on page 330 for more information.</td></tr><tr><td>DNS Filter</td><td>Apply a DNS filter profile to DNS server. This option is not available when Mode is Non-Recursive. See Applying DNS filter to FortiGate DNS server on page 2240 for more information.</td></tr><tr><td>DNS over HTTPS</td><td>Enable DNS over HTTPS (DoH). DoH is a method of performing DNS resolution over a secure HTTPS connection. See DNS over TLS and HTTPS on page 350 for more information</td></tr><tr><td>DNS over HTTP3</td><td>Enable DNS over HTTP3 (DoH3). DoH3 is a method of performing DNS resolution over an HTTP3 connection. See DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes on page 2245 for more information</td></tr></table>

DNS over QUIC 

Enable DNS over QUIC (DoQ). DoQ is a method of performing DNS resolution over a QUICK UDP Internet Connection (QUIC) connection. See DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes on page 2245 for more information 

c. Click OK. 

3. Build the DNS database: 

a. In the DNS Database table, click Create New. 

b. Configure the following: 

<table><tr><td>Type</td><td>Select the zone type:
·Primary: The primary DNS zone, to manage entries directly.
·Secondary: The secondary DNS zone, to import entries from other DNS zones. The purpose of a secondary DNS zone is to provide redundancy and load balancing. If the primary DNS server fails, the secondary DNS server can continue to resolve queries for the domain.</td></tr><tr><td>View</td><td>Select the zone view:
·Shadow: This type of DNS zone is designed for both internal and external clients, allowing them to resolve DNS queries with the recursive DNS server on FortiGate. It creates a shadow of your public DNS records within your private network.
·Public: This type of DNS zone is intended to serve external clients only, allowing them to resolve DNS queries with the non-recursive DNS server on FortiGate. It contains records that map the domain names of your publicly accessible services to their respective IP addresses. These records are propagated across the internet, allowing anyone in the world to find and connect to your services.
·Proxy: This special type of shadow DNS zone is specifically designed for explicit proxy. It allows the explicit proxy to perform DNS lookups using a local database, providing faster and more efficient resolution of domain names. Internal users can experience improved performance and reduced latency when accessing websites and online services through the explicit proxy.</td></tr><tr><td>DNS Zone</td><td>The name of the DNS zone.</td></tr><tr><td>Domain Name</td><td>The domain name.</td></tr><tr><td>Hostname of Primary DNS</td><td>The domain name of the default DNS server for this zone. This option is only available when Type is Primary.</td></tr><tr><td>IP of Primary</td><td>The IP address of the primary DNS server. This option is only available when Type is Secondary.</td></tr><tr><td>Contact Email Address</td><td>The email address of the administrator for this zone. You can specify only the username, such as admin, or the full email address, such as admin@test.com. When using only a username, the domain of the email is the zone. This option is only available when Type is Primary.</td></tr><tr><td>TTL</td><td>The default time-to-live value for the entries of this DNS zone. This option is only available when Type is Primary.</td></tr><tr><td>Authoritative</td><td>Enabling Authoritative makes this server is the primary and sole source of information for this specific DNS zone. It prevents the FortiGate from seeking DNS records further upstream. Enabling authoritative is not recommended.</td></tr><tr><td>DNS Forwarder</td><td>A DNS forwarder routes DNS queries to specific servers based on the domain name. Specify one or two DNS zone forwarder IP addresses. Use the CLI to add more than two DNS forwarder addresses.</td></tr></table>

c. Add DNS entries: 

i. In the DNS Entries table, click Create New. 

ii. Configure the following: 

<table><tr><td>Type</td><td>The resource record type. The availability of the subsequent settings vary depending on the selected type.
·Address (A): This is the host type. It maps a hostname to an IPv4 address in the DNS system, allowing a browser or other client to access a server using its domain name.
·Name Server (NS): This is the name server type. It indicates which DNS server is authoritative for that domain
·Canonical Name (CNAME): This is the canonical name type. It&#x27;s used to alias one name to another.
·Mail Exchange (MX): This is the mail exchange type. It routes email to a specified mail server based on the information in the record.
·IPv6 Address (AAAA): This is the IPv6 host type. Similar to the A record, but it maps a hostname to an IPv6 address.
·IPv4 Pointer (PTR): This is the pointer type for IPv4. It provides a mapping of the IP address to a hostname, essentially the reverse of what an A record does.
·IPv6 Pointer (PTR): This is the pointer type for IPv6. It functions similarly to the IPv4 PTR record, but for IPv6 addresses.</td></tr><tr><td>TTL</td><td>The time-to-live for this entry.</td></tr></table>

iii. Click OK. 

d. Click OK. 

# To configure the FortiGate as a DNS server in the CLI:

# 1. Configure DNS servers:

```tcl
config system dns-server  
edit <name>  
    set dnsfilter-profile {string}  
    set doh {enable | disable}  
    set doh3 {enable | disable}  
    set doq {enable | disable}  
    set mode {recursive | non-recursive | forward-only}  
next  
end 
```

See config system dns-server in the CLI reference for a comprehensive list of commands. 

# 2. Configure DNS database:

```tcl
config system dns-database  
edit <name>  
set authoritative {enable | disable}  
set contact {string}  
set domain {string}  
set forwarder {user}  
set primary-name {string}  
set ttl {integer}  
set type {primary | secondary}  
set view {shadow | public | shadow-ztna | proxy}  
config dns-entry  
edit <id>  
set status {enable | disable}  
set type {A | NS | CNAME | MX | AAAA | PTR | PTR_V6}  
set ttl {integer}  
set ip {ipv4-address-any}  
set ipv6 {ipv6-address}  
set hostname {string}  
set canonical-name {string}  
next  
end  
next 
```

See config system dns-database in the CLI reference for a comprehensive list of commands. 

# Basic DNS server configuration example

This section describes how to create a non-authoritative primary DNS server. The interface mode is recursive so that, if the request cannot be fulfilled, the external DNS servers will be queried. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/6fca5daa9f7845fa9d65966f790c801a41be1bf19d817c2917c5e25c1879a8d9.jpg)


In this example, the Local site is configured as a non-authoritative primary DNS server. 

# To configure FortiGate as a primary DNS server in the GUI:

1. Go to Network $>$ DNS Servers. 

2. In the DNS Database table, click Create New. 

3. Set Type to Primary. 

4. Set View to Shadow. 

The View setting controls the accessibility of the DNS server. If you select Public, external users can access or use the DNS server. If you select Shadow, only internal users can use it. 

5. Enter a DNS Zone, for example, WebServer. 

6. Enter the Domain Name of the zone, for example, example.com. 

7. Enter the Hostname of the DNS server, for example, corporate. 

8. Enter the Contact Email Address for the administrator, for example, admin@example.com. 

9. Disable Authoritative. 

New DNS Zone 

Type 

View 

DNS Zone 

Domain Name 

Hostname of Primary DNS 

Contact Email Address 

TTL(86400 seconds) 

Authoritative 

DNS Forwarder 

Primary Secondary 

ShadowPublic 

WebServer 

example.com 

corporate 

admin@example.com 

1 

0 

0 

0 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/fa3091f32267e7928a82f4edc8230497c3c9045e14e584caed9aabb97998b06b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/73d68631630ab988be345da2bf839f64f7cda724b3cf5c180eaf6a607a92b9d4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/87bb57b82ee35d7d8419cbd03973351fffe782295051bfb91a1bddd0773a98fb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/e988802ec933b3c55589c38a87c9086a285047d76b25c8fc1f0d5bb108e00f98.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/a8a3ba437858078b281c3a23d49d97c92480a048ac0a3b983167f39101363c16.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/bce1568478dd60710127f5de950496b22ab9cb8588505d5435c03f40845f5fe5.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/bfc9ad34b77ce291db7e9a92268604bf173cf63bccaba93f2a59f53e06a86c55.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/c8e8fb1867b23aa38532ae91f0142aa86def7be9fec4cf49599609f0c5fe4ce1.jpg)


DNS Entries 

+ Create New 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/fbc63439f6e9c98c0a360c3229ac94d1230ba4fef6d398e95849a7f58ea62410.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/37e718fa93c588b07e870abd2400691c306cf9bbe8e503f7fa3bf738cf997dc3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/b97d4c8175667fd3621e8382f16589a6330bf509f9e5cdd73e3b03cb4fcba47b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/fdc86b9e8912294d2ad16ff7d16d941cc9e9688b6edd1c96a4639175306df818.jpg)


Status 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/1abbe8ddbea91e12ea90fb8dffc714e2db8ddbc00e58c5af3d9ee9cf78c0b15c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/8112b999640e61c4e8f63ebf5cfe91aff538bad12ec659e79b5335f6c893a0e1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/880175017eba387ae969640378464360037190c99582864d921d0f926017ac1f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/52a6512917d8f5c54fdcd1225fd36d04da7b00dfb382fc42068ee8aa7c5f1b8f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/c0eaeea4b3ac34f6abdf74484bc3631557912b088059110de56e6bd301ebce8f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/8076106eda5d13155ae0166fb2eb8871e2d5142d6acb603a0c0ea9988f0db8b5.jpg)


# 10. Add DNS entries:

a. In the DNS Entries table, click Create New. 

b. Select a Type, for example Address (A). 

c. Set the Hostname, for example web. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/02bd4a54849c85026824dd7a7708d263178dfe33c69c3d07f7381a1e9cdb11e2.jpg)


d. Configure the remaining settings as needed. The options might vary depending on the selected Type. 

e. Click OK. 

11. Add more DNS entries as needed. 

12. Click OK. 

13. Enable DNS services on an interface: 

a. Go to Network $>$ DNS Servers. 

b. In the DNS Service on Interface table, click Create New. 

c. Select the Interface for the DNS server, such as port1. 

d. Set the Mode to Recursive. 

New DNS Service 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/6574b81d1538135635b75a26915d8f01e1b5a6821a4b2e28625409030cddc3d0.jpg)


e. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/49155a3e0d71db47d773d2c915b6dfc4f8a99d5c51d4e487d1973e5df61e1779.jpg)



To configure FortiGate as a primary DNS server in the CLI:


```tcl
config system dns-database  
edit WebServer  
set domain example.com  
set type primary  
set view shadow  
set ttl 86400  
set primary-name corporate  
set contact admin@example.com  
set authoritative disable  
config dns-entry  
edit 1  
set status enable  
set hostname web  
set type A  
set ip 172.16.200.254  
next  
end  
next 
```

```txt
config system dns-server  
edit port1  
set mode recursive  
next  
end 
```

# To verify the configuration:

1. Send a DNS query for a DNS entry configured locally on the Local site FortiGate: 

```batch
C:\Users\demo>nslookup office.microsoft.com  
Server: Unknown  
Address: 172.16.200.1  
Non-authoritative answer:  
Name: web.example.com  
Address: 172.16.200.254 
```

The query is resolved to the IP address configured in the shadow DNS database on the Local site FortiGate. 

2. Send a DNS query for a domain that is not configured on the Local site FortiGate: 

```txt
C:\Users\demo>nslookup facebook.com  
Server: Unknown  
Address: 172.16.200.1  
Non-authoritative answer:  
Name: facebook.com  
Addresses: 157.240.22.35 
```

The query is resolved by the central DNS server. 

# FortiGate as a recursive DNS resolver

FortiOS supports being configured as a recursive DNS resolver. As a resolver, the FortiGate can directly interact with root name servers, Top-Level Domain (TLD) name servers, and finally authoritative name servers to resolve DNS queries. The FortiGate will iterate through these DNS servers to get the final IP address for the FQDN, as opposed to forwarding the request to external resolvers in forwarder mode for example. This can avoid hitting limitations from external resolvers which may limit the number of queries per second. Finally, clients can then use the FortiGate as their DNS server to perform DNS resolution. 

# To configure the recursive resolver mode in the CLI:

```txt
config system dns-server edit <DNS server name> set mode resolver next end 
```

# To configure recursive resolver mode in the GUI:

1. Go to Network $>$ DNS Servers. 

2. Under DNS Service on Interface, click Create New. 

3. Select the Interface to listen to DNS queries. 

4. Set the Mode to Resolver. 

5. Click OK. 

Furthermore, FortiOS also adds support for prioritizing root name servers. By default, a list of 13 public root name servers are known to the FortiGate. These DNS servers can be viewed with diagnose test application dnsproxy 19. 

Prioritized root name servers will be highlighted among the total list of root servers. Prioritized (highlighted) root servers will be queried in round robin fashion. Default (non-highlighted) root servers will only be queried if there are no prioritized root servers. 

You may configure root servers from the list of 13 default servers, or you can configure your own custom root name server. Any custom root name servers you configure will be defined with an auto-generated name. 

The root name servers can be prioritized and configured with the following: 

```txt
config system dns set primary <class IP address> set root-servers <DNS root name server IP address> end 
```

At most, two root-servers can be configured. 

# Example 1

In the following example, we will configure the FortiGate’s WAN interface (port3) in resolver mode and configure 1 DNS entry to return results for override.fortinet.com in the fortinet.com domain. 

# To configure the FortiGate as DNS resolver in the GUI:

1. Go to Network $>$ DNS Servers. 

2. Under DNS Service on Interface, click Create New. 

3. For Interface, select WAN (port3). 

4. For Mode, select Resolver. 

5. Click OK. 

6. Under DNS Database, click Create New and configure the following: 

<table><tr><td>Type</td><td>Primary</td></tr><tr><td>View</td><td>Shadow</td></tr><tr><td>DNS Zone</td><td>fortinet</td></tr><tr><td>Domain Name</td><td>fortinet.com</td></tr><tr><td>Authoritative</td><td>Disable</td></tr></table>

a. Under DNS Entries, click Create New and configure the following: 

<table><tr><td>Type</td><td>Address (A)</td></tr><tr><td>Hostname</td><td>override</td></tr><tr><td>IP Address</td><td>10.88.0.30</td></tr></table>

b. Click OK. 

7. Click OK. 


To configure the FortiGate as DNS resolver in the CLI:


```batch
config system dns-server  
edit "port3"  
set mode resolver  
next  
end  
config system dns-database  
edit "fortinet"  
set domain "fortinet.com"  
set authoritative disable  
config dns-entry  
edit 1  
set hostname "override"  
set ip 10.88.0.30  
next  
end  
next  
end 
```

# To verify:

1. On the FortiGate, enable dnsproxy debugs: 

```txt
# diagnose debug application dnsproxy -1
# diagnose debug enable 
```

2. From a client, use dig to issue a lookup for override.fortinet.com. 

```html
>dig @10.0.3.254 override.fortinet.com  
; <>>> DiG 9.16.23 <>>> @10.0.3.254 override.fortinet.com  
; (1 server found)  
;; global options: +cmd  
;; Got answer:  
;; ->HEADER<<- opcode: QUERY, status: NOERROR, id: 53910  
;; flags: qr rd ra ad; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 0  
;; QUESTION SECTION:  
;override.fortinet.com. IN A  
;; ANSWER SECTION:  
override.fortinet.com. 86400 IN A 10.88.0.30  
;; Query time: 73 msec  
;; SERVER: 10.0.3.254#53(10.0.3.254)  
;; WHEN: Tue Jul 23 17:19:47 Pacific Daylight Time 2024  
;; MSG SIZE rcvd: 55 
```

3. From the FortiGate debugs, observe the results are found locally. 

```txt
FortiGate-VM64-KVM # [worker 0] batch_on_read()-3563  
[worker 0] udp_receive_request()-3219: vfid=0, vrf=0, intf=5, len=62, alen=16, 10.0.3.2:51485=>10.0.3.254:53  
[worker 0] handle_dns_request()-2497: vfid=0 real_vfid=0 id=0xd296 req_type=3  
name=override.fortinet.com qtype=1  
[worker 0] dns_nat64_ptrLOOKUP()-272  
[worker 0] dns_nat64_update_request()-305  
[worker 0] dns_localLOOKUP_common()-2578: vfid=0, real_vfid=0, view=2,  
qname=override.fortinet.com, qtype=1, qclass=1, offset=39, map#=3 max_sz=512  
[worker 0] dnsLOOKUP_aa-zone()-627: vfid=0, fqdn=override.fortinet.com  
[worker 0] dns_local LOOKUP_common()-2630: found zone=fortinet domain=fortinet.com  
[worker 0] dnsentry_search()-507: domain=fortinet.com, name=override.fortinet.com, type=1  
[worker 0] dnsentry LOOKUP()-431: domain=fortinet.com, name=override.fortinet.com, type=1  
[worker 0] dnsentry LOOKUP()-441: found entry=override.fortinet.com  
...  
[worker 0] dns_send_response()-1626: domain=override.fortinet.com reslen=55 
```

4. From the client, use dig to issue a lookup for www.fortinet.com. 

```txt
C:\Users\smith.FORTIAD\dig @10.0.3.254 www.fortinet.com  
; <>>> DiG 9.16.23 <>>> @10.0.3.254 www.fortinet.com  
; (1 server found)  
; global options: +cmd  
; Got answer:  
; -->HEADER<-- opcode: QUERY, status: NOERROR, id: 24497  
; flags: qr rd ra ad; QUERY: 1, ANSWER: 3, AUTHORITY: 0, ADDITIONAL: 0  
; QUESTION SECTION:  
; www.fortinet.com. IN A  
; ANSWER SECTION:  
www.fortinet.com. 60 IN CNAME fortinet.96983.fortiwebcloud.net.  
fortinet.96983.fortiwebcloud.net. 60 IN CNAME ipv6.lb-2.us-west-1AWS.waas-online.net.  
ipv6.lb-2.us-west-1aws.waas-online.net. 60 IN A 54.177.212.176  
; Query time: 226 msec  
; SERVER: 10.0.3.254#53(10.0.3.254)  
; WHEN: Tue Jul 23 17:11:04 Pacific Daylight Time 2024  
; MSG SIZE rcvd: 146 
```

5. From the FortiGate debugs, observe the FortiGate makes the resolver query to each DNS name server directly to resolve the address. 

```txt
FortiGate-VM64-KVM # [worker 0] dns_query_check_timeout()-623: jiffies=60824828  
[worker 0] batch_on_read()-3563  
[worker 0] udp_receive_request()-3219: vfid=0, vrf=0, intf=5, len=57, alen=16, 10.0.3.2:52979=>10.0.3.254:53  
[worker 0] handledns_request()-2497: vfid=0 real_vfid=0 id=0x5fb1 req_type=3  
name=www.fortinet.com qtype=1  
[worker 0] dns_nat64_ptr_lookup()-272  
[worker 0] dns_nat64_update_request()-305 
```

[worker 0] dns_localLOOKUP_common()-2578: vfid=0, real_vfid=0, view=2,  
qname $\equiv$ www.fortinet.com, qtype $= 1$ , qclass $= 1$ , offset $= 34$ , map#=3  
max_sz $= 512$ [worker 0] dnsLOOKUP_aa-zone()-627: vfid $= 0$ , fqdn $\equiv$ www.fortinet.com  
[worker 0] dns_local LOOKUP_common()-2630: found zone $\equiv$ fortinet domain $\equiv$ fortinet.com  
[worker 0] dnsentry_search()-507: domain $\equiv$ fortinet.com, name $\equiv$ www.fortinet.com, type $= 1$ [worker 0] dnsentry lookup(-431: domain $\equiv$ fortinet.com, name $\equiv$ www.fortinet.com, type $= 1$ [worker 0] dnsentry lookup(-431: domain $\equiv$ fortinet.com, name $\equiv$ www.fortinet.com, type $= 5$ [worker 0] dns_send_resol_request(-1322: origin id: 0x5fb1 local id: 0x5fb1  
domain $\equiv$ www.fortinet.com  
[worker 0] resolver_check_slist(-392: id $= 0x5fb1$ domain $\equiv$ www.fortinet.com zone $\equiv$ fortinet.com com ns=ns3.fortinet.com:208.91.113.63  
...  
[worker 0] dns_send_resol_request(-1322: origin id: 0xa2d9 local id: 0xa2d9  
domain $\equiv$ fortinet.96983.fortiwebcloud.net  
[worker 0] resolver_check_slist(-392: id $= 0xa2d9$ domain $\equiv$ fortinet.96983.fortiwebcloud.net  
zone $\equiv$ fortiwebcloud.net ns=ns-111.awsdns-13.  
com:205.251.192.111  
...  
[worker 0] dns_send_resol_request(-1322: origin id: 0x8850 local id: 0x8850 domain $\equiv$ ipv6.lb-2.us-west-1AWS.waas-online.net  
[worker 0] resolver_check_slist(-392: id $= 0x8850$ domain $\equiv$ ipv6.lb-2.us-west-1.Aws.waas-online.net zone $\equiv$ waas-online.net ns=ns-131.awsdn  
s-16.com:205.251.192.131  
...  
[worker 0] __udpReceive_response(-3419: vd-0: len $= 210$ , addr $= 205.251.192.131:53$ , rating $= 0$ [worker 0] dns_query_handle_response(-2762: vfid $= 0$ real_vfid $= 0$ vrf $= 0$ id $= 0x8850$ domain $\equiv$ ipv6.lb-2.us-west-1AWS.waas-online.net pktle  
n=210  
...  
[worker 0] dns_send_response(-1626: domain $\equiv$ www.fortinet.com reslen $= 146$ 

6. From the FortiGate, change the DNS server setting for WAN (port3) to recursive mode. 

7. Restart the dnsproxy: 

# diagnose test application dnsproxy 99 

8. From the client, use dig to issue a lookup for www.fortinet.com again 

9. From the FortiGate debugs, observe the FortiGate now forwards the query to a resolver instead of resolving the query itself. 

```txt
FortiGate-VM64-KVM # [worker 0] batch_on_read()-3563  
[worker 0] udp_receive_request()-3219: vfid=0, vrf=0, intf=5, len=57, alen=16, 10.0.3.2:64510=>10.0.3.254:53  
[worker 0] handle_dns_request()-2497: vfid=0 real_vfid=0 id=0x1acc req_type=3  
name=www.fortinet.com qtype=1  
[worker 0] dns_nat64_ptrLOOKUP()-272  
[worker 0] dns_nat64_update_request()-305  
[worker 0] dns_localLOOKUP_common()-2578: vfid=0, real_vfid=0, view=2,  
qname=www.fortinet.com, qtype=1, qclass=1, offset=34, map#=3 max_sz=512  
[worker 0] dnsLOOKUP_aa-zone()-627: vfid=0, fqdn=www.fortinet.com  
[worker 0] dns_local LOOKUP_common()-2630: found zone=fortinet domain=fortinet.com 
```

```txt
[worker 0] dnsentry_search()-507: domain=fortinet.com, name=www.fortinet.com, type=1  
[worker 0] dnsentryLOOKUP()-431: domain=fortinet.com, name=www.fortinet.com, type=1  
[worker 0] dnsentry LOOKUP()-431: domain=fortinet.com, name=www.fortinet.com, type=5  
[worker 0] dns_send_resol_request()-1322: orig id: 0x1acc local id: 0x1acc  
domain=www.fortinet.com  
[worker 0] dns_find_best_server()-653: found server: 208.91.112.52 (vfid=0 vrf=0)  
[worker 0] dnsudp_forward_request()-1064: vdom=root req_type=3 domain=www.fortinet.com oif=0  
[worker 0] dnsudp_forward_request()-1185: Send 57B to [208.91.112.52]:53 via fd=18 request:1  
[worker 0] batch_on_read()-3563  
[worker 0] __udpReceive_response()-3419: vd-0: len=157, addr=208.91.112.52:53, rating=0  
[worker 0] dns_query_handle_response()-2762: vfid=0 real_vfid=0 vrf=0 id=0x1acc  
domain=www.fortinet.com pktlen=157  
[worker 0] dns_query_save_response()-2734: domain=www.fortinet.com pktlen=157  
...  
[worker 0] dns_send_response()-1626: domain=www.fortinet.com reslen=157 
```

# Example 2

In the following example, the root name servers that should be prioritized will be defined, and the DNS server will be highlighted from the list root name servers. 

# To define the root name servers:

1. Define the root name servers to prioritize: 

```batch
config system dns set primary 8.8.8.8 set root-servers "199.7.83.42" "192.33.4.12" end 
```

2. Display the DNS server for the root name servers: 

diagnose test application dnsproxy 19   
worker idx:0   
name $=$ .label_count $\coloneqq$ 0 ns_count=13 ns=a.root_servers.net A $= 198.41.0.4$ use $= 1$ ns=b.root_servers.net A $= 199.9.14.201$ use $= 1$ \*ns=c.root_servers.net A $= 192.33.4.12$ use $= 1$ ns=d.root_servers.net A $= 199.7.91.13$ use $= 1$ ns=e.root_servers.net A $= 192.203.230.10$ use $= 1$ ns=f.root_servers.net A $= 192.5.5.241$ use $= 1$ ns=g.root_servers.net A $= 192.112.36.4$ use $= 1$ ns=h.root_servers.net A $= 198.97.190.53$ use $= 1$ ns=i.root_servers.net A $= 192.36.148.17$ use $= 1$ ns=j.root_servers.net A $= 192.58.128.30$ use $= 1$ ns=k.root_servers.net A $= 193.0.14.129$ use $= 1$ \*ns=l.root_servers.net A $= 199.7.83.42$ use $= 1$ ns=m.root_servers.net A $= 202.12.27.33$ use $= 1$ 

# Example 3

In the following example, the user configures a custom root server which will be added to the root zone cache. The name of the new user-defined root server will be auto-generated. 

# To configure a specific root name server:

1. Configure the user-defined root name server: 

```batch
config system dns set primary 8.8.8.8 set root-servers "172.16.200.55" end 
```

2. Display the DNS server for the user-defined root name server: 

diagnose test application dnsproxy 19   
worker idx:0   
name $=$ .label_count $\coloneqq$ 0 ns_count=14 ns=a.rootServers.net A=198.41.0.4 use $= 1$ ns=b.rootServers.net A=199.9.14.201 use $= 1$ ns=c.rootServers.net A=192.33.4.12 use $= 1$ ns=d.rootServers.net A=199.7.91.13 use $= 1$ ns=e.rootServers.net A=192.203.230.10 use $= 1$ ns=f.rootServers.net A=192.5.5.241 use $= 1$ ns=g.rootServers.net A=192.112.36.4 use $= 1$ ns=h.rootServers.net A=198.97.190.53 use $= 1$ ns=i.rootServers.net A=192.36.148.17 use $= 1$ ns=j.rootServers.net A=192.58.128.30 use $= 1$ ns=k.rootServers.net A=193.0.14.129 use $= 1$ ns=l.rootServers.net A=199.7.83.42 use $= 1$ ns=m.rootServers.net A=202.12.27.33 use $= 1$ \*ns=a.user-root-servers.fgt A=172.16.200.55 use $= 1$ 

# Implement the interface name as the source IP address in RADIUS, LDAP, and DNS configurations

To account for dynamic IP address changes, such as those governed by SD-WAN rules, interface names can be used to define the source IP addresses in RADIUS, LDAP, and DNS configurations using the sourceip-interface command. The interface's current IP address will be used as the source IP address in the configuration; enhancing network flexibility and resolving potential connectivity issues. See RADIUS servers on page 3243and LDAP servers on page 3225 for more information. 

The following examples demonstrate configuring the interface name as the source IP address in RADIUS and LDAP servers, and local DNS databases, respectively. The server configuration on the FortiGate will need to have a source IP address included. This source IP address can be any interface, including the IP address of a loopback interface. 

# Example 1: RADIUS server

In this example, the loopback interface is used as the source IP address and the interface method is set to specify. 

# To configure the interface name as the source IP address in a RADIUS server:

1. Configure the loopback interface: 

```txt
config system interface  
edit "loop1"  
set vdom "vdom1"  
set ip 10.1.10.9 255.255.255.0  
set allowaccess ping  
set type loopback  
next  
end 
```

2. Configure the RADIUS user object: 

```txt
config user radius edit "radius-142" set server "10.1.100.142" set secret xxxxxx set source-ip-interface "loop1" set interface-select-method specify set interface "testvlink1" next end 
```

3. Test the basic communication: 

a. Perform a local credential check with a known user and password: 

```txt
# diagnose test authserver radius radius-142 pap test1 test1  
auth韧ate 'test1' against 'pap' succeeded, server=primary assigned_rad_session_  
id=105510201667592 session_timeout=3600 secs idle_timeout=300 secs!  
Group membership(s) - group1
```

b. Perform a sniffer check in a separate SSH session to verify that the source IP address contains the expected IP address of the loop interface: 

```markdown
# diagnose sniffer packet any 'host 10.1.100.142 and port 1812' 4 interfaces=[any]  
filters=[host 10.1.100.142 and port 1812]  
5.144791 testvlink1 out 10.1.10.9.17437 -> 10.1.100.142.1812: udp 110  
5.144794 testvlink0 in 10.1.10.9.17437 -> 10.1.100.142.1812: udp 110  
5.144812 port2 out 10.1.10.9.17437 -> 10.1.100.142.1812: udp 110  
5.149570 port2 in 10.1.100.142.1812 -> 10.1.10.9.17437: udp 169  
5.149581 testvlink0 out 10.1.100.142.1812 -> 10.1.10.9.17437: udp 169  
5.149583 testvlink1 in 10.1.100.142.1812 -> 10.1.10.9.17437: udp 169 
```

# Example 2: LDAP server

In this example, a VDOM link is used as the source IP address and the interface method is set to sdwan. 

# To configure the interface name as the source IP address in an LDAP server:

1. Configure the VDOM link: 

```txt
config system interface  
edit "testvlink1"  
set vdom "vdom1"  
set ip 10.12.1.10 255.255.255.0  
set allowaccess ping  
set type vdom-link  
next  
end 
```

2. Configure the LDAP user object: 

```txt
config user ldap  
edit "ldap-2"  
set server "172.18.60.214"  
set source-ip-interface "testvlink1"  
set cnid "cn"  
set dn "dc=qafssso,dc=com"  
set type regular  
set username "cn=Manager,dc=qafssso,dc=com"  
set password ENCXXXXXXXXXXXXXX  
set interface-select-method sdwan  
next  
end 
```

3. Confirm in a packet capture that the correct IP address is used in the outgoing and incoming packets: 

```txt
# diagnose sniffer packet any 'port 389' 4
interfaces=[any]
filters=[port 389]
11.356977 testvlink1 out 10.12.1.10.11742 -> 172.18.60.214.389: syn 1099805903
11.356979 testvlink0 in 10.12.1.10.11742 -> 172.18.60.214.389: syn 1099805903
11.357001 port1 out 172.16.200.9.11742 -> 172.18.60.214.389: syn 1099805903
11.357548 port1 in 172.18.60.214.389 -> 172.16.200.9.11742: syn 2083328609 ack 1099805904
11.357556 testvlink0 out 172.18.60.214.389 -> 10.12.1.10.11742: syn 2083328609 ack 1099805904
11.357558 testvlink1 in 172.18.60.214.389 -> 10.12.1.10.11742: syn 2083328609 ack 1099805904
11.357566 testvlink1 out 10.12.1.10.11742 -> 172.18.60.214.389: ack 2083328610
11.357564 testvlink0 in 10.12.1.10.11742 -> 172.18.60.214.389: ack 2083328610
11.357571 port1 out 172.16.200.9.11742 -> 172.18.60.214.389: ack 2083328610 
```

# Example 3: DNS database

In this example, the system DNS database uses a customized DNS server and a loopback interface as the source IP address. 

# To configure the interface name as the source IP address in a DNS database:

1. Configure the loopback interface: 

```txt
config system interface  
edit "loop"  
set vdom "root"  
set ip 10.3.10.9 255.255.255.0  
set allowaccess ping  
set type loopback  
set role lan  
set snmp-index 28  
next  
end 
```

2. Configure the DNS database: 

```txt
config system dns-database  
edit "1"  
set domain "fortinet-fsso.com"  
set authoritative disable  
set forwarder "10.1.100.150"  
set source-ip-interface "loop"  
next  
end 
```

3. Clear the DNS host cache and ping any FQDN in the DNS domain: 

execute ping login.fortinet-fsso.com PING login.fortinet-fsso.com (10.1.100.5): 56 data bytes 64 bytes from 10.1.100.5: icmp_seq=0 ttl=255 time=0.1 ms 64 bytes from 10.1.100.5: icmp_seq=1 ttl=255 time=0.0 ms 64 bytes from 10.1.100.5: icmp_seq=2 ttl=255 time=0.0 ms 64 bytes from 10.1.100.5: icmp_seq=3 ttl=255 time=0.0 ms 64 bytes from 10.1.100.5: icmp_seq=4 ttl=255 time=0.0 ms --- login.fortinet-fsso.com ping statistics --- 5 packets transmitted, 5 packets received, $0\%$ packet loss round-trip min/avg/max = 0.0/0.0/0.1 ms 

4. Perform a sniffer check on the FortiGate to confirm that the loopback interface was used as the source IP address in a DNS query: 

```txt
# diagnose sniffer packet any 'host 10.1.100.150 and port 53' 4 interfaces=[any]
filters=[host 10.1.100.150 and port 53]
91.180362 port2 out 10.3.10.9.1328 -> 10.1.100.150.53: udp 41
91.180733 port2 in 10.1.100.150.53 -> 10.3.10.9.1328: udp 57
468.753163 port2 out 10.3.10.9.3990 -> 10.1.100.150.53: udp 41
468.753533 port2 in 10.1.100.150.53 -> 10.3.10.9.3990: udp 57
523.470007 port2 out 10.3.10.9.3990 -> 10.1.100.150.53: udp 44
523.470017 port2 out 10.3.10.9.3990 -> 10.1.100.150.53: udp 45
523.470025 port2 out 10.3.10.9.3990 -> 10.1.100.150.53: udp 47 
```

```txt
523.470350 port2 in 10.1.100.150.53 -> 10.3.10.9.3990: udp 60  
523.470380 port2 in 10.1.100.150.53 -> 10.3.10.9.3990: udp 85  
523.470396 port2 in 10.1.100.150.53 -> 10.3.10.9.3990: udp 95 ^C  
10 packets received by filter  
0 packets dropped by kernel 
```

# Optimizing hostname resolution in non-AD environments

In a non-Active Directory (AD) environment utilizing FortiGate as both the DNS and DHCP server, several key configurations are required for ensuring effective hostname resolution: 

1. PTR records: 

These records are essential for reverse hostname resolution and enable IP addresses to be mapped back to their corresponding hostnames. For instance, if a device has the IP address 10.10.10.13 and the hostname pc1, a PTR record ensures that querying this IP returns pc1.pochiya.net. Without PTR records, reverse lookups would fail, potentially disrupting network services or applications that rely on this functionality. 

2. Search domain configuration: 

In an AD environment, domain-joined devices automatically recognize the domain context, allowing hostname resolution without the need for the full FQDN. However, in a non-AD setup with FortiGate, explicit configuration of the search domain is necessary. This configuration informs client devices about the domain suffix to append when resolving hostnames, facilitating access using just the hostname. 

3. DHCP integration: 

FortiGate can automate the distribution of DNS settings through DHCP options, reducing manual configuration. Devices receive the required configurations automatically when joining the network, streamlining administration and ensuring consistency across devices. 

4. Manual configuration for static IPs: 

For devices with static IP assignments not managed by DHCP, manually adding the search domain to each device's DNS settings is required for hostname resolution. 

5. Monitoring and maintenance: 

Regularly updating PTR records and verifying search domain configurations are critical to prevent DNS resolution issues. 

Configuring PTR records and setting up proper search domains in a non-AD environment with FortiGate is crucial for reliable network services and seamless device communication. These configurations make sure that hostname resolution works efficiently, enhancing user convenience and overall network reliability. 

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/8470b3b67f6177a5ab19770bb86d9be2420465a30a4f403a69772945f3b4a111.jpg)


In this example, a small corporate network is connected to a FortiGate firewall that also serves as the DNS server for the internal domain pochiya.net and the DHCP server. To ensure accurate hostname resolution, the FortiGate is configured with reverse (PTR) records and proper search domain settings. 

# To configuring DNS server and DNS entries for a PTR and address record in the GUI:

1. Go to Network $>$ DNS Servers and in the DNS Database table, click Create New. 

2. Configure the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Type</td><td>Primary</td></tr><tr><td>View</td><td>Setting</td></tr><tr><td>DNS Zone</td><td>internal</td></tr><tr><td>Domain Name</td><td>pochiya.net</td></tr><tr><td>Hostname of Primary DNS</td><td>corporate</td></tr><tr><td>Contact Email Address</td><td>admin@pochiya.net</td></tr><tr><td>Authoritative</td><td>Disable</td></tr></table>

3. In the DNS Entries table, click Create New and configure the following to add a PTR record: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Type</td><td>IPv4 Pointer (PTR)</td></tr><tr><td>Hostname</td><td>pc1</td></tr><tr><td>IP Address</td><td>10.10.10.13</td></tr><tr><td>Status</td><td>Enable</td></tr></table>

4. Click OK. 

5. In the DNS Entries table, click Create New again and configure the following to add an address record: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Type</td><td>Address (A)</td></tr><tr><td>Hostname</td><td>pc1</td></tr><tr><td>IP Address</td><td>10.10.10.13</td></tr><tr><td>Status</td><td>Enable</td></tr></table>

6. Click OK. 

7. Click OK. 

8. In the DNS Service on Interface table, click Create New. 

9. Set Interface to port2 and Mode to Recursive to enable DNS services on that interface. 

10. Click OK. 

11. In the CLI, configure a domain to push the DNS suffix automatically. 


To configuring DNS server and DNS entries for a PTR and address record in the CLI:


```txt
config system dns-database  
edit "internal"  
set domain "pochiya.net"  
set authoritative disable  
config dns-entry  
edit 1  
    set type PTR  
    set hostname "pc1"  
    set ip 10.10.10.13  
    next  
    edit 2  
    set hostname "pc1"  
    set ip 10.10.10.13  
    next  
    end  
    set primary-name "corporate"  
    set contact "admin@pochiya.net"  
    next  
end  
config system dns-server  
edit "port2"  
set mode recursive  
next  
end 
```

# To configure a domain to push the DNS suffix automatically:

Modify the existing DHCP server configuration that is responsible for distributing IP addresses to the corporate network: 

```txt
config system dhcp server edit 2 set domain "pochiya.net" next end 
```

The full DHCP configuration should look like: 

```tcl
config system dhcp server  
edit 2  
set dns-service default  
set domain "pochiya.net"  
set default-gateway 10.10.10.1  
set netmask 255.255.255.0  
set interface "port2"  
config ip-range  
edit 1  
set start-ip 10.10.10.10  
set end-ip 10.10.10.200  
next 
```

```txt
end next end 
```

# To verify the configuration:

1. Check the PTR record function using nslookup on a client device: 

```txt
nslookup 10.10.10.13  
Server: UnKnown  
Address: 10.10.10.1  
Name: pc1.pochiya.net  
Address: 10.10.10.13 
```

The response should indicate that the IP address 10.10.10.13 is mapped to pc1.pochiya.net. 

2. Test hostname resolution without specifying the FQDN using nslookup on a client device: 

```txt
nslookup pc1   
Server: UnKnown   
Address: 10.10.10.1   
Name: pc1.pochiya.net   
Address: 10.10.10.13 
```

The response should indicate that hostname resolution works without requiring users to enter the full FQDN. Client machines will automatically append the search domain (pochiya.net) when resolving hostnames. 

# DDNS

If your external IP address changes regularly and you want a static domain name, you can configure the external interface to use a dynamic DNS (DDNS) service. This ensures that external users and customers can always connect to your company firewall. You can configure FortiGuard as the DDNS server using the GUI or CLI. 

Multiple DDNS interfaces can be configured in the GUI. The number of DDNS entries that can be configured is restricted by table size, with limits of 16, 32, and 64 entries for entry-level, mid-range, and high-end FortiGates respectively. 

A license or subscription is not required to use the DDNS service, but configuring DDNS in the GUI is not supported if: 

l The FortiGate model is a 1000-series or higher. 

l The FortiGate is a VM. 

l The DNS server is not using FortiGuard as the DNS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/51bf8f9061c758612b7651ee583c677618f3900a4899ed6db161913ec277145c.jpg)


DDNS is not supported in transparent mode. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/c32fbf1bdb2089972f6f522aa6a405c4601d81abd3f73043240fc6d33efae9f0.jpg)


In this example, FortiGuard DDNS is enabled and the DDNS server is set to float-zone.com. Other DDNS server options include fortiddns.com and fortidyndns.com. 

# To configure multiple DDNS entries in the GUI:

1. Go to Network > DNS. 

2. In the Dynamic DNS table, click Create new. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/eb26f95f428099da358973cb26328893e27df60b30fb525237823f0baf614ca7.jpg)


The New DDNS Entry pane opens. 

3. Configure the DDNS entry settings: 

a. Select the Interface with the dynamic connection. 

b. Select the Server that you have an account with. 

c. Enter the Unique Location. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/34c768ead34b64e02019b46aff366d82bb1acad2fff4dfae45d613158e58c4dd.jpg)


d. Click OK. 

4. Click Create new and repeat step 3 to add more entries. 

5. Click Apply. 

# To configure the FortiGuard DDNS service as an IPv4 DDNS server in the CLI:

```txt
config system ddns  
edit 1  
set ddns-server FortiGuardDDNS  
set server-type ipv4  
set ddns-domain "branch.float-zone.com"  
set addr-type ipv4  
set use-public-ip enable  
set monitor-interface "wan1"  
next  
end 
```

# To configure the FortiGuard DDNS service as an IPv6 DDNS server in the CLI:

```tcl
config system ddns  
edit 1  
set ddns-server FortiGuardDDNS  
set server-type ipv6  
set ddns-domain "fgtatest001.float-zone.com"  
set addr-type ipv6  
set monitor-interface "wan1"  
next  
end 
```

# DDNS servers other than FortiGuard

If you do not have a FortiGuard subscription, or want to use a different DDNS server, you can configure a DDNS server for each interface. Only the first configure port appears in the GUI. 

The available commands vary depending on the selected DDNS server. 

# To configure DDNS servers other than FortiGuard in the CLI:

```tcl
config system ddns  
edit <DDNS_ID>  
set monitor-interface <external/interface>  
set ddns-server <ddns_server_selection>  
set server-type {ipv4 | ipv6}  
set ddns-server-addr <address>  
set addr-type ipv6 {ipv4 | ipv6}  
next  
end 
```

# To configure an IPv6 DDNS client with generic DDNS on port 3 in the CLI:

```txt
config system ddns  
edit 1  
set ddns-server genericDDNS  
set server-type ipv6  
set ddns-server-addr "2004:16:16:16::2" "16.16.16.2" "ddns.Genericddns.com"  
set ddns-domain "test.com"  
set addr-type ipv6  
set monitor-interface "port3"  
next  
end 
```

# Refresh DDNS IP addresses

When using a public IP that is not assigned to the FortiGate, the FortiGate cannot trigger an update when the IP address changes. The FortiGate can be configured to refresh DDNS IP addresses by periodically checking the DDNS server at an update interval. 

# To configure FortiGate to refresh DDNS IP addresses in the CLI:

```html
config system ddns edit 1 set use-public-ip enable set update-interval <seconds> next end 
```

When update-interval is set to 0: 

l For FortiGuard DDNS, the interval is 300 seconds. 

l For third part DDNS servers, the interval is assigned by the DDNS server. 

# Disable cleartext

When clear-text is disabled, FortiGate uses the SSL connection to send and receive DDNS updates. 

# To disable cleartext and set the SSL certificate in the CLI:

```txt
config system ddns edit 2 set clear-text disable set ssl-certificate <cert_name> next end 
```

# DDNS update override

A DHCP server has an override command option that allows DHCP server communications to go through DDNS to perform updates for the DHCP client. This enforces a DDNS update of the A field every time even if the DHCP client does not request it. This allows support for the allow, ignore, and deny client-updates options. 

# To enable DDNS update override in the CLI:

```txt
config system dhcp server  
edit 1  
set ddns-update enable  
set ddns-update-override enable  
set ddns-server-ip <ddns_server_ip>  
set ddns-zone <ddns-zone>  
next  
end 
```

# Troubleshooting

# To debug DDNS:

```txt
diagnose debug application ddncsd -1 # diagnose debug enable 
```

# To check if a DDNS server is available:

```batch
diagnose test application ddnscd 3 
```

Not available: 

```txt
FortiDDNS status:  
ddns_ip=0.0.0.0, ddns_ip6=: :, ddns_port=443 svr_num=0 domain_num=0 
```


Available:


```ini
FortiDDNS status:  
ddns_ip=208.91.113.230, ddns_ip6=:., ddns_port=443 svr_num=1 domain_num=3  
svr[0]= 208.91.113.230  
domain[0]= fortiddns.com  
domain[1]= fortidynds.com  
domain[2]= float-zone.com 
```

# DNS latency information

High latency in DNS traffic can result in an overall sluggish experience for end-users. In the DNS Settings pane, you can quickly identify DNS latency issues in your configuration. 

Go to Network > DNS to view DNS latency information in the right side bar. If you use FortiGuard DNS, latency information for DNS, DNS filter, web filter, and outbreak prevention servers is also visible. Hover your pointer over a latency value to see when it was last updated. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/ca8c48d00c6ef21742b8bb6b8b502a9393b4c9f6143e675a440ba3a61e366075.jpg)


# To view DNS latency information using the CLI:

diagnose test application dnsproxy 2   
worker idx:0   
worker: count $= 1$ idx $= 0$ retry_interval $\equiv$ 500 query_timeout $\equiv$ 1495   
DNS latency info:   
vfid $\equiv$ 0 server $= 2001:::1$ latency $\equiv$ 1494 updated $\equiv$ 73311   
vfid $\equiv$ 0 server $= 96.45.46.46$ latency $\equiv$ 1405 updated $\equiv$ 2547   
vfid $\equiv$ 0 server $= 8.8.8.8$ latency $\equiv$ 19 updated $\equiv$ 91   
SDNS latency info:   
vfid $\equiv$ 0 server $= 173.243.140.53$ latency $\equiv$ 1 updated $\equiv$ 707681 

```txt
DNS_CACHE: alloc=35, hit=26  
RATING_CACHE: alloc=1, hit=49  
DNS UDP: req=66769 res=63438 fwd=83526 alloc=0 cmp=0 retrans=16855 to=3233  
cur=111 switched=8823467 num.switched=294 v6.cur=80 v6.switched=7689041 num_v6Switched=6  
ftg_res=8 ftg_fwd=8 ftg_retrans=0  
DNS TCP: req=0, res=0, fwd=0, retrans=0 alloc=0, to=0  
FQDN: alloc=45 nl_write_cnt=9498 nl_send_cnt=21606 nl(cur_cnt=0  
Botnet: searched=57 hit=0 filtered=57 false_positive=0 
```


To view the latency from web filter and outbreak protection servers using the CLI:


```txt
# diagnose debug rating
Locale : english
Service : Web-filter
Status : Enable
License : Contract
Service : Antispam
Status : Disable
Service : Virus Outbreak Prevention
Status : Disable
-- Server List (Tue Jan 22 08:03:14 2019) ---
IP Weight RTT Flags TZ Packets Curr Lost Total Lost Updated Time
173.243.138.194 10 0 DI -8 700 0 2 Tue Jan 22 08:02:44 2019
173.243.138.195 10 0 -8 698 0 4 Tue Jan 22 08:02:44 2019
173.243.138.198 10 0 -8 698 0 4 Tue Jan 22 08:02:44 2019
173.243.138.196 10 0 -8 697 0 3 Tue Jan 22 08:02:44 2019
173.243.138.197 10 1 -8 694 0 0 Tue Jan 22 08:02:44 2019
96.45.33.64 10 22 D -8 701 0 6 Tue Jan 22 08:02:44 2019
64.26.151.36 40 62 -5 704 0 10 Tue Jan 22 08:02:44 2019
64.26.151.35 40 62 -5 703 0 9 Tue Jan 22 08:02:44 2019
209.222.147.43 40 70 D -5 696 0 1 Tue Jan 22 08:02:44 2019
66.117.56.42 40 70 -5 697 0 3 Tue Jan 22 08:02:44 2019
66.117.56.37 40 71 -5 702 0 9 Tue Jan 22 08:02:44 2019
65.210.95.239 40 74 -5 695 0 1 Tue Jan 22 08:02:44 2019
65.210.95.240 40 74 -5 695 0 1 Tue Jan 22 08:02:44 2019
45.75.200.88 90 142 0 706 0 12 Tue Jan 22 08:02:44 2019
45.75.200.87 90 155 0 714 0 20 Tue Jan 22 08:02:44 2019
45.75.200.85 90 156 0 711 0 17 Tue Jan 22 08:02:44 2019
45.75.200.86 90 159 0 704 0 10 Tue Jan 22 08:02:44 2019
62.209.40.72 100 157 1 701 0 7 Tue Jan 22 08:02:44 2019
62.209.40.74 100 173 1 705 0 11 Tue Jan 22 08:02:44 2019
62.209.40.73 100 173 1 699 0 5 Tue Jan 22 08:02:44 2019
121.111.236.179 180 138 9 706 0 12 Tue Jan 22 08:02:44 2019
121.111.236.180 180 138 9 704 
```

# DNS over TLS and HTTPS

DNS over TLS (DoT) is a security protocol for encrypting and encapsulating DNS queries and responses over the TLS protocol. DoT increases user privacy and security by preventing eavesdropping and manipulation of DNS data via man-in-the-middle attacks. Similarly, DNS over HTTPS (DoH) provides a method of performing DNS resolution over a secure HTTPS connection. DoT and DoH are supported in explicit mode where the FortiGate acts as an explicit DNS server that listens for DoT and DoH requests. Local-out DNS traffic over TLS and HTTPS is also supported. 

# Basic configurations for enabling DoT and DoH for local-out DNS queries

Before enabling DoT or DoH, ensure that they are supported by the DNS servers. The legacy FortiGuard DNS servers (208.91.112.53 and 208.91.112.52) do not support DoT or DoH queries, and will drop these packets. At times, the latency status of the DNS servers might also appear high or unreachable. 

Disabling DoT and DoH is recommended when they are not supported by the DNS servers. 

# To enable DoT and DoH DNS in the GUI:

1. Go to Network > DNS. 

2. Enter the primary and secondary DNS server addresses. 

3. In the DNS Protocols section, enable TLS (TCP/853) and HTTPS (TCP/443). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/aadc31440fd7b4b28d6288c3ce608e175ca2bee35acc29a3bc2d156380371d0f.jpg)


4. Configure the other settings as needed. 

5. Click Apply. 

# To enable DoT and DoH DNS in the CLI:

```txt
config system dns set primary 1.1.1.1 set secondary 1.0.0.1 set protocol{cleartext dot doh} end 
```

# To enable DoH on the DNS server in the GUI:

1. Go to Network $>$ DNS Servers. 

2. In the DNS Service on Interface section, edit an existing interface, or create a new one. 

3. Select a Mode, and DNS Filter profile. 

4. Enable DNS over HTTPS. 

Edit DNS Service 

Interface 

Mode 

DNS Filter 

DNS over HTTPS 

国port1

Irsive Non-

DNsd 

Non-Recursive 

Iter 

Forward to System DNS 

1 

OK 

Cancel 

# 5. Click OK.

# To enable DoH on the DNS server in the CLI:

```txt
config system dns-server  
edit "port1"  
set dnsfilter-profile "dnsfilter"  
set doh enable  
next  
end 
```

# Examples

The following examples demonstrate how configure DNS settings to support DoT and DoH queries made to the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/48db53b9096d34b16a829ee75ca0d0cf969b541c7e6bf09cda22b59b2e1bea28.jpg)


# DoT

The following example uses a DNS filter profile where the education category is blocked. 

# To enable scanning DoT traffic in explicit mode with a DNS filter:

1. Configure the DNS settings: 

```txt
config system dns set primary 1.1.1.1 set secondary 1.0.0.1 set protocol dot end 
```

2. Configure the DNS filter profile: 

```txt
config dnsfilter profile  
edit "dnsfilter"  
config ftgd-dns  
config filters  
edit 1  
set category 30  
set action block  
next  
end  
end  
next 
```

3. Configure the DNS server settings: 

```txt
config system dns-server  
edit "port1"  
set dnsfilter-profile "dnsfilter"  
next  
end 
```

4. Send a DNS query over TLS (this example uses kdig on an Ubuntu client) using the FortiGate as the DNS server. The www.ubc.ca domain belongs to the education category: 

```txt
root@client:/tmp# kdig -d @10.1.100.173 +tls +header +all www.ubc.ca  
;; DEBUG: Querying for owner(www.ubc.ca), class(1), type(1), server(10.1.100.173), port(853), protocol(TCP)  
;; DEBUG: TLS, received certificate hierarchy:  
;; DEBUG: #1,  
C=US,ST=California,L=Sunnyvale,0=Fortinet,OU=FortiGate,CN=FG3H1E5818903681,EMAIL=support@fortinet.com  
;; DEBUG: SHA-256 PIN: Xhkpv9ABEhxDLtWG+1GEndNrBR7B1xjRYlGn21t1kb8=  
;; DEBUG: #2, C=US,ST=California,L=Sunnyvale,0=Fortinet,OU=Certificate Authority,CN=fortinet-subca2001, EMAIL=support@fortinet.com  
;; DEBUG: SHA-256 PIN: 3T8EqFBjpRSkxQNPFagjUNeUghXOEYp904R01JM8yo=  
;; DEBUG: #3, C=US,ST=California,L=Sunnyvale,0=Fortinet,OU=Certificate Authority,CN=fortinet 
```

```eml
ca2,EMAIL=support@fortinet.com
;; DEBUG: SHA-256 PIN: /QfV4N3k5oxQR5RHTW/rbn/HrHgKpMLN0DEaeXY5yPg=
;; DEBUG: TLS, skipping certificate PIN check
;; DEBUG: TLS, skipping certificate verification
;; TLS session (TLS1.2)-(ECDHE-RSA-SECP256R1)-(AES-256-GCM)
;; ->HEADER<-- opcode: QUERY; status: NOERROR; id: 56719
;; Flags: qr rd; QUERY: 1; ANSWER: 1; AUTHORITY: 0; ADDITIONAL: 0
;; QUESTION SECTION:
;; www.ubc.ca. IN A
;; ANSWER SECTION:
www.ubc.ca. 60 IN A 208.91.112.55
;; Received 44 B
;; Time 2021-03-12 23:11:27 PST
;; From 10.1.100.173@853(TCP) in 0.2 ms
root@client:/tmp# 
```

The IP returned by the FortiGate for ubc.ca belongs to the FortiGuard block page, so the query was blocked successfully. 

# DoH

The following example uses a DNS filter profile where the education category is blocked. 

# To configure scanning DoH traffic in explicit mode with a DNS filter:

1. Configure the DNS settings: 

```txt
config system dns set primary 1.1.1.1 set secondary 1.0.0.1 set protocol doh end 
```

2. Configure the DNS filter profile: 

```txt
config dnsfilter profile  
edit "dnsfilter"  
config ftgd-dns  
config filters  
edit 1  
set category 30  
set action block  
next  
end  
end  
next 
```

3. Configure the DNS server settings: 

```txt
config system dns-server  
edit "port1"  
set dnsfilter-profile "dnsfilter"  
set doh enable  
next  
end 
```

4. In your browser, enable DNS over HTTPS. 

5. On your computer, edit the TCP/IP settings to use the FortiGate interface address as the DNS server. 

6. In your browser, go to a website in the education category (www.ubc.ca). The website is redirected to the block page. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/9b1869f63a6979273c113a4af5ee4ed75ff8348ed0014667723cba71925e4f8a.jpg)



Web Page Blocked!



You have tried to accessa web page which belongs toa category that is blocked.


# Transparent conditional DNS forwarder

The transparent conditional DNS forwarder allows the FortiGate to intercept and reroute DNS queries for specific domains to a specific DNS server. For example, when a client’s DNS is located in a distant location, in order to resolve destination addresses (such as SaaS applications) to the closest application server, the FortiGate can intercept and reroute the requests to a local DNS to resolve. 

This is done by parsing entries and creating a list of filters based on the domain names of zones. When a DNS request matches one of these filters, the DNS proxy will retrieve the zone's data. The DNS request will then be handled based on the zone's forwarder settings and whether a local answer is available. It may be forwarded to the original destination address, the forwarder address, or not forwarded at all if a local answer is available. 

This provides greater control over DNS requests, especially when the administrator is not managing the DNS server configuration of the client devices. This can improve network efficiency and performance by resolving IPs local to the client's PCs rather than IPs local to the central DNS server. 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

# Example

In this example, FortiGates at various locations are connected to a central site by VPN tunnels where the corporate DNS server is located. Typically, DNS queries from different sites are sent to the central DNS server and resolved to an IP local to the central site, which might cause latency and performance issues for certain destinations, such as SaaS applications. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/3bea3033cbe7099c48f5714fcecf13c0e78bf647f55c01cdff61c46688550504.jpg)


The Local Site FortiGate is configured with the Microsoft domain and a local DNS entry. Traffic matching the Microsoft domain is either forwarded to the local DNS server or resolved by the FortiGate, which resolves it to an IP local to the Local Site, thus improving performance. 

This example assumes the following have been configured: 

l A successfully operational site-to-site VPN between the Local Site and the Central Site FortiGates (see Site-to-site VPN on page 2654 for more information). 

l Appropriate routing and network interfaces. 

l The client PCs are configured to use the Central DNS Server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/4f2c2ad9563f4eddb838f3dcddc3888632c361500d498d93bacf5a8cb850f3dd.jpg)


The transparent conditional DNS forwarder feature only works with a proxy-based firewall policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/8ee0382e719ec18a5a71addbe1f805490d0f8f6b7766e539177c25426b8f29b9.jpg)


By default, DNS server options are not available in the GUI. 

# To enable DNS server options in the GUI:

1. Go to System $>$ Feature Visibility. 

2. In the Additional Features section, enable DNS Database. 

3. Click Apply. 

# To configure the DNS zone and local DNS entries on the Local Site FortiGate in the GUI:

1. Go to Network $>$ DNS Servers. 

2. In the DNS Database table, click Create New. 

3. Enter a DNS Zone name (SaaS_applications). 

4. Enter a Domain Name (microsoft.com). 

5. Disable the Authoritative setting. 

6. In the DNS Forwarder field, click the $^ +$ and enter the DNS Forwarder address (172.16.200.3). 

7. Configure the DNS entry: 

a. In the DNS Entries table, click Create New. 

b. Set the Type to Address (A). 

c. Enter a Hostname (office). 

d. Configure the remaining settings as needed. The options vary depending on the selected Type. 

e. Click OK. 

f. Optionally, add more DNS entries if needed. 

8. In the CLI, configure the source IP: 

```txt
config system dns-database edit "SaaSapplications" set source-ip 13.13.13.2 next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/845fea6259da196f5b29a8875fccb542187676824ea16beace6fcc7f6e25b041.jpg)


If the DNS server is accessed over a VPN, it may be necessary to specify a source IP for the FortiGate to reach the DNS server. See How to let the FortiGate access internal DNS through site-to-site IPsec VPN for more information. 

Site-to-site VPN is not a mandatory requirement for this feature to work and is only applicable to this example. 

# To configure the DNS zone and local DNS entries on the Local Site FortiGate in the CLI:

```txt
config system dns-database  
edit "SaaS_aplications"  
set domain "microsoft.com"  
set authoritative disable  
set forwarder "172.16.200.3"  
set source-ip 13.13.13.2  
config dns-entry  
edit 1  
set hostname "office"  
set ip 172.16.200.55  
next  
end  
next 
```

# To add the DNS database to a DNS filter profile:

```txt
config dnsfilter profile edit "SaaS" set transparent-dns-database "SaaSapplications" next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/c19437c0249953a945677bdcc0803cacadec8326c4795245d852047392b55482.jpg)


Multiple DNS databases can be selected for transparent-dns-database. 

After selecting a DNS database, users are not permitted to modify the domain name of the zone. Before making any changes to the domain name, remove the reference from the dnsfilter profile. 

# To apply the DNS filter profile in a firewall policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and edit the outbound policy towards the IPsec VPN tunnel. 

2. Set the Inspection Mode to Proxy-based. 

3. In the Security Profiles section, enable DNS filter and select the profile created in the previous procedure (SaaS). 

4. In the Logging Options section, enable Log allowed traffic. 

5. Configure the remaining settings as needed. 

6. Click OK. 

# To apply the DNS filter profile to the outbound policy towards the IPsec VPN tunnel in the CLI:

```txt
config firewall policy  
edit 1  
set name "outbound_VPN"  
...  
set inspection-mode proxy  
set dnsfilter-profile "SaaS"  
set logtraffic enable  
...  
next  
end 
```

# To verify the configuration:

From one of the Windows client desktops, use the nslookup command to send various DNS queries. 

1. Send a DNS query for a DNS entry configured locally on the Local Site FortiGate: 

```txt
C:\Users\demo>nslookup office.microsoft.com  
Server: Unknown  
Address: 192.168.16.254  
Non-authoritative answer:  
Name: osiprod-wus-pineapple-100.westus.cloudappAzure.com  
Address: 172.16.200.55 
```

The query is resolved to the IP address configured on the Local Site FortiGate. 

2. Send a DNS query for the domain configured on the Local Site FortiGate: 

```txt
C:\Users\demo>nslookup teams.microsoft.com  
Server: Unknown  
Address: 192.168.16.254  
Non-authoritative answer:  
Name: s-0005.s-msedge.net  
Address: 172.16.200.254 
```

The query is resolved by the local DNS server. 

3. Send a DNS query for a domain that is not configured on the Local Site FortiGate: 

```yaml
C:\Users\demo>nslookup facebook.com  
Server: Unknown  
Address: 192.168.16.254  
Non-authoritative answer:  
Name: facebook.com  
Addresses: 157.240.249.35 
```

The query is resolved by the central DNS server. 

# IPv6 support for conditional DNS forwarder

The configuration for IPv6 is similar to an IPv4 conditional DNS forwarder. When configuring the DNS forwarder address, the IPv6 address must be specified. 

# To configure a DNS forwarder:

```txt
config system dns-database  
edit <name>  
set source-ip6 <IPv6_address>  
set forwarder6 <IPv6_address>  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/6ffabbb7db7c4d0efe24e27116c14a9b50a28062ae63fa339437247d06c58903.jpg)


If the DNS server is accessed over a VPN, it may be necessary to specify a source IP for the FortiGate to reach the DNS server. See How to let the FortiGate access internal DNS through site-to-site IPsec VPN for more information. 

# Interfaces in non-management VDOMs as the source IP address of the DNS conditional forwarding server

Interfaces that are in non-management VDOMs can be the source IP address of the DNS conditional forwarding server. 

l When vdom-dns is enabled in a VDOM, only the IP addresses of interfaces in that VDOM can be configured as the source-ip. 

l When vdom-dns is disabled (default), only the IP address of interfaces in the management VDOM can be configured as the source-ip. 

For more information on VDOM DNS, see Important DNS CLI commands on page 316. 

In this example: 

l vdom1 is a non-management VDOM 

l port8 is assigned to vdom1 and has IP address 13.13.13.13 

l port1 is assigned to the management VDOM (root) and has IP address 172.16.200.1 

# To configure the interfaces:

```txt
config global
config system interface
edit "port8"
set vdom "vdom1"
set ip 13.13.13.13 255.255.255.0
next
edit "port1"
set vdom "root"
set ip 172.16.200.1 255.255.255.0
next
end
end 
```

# To test configuring a source IP address when vdom-dns is disabled:

```txt
config vdom  
edit vdom1  
config system vdom-dns  
set vdom-dns disable  
end  
next  
end 
```

l port8 cannot be used as the source IP address in a DNS database because it is assigned to vdom1, and not to a management VDOM: 

```txt
config vdom  
edit vdom1  
config system dns-database  
edit "1"  
set source-ip 13.13.13.13  
13.13.13.13 does not match any interface ip in vdom root.  
node_check_object fail! for source-ip 13.13.13.13 
```

l port1 can be used as the source IP address in a DNS database because it is assigned to the management VDOM: 

```txt
config vdom edit vdom1 
```

```txt
config system dns-database edit "1" set source-ip 172.16.200.1 next end next end 
```


To test configuring a source IP address when vdom-dns is enabled:


```txt
config vdom  
edit vdom1  
config system vdom-dns  
set vdom-dns enable  
end  
next  
end 
```

l port8 can be used as the source IP address in a DNS database because it is assigned to the vdom1: 

```txt
config vdom  
edit vdom1  
config system dns-database  
edit "1"  
set source-ip 13.13.13.13  
next  
end  
next 
```

l port1 cannot be used as the source IP address in a DNS database because it is assigned to the management VDOM, and not to vdom1: 

```txt
config vdom  
edit vdom1  
config system dns-database  
edit "1"  
set source-ip 172.16.200.1  
172.16.200.1 does not match any interface ip in vdom vdom1.  
node_check_object fail! for source-ip 172.16.200.1 
```

# DNS session helpers

DNS session helpers work in the background, passively learning hostnames and A/AAAA records from the DNS traffic that is being forwarded through the FortiGate. The learned address records are then stored as a hostname cache and FQDN addresses. These stored address records are subsequently utilized by the DNS proxy. This passive learning approach enables FortiOS to correspond with DNS traffic and acquire address records when possible, eliminating the need for active FQDN queries or reverse DNS lookups. This reduces 

the necessity to connect to the actual server, effectively diminishing the overall FortiGate traffic to the DNS server. 

FortiOS incorporates two types of DNS session helpers: dns-udp and dns-tcp. 

By default, FortiOS enables the dns-udp session helper and disables the dns-tcp session helper. This default configuration is based on the fact that the majority of DNS traffic occurs over UDP due to its lower overhead and faster response times. However, FortiOS provides the flexibility to enable dns-tcp if required. 

# To enable the DNS session helper from listening on TCP port 53:

```txt
config system session-helper  
edit 0  
set name dns-tcp  
set port 53  
set protocol 6  
next  
end 
```

Use the show system session-helper command to view the current session helper configuration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/4412ee167bc64946f111bf2d87f698ffdc530b0f461dbf2230c424a1c5725698.jpg)


To accept DNS sessions you must add a security policy with service set to ALL or to the DNS predefined service (which listens on TCP and UDP ports 53). 

# Disabling DNS session helper

In certain scenarios, you might consider disabling the DNS session helper. This action essentially removes it from the session-helper list, preventing the session helper from listening on port 53. Once the DNS session helper is disabled, the hostname cache and FQDN addresses will no longer be curated from the DNS traffic. Consequently, the DNS proxy will need to dispatch requests to servers to retrieve the necessary information, which could potentially increase the load on the DNS proxy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/ad0ed7858fec11a688c0e0947190b49b5ef011bf04966524f9ea5c0f9193fc25.jpg)


DNS session helper is required for wildcard FQDN addresses, as they are initially empty. The FortiGate analyzes client DNS responses, adding any IP addresses found to the relevant wildcard FQDN object. See Using wildcard FQDN addresses in firewall policies on page 1881. 

# To disable the DNS session helper from listening on UDP port 53:

1. Enter the following command to find the DNS session helper entry that listens on UDP port 53: 

```tcl
show system session-helper  
edit 14  
set name dns-udp  
set protocol 17  
set port 53 
```

```txt
next 
```

2. Enter the following command to delete DNS session helper: 

```txt
config system session-helper delete 14   
end 
```

Similarly, the DNS session helper can be disabled from listening on TCP port 53. 

# DNS troubleshooting

The following diagnose command can be used to collect DNS debug information. If you do not specify worker ID, the default worker ID is 0. 

```txt
diagnose test application dnsproxy worker idx: 0  
1. Clear DNS cache  
2. Show stats  
3. Dump DNS setting  
4. Reload FQDN  
5. Requery FQDN  
6. Dump FQDN  
7. Dump DNS cache  
8. Dump DNS DB  
9. Reload DNS DB  
10. Dump secure DNS policy/profile  
11. Dump Botnet domain  
12. Reload Secure DNS setting  
13. Show Hostname cache  
14. Clear Hostname cache  
15. Show SDNS rating cache  
16. Clear SDNS rating cache  
17. DNS debug bit mask  
18. DNS debug obj mem  
99. Restart dnsproxy worker 
```

# To view useful information about the ongoing DNS connection:

# diagnose test application dnsproxy 3   
worker idx:0   
vdom: root, index $= 0$ , is primary, vdom dns is disabled, mip-169.254.0.1 dns_log $\coloneqq$ 1 tls $= 0$ cert= dns64 is disabled   
vdom: vdom1, index $= 1$ , is primary, vdom dns is enabled, mip-169.254.0.1 dns_log $\coloneqq$ 1 tls $= 0$ cert= dns64 is disabled   
dns-server:96.45.45.220:45 tz=-480 tls $= 0$ req $= 0$ to $= 0$ res $= 0$ rt $= 0$ rating $= 1$ ready $= 0$ timer $= 37$ probe $= 9$ failure $= 0$ last Failed $= 0$ dns-server:8.8.8.8:53 tz $= 0$ tls $= 0$ req $= 73$ to $= 0$ res $= 73$ rt $= 5$ rating $= 0$ ready $= 1$ timer $= 0$ probe $= 0$ failure $= 0$ last_FAILED $= 0$ 

```txt
dns-server:65.39.139.63:53 tz=0 tls=0 req=39 to=0 res=39 rt=1 rating=0 ready=1 timer=0 probe=0  
failure=0 last Failed=0  
dns-server:62.209.40.75:53 tz=60 tls=0 req=0 to=0 res=0 rt=0 rating=1 ready=0 timer=37 probe=9  
failure=0 last failed=0  
dns-server:209.222.147.38:53 tz=-300 tls=0 req=0 to=0 res=0 rt=0 rating=1 ready=0 timer=37 probe=9  
failure=0 last failed=0  
dns-server:173.243.138.221:53 tz=-480 tls=0 req=0 to=0 res=0 rt=0 rating=1 ready=0 timer=37  
probe=9 failure=0 last failed=0  
dns-server:45.75.200.89:53 tz=0 tls=0 req=0 to=0 res=0 rt=0 rating=1 ready=0 timer=37 probe=9  
failure=0 last failed=0  
DNS_CACHE: hash-size=2048, ttl=1800, min-ttl=60, max-num=-1  
DNS FD: udp_s=12 udp_c=17:18 ha_c=22 uint_s=23, uint_nb_s=24, uint_NC_s=25  
v6udp_s=11, v6udp_c=20:21, snmp=26, redirect=13, v6_redir=14  
DNS FD: tcp_s=29, tcp_s6=27, redirect=31 v6_redir=32  
FQDN: hash_size=1024, current_query=1024  
DNS_DB: response_buf sz=131072  
LICENSE: expiry=2015-04-08, expired=1, type=2  
FDG_SERVER:96.45.45.220:45  
FGD_CATEGORY_VERSION:8  
SERVER_LDB: gid eb19, tz=-480, errorAllow=0  
FGD_REDIR_V4:208.91.112.55 FGD_REDIR_V6: 
```

Important fields include: 

```txt
tls 1 if the connection is TLS, 0 if the connection is not TLS.  
rt The round trip time of the DNS latency.  
probe The number of probes sent. 
```

To dump the second DNS worker's cache: 

```txt
diagnose test application dnsproxy 7 1 
```

To enable debug on the second worker: 

```txt
diagnose debug application dnsproxy -1 1 
```

To enable debug on all workers by specifying -1 as worker ID: 

```batch
diagnose debug application dnsproxy -1 -1 
```

# Explicit and transparent proxies

This section contains instructions for configuring explicit and transparent proxies. 

l Explicit web proxy on page 364 

l Transparent proxy on page 372 

l FTP proxy on page 368 

l Proxy policy addresses on page 375 

l Proxy policy security profiles on page 382 

l Explicit proxy authentication on page 386 

l Transparent web proxy forwarding on page 393 

l Transparent web proxy forwarding over IPv6 on page 397 

l Upstream proxy authentication in transparent proxy mode on page 400 

l Multiple dynamic header count on page 401 

l Restricted SaaS access on page 404 

l Explicit proxy and FortiGate Cloud Sandbox on page 413 

l Proxy chaining on page 416 

l WAN optimization SSL proxy chaining on page 421 

l Agentless NTLM authentication for web proxy on page 430 

l Multiple LDAP servers in Kerberos keytabs and agentless NTLM domain controllers on page 433 

l Learn client IP addresses on page 434 

l Explicit proxy authentication over HTTPS on page 436 

l mTLS client certificate authentication on page 438 

l CORS protocol in explicit web proxy when using session-based, cookie-enabled, and captive portalenabled SAML authentication on page 443 

l Display CORS content in an explicit proxy environment on page 447 

l HTTP connection coalescing and concurrent multiplexing for explicit proxy on page 449 

l Secure explicit proxy on page 451 

l Secure explicit proxy with client certificates on page 454 

l Explicit proxy logging on page 456 

l Configuring fast fallback for explicit proxy on page 467 

l Forward HTTPS requests to a web server without the need for an HTTP CONNECT message on page 470 

l Specifying outgoing interface and VRF for a web proxy forward server or isolator server on page 472 

l Isolator servers in proxy policies on page 474 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

# Explicit web proxy

Explicit web proxy can be configured on FortiGate for proxying HTTP and HTTPS traffic. 

To deploy explicit proxy, individual client browsers can be manually configured to send requests directly to the proxy, or they can be configured to download proxy configuration instructions from a Proxy Auto-Configuration (PAC) file. 

When explicit proxy is configured on an interface, the interface IP address can be used by client browsers to forward requests directly to the FortiGate. FortiGate also supports PAC file configuration. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/7f670ce0a1cca09ea45b3d921119162e5749f60a7b3bd79a18a8c6d23cbbbfc2.jpg)


Isolator servers can be applied in explicit proxy policies to distinguish isolated traffic from normal traffic in logs. See Isolator servers in proxy policies on page 474. 

# To configure explicit web proxy in the GUI:

1. Enable feature visibility in the GUI: 

a. Go to System $>$ Feature Visibility. 

b. Under Security Features, enable Explicit Proxy. 

c. Click Apply. 

2. Enable and configure explicit web proxy: 

a. Go to Network $>$ Explicit Proxy. 

b. Enable Explicit Web Proxy. 

c. Select port2 as the Listen on Interfaces and set the HTTP Port to 8080. 

d. Configure the remaining settings as needed. 

Explicit Proxy 

O Explicit Web Proxy 

Listen on Interfaces 

HTTP Port 

HTTPS Port 

FTP over HTTP 

FTP Port 

Proxy auto-config (PAC) 

PAC Port 

PAC File Content 

Proxy FQDN 

Max HTTP request length 

Max HTTP message length 

Unknown HTTP version 

Realm 

Default Firewall Policy Action 

Outgoing IP 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/37b49f6fc96d2da88a2c149410f1247e3a8e33d9ebf023cae65bdbd492489431.jpg)


Use HTTP Port Specify 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/f1d6612420ae3e326fedcc9566da4776b707c9f0b9239225af2b02345a20d283.jpg)


Use HTTP Port 

Specify 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/51941f3c1d34c3a21d65998e227feb0ec33a22ee6a1ffe9af67c7818f5809b37.jpg)


Use HTTP Port 

Upload 

default.fqdn 

pec 

cify 

e. Click Apply. 

3. Create an explicit web proxy policy: 

a. Go to Policy & Objects $>$ Proxy Policy. 

b. Click Create New. 

c. Set Proxy Type to Explicit Web and Outgoing Interface to port1. 

d. Also set Source and Destination to all, Schedule to always, Service to webproxy, and Action to ACCEPT. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/0cfd342f7746472753f888373296eee4c4c396c85148a03cadf495fd22ee01be.jpg)


e. Click OK to create the policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/ae825995f9d37cc502a78dc96abacd67351cbfdc5ef74a219620161299719ea8.jpg)


This example creates a basic policy. If required, security profiles can be enabled, and deep SSL inspection can be selected to inspect HTTPS traffic. 

4. Configure a client to use the FortiGate explicit proxy: 

Set the FortiGate IP address as the proxy IP address in the browser, or use an automatic configuration script for the PAC file. 

# To configure explicit web proxy in the CLI:

1. Enable and configure explicit web proxy: 

```txt
config web-proxy explicit  
set status enable  
set ftp-over-http enable  
set socks enable  
set http-incoming-port 8080  
set ipv6-status enable  
set unknown-http-version best-effort  
end  
config system interface  
edit "port2"  
set vdom "vdom1"  
set ip 10.1.100.1 255.255.255.0  
set allowaccess ping https ssh snmp http telnet  
set type physical  
set explicit-web-proxy enable  
set snmp-index 12  
end  
next  
end 
```

2. Create an explicit web proxy policy: 

```txt
config firewall proxy-policy edit 1 set name "proxy-policy-explicit" set proxy explicit-web set.dstif "port1" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set logtraffic all next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/47c5711b28138adaef1e9896ac470ced5c080894b507763b669d681b5cfa537c.jpg)


This example creates a basic policy. If required, security profiles can be enabled, and deep SSL inspection can be selected to inspect HTTPS traffic. 

3. Configure a client to use the FortiGate explicit web proxy: 

Set the FortiGate IP address as the proxy IP address in the browser, or use an automatic configuration script for the PAC file. 

# Downloading a PAC file using HTTPS

PAC files can be downloaded for an explicit proxy through the FortiGate's captive portal using HTTPS to ensure a secure download. 

In this example, a Windows PC has an HTTPS URL configured in its proxy settings to download a PAC file from a FortiGate by using a download link, https://cp.myqalab.local:7831/proxy.pac, through a captive portal. Once the PAC file is securely downloaded using HTTPS, browsers installed on the PC can use the proxy in the PAC file to visit a website. 

The global web proxy settings must be configured to use a customized SSL certificate because the default Fortinet_Factory certificate will not be accepted by Windows due to security restrictions. The customized SSL certificate is used as the HTTPS server's certificate on the FortiGate. All CA certificates in the server certificate must be installed and trusted on the Windows PC. 

# To download a PAC file using HTTPS:

1. Configure the explicit web proxy to get a PAC file through HTTPS: 

```txt
config web-proxy explicit
set pac-file-server-status enable
unset pac-file-server-port
set pac-file-name "proxy.pac"
set pac-file-data "function FindProxyForURL(url, host) {
// testtest
return "\PROXY 10.1.100.1:8080";
} 
```

```txt
}   
" setpac-file-through-https enable end 
```

2. Configure the captive portal to be used as an HTTPS server to provide the service to download the PAC file: 

```txt
config authentication setting set captive-portal-type ip set captive-portal-ip 10.1.100.1 set captive-portal-ssl-port 7831 end 
```

3. Configure the global web proxy settings to use a customized SSL certificate: 

```txt
config web-proxy global set ssl-cert "server_cert" end 
```

4. On the Windows PC, go to Settings $>$ Network & Internet $>$ Proxy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/bf8f4003a7d4836c361f9e2a4b5373985f0fd69c951812655aeb0a7b5229fa27.jpg)


5. In the Automatic proxy setup section, click Save to trigger the PAC file download from the HTTPS URL. 

# FTP proxy

FTP proxies can be configured on the FortiGate so that FTP traffic can be proxied. When the FortiGate is configured as an FTP proxy, FTP client applications should be configured to send FTP requests to the FortiGate. 

# To configure explicit FTP proxy in the GUI:

1. Enable and configure explicit FTP proxy: 

a. Go to Network $>$ Explicit Proxy. 

b. Enable Explicit FTP Proxy. 

c. Select port2 as the Listen on Interfaces and set the HTTP Port to 21. 

d. Configure the Default Firewall Policy Action as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/ac5de1ef671e5d92535fd54d1e09c66ea22338923e0cf0ab6c30990746fc7f70.jpg)


e. Click Apply. 

2. Create an explicit FTP proxy policy: 

a. Go to Policy & Objects $>$ Proxy Policy. 

b. Click Create New. 

c. Set Proxy Type to FTP and Outgoing Interface to port1. 

d. Also set Source and Destination to all, Schedule to always, and Action to ACCEPT. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/4dfcfaf8cc4d9b66794b4f2a2382a64500037235fddcbe11fe4a0f3d16333b68.jpg)


e. Click OK to create the policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/1780551ce4a824e0ee9289544dd913199b57712c313f4c406913b27a077d5f8d.jpg)


This example creates a basic policy. If required, security profiles can be enabled. 

3. Configure the FTP client application to use the FortiGate IP address. 

# To configure explicit FTP proxy in the CLI:

1. Enable and configure explicit FTP proxy: 

```tcl
config ftp-proxy explicit  
set status enable  
set incoming-port 21  
end  
config system interface  
edit "port2"  
set vdom "vdom1"  
set ip 10.1.100.1 255.255.255.0  
set allowaccess ping https ssh snmp http telnet  
set type physical  
set explicit-ftp-proxy enable  
set snmp-index 12  
next  
end 
```

2. Create an explicit FTP proxy policy: 

```batch
config firewall proxy-policy edit 4 set name "proxy-policy-ftp" set proxy ftp set.dstif "port1" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/09a4410ce74d570aa44709401e2cd6b467b86a0fab553ed5d615727d22617661.jpg)


This example creates a basic policy. If required, security profiles can be enabled. 

3. Configure the FTP client application to use the FortiGate IP address. 

# Changing the FTP mode from active to passive for explicit proxy

An explicit FTP proxy can convert an active FTP connection initiated by an FTP client to a passive FTP connection between the explicit FTP proxy and FTP server. 

```txt
config ftp-proxy explicit set server-data-mode {client | passive} end 
```

```txt
server-data-mode{client| Set the data selection mode on the FTP server side: passive} client:use the same transmission mode for client and server data 
```

sessions (default). 

l passive: use passive mode for server data sessions. 

In this example, a client that only supports active mode FTP connects to a remote FTP server through the explicit FTP proxy to download a text file (test1.txt). The explicit FTP proxy converts the active FTP connection to a passive connection between the explicit FTP proxy and the FTP server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/b5e98a560700d2fd9079eb3880d0062222b24e403bbe08ee3cc237f584483e50.jpg)


# To configure passive mode for FTP server data sessions:

1. Configure the web proxy: 

```batch
config ftp-proxy explicit set status enable set incoming-port 21 set server-data-mode passive end 
```

2. Enable the explicit FTP proxy on port1: 

```txt
config system interface edit "port1" set ip 10.1.100.2 255.255.255.0 set explicit-ftp-proxy enable next end 
```

3. Configure the firewall policy: 

```txt
config firewall proxy-policy edit 1 set proxy ftp set dstintf "port3" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" next end 
```

4. Get the client to download the text file from the FTP server (NcFTP is used in this example): 

```batch
ncftpget -E -r 0 -d stdout -u pc4user1@172.16.200.44 -p 123456 10.1.100.2 ./home/pc4user1/test1.txt   
...   
Cmd: PORT 10,1,100,11,151,115   
200: PORT command successful. Consider using PASV.   
Cmd: RETR /home/pc4user1/test1.txt 
```

5. In the FTP server logs, verify that the explicit FTP proxy converted the active FTP connection to a passive connection: 

2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2 [172.16.200.2]): dispatching PRE_CMD command 'PASV' to mod_exec   
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2 [172.16.200.2]): dispatching PRE_CMD command 'PASV' to modRewrite   
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2 [172.16.200.2]): dispatching PRE_CMD command 'PASV' to mod_tls   
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2 [172.16.200.2]): dispatching PRE_CMD command 'PASV' to mod_core   
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2 [172.16.200.2]): dispatching PRE_CMD command 'PASV' to mod_core   
2023-01-28 01:55:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2 [172.16.200.2]): dispatching CMD command 'PASV' to mod_core   
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2 [172.16.200.2]): in dir_check_full(): path $=$ '/home/pc4user1', fullpath $=$ '/home/pc4user1'   
2023-01-28 01:56:39,909 webproxy_pc04 proftpd[1104] webproxy_pc04 (172.16.200.2 [172.16.200.2]): Entering Passive Mode (172,16,20o,44,175,61).   
2023-01-28 01:56:39,91O webproxy_pc04 proftpd[11O4] webproxy_pcO4 (172.16.2oO.2 [172.16.2oO.2]): dispatching POST_CMD command 'PASV' to mod_exec   
2023-01-28 01:56:39,9Ioo webproxy_pcO4 proftpd[11O4] webproxy_pcO4 (172.16.2oO.2 [172.16.2oO.2]): dispatching LOG_CMD command 'PASV' to mod_log   
2023-01-28 01:56:39,9Ioo webproxy_pcO4 proftpd[1IO4] webproxy_pcO4 (172.16.2oO.2 [172.16.2oO.2]): dispatching PRE_CMD command 'RETR /home/pc4userl/testl.txt' to mod_exec 

# Transparent proxy

In a transparent proxy deployment, the user's client software, such as a browser, is unaware that it is communicating with a proxy. 

Users request internet content as usual, without any special client configuration, and the proxy serves their requests. FortiGate also allows users to configure in transparent proxy mode. 

To redirect HTTPS traffic, SSL deep inspection is required. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/dd82f675fd28afde10c51e301d0d69903991e5cac9050b3fc43fc5fdc68ad464.jpg)


HTTP and HTTPS traffic that is successfully redirected to a proxy policy is subject to security profiles configured on the proxy policy, not the base firewall policy. Security profiles configured on the base firewall policy still apply to other traffic, such as FTP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/9f481358ec822d86b73a41fa459dd7fd7b49a03853d794e82556384e71c23562.jpg)


Isolator servers can be applied in transparent proxy policies to distinguish isolated traffic from normal traffic in logs. See Isolator servers in proxy policies on page 474. 

# To configure transparent proxy in the GUI:

1. Configure a regular firewall policy with HTTP redirect: 

a. Go to Policy & Objects $>$ Firewall Policy. 

b. Click Create New. 

c. Name the policy appropriately, set the Incoming interface to port2, and set the Outgoing interface to port1. 

d. Also set Source and Destination to all, Schedule to always, Service to ALL, and Action to ACCEPT. 

e. Set Inspection Mode to Proxy-based and SSL Inspection to deep-inspection. 

f. Configure the remaining settings as needed. 

g. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/b498f971f751c73ed6ed1f45a2a68680d52060f619e2e122fcb7a417970fadda.jpg)


By default, HTTP redirect can only be enabled in the CLI. Enable Policy Advanced Options in Feature Visibility to configure it in the GUI. See Feature visibility on page 3855 on page 1 for more information. 

2. Configure a transparent proxy policy: 

a. Go to Policy & Objects $>$ Proxy Policy. 

b. Click Create New. 

c. Set Proxy Type to Transparent Web, set the Incoming Interface to port2, and set the Outgoing Interface to port1. 

d. Also set Source and Destination to all, Scheduleto always, Service to webproxy, and Action to ACCEPT. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/c6f81fad0062b5f9f6ae768bc967b4de0ae204c007561359d64be365794367e8.jpg)


e. Configure the remaining settings as needed. 

f. Click OK to create the policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/ccaa8ed5bd45b823e94d5534c762cd52ce2d786b2a750bf9b5358b41c55cd531.jpg)


This example creates a basic policy. If required, security profiles can be enabled, and deep SSL inspection can be selected to inspect HTTPS traffic. 

3. No special configuration is required on the client to use FortiGate transparent proxy. As the client is using the FortiGate as its default gateway, requests will first hit the regular firewall policy, and then be redirected to the transparent proxy policy. 

# To configure transparent proxy in the CLI:

1. Configure a regular firewall policy with HTTP redirect: 

```txt
config firewall policy edit 1 set name "LAN To WAN" set srcintf "port2" set dstintf "port1" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" set inspection-mode proxy set http-policy-redirect enable set fsso disable set ssl-ssh-profile "deep-inspection" set nat enable next end 
```

2. Configure a transparent proxy policy: 

```txt
config firewall proxy-policy edit 5 set name "proxy-policy-transparent" set proxy transparent-web set srcintf "port2" set dstintf "port1" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/53a2b7ef607836744930bd49909eb60f15a1c860e8ae8d222bbf01823a21ee4d.jpg)


This example creates a basic policy. If required, security profiles can be enabled, and deep SSL inspection can be selected to inspect HTTPS traffic. 

3. No special configuration is required on the client to use FortiGate transparent proxy. As the client is using the FortiGate as its default gateway, requests will first hit the regular firewall policy, and then be redirected to the transparent proxy policy. 

# Proxy policy addresses

Proxy addresses are designed to be used only by proxy policies. The following address types are available: 

l Host regex match on page 375 

l URL pattern on page 376 

l URL category on page 377 

l HTTP method on page 378 

l HTTP header on page 378 

l User agent on page 379 

l Advanced (source) on page 380 

l Advanced (destination) on page 381 

# Fast policy match

The fast policy match function improves the performance of IPv4 explicit and transparent web proxies on FortiGate devices. 

When enabled, after the proxy policies are configured, the FortiGate builds a fast searching table based on the different proxy policy matching criteria. When fast policy matching is disabled, web proxy traffic is compared to the policies one at a time from the beginning of the policy list. 

Fast policy matching is enabled by default, and can be configured with the following CLI command: 

```txt
config web-proxy global set fast-policy-match {enable | disable} end 
```

# Host regex match

In this address type, a user can create a hostname as a regular expression to match the Host field in the Layer 7 header of a packet. Once created, the hostname address can be selected as a destination of a proxy policy. This means that a policy will only allow or block requests that match the regular expression. 

This example creates a host regex match address with the pattern qa.[a-z]*.com. 

# To create a host regex match address in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Proxy $>$ Address. 

2. Click Create new. 

3. Set the following: 

l Name to Host Regex, 

l Type to Host Regex Match, and 

l Host Regex Pattern to qa.[a-z]*.com. 

New Address 

Name 

Color 

Type 

Host Regex Pattern 

Comments 

Host Regex 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/bf7c1b013dbd865adf278b9f7fd3139b6bcfe34f40a2c9a80dcc91b7d2d156cb.jpg)


Change 

qa.[a-z]*.com 

OK 

Cancel 

# 4. Click OK.

# To create a host regex match address in the CLI:

```txt
config firewall proxy-address edit"Host Regex" set type host-regex set host-regex"qa.[a-z]\*.com" next   
end 
```

# URL pattern

In this address type, a user can create a URL path as a regular expression. Once created, the path address can be selected as a destination of a proxy policy. This means that a policy will only allow or block requests that match the regular expression. 

This example creates a URL pattern address with the pattern /filetypes/. 

# To create a URL pattern address in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Proxy $>$ Address. 

2. Click Create new. 

3. Set the following: 

l Name to URL Regex, 

l Type to URL Pattern, 

l Host to all, and 

l URL Path Regex to /filetypes/. 

New Address 

Name 

Color 

Type 

Host 

URL Path Regex 

Comments 

URL Regex 

田 Change

URL Pattern 

all 

/filetypes/ 

OK 

Cancel 

# 4. Click OK.

# To create a URL pattern address in the CLI:

```txt
config firewall proxy-address edit"URL Regex" set type url set host "all" set path "/filetypes/" next   
end 
```

# URL category

In this address type, a user can create a URL category based on a FortiGuard URL ID. Once created, the address can be selected as a destination of a proxy policy. This means that a policy will only allow or block requests that match the URL category. 

The example creates a URL category address for URLs in the Education category. For more information about categories, see https://fortiguard.com/webfilter/categories. 

For information about creating and using custom local and remote categories, see Web rating override on page 2559, Using local and remote categories on page 2568, and External feeds on page 4364. 

# To create a URL category address in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Proxy $>$ Address. 

2. Click Create new. 

3. Set the following: 

l Name to url-category, 

l Type to URL Category, 

l Host to all, and 

l URL Category to Education. 

New Address 

Name 

Color 

Type 

Host 

URL Category 

Comments 

田 Change

all 

Education 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/a06d477bb9319c26e767f921bb700601fc9e2e66308e0bd52bda76ea620195cc.jpg)


Cancel 

# 4. Click OK.

# To create a URL category address in the CLI:

```txt
config firewall proxy-address edit"url-category" set type category 
```

```batch
set host "all" set category 30 next end 
```

To see a list of all the categories and their numbers, when editing the address, enter set category ?. 

# HTTP method

In this address type, a user can create an address based on the HTTP request methods that are used. Multiple method options are supported, including: CONNECT, DELETE, GET, HEAD, OPTIONS, OTHER, PATCH, POST, PUT, TRACE, and UPDATE. Once created, the address can be selected as a source of a proxy policy. This means that a policy will only allow or block requests that match the selected HTTP method. 

The example creates a HTTP method address that uses the GET method. 

# To create a HTTP method address in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Proxy $>$ Address. 

2. Click Create new. 

3. Set the following: 

l Name to method_get, 

l Type to HTTP Method, 

l Host to all, and 

l Request Method to GET. 

4. Click OK. 

# To create a HTTP method address in the CLI:

```txt
config firewall proxy-address edit "method_get" set type method set host "all" set method get next end 
```

# HTTP header

In this address type, a user can create a HTTP header as a regular expression. Once created, the header address can be selected as a source of a proxy policy. This means that a policy will only allow or block requests where the HTTP header matches the regular expression. 

This example creates a HTTP header address with the pattern Q[A-B]. 

# To create a HTTP header address in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Proxy $>$ Address. 

2. Click Create new. 

3. Set the following: 

l Name to HTTP-header, 

l Type to HTTP Header, 

l Host to all, 

l Header Name to Header_Test, and 

l Header Regex to Q[A-B]. 

4. Click OK. 

# To create a HTTP header address in the CLI:

```txt
config firewall proxy-address edit "method_get" set type header set host "all" set header-name "Header_Test" set header "Q[A-B]" next   
end 
```

# User agent

In this address type, a user can create an address based on the names of the browsers that are used as user agents. Multiple browsers are supported, such as Chrome, Firefox, Internet Explorer, and others. Once created, the address can be selected as a source of a proxy policy. This means that a policy will only allow or block requests from the specified user agent. 

This example creates a user agent address for Google Chrome. 

# To create a user agent address in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Proxy $>$ Address. 

2. Click Create new. 

3. Set the following: 

l Name to UA-Chrome, 

l Type to User Agent, 

l Host to all, and 

l User Agent to Google Chrome. 

4. Click OK. 

# To create a user agent address in the CLI:

```txt
config firewall proxy-address edit"UA-China" set type ua set host "all" set ua chrome next   
end 
```

# Browser version control

For security reasons, the user can restrict the browser version by specifying a range of the supported versions which can be set from the CLI using set ua-min-ver and set ua-max-ver. This option is available when the address Type is either User Agent or Advanced (Source). 

# To restrict the browser version:

```txt
config firewall proxy-address edit"ua-ver" set type ua set uafirefox set ua-min-verb "100.0.1" set ua-max-verb "160" next   
end 
```

# Advanced (source)

In this address type, a user can create an address based on multiple parameters, including HTTP method, User Agent, and HTTP header. Once created, the address can be selected as a source of a proxy policy. This means that a policy will only allow or block requests that match the selected address. 

This example creates an address that uses the get method, a user agent for Google Chrome, and an HTTP header with the pattern Q[A-B]. 

# To create an advanced (source) address in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Proxy $>$ Address. 

2. Click Create new. 

3. Set the following: 

l Name to advanced_src, 

l Type to Advanced (Source), 

l Host to all, 

l Request Method to GET, 

l User Agent to Google Chrome, and 

l HTTP header to Header_Test : Q[A-B]. 

4. Click OK. 

# To create an advanced (source) address in the CLI:

```ocaml
config firewall proxy-address edit"advance_src" set type src-advanced set host "all" set method get set ua chrome config header-group edit 1 set header-name "Header_Test" set header "Q[A-B]" next end next end 
```

# Advanced (destination)

In this address type, a user can create an address based on URL pattern and URL category parameters. Once created, the address can be selected as a destination of a proxy policy. This means that a policy will only allow or block requests that match the selected address. 

This example creates an address with the URL pattern /about that are in the Education category. For more information about categories, see https://fortiguard.com/webfilter/categories. 

# To create an advanced (destination) address in the GUI:

1. Go to Policy & Objects $>$ Addresses and select Proxy $>$ Address. 

2. Click Create new. 

3. Set the following: 

l Name to Advanced-dst, 

l Type to Advanced (Destination), 

l Host to all, 

l URL Path Regex to /about, and 

l URL Category to Education. 

New Address 

Name 

Color 

Type 

Host 

URL Path RegeX 

URL Category 

Comments 

Advanced-dst 

C 

Advanced (Destination) 

all 

/about 

Education 

0/255 

Cancel 

4. Click OK. 

# To create an advanced (destination) address in the CLI:

```txt
config firewall proxy-address edit"Advanced-dst" set typedst-advanced set host"ubc" set path "/about" set category 30 next   
end 
```

# Proxy policy security profiles

Web proxy policies support most security profile types. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/31de5bdae6c691dae16e53d7ca16172f183d19735870b5efa0cef4f522839920.jpg)


Security profiles must be created before they can be used in a policy, see Security Profiles on page 2036 for information. 

# Explicit web proxy policy

The security profiles supported by explicit web proxy policies are: 

l AntiVirus 

l Web Filter 

l Video Filter 

l DNS Filter 

l Application Control 

l IPS 

l DLP Profile 

l ICAP 

l Web Application Firewall 

l File Filter 

l SSL Inspection 

# To configure security profiles on an explicit web proxy policy in the GUI:

1. Go to Policy & Objects $>$ Proxy Policy. 

2. Click Create New. 

3. Set the following: 

<table><tr><td>Proxy Type</td><td>Explicit Web</td></tr><tr><td>Outgoing Interface</td><td>port1</td></tr></table>

<table><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>webproxy</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

4. In the Firewall / Network Options section, set Protocol Options to default. 

5. In the Security Profiles section, make the following selections (for this example, these profiles have all already been created): 

<table><tr><td>AntiVirus</td><td>av</td></tr><tr><td>Web Filter</td><td>urlfilter</td></tr><tr><td>Application Control</td><td>app</td></tr><tr><td>IPS</td><td>Sensor-1</td></tr><tr><td>DLP Profile</td><td>dlp</td></tr><tr><td>ICAP</td><td>default</td></tr><tr><td>Web Application Firewall</td><td>default</td></tr><tr><td>SSL Inspection</td><td>deep-inspection</td></tr></table>

6. Click OK to create the policy. 

# To configure security profiles on an explicit web proxy policy in the CLI:

```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf "port1" set srcaddr "all" set dstaddr "all" set service "web" set action accept set schedule "always" set utm-status enable set av-profile "av" set webfilter-profile "urlfilter" set dlp-profile "dlp" set ips-sensor "sensor-1" set application-list "app" set icap-profile "default" set waf-profile "default" set ssl-ssh-profile "deep-inspection" next end 
```

# Transparent proxy

The security profiles supported by transparent proxy policies are: 

l AntiVirus 

l Web Filter 

l Video Filter 

l DNS Filter 

l Application Control 

l IPS 

l DLP Profile 

l ICAP 

l Web Application Firewall 

l File Filter 

l SSL Inspection 

# To configure security profiles on a transparent proxy policy in the GUI:

1. Go to Policy & Objects $>$ Proxy Policy. 

2. Click Create New. 

3. Set the following: 

<table><tr><td>Proxy Type</td><td>Transparent Web</td></tr><tr><td>Incoming Interfae</td><td>port2</td></tr><tr><td>Outgoing Interface</td><td>port1</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>webproxy</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

4. In the Firewall / Network Options section, set Protocol Options to default. 

5. In the Security Profiles section, make the following selections (for this example, these profiles have all already been created): 

<table><tr><td>AntiVirus</td><td>av</td></tr><tr><td>Web Filter</td><td>urlfilter</td></tr><tr><td>Application Control</td><td>app</td></tr><tr><td>IPS</td><td>Sensor-1</td></tr><tr><td>DLP Profile</td><td>dlp</td></tr><tr><td>ICAP</td><td>default</td></tr></table>

Web Application Firewall default 

SSL Inspection deep-inspection 

6. Click OK to create the policy. 

# To configure security profiles on a transparent proxy policy in the CLI:

```txt
config firewall proxy-policy edit 2 set proxy transparent-web set srcintf "port2" set dstintf "port1" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set utm-status enable set av-profile "av" set webfilter-profile "urlfilter" set dlp-profile "dlp" set ips-sensor "sensor-1" set application-list "app" set icap-profile "default" set waf-profile "default" set ssl-ssh-profile "certificate-inspection" next end 
```

# FTP proxy

The security profiles supported by FTP proxy policies are: 

l AntiVirus 

l Application Control 

l IPS 

l File Filter 

l DLP Profile 

# To configure security profiles on an FTP proxy policy in the GUI:

1. Go to Policy & Objects $>$ Proxy Policy. 

2. Click Create New. 

3. Set the following: 

Proxy Type 

FTP 

Outgoing Interface 

port1 

<table><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

4. In the Firewall / Network Options section, set Protocol Options to default. 

5. In the Security Profiles section, make the following selections (for this example, these profiles have all already been created): 

<table><tr><td>AntiVirus</td><td>av</td></tr><tr><td>Application Control</td><td>app</td></tr><tr><td>IPS</td><td>Sensor-1</td></tr><tr><td>DLP Profile</td><td>dlp</td></tr></table>

6. Click OK to create the policy. 

# To configure security profiles on an FTP proxy policy in the CLI:

```txt
config firewall proxy-policy edit 3 set proxy ftp set dstintf "port1" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set utm-status enable set av-profile "av" set dlp-profile "dlp" set ips-sensor "sensor-1" set application-list "app" next end 
```

# Explicit proxy authentication

FortiGate supports multiple authentication methods. This topic explains using an external authentication server with Kerberos as the primary and NTLM as the fallback. 

# To configure Explicit Proxy with authentication:

1. Enable and configure the explicit proxy on page 387. 

2. Configure the authentication server and create user groups on page 387. 

3. Create an authentication scheme and rules on page 390. 

4. Create an explicit proxy policy and assign a user group to the policy on page 391. 

5. Verify the configuration on page 391. 

# Enable and configure the explicit proxy

To enable and configure explicit web proxy in the GUI: 

1. Go to Network $>$ Explicit Proxy. 

2. Enable Explicit Web Proxy. 

3. Select port2 as the Listen on Interfaces and set the HTTP Port to 8080. 

4. Configure the remaining settings as needed. 

5. Click Apply. 

To enable and configure explicit web proxy in the CLI: 

```txt
config web-proxy explicit  
set status enable  
set ftp-over-http enable  
set socks enable  
set http-incoming-port 8080  
set ipv6-status enable  
set unknown-http-version best-effort  
end  
config system interface  
edit "port2"  
set vdom "vdom1"  
set ip 10.1.100.1 255.255.255.0  
set allowaccess ping https ssh snmp http telnet  
set type physical  
set explicit-web-proxy enable  
set snmp-index 12  
end  
next  
end 
```

# Configure the authentication server and create user groups

Since we are using an external authentication server with Kerberos authentication as the primary and NTLM as the fallback, Kerberos authentication is configured first and then FSSO NTLM authentication is configured. 

For successful authorization, the FortiGate checks if user belongs to one of the groups that is permitted in the security policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/16c869d82a0e7fe272ff75e1bb22899925ac1204bb96834b851e8a09a2cfe158.jpg)


When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials. 

l To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3225 and Configuring client certificate authentication on the LDAP server on page 3240. 

l Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3233. 

# To configure an authentication server and create user groups in the GUI:

1. Configure Kerberos authentication: 

a. Go to User & Authentication $>$ LDAP Servers. 

b. Click Create New. 

c. Set the following: 

<table><tr><td>Name</td><td>Idap-kerberos</td></tr><tr><td>Server IP</td><td>172.18.62.220</td></tr><tr><td>Server Port</td><td>389</td></tr><tr><td>Common Name Identifier</td><td>cn</td></tr><tr><td>Distinguished Name</td><td>dc=fortinetqa,dc=local</td></tr></table>

d. Click OK 

2. Define Kerberos as an authentication service. This option is only available in the CLI. For information on generating a keytab, see Generating a keytab on a Windows server on page 392. 

3. Configure FSSO NTLM authentication: 

FSSO NTLM authentication is supported in a Windows AD network. FSSO can also provide NTLM authentication service to the FortiGate unit. When a user makes a request that requires authentication, the FortiGate initiates NTLM negotiation with the client browser, but does not process the NTLM packets itself. Instead, it forwards all the NTLM packets to the FSSO service for processing. 

a. Go to Security Fabric $>$ External Connectors. 

b. Click Create New and select FSSO Agent on Windows AD from the Endpoint/Identity category. 

c. Set the Name to FSSO, Primary FSSO Agent to 172.16.200.220, and enter a password. 

d. Click OK. 

4. Create a user group for Kerberos authentication: 

a. Go to User & Authentication $>$ User Groups. 

b. Click Create New. 

c. Set the Name to Ldap-Group, and Type to Firewall. 

d. In the Remote Groups table, click Add, and set the Remote Server to the previously created ldapkerberos server. 

e. Click OK. 

5. Create a user group for NTLM authentication: 

a. Go to User & Authentication $>$ User Groups. 

b. Click Create New. 

c. Set the Name to NTLM-FSSO-Group, Type to Fortinet Single Sign-On (FSSO), and add FORTINETQA/FSSO as a member. 

d. Click OK. 

# To configure an authentication server and create user groups in the CLI:

# 1. Configure Kerberos authentication:

```txt
config user ldap
edit "ldap-kerberos"
set server "172.18.62.220"
set cnid "cn"
set dn "dc=fortinetqa,dc=local"
set type regular
set username "CN=root,CN=Users,DC=fortinetqa,DC=local"
set password*****
next
end 
```

# 2. Define Kerberos as an authentication service:

```txt
config user krb-keytab edit "http_service" set pac-data disable set principal "HTTP/FGT.FORTINETQA.LOCal@FORTINETQA.LOCAL" set ldap-server "ldap-kerberos" set keytab "BQIAAABFAAIAEEZPU1RJTkVUUUEuTE9DQUwABEhUVFAAFEZHVC5GT1JUSU5FVFFBLkxPQ0FMAARIVFRQABRGR1QuRk9SVE10RVRRQS5MT0NBTAAAAAAGAAAAAAEAEACKLCM onpitnVAAAARQACABBGT1JUSU5FVFFBLkxPQ0FMAARIVFRQABRGR1QuRk9SVE10RVRRQS5MT0NBTAAAAAAGAAAAAEBADAAI iwjkJ6YrZ1QAAAE0AAgAQRk9SVE10RVRRQS5MT0NBTAAESFRUUAAURkdULKZPU1RJTkVUUUEuTE9DQUwAAAABAAAAAAQAF wAQUHo9uqR9cSkzyxdzKCEXdwwAAAF0AAgAQRk9SVE10RVRRQS5MT0NBTAAESFRUUAAURkdULKZPU1RJTkVUUUEuTE9DQUwAAAABAAAAAAQAEgAgzee854Aq1HhQiKJZvV4tL2Poy7hMIARQpK8MCB//BIAAAABNAAIAEZZPU1RJTkVUUUEuTE9DQUwAB EhUVFAAFEZHVC5GT1JUSU5FVFFBLkxPQ0FMAAAAAAAAAQAAAAAEEBAEG49vHEiiBghr63Z/lnwYru=" next end 
```

For information on generating a keytab, see Generating a keytab on a Windows server on page 392. 

# 3. Configure FSSO NTLM authentication:

```txt
config user fsso  
edit "1"  
set server "172.18.62.220"  
set password ***  
next  
end 
```

# 4. Create a user group for Kerberos authentication:

```txt
config user group edit "Ldap-Group" 
```

```txt
set member "ldap" "ldap-kerberos" next end 
```

5. Create a user group for NTLM authentication: 

```txt
config user group edit "NTLM-FSSO-Group" set group-type fsso-service set member "FORTINETQA/FSSO" next end 
```

# Create an authentication scheme and rules

Explicit proxy authentication is managed by authentication schemes and rules. An authentication scheme must be created first, and then the authentication rule. 

# To create an authentication scheme and rules in the GUI:

1. Create an authentication scheme: 

a. Go to Policy & Objects $>$ Authentication and select the Authentication Schemes tab. 

b. Click Create New. 

c. Set the Name to Auth-scheme-Negotiate and select Negotiate as the Method. 

d. Click OK. 

2. Create an authentication rule: 

a. Go to Policy & Objects $>$ Authentication and select the Authentication Rules tab. 

b. Click Create New. 

c. Set the Name to Auth-Rule, Source Address to all, and Protocol to HTTP. 

d. Enable Authentication Scheme, and select the just created Auth-scheme-Negotiate scheme. 

e. Click OK. 

# To create an authentication scheme and rules in the CLI:

1. Create an authentication scheme: 

```txt
config authentication scheme edit "Auth-scheme-Negotiate" set method negotiate << Accepts both Kerberos and NTLM as fallback next end 
```

2. Create an authentication rule: 

```txt
config authentication rule edit "Auth-Rule" set status enable set protocol http 
```

```txt
set srcaddr "all"  
set ip-based enable  
set active-auth-method "Auth-scheme-Negotiate"  
set comments "Testing"  
next  
end 
```

# Create an explicit proxy policy and assign a user group to the policy

To create an explicit proxy policy and assign a user group to it in the GUI: 

1. Go to Policy & Objects $>$ Proxy Policy. 

2. Click Create New. 

3. Set Proxy Type to Explicit Web and Outgoing Interface to port1. 

4. Set Source to all, and the just created user groups NTLM-FSSO-Group and Ldap-Group. 

5. Also set Destination to all, Schedule to always, Service to webproxy, and Action to ACCEPT. 

6. Click OK. 

To create an explicit proxy policy and assign a user group to it in the CLI: 

```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf "port1" set srcaddr "all" set dstaddr "all" set service "web" set action accept set schedule "always" set logtraffic all set groups "NTLM-FSSO-Group" "Ldap-Group" set av-profile "av" set ssl-ssh-profile "deep-custom" next end 
```

# Verify the configuration

Log in using a domain and system that would be authenticated using the Kerberos server, then enter the diagnose wad user list CLI command to verify: 

```txt
diagnose wad user list  
ID: 8, IP: 10.1.100.71, VDOM: vdom1  
user name : test1@FORTINETQA.LOCal  
duration : 389  
auth_type : IP  
auth_method : Negotiate 
```

```txt
pol_id : 1  
g_id : 1  
user_based : 0  
expire : no  
LAN:  
    bytes_in=4862 bytes_out=11893  
WAN:  
    bytes_in=7844 bytes_out=1023 
```

Log in using a system that is not part of the domain. The NTLM fallback server should be used: 

```txt
diagnose wad user list   
ID:2,IP:10.1.100.202,VDOM:vdom1   
user name :TEST31@FORTINETQA   
duration :7   
auth_type :IP   
auth_method :NTLM   
pol_id :1   
g_id :5   
user_based :0   
expire :no   
LAN: bytes_in=6156 bytes_out=16149   
WAN: bytes_in=7618 bytes_out=1917 
```

# Generating a keytab on a Windows server

A keytab is used to allow services that are not running Windows to be configured with service instance accounts in the Active Directory Domain Service (AD DS). This allows Kerberos clients to authenticate to the service through Windows Key Distribution Centers (KDCs). 

For an explanation of the process, see https://docs.microsoft.com/en-us/windowsserver/administration/windows-commands/ktpass. 

# To generate a keytab on a Windows server:

1. On the server, create a user for the FortiGate: 

l The service name is the FQDN for the explicit proxy interface, such as the hostname in the client browser proxy configuration. In this example, the service name is FGT. 

l The account only requires domain users membership. 

l The password must be very strong. 

l The password is set to never expire. 

2. Add the FortiGate FQDN in to the Windows DNS domain, as well as in-addr.arpa. 

3. Generate the Kerberos keytab using the ktpass command on Windows servers and many domain workstations: 

# ktpass -princ HTTP/<domain name of test fgt>@realm -mapuser <user> -pass <password> -crypto all -ptype KRB5_NT_PRINCIPAL -out fgt.keytab 

For example: 

```batch
ktpass -princ HTTP/FGT.FORTINETQA.LOCal@FORTINETQA.LOCAL -mapuser FGT -pass \*\*\*\*\*\*\*\*\* - crypto all -ptype KRB5_NT_PRINCIPAL -out fgt.keytab 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/f4454ccc2d156e3a35e78fff2dc393e3d294eece25f48ac2a44bc3721b87371f.jpg)


If the FortiGate is handling multiple keytabs in Kerberos authentication, use different passwords when generating each keytab. 

4. Encode the keytab to base64 in a text file: 

l On Windows: certutil -encode fgt.keytab tmp.b64 && findstr /v /c:- tmp.b64 > fgt.txt 

l On Linux: base64 fgt.keytab > fgt.txt 

l On MacOS: base64 -i fgt.keytab -o fgt.txt 

5. Use the code in fgt.txt as the keytab parameter when configuring the FortiGate. 

# Transparent web proxy forwarding

In FortiOS, there is an option to enable proxy forwarding for transparent web proxy policies and regular firewall policies for HTTP and HTTPS. 

In previous versions of FortiOS, you could forward proxy traffic to another proxy server (proxy chaining) with explicit proxy. Now, you can forward web traffic to the upstream proxy without having to reconfigure your browsers or publish a proxy auto-reconfiguration (PAC) file. 

Once configured, the FortiGate forwards traffic generated by a client to the upstream proxy. The upstream proxy then forwards it to the server. 

# To configure proxy forwarding:

1. Configure the web proxy forwarding server: 

```batch
config web-proxy forward-server  
edit "upStream-proxy_1"  
set ip 172.16.200.20  
set healthcheck enable  
set monitor "http://www.google.ca"  
next  
end 
```

2. Append the web proxy forwarding server to a firewall policy: 

```tcl
config firewall policy  
edit 1  
set name "LAN To WAN"  
set srcintf "port10"  
set dstintf "port9"  
set srcaddr "all"  
set dstaddr "all"  
set action accept 
```

```txt
set schedule "always"  
set service "ALL"  
set utm-status enable  
set logtraffic all  
set webproxy-forward-server "upStream-proxy_1"  
set fsso disable  
set av-profile "av"  
set ssl-ssh-profile "deep-custom"  
set nat enable  
next  
end 
```

# Selectively forward web requests to a transparent web proxy

Web traffic over HTTP/HTTPS can be forwarded selectively by the FortiGate's transparent web proxy to an upstream web proxy to avoid overwhelming the proxy server. Traffic can be selected by specifying the proxy address, which can be based on a FortiGuard URL category. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/55da0c966eedb1a0aa0484f718d2d65a4e5b88f007854579db84aa8e2663b38c.jpg)


The FortiGuard web filter service must be enabled on the downstream FortiGate. 

# Topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/3f0340d0d5ba16c3feaeca7a32a7f1734b1e79b98d012ee9b435f573d31b03eb.jpg)


# Forwarding behavior

The forward server will be ignored if the proxy policy matching for a particular session needs the FortiGate to see authentication information inside the HTTP (plain text) message. For example, assume that user authentication is required and a forward server is configured in the transparent web proxy, and the authentication method is an active method (such as basic). When the user or client sends the HTTP request over SSL with authentication information to the FortiGate, the request cannot be forwarded to the upstream proxy. Instead, it will be forwarded directly to the original web server (assuming deep inspection and httppolicy-redirect are enabled in the firewall policy). 

The FortiGate will close the session before the client request can be forwarded if all of the following conditions are met: 

l The certificate inspection is configured in the firewall policy that has the http-policy-redirect option enabled. 

l A previously authenticated IP-based user record cannot be found by the FortiGate's memory during the SSL handshake. 

l Proxy policy matching needs the FortiGate to see the HTTP request authentication information. 

This means that in order to enable user authentication and use webproxy-forward-server in the transparent web proxy policy at the same time, the following best practices should be followed: 

l In the firewall policy that has the http-policy-redirect option enabled, set ssl-ssh-profile to use the deep-inspection profile. 

l Use IP-based authentication rules; otherwise, the webproxy-forward-server setting in the transparent web proxy policy will be ignored. 

l Use a passive authentication method such as FSSO. With FSSO, once the user is authenticated as a domain user by a successful login, the web traffic from the user's client will always be forwarded to the upstream proxy as long as the authenticated user remains unexpired. If the authentication method is an active authentication method (such as basic, digest, NTLM, negotiate, form, and so on), the first session containing authentication information will bypass the forward server, but the following sessions will be connected through the upstream proxy. 

# Sample configuration

On the downstream FortiGate proxy, there are two category proxy addresses used in two separate transparent web proxy policies as the destination address: 

l In the policy with upstream_proxy_1 as the forward server, the proxy address category_infotech is used to match URLs in the information technology category. 

l In the policy with upstream_proxy_2 as the forward server, the proxy address category_social is used to match URLs in the social media category. 

# To configure forwarding requests to transparent web proxies:

1. Configure the proxy forward servers: 

```txt
config web-proxy forward-server  
edit "upStream-proxy_1"  
set ip 172.16.200.20  
next  
edit "upStream-proxy_2"  
set ip 172.16.200.46  
next  
end 
```

2. Configure the web proxy addresses: 

```txt
config firewall proxy-addressedit"category_infotech"set type categoryset host "all" 
```

```txt
set category 52  
next  
edit "category_social"  
set type category  
set host "all"  
set category 37  
next  
end 
```

3. Configure the firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port10"  
set dstintf "port9"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set http-policy-redirect enable  
set ssl-ssh-profile "deep-inspection"  
set av-profile "av"  
set nat enable  
next  
end 
```

4. Configure the proxy policies: 

```tcl
config firewall1 proxy-policy   
edit 1 set proxy transparent-web set srcintf "port10" set dstintf "port9" set srcaddr "all" set dstaddr "category_infotech" set service "webproxy" set action accept set schedule "always" set logtraffic all set webproxy-forward-server "upStream-proxy_1" set utm-status enable set ssl-ssh-profile "deep-inspection" set av-profile "av" next edit 2 set proxy transparent-web set srcintf "port10" set dstintf "port9" set srcaddr "all" 
```

```txt
set dstaddr "category_social"  
set service "webproxy"  
set action accept  
set schedule "always"  
set logtraffic all  
set webproxy-forward-server "upStream-proxy_2"  
set utm-status enable  
set ssl-ssh-profile "deep-inspection"  
set av-profile "av"  
next  
end 
```

# Transparent web proxy forwarding over IPv6

The IPv6-enabled forward server works the same way as the IPv4 forward server. For example, you can configure an IPv6 address or an FQDN that resolves to an IPv6 address for the forward server, and you can also use the IPv6 forward server in a forward server group. 

```txt
config web-proxy forward-server  
edit <name>  
    set addr-type {ip | ipv6 | fqdn}  
    set ipv6 <IPv6-address>  
    next  
end 
```

```txt
addr-type 
```

Specify the type of IP address for the web proxy forward server: 

l ip: use an IPv4 address. 

l ipv6: use an IPv6 address. 

l fqdn: use a fully qualified domain name (FQDN). 

```txt
ipv6 
```

Specify the IPv6 address for the web proxy forward server.  Available when addr-type is set to ipv6. 

# Example

In this example, an explicit web proxy with a forward server can be reached by an IPv6 address, and a client PC uses this explicit web proxy forward server to access a website, such as www.google.com. 

The IPv6 address is configured for the web proxy forward server, and then the configuration is added to a proxy policy. The web proxy forward server configuration could also be added to a proxy mode policy or a transparent web proxy policy. 

# To configure an IPv6 address in the GUI:

1. Go to Network $>$ Explicit Proxy. 

2. If disabled, enable Explicit Web Proxy. 

3. Under Web Proxy Forwarding Servers, click Create New. 

# Explicit Proxy

Max HTTP request length 

KB 

Max HTTP message length 

KB 

Unknown HTTP version 

Best Effort 

Reject 

Realm 

default 

Default Firewall Policy Action 

Accept 

Deny 

Outgoing IP 

Same as Interface IP 

Specify 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/5c3fab98d103cde5cafdebf3446358dcf731c6c0340b09b0d9223b594491ee47.jpg)


# Web Proxy Forwarding Servers

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/cdf2c8f25aaf08cba88da54305beaf14fa216c50aa47ccb1d60dfbe066bbe2c4.jpg)


Apply 

The New Forwarding Server pane opens. 

4. Set the following options, and click OK to create the forwarding server. 

Proxy Address Type 

IPv6 

Proxy Address 

2000:172:16:200::8 

Port 

8080 

Health Monitor 

Enable 

Health Check Monitor Site 

www.google.com 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/0bdbd83a8441622f0105addeceffe0d524232031a00cadb9c8f5cc3fd0e9ce8e.jpg)


5. Set the remaining options as needed, and click OK to save the explicit web proxy. 

6. Add the web proxy forward server to a proxy policy. 

# To configure an IPv6 address in the CLI:

1. Configure an IPv6 address for the web proxy forward server. 

In this example, address type is set to IPv6, and an IPv6 address is specified in a configuration (fgt6) for a web proxy forward server. 

```txt
config web-proxy forward-server  
edit "fgt6"  
set addr-type ipv6  
set ipv6 2000:172:16:200::8  
set port 8080  
next  
end 
```

2. Add the web proxy forward server to a proxy policy. 

The web proxy forward server configuration (fgt6) is added to the firewall proxy policy. 

```txt
config firewall proxy-policy edit 1 set uuid 560d8520-fa7b-51ed-e06a-df05ec145542 set proxy explicit-web set.dstif "port3" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set logtraffic all set srcaddr6 "all" set dstaddr6 "all" set webproxy-forward-server "fgt6" set utm-status enable set ssl-ssh-profile "deep-custom" set av-profile "av" next end 
```

3. View the traffic logs. 

An HTTP request to www.google.com was sent through the web proxy forward server over IPv6. 

```txt
12: date=2023-08-10 time=23:44:43 eventtime=1691736283529768562 tz=-0700" logid="000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=2000:10:1:100::11
srcport=44190 srcintf="port1" srcintfrole="undefined" dstcountry="United States"
srccountry="Reserved" dstip=2607:f8b0:400a:807::2004 dstport=80 dstintf="port3"
dstintfrole="undefined" sessionid=391251274 service="HTTP" proxyapertype="web-proxy" proto=6
action="accept" policyid=1 policytype="proxy-policy" poluuid="560d8520-fa7b-51ed-e06a-
df05ec145542" trandisp="snat+dnat" tranip=2000:172:16:200::8 tranport=8080
transip=2000:172:16:200::2 transport=21344 duration=22 wanin=2385 rcvbyte=2385 wanout=369
lanin=129 sentbyte=129 lanout=795 appcat="unscanned" 
```

# Upstream proxy authentication in transparent proxy mode

A downstream proxy FortiGate that needs to be authenticated by the upstream web proxy can use the basic authentication method to send its username and password, in the base64 format, to the upstream web proxy for authentication. If the authentication succeeds, web traffic that is forwarded from the downstream proxy FortiGate to the upstream proxy can be accepted and forwarded to its destinations. 

In this example, a school has a FortiGate acting as a downstream proxy that is configured with firewall policies for each user group (students and staff). In each policy, a forwarding server is configured to forward the web traffic to the upstream web proxy. 

The username and password that the upstream web proxy uses to authenticate the downstream proxy are configured on the forwarding server, and are sent to the upstream web proxy with the forwarded HTTP requests. 

<table><tr><td></td><td>Username</td><td>Password</td></tr><tr><td>student proxy.local:8080</td><td>students</td><td>ABC123</td></tr><tr><td>staff proxy.local:8081</td><td>staff</td><td>123456</td></tr></table>

On the downstream FortiGate, configure forwarding servers with the usernames and passwords for authentication on the upstream web proxy, then apply those servers to firewall policies for transparent proxy. For explicit web proxy, the forwarding servers can be applied to proxy policies. 

When the transparent proxy is configured, clients can access websites without configuring a web proxy in their browser. The downstream proxy sends the username and password to the upstream proxy with forwarded HTTP requests to be authenticated. 

# To configure the forwarding server on the downstream FortiGate:

```txt
config web-proxy forward-server  
edit "Student.Upstream_WebProxy"  
set addr-type fqdn  
set fqdn "studentproxy.local"  
set port 8080  
set username "student"  
set password ABC123  
next  
edit "Staff.Upstream_WebProxy"  
set addr-type fqdn  
set fqdn "staff proxy.local"  
set port 8081  
set username "staff"  
set password 123456  
next  
end 
```

# To configure firewall policies for transparent proxy:

```txt
config firewall policy edit1 set srcintf"Vlan_Student" set dstintf"port9" set srcaddr"Student_Subnet" set dstaddr"all" set action accept set schedule"always" set service "ALL" set utm-status enable set inspection-mode proxy set ssl-ssh-profile "deep-inspection" set av-profile "av" set webproxy-forward-server "Student.Upstream_WebProxy" set nat enable next edit2 set srcintf"Vlan_Staff" set dstintf"port9" set srcaddr"Staff_Subnet" set dstaddr"All" set action accept set schedule"always" set service "ALL" set utm-status enable set inspection-mode proxy set ssl-ssh-profile "deep-inspection" set av-profile "av" set webproxy-forward-server "Staff.Upstream_WebProxy" set nat enable next end 
```

# Multiple dynamic header count

Multiple dynamic headers are supported for web proxy profiles, as well as Base64 encoding and the append/new options. 

Administrators only have to select the dynamic header in the profile. The FortiGate will automatically display the corresponding static value. For example, if the administrator selects the $client-ip header, the FortiGate will display the actual client IP address. 

The supported headers are: 

<table><tr><td>$client-ip</td><td>Client IP address</td></tr><tr><td>$user</td><td>Authentication user name</td></tr><tr><td>$domain</td><td>User domain name</td></tr></table>

```powershell
$local grp Firewall group name
$remote grp Group name from authentication server
$proxy_name Proxy realm name 
```

# To configure dynamic headers using the CLI:

Since authentication is required, FSSO NTLM authentication is configured in this example. 

1. Configure LDAP: 

```txt
config user ldap
edit "ldap-kerberos"
set server "172.18.62.220"
set cnid "cn"a"
set dn "dc=fortinetqa,dc=local"
set type regular
set username "CN=root,CN=Users,DC=fortinetqa,DC=local"
set password*****
next
end 
```

2. Configure FSSO: 

```txt
config user fsso edit "1" set server "172.18.62.220" set password \*\*\*\*\*\*\* next end 
```

3. Configure a user group: 

```txt
config user group edit "NTLM-FSSO" set group-type fsso-service set member "FORTINETQA/FSSO" next end 
```

4. Configure an authentication scheme: 

```txt
config authentication scheme edit "au-sch-ntlm" set method ntlm next end 
```

5. Configure an authentication rule: 

```txt
config authentication rule edit "au-rule-fss0" set srcaddr "all" 
```

```txt
set active-auth-method "au-sch-ntlm" next end 
```

6. Create a web proxy profile that adds a new dynamic and custom Via header: 

```shell
config web-proxy profile
edit "test"
set log-header-change enable
config headers
edit 1
    set name "client-ip"
    set content "$client-ip"
next
edit 2
    set name "Proxy-Name"
    set content "$proxy_name"
next
edit 3
    set name "user"
    set content "$user"
next
edit 4
    set name "domain"
    set content "$domain"
next
edit 5
    set name "local grp"
    set content "$local grp"
next
edit 6
    set name "remote grp"
    set content "$remote grp"
next
edit 7
    set name "Via"
    set content "Fortigate-Proxy"
next
end
next 
```

7. In the proxy policy, append the web proxy profile created in the previous step: 

```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf "port1" set srcaddr "all" set dstaddr "all" set service "web" set action accept 
```

```txt
set schedule "always"  
set logtraffic all  
set groups "NTLM-FSS0"  
set webproxy-profile "test"  
set utm-status enable  
set av-profile "av"  
set webfilter-profile "content"  
set ssl-ssh-profile "deep-custom"  
next  
end 
```

8. Once traffic is being generated from the client, look at the web filter logs to verify that it is working. The corresponding values for all the added header fields are shown in the Web Filter card at Log & Report $>$ Security Events, in the Change headers section at the bottom of the Log Details pane. 

```txt
1: date=2019-02-07 time=13:57:24 logid="0344013632" type="utm" subtype="webfilter"
eventtype="http_header_change" level="notice" vd="vdom1" eventtime=1549576642 policyid=1
transid=50331689 sessionid=1712788383 user="TEST21@FORTINETQA" group="NTLM-FSSO"
profile="test" srcip=10.1.100.116 srcport=53278 dstip=172.16.200.46 dstport=80 srcinf="port2"
srcinfrole="undefined" dstinf="port1" dstinfrole="undefined" proto=6 service="HTTP"
url="http://172.16.200.46/" agent="curl/7.22.0" chgheaders="Added为客户-ip:
10.1.100.116|Proxy-Name: 1.1 100D.qa|user: TEST21|domain: FORTINETQA|local grp: NTLM-FSSO|remote grp: FORTINETQA/FSSO|Via: Fortigate-Proxy"
```

# Restricted SaaS access

Large organizations may want to restrict SaaS access to resources like Microsoft Office 365, Google Workspace, and Dropbox by tenant to block non-company login attempts and secure the users from accessing non-approved cloud resources. Many cloud vendors enable this by applying tenant restrictions for access control. For example, users accessing Microsoft 365 applications with tenant restrictions through the corporate proxy will only be allowed to log in as the company’s tenant and access the organization’s applications. 

To implement this, access requests from the clients pass through the company’s web proxy, which inserts headers to notify the SaaS service to apply tenant restrictions with the permitted tenant list. Users are redirected the SaaS service login page, and are only allowed to log in if they belong to the permitted tenant list. 

For more information, refer to the vendor-specific documentation: 

l Office 365: Restrict access to a tenant 

l Google Workspace: Block access to consumer accounts 

l Dropbox: Network control 

# Basic configuration

A web proxy profile can specify access permissions for Microsoft Office 365, Google Workspace, and Dropbox by inserting vendor-defined headers that restrict access to the specific accounts. Custom headers 

can also be inserted for any destination. The web proxy profile can then be applied to a firewall policy to control the header's insertion. 

# To implement Office 365 tenant restriction, Google Workspace account access control, and Dropbox network access control:

1. Configure a web proxy profile according to the vendors' specifications: 

a. Set the header name (defined by the service provider). 

b. Set the traffic destination (the service provider). 

c. Set the HTTP header content to be inserted into the traffic (defined by your settings). 

```tcl
config web-proxy profile  
edit <name>  
config headers  
edit <id>  
set name <string>  
set dstaddr <address>  
set action add-to-request  
set base64-encoding disable  
set add-option new  
set protocol https http  
set content <string>  
next  
end  
next 
```

2. Apply the web proxy profile to a policy. SSL deep inspection must be used in the firewall policy: 

The following table lists the vendor-specific config headers settings that must be configured in the web proxy profile (config web-proxy profile): 

<table><tr><td>Setting</td><td colspan="3">Vendor specification</td></tr><tr><td></td><td>Microsoft Office 365</td><td>Google Workspace</td><td>Dropbox</td></tr><tr><td>name &lt;string&gt;</td><td>• Restrict-Access-To-Tenants
• Restrict-Access-Context</td><td>• X-GoogApps-Allowed-Domains</td><td>• X-Dropbox-allowed-Team-Ids</td></tr><tr><td>dstaddr &lt;address&gt;</td><td>• Use the built-in Microsoft Office 365 address.</td><td>• Use the built-in G Suite address.</td><td>• Use the built-in wildcard.dropbox.com address.</td></tr><tr><td>content &lt;string&gt;</td><td>• Enter the domain for Restrict-Access-To-Tenants.
• Enter the directory ID for Restrict-Access-Context.</td><td>• Enter the domain.</td><td>• Enter the Dropbox team ID.</td></tr></table>

Due to vendors' changing requirements, these settings may no longer comply with the vendors' official guidelines. See the vendor documentation for more details. 

# Microsoft Office 365 example

In this example, a web proxy profile is created to control permissions for Microsoft Office 365 to allow corporate domains and deny personal accounts, such as Hotmail and Outlook that are accessed through login.live.com. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/55210cdf021e946e7bce466f60f854b7e08aa3a195c0b4dc920fc5c510ecc5b9.jpg)


1. When a user attempts to access login.microsoftonline.com, login.microsoft.com, or login.windows.net, the traffic will match a proxy inspection mode firewall policy with the assigned web proxy profile. 

2. The web proxy profile adds new headers to the customer tenant, indicating the allowed domain and restricted access for personal accounts. Next, the FortiGate starts a new connection with the Microsoft Office 365 domain controller including the new headers. 

3. The Microsoft Office 365 domain controller assesses this data and will allow or deny this access, then sends a reply to the FortiGate. 

4. The FortiGate sends a reply to the client. 

The FortiGate will only indicate the correct domains to be allowed or denied through the headers to Microsoft. The custom sign-in portal in the browser is generated by Microsoft. 

# Configuration summary

The following must be configured in FortiOS: 

l An FQDN address for login.live.com 

l An SSL inspection profile that applies deep inspection for login.live.com 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/1f9bb7ea79404c34ab45811bd91b7eb8f1b20b7abe719e7cea158dce267825b2.jpg)


Ensure that the firewall certificate is installed on the client machines. A company certificate signed by an internal CA is recommended. 

l A web filter profile in proxy mode with static URL filters for the SNI URLs 

l A web proxy profile that adds new headers to the customer tenant 

l A firewall policy using proxy mode inspection that applies the configured SSL SSL inspection, web filter, and web proxy profiles 

The Restrict-Access-To-Tenants and Restrict-Access-Context headers are inserted for incoming requests to: login.microsoftonline.com, login.microsoft.com, and login.windows.net, which are part of the Microsoft Office 365 address group. 

To restrict access to personal accounts using the login.live.com domain, the sec-Restrict-Tenant-Access-Policy header is inserted and uses restrict-msa as the header content. 

Before configuring the FortiGate, collect the information related to the company domain in the Office 365 contract. 

l Restrict-Access-To-Tenants: your <domain.com> 

l Restrict-Access-Context: Directory ID 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/5381851f7ce9a11c0a429bd524ecde2c800c34fdc877f65216adf18bf28973db.jpg)


To find the Directory ID related to the domain, locate it in the Azure portal, or use the whatismytenantid.com open tool. 

# To configure the FortiGate:

1. Add the FQDN address for login.live.com: 

```txt
config firewalladdress edit"login.live.com" set type fqdn set fqdn"login.live.com" next   
end 
```

2. Configure the SSL inspection profile. In this example, the deep-inspection profile is cloned, and the live.com FQDN is removed from the exemption list. 

a. Clone the deep-inspection profile: 

```ruby
config firewall SSL-ssh-profile
    clone "deep-inspection" to "Tenant"
end 
```

b. Edit the Tenant profile and remove live.com from the config ssl-exempt list. 

3. Configure the URL filter list: 

```tcl
config webfilter urlfilter
edit 1
set name "Auto-webfilterurlfilter"
config entries
edit 1
set url "login.microsoftonline.com"
set action allow
next
edit 2
set url "login.microsoft.com"
set action allow
next
edit 3
set url "login.windows.net"
set action allow
next
edit 4
set url "login.live.com"
set action allow
next
end 
```

```txt
next end 
```

4. Configure the web filter profile: 

```txt
config webfilter profile  
edit "Tenant"  
set comment "Office 365"  
set feature-set proxy  
config web  
set urlfilter-table 1  
end  
next  
end 
```

5. Configure the web proxy profile (enter the header names exactly as shown): 

```tcl
config web-proxy profile
edit "SaaS-Tenant-Restriction"
set header-client-ip pass
set header-via-request pass
set header-via-response pass
set header-x-forwarded-for pass
set header-x-forwarded-client-cert pass
set header-front-end-https pass
set header-x-authenticated-user pass
set header-x-authenticated-groups pass
set strip-encoding disable
set log-header-change disable
config headers
edit 1
    set name "Restrict-Access-To-Tenants"
    set dstaddr "login.microsoft.com" "login.microsoftonline.com"
"login.windows.net"
    set action add-to-request
    set base64-encoding disable
    set add-option new
    set protocol https http
    set content <domain>
    next
edit 2
    set name "Restrict-Access-Context"
    set dstaddr "login.microsoftonline.com" "login.microsoft.com"
"login.windows.net"
    set action add-to-request
    set base64-encoding disable
    set add-option new
    set protocol https http
    set content <directory_ID>
    next
edit 3
    set name "sec-Restrict-Tenant-Access-Policy" 
```

```txt
set dstaddr "login.live.com"  
set action add-to-request  
set base64-encoding disable  
set add-option new  
set protocol https http  
set content "restrict-msa"  
next  
end  
next  
end 
```


6. Configure the firewall policy:


```txt
config firewall policy   
edit10 set name"Tenant" set srcintf"port2" set dstintf"port1" set action accept set srcaddr "users-lan" set dstaddr"login.microsoft.com" "login.microsoftonline.com" "login.windows.net" "login.live.com" set schedule"always" set service"HTTP""HTTPS" set utm-status enable set inspection-mode proxy set webproxy-profile"SaaS-Tenant-Restriction" set ssl-ssh-profile "Tenant" set webfilter-profile "Tenant" set logtraffic all set nat enable next   
end 
```

# Testing the access

# To test the access to corporate domains and personal accounts:

1. Get a client to log in with their corporate email using the login.microsoftonline.com domain. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/82c4754a82d36f7116f28f3d264342b0f2253bafe560c06253f620a964d3b0b4.jpg)


2. The client is able to enter their credentials and log in successfully. 

3. Get a client to log in to their personal Outlook account. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/7d8b6f00ddda6691776b73ee80368a5f86e62ee9b346e041d701078abf4000e0.jpg)


4. After the client enters their credentials, a message appears that they cannot access this resource because it is restricted by the cross-tenant access policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/c55d86c829ca20b58eec66e6c53db670a13fd102c619f00aee9fc8678b11ebd6.jpg)


# Verifying the header insertion

# To verify the header insertion for corporate domains and personal accounts:

1. On the FortiGate, start running the WAD debugs: 

```txt
diagnose wad debug enable category http   
# diagnose wad debug enable level info   
# diagnose debug enable 
```

2. After a client attempts to access corporate domains, verify that the header information is sent to the Microsoft Active Directory: 

```javascript
[I][p:234][s:2481][r:33] wad_dump_fwd_http_req :2567 hreq=0x7fc75f0cd468 Forward request to server: POST /common/GetCredentialType?mkt=en-US HTTP/1.1 Host: login.microsoftonline.com Connection: keep-alive Content-Length: 1961 sec-ch-ua: " Not A;Brand";v="99", "Chromium";v="101", "Google Chrome";v="101" hprequestid: d7f706a8-1143-4cdd-ad52-1cc69dc7bb00 sec-ch-ua-mobile: ?0 User-Agent: Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/101.0.4951.54 Safari/537.36 client-request-id: 5c3d196d-5939-45cc-a45b-232b9ed13fce ... Restrict-Access-To-Tenants: fortinet-us.com Restrict-Access-Context: ***- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
```

3. After a client attempts to access a personal account, verify that the header information is sent to the Microsoft Active Directory: 

[I][p:234][s:2519][r:34] wad dump_fwd_http_req :2567 hreq=0x7fc75f0ce6a8 Forward request to server: GET /oauth20_authorize.srf?client_id=4765445b-32c6-49b0-83e6- 1d93765276ca&scope $\equiv$ 信息公开+profile $^+$ https%3a%2f%2fwww.office.com%2fv2%2fOfficeHome. All&redirect_ URI $\equiv$ https%3a%2f%2fwww.office.com%2flandingv2&response_type $\equiv$ code+id_ token&state $\equiv$ 7tAtndYhcA3132S--U0TyLVEtyIZs8FgndTpeYM9mJ1EeaX5nfqrsalnnPH41cHxfHGug6N5cbliK676v6xZgszgh_ JARVKrptZwBvjI2cbnZ4mttYNNdK1FTlbEtu5VBjgtBOX2u6v3F_ 9g7UikCpGTnBRGhvyTndT3EEIyAHvhg9LsKRtY3kxc8dQfk1iDjLcc3q-01r4rpxSx2xZSbwg_ KkAN3kCRQ9uLfeOzhiAcpvunuKmzGBWKnBhC4sJJkXrMEfXwCg4nsOjg&response_mode $\equiv$ form_ post&nonce $=$ 637877163655610380.MjNjZmM4NzQtOTU5My000GZlLTk0NTITzTZE5NDU2yjV10DdjNjViOTQwYmUtOTZ1 MS00M2Y5LTkyN2MtN2QyMjgwNjcxY2Uz&x-client-SLU $\equiv$ ID_NETSTANDARD2_0&x-client- Ver=6.12.1.0&uaid $=$ 5c3d196d593945cca45b232b9ed13fce&msproxy $=$ 1&issuer=mso&tenant $\equiv$ common&ui_ locales $\equiv$ en-US&epct $\equiv$ AQABAAAAAAAD--DLA3V07QrddgJg7WevrFA6SLaDsJUcjb1Bg90KonF3d_ 1fNJsdDAIH5h1JdUSGejEBIqsko-A7JX67PzaGdEJgOIGa37VhJzGTYBZ-KgATE9FHssnNmLjm_ dojr0dAT83xDhiqQTN2-UcYdcP2s3vPainF7Nques5ecXRaEoE9Vw9- sN7jfASOKPRWW03aI6buz0niABvA860YOWDb98vdJWPGkWE-euDr6n8_ zI5iaA&jshs $=$ 0&username $=$ ***\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*40outlook.com&login_hint $=$ \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \* \ *

```txt
Connection: keep-alive  
...  
Referer: https://login.microsoftonline.com/  
Accept-Encoding: gzip, deflate, br  
Accept-Language: en-US,en;q=0.9  
sec-Strict-Tenant-Access-Policy: restrict-msa 
```

# Explicit proxy and FortiGate Cloud Sandbox

Explicit proxy connections can leverage FortiGate Cloud Sandbox for advanced threat scanning and updates. This allows FortiGates behind isolated networks to connect to FortiCloud services. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/78297662933fc636b4c8220bf0eefe21f2f6fe4bbb6e4c77777d625deef03b11.jpg)


To configure FortiGuard services to communicate with an explicit proxy server: 

```txt
config system fortiguard set proxy-server-ip 172.16.200.44 set proxy-server-port 3128 set proxy-username "test1" set proxy-password \*\*\*\*\*\*\*   
end 
```

To verify the explicit proxy connection to FortiGate Cloud Sandbox: 

```ini
# diagnose debug application forticldd -1
Debug messages will be on for 30 minutes.
# diagnose debug enable
[2942] fds_handle_request: Received cmd 23 from pid-2526, len 0
[40] fds_queue_task: req-23 is added to Cloud-sandbox-controller
[178] fds_svr_default_task_xmit: try to get IPs for Cloud-sandbox-controller
[239] fds_resolution_addr: resolve aptctrl1.fortinet.com
[169] fds_get_addr: name=aptctrl1.fortinet.com, id=32, cb=0x2bc089
[101] dns_scanResp: DNS aptctrl1.fortinet.com -&gt; 172.16.102.21
[227] fds_resolution_cb: IP-1: 172.16.102.21
[665] fdsCtx_set_addr: server: 172.16.102.21:443
[129] fds_svr_default_pickup_server: Cloud-sandbox-controller: 172.16.102.21:443
[587] fds_http_start_server: server: 172.16.102.21:443
[579] ssl_new: SSL object is created
[117] https_create: proxy server 172.16.200.44 port:3128
[519] fds_http_connect: https_connect(172.16.102.21) is established.
[261] fds_svr_default_on_established: Cloud-sandbox-controller has connected to ip=172.16.102.21
[268] fds_svr_default_on_established: server-Cloud-sandbox-controller handles cmd-23 
```

```ini
[102] fds-pack Objects: number of objects: 1  
[75] fdsprint msg: FCPC: len=109  
[81] fdsprint msg: Protocol=2.0  
[81] fdsprint msg: Command=RegionList  
[81] fdsprint msg: Firmware=FG101E-FW-6.02-0917  
[81] fdsprint msg: SerialNumber=FG101E4Q17002429  
[81] fdsprint msg: TimeZone=-7  
[75] fdsprint msg: http req: len=248  
[81] fdsprint msg: POST https://172.16.102.21:443/FCPService HTTP/1.1  
[81] fdsprint msg: User-Agent: Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1)  
[81] fdsprint msg: Host: 172.16.102.21:443  
[81] fdsprint msg: Cache-Control: no-cache  
[81] fdsprint msg: Connection: close  
[81] fdsprint msg: Content-Type: application/occtet-stream  
[81] fdsprint msg: Content-Length: 301  
[524] fds_http_connect: http request to 172.16.102.21: header=248, ext=301.  
[257] fds_http_send: sent 248 bytes: pos=0, len=248  
[265] fds_http_send: 172.16.102.21: sent 248 byte header, now send 301-byte body  
[257] fds_http_send: sent 301 bytes: pos=0, len=301  
[273] fds_http_send: sent the entire request to server: 172.16.102.21:443  
[309] fds_http_recv: read 413 bytes: pos=413, buf_len=2048  
[332] fds_http_recv: received the header from server: 172.16.102.21:443, [HTTP/1.1 200  
Content-Type: application/occtet-stream  
Content-Length: 279  
Date: Thu, 20 Jun 2019 16:41:11 GMT  
Connection: close]  
[396] fds_http_recv: Do memmove buf_len=279, pos=279  
[406] fds_http_recv: server: 172.16.102.21:443, buf_len=279, pos=279  
[453] fds_http_recv: received a packet from server-172.16.102.21:443: sz=279, objs=1  
[194] __ssl_datactx_free: Done  
[839] ssl_free: Done  
[830] ssl(disconnect: Shutdown  
[481] fds_http_recv: obj-0: type=FCPR, len=87  
[294] fds_svr_default_on_response: server-Cloud-sandbox-controller handles cmd-23  
[75] fds-print msg: fcpr: len=83  
[81] fds-print msg: Protocol=2.0  
[81] fds-print msg: Response=202  
[81] fds-print msg: ResponseItem=Region:Europe,Global,Japan,US  
[81] fds-print msg: existing:Japan  
[3220] aptctrl_region_res: Got rsp: Region:Europe,Global,Japan,US  
[3222] aptctrl_region_res: Got rsp: Region existing:Japan  
[439] fds_send-reply: Sending 28 bytes data.  
[395] fds_free_tsk: cmd=23; reqnoreply=1  
# [136] fds_on_sys_fds_change: trace  
[2942] fds_handle_request: Received cmd 22 from pid-170, len 0  
[40] fds_queue_task: req-22 is added to Cloud-sandbox-controller  
[587] fds_http_start_server: server: 172.16.102.21:443  
[579] ssl_new: SSL object is created  
[117] https_create: proxy server 172.16.200.44 port:3128  
[519] fds_http_connect: https_connect(172.16.102.21) is established.  
[261] fds_svr_default_on_established: Cloud-sandbox-controller has connected to ip=172.16.102.21  
[268] fds_svr_default_on_established: server-Cloud-sandbox-controller handles cmd-22 
```

```ini
[102] fds-pack Objects: number of objects: 1  
[75] fdsprint msg: FCPC: len=146  
[81] fdsprint msg: Protocol=2.0  
[81] fdsprint msg: Command=UpdateAPT  
[81] fdsprint msg: Firmware=FG101E-FW-6.02-0917  
[81] fdsprint msg: SerialNumber=FG101E4Q17002429  
[81] fdsprint msg: TimeZone=-7  
[81] fdsprint msg: TimeZoneInMin=-420  
[81] fdsprint msg: DataItem=Region:US  
[75] fdsprint msg: http req: len=248  
[81] fdsprint msg: POST https://172.16.102.21:443/FCPService HTTP/1.1  
[81] fdsprint msg: User-Agent: Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1)  
[81] fdsprint msg: Host: 172.16.102.21:443  
[81] fdsprint msg: Cache-Control: no-cache  
[81] fdsprint msg: Connection: close  
[81] fdsprint msg: Content-Type: application/occtet-stream  
[81] fdsprint msg: Content-Length: 338  
[524] fds_http_connect: http request to 172.16.102.21: header=248, ext=338.  
[257] fds_http_send: sent 248 bytes: pos=0, len=248  
[265] fds_http_send: 172.16.102.21: sent 248 byte header, now send 338-byte body  
[257] fds_http_send: sent 338 bytes: pos=0, len=338  
[273] fds_http_send: sent the entire request to server: 172.16.102.21:443  
[309] fds_http_recv: read 456 bytes: pos=456, buf_len=2048  
[332] fds_http_recv: received the header from server: 172.16.102.21:443, [HTTP/1.1 200  
Content-Type: application/occtet-stream  
Content-Length: 322  
Date: Thu, 20 Jun 2019 16:41:16 GMT  
Connection: close]  
[396] fds_http_recv: Do memmove buf_len=322, pos=322  
[406] fds_http_recv: server: 172.16.102.21:443, buf_len=322, pos=322  
[453] fds_http_recv: received a packet from server-172.16.102.21:443: sz=322, objs=1  
[194] __ssl_datactx_free: Done  
[839] ssl_free: Done  
[830] ssl(disconnect: Shutdown  
[481] fds_http_recv: obj-0: type=FCPR, len=130  
[294] fds_svr_default_on_response: server-Cloud-sandbox-controller handles cmd-22  
[75] fds.print msg: fcpr: len=126  
[81] fds.print msg: Protocol=2.0  
[81] fds.print msg: Response=202  
[81] fds.print msg: ResponseItem=Server1:172.16.102.51:514  
[81] fds.print msg: Server2:172.16.102.52:514  
[81] fds.print msg: Contract: 20210215  
[81] fds.print msg: NextRequest: 86400  
[615] parse_apt_contract_time_str: The APTContract is valid to Mon Feb 15 23:59:59 2021  
[616] parse_apt_contract_time_str: FGT current local time is Thu Jun 20 09:41:16 2019  
[3289] aptctrl_update_res: Got rsp: APT=172.16.102.51:514 APTAlter=172.16.102.52:514 next-upd=86400  
[395] fds_free_tsk: cmd=22; req.noreply=1 
```

# Proxy chaining

For the explicit web proxy you can configure web proxy forwarding servers to use proxy chaining to redirect web proxy sessions to other proxy servers. Proxy chaining can be used to forward web proxy sessions from the FortiGate unit to one or more other proxy servers on your network or on a remote network. You can use proxy chaining to integrate the FortiGate explicit web proxy with a web proxy solution that you already have in place. 

A FortiGate unit can forward sessions to most web proxy servers including a remote FortiGate unit with the explicit web proxy enabled. No special configuration of the explicit web proxy on the remote FortiGate unit is required. 

You can deploy the explicit web proxy with proxy chaining in an enterprise environment consisting of small satellite offices and a main office. If each office has a FortiGate unit, users at each of the satellite offices can use their local FortiGate unit as an explicit web proxy server. The satellite office FortiGate units can forward explicit web proxy sessions to an explicit web proxy server at the central office. From here the sessions can connect to web servers on the Internet. 

FortiGate proxy chaining does not support web proxies in the proxy chain authenticating each other. 

The following examples assume explicit web proxy has been enabled. 

# To enable explicit web proxy in the GUI:

1. Go to System $>$ Feature Visibility. 

2. In the Security Features column, enable Explicit Proxy. 

3. Configure the explicit web proxy settings. See Explicit web proxy on page 364. 

# To add a web proxy forwarding server in the GUI:

1. Go to Network $>$ Explicit Proxy. The Explicit Proxy page opens. 

2. In the Web Proxy Forwarding Servers section, click Create New. 

3. Configure the server settings: 

<table><tr><td>Name</td><td>Enter the name of the forwarding server.</td></tr><tr><td>Proxy Address Type</td><td>Select the type of IP address of the forwarding server. A forwarding server can have an FQDN or IP address.</td></tr><tr><td>Proxy Address</td><td>Enter the IP address of the forwarding server.</td></tr><tr><td>Port</td><td>Enter the port number on which the proxy receives connections. Traffic leaving the FortiGate explicit web proxy for this server has its destination port number changed to this number.</td></tr><tr><td>Server Down Action</td><td>Select the action the explicit web proxy will take if the forwarding server is down.
• Block: Blocks the traffic if the remote server is down.
• Use Original Server: Forwards the traffic from the FortiGate to its destination as if no forwarding server is configured.</td></tr></table>

Health Monitor 

Select to enable health check monitoring. 

Health Check Monitor Site 

Enter the address of a remote site. 

4. Click OK. 

# Example

The following example adds a web proxy forwarding server named fwd-srv at address proxy.example.com and port 8080. 

# To add a web proxy forwarding server in the CLI:

```txt
config web-proxy forward-server  
edit fwd-srv  
set addr-type fqdn  
set fqdn proxy.example.com  
set port 8080  
next  
end 
```

# Web proxy forwarding server monitoring and health checking

By default, a FortiGate unit monitors a web proxy forwarding server by forwarding a connection to the remote server every 10 seconds. The remote server is assumed to be down if it does not respond to the connection. FortiGate continues checking the server. The server is assumed to be back up when the server sends a response. If you enable health checking, the FortiGate unit attempts to get a response from a web server every 10 seconds by connecting through the remote forwarding server. 

You can configure health checking for each remote server and specify a different website to check for each one. 

If the remote server is found to be down you can configure the FortiGate unit to block sessions until the server comes back up or to allow sessions to connect to their destination, bypassing the remote forwarding server. You cannot configure the FortiGate unit to fail over to another remote forwarding server. 

# To configure proxy server monitor and health checking in the GUI:

1. Go to Network $>$ Explicit Proxy. The Explicit Proxy page opens. 

2. In the Web Proxy Forwarding Servers section, edit a server. 

3. Configure the Server Down Action and Health Monitor settings. 

<table><tr><td>Server Down Action</td><td>Select the action the explicit web proxy will take if the forwarding server is down.
• Block: Blocks the traffic if the remote server is down.
• Use Original Server: Forwards the traffic from the FortiGate to its destination as if no forwarding server configured.</td></tr><tr><td>Health Monitor</td><td>Select to enable health check monitoring.</td></tr><tr><td>Health Check Monitor Site</td><td>Enter the address of a remote site.</td></tr></table>

# 4. Click OK.

# Example

The following example enables health checking for a web proxy forwarding server and sets the server down option to bypass the forwarding server if it is down. 

# To configure proxy server monitor and health checking in the CLI:

```batch
config web-proxy forward-server  
edit fwd-srv  
set healthcheck enable  
set monitor http://example.com  
set server-down-option pass  
next  
end 
```

# Grouping forwarding servers and load balancing traffic to the servers

You can add multiple web proxy forwarding servers to a forwarding server group and then add the server group to an explicit web proxy policy instead of adding a single server. Forwarding server groups are created from the FortiGate CLI but can be added to policies from the web-based manager (or from the CLI). 

When you create a forwarding server group you can select a load balancing method to control how sessions are load balanced to the forwarding servers in the server group. Two load balancing methods are available: 

l Weighted load balancing sends more sessions to the servers with higher weights. You can configure the weight for each server when you add it to the group. 

l Least-session load balancing sends new sessions to the forwarding server that is processing the fewest sessions. 

When you create a forwarding server group you can also enable affinity. Enable affinity to have requests from the same client processed by the same server. This can reduce delays caused by using multiple servers for a single multi-step client operation. Affinity takes precedence over load balancing. 

You can also configure the behavior of the group if all of the servers in the group are down. You can select to block traffic or you can select to have the traffic pass through the FortiGate explicit proxy directly to its destination instead of being sent to one of the forwarding servers. 

# Example

The following example adds a forwarding server group that uses weighted load balancing to load balance traffic to three forwarding servers. Server weights are configured to send most traffic to server2. The group has affinity enabled and blocks traffic if all of the forward servers are down. 


To configure load balancing in the CLI:


```txt
config web-proxy forward-server  
edit server_1  
    set ip 172.20.120.12  
    set port 8080  
next  
edit server_2  
    set ip 172.20.120.13  
    set port 8000  
next  
edit server_3  
    set ip 172.20.120.14  
    set port 8090  
next  
end 
```

```txt
config web-proxy forward-server-group  
edit New-fwd-group  
set affinity enable  
set ldb-method weighted  
set group-down-option block  
config server-list  
edit server_1  
set weight 10  
next  
edit server_2  
set weight 40  
next  
edit server_3  
set weight 10  
next  
end  
next  
end 
```

# Adding proxy chaining to an explicit web proxy policy

You can enable proxy chaining for web proxy sessions by adding a web proxy forwarding server or server group to an explicit web proxy policy. In a policy you can select one web proxy forwarding server or server group. All explicit web proxy traffic accepted by this security policy is forwarded to the specified web proxy forwarding server or server group. 

# To add an explicit web proxy forwarding server in the GUI:

1. Go to Policy & Objects $>$ Proxy Policy and click Create New. 

2. Configure the policy settings: 

Proxy Type 

Explicit Web 

<table><tr><td>Outgoing Interface</td><td>wan1</td></tr><tr><td>Source</td><td>Internal_subnet</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>webproxy</td></tr><tr><td>Action</td><td>Accept</td></tr></table>

3. Enable Web Proxy Forwarding Server and select the forwarding server, (for example,fwd-srv). 

4. Click OK. 

# Example

The following example adds a security policy that allows all users on the 10.31.101.0 subnet to use the explicit web proxy for connections through the wan1 interface to the Internet. The policy forwards web proxy sessions to a remote forwarding server named fwd-srv. 

# To add an explicit web proxy forwarding server in the CLI:

```txt
config firewall proxy-policy edit0 set proxy explicit-web set.dstif"wan1" set srcaddr "Internal_subnet" set dstaddr "all" set service "webproxy" set action accept set schedule"always" set webproxy-forward-server "fwd-srv" next end 
```

# Using TLS 1.3 with web proxy forward servers

A FortiGate can handle TLS 1.3 traffic in both deep and certificate inspection modes. 

# Example

The following example demonstrates that the Squid server and the FortiGate can handle TLS 1.3 traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/9570e10aa95f0b4ef198a0683b6f583d0cb0fab3bcd5aa0eec42cced0efd0c36.jpg)


The following output from the Squid server demonstrates that the FortiGate supports TLS 1.3 traffic and forwards the hello retry request back to the client PC. The client PC then sends the client hello again, and the connection is successfully established. 

<table><tr><td>No.</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td></tr><tr><td>1</td><td>0.000000</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TCP</td><td>74 58996 = 443 [SYN] Seq:0x0x64240 Lenv:0 N5=1460 SACK_PEN1 Tsval=84354009 Tscr=0 N5=128</td></tr><tr><td>2</td><td>0.000016</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TCP</td><td>74 443 = 58896 [SYN, ACK] Seq:0x Ack=1 Wm=14480 Len=0 N5=1460 SACK_PEN1 Tsval=34678 Tscr=8435402</td></tr><tr><td>3</td><td>0.000041</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TCP</td><td>66 58996 = 443 [ACK] Seq:1 Ack=1 Wm=64256 Lenv:0 Tsval=84354029 Tscr=34678</td></tr><tr><td>4</td><td>0.000275</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TLSv1.3</td><td>583 Client Hello</td></tr><tr><td>5</td><td>0.000280</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TCP</td><td>66 443 = 58996 [ACK] Seq:1 Ack=518 Wm=15616 Len=0 Tsval=34678 Tscr=84354005</td></tr><tr><td>6</td><td>0.000545</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TLSv1.3</td><td>159 Hello Retry Request</td></tr><tr><td>7</td><td>0.049096</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TCP</td><td>66 58996 = 443 [ACK] Seq:518 Ack=94 Wm=64256 Len=0 Tsval=84354079 Tscr=34682</td></tr><tr><td>8</td><td>0.050259</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TLSv1.3</td><td>589 Change Cipher Spec, Client Hello</td></tr><tr><td>9</td><td>0.050532</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TCP</td><td>66 443 = 58996 [ACK] Seq:94 Ack=1041 Wm=16640 Len=0 Tsval=34683 Tscr=84354000</td></tr><tr><td>10</td><td>0.077422</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TLSv1.3</td><td>1514 Server Hello, Change Cipher Spec, Application Data</td></tr><tr><td>11</td><td>0.077457</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TLSv1.3</td><td>1514 Application Data [TCP segment of a reassembled PDU]</td></tr><tr><td>12</td><td>0.077440</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TLSv1.3</td><td>317 Application Data, Application Data</td></tr><tr><td>13</td><td>0.078252</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TCP</td><td>66 58996 = 443 [ACK] Seq:1001 Ack=3241 Wm=6292 Len=0 Tsval=84354108 Tscr=34685</td></tr><tr><td>14</td><td>0.079669</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TLSv1.3</td><td>140 Application Data</td></tr><tr><td>15</td><td>0.081404</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TLSv1.3</td><td>169 Application Data</td></tr><tr><td>16</td><td>0.081410</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TCP</td><td>66 443 = 58996 [ACK] Seq:3241 Ack=1218 Wm=16640 Len=0 Tsval=34686 Tscr=84354109</td></tr><tr><td>17</td><td>0.101760</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TLSv1.3</td><td>657 Application Data</td></tr><tr><td>18</td><td>0.101850</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TLSv1.3</td><td>657 Application Data</td></tr><tr><td>19</td><td>0.102090</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TCP</td><td>66 58996 = 443 [ACK] Seq:1218 Ack=4423 Wm=64128 Len=0 Tsval=84354131 Tscr=34688</td></tr><tr><td>20</td><td>0.1121950</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TLSv1.3</td><td>735 Application Data, Application Data, Application Data, Application Data</td></tr><tr><td>21</td><td>0.115588</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TLSv1.3</td><td>90 Application Data</td></tr><tr><td>22</td><td>0.115632</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TCP</td><td>66 443 = 58996 [FIN, ACK] Seq:5092 Ack=1242 Wm=16640 Len=0 Tsval=34689 Tscr=84354145</td></tr><tr><td>23</td><td>0.116040</td><td>10.1.100.66</td><td>13.56.33.144</td><td>TCP</td><td>66 58996 = 443 [ACK] Seq:1242 Ack=8202 Wm=64128 Len=0 Tsval=84354145 Tscr=34689</td></tr><tr><td>24</td><td>0.116046</td><td>13.56.33.144</td><td>10.1.100.66</td><td>TCP</td><td>66 443 = 58996 [ACK] Seq:5093 Ack=1243 Ack=16640 Len=0 Tsval=34689 Tscr=84354145</td></tr></table>

# WAN optimization SSL proxy chaining

An SSL server does not need to be defined for WAN optimization (WANOpt) SSL traffic offloading (traffic acceleration). The server side FortiGate uses an SSL profile to resign the HTTP server's certificate, both with and without an external proxy, without an SSL server configured. GCM and ChaCha ciphers can also be used in the SSL connection. 

# Examples

In these examples, HTTPS traffic is accelerated without configuring an SSL server, including with a proxy in between, and when the GCM or ChaCha ciphers are used. 

# Example 1

In this example, the server certificate is resigned by the server side FortiGate, and HTTPS traffic is accelerated without configuring an SSL server. 

HTTPS traffic with the GCM or ChaCha cipher can pass though WANOpt tunnel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/c98e81dafa8236e3168e729bfa9ef4340aced137a76f8203c80d88823f5d0092.jpg)


# To configure FGT_A:

1. Configure the hard disk to perform WANOpt: 

```txt
config system storage  
edit "HDD2"  
set status enable  
set usage wanopt  
set wanopt-mode mix  
next  
end 
```

2. Configure the WANOpt peer and profile: 

```txt
config wanopt peer edit "FGT-D" set ip 120.120.120.172 next end 
```

```txt
config wanopt profile  
edit "test"  
config http  
set status enable  
set ssl enable  
end  
next  
end 
```

3. Create an SSL profile with deep inspection on HTTPS port 443: 

```txt
config firewallssl-ssh-profile edit"ssl" confighttps setports443 setstatusdeep-inspection end next   
end 
```

4. Configure a firewall policy in proxy mode with WANOpt enabled and the WANOpt profile selected: 

```txt
config firewall policy  
edit 1  
set name"WANOPT-A"  
set srcintf"port21"  
set dstintf"port27"  
set action accept  
set srcaddr"all"  
set dstaddr"all"  
set schedule"always"  
set service"ALL"  
set utm-status enable  
set inspection-mode proxy  
set profile-protocol-options"protocol"  
set ssl-ssl-profile"ssl"  
set wanopt enable  
set wanopt-profile "test"  
set nat enable  
next  
end 
```

# To configure FGT_D:

1. Configure the hard disk to perform WANOpt: 

```txt
config system storage  
edit "HDD2"  
set status enable  
set usage wanopt  
set wanopt-mode mix  
next  
end 
```

2. Configure the WANOpt peer: 

```txt
config wanopt peer edit "FGT-A" set ip 110.110.110.171 next end 
```

3. Create an SSL profile with deep inspection on HTTPS port 443. The default Fortinet_CA_SSL certificate is used to resign the server certificate: 

```txt
config firewallssl-ssh-profile edit"ssl" confighttps setports443 setstatusdeep-inspection end next   
end 
```

4. Configure a firewall policy in proxy mode with WANOpt enabled and passive WANOpt detection: 

```txt
config firewall policy  
edit 1  
set name"WANOPT-B"  
set srcintf"port27"  
set dstintf"port23"  
set action accept  
set srcaddr"All"  
set dstaddr"All"  
set schedule"always"  
set service"ALL"  
set utm-status enable  
set inspection-mode proxy  
set WANopt enable  
set WANopt-detection passive  
set nat enable  
next  
end 
```

5. Configure a proxy policy to apply the SSL profile: 

```txt
config firewall proxy-policy edit 100 set proxy wanopt set dstintf "port23" set srcaddr "all" set dstaddr "all" set service "ALL" set action accept set schedule "always" set utm-status enable set profile-protocol-options "protocol" set ssl-ssh-profile "ssl" next end 
```

# To confirm that traffic is accelerated:

1. On the client PC, curl a 10MB test sample for the first time: 

```batch
root@client:/tmp# curl -k https://172.16.200.144/test_10M.pdf -O  
% Total % Received % Xferd Average Speed Time Time Current  
Dload Upload Total Spent Left Speed  
100 9865k 100 9865k 0 0 663k 0 0:00:14 0:00:15 ----- 1526k 
```

It takes 15 seconds to finish the download. 

2. On FGT_A, check the WAD statistics: 

```txt
diagnose wad stats worker.tunnel comp.n_in_raw_bytes 10155840 comp.n_in_comp_bytes 4548728 comp.n_out_raw_bytes 29624 comp.n_out_comp_bytes 31623 
```

```txt
diagnose wad stats worker.protos.htm   
wan.bytes_in 0   
wan.bytes_out 0   
lan.bytes_in 760   
lan.bytes_out 10140606   
tunnel.bytes_in 4548728   
tunnel.bytes_out 31623 
```

3. Curl the same test sample a second time: 

```batch
root@client:/tmp# curl -k https://172.16.200.144/test_10M.pdf -O  
% Total % Received % Xferd Average Speed Time Time Current  
Dload Upload Total Spent Left Speed  
100 9865k 100 9865k 0 0 663k 0 0:00:01 0:00:01 ----- 1526k 
```

It now takes less than one second to finish the download. 

4. On FGT_A, check the WAD statistics again: 

```txt
diagnose wad stats worker.tunnel comp.n_in_raw_bytes 10181157 comp.n_in_comp_bytes 4570331 comp.n_out_raw_bytes 31627 comp.n_out_comp_bytes 34702 
```

```txt
diagnose wad stats worker.protoos.http  
wan.bytes_in 0  
wan.bytes_out 0  
lan.bytes_in 1607  
lan.bytes_out 20286841  
tunnel.bytes_in 4570331  
tunnel.bytes_out 34702 
```

The tunnel bytes are mostly unchanged, but the LAN bytes are doubled. This means that the bytes of the second curl come from the cache, showing that the traffic is accelerated. 

# To confirm that a curl using the GCM cipher is accepted and accelerated:

1. On the client PC, curl a 10MB test sample with the GCM cipher: 

root@client:/tmp# curl -v -k --ciphers DHE-RSA-AES128-GCM-SHA256 https://172.16.200.144/test_ 10M.pdf -0   
\* Trying 172.16.200.144...   
\* TCP_NODELAY set % Total $\%$ Received $\%$ Xferd Average Speed Time Time Current Dload Upload Total Spent Left Speed 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 172.16.200.144 (172.16.200.144) port 443 (#0)   
\* ALPN, offering h2   
\* ALPN, offering http/1.1   
\* Cipher selection: DHE-RSA-AES128-GCM-SHA256   
\* successfully set certificate verify locations:   
\* CAfile: /etc/ssl/certs/ca-certificates.crt 

```eml
CApath: none   
} [5 bytes data]   
\* TLSv1.3 (OUT), TLS handshake, Client hello (1):   
} [512 bytes data]   
\* TLSv1.3 (IN), TLS handshake, Server hello (2):   
{ [100 bytes data]   
\* TLSv1.2 (IN), TLS handshake, Certificate (11):   
{ [1920 bytes data]   
\* TLSv1.2 (IN), TLS handshake, Server key exchange (12):   
{ [783 bytes data]   
\* TLSv1.2 (IN), TLS handshake, Server finished (14):   
{ [4 bytes data]   
\* TLSv1.2 (OUT), TLS handshake, Client key exchange (16):   
} [262 bytes data]   
\* TLSv1.2 (OUT), TLS change cipher, Change cipher spec (1):   
} [1 bytes data]   
\* TLSv1.2 (IN), TLS handshake, Finished (20):   
} [16 bytes data]   
\* TLSv1.2 (IN), TLS handshake, Finished (20):   
{ [16 bytes data]   
\* SSL connection using TLSv1.2 / DHE-RSA-AES128-GCM-SHA256   
\* ALPN, server accepted to use http/1.1   
\* Server certificate:   
\* subject: CN=ubuntu   
\* start date: Sep 20 21:38:01 2018 GMT   
\* expire date: Sep 17 21:38:01 2028 GMT   
\* issuer: C=US; ST=California; L=Sunnyvale; O=Fortinet; OU=Certificate Authority; CN=Fortinet Untrusted CA; emailAddress=support@fortinet.com   
\* SSL certificate verify result: self signed certificate in certificate chain (19), continuing anyway.   
} [5 bytes data]   
> GET /test_10M.pdf HTTP/1.1   
> Host: 172.16.200.144   
> User-Agent: curl/7.64.1   
> Accept: */\*   
>   
{ [5 bytes data]   
< HTTP/1.1 200 OK   
< Date: Sat, 12 Jun 2021 00:31:08 GMT   
< Server: Apache/2.4.37 (Ubuntu)   
< Upgrade: h2,h2c   
< Connection: Upgrade   
< Last-Modified: Fri, 29 Jan 2021 20:10:25 GMT   
< ETag: "9a2572-5ba0f98404aa5"   
< Accept-Ranges: bytes   
< Content-Length: 10102130   
< Content-Type: application/pdf   
<   
{ [5 bytes data]   
100 9865k 100 9865k 0 0 16.7M 0 ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- ----- --*** 
```

* Closing connection 0 

# To confirm that a curl using the ChaCha cipher is accepted and accelerated:

1. On the client PC, curl a 10MB test sample with the ChaCha cipher: 

```txt
root@client:/tmp# curl -v -k --ciphers ECDHE-RSA-CHACHA20-POLY1305
https://172.16.200.144/test.doc -0
* Trying 172.16.200.144...
* TCP_NODELAY set
% Total % Received % Xferd Average Speed Time Time Current
Dload Upload Total Spent Left Speed
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
* ALPN, offering h2
* ALPN, offering http/1.1
* Cipher selection: ECDHE-RSA-CHACHA20-POLY1305
* successfully set certificate verify locations:
* CAfile: /etc/ssl/certs/ca-certificates.crt
CApath: none
} [5 bytes data]
* TLSv1.3 (OUT), TLS handshake, Client hello (1):
} [512 bytes data]
* TLSv1.3 (IN), TLS handshake, Server hello (2):
{ [100 bytes data]
* TLSv1.2 (IN), TLS handshake, Certificate (11):
{ [1920 bytes data]
* TLSv1.2 (IN), TLS handshake, Server key exchange (12):
{ [300 bytes data]
* TLSv1.2 (IN), TLS handshake, Server finished (14):
{ [4 bytes data]
* TLSv1.2 (OUT), TLS handshake, Client key exchange (16):
} [37 bytes data]
* TLSv1.2 (OUT), TLS change cipher, Change cipher spec (1):
} [1 bytes data]
* TLSv1.2 (OUT), TLS handshake, Finished (20):
} [16 bytes data]
* TLSv1.2 (IN), TLS handshake, Finished (20):
{ [16 bytes data]
* SSL connection using TLSv1.2 / ECDHE-RSA-CHACHA20-POLY1305
* ALPN, server accepted to use http/1.1
* Server certificate:
* subject: CN=ubuntu
* start date: Sep 20 21:38:01 2018 GMT
* expire date: Sep 17 21:38:01 2028 GMT
* issuer: C=US; ST=California; L=Sunnyvale; O=Fortinet; OU=Certificate Authority; CN=Fortinet
Untrusted CA; emailAddress=support@fortinet.com
* SSL certificate verify result: self signed certificate in certificate chain (19),
continuing anyway.
} [5 bytes data]
> GET /test.doc HTTP/1.1
> Host: 172.16.200.144 
```

>User-Agent:curl/7.64.1   
>Accept: $\ast /*$ >   
{ [5 bytes data]   
< HTTP/1.1 200 OK   
< Date:Sat,12 Jun 2021 00:32:11 GMT   
< Server:Apache/2.4.37 (Ubuntu)   
< Upgrade:h2,h2c   
< Connection:Upgrade   
< Last-Modified:Wed,05 May 2021 21:59:49 GMT   
< ETag:"4c00-5c19c504b63f4"   
< Accept-Ranges:bytes   
< Content-Length:19456   
< Content-Type:application/msword   
<   
{ [5 bytes data]   
100 19456 100 19456 0 0 137k 0 ----- -- -- -- -- -- 138k   
\*Connection #o to host 172.16.200.144 left intact   
\*Closing connection O 

# Example 2

In this example, an external proxy is added to the configuration in Example 1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/f1f0bb505771856bef7e604a06aab4786b653d26f2209afcafa1d4fb54091a18.jpg)


# To reconfigure FGT_A:

```txt
config firewallprofile-protocol-options edit"protocol" confighttp set ports8080800   
unsetoptions   
unsetpost-lang   
end   
next   
end 
```

# To reconfigure FGT_D:

1. Configure a new firewall policy for traffic passing from port27 to port29: 

```txt
config firewall policy  
edit 1  
set name"WANOPT-B"  
set srcintf"port27"  
set dstintf"port29"  
set action accept  
set srcaddr"all"  
set dstaddr"all"  
set schedule"always"  
set service"ALL"  
set utm-status enable  
set inspection-mode proxy  
set wanopt enable  
set wanopt-detection passive  
set nat enable  
next  
end 
```

2. Configure a proxy policy for traffic on destination interface port29: 

```txt
config firewall proxy-policy edit 100 set proxy wanopt set dstintf "port29" set srcaddr "all" set dstaddr "all" set service "ALL" set action accept set schedule "always" set profile-protocol-options "protocol" set ssl-ssh-profile "ssl" next end 
```

# To confirm that HTTPS traffic is still being accelerated:

1. On the client PC, curl the same 10MB test sample through the explicit proxy: 

```batch
root@client:/tmp# curl -x 100.100.100.174:8080 -v -k https://172.16.200.144/test_10M.pdf -O % Total % Received % Xferd Average Speed Time Time Current Dload Upload Total Spent Left Speed 100 9865k 100 9865k 0 0 663k 0 0:00:01 0:00:01 ------ 1526k 
```

It takes less than a second to finish the download. 

# Agentless NTLM authentication for web proxy

Agentless Windows NT LAN Manager (NTLM) authentication includes support for the following items: 

l Multiple servers 

l Individual users 

You can use multiple domain controller servers for the agentless NTLM. They can be used for load balancing and high service stability. 

You can also use user-based matching in groups for Kerberos and agentless NTLM. In these scenarios, FortiOS matches the user's group information from an LDAP server. 

# To support multiple domain controllers for agentless NTLM using the CLI:

1. Configure an LDAP server: 

```txt
config user ldap
edit "ldap-kerberos"
set server "172.18.62.177"
set cnid "cn"
set dn "dc=fortinetqa,dc=local"
set type regular
set username "CN=root,CN=Users,DC=fortinetqa,DC=local"
set password*****
next
end 
```

2. Configure multiple domain controllers: 

```txt
config user domain-controller  
edit "dc1"  
set ip-address 172.18.62.177  
config extra-server  
edit 1  
set ip-address 172.18.62.220  
next  
end  
set ldap-server "ldap-kerberos"  
next  
end 
```

3. Create an authentication scheme and rule: 

```txt
config authentication scheme edit "au-ntlm" set method ntlm set domain-controller "dc1" next end 
```

```txt
config authentication rule edit "ru-ntlm" set srcaddr "all" set ip-based disable set active-auth-method "au-ntlm" next end 
```

4. In the proxy policy, append the user group for authorization: 

```html
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf "port1" set srcaddr "all" set dstaddr "all" set service "web" set action accept set schedule "always" set groups "ldap-group" set utm-status enable set av-profile "av" set ssl-ssh-profile "deep-custom" next end 
```

This configuration uses a round-robin method. When the first user logs in, the FortiGate sends the authentication request to the first domain controller. Later when another user logs in, the FortiGate sends the authentication request to another domain controller. 

5. Verify the behavior after the user successfully logs in: 

```txt
diagnose wad user list   
ID:1825，IP：10.1.100.71,VDOM:vdom1 user name test1 duration 497 auth_type Session auth_method NTLM pol_id :1 g_id :5 user_based 0 e xpire :103 LAN: bytes_in=2167 bytes_out=7657 WAN: bytes_in=3718 bytes_out=270 
```

# To support individual users for agentless NTLM using the CLI:

1. Configure an LDAP server: 

```batch
config user ldapedit"ldap-kerberos"set server "172.18.62.177" 
```

```fortran
set cnid "cn"  
set dn "dc=fortinetqa,dc=local"  
set type regular  
set username "CN=root,CN=Users,DC=fortinetqa,DC=local"  
set password ***  
next  
end 
```

2. Configure the user group and allow user-based matching: 

```txt
config user group edit "ldap-group" set member "ldap" "ldap-kerberos" config match edit 1 set server-name "ldap-kerberos" set group-name "test1" next end next end 
```

3. Create an authentication scheme and rule: 

```txt
config authentication scheme edit "au-ntlm" set method ntlm set domain-controller "dc1" next end 
```

```txt
config authentication rule edit "ru-ntlm" set srcaddr "all" set ip-based disable set active-auth-method "au-ntlm" next end 
```

4. In the proxy policy, append the user group for authorization: 

```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf "port1" set srcaddr "all" set dstaddr "all" set service "web" set action accept set schedule "always" set groups "ldap-group" set utm-status enable 
```

```txt
set av-profile "av" set ssl-ssh-profile "deep-custom" next end 
```

This implementation lets you configure a single user instead of a whole group. The FortiGate will now allow the user named test1. 


To verify the configuration using the CLI:


```python
diagnose wad user list ID:1827，IP：10.1.15.25，VDOM：vdom1 user name test1 duration 161 auth_type Session auth_method NTLM pol_id 1 g_id 5 user_based 0 expire 439 LAN: bytes_in=1309 bytes_out=4410 WAN: bytes_in=2145 bytes_out=544 
```

# Multiple LDAP servers in Kerberos keytabs and agentless NTLM domain controllers

Multiple LDAP servers can be configured in Kerberos keytabs and agentless NTLM domain controllers for multi-forest deployments. 

To use multiple LDAP servers in Kerberos keytabs and agentless NTLM domain controllers: 


1. Add multiple LDAP servers:


```txt
config user ldap  
edit "ldap-kerberos"  
set server "172.16.200.98"  
set cnid "cn"  
set dn "dc=fortinetqa,dc=local"  
set type regular  
set username "CN=root,CN=Users,DC=fortinetqa,DC=local"  
set password xxxx xxxx xxxx  
next  
edit "ldap-two"  
set server "172.16.106.128"  
set cnid "cn"  
set dn "OU=Testing,DC=ad864r2,DC=com" 
```

```txt
set type regular   
set username "cn=Testadmin,cn=users,dc=AD864R2,dc=com"   
set password xxxx xxxx xxxx   
next   
end 
```

2. Configure a Kerberos keytab entry that uses both LDAP servers: 

```txt
config user krb-keytab edit "http_service" set pac-data disable set principal "HTTP/FGT.FORTINETQA.LOCal@FORTINETQA.LOCAL" set ldap-server "ldap-kerberos" "ldap-two" set keytab xxxx xxxx xxxx next end 
```

3. Configure a domain controller that uses both LDAP servers: 

```txt
config user domain-controller  
edit "dc1"  
set ip-address 172.16.200.98  
set ldap-server "ldap-two" "ldap-kerberos"  
next  
end 
```

# Learn client IP addresses

Learning the actual client IP addresses is imperative for authorization. This function identifies the real client IP address when there is a NATing device between the FortiGate and the client. 

```txt
config web-proxy global set learn-client-ip {enable | disable} set learn-client-ip-from-header {true-client-ip | x-real-ip | x-forwarded-for} set learn-client-ip-srcaddr <address> ... <address> end 
```

```css
learn-client-ip {enable | Enable/disable learning the client's IP address from headers. disable} 
```

```typescript
learn-client-ip-from-header Learn client IP addresses from the specified headers. {true-client-ip | x- real-ip | x-forwarded- for} 
```

```txt
learn-client-ip-srcaddr The source address names. <address> ... <address> 
```

# Example

In this example, the real client IP address is used to match a policy for FSSO authentication. 


To enable learning the client IP address:


```txt
config web-proxy global set proxy-fqdn "default.fqdn" set webproxy-profile "default" set learn-client-ip enable set learn-client-ip-from-header x-forwardsed-for set learn-client-ip-srcaddr "all" end 
```


To configure the proxy policy:


```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf"mgmt1" set srcaddr "all" set dstaddr "all" set service"W" set action accept set schedule"always" set groups"fss01" set utm-status enable set av-profile "default" set dlp-profile "default" set profile-protocol-options "default" set ssl-ssh-profile "deep-inspection" next end 
```


To configure the authentication scheme and rule:


```txt
config authentication scheme edit "scheme1" set method fsso next end 
```

```txt
config authentication rule edit "rule1" set srcaddr "all" set sso-auth-method "scheme1" next end 
```

# Explicit proxy authentication over HTTPS

When a HTTP request requires authentication in an explicit proxy, the authentication can be redirected to a secure HTTPS captive portal. Once authentication is complete, the client can be redirected back to the original destination over HTTP. 

# Example

A user visits a website via HTTP through the explicit web proxy on a FortiGate. The user is required to authenticate by either basic or form IP-based authentication for the explicit web proxy service. The user credentials need to be transmitted over the networks in a secured method over HTTPS rather than in plain text. The user credentials are protected by redirecting the client to a captive portal of the FortiGate over HTTPS for authentication where the user credentials are encrypted and transmitted over HTTPS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/28a4c14cc32a186bc587552f8dd6483b463d7bf8d469869b45c20ab4b3cd1af5.jpg)


In this example, explicit proxy authentication over HTTPS is configured with form IP-based authentication. Once configured, you can enable authorization for an explicit web proxy by configuring users or groups in the firewall proxy policy. 

# To configure explicit proxy authentication over HTTPS:

1. Configure the authentication settings: 

```txt
config authentication setting set captive-portal-type fqdn set captive-portal "fgt-cp" set auth-https enable end 
```

2. Configure the authentication scheme: 

```txt
config authentication scheme  
edit "form"  
set method form  
set user-database "local-user-db"  
next  
end 
```

3. Configure the authentication rule: 

```txt
config authentication rule  
edit "form"  
set srcaddr "all"  
set active-auth-method "form"  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/ab6389ea0b6698ba50f6e74a461391b0959a6e5b5c3240819d715468dc49e6b0.jpg)


If a session-based basic authentication method is used, enable web-auth-cookie. 

4. Configure the firewall address: 

```txt
config firewalladdress edit"fgt-cp" set type fqdn set fqdn "fgt.fortinetqa.local" next   
end 
```

5. Configure the interface: 

```txt
config system interface edit "port10" set ip 10.1.100.1 255.255.255.0 set explicit-web-proxy enable set proxy-captive-portal enable next end 
```

6. Configure a firewall proxy policy with users or groups (see Explicit web proxy on page 364). 

# Verification

When a client visits a HTTP website, the client will be redirected to the captive portal for authentication by HTTPS. For example, the client could be redirected to a URL by a HTTP 303 message similar to the following: 

HTTP/1.1 303 See Other 

Connection: close 

Content-Type: text/html 

Cache-Control: no-cache 

Location: 

https://fgt.fortinetqa.local:7831/XX/YY/ZZ/cpauth?scheme $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ http&4Tmthd=0&host=172.16.200.46&port=80&rul $e { = } 7 5 \& u r i { = } L w { = } { = } 8$ 

Content-Length: 0 

The captive portal URL used for authentication is https://fgt.fortinetqa.local:7831/.... Once the authentication is complete with all user credentials protected by HTTPS, the client is redirected to the original HTTP website they intended to visit. 

# mTLS client certificate authentication

FortiGate supports client certificate authentication used in mutual Transport Layer Security (mTLS) communication between a client and server. Clients are issued certificates by the CA, and an access proxy configured on the FortiGate uses the new certificate method in the authentication scheme to identify and approve the certificate provided by the client when they try to connect to the access proxy. The FortiGate can also add the HTTP header X-Forwarded-Client-Cert to forward the certificate information to the server. 

# Examples

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/39159a24e507f14a2821d538afc30aa58c71d900fdba43ff09836c48c1ca7214.jpg)


In these examples, the access proxy VIP IP address is 10.1.100.200. 

# Example 1

In this example, clients are issued unique client certificates from your CA. The FortiGate authenticates the clients by their user certificate before allowing them to connect to the access proxy. The access server acts as a reverse proxy for the web server that is behind the FortiGate. 

This example assumes that you have already obtained the public CA certificate from your CA, the root CA of the client certificate has been imported (CA_Cert_1), and the client certificate has been distributed to the endpoints. 

# To configure the FortiGate:

1. Configure user authentication. Both an authentication scheme and rule must be configured, as the authentication is applied on the access proxy: 

```txt
config authentication scheme edit "mtls" set method cert set user-cert enable next end 
```

```txt
config authentication rule edit "mtls" set srcintf "port2" set srcaddr "all" set dstaddr "all" set active-auth-method "mtls" next end 
```

2. Select the CA or CAs used to verify the client certificate: 

```ruby
config authentication setting
set user-cert-ca "CA_Cert_1"
end 
```

3. Configure the users. Users can be matched based on either the common-name on the certificate or the trusted issuer. 

l Verify the user based on the common name on the certificate: 

```txt
config user certificate edit "single-certificate" set type single-certificate set common-name "client.fortinet.com" next end 
```

l Verify the user based on the CA issuer: 

```txt
config user certificate edit "trusted-issuer" set type trusted-issuer set issuer "CA_Cert_1" next end 
```

4. Configure the access proxy VIP. The SSL certificate is the server certificate that is presented to the user as they connect. To request the client certificate for authentication, client-cert is enabled: 

```txt
config firewallvip edit"mTLS" set type access-proxy setextip10.1.100.200 setextinf"port2" set server-type https set empty-cert-action accept set client-cert enable setexport443 setssl-certificate"Fortinet_SSL" next   
end 
```

5. Configure the access proxy policy, including the real server to be mapped: 

```txt
config firewallaccess-proxy edit"mTLS-access-proxy" setvip"mTLS" config api-gateway edit1 config realservers edit 1 set ip 172.16.200.44 next end 
```

```txt
next end next end 
```

6. Configure the proxy policy to apply authentication and the security profile, selecting the appropriate user object depending on the user type: 

```txt
config firewall proxy-policy edit 3 set proxy access-proxy set access-proxy "mTLS-access-proxy" set srcintf "port2" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set users {"single-certificate" | "trusted-issuer"} set utm-status enable set ssl-ssh-profile "deep-inspection-clone" set av-profile "av" next end 
```

# To verify the results:

1. In a web browser, access the VIP address. This example uses Chrome. 

2. When prompted, select the client certificate, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/7a025b3441e481c668c117b4c677b7aaccb9f96a08290e773ce144c633b1e6df.jpg)


3. Click Certificate information to view details about the certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/3542d1293d13f797e2607afe53b090db03d6d5e5b4b8a308d8f2cce3da0ba082.jpg)


4. On the FortiGate, check the traffic logs. 

l If client certificate authentication passes: 

```txt
1: date=2021-06-03 time=15:48:36 eventtime=162276051686635697 tz=-0700"  
logid="000000010" type="traffic" subtype="forward" level="notice" vd="vdom1"  
srcip=10.1.100.11 srcport=45532 srcintf="port2" srcintfrole="undefined"  
dstcountry="Reserved" srccountry="Reserved" dstip=172.16.200.44 dstport=443  
dstintf="vdom1" dstintfrole="undefined" sessionid=154900 service="HTTPS"  
wanoptapertype="web-proxy" proto=6 action="accept" policyid=3 policytype="proxy-policy"  
poluuid="af5e2df2-c321-51eb-7d5d-42fa58868dcb" duration=0 user="single-certificates"  
wanin=2550 rcvdbyte=2550 wanout=627 lanin=4113 sentbyte=4113 lanout=2310  
appcat="unscanned" 
```

l If the CA issuer is used to verify the client: 

```html
1: date=2021-06-03 time=15:43:02 eventtime=1622760182384776037 tz=-0700"  
logid="0000000010" type="traffic" subtype="forward" level="notice" vd="vdom1"  
srcip=10.1.100.11 srcport=45514 srcintf="port2" srcintfrole="undefined"  
dstcountry="Reserved" srccountry="Reserved" dstip=10.1.100.200 dstport=443 dstintf="vdom1"  
dstintfrole="undefined" sessionid=153884 service="HTTPS" wanoptapertype="web-proxy" proto=6  
action="accept" policyid=3 policytype="proxy-policy" poluuid="af5e2df2-c321-51eb-7d5d-42fa58868dbc" duration=0 user="trusted-issuer" wanin=0 rcvbyte=0 wanout=0 lanin=4089  
sentbyte=4089 lanout=7517 appcat="unscanned" utmaction="block" countweb=1 crscore=30  
c traction=8 utmref=65535-0 
```

l If the client certificate authentication fails, and the traffic is blocked: 

```txt
1: date=2021-06-03 time=15:45:53 eventtime=1622760353789703671 tz=-0700"  
logid="0000000013" type="traffic" subtype="forward" level="notice" vd="vdom1"  
srcip=10.1.100.11 srcport=45518 srcintf="port2" srcintfrole="undefined"  
dstip=172.16.200.44 dstport=443 dstintf="vdom1" dstintfrole="undefined"  
srccountry="Reserved" dstcountry="Reserved" sessionid=154431 proto=6 action="deny"  
policyid=0 policytype="proxy-policy" user="single-certificate" service="HTTPS"  
trandisp="noop" url="https://10.1.100.200/" agent="curl/7.68.0" duration=0 sentbyte=0  
rcvdpkt=0 sentpkt=0 rcvdpkt=0 appeCat="unscanned" crscore=30 caction=131072  
crlevel="high" msg="Traffic denied because of explicit proxy policy" 
```

# Example 2

In this example, the same configuration as in Example 1 is used, with a web proxy profile added to enable adding the client certificate to the HTTP header X-Forwarded-Client-Cert. The header is then forwarded to the server. 

# To configure the FortiGate:

1. Repeat steps 1 to 6 of Example 1, using the common name on the certificate to verify the user. 

2. Configure a web proxy profile that adds the HTTP x-forwarded-client-cert header in forwarded requests: 

```txt
config web-proxy profile edit "mtls" set header-x-forwarded-client-cert add next end 
```

3. Configure the proxy policy to apply authentication, the security profile, and web proxy profile: 

```txt
config firewall proxy-policy edit 3 set uuid af5e2df2-c321-51eb-7d5d-42fa58868dcb set proxy access-proxy set access-proxy "mTLS-access-proxy" set srcintf "port2" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set logtraffic all set users "single-certificate" set webproxy-profile "mtls" set utm-status enable set ssl-ssh-profile "deep-inspection-clone" set av-profile "av" next end 
```

# To verify the results:

The WAD debug shows that the FortiGate adds the client certificate information to the HTTP header. The added header cannot be checked using the sniffer, because the FortiGate encrypts the HTTP header to forward it to the server. 

1. Enable WAD debug on all categories: 

```txt
# diagnose wad debug enable category all 
```

2. Set the WAD debug level to verbose: 

```txt
diagnose wad debug enable level verbose 
```

# 3. Enable debug output:

```txt
diagnose debug enable 
```

# 4. Check the debug output.

l When the FortiGate receives the client HTTP request: 

```txt
[0x7fc8d4bc4910] Received request from client: 10.1.100.11:45544  
GET / HTTP/1.1  
Host: 10.1.100.200  
User-Agent: curl/7.68.0  
Accept: */* 
```

l When the FortiGate adds the client certificate in to the HTTP header and forwards the client HTTP request: 

```txt
[0x7fc8d4bc4910] Forward request to server:  
GET / HTTP/1.1  
Host: 172.16.200.44  
User-Agent: curl/7.68.0  
Accept: */*  
X-Forwarded-Client-Cert: ----BEGIN CERTIFICATE--------  
MIIFxzCCA0egAwI...aCFHDH1R+wb39s=  
------END CERTIFICATE--------  
------BEGIN CERTIFICATE--------  
MIIFpTCCA42gAwI...OtDtetkNoFLbvb  
------END CERTIFICATE-------- 
```

# CORS protocol in explicit web proxy when using sessionbased, cookie-enabled, and captive portal-enabled SAML authentication

The FortiGate explicit web proxy supports the Cross-Origin Resource Sharing (CORS) protocol, which allows the FortiGate to process a CORS preflight request and an actual CORS request properly, in addition to a simple CORS request when using session-based, cookie-enabled, and captive portal-enabled SAML authentication. This allows a FortiGate explicit web proxy user with this specific configuration to properly view a web page requiring CORS with domains embedded in it other than its own domain. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/ff4acca549989eca035376d121d3dddd19dbe8c7524b1815e2e7e1298aa5bcfc.jpg)


# To configure the FortiGate:

1. Configure the authentication rule: 

```txt
config authentication rule  
edit "saml"  
set srcaddr "all"  
set ip-based disable  
set active-auth-method "saml"  
set web-auth-cookie enable  
next  
end 
```

2. Configure the captive portal: 

```txt
config authentication setting set captive-portal "fgt9.myqalab.local" end 
```

3. Configure the proxy policy 

```html
config firewall proxy-policy edit 3 set proxy explicit-web set dstintf "port9" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set logtraffic all set groups "ldap-group-saml" set utm-status enable set profile-protocol-options "protocol" set ssl-ssh-profile "deep-custom" set av-profile "av" set application-list "ffff" next end 
```

# CORS request scenarios

# Preflight CORS request

The client sends the initial CORS preflight request (OPTIONS with the origin header) to the web server through FortiGate's web proxy and receives a CORS 200 OK response (with headers, such as Access-Control-Allow-Origin). The FortiGate will not redirect the client to the captive capital for authentication: 

```txt
> OPTIONS /bidRequest HTTP/1.1  
> Host: c2shb.pubgw.yahoo.com  
> User-Agent: curl/7.61.1 
```

> Accept: \*/\*   
> Access-Control-Request-Method: GET   
> Access-Control-Request-Headers: content-type,x-openrtb-version   
> Origin: https://www.cnn.com   
...   
< HTTP/1.1 200 OK   
< Date:Thu,19 May 2022 01:49:17 GMT   
< Content-Length:0   
< Server:ATS/9.1.0.46   
< Access-Control-Allow-Origin: https://www.cnn.com   
< Access-Control-Allow-Methods:GET,POST,OPTIONS   
< Access-Control-Allow-Headers:X-Requested-With,Content-Type,X-Openrtb-Version   
< Access-Control-Allow-Credits: true   
< Access-Control-Max-Age:600   
< Age:0   
< Connection:keep-alive   
< Set-Cookie:A3=d=AQABBB2ihWICEIUyD_Du5ol8tMdKKWxspR8FEgEBAQHzhmKPYgAAAAAAA_   
eMAAA&S=AQAAALU0dAheQx6euvcPs8ErK4I;Expires $=$ Fri，19 May 2023 07:49:17GMT;Max-Age $= 31557600$ Domain=.yahoo.com；Path=/;SameSite $\equiv$ None;Secure;HttpOnly 

# Real CORS request

Once the initial preflight request for the client is successful, the client sends the real CORS request (GET request with origin header) to the FortiGate, The FortiGate then replies with a 30x response to redirect the client to the captive portal. The $\mathfrak { 3 0 x }$ response includes CORS headers such as Access-Control-Allow-Origin: 

```html
> GET /bidRequest HTTP/1.1  
> Host: c2shb.pubgw.yahoo.com  
> User-Agent: curl/7.61.1  
> Accept: */*  
> Origin: https://www.cnn.com  
...  
< HTTP/1.1 303 See Other  
< Access-Control-Max-Age: 1  
< Access-Control-Allow-Origin: https://www.cnn.com  
< Access-Control-Allow-Credits: true  
< Set-Cookie: FTNT-EP-FG900D3915800054=pqWlpdswdcCnpaWli6WlpcjEwszGmJbGksbBwMCVwcPBlpKRnMGTl52QxJeUwYPW18aYlJWL1IuUlZWL1JalpQ==; Path=/; Domain=.pubgw.yahoo.com; HttpOnly; SameSite=None; Secure  
< Connection: close  
< Content-Type: text/html  
< Cache-Control: no-cache  
< Location:  
https://fgt9.myqalab.local:7831/test/saml/login/?cptyte=ckauth&scheme=https://4Tmthd=0&host=c2shb.puBgw.yahoo.com&port=443&rule=98&uri=L2JpZFJlcXVlc3Q=&cdata=pqWlpdswdcCnpaWli6WlpcjEwszGmJbGksbBwMCVwcPBlpKRnMGTl52QxJeUwYPW18aYlJWL1IuUlZWL1JalpQ==  
< Content-Length: 0 
```

# Redirection to captive portal

Once the client's real CORS request is redirected to the captive portal, the client senda another preflight to the captive portal. The captive portal then replies with a $\boldsymbol { 2 0 \times }$ response, which includes CORS headers such as Access-Control-Allow-Origin: 

```yaml
> OPTIONS
/test/saml/login/?ctype=ckauth&scheme=https://4Tmthd=1&host=gql.reddit.com&port=443&rule=98&uri=Lw=
=&cdata=pqWlpQM5dcCnpaWliqWlpcjEwszGmJbGksbAk5WT18aTwJDGnJ2T152QxpHDkYPW18aYlJWLlIuUlZWL1JGwPQ=
HTTP/1.1
> Host: fgt9.myqalab.local:7831
> Connection: keep-alive
> Accept: */
> Access-Control-Request-Method: GET
> Access-Control-Request-Headers: authorization,content-type,x-redfit-compression,x-redfit-loid,x-
redisit-session
> Origin: null
> User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)
Chrome/100.0.4896.75 Safari/537.36 Edg/100.0.1185.36
> Sec-Fetch-Mode:cors
> Sec-Fetch-Site: cross-site
> Sec-Fetch-Dest: empty
> Referer: https://www.reddit.com/
> Accept-Encoding: gzip, deflate, br
> Accept-Language: en-US,en;q=0.9
...
< HTTP/1.1 204 No Content
< Access-Control-Max-Age: 86400
< Access-Control-Allow-Methods: GET
< Access-Control-Allow-Headers: authorization,content-type,x-redfit-compression,x-redfit-loid,x-
redisit-session
< Access-Control-Allow-Origin: null
< Access-Control-Allow-Credits: true 
```

# Simple CORS request

If a simple CORS request (no preflight request sent before it) is used, when the FortiGate receives the simple request, it replies with a $\mathfrak { 3 0 x }$ response that includes CORS headers, such as Access-Control-Allow-Origin: 

```eml
> Host: www.yahoo.com  
> User-Agent: curl/7.61.1  
> Accept: */*  
> Origin: https://www.cnn.com  
...  
< HTTP/1.1 303 See Other  
< Access-Control-Max-Age: 1  
< Access-Control-Allow-Origin: https://www.cnn.com  
< Access-Control-Allow-Credits: true  
< Set-Cookie: FTNT-EP-FG900D3915800000=pqwlpaw7dcCnpaWli6WlpcjEwszGmJbGksbAkpOcxMDD1pbG1MST152QwcGcl4PW18aY1JWL1IuU1ZWL1JalpQ==; Path=/; Domain=.@yahoo.com; HttpOnly; SameSite=None; Secure 
```

```html
< Connection: close  
< Content-Type: text/html  
< Cache-Control: no-cache  
< Location:  
https://fgt9.myqalab.local:7831/test/saml/login/?cptrype=ckauth&scheme=https://4Tmthd=0&host=www.yahoo.com&port=443&rule=98&uri=Lw==&cdata=pqwlpaw7dcCnpaWli6WlpcjEwszGmJbGksbAkpOcxMDDlpbG1MST152QwcGc14PW18aYlJWL1IuU1ZWL1JalpQ==  
< Content-Length: 0 
```

# Display CORS content in an explicit proxy environment

Webpages can display Cross-Origin Resource Sharing (CORS) content in an explicit proxy environment when using session-based, cookie-enabled, and captive portal assisted authentication. This ensures that webpages are displayed correctly and improves the user experience. 

```txt
config authentication rule edit <name> set web-auth cookie enable setcors-stateful {enable | disable} setcors-depth <integer> next end 
```

```txt
cors-stateful {enable | Enable/disable allowing CORS access (default = disable). This setting is only available when web-auth-cookie is enabled. 
```

```txt
cors-depth <integer> Set the depth to allow CORS access (1 - 8, default = 3). For example, when visiting domain A, the returned web page may refer the browser to a cross-origin domain B (depth of 1). When the browser visits domain B, the returned web content may further refer the browser to another cross-origin domain C (depth of 2). 
```

# Example

CORS access is enabled in this example. When a user access the Microsoft Sign in page using an explicit proxy, the page appears and the user can log in. This example assumes the web proxy and user group have already been configured, and that the proxy captive portal setting has been enabled on the appropriate interface. 

# To view CORS content in an explicit proxy environment:

1. Configure the authentication scheme: 

```txt
config authentication scheme edit "form" set method form set user-database "local-user-db" 
```

```txt
next end 
```

2. Configure the authentication rule: 

```txt
config authentication rule  
edit "form"  
set srcaddr "all"  
set ip-based disable  
set active-auth-method "form"  
set web-auth-cookie enable  
set cors-stateful enable  
set cors-depth 3  
next  
end 
```

3. Configure the captive portal: 

```txt
config authentication setting set captive-portal "fgt9.myqalab.local" end 
```

4. Configure the proxy policy: 

```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf"port9" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set logtraffic all set groups "localgroup" set utm-status enable set ssl-ssh-profile "deep-custom" set av-profile "av" next end 
```

5. Get a user to access login.microsoftonline.com trough the explicit web proxy. The Sign in page appears, and the user can log in. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/a43b48cf9995276f34888258a8f806dea9f772db41de050cca09420c4cd1adc5.jpg)


If CORS access (cors-stateful) was disabled, the browser would load a blank page. 

# HTTP connection coalescing and concurrent multiplexing for explicit proxy

HTTP connection coalescing and concurrent multiplexing allows multiple HTTP requests to share the same TCP three-way handshake when the destination IP is the same. 

# To configure the explicit web proxy:

```txt
config web-proxy explicit set http-connection-mode {static | multiplex | serverpool} end 
```

```css
http-connection-mode{static |multiplex| serverpool} 
```

Set the HTTP connection mode: 

l static: only one server connection exists during the proxy session (default). 

l multiplex: hold established connections until the proxy session ends. 

l serverpool: share established connections with other proxy sessions. 

# Example

In this example, multiple clients submit requests in HTTP. The requests hit the VIP address, and then FortiGate opens a session between itself (172.16.200.6) and the server (172.16.200.99). The coalescing occurs in this session as the multiple streams share the same session to connect to the same destination server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/1612a08b02a18aba379f180825583437a7fdae57f9c744ceaffcc024d8bc97c6.jpg)


To configure connection coalescing and concurrent multiplexing with an explicit proxy: 

1. Configure the explicit web proxy: 

```txt
config web-proxy explicit set status enable set http-incoming-port 8080 set http-connection-mode serverpool end 
```

2. Enable explicit web proxy on port2: 

```txt
config system interface edit "port2" set ip 10.1.100.6 255.255.255.0 set explicit-web-proxy enable next end 
```

3. Configure the proxy policy: 

```txt
config firewall1 proxy-policy edit 1 set proxy explicit-web set dstintf"port3" set srcaddr "all" set dstaddr "all" set service "web" set action accept set schedule "always" set srcaddr6 "all" set dstaddr6 "all" set utm-status enable set profile-protocol-options "defaultClone" 
```

```txt
set ssl-ssh-profile "deep-inspection-clone" next end 
```

4. Get the clients to access the server through the explicit web proxy (10.1.100.6:8080). The FortiGate shares the first connection TCP three-way handshake with later connections that connect to same destination address. 

5. Verify the sniffer packet capture on the FortiGate server side. There is one TCP three-way handshake, but there are two HTTP connections. 

```txt
No. Time Source Destination Protocol Length Info 10000000 172.16.200.6 172.16.200.99 TCP 86874 + 80 [SYN] Seq=0 Win=65535 Len=0 MSS=1468 SACK_PERM=1 TVal=288652 TSecr=0 WS=4096 2 0000009 172.16.200.99 172.16.200.6 TCP 76 80 + 8874 [SYN, ACK] Seq=0 Ack=1 Win=65160 Len=0 MSS=1460 SACK_PERM=1 TVal=3489676249 TSecr=288652 WS=128 3 000114 172.16.200.6 172.16.200.99 TCP 68 8874 + 80 [ACK] Seq=1 Ack=1 Win=176128 Len=0 TVal=288652 TSecr=3489676249 4 000137 172.16.200.6 172.16.200.99 HTTP 169 GET / HTTP/1.1 5 000208 172.16.200.99 172.16.200.6 TCP 68 80 + 8874 [ACK] Seq=1 Ack=102 Win=65152 Len=0 TVal=3489676249 TSecr=288652 6 000583 172.16.200.99 172.16.200.6 HTTP 423 HTTP/1.1 200 OK (text/html) 7 000587 172.16.200.6 172.16.200.99 TCP 68 8874 + 80 [ACK] Seq=102 Ack=356 Win=176128 Len=0 TVal=288652 TSecr=3489676249 8 2.148158 172.16.200.6 172.16.200.99 HTTP 169 GET / HTTP/1.1 9 2.148419 172.16.200.99 172.16.200.6 HTTP 399 HTTP/1.1 200 OK (text/html) 10 2.148430 172.16.200.6 172.16.200.99 TCP 68 8874 + 80 [ACK] Seq=203 Ack=687 Win=176128 Len=0 TVal=288867 TSecr=3489678397 
```

6. Change the HTTP connection mode to static: 

```txt
config web-proxy explicit set status enable set http-incoming-port 8080 set http-connection-mode static end 
```

7. Verify the sniffer packet capture. This time, the FortiGate establishes a TCP connection for each client. 

1 0.000000 172.16.200.6 172.16.200.99 TCP 76 9082 $\rightarrow$ 80 [SYN] Seq-0 Win=65535 Len=0 MS5=1460 SACK_PERM=1 TVal=312006 TSecr=0 WS=4096   
2 0.000116 172.16.200.99 172.16.200.6 TCP 76 80 $\rightarrow$ 9082 [SYN, ACK] Seq-0 Ack=1 Win=65160 Len=0 MS5=1460 SACK_PERM=1 TVal=348991877 TSecr=312006 WS=128   
3 0.000130 172.16.200.6 172.16.200.99 TCP 68 9082 $\rightarrow$ 80 [ACK] Seq-1 Ack=1 Win=176128 Len=0 TVal=312906 TSecr=3489918787   
4 0.000153 172.16.200.6 172.16.200.99 HTTP 169 GET / HTTP/1.1   
5 0.000260 172.16.200.99 172.16.200.6 TCP 68 80 80 882 [ACK] Seq-1 Ack=102 Win=65152 Len=0 TVal=3489918787 TSecr=312906   
6 0.000715 172.16.200.99 172.16.200.6 TCP 433 HTTP/1.1 28 OK (text/html)   
7 0.000720 172.16.200.6 172.16.200.99 TCP 68 9082 $\rightarrow$ 80 [ACK] Seq-102 Ack=356 Win=176128 Len=0 TVal=312907 TSecr=3489918788   
8 0.003241 172.16.200.6 172.16.200.99 TCP 68 9082 $\rightarrow$ 80 [FIN, ACK] Seq-102 Ack=356 Win=176128 Len=0 TVal=312907 TSecr=3489918788   
9 0.003337 172.16.200.99 172.16.200.6 TCP 68 80 $\rightarrow$ 9082 [FIN, ACK] Seq-356 Ack=103 Win=65152 Len=0 TVal=348991879 TSecr=312907   
10 0.003431 172.16.200.6 172.16.200.99 TCP 68 9082 $\rightarrow$ 80 [ACK] Seq-1O3 Ack=357 Win=176128 Len=O TVal=3129O7 TSecr=348991879   
11 2.166296 172.16.200.6 172.16.200.99 TCP 76 9085 $\rightarrow$ 8O [SYN] Seq- $\mathrm{W =}$ 65535 Len=O MS5=146O SACK_PERM=1 TVal=313123 TSecr=WS=4O96   
12 2.166399 172.16.200.99 TCP 76 8O $\rightarrow$ 9OBS [SYN, ACK] Seq- $\mathrm{A} =$ Win=6516O Len=O MS5=146O SACK_PERM= IVal=348992O5TSecr=33I3I23 WS=I2B   
13 2.166414 172.16.2o.o.CP 76 9OBS $\rightarrow$ 8O [ACK] Seq- $\mathrm{A} =$ Win $=$ 176Ib Len $=$ O TVal $=$ 33I3Ia TSecr $=$ 348992O953   
14 2.166435 172.16.2o.o.CP 76 9OBS $\rightarrow$ 8O [ACK] Seq- $\mathrm{A} =$ Win $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ O TVal $=$ 

# Secure explicit proxy

Secure explicit web proxy with HTTPS connections is supported between web clients and the FortiGate. 

```txt
config web-proxy explicit set secure-web-proxy {disable | enable | secure} set secure-web-proxy-cert <certificate1> <certificate2> ... set ssl-dh-bits {768 | 1024 | 1536 | 2048} end 
```

```txt
secure-web-proxy {disable | enable | secure} Enable/disable/require the secure web proxy for HTTP and HTTPS session. disable: disable secure web proxy (default) enable: enable secure web proxy access, allowing both HTTPS and HTTP connections to the explicit proxy secure: require secure web proxy access, allowing only HTTPS 
```

<table><tr><td></td><td>connections to the explicit proxy</td></tr><tr><td>secure-web-proxy-cert
&lt;certificate1&gt;
&lt;certificate2&gt; ...</td><td>Enter the names of the server certificates in the local certificate store of the FortiGate used to establish a TLS connection between the user&#x27;s browser and the FortiGate.
Multiple server certificates can be configured, and different certificate types can be used. The SNI tries to match the right server certificate for the connection. If the SNI cannot not match with the certificates&#x27; CN or SAN, the first server certificate will be offered.</td></tr><tr><td>ssl-dh-bits {768 | 1024 | 1536 | 2048}</td><td>Set the bit size of Diffie-Hellman (DH) prime used in the DHE-RSA negotiation.
· 768: use 768-bit Diffie-Hellman prime
· 1024: use 1024-bit Diffie-Hellman prime
· 1536: use 1536-bit Diffie-Hellman prime
· 2048: use 2048-bit Diffie-Hellman prime (default)</td></tr></table>

# Example

In this example, a Windows PC user configures an HTTPS URL (https://cp.myqalab.local) as the proxy address for the explicit web proxy. When the user opens a browser (such as Edge or Chrome), the browser will use the HTTPS URL to connect to the explicit web proxy and send any HTTP requests to the proxy over HTTPS. The certificate (server_cert) contains the explicit web proxy's name (cp.myqalab.local) as its CN, so the browser will accept this certificate for the TLS connection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/29117dbe831f563f073281c7dc0b050a47fadf4cc9274361467cd2811b4c2d5e.jpg)


# To configure the Windows proxy settings:

1. On the Windows PC, go to Settings $>$ Network & Internet $>$ Proxy. 

2. In the Manual proxy setup section configure the following: 

a. Enable Use a proxy server. 

b. Set the Address to https://cp.myqalab.local. 

c. Set the Port to 8080. 

d. If needed, enter any addresses to exempt in the text box (use a semicolon to separate entries). 

e. Enable Don't use the proxy server for local (intranet) addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/a4b3db53b953f71d179451aa8cef7f9d3243e0fbc291bf73207c55ab80071041.jpg)


3. Click Save. 


To configure the secure explicit web proxy:


```txt
config web-proxy explicit   
set status enable   
set secure-web-proxy enable   
set ftp-over-http enable   
set socks enable   
set http-incoming-port 8080   
set secure-web-proxy-cert "server_cert"   
set socks-incoming-port 1080   
set ipv6-status enable   
set unknown-http-version best-effort   
set pac-file-server-status enable   
set pac-file-data "function FindProxyForURL(url, host) { // testtest return "\\PROXY 10.1.100.1:8080";   
}   
" set pac-file-through-https enable   
end 
```

# To verify the TLS connection:

1. Perform a packet capture of HTTPS traffic between the web client and the web server. Wireshark is used in this example. 

2. Locate the exchange between the web client (10.1.100.13) and the explicit web proxy (10.1.100.1:8080): 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/3ed108132a249cb503442a871f432b70344c8c24222b61dde759905e5c45f78e.jpg)


After the client initiates the TLS connection to the explicit web proxy with a client hello packet, the web proxy is able to respond appropriately with a server hello packet to establish a TLS connection first before any HTTP messages are exchanged, and all HTTP messages will be protected by the TLS connection. 

# Secure explicit proxy with client certificates

The explicit web proxy policy can use client certificates for validation. In this example, a CA signs a client certificate. The client certificate is installed on an endpoint, and the root CA is imported to FortiGate. A web proxy policy is configured to require the client certificate. 

When the user accesses a web site, the explicit web proxy policy uses the client certificate from the endpoint device to authenticate the user and grant access to the web site. 

# To configure client certificates with explicit proxies:

1. Prepare the certificate: 

a. Use a CA to sign the client certificate. 

b. Import the root CA certificate that signed the client certificate to FortiGate. In this scenario, the certificate is root_ca. 

c. Install the client certificate on an endpoint. 

2. Configure the explicit web-proxy policy to request the client certificate from the endpoint. 

```txt
config web-proxy explicit set secure-web-proxy enable set secure-web-proxy-cert "proxy" set client-cert enable set empty-cert-action block end 
```

3. Configure verification of the client certificate with the root CA. 

```txt
config authentication setting set user-cert-ca "root_ca" end 
```

When the user accesses a web site: 

1. FortiGate requests client certificate authentication, and the web browser displays the available certificates. The user selects a client certificate (client2.fortinet.com) issued by the reqa.ftnt.com CA, and clicks OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/ff99629e8265b21616d856c81f9a31a5a38b7889328056b6b4bdffadcb660029.jpg)


2. Once the client certificate is successfully verified against the root CA certificate imported on the FortiGate, access to the web site is granted. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/22553114f30134cb17dbf8e435a34086f4ce03e2de8f9ee465fd0762880e7428.jpg)


When the endpoint device fails to present a client certificate, a message is displayed, and access to the web site is blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/81d8d26623554c754dcd68535b59ae63e1256e41550b4bd5fdf0013c13055280.jpg)


# Explicit proxy logging

Explicit proxy traffic logging can be used to troubleshoot the HTTP proxy status for each HTTP transaction with the following: 

l Monitor HTTP header requests and responses in the UTM web filter log. This requires an SSL deep inspection profile to be configured in the corresponding firewall policy. 

l Log the explicit web proxy forward server name using set log-forward-server, which is disabled by default. 

```txt
config web-proxy global set log-forward-server {enable | disable} end 
```

l Log TCP connection failures in the traffic log when a client initiates a TCP connection to a remote host through the FortiGate and the remote host is unreachable. 

l Log HTTP transaction details 

# Basic configuration

The following FortiGate configuration is used in the three explicit proxy traffic logging use cases in this topic. 

# To configure the FortiGate:

1. Configure the web proxy profile: 

```tcl
config web-proxy profile  
edit "header"  
config headers  
edit 1  
set name "test_request_header"  
set action monitor-request  
next  
edit 2  
set name "ETag"  
set action monitor-response  
next  
end  
next 
```

2. Enable forward server name logging in traffic: 

```txt
config web-proxy global set proxy-fqdn "100D.qa" set log-forward-server enable end 
```

3. Configure the web filter banned word table to block any HTTP response containing the text, works: 

```txt
config webfilter content  
edit 1  
set name "default"  
config entries  
edit "works"  
set status enable  
set action block  
next  
end  
next 
```

4. Configure the web filter profile: 

```txt
config webfilter profile  
edit "header"  
set feature-set proxy  
config web  
set bword-table 1  
end  
config ftgd-wf  
unset options  
end  
set log-allurl enable  
set extended-log enable 
```

```txt
set web-extended-all-action-log enable next end 
```

5. Configure the web proxy forwarding server: 

```txt
config web-proxy forward-server  
edit "fgt-b"  
set ip 172.16.200.20  
next  
end 
```

6. Configure the firewall policy: 

```txt
config firewall policy  
edit 1  
set srcintf "port10"  
set dstintf "port9"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set inspection-mode proxy  
set webproxy-profile "header"  
set webproxy-forward-server "fgt-b"  
set ssl-ssh-profile "deep-inspection"  
set webfilter-profile "header"  
set logtraffic all  
set nat enable  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/731ac34e195719b27a36fb4544b654bb06dac3f9e4bad48c92340a74a3cabf61.jpg)


A firewall policy is used in this basic configuration example and the specific examples that follow. This feature also works for the explicit web proxy or transparent web proxy with proxy policies, and the configurations are similar: 

l Example 1: apply the web-proxy profile and webfilter profile to the proxy policy. 

l Example 2: apply the webproxy-forward-server. 

# Example 1: monitoring HTTP header requests

In this example, the user wants to monitor some HTTP headers in HTTP messages forwarded through a FortiGate proxy (either transparent or explicit proxy with a firewall policy in proxy mode or a proxy policy). When the monitored headers are detected, they will be logged in the UTM web filter log. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/f9111bd13efa11f9c6fd2191ceaa44b1cf36a52b1ed3456e6f49030df43718a4.jpg)


In the web proxy profile configuration, the following HTTP headers are monitored: 

l test_request_header: this is a user-customized HTTP header. 

l ETag: this is a HTTP header returned by the web server's 200 OK response. 

Based on the web filter profile configuration, the monitored headers in the web proxy profile will only be logged when the HTTP response received by the FortiGate triggers a block action by the banned word table. The log-all-url, extended-log, and web-extended-all-action-log settings in the web filter profile must be enabled. 

The following settings are required in the firewall policy: 

l set inspection-mode proxy 

l set webproxy-profile "header" 

l set ssl-ssh-profile "deep-inspection" 

l set webfilter-profile "header" 

l set logtraffic all 

# To verify the configuration:

1. Send a HTTP request from the client: 

```batch
curl -kv https://172.16.200.33 -H "test_request_header: aaaaa" 
```

This command sends a HTTP request with the header test_request_header: aaaaa through the FortiGate. Since the response from the web server contains the word works, the response will be blocked by the web filter profile (header). During this process, two logs will be generated. 

2. On the FortiGate, check the traffic logs: 

```txt
execute log filter category 3 1: date=2023-04-19 time=19:01:19 eventtime=1681956079146481995 tz=-0700" logid="0314012288" type="utm" subtype="webfilter" eventtype="content" level="warning" vd="vdom1" policyid=1 poluuid="4d8dc396-46e3-51ea-7f3f-ee328a5bd07b" policytype="policy" sessionid=40980 srcip=10.1.100.13 srcport=54512 srccountry="Reserved" srcintf="port10" srcintfrole="undefined" srcuuid="6ce0b8ca-30ae-51ea-a388-ceacbb4fb045" dstip=172.16.200.33 dstport=443 dstcountry="Reserved" dstintf="port9" dstintfrole="undefined" dstuuid="6ce0b8ca-30ae-51ea-a388-ceacbb4fb045" proto=6 httpmethod="GET" service="HTTPS" hostname="172.16.200.33" agent="curl/7.61.1" profile="header" reqty="direct" url="https://172.16.200.33/" sentbyte=0 rcvbyte=0 direction="incoming" action="blocked" banword="works" msg="URL was blocked because it contained banned word(s)." rawdata=[[REQ] test_request_header=aaaa】【[RESP] Content-Type{text/html|ETag=\\"34-5b23b9d3b67f4\""" 
```

```txt
2: date=2023-04-19 time=19:01:19 eventtime=1681956079144896978 tz=-0700" logid="0319013317"
type="utm" subtype="webfilter" eventtype="urlmonitor" level="notice" vd="vdom1" policyid=1
poluuid="4d8dc396-46e3-51ea-7f3f-ee328a5bd07b" policytype="policy" sessionid=40980
srcip=10.1.100.13 srcport=54512 srccountry="Reserved" srcinf="port10" srcintfrole="undefined"
srcuuid="6ce0b8ca-30ae-51ea-a388-ceacbb4fb045" dstip=172.16.200.33 dstport=443 
```

```txt
dstcountry="Reserved" dstintf="port9" dstintfrole="undefined" dstuuid="6ce0b8ca-30ae-51ea-a388-ceacbb4fb045" proto=6 httpmethod="GET" service="HTTPS" hostname="172.16.200.33" agent="curl/7.61.1" profile="header" action="passthrough" reqtype="direct" url="https://172.16.200.33/" sentbyte=724 rcvbyte=2769 direction="outgoing" msg="URL has been visited" ratemethod="ip" cat=255 rawdata=[REQ] test_request_header=aaaa" 
```

Log 1 is for the blocked HTTP response that contains both monitored headers, test_request_header and ETag, and their values, aaaaa and 34-5b23b9d3b67f4, respectively. Log 2 is for the HTTP request passing through the FortiGate proxy that contains test_request_header and its aaaaa value in the rawdata field. 

# Example 2: logging the explicit web proxy forward server name

In this example, the user wants to see the name of the web proxy forward server in the traffic log when the traffic is forwarded by a web proxy forward server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/b9aa02664eeca956e773c259aa8c91945540b0e30571a55052662952ef2343b0.jpg)


In the global web proxy settings, log-forward-server must be enabled. 

The following settings are required in the firewall policy: 

l set inspection-mode proxy 

l set webproxy-forward-server "fgt-b" 

l set logtraffic all 

When a HTTP request is sent through the FortiGate proxy, the request will be forwarded by the FortiGate to the upstream proxy (fgt-b), and the forward server's name will be logged in the traffic log. 

# To verify the configuration:

1. Send a HTTP request from the client: 

```batch
curl -kv https://www.google.com 
```

2. On the FortiGate, check the traffic logs: 

```txt
execute log filter category 3 1: date=2023-04-19 time=19:51:33 eventtime=1681959093510003961 tz=-0700" logid="000000013" type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.13 srcport=49762 srcintf="port10" srcintfrole="undefined" dstip=142.250.217.100 dstport=443 dstintf="port9" dstintfrole="undefined" srccountry="Reserved" dstcountry="United States" sessionid=43292 proto=6 action="client-rst" policyid=1 policytype="policy" poluuid="4d8dc396-46e3-51ea-7f3fe328a5bd07b" service="HTTPS" trandisp="snat" transip=172.16.200.1 transport=49762 duration=120 sentbyte=0 rcvbyte=37729 sentpkt=0 rcvdpkt=33 appcat="unscanned" wanin=3779 wanout=682 lanin=879 lanout=36005 fwdsrv="fgt-b" utmaction="block" countssl=1 utmref=65506-14 
```

# Example 3: logging TCP connection failures

In this example, a client initiates a TCP connection to a remote network node through the FortiGate. The connection fails because the IP address or port of the remote node is unreachable. A Connection Failed message appears in the logs. In the firewall policy configuration, the inspection-mode can be set to either proxy or flow mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/2c1c88f9523592f59e38caec0c5b7f349c987a8f4cb785ff585d0cb0d693b19f.jpg)


Based on the basic FortiGate configuration used in examples 1 and 2, the forward server may need to be removed from the firewall policy if the forward server's TCP IP port is actually reachable. If the forward server proxy tries to set up back-to-back TCP connections with the downstream FortiGate and the remote server as in the case of deep-inspection, then when the client tries to connect to a remote node (even if the IP address or port is unreachable), the downstream FortiGate is able to establish a TCP connection with the upstream forward server, so there will be no Connection Failed message in the downstream FortiGate's log. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/f95c1017a3566b9e5768cbd9c37ae96fb924ba5b070b2f1c7b5bf67ae9f27b07.jpg)


Currently, the Connection Failed message in the downstream FortiGate's log is visible for the case when there is an unreachable TCP port only when explicit web proxy with a proxy policy is configured. Therefore, the following example that makes use of a firewall policy demonstrates this log message is only supported for the unreachable IP address case. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/3be90ad7fab14a669331808ddbd81fac69e36f6e335845a3519e0b63abb2fcc6.jpg)


# To verify the configuration:

1. Send a HTTP request from the client to an unreachable IP: 

curl -kv https://172.16.200.34 

2. On the FortiGate, check the traffic logs: 

# execute log filter category 3 1: date=2023-04-19 time=20:25:55 eventtime=1681961155100007061 tz="-0700" logid="0000000013" type="traffic" subtype $=$ "forward" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd="vdom1" srcip=10.1.100.13 srcport=52452 srcintf="port10" srcintfrole $^ { \ast = }$ "undefined" dstip=172.16.200.34 dstport $= 4 4 3$ dstintf="port9" dstintfrole="undefined" srccountry="Reserved" dstcountry $\mathbf { \sigma } =$ "Reserved" sessionid=44903 proto ${ } = 6$ action="server-rst" policyid=1 policytype $=$ "policy" poluuid $=$ "4d8dc396-46e3-51ea-7f3fee328a5bd07b" service $=$ "HTTPS" trandisp $=$ "snat" transip=172.16.200.1 transport $= 5 2 4 5 2$ duration=20 sentbyte $\scriptstyle \pm 1 8 \theta$ rcvdbyte $\mathtt { = 1 6 4 }$ sentpkt $^ { = 3 }$ rcvdpkt $^ { = 3 }$ appcat $=$ "unscanned" wanin ${ } = 0$ wanout ${ } = 0$ lanin ${ } = 0$ lanout ${ } = 0$ crscore $^ { = 5 }$ craction=262144 crlevel $\mathbf { \Psi } _ { \cdot } =$ "low" msg $\vartriangleleft$ "Connection Failed" 

# Example 4: logging HTTP transaction details

HTTP transaction details are logged in a traffic log when HTTP traffic is routed through a proxy. After an HTTP transaction is proxied through the FortiGate, traffic logs of the http-transaction subtype are generated in addition to the forward subtype log. HTTP transaction logs are based on each transaction, such as an HTTP request and response pair. When there are multiple HTTP transactions completed over the TCP connection there will be multiple http-transaction logs and only one forward traffic log. 

HTTP transaction logging can be enabled in explicit-web proxy, transparent-web proxy, access-proxy, and proxy-mode firewall policies. 

```txt
config firewall proxy-policy edit 1 set proxy {explicit-web | transparent-web | access-proxy} logtraffic{utm|all} set log-http-transaction{enable| disable} next   
end   
config firewall policy edit 1 set inspection-mode proxy logtraffic{utm|all} set log-http-transaction{enable| disable} next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/fcf4332a8f4d5867009e893344d8081521bc5e72f98b1ad6331448bc8b580591.jpg)


One http-transaction log is generated for each HTTP transaction. A TCP connection can have multiple HTTP transactions, so there can be multiple http-transaction logs for one forward traffic log. 

l Explicit-web proxy logs: 

In the http-transaction logs (logs 2 and 3), transaction information such as httpmethod and statuscode are recorded. 

```html
1: date=2024-05-21 time=20:06:17 eventtime=1716347177537010993 tz=-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 srcport=42694
srcintf="port1" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.44 dstport=80 dstintf="port3" dstintfrole="undefined" sessionid=316483733
service="HTTP" proxyapertype="web-proxy" proto=6 action="accept" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" trandisp="snat" transip=172.16.200.8
transport=12204 duration=30 wanin=760 rcvbyte=760 wanout=211 lanin=163 sentbyte=163
lanout=36194 appcat="unscanned" utmaction="block" countav=1 utmref=65515-14 
```

```html
2: date=2024-05-21 time=20:06:17 eventtime=1716347177536946272 tz=-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
srcport=42694 dstip=172.16.200.44 dstport=80 sessionid=316483733 transid=50331679
action="accept" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-
6b789be487f2" url="http://172.16.200.44/eicar.com" agent="curl/7.68.0" duration=0 requlength=86 
```

resplength=392 rcvbyte=760 sentbyte=163 scheme="http" hostname="172.16.200.44"  
resype $=$ "cached" httpmethod $\coloneqq$ "GET"statuscode $\coloneqq$ "403" requtime $\coloneqq$ 1716347177 resptime $\coloneqq$ 0  
respfinishtime $\coloneqq$ 1716347177 appcat $\coloneqq$ "unscanned" utmaction $\coloneqq$ "block" countav $\coloneqq$ 1 utmref $\coloneqq$ 65515-0 

```html
3: date=2024-05-21 time=20:06:06 eventtime=1716347166400042072 tz=-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
srcport=42694 dstip=172.16.200.44 dstport=80 sessionid=316483733 transid=50331678
action="accept" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" url="http://172.16.200.44/" agent="curl/7.68.0" duration=0 requlength=77
resplength=368 rcvbyte=368 sentbyte=77 scheme="http" hostname="172.16.200.44"
resertype="normal" httpmethod="GET" statuscode="200" reqty=1716347166 resptime=1716347166
respfinishtime=1716347166 appcat="unscanned" 
```

When the EICAR test file in the response is blocked by utm-av, utmref information referring to the corresponding utm-av log is included: 

```txt
execute log detail 2 "65515-0"  
1 logs found.  
1 logs returned. 
```

```txt
1: date=2024-05-21 time=20:06:17 eventtime=1716347177536848145 tz=-0700" logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" policytype="proxy-policy" msg="File is
infected."
action="blocked" service="HTTP" sessionid=316483733 transid=50331679
srcip=10.1.100.11 dstip=172.16.200.44 srcport=42694 dstport=80 srccountry="Reserved"
dstcountry="Reserved" srcintf="port1" srcintfrole="undefined" dstintf="port3"
dstintfrole="undefined" proto=6 direction="incoming" filename="eicar.com"
quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" visrcat="Virus" dtype="av-engine"
itype="infected" ref="https://fortiguard.com/encyclopedia/virus/2172" virusid=2172
url="http://172.16.200.44/eicar.com" profile="av" agent="curl/7.68.0" httpmethod="GET"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical" 
```

l Forward traffic log and http-transaction logs for transparent-web proxy policy, access-proxy proxy policy, and proxy-mode firewall policy: 

l Transparent-web proxy policy: 

```html
1: date=2024-05-23 time=23:22:36 eventtime=1716531756508124889 tz=-0700"  
logid="0000000010" type="traffic" subtype="forward" level="notice" vd="vdom1"  
srcip=10.1.100.11 srcport=34326 srcintf="port1" srcintfrole="undefined"  
dstcountry="Reserved" srccountry="Reserved" dstip=172.16.200.44 dstport=443  
dstintf="port3" dstintfrole="undefined" sessionid=90954 service="HTTPS" proxyapptype="web-proxy" proto=6 action="accept" policyid=2 policytype="proxy-policy" poluid="1f986ef4-14c1-51ef-7d4f-fd482cefde73" trandisp="snat" transip=172.16.200.8 transport=34326  
duration=0 wanin=3051 rcvbyte=3051 wanout=618 lanin=842 sentbyte=842 lanout=4551  
appid=40568 app="HTTPS.BROWSER" appcat="Web Client" apprisk="medium" utmaction="allow"  
countssl=2 umtref=65516-0 
```

```html
2: date=2024-05-23 time=23:22:36 eventtime=1716531756507534974 tz=-0700"  
logid="0006000026" type="traffic" subtype="http-transaction" level="notice" vd="vdom1"  
srcip=10.1.100.11 srcport=34326 dstip=172.16.200.44 dstport=443 sessionid=90954  
transid=50331679 srcuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" dstuuid="bdba900e-14c0- 
```

```txt
51ef-1328-c1b8329857ef" action="accept" policyid=2 policytype="proxy-policy"
poluuid="1f986ef4-14c1-51ef-7d4f-fd482cefde73" url="https://172.16.200.44/"agent="curl/7.68.0" duration=0 reqlength=38 resplength=185 rcvbyte=3051 sentbyte=787
scheme="https" hostname="172.16.200.44" resertype="normal" httpmethod="GET"
statuscode="200" reqty=1716531756 resptime=1716531756 respfinishtime=1716531756
appcat="unscanned" 
```

l Access-proxy proxy policy: 

```txt
1: date=2024-05-23 time=23:24:10 eventtime=1716531850437771247 tz=-0700"  
logid="0005000024" type="traffic" subtype="ztna" level="notice" vd="vdom1"  
srcip=10.1.100.11 srcport=51076 srcintf="port1" srcintfrole="undefined"  
dstcountry="Reserved" srccountry="Reserved" dstip=172.16.200.44 dstport=443  
dstintf="port3" dstintfrole="undefined" sessionid=91243 service="HTTPS"  
proxyapertype="http" proto=6 action="accept" policyid=3 policytype="proxy-policy"  
poluuid="2853b1ba-195e-51ef-2e7c-93b136b9505a" duration=0 gatewayid=1 realserverid=1  
vip="vip-ztna" accessproxy="ztna" clientdevicemanageable="unknown" clientcert="no"  
wanin=2981 rcvbyte=2981 wanout=712 lanin=824 sentbyte=824 lanout=2000 appcat="unscanned" 
```

```txt
2: date=2024-05-23 time=23:24:10 eventtime=1716531850436959338 tz=-0700"  
logid="0006000026" type="traffic" subtype="http-transaction" level="notice" vd="vdom1"  
srcip=10.1.100.11 srcport=51076 dstip=172.16.200.44 dstport=443 sessionid=91243  
transid=50331680 srcuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" action="accept" policyid=3  
policytype="proxy-policy" poluuid="2853b1ba-195e-51ef-2e7c-93b136b9505a"  
url="https://a.ftnt.com/" agent="curl/7.68.0" duration=0 requlength=36 resplength=185  
rcvbyte=2981 sentbyte=800 scheme="https" hostname="a.ftnt.com" resertype="normal"  
httpmethod="GET" statuscode="200" reqty=1716531850 resptime=1716531850  
respfinishtime=1716531850 appcat="unscanned" 
```

l Proxy-mode firewall policy: 

```html
1: date=2024-05-23 time=23:32:11 eventtime=1716532331148593220 tz=-0700"  
logid="0000000013" type="traffic" subtype="forward" level="notice" vd="vdom1"  
srcip=10.1.100.11 srcport=49424 srcinf="port1" srcintfrole="undefined"  
dstip=172.16.200.44 dstport=443 dstinf="port3" dstintfrole="undefined"  
srccountry="Reserved" dstcountry="Reserved" sessionid=92757 proto=6 action="close"  
policyid=1 policytype="policy" poluuid="1ab9cbbc-14c1-51ef-55cd-4b90ff9a117a"  
service="HTTPS" trandisp="snat" transip=172.16.200.8 transport=49424 duration=1  
sentbyte=1406 rcvdbyte=5235 sentpkt=15 rcvdpkt=13 appcat="unscanned" wanin=3051 wanout=618  
lanin=842 lanout=4551 utmaction="allow" countssl=2 utmref=65511-0 
```

```txt
2: date=2024-05-23 time=23:32:10 eventtime=1716532330081764186 tz=-0700"  
logid="0006000026" type="traffic" subtype="http-transaction" level="notice" vd="vdom1"  
srcip=10.1.100.11 srcport=49424 dstip=172.16.200.44 dstport=443 sessionid=92757  
transid=50331681 srcuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" dstuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" action="pending" policyid=1 policytype="policy" poluuid="1ab9cbbc-14c1-51ef-55cd-4b90ff9a117a" url="https://172.16.200.44/" duration=0 requlength=38  
resplength=185 rcvbyte=3051 sentbyte=787 scheme="https" hostname="172.16.200.44"  
resype=normal" requtime=1716532330 resptime=1716532330 respfinishtime=1716532330  
appcat="unscanned" 
```

For HTTPS with explicit-web proxy, there is an additional piece of http-transaction log for each CONNECT request and response: 

```txt
3: date=2024-05-21 time=20:34:44 eventtime=1716348884524284243 tz=-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
srcport=46030 dstip=172.16.200.44 dstport=443 sessionid=316483736 transid=50331683 action="accept"
policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2"
url="https://172.16.200.44/" agent="curl/7.68.0" duration=0 requlength=118 resplength=0 rcvbyte=0
sentbyte=118 scheme="https" hostname="172.16.200.44" resype="generated" httpmethod="CONNECT"
statuscode="200" reptime=1716348884 resptime=0 respfinishtime=1716348884 appcat="unscanned" 
```

For HTTPS with certificate-inspection or no inspection, there is only one http-transaction log for each TCP connection because the encrypted HTTP messages are not decrypted: 

l Firewall policy: 

```txt
2: date=2024-05-23 time=21:38:56 eventtime=1716525535340969183 tz=-0700" logid="000600026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
srcport=46462 dstip=172.16.200.44 dstport=443 sessionid=70593 transid=1 srcuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" dstuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" policyid=1
policytype="policy" poluuid="1ab9cbbc-14c1-51ef-55cd-4b90ff9a117a" url="172.16.200.44"
duration=0 reqlength=842 resplength=3100 rcvdbyte=3100 sentbyte=842 scheme="https"
hostname="172.16.200.44" resype= "N/A" requtime=1716525535 resptime=1716525535
respfinishtime=1716525535 appcat="unscanned" 
```

l Explicit-web proxy policy: 

```txt
2: date=2024-05-23 time=21:36:18 eventtime=1716525378802239534 tz=-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.11
srcport=56986 dstip=172.16.200.44 dstport=443 sessionid=1369348242 transid=50331673
action="accept" policyid=1 policytype="proxy-policy" poluid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" url="https://172.16.200.44/" agent="curl/7.68.0" duration=0 requlength=118
reslength=0 rcvbyte=0 sentbyte=118 scheme="https" hostname="172.16.200.44"
resertype="generated" httpmethod="CONNECT" statuscode="200" reqty=1716525378 resptime=0
respfinishtime=1716525378 appcat="unscanned" 
```

For SOCKS proxy, there is one http-transaction log for each HTTP transaction per TCP connection: 

```html
1: date=2024-05-23 time=22:50:34 eventtime=1716529833463518327 tz=-0700" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.143
srcport=63744 dstip=34.107.221.82 dstport=80 sessionid=1369348358 transid=117441403
srcuuid="bdba900e-14c0-51ef-1328-c1b8329857ef" dstuuid="bdba900e-14c0-51ef-1328-c1b8329857ef"
action="pending" policyid=1 policytype="proxy-policy" poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" url="http://detectportal.firefox.com/success.txt?ipv4" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0" duration=0 requlength=305
resplength=216 rcvbyte=7128 sentbyte=20143 scheme="http" hostname="detectportal.firefox.com"
resertype="normal" httpmethod="GET" statuscode="200" reqty=1716529833 resptime=1716529833
respfinishtime=1716529833 appcat="unscanned" 
```

```html
2: date=2024-05-23 time=22:49:40 eventtime=1716529779381260298 tz=-0700" logid="000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.143 srcport=63842
srcintf="port1" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.44 dstport=80 dstintf="port3" dstintfrole="undefined" sessionid=1369348430
service="webproxy" proxyapertype="web-proxy" proto=6 action="accept" policyid=1 policytype="proxy-policy" poluid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" trandisp="snat" transip=172.16.200.8 
```

transport=16135 duration ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } _ { = \theta }$ wanin ${ \tt \tt = } 3 9 2 $ rcvdbyte $\scriptstyle : = 3 9 2$ wanout $= 3 5 6$ lanin $\scriptstyle 1 = 7 2 5$ sentbyte=725 lanout=71832 appcat $=$ "unscanned" utmaction $\mid =$ "block" countav $^ { = 1 }$ utmref=65517-14 

3: date=2024-05-23 time=22:49:40 eventtime=1716529779381204800 tz="-0700" logid="0006000026" type="traffic" subtype $=$ "http-transaction" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd $=$ "vdom1" srcip=10.1.100.143 srcport=63842 dstip=172.16.200.44 dstport $\mathtt { \_ 8 0 }$ sessionid=1369348430 transid=117441401 srcuuid $=$ "bdba900e-14c0-51ef-1328-c1b8329857ef" dstuuid $=$ "bdba900e-14c0-51ef-1328-c1b8329857ef" action="pending" policyid=1 policytype $=$ "proxy-policy" poluuid $=$ "1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" url $=$ "http://172.16.200.44/eicar.com" agent $=$ "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0" duration ${ } = 0$ reqlength $= 3 5 6$ resplength $= 3 9 2$ rcvdbyte=392 sentbyte=725 scheme $=$ "http" hostname $^ { 1 = }$ "172.16.200.44" resptype $^ { \ast = }$ "cached" httpmethod $=$ "GET" statuscode="403" reqtime=1716529779 resptime ${ } = 0$ respfinishtime=1716529779 appcat $=$ "unscanned" utmaction $=$ "block" countav $^ { \cdot = 1 }$ utmref=65517-0 

UTM logs that do not belong to an HTTP transaction are only associated with the forward traffic log, and not the http-transaction log: 

Only the forward traffic log is associated to the utm-ssl log by the utmref. 

l forward traffic log: 

1: date=2024-05-23 time=22:01:43 eventtime=1716526903039789335 tz="-0700" logid="0000000010" type $=$ "traffic" subtype $=$ "forward" level $=$ "notice" vd="vdom1" srcip=10.1.100.11 srcport=57928 srcintf="port1" srcintfrole $=$ "undefined" dstcountry="Reserved" srccountry="Reserved" dstip=172.16.200.44 dstport $= 4 4 3$ dstintf $=$ "port3" dstintfrole $=$ "undefined" sessionid=1369348243 service $=$ "HTTPS" proxyapptype $^ { \ast = }$ "web-proxy" proto $^ { 1 = 6 }$ action $=$ "accept" policyid $^ { = 1 }$ policytype $=$ "proxypolicy" poluuid="1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" trandisp $^ { 1 = }$ "snat" transip=172.16.200.8 transport=1837 duration ${ } = 0$ wanin $\mathtt { \Lambda } _ { 1 = 3 6 5 1 }$ rcvdbyte=3051 wanout $\mathtt { \Gamma } = 6 1 8$ lanin $\tt { \tt = 9 6 0 }$ sentbyte $\tt { \tt = 9 6 0 }$ lanout $= 4 6 2 3$ appcat $=$ "unscanned" utmaction="allow" countssl $^ { = 2 }$ utmref=65523-0 

l http-transaction logs: 

2: date=2024-05-23 time=22:01:43 eventtime=1716526903038941661 tz="-0700" logid="0006000026" type="traffic" subtype $=$ "http-transaction" level $=$ "notice" vd="vdom1" srcip=10.1.100.11 srcport=57928 dstip=172.16.200.44 dstport=443 sessionid=1369348243 transid=50331675 action $=$ "accept" policyid $^ { = 1 }$ policytype $=$ "proxy-policy" poluuid $=$ "1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" url $=$ "https://172.16.200.44/" agent="curl/7.68.0" duration ${ } = 0$ reqlength=38 resplength $\mathtt { \Gamma } = 1 8 5$ rcvdbyte $\iota { = } 3 6 5 1$ sentbyte $= 9 3 6$ scheme $^ { \ast = }$ "https" hostname $=$ "172.16.200.44" resptype="normal" httpmethod="GET" statuscode $=$ "200" reqtime=1716526903 resptime=1716526903 respfinishtime=1716526903 appcat $=$ "unscanned" 

3: date=2024-05-23 time=22:01:43 eventtime=1716526903015933382 tz="-0700" logid="0006000026" type="traffic" subtype $=$ "http-transaction" level $=$ "notice" vd $=$ "vdom1" srcip=10.1.100.11 srcport=57928 dstip=172.16.200.44 dstport $^ { \cdot } { = } 4 4 3$ sessionid=1369348243 transid=50331674 action="accept" policyid=1 policytype $=$ "proxy-policy" poluuid $=$ "1e1e0b2e-14c1-51ef-7b4c-6b789be487f2" url $=$ "https://172.16.200.44/" agent="curl/7.68.0" duration ${ } = 0$ reqlength=118 resplength ${ } = 0$ rcvdbyte ${ } = 0$ sentbyte $\scriptstyle : = 1 1 8$ scheme $^ { \ast = }$ "https" hostname $=$ "172.16.200.44" resptype="generated" httpmethod="CONNECT" statuscode $=$ "200" reqtime=1716526903 resptime=0 respfinishtime=1716526903 appcat $=$ "unscanned" 

# Configuring fast fallback for explicit proxy

The fast fallback (also named "Happy Eyeballs") algorithm, as outlined in RFC 8305, is supported for explicit web proxy. This feature operates by attempting to connect to a web server that is available at multiple IPv4 and IPv6 addresses, either sequentially or simultaneously. As a result, the web server can be connected with reduced user-visible delay, which enhances the overall browsing experience. 

```tcl
config web-proxy fast-fallback  
edit <name>  
    set status {enable | disable}  
    set connection-mode {sequentially | simultaneously}  
    set protocol {IPv4-first | IPv6-first | IPv4-only | IPv6-only}  
    set connection-timeout <integer>  
next  
end 
```

```txt
status {enable | disable} Enable/disable the fast fallback entry (default = enable).   
connection-mode {sequentially | simultaneously} Set the connection mode for multiple destinations. sequentially: connect the different destinations sequentially (default). simultaneously: connect the different destinations simultaneously.   
protocol{IPv4-first|IPv6- first | IPv4-only | IPv6-only} Set the connection protocols for multiple destinations. .IPv4-first: connect IPv4 destinations first (default). .IPv6-first: connect IPv6 destinations first. .IPv4-only: connect IPv4 destinations only. .IPv6-only: connect IPv6 destinations only. 
```

```txt
connection-timeout <integer> Start another connection if a connection takes longer than the timeout value, in milliseconds (200 - 1800000, default = 200). 
```

Based on the settings for connection-mode and protocol, the explicit web proxy will try connecting to the web server in different ways: 

l If the connection-mode is set to sequential (default), then the explicit web proxy will try connecting to the web server by IPv4 first, or by IPv6 first depending on the protocol setting. If the connection attempt over IPv4 or IPv6 succeeds, then the connection is kept; but if the connection fails, then it falls back to try a connection over IPv6 or IPv4 instead. 

l If the connection-mode is set to simultaneously, then the explicit web proxy will try connecting to the web server by IPv4 and IPv6 at the same time. If the connection over IPv4 is established first, then the connection is kept for the session and the IPv6 connection is discarded and vice-versa. 

l If the user only wants to connect by IPv4 but not IPv6, or by IPv6 but not IPv4, then the protocol option can be set to IPv4-only or IPv6-only accordingly. The explicit web proxy will try connecting to the web server only by IPv4 or IPv6, even though both IPv4 and IPv6 may work. 

# Example

In this example, a client visits a web server through a FortiGate explicit web proxy that has IPv4 and IPv6 connections to the web server (www.example.com), which can resolve to IPv4 address 93.184.216.34 and IPv6 address 2606:2800:220:1:248:1893:25c8:1946. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/b4ce2544f8a6157b7111ee7cf75652b25bfba1d78c15a9fa2b531c7feee86b10.jpg)


The configuration uses sequential connection mode, the IPv4 first protocol, and the default connection timeout (200 ms). 

# To configure the FortiGate:

1. Configure the IPv4 static route: 

```txt
config router static  
edit 1  
set gateway 172.16.200.251  
set device "port3"  
next  
end 
```

2. Configure the IPv6 static route: 

```txt
config router static6  
edit 1  
set gateway 2000:172:16:200::254  
set device "port3"  
next  
end 
```

3. Configure the proxy destination connection fast fallback: 

```txt
config web-proxy fast-fallback  
edit "ffbk"  
set status enable  
set connection-mode sequentially  
set protocol IPv4-first  
set connection-timeout 200  
next  
end 
```

4. Configure the exempt URL of the web server from web proxy forwarding and caching: 

```txt
config web-proxy url-match edit "fbbk" seturl-pattern"example.com" set fast-fallback"fbbk" 
```

```txt
next end 
```


5. Configure the proxy policy:


```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf "port3" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set logtraffic all set srcaddr6 "all" set dstaddr6 "all" set utm-status enable set ssl-ssh-profile "deep-custom" set av-profile "av" next end 
```

# Verifying the connection

# Scenario 1:

The TCP connection from the explicit web proxy to the web server is established successfully over IPv4 within 200 ms. 

As shown in the forward traffic log, the web session data is transmitted over IPv4 between the explicit web proxy and the web server. 

```txt
2: date=2023-06-26 time=18:46:18 eventtime=1687830378260927765 tz=-0700" logid="000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 srcport=33304
srcintf="port1" srcintfrole="undefined" dstcountry="United States" srccountry="Reserved"
dstip=93.184.216.34 dstport=80 dstintf="port3" dstintfrole="undefined" sessionid=1688881487
service="HTTP" proxyapptype="web-proxy" proto=6 action="accept" policyid=1 policytype="proxy-policy" poluuid="560d8520-fa7b-51ed-e06a-df05ec145542" trandisp="snat" transip=0.0.0.0 transport=0
duration=0 wanin=0 rcvbyte=0 wanout=0 lanin=131 sentbyte=131 lanout=1591 appcat="unscanned" 
```

# Scenario 2:

The TCP connection from the explicit web proxy to the web server is not established over IPv4 within 200 ms and falls back to IPv6 successfully. 

The IPv4 path to the server is interrupted, and the TCP connection between the explicit web proxy and web server cannot be established. The explicit web proxy waits until the 200 ms connection timeout timer expires, then attempts to connect to the server by IPv6, which is successful. The web session data is transmitted over IPv6, as shown in the forward traffic log. 

```txt
2: date=2023-06-26 time=18:47:27 eventtime=1687830447277653089 tz=-0700" logid="000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 srcport=36636
srcintf="port1" srcintfrole="undefined" dstcountry="United States" srccountry="Reserved"
dstip=2606:2800:220:1:248:1893:25c8:1946 dstport=80 dstintf="port3" dstintfrole="undefined"
sessionid=1688881488 service="HTTP" proxyapertype="web-proxy" proto=6 action="accept" policyid=1
policytype="proxy-policy" poluuid="560d8520-fa7b-51ed-e06a-df05ec145542" trandisp="snat"
transport=0 duration=1 wanin=0 rcvbyte=0 wanout=0 lanin=131 sentbyte=131 lanout=1591
appcat="unscanned" 
```

# Forward HTTPS requests to a web server without the need for an HTTP CONNECT message

An explicit web proxy can forward HTTPS requests to a web server without the need for an HTTP CONNECT message. The FortiGate explicit web proxy can be configured to detect the HTTPS scheme in the request line of a plain text HTTP request and forward it as an HTTPS request to the web server. This allows applications that cannot use the CONNECT message for sending an HTTPS request to communicate with the web server through an explicit web proxy. 

```txt
config firewall proxy-policy edit <id> set detect-https-in-http-request{enable| disable} next end 
```

# Example

Based on the following topology, an HTTPS request is sent to a web server through an explicit web proxy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/f0a53e1603943ad2d7cdb6d156ef13318d4a920c81be9680db683ca546399865.jpg)


# To enable detection of HTTPS in an HTTP request:

1. Configure the explicit web proxy: 

```txt
config web-proxy explicit  
set status enable  
set ftp-over-http enable  
set socks enable  
set http-incoming-port 8080  
set ipv6-status enable  
set unknown-http-version best-effort  
end 
```

2. Enable the explicit web proxy on port1: 

```txt
config system interface edit "port1" set ip 10.1.100.2 255.255.255.0 set explicit-web-proxy enable next end 
```

3. Configure the proxy policy: 

```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf "port3" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set logtraffic all set utm-status enable set ssl-ssh-profile "deep-inspection" set av-profile "av" set detect-https-in-http-request enable next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/f8448d588c98512d102f4b2734813c739d1602602143e870005681f83904b51d.jpg)


An SSL-SSH profile with deep inspection must be applied in order to decrypt the server response in HTTPS and forward the response to the client by HTTP. 

4. Using Telnet, send an HTTP request with an HTTPS scheme as follows: 

```txt
telnet 10.1.100.2 8080  
Trying 10.1.100.2...  
Connected to 10.1.100.2.  
Escape character is '^」'.  
POST https://172.16.200.33/ HTTP/1.1  
Host: 172.16.200.33  
User-Agent: curl/7.68.0  
Accept: */*  
Content-Type: application/x-www-form-urlencoded  
Content-Length: 0  
HTTP/1.1 200 OK 
```

5. Verify the traffic log. The HTTP request is forwarded to the server successfully by HTTPS: 

```txt
execute log filter category 3  
...  
2: date=2023-07-31 time=16:02:22 eventtime=1690844541296891542 tz=-0700" logid="0000000010"  
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 srcport=46074 
```

```txt
srcintf="port1" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved" dstip=172.16.200.33 dstport=443 dstintf="port3" dstintfrole="undefined" sessionid=1799884153 service="HTTPS" proxyapptype="web-proxy" proto=6 action="accept" policyid=1 policytype="proxy-policy" poluuid="73379360-2d21-51ee-77d8-154efc517a6a" trandisp="snat" transip=172.16.200.2 transport=2713 duration=4 wanin=3053 rcvddbte=3053 wanout=757 lanin=169 sentbyte=169 lanout=279 appcat="unscanned" 
```

# Specifying outgoing interface and VRF for a web proxy forward server or isolator server

You can specify the outgoing interface and VRF for a web proxy forward server or a web proxy isolator server, such as FortiIsolator. See Virtual routing and forwarding on page 714. 

The following CLI command options can be configured: 

```tcl
config web-proxy {forward-server | isolator-server}  
edit <name>  
set interface-select-method specify  
set interface <port>  
set masquerade {enable | disable}  
set vrf-select <vrf-id>  
next  
end 
```

# Example

In the following example, a forward server is applied to the FortiGate in an explicit proxy policy. An interface that is not in the policy, such as port3, can be specified to forward traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/9eefeb6d350bbc085b99d8f217524e7a42c74430fabd9147245d22e7fe0ad475.jpg)


Without this feature, the FortiGate would have to forward traffic through the management interface which is the destination interface of the policy. 

This example uses the following topology: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/c421d74efc5132ed1c097c2001ff37a5a97ae59d3681c3e6eff002cce743e675.jpg)


# To specify an outgoing interface and VRF for a web proxy forward server:

1. Enable and configure the explicit web proxy: 

```txt
config web-proxy explicit  
set status enable  
set ftp-over-http enable  
set http-incoming-port 8080  
set ipv6-status enable  
set unknown-http-version best-effort  
end 
```

2. Configure the web proxy forward server with an interface that is not included in the policy: 

```txt
config web-proxy forward-server  
edit "FWD_SVR"  
set ip 172.16.200.7  
set port 8080  
set interface-select-method specify  
set interface "port3"  
set vrf-select 10  
next  
end 
```

3. Specify the destination interface and web proxy forward server in the proxy policy: 

```txt
config firewall proxy-policy edit 1 set proxy explicit-web set dstintf"mgmt" set srcaddr "all" set dstaddr "all" set service "webproxy" set action accept set schedule "always" set logtraffic all set webproxy-forward-server "FWD_SVR" next end 
```

4. Access a website in the browser, such as www.fortinet.com. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/3f074f1df63cdd66e00357048bf71a9bcb62b87265bc526de2994919962bfe49.jpg)


5. Go to Log & Report $>$ Forward Traffic and review the traffic log. The Destination Interface is port3 instead of the management interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/72b1997e6f91d0d59e926cfc09d0ea9c8d06cf4853bf6f0c8c15608dd022d41c.jpg)


# Isolator servers in proxy policies

Web proxy isolator servers, such as FortiIsolator, are supported in proxy policies. Isolators are fundamentally the same as web proxy forward servers because both will redirect HTTP and HTTPS requests to an HTTP or HTTPS proxy server. However, isolators have the specific function of isolating potentially unsafe traffic from a user environment. 

The isolate action in proxy policies can be used to distinguish isolated traffic from normal traffic in logs. Isolator servers can only be applied in explicit and transparent proxy policies. See Explicit web proxy on page 364 and Transparent proxy on page 372. 

# To configure an isolator server in the CLI:

1. Configure the isolator server: 

```txt
config web-proxy isolator-server  
edit <name>  
    set addr-type {ip | ipv6 | fqdn}  
    set ip <any_ip>  
    set ipv6 <IPv6 address>  
    set fqdn <string>  
    set port <port>  
next  
end 
```

2. Apply the server to a proxy policy: 

```txt
config firewall proxy-policy edit <id> set action isolate set isolator-server <name> next end 
```

# To configure an isolator server in the GUI:

1. Go to Network $>$ Explicit Proxy. 

2. Enable Explicit Web Proxy and scroll to FortiIsolator Servers. 

Explicit Proxy 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/7e1cc884ffb2360f1a488ba408986b3742764e992b5dd32ad16aaa9361992c22.jpg)


Fortilsolator Servers 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/ed5091866caa956e745ab9f48094d2409cb55b6eef6ef4d35f75050d2866bb8b.jpg)


3. Click Create New. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/d86c09c3397b716552bd14b6ab3a27969a40f557ecaa1bbfb80e9ead2d93bd55.jpg)


4. Configure the isolator server. 

5. Click OK. 

6. Configure the other explicit proxy fields, as needed, and click Apply. 

7. Apply the isolator server to a proxy policy: 

a. Go to Policy & Objects $>$ Proxy Policy. 

b. Click Create New. 

c. Set the Type to Explicit Web or Transparent Web. 

d. Set Action to Isolate. 

e. Set FortiIsolator server to the new server you configured. 

f. Configure other proxy policy fields, as needed. 

g. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/6ac3f41dd8752321ffdc5367da10bda967c672c0db8e8b37c6cdf0664045e985.jpg)


# Example

The following example demonstrates how to apply an isolator server to a proxy policy. Two explicit proxy policies are configured: 

l A web proxy forward server is applied to one policy with the action set to accept. 

l An isolator server is applied to the other policy with the action set to isolate. 

Each proxy policy uses a different destination IP address to separate traffic. Once traffic passes, logs are generated for the specific actions. 

# To configure an isolator server in the CLI:

1. Configure the isolator server: 

```txt
config web-proxy isolator-server  
edit "isolator"  
set ip 172.16.200.7  
set port 8080  
next  
end 
```

2. Configure the forward server: 

```txt
config web-proxy forward-server edit "fgt-b" 
```

```txt
setip172.16.200.7 set port8080 next   
end 
```

3. Apply each server to a proxy policy: 

```txt
config firewall proxy-policy edit 1 set proxy explicit-web set.dstif"port3" set srcaddr "all" set dstaddr "IT" set service "webproxy" set action accept set schedule "always" set logtraffic all set webproxy-forward-server "fgt-b" set utm-status enable set ssl-ssh-profile "deep-custom" set av-profile "av" next edit 3 set proxy explicit-web set dstintf"port3" set srcaddr "all" set dstaddr "Finance" set service "webproxy" set action isolate set schedule "always" set logtraffic all set isolator-server "isolator" set utm-status enable set ssl-ssh-profile "deep-custom" set av-profile "av" next end 
```

4. Generate traffic for the proxy policies and go to Log & Report $>$ Forward Traffic in the GUI to review the logs: 

a. When accessing www.fortinet.com, the traffic hits proxy policy 1 and is accepted. 

Since the traffic matches the destination address, it goes to the forward server and then to the internet. A traffic log is generated with the action set to accept. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/11fc39c94269ba3673671ddd36416ee2667e81ba9f724d659114fd10f849a47e.jpg)


b. When accessing www.cibc.com, the traffic hits proxy policy 3 and is isolated. 

Since the traffic matches the destination address, it goes to the isolator server and then to the internet. A traffic log is generated with the action set to isolate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/eabfcf6f83acc73a038dbc4f1e406e5deaf28d18692097ba6ff930a75f934a9c.jpg)


# IPAM

IP address management (IPAM) provides centralized control over IP address allocation within the network. It streamlines administration by automatically assigning IP addresses to interfaces, detecting and resolving conflicts, and maintaining an organized address structure. This enables easier administration for widely used interfaces in the network and reduces complexity, which usually arises when there are a large number of interfaces to be managed in the network. By using IPAM, network administrators can easily keep track of the various interfaces in their network and ensure that they are properly configured and functioning as 

intended. This can save time and effort, and helps prevent issues that may arise from misconfigured or improperly managed interfaces. 

This section includes information about IPAM configurations and examples: 

l IPAM introduction on page 479 

l Advanced configurations on page 484 

l Configuration examples on page 487 

l Diagnostics on page 496 

# IPAM introduction

IPAM is available locally on the FortiGate and is disabled by default. When enabled, FortiGate manages IP pools, assign addresses to interfaces, and configure DHCP settings automatically. This reduces manual configuration and ensures efficient use of IP resources. A standalone FortiGate, or a Fabric root in the Security Fabric, can act as the IPAM server. 

This section includes information about configuring and using IPAM: 

l Configuring IPAM on page 479 

l Default IPAM configuration after a factory reset on page 482 

l Using IPAM on page 483 

# Configuring IPAM

IPAM can be configured on the Network $>$ IPAM page using the IPAM Settings, IPAM Rules, IPAM Interfaces, and IPAM Subnets tabs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/0ce34dc2e7dd4845488413073b5099a066d2ba66455d111da57993b9a5b3df4e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/6dbea5a601a837b19fa77b039edebbdcf10abdfbf0f2a4a4886ada4965a9cb38.jpg)


IPAM Interfaces, IPAM Rules, and IPAM Subnets can only be viewed or configured from the root FortiGate in a Security Fabric or from a standalone FortiGate. Additionally, IPAM Settings can only be enabled or disabled from the root FortiGate in a Security Fabric or from a standalone FortiGate. 

# To configure IPAM settings in the GUI:

1. Go to Network $>$ IPAM and select the IPAM Settings tab. 

2. Enable or disable the following settings: 

l Status 

l Auto-resolve conflicts 

l Require subnet size match 

l Interfaces with LAN role 

l FortiAP SSIDs 

l FortiExtender LAN extensions 

3. Click OK. 

Once IPAM is enabled, users should be able to configure additional IPAM settings, such as subnets and rules. 

# To configure IPAM subnets in the GUI:

1. Go to Network > IPAM and select the IPAM Subnets tab. 

2. Set Subnets to the subnet IP address and netmask. Click the plus field to add more subnets. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/9ea38a8184be49d82a5af2baf2269cf17e2aa1c1b1591e4af692cfeb12060c1e.jpg)


For the IPAM pool subnet, only class A or class B subnet can be configured. 

3. Set Excluded subnets to the IP address and netmask of subnets that will be excluded. These subnets will not be assigned by private IP assignment. Click the plus field to add more. 

4. Click OK. A chart is displayed showing free space and IP address overlap between IPAM-Managed and unallocated, Allocated by IPAM, Manually Configured, DHCP Clients, and Reserved IP addresses. Once subnets are added, they are automatically included in the implicit IPAM rule called Implicit Rule. This rule encompasses all subnets with the role set to ANY and DHCP disabled. The Implicit Rule cannot be edited or deleted. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/f9a90881af84d2bb0602214d35b140e562076d7b0b70b7cd2c3a1538d5550d2c.jpg)


# To configure IPAM rules in the GUI:

1. Go to Network $>$ IPAM and select the IPAM Rules tab. 

2. Click Create New and configure the settings: 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>Name</td><td>Set a name.</td></tr><tr><td>Description</td><td>Set a description.</td></tr><tr><td>FortiGates</td><td>Set the serial number or wildcard of a FortiGate to match. Click the plus field to add more FortiGates.</td></tr><tr><td>Role</td><td>Set the role of the interface to match.</td></tr><tr><td>Interfaces</td><td>Set the name or wildcard of an interface to match. Click the plus field to add more interfaces.</td></tr><tr><td>DHCP</td><td>Enabling this option will enable DHCP server on the matching interfaces.
Disabling this option will ignore the current DHCP server settings for the interfaces.</td></tr><tr><td>Pools</td><td>Click the plus field to add one or more subnets.</td></tr></table>

# 3. Click OK.

# To configure IPAM settings in the CLI:

```tcl
config system ipam   
set status {enable | disable}   
set automatic-conflict-resolution {enable | disable}   
set manage-lan-addresses {enable | disable}   
set manage-lan-extension-addresses {enable | disable}   
set manage-ssid-addresses {enable | disable}   
set require-subnet-match {enable | disable}   
config pools edit <pool_name> set subnet <IP address/netmask> config exclude edit <ID> set exclude-subnet <IP address/netmask> next end next end config rules edit <rule_name> set device <name1> <name2> ... set interface <name1> <name2> ... set role {any | lan | wan | dmz | undefined} set dhcp {enable | disable} set pool <pool_name> 
```

```txt
next end end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>status {enable | disable}</td><td>Enable/disable IP address management services.</td></tr><tr><td>automatic-conflict-resolution {enable | disable}</td><td>Enable/disable automatic conflict resolution.
When automatic-conflict-resolution is enabled, IPAM will periodically check and validate the addresses of all interfaces. In case of any conflicts, IPAM will automatically attempt to obtain a new address for the affected interface managed by IPAM, ensuring no address duplication.</td></tr><tr><td>manage-lan-addresses {enable | disable]*</td><td>Enable/disable default management of LAN interface addresses.</td></tr><tr><td>manage-lan-extension-addresses {enable | disable]*</td><td>Enable/disable default management of FortiExtender LAN extension interface addresses.</td></tr><tr><td>manage-ssid-addresses {enable | disable]*</td><td>Enable/disable default management of FortiAP SSID addresses.</td></tr><tr><td>require-subnet-match {enable | disable}</td><td>Enable/disable reassignment of subnets to make requested and actual sizes match.</td></tr><tr><td>config pools</td><td>Set the subnet for the IP pool. Optionally, set the exclude-subnet for the exclude IP pool.</td></tr><tr><td>config rules</td><td>Set the device, interface, role, dhcp, and IP pool for IPAM rules.</td></tr></table>


* See IPAM manage options on page 484 for more information about the manage options. 


# Default IPAM configuration after a factory reset

After performing a factory reset, enabled IPAM status will auto-generate two subnets. These subnets can be modified and deleted. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/2696cae18d01fbb64c86228ebe2f53e4ea51002d93438d98806f0e681f4ad0fa.jpg)


Additionally, two IPAM Rules will be automatically generated: one named role-lan for the subnet 192.168.0.0/255.255.0.0 with the role set to LAN and DHCP enabled, and another called Implicit Rule that includes both subnets with the role set to ANY and DHCP disabled. The Implicit Rule cannot be modified or deleted. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/548fc179e73d4ec294ed8f4d7097d4cbe5695e733624a97381fdb18bd4253e8d.jpg)


# Using IPAM

Interfaces configured for IPAM receive an address from the IPAM server's address/subnet pool. DHCP Server can be enabled using IPAM Rules, and the address range is populated by IPAM. Users can customize the address pool subnet and the size of a subnet that an interface can request. 

Interfaces with a LAN role, wireless network interfaces (vap-switch type), and FortiExtender LAN extension interfaces (lan-extension type) can receive an IP address from an IPAM server without any additional configuration at the interface level. See IPAM manage options on page 484 for more information 

IPAM detects and resolves any IP conflicts that may occur on the interfaces that it manages. Users have the option to manually edit the interface or reallocate the IP. See IPAM automatic conflict resolution on page 485 for more information. 

# To configure an interface to receive an IP address through IPAM in the GUI:

1. On the FortiGate, go to Network $>$ Interfaces and edit the required port. 

2. Set Role to match the Role option set in the IPAM Rules. 

3. For Addressing Mode, select IPAM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/b0b783bb83bea4988948dcb7442d76baa63a6989491531be6315cc22b1976943.jpg)


When the Addressing mode for an interface with a LAN role is set to IPAM, an additional option appears: When to use IPAM. This option is set to Always if the Interfaces with LAN role option under IPAM Settings is disabled, or to Inherit IPAM auto-manage settings option if Interfaces with LAN role is enabled. See IPAM manage options on page 484 for more information. 

4. For Network size, select the subnet as per your network requirements. 

5. Click OK to save the settings. 

# To configure an interface to receive an IP address through IPAM in the CLI:

```txt
config system interface  
edit <interface>  
set ip-managed-by-fortiipam  
set managed-subnetwork-size {4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 | 16384 | 32768 | 65536}  
next  
end 
```

# Advanced configurations

This section includes the following: 

l IPAM manage options on page 484 

l IPAM automatic conflict resolution on page 485 

l IPAM conflict markers on page 486 

# IPAM manage options

Interfaces with a LAN role, wireless network interfaces (vap-switch type), and FortiExtender LAN extension interfaces (lan-extension type) can also receive an IP address from an IPAM server without any additional configuration at the interface level. 

See Interfaces on page 199 for more information. 

When a manage option is enabled, any interface that meets the specified criteria will automatically receive an IP address from IPAM. However, if this option is disabled, interfaces that meet the criteria will not be configured by IPAM. All manage options are disabled by default. The central FortiIPAM configuration can be overridden at the interface level. 

# To configure IPAM manage options in the GUI:

1. Go to Network $>$ IPAM and select the IPAM Settings tab. 

2. Configure the following settings: 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>Interfaces with LAN role</td><td>Enable/disable LAN interface address management by default.</td></tr><tr><td>FortiAP SSDs</td><td>Enable/disable FortiAP SSD address management by default.</td></tr><tr><td>FortiExtender LAN extensions</td><td>Enable/disable FortiExtender LAN extension interface address management by default.</td></tr></table>

# 3. Click OK.

# To configure IPAM manage options in the CLI:

```tcl
config system ipam
    set manage-lan-addresses {enable | disable}
    set manage-lan-extension-addresses {enable | disable}
    set manage-ssid-addresses {enable | disable}
end 
```

# To override the central FortiIPAM configuration at the interface level:

```txt
config system interface edit <name> set ip-managed-by-fortiipam {enable | disable | inherit-global} next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/3ab7d006d91a6b9d9ee52542515382d4a31b397f79fdfd1ae8ad342a6bc45935.jpg)


The default setting is to inherit from the global configuration (inherit-global) through the relevant manage option under config system ipam. 

See Example 2: IPAM with automatically managed interfaces on page 493. 

# IPAM automatic conflict resolution

IPAM can detect and resolve any IP conflicts that may occur on the interfaces that it manages. 

When automatic-conflict-resolution is enabled, IPAM will periodically check and validate the addresses of all interfaces. In case of any conflicts, IPAM will automatically attempt to obtain a new address for the affected interface managed by IPAM, ensuring no address duplication. Additionally, it also prevent conflicts when new FortiGates join the Security Fabric. 

# To configure automatic conflict resolution in the GUI:

1. Go to Network $>$ IPAM and select the IPAM Settings tab. 

2. Enable Auto-resolve conflicts. 

3. Click OK. 

# To configure automatic conflict resolution in the CLI:

```txt
config system ipam set automatic-conflict-resolution enable end 
```

When automatic-conflict-resolution is disabled, the conflicts do no resolve automatically. 

# To resolve conflicts in the GUI for IP addresses allocated by IPAM:

1. Go to Network $>$ IPAM and select the IPAM Interfaces tab. 

2. Hover your mouse over the conflict marker and select Reallocate IP to manually reallocate the IP address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/fb20efd942ce37b21d12cca9fa9b187e9f35c48c08a90e43d96c9bce24065c0d.jpg)


See Example 3: IPAM with auto-resolve conflicts on page 494. 

# IPAM conflict markers

The IPAM Interfaces tab displays conflict markers when there are IP pool IP address conflicts with manually configured IP addresses. Administrators can use the Edit Interface dialog to manually resolve the conflict. 

# To resolve conflicts in the GUI:

1. Go to Network > IPAM and select the IPAM Interfaces tab. 

2. Hover your mouse over the conflict marker. The conflict marker information is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/85911c5e07f8b06086e5b276efe7dc3ea80b918cb64775a52c096d4f963e264a.jpg)


3. Click Edit Interface. The Edit Interface pane opens. 

4. Enter a new IP address and netmask in the IP/Netmask field. 

5. Click OK. 

# Configuration examples

This section includes the following examples: 

l Example 1: IPAM in a Security Fabric setup on page 487 

l Example 2: IPAM with automatically managed interfaces on page 493 

l Example 3: IPAM with auto-resolve conflicts on page 494 

# Example 1: IPAM in a Security Fabric setup

In this example, FGT_A is the Security Fabric root with IPAM enabled. FGT_B and FGT_C are downstream Fabric devices and retrieve IPAM information from FGT_A. 

The Fabric interface on all FortiGates is port2. FGT_A acts as the DHCP server, and FGT_B acts as the DHCP client. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/0d5f6dc972e91ab1c014231f319dfbc920e3838f9f7eaa0489f3a95e19bfe7fc.jpg)


# General configuration steps

This section breaks down the configuration for this example into smaller procedures: 

1. Configure the root FortiGate unit: 

a. Configure the IPAM Settings. 

b. Configure the IPAM Subnets. 

c. Configure the IPAM Rules. 

d. Assign an IP address using the IPAM. 

2. Configure the downstream FortiGate units: 

a. Configure FGT_B and FGT_C to receive an IP address using the IPAM. 

b. Configure FGT_B to receive an IP address using the DHCP. 

3. Verify IPAM allocations and DHCP clients. 

# Configuring IPAM in the GUI

Use the following steps to configure the example configuration in the GUI. 

# To configure the root FortiGate (FGT_A):

1. Configure the IPAM settings: 

a. Go to Network $>$ IPAM and select the IPAM Settings tab. 

b. Set Status to Enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/3a4fcbccff191cf925a5b77890c96f15dbb131644bb9b0ecc72e42ad95f0f39d.jpg)


c. Click OK. 

2. Configure the IPAM subnets: 

a. Go to Network $>$ IPAM and select the IPAM Subnets tab. 

b. Configure subnet 172.31.0.0/16 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/57473fb424a0230d96a5db897728ca12572dfda0bcd5ef6d01b349ed0e34a46c.jpg)


c. Click OK. 

3. Configure the IPAM rules: 

a. Go to Network > IPAM and select the IPAM Rules tab. 

b. Click Create New and configure the settings: 

<table><tr><td>Option</td><td>Value</td></tr><tr><td>Name</td><td>IPAM</td></tr><tr><td>Description</td><td>Optional</td></tr><tr><td>FortiGates</td><td>*</td></tr><tr><td>Role</td><td>Any</td></tr><tr><td>Interfaces</td><td>*</td></tr><tr><td>DHCP</td><td>Enabled</td></tr><tr><td>Pools</td><td>172.31.0.0/255.255.0.0</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/adba253c241e29a9a8b0f7b148423030590f494ed7cc8e902c725bf5ccff180b.jpg)


c. Click OK. 

4. Assign an IP address using the IPAM: 

a. Go to Network $>$ Interfaces and edit port3. 

b. Set Addressing Mode to IPAM 

c. Leave Network size as the default subnet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/afe449e38447960900cfd39f62374348093b0b798ab32ca5f7bcd95908d0cea5.jpg)


d. Click OK. 

Since IPAM is managing a 172.31.0.0/16 network, the IP/Netmask field in the Address section is automatically assigned a class C IP by IPAM. The Address range and Netmask fields in the DHCP Server section have also been automatically configured by IPAM. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/f1995f87881febd49225fab1410ccda77389290b98edb9a32d1f32f4e6cd911c.jpg)


# To configure the downstream FortiGate units:

1. Configure FGT_B and FGT_C to receive an IP address using the IPAM: 

a. Log in to FGT_B and set the Addressing Mode of port4 to IPAM. The subnet assigned from the pool on the root is 172.31.1.254/24. 

b. Log in to FG_C and set the Addressing Mode of port4 to IPAM. The subnet assigned from the pool on the root is 172.31.2.254/24. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/e3c6b454c3ab499660d428b6fd23b2d2ac22029dbd1ace0148c2a83a475f9eaa.jpg)


Any interface on a downstream FortiGate can be managed by the IPAM server. The interface does not have to be directly connected to the Fabric root FortiGate. 

2. Configure FGT_B to receive an IP address using the DHCP: 

a. Log in to FGT_B and set the Addressing Mode of port3 to DHCP. 

b. Click OK. 

The IP assigned from the DHCP pool on the root is 172.31.0.1/24. 

# To verify IPAM allocations and DHCP clients:

Log in to FGT_A, go to Network $>$ IPAM and select the IPAM Interfaces tab to view the IP addresses allocated by IPAM (port3, port4, and port4) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/656ac5d2d29d6cfaf584d51bfc69fa0b959ffaa8ffaab2300d084eeead293364.jpg)


FGT_B, port3 is a DHCP client and the DHCP server interface (FGT_A port3) is managed by IPAM, so it is displayed in the DHCP Clients section: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/b1fc6acfbcf200476e5f15675353d7bea15d792f63583602fc2f06d9a955250d.jpg)


# Configuring IPAM in the CLI

Use the following steps to configure the example configuration in the CLI. 

# To configure the root FortiGate (FGT_A):

Enable IPAM and configure IPAM subnets and rules: 

```txt
config system ipam  
set status enable  
config pools  
edit "1"  
set subnet 172.31.0.0 255.255.0.0  
next  
end  
config rules  
edit "IPAM"  
set device "*")  
set interface"*"  
set pool "1"  
set dhcp enable  
next  
end  
end 
```

# To configure the downstream FortiGate units:

1. On both the FGT_B and FGT_C, receive an IP address using the IPAM: 

```txt
config system interface edit "port4" set ip-managed-by-fortiipam enable next end 
```

2. On FGT_B, receive an IP address using the DHCP: 

```txt
config system interface edit "port3" set mode dhcp next end 
```

# To verify IPAM allocations and DHCP clients:

```txt
# diagnose sys ipam list entries  
Entries: (sn, vdom, interface, subnet/mask, conflict)  
IPAM Entries:  
FGVMSLTM25016113 root port3 172.31.0.254/24  
FGVMSLTM25016114 root port4 172.31.1.254/24  
FGVMSLTM25016115 root port4 172.31.2.254/24  
Static Entries:  
FGVMSLTM25016113 root forti-link 10.255.1.1/24 C  
FGVMSLTM25016113 root port1 172.16.200.1/24 C  
DHCP Entries:  
FGVMSLTM25016114 root port3 172.31.0.1/24 
```

# Example 2: IPAM with automatically managed interfaces

In this example, the FortiGate serves as the Security Fabric root and has two interfaces: test-ssid (vapswitch type) and FG019TM22004646 (lan-extension type). Currently, neither interface has an IP address assigned to it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/776102f2f97179400730d3d86f92526fe8c42ba306f85b6fe312d1cce08e0f82.jpg)


# To configure IPAM on the root FortiGate:

1. Go to Network > IPAM and select the IPAM Settings tab. 

2. Enable the Status, Interfaces with LAN role, FortiAP SSIDs, and FortiExtender LAN extensions settings. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/38eb24db9193fd7a67eca88afb70e85524e11d835bc076eae3e14f6cf13eba55.jpg)


IPAM is disabled by default, so all these options are disabled by default. Each option must be activated individually to function, and they do not depend on one another. 

3. Click OK. 

After enabling IPAM on the root FortiGate with the specified settings, FortiGates that are part of the Security Fabric and have an interface set to either the LAN role, vap-switch type, or lan-extension type will automatically receive an IP assignment from the IPAM server without requiring any additional configuration at the interface level. 

4. Verify the list of IPAM entries: 

```txt
diagnose sys ipam list entries   
Entries: (sn, vdom, interface, subnet/mask, conflict)   
IPAM Entries: FGVM08TM22004645 root FG019TM22004646 192.168.4.254/24 FGVM08TM22004645 root test-ssid 192.168.2.254/24 
```

When a downstream FortiGate joins the Security Fabric, port8 is set to a LAN role with no IP address assigned. The IPAM server assigns an IP to port8 of the downstream FortiGate since its role was set to LAN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/fb851d8bffaa2661a8f08d1e862842bb5934f8ca59c1397861d276370a529a0a.jpg)


5. Verify the list of IPAM entries in the CLI: 

```txt
diagnose sys ipam list entries   
Entries: (sn, vdom, interface, subnet/mask, conflict) IPAM Entries: FGVM08TM22004645 root FG019TM22004646 192.168.4.254/24 FGVM08TM22004645 root test-ssid 192.168.2.254/24 FGVM08TM22004647 root port8 192.168.3.254/24 
```

# Example 3: IPAM with auto-resolve conflicts

In this example, the FortiGate serves as the Security Fabric root with IPAM and Auto-resolve conflicts enabled and has two interfaces: test-ssid (vap-switch type) and FG019TM22004646 (lan-extension type) managed by IPAM. When a downstream FortiGate joins the Security Fabric, the port7 interface is configured with a static IP (192.168.4.254/24). It is observed that the FG019TM22004646 interface of the root FortiGate conflicts with port7 of the downstream FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/c704cf195da29dae20b461554e3326cfbdcd7122dbdb77d2d4e79e2d145d707d.jpg)


# To configure Auto-resolve conflicts on the root FortiGate:

1. Go to Network > IPAM and select the IPAM Settings tab. 

2. Enable Auto-resolve conflicts. 

3. Click OK. 

# To verify the IP address conflict resolution:

1. On the root FortiGate, go to Network $>$ IPAM and select the IPAM Interfaces tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/9da654f704f3246de85c19e34becbc0065d73955194c6d04e85d60c3c4264a86.jpg)


There is a conflict marker (warning icon) beside the IP address of FG019TM22004646 due to a conflict between the IPAM-assigned interface FG019TM22004646 of the root FortiGate and the manually configured interface of the downstream FortiGate. 

2. Verify the list of IPAM entries in the CLI: 

```txt
diagnose sys ipam list entries   
Entries: (sn, vdom, interface, subnet/mask, conflict) IPAM Entries: FGVM08TM22004645 root test-ssid 192.168.2.254/24 FGVM08TM22004647 root port8 192.168.3.254/24 FGVM08TM22004645 root FG019TM22004646 192.168.4.254/24 C 
```

3. After some time, since Auto-resolve conflicts is enabled in the IPAM settings, the conflict is resolved automatically. 

FG019TM22004646 has been assigned a new IP address of 192.168.1.254/24. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/af36ab47f4f538789d567b0895ad1502126b1cdf00906d9af0f3177d2e3e266c.jpg)


4. Verify the list of IPAM entries in the CLI: 

```txt
diagnose sys ipam list entries   
Entries: (sn, vdom, interface, subnet/mask, conflict) IPAM Entries: FGVM08TM22004645 root FG019TM22004646 192.168.1.254/24 FGVM08TM22004645 root test-ssid 192.168.2.254/24 FGVM08TM22004647 root port8 192.168.3.254/24 
```

# Diagnostics

Use the following commands to view IPAM related diagnostics. 

To view the largest available subnet size: 

```txt
diagnose sys ipam largest-available-subnet Largest available subnet is a /17. 
```

# To verify IPAM allocation information:

```txt
# diagnose sys ipam list entries
IPAM Entries: (sn, vdom, interface, subnet/mask, flag)
F140EP4Q1700000 root port4 172.31.2.1/24 0
FG5H1E5818900001 root port3 172.31.0.1/24 0
FG5H1E5818900002 root port4 172.31.1.1/24 0
FG5H1E5818900003 root port3 172.31.0.2/24 1 
```

# To verify the available subnets:

```txt
diagnose sys ipam list free-subnets IPAM free subnets: (subset/mask) 172.31.3.0/24 172.31.4.0/22 172.31.8.0/21 172.31.16.0/20 172.31.32.0/19 172.31.64.0/18 172.31.128.0/17 
```

# To remove a device from IPAM in the Security Fabric:

```txt
diagnose sys ipam delete device F140EP4Q17000000  
Successfully removed device F140EP4Q17000000 from ipam 
```

# To review IPAM statistics with SNMP:

Use the snmpwalk command to retrieve diagnostic statistics for IP pools, including allocated addresses, total available addresses, and usage percentages, using the IPAM OID branch (1.3.6.1.4.1.12356.101.32). 

```batch
snmpwalk -v2c -c <community_string> <IP_address> 1.3.6.1.4.1.12356.101.32  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.1.0 = INTEGER: 17  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.2.0 = INTEGER: 6336  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.3.0 = INTEGER: 1536  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.4.0 = INTEGER: 7872  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.5.0 = INTEGER: 262144  
FORTINET-FORTIGATE-MIB::fnFortiGateMib.32.1.6.0 = INTEGER: 3 
```

<table><tr><td>OID Suffix</td><td>Description</td></tr><tr><td>.32.1.1</td><td>Largest Subnet Available.</td></tr><tr><td>.32.1.2</td><td>Number of IPAM allocated IP addresses.</td></tr><tr><td>.32.1.3</td><td>Number of manually allocated IP addresses.</td></tr><tr><td>.32.1.4</td><td>Sum of IPAM and manually allocated IP addresses.</td></tr><tr><td>.32.1.5</td><td>Total number of IP addresses in IPAM pools.</td></tr><tr><td>.32.1.6</td><td>Percentage of IP addresses used from IPAM pools.</td></tr></table>

# DHCP servers and relays

A DHCP server dynamically assigns IP addresses to hosts on the network connected to the interface. The host computers must be configured to obtain their IP addresses using DHCP. You can configure one or more DHCP servers on any FortiGate interface. 

A DHCP server can be in server or relay mode. In server mode, you can define up to ten address ranges to assign addresses from, and options such as the default gateway, DNS server, lease time, and other advanced settings. In relay mode, the interface forwards DHCP requests from DHCP clients to an external DHCP server and returns the responses to the DHCP clients. The DHCP server must have appropriate routing so that its response packets to the DHCP clients arrive at the unit. 

If an interface is connected to multiple networks through routers, you can add a DHCP server for each network. The IP range of each DHCP server must match the network address range. The routers must be configured for DHCP relay. 

# Default DHCP server for entry-level FortiGates

On entry-level FortiGates, a DHCP server is configured on the internal interface, by default, with the following values: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Address Range</td><td>192.168.1.110 to 192.168.1.210</td></tr><tr><td>Netmask</td><td>255.255.255.0</td></tr><tr><td>Default Gateway</td><td>192.168.1.99</td></tr><tr><td>Lease Time</td><td>7 days</td></tr><tr><td>DNS Server 1</td><td>192.168.1.99</td></tr></table>

These settings are appropriate for the default internal interface IP address of 192.168.1.99. If you change this address to a different network, you need to change the DHCP server settings to match. 

l Basic configuration on page 498 

l DHCP options on page 502 

l DHCP addressing mode on an interface on page 510 

l VCI pattern matching for DHCP assignment on page 513 

l DHCP shared subnet on page 515 

l Multiple DHCP relay servers on page 517 

l DHCP smart relay on interfaces with a secondary IP on page 518 

l FortiGate DHCP works with DDNS to allow FQDN connectivity to leased IP addresses on page 521 

# Basic configuration

The following contains information on basic configurations. 

# Configure a DHCP server on an interface

A DHCP server can be configured on an interface in the GUI from Network $>$ Interfaces. 

# To configure a DHCP server in the GUI:

1. Go to Network $>$ Interfaces. 

2. Edit an interface. 

3. Enable the DHCP Server option and configure the settings. 

4. Click OK. 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>Address Range</td><td>By default, the FortiGate unit assigns an address range based on the address of the interface for the complete scope of the address.
For example, if the interface address is 172.20.120.230, the default range created is 172.20.120.231 to 172.20.120.254.
Select the range and select Edit to adjust the range or select Create New to add a different range.</td></tr><tr><td>Netmask</td><td>Enter the netmask of the addresses that the DHCP server assigns.</td></tr><tr><td>Default Gateway</td><td>Select this to use either Same as Interface IP or select Specify and enter the IP address of the default gateway that the DHCP server assigns to DHCP clients.</td></tr><tr><td>DNS Server</td><td>Select this to use Same as system DNS, Same as Interface IP or select Specify and enter the IP address of the DNS server.</td></tr><tr><td>Mode</td><td>Select the type of DHCP server FortiGate will be. By default, it is a Server.
Select Relay if needed. When Relay is selected, the above configuration is replaced by a field to enter the DHCP Server IP address.</td></tr><tr><td>DHCP Server IP</td><td>This appears only when Mode is Relay. Enter the IP address of the DHCP server where FortiGate obtains the requested IP address.</td></tr><tr><td>Type</td><td>Select this to use the DHCP in Regular or IPsec mode.</td></tr><tr><td>Additional DHCP Options</td><td>Use this to create new DHCP options.</td></tr><tr><td>Add from DHCP Client List</td><td>If the client is currently connected and using an IP address from the DHCP server, you can select this option to select the client from the list.</td></tr></table>

# To configure a DHCP server in the CLI:

```txt
config system dhcp server  
edit 1  
set dns-service default  
set default-gateway 192.168.1.2  
set netmask 255.255.255.0  
set interface "port1"  
config ip-range  
edit 1  
set start-ip 192.168.1.1  
set end-ip 192.168.1.1  
next  
edit 2  
set start-ip 192.168.1.3  
set end-ip 192.168.1.254  
next  
end  
settimezone-option default  
set tftp-server "172.16.1.2"  
next  
end 
```

# Configure a DHCP relay on an interface

# To configure a DHCP relay in the GUI:

1. Go to Network $>$ Interfaces. 

2. Edit an interface. 

3. Expand the Advanced section and set Mode to Relay. 

4. Enter the DHCP Server IP. 

5. Click OK. 

# To configure a DHCP relay in the CLI:

1. Configure the interface, making sure to configure set dhcp-relay-ip: 

```txt
config system interface  
edit "port2"  
set vdom "root"  
set dhcp-relay-service enable  
set ip 10.1.1.5 255.255.255.0  
set allowaccess ping https ssh fabric  
set type physical  
set snmp-index 4  
set dhcp-relay-ip "192.168.20.10"  
next  
end 
```

# Configure a DHCP server and relay on an interface

A FortiGate interface can be configured to work in DHCP server mode to lease out addresses, and at the same time relay the DHCP packets to another device, such as a FortiNAC to perform device profiling. 

The DHCP message to be forwarded to the relay server under the following conditions: 

l dhcp-relay-request-all-server is enabled 

l Message type is either DHCPDISCOVER or DHCPINFORM 

l Client IP address in client message is 0 

l Server ID is NULL in the client message 

l Server address is a broadcast address (255.255.255.255) 

l Server address is 0 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/c13ddd2e255e0fb648017f79f62dfefda2fc0a29258dffe786a471982c2b7866.jpg)


Configuring a DHCP server and relay on the same interface is currently only supported in the CLI. 

# To configure a DHCP server and relay in the CLI:

1. Configure the interface: 

```txt
config system interface
edit "port2"
set vdom "root"
set dhcp-relay-service enable
set ip 10.1.1.5 255.255.255.0
set allowaccess ping https ssh fabric
set type physical
set snmp-index 4
set dhcp-relay-ip "192.168.20.10"
set dhcp-relay-request-all-server enable 
```

```txt
next end 
```

2. Configure the DHCP server settings: 

```txt
config system dhcp server  
edit 17  
set status enable  
set dns-service default  
set default-gateway 10.1.1.5  
set netmask 255.255.255.0  
set interface "port2"  
config ip-range  
edit 1  
set start-ip 10.1.1.6  
set end-ip 10.1.1.254  
next  
end  
next  
end 
```

# Excluding addresses in DHCP

If you have a large address range for the DHCP server, you can block a range of addresses that will not be included in the available addresses for the connecting users using the config exclude-range subcommand. 

# To exclude addresses in DHCP:

```txt
config system dhcp server  
edit <id>  
    config exclude-range  
    edit <sequence_number>  
    set start-ip <address>  
    set end-ip <address>  
    next  
    end  
    next  
end 
```

# Viewing information about DHCP server connections

To view information about DHCP server connections, go to Dashboard $>$ Network and expand the DHCP monitor widget. On this page, you can also add IP addresses to the reserved IP address list. 

# DHCP options

When adding a DHCP server, you can include DHCP options. The DHCP options are BOOTP vendor information fields that provide additional vendor-independent configuration parameters to manage the DHCP server. For example, you might need to configure a FortiGate DHCP server that gives out a separate option as well as an IP address, such as an environment that needs to support PXE boot with Windows images. The Option code is specific to the application. The documentation for the application indicates the values to use. The Option code is a value between 1 and 255. 

For detailed information about DHCP options, see RFC 2132, DHCP Options and BOOTP Vendor Extensions. 

The FortiOS DHCP server supports up to a maximum of 30 options per DHCP server. These optional fields can be set in either the GUI or CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/5c761dc8db4c5836bfa612d1e44e4be4470ce1dc78b3b478b956387ff8f2205f.jpg)


DHCP server options are not available in transparent mode. 

The DHCP options include: 

l Common DHCP options on page 502 

l Additional DHCP options on page 505 

l IP address assignment with relay agent information option on page 507 

# Common DHCP options

All FortiGate models come with predefined DHCP options. These DHCP options are widely used and required in most scenarios. The following DHCP options can be set straight from the DHCP server section of the Edit Interface dialog: 

<table><tr><td>Option Code</td><td>Option Name</td><td>Purpose</td></tr><tr><td>*1</td><td>Netmask</td><td>Assign subnet mask to the DHCP client.</td></tr><tr><td>*3</td><td>Default Gateway</td><td>Assign default gateway to the DHCP client.</td></tr><tr><td>6</td><td>DNS server</td><td>Assign DNS server to the DHCP client.</td></tr><tr><td>42</td><td>NTP server</td><td>Assign NTP server to the DHCP client.</td></tr><tr><td>*51</td><td>Lease time</td><td>Lease time for the DHCP client.</td></tr><tr><td>138</td><td>Wireless controllers</td><td>Assign CAPWAP Access Controller addresses to the DHCP client.</td></tr><tr><td>150</td><td>TFTP server(s)</td><td>Assign TFTP server to the DHCP client.</td></tr></table>

The parameter marked with an asterisk $( ^ { * } )$ are mandatory and must be filled in. 

# Configuring the lease time

This configuration implements DHCP option code 51. The global lease time (measured in seconds, 300 - 864000) determines the length of time an IP address remains assigned to a client. Once the lease expires, the address is released for allocation to the next client that requests an IP address. 

# To configure the global lease time:

```txt
config system dhcp server edit <id> set interface <interface> set netmask <netmask> set lease-time <integer> next end 
```

The default lease time is seven days (604800 seconds). To have an unlimited lease time, set the value to zero. 

The lease time can also be configured in the GUI in the Lease time field within the DHCP server section of the Edit Interface dialog. 

# Configuring the lease time for IP ranges

The lease time can be also be configured for an IP range. Measured in seconds, the range is similar to the global lease time (300 - 864000), but the default value is zero (0). If the default (0) is used for an IP range, it applies the global DHCP server lease time value. 

# To configure the lease time for an IP range:

```txt
config system dhcp server  
edit <id>  
    config ip-range  
    edit <id>  
    set lease-time <integer>  
    next  
    end  
    next  
end 
```

This setting can only be configured in the CLI. 

# Customizing DHCP lease backup during power cycles

FortiOS allows customization of the backup interval of DHCP leases during power cycles using the dhcplease-backup-interval command. This provides enhanced control and flexibility, ensuring lease preservation during events like outages or reboots. After a power cycle, expired IP addresses are released from the lease list and unexpired IP addresses are retained. 

The backup interval can be set between 10 and 3600 seconds, with the default value being 60. 

```txt
config system global set dhcp-lease-backup-interval <integer> end 
```

# Breaking an address lease

If you need to end an IP address lease, you can break the lease. This is useful if you have limited addresses and longer lease times when some leases are no longer necessary, for example, with corporate visitors. 

# To break a lease:

```txt
execute dhcp lease-clear <ip_address> 
```

To break a lease for all IP addresses for the DHCP servers in the current VDOM: 

```txt
execute dhcp lease-clear all 
```

# Configuring NTP servers

This configuration implements DHCP option code 42. NTP server can be used by the client to synchronize their time which is very important as for many features to work, including scheduling, logging, and SSLdependent features, the FortiOS system time must be accurate. This option specifies a list of the NTP servers available to the client by IP address. 

# To configure NTP servers:

```txt
config system dhcp server edit 2 setntp-service {local | default | specify} setntp-server1<class_ip> setntp-server2<class_ip> setntp-server3<class_ip> next end 
```

NTP servers can also be configured in the GUI in the NTP server field within the DHCP server $>$ Advanced section of the Edit Interface dialog. 

```txt
ntp-service {local | default | specify} 
```

Set the option for assigning NTP servers to DHCP clients: 

l local: the IP address of the interface that the DHCP server is added to becomes the client's NTP server IP address. 

l default: clients are assigned the FortiGate's configured NTP servers. 

l specify: specify up to three NTP servers in the DHCP server configuration. 

# Configuring TFTP servers

This configuration implements DHCP option code 150. TFTP server are used by VoIP phones to obtain the VoIP Configuration. You can configure multiple TFTP servers for a DHCP server. For example, you may want to configure a main TFTP server and a backup TFTP server. 

The tftp-server command allows you to configure the TFTP servers, using either their hostnames or IP addresses. Separate multiple server entries with spaces. 

# To configure TFTP servers:

```txt
config system dhcp server edit id> set interface <interface> set netmask <netmask> set tftp-server <hostname/IP address> <hostname/IP address> next end 
```

TFTP servers can also be configured in the GUI in the TFTP server(s) field within the DHCP server > Advanced section of the Edit Interface dialog. 

# Additional DHCP options

The FortiGate can be used to provide additional DHCP options that can be useful for different scenarios. 

A few of the options are explained below: 

l Option 82 on page 506 

l Option 77 on page 507 

# To configure the DHCP options in the GUI:

1. Go to Network $>$ Interfaces, click Create New or Edit the existing interface. 

2. Enable DHCP Server. 

3. Expand the Advanced section and select Create New under Additional DHCP options. 

4. Select a predefined Option code from the list or select Specify to enter a custom Option code. 

5. Configure the rest of the parameters as required and click OK to save the options. 

6. Click OK to save the setting. 

# To configure the DHCP options in the CLI:

```tcl
config system dhcp server  
edit <id>  
config options  
edit <integer>  
set code <integer>  
set type {hex | string | ip | fqdn}  
set value <string> 
```

```txt
next end next end 
```

<table><tr><td>Variable</td><td>Description</td></tr><tr><td>code &lt;integer&gt;</td><td>DHCP client option code (0 - 255, default = 0). See Dynamic Host Configuration Protocol (DHCP) and Bootstrap Protocol (BOOTP) Parameters for a list of possible options.</td></tr><tr><td>type {hex | string | ip | fqdn}</td><td>DHCP server option type (default = hex).</td></tr><tr><td>value &lt;string&gt;</td><td>DHCP server option value.</td></tr><tr><td>ip &lt;ip address&gt;</td><td>DHCP server option IP address. This option is only available when type is ip.</td></tr></table>

# Example

To configure option 252 with value http://192.168.1.1/wpad.dat: 

```txt
config system dhcp server  
edit <id>  
    config options  
    edit <id>  
    set code 252  
    set type hex  
    set value 687474703a2f2f3139322e3136382e312e312f777061642e646174  
    next  
    end  
    next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/7413f903f71c13ac467f49496bcb9577f2f23bd48ce25298da8f8e59934db16d.jpg)


In the example above, 687474703a2f2f3139322e3136382e312e312f777061642e646174 is the hexadecimal equivalent of the ASCII text http://192.168.1.1/wpad.dat. 

# Option 82

The DHCP relay agent information option (option 82 in RFC 3046) helps protect the FortiGate against attacks such as spoofing (forging) of IP addresses and MAC addresses, and DHCP IP address starvation. 

This option is disabled by default. However, when dhcp-relay-service is enabled, dhcp-relay-agentoption becomes enabled. 

# To configure the DHCP relay agent option:

```txt
config system interface  
edit <interface>  
set vdom root  
set dhcp-relay-service enable  
set dhcp-relay-ip <ip>  
set dhcp-relay-agent-option enable  
set vlanid <id>  
next  
end 
```

See IP address assignment with relay agent information option on page 507 for an example. 

# Option 77

This option can be used for User Class information (UCI) matching. When enabled, only DHCP requests with a matching UCI are served with the specified range. 

# To configure UCI matching:

```tcl
config system dhcp server  
edit <id>  
    config ip-range  
    edit <id>  
    set uci-match {enable | disable}  
    set uci-string <string>  
    next  
end  
config options  
    edit <id>  
    set uci-match {enable | disable}  
    set uci-string <string>  
    next  
end  
next 
```

uci-match {enable | disable} Enable/disable User Class information (UCI) matching for option 77. 

uci-string <string> Enter one or more UCI strings in quotation marks separated by spaces. 

# IP address assignment with relay agent information option

Option 82 (DHCP relay information option) helps protect the FortiGate against attacks such as spoofing (or forging) of IP and MAC addresses, and DHCP IP address starvation. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/53a707f0ceb64e84430db3ceabf6b9ffcde19a654a966cbf3d6bc808488313a8.jpg)


The following CLI variables are included in the config system dhcp server $>$ config reserved-address command: 

<table><tr><td>circuit-id-type {hex | string}</td><td>DHCP option type; hex or string (default).</td></tr><tr><td>circuit-id &lt;value&gt;</td><td>Option 82 circuit ID of the client that will get the reserved IP address. Format: vlan-mod-port
·vlan: VLAN ID (2 bytes)
·mod: 1 = snoop, 0 = relay (1 byte)
·port: port number (1 byte)</td></tr><tr><td>remote-id-type {hex | string}</td><td>DHCP option type; hex or string (default).</td></tr><tr><td>remote-id &lt;value&gt;</td><td>Option 82 remote ID of the client that will get the reserved IP address. Format: the MAC address of the client.</td></tr><tr><td>type {mac | option82}</td><td>The DHCP reserved address type; mac (default) or option82.</td></tr></table>

# To create an IP address assignment rule using option 82 in the GUI:

1. Go to Network $>$ Interfaces. 

2. Edit an existing port, or create a new one. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/f19b821505162a79ff36c01981b4d83004d2fa38b074b441586a12c8de5e3cbf.jpg)


The port Role must be LAN or Undefined. 

3. Enable DHCP Server. 

4. Configure the address ranges and other settings as needed. 

5. Click $^ +$ to expand the Advanced options. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/7b17c7d43a05131016968483e7d8885ddfb017bc5d8aaceb7a11fe8bcdae0ff5.jpg)


6. In the IP Address Assignment Rules table, click Create New. 

The Create New IP Address Assignment Rule pane opens. 

7. Configure the new rule: 

a. For the Type, select DHCP Relay Agent. 

b. Enter the Circuit ID and Remote ID. 

c. Enter the IP address that will be reserved. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/2667496c83ffe50508a32aa5021bd02ddf8fff4c1b52c5ca8287b6200cb9f4db.jpg)


8. Click OK. 

To create an IP address assignment rule using option 82 with the CLI: 

```txt
config system dhcp server  
edit 1  
set netmask 255.255.255.0  
set interface "port4"  
config ip-range 
```

```txt
edit 1 set start-ip 192.168.2.100 set end-ip 192.168.2.254 next   
end config reserved-address edit 1 set type option82 set ip 192.168.2.100 set circuit-id-type hex set circuit-id "00010102" set remote-id-type hex set remote-id "704ca5e477d6" next   
end   
next   
end 
```

# DHCP addressing mode on an interface

Any FortiGate interface can be configured to obtain an IP address dynamically using DHCP. If you configure DHCP on an interface on the FortiGate, the FortiGate automatically broadcasts a DHCP request from the interface. The interface is configured with the IP address, any DNS server addresses, and the default gateway address that the DHCP server provides. 

# Configuring an Interface as a DHCP Client

You can configure interface as a DHCP client. 

# To configure an interface as a DHCP client in the GUI:

1. Go to Network $>$ Interfaces. 

2. Edit an interface. 

3. Select the DHCP option in the Addressing mode. 

4. Configure the rest of the setting as required. 

5. Click OK. 

The following table describes the DHCP status information when DHCP is configured for an interface. 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>Status</td><td>Displays DHCP status messages as the interface connects to the DHCP server and gets addressing information.Status can be one of the following values:· Initializing: No activity.· Connecting: Interface attempts to connect to the DHCP server.· Connected: Interface retrieves an IP address, netmask, and other</td></tr><tr><td></td><td>settings from the DHCP server.
·Failed: Interface was unable to retrieve an IP address and other settings from the DHCP server.</td></tr><tr><td>Obtained IP/Netmask</td><td>The IP address and netmask leased from the DHCP server. This is only displayed if the Status is Connected.</td></tr><tr><td>Renew</td><td>Select this to renew the DHCP license for this interface. This is only displayed if the Status is Connected.</td></tr><tr><td>Expiry Date</td><td>The time and date when the leased IP address and netmask is no longer valid for the interface. The IP address is returned to the pool to be allocated to the next user request for an IP address. This is only displayed if the Status is Connected.</td></tr><tr><td>Default Gateway</td><td>The IP address of the gateway defined by the DHCP server. This is displayed only if the Status is Connected, and if Retrieve default gateway from server is enabled.</td></tr><tr><td>Acquired DNS</td><td>The DNS server IP defined by the DHCP server. This is displayed only if the Status is Connected.</td></tr><tr><td>Retrieve default gateway from server</td><td>Enable this to retrieve a default gateway IP address from the DHCP server. The default gateway is added to the static routing table.</td></tr><tr><td>Distance</td><td>Enter the administrative distance for the default gateway retrieved from the DHCP server. The administrative distance is an integer from 1 to 255 that specifies the relative priority of a route when there are multiple routes to the same destination. A lower administrative distance indicates a more preferred route.</td></tr><tr><td>Override internal DNS</td><td>Enable this to use the DNS addresses retrieved from the DHCP server instead of the DNS server IP addresses on the DNS page.
When VDOMs are enabled, you can override the internal DNS only on the management VDOM.</td></tr></table>


To configure an interface as a DHCP client in the CLI:


```txt
config system interface edit <name> set mode dhcpp set defaultgw {enable | disable} set distance <integer> set dns-server-override {enable | disable} next end 
```

# Configuring the DHCP renew time

You can set a minimum DHCP renew time for an interface acting as a DHCP client. This option is available only when mode is set to DHCP. 

# To set the DHCP renew time:

```txt
config system interface edit <name> set vdom <vdom> set interface <interface> set mode dhcp set dhcp-renew-time <integer> next end 
```

The possible values for dhcp-renew-time are 300 to 605800 seconds (five minutes to seven days). To use the renew time that the server provides, set this entry to 0. 

# DHCP client options

When an interface is in DHCP addressing mode, DHCP client options can be configured in the CLI. For example, a vendor class identifier (usually DCHP client option 60) can be specified so that a request can be matched by a specific DHCP offer. 

Multiple options can be configured, but any options not recognized by the DHCP server are discarded. 

# To configure client option 60 - vendor class identifier:

```txt
config system interface  
edit port1  
set vdom vdom1  
set mode dhcp  
config client-options  
edit 1  
set code 60  
set type hex  
set value aabbccdd  
next  
end  
set type physical  
set snmp-index 4  
next  
end 
```

# Variable

# Description

code <integer> 

DHCP client option code (0 - 255, default $= 0$ ). 

<table><tr><td>Variable</td><td>Description</td></tr><tr><td></td><td>See Dynamic Host Configuration Protocol (DHCP) and Bootstrap Protocol (BOOTP) Parameters for a list of possible options.</td></tr><tr><td>type {hex | string | ip | fqdn}</td><td>DHCP client option type (default = hex).</td></tr><tr><td>value &lt;string&gt;</td><td>DHCP client option value.</td></tr><tr><td>ip &lt;ip&gt;</td><td>DHCP client option IP address. This option is only available when type is ip.</td></tr></table>

# VCI pattern matching for DHCP assignment

VCIs (vendor class identifiers) are supported in DHCP to allow VCI pattern matching as a condition for IP or DHCP option assignment. A single IP address, IP ranges of a pool, and dedicated DHCP options can be mapped to a specific VCI string. 

```txt
config system dhcp server edit <id> config ip-range edit <id> set vci-match {enable | disable} set vci-string <string> next end config options edit <id> set vci-match {enable | disable} set vci-string <string> next end next end   
vci-match {enable | disable} Enable/disable VCI matching. When enabled, only DHCP requests with a matching VCI are served with this range.   
vci-string <string> Set the VCI string. Enter one or more VCI strings in quotation marks separated by spaces. 
```

# Example

In this example, any DHCP client that matches the FortiGate-201F VCI will get their IP from the pool of 10.2.2.133-10.2.2.133, and options 42 (NTP servers) and 150 (TFTP server address). Any DHCP client that matches the FortiGate-101F VCI will get their IP from the default pool (10.2.2.132-10.2.2.132/10.2.2.134- 10.2.2.254) and only get the 150 option. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/23e5e3e3f3b3c3861692fc3f3a5a921c471e6053a503575321e204c85886aee5.jpg)



To configure VCI pattern matching on FortiGate A:


```batch
config system dhcp server  
edit 1  
set dns-service default  
set default-gateway 10.2.2.131  
set netmask 255.255.255.0  
set interface "port3"  
config ip-range  
edit 1  
set start-ip 10.2.2.132  
set end-ip 10.2.2.132  
next  
edit 2  
set start-ip 10.2.2.133  
set end-ip 10.2.2.133  
set vci-match enable  
set vci-string "FortiGate-201F"  
next  
edit 3  
set start-ip 10.2.2.134  
set end-ip 10.2.2.254  
next  
end  
config options  
edit 1  
set code 42  
set type ip  
set vci-match enable  
set vci-string "FortiGate-201F"  
set ip "8.8.8.8"  
next  
edit 2  
set code 150  
set type ip  
set ip "172.16.200.55"  
next  
end  
set vci-match enable  
set vci-string "FortiGate-201F" "FortiGate-101F"  
next  
end 
```

# DHCP shared subnet

A FortiGate can act as a DHCP server and assign IP addresses from different subnets to clients on the same interface or VLAN based on the requests coming from the same DHCP relay agent. A FortiGate may have more than one server and pool associated with the relay agent, and it can assign IP addresses from the next server when the current one is exhausted. This way, the FortiGate can allocate IP addresses more efficiently and avoid wasting unused addresses in each subnet. 

```typescript
config system dhcp server edit <id> set shared-subnet {enable | disable} set relay-agent <ip_address> next end 
```

# Example

In this example, there are two DHCP servers configured on the FortiGate. The first two clients (1 and 2) get their IP from the DHCP server 1. Once the DHCP server 1's IP pool is exhausted, subsequent clients (3 and 4) get their IP from DHCP server 2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/ce56d906a2917d55aabd0ac0544e1865cc6ead2906a05895e031ea9f4688d236.jpg)


# To configure a DHCP shared subnet:

1. Configure the DHCP servers: 

```tcl
config system dhcp server  
edit 1  
set default-gateway 10.18.0.10  
set netmask 255.255.255.0  
set interface "p2 vl3819"  
config ip-range  
edit 1  
set start-ip 10.18.0.110  
set end-ip 10.18.0.111  
next 
```

```tcl
end   
set shared-subnet enable   
set relay-agent 10.18.0.10   
set dns-server1 8.8.8.8   
next   
edit 2   
set default-gateway 10.18.1.130   
set netmask 255.255.255.128   
set interface "p2 vl3819"   
config ip-range edit 1 set start-ip 10.18.1.200 set end-ip 10.18.1.201 next   
end   
set shared-subnet enable   
set relay-agent 10.18.0.10   
set dns-server1 8.8.8.8   
next   
end 
```

2. Verify the DHCP lease list: 

```txt
execute dhcp lease-list port6 IP MAC-Address Hostname VCI SSID AP SERVER-ID Expiry 10.18.0.110 00:50:56:02:92:11 1 Fri Jan 13 15:37:35 2023 10.18.0.111 00:50:56:02:92:12 1 Fri Jan 13 15:37:38 2023 Result: PASS 
```

Clients 1 and 2 get their IP from the DHCP server 1. 

When the IP pool is exhausted, the DHCP daemon assigns the IP from other pools that have the same relay agent. 

3. Verify the DHCP lease list: 

```txt
# execute dhcp lease-list
port6
IP      MAC-Address      Hostname   VCI     SSID   AP     SERVER-ID   Expiry
10.18.0.110 00:50:56:02:92:11
2023
10.18.0.111 00:50:56:02:92:12
2023
10.18.1.200 00:50:56:02:92:13
2023
10.18.1.201 00:50:56:02:92:14
2023 
```

Clients 3 and 4 get their IP from DHCP server 2, since the server 1 IP pool is exhausted. 

# Multiple DHCP relay servers

Multiple DHCP relays can be configured on an interface. After receiving a DHCP request from a client, the FortiGate forwards it to all configured servers simultaneously without waiting for any response. Each server sends back an IP address for the client, but the client usually uses the IP address from the first response that is receives. 

This allows the FortiGate to forward DHCP requests to all configured servers simultaneously, reducing wait times and potential bottlenecks. 

```txt
config system interface edit <name> set dhcp-relay-service {enable | disable} set dhcp-relay-ip <ip-address> next end 
```

# Example

In this example, two DHCP relay servers are configured on port2, with DHCP relay IP addresses 10.1.1.1 and 10.2.2.1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/04b97012cb901f60d1078706f21186f7bdd8e4e78a5c74f06ade90f4f3344982.jpg)


# To configure the DHCP relay servers:

```txt
config system interface edit "port2" set dhcp-relay-service enable set dhcp-relay-ip 10.1.1.1 10.2.2.1 next end 
```

# To check the debug messages to verify that the DHCP relay is working:

```txt
diagnose debug application dhcpprelay -1 
```

```txt
Debug messages will be on for 30 minutes.  
# (xid:d7d00b58) L2 socket: received request message from 0.0.0.0:68 to 255.255.255.255 at port2  
(xid:d7d00b58) got a DHCPCOVER  
(xid:d7d00b58) Warning! can't get server id from client message 
```

```txt
Insert option(82), len(7)  
found route to 10.1.1.1 via 10.1.1.254 iif=6 oif=9/port3, mode=auto, ifname=  
(xid:d7d00b58) forwarding dhcp request from 10.10.10.12:67 to 10.1.1.1:67  
found route to 10.2.2.1 via 10.2.2.254 iif=6 oif=11/port4, mode=auto, ifname=  
(xid:d7d00b58) forwarding dhcp request from 10.10.10.12:67 to 10.2.2.1:67  
(xid:d7d00b58) got a DHCPOFFER  
(xid:d7d00b58) from server 10.1.1.1  
(xid:d7d00b58) sending dhcp reply from 10.10.10.12:67 to 255.255.255.255:68  
(xid:d7d00b58) L2 socket: received request message from 0.0.0.0:68 to 255.255.255.255 at port2  
(xid:d7d00b58) got a DHCPREQUEST  
Insert option(82), len(7)  
found route to 10.1.1.1 via 10.1.1.254 iif=6 oif=9/port3, mode=auto, ifname=  
(xid:d7d00b58) forwarding dhcp request from 10.10.10.12:67 to 10.1.1.1:67  
foundroute to 10.2.2.1 via 10.2.2.254 iif=6 oif=11/port4, mode=auto, ifname=  
(xid:d7d00b58) forwarding dhcp request from 10.10.10.12:67 to 10.2.2.1:67  
(xid:d7d00b58) got aDHCPOFFER  
(xid:d7d00b58) from server 10.2.2.1  
(xid:d7d00b58) sending dhcp reply from 10.10.10.12:67 to 255.255.255.255:68  
(xid:d7d00b58) got a DHCPPACK  
(xid:d7d00b58) from server 10.1.1.1  
(xid:d7d00b58) sending dhcp reply from 10.10.10.12:67 to 255.255.255.255:68 
```

The debug output shows the following information: 

```txt
got a DHCPDISCOVER  
forwarding dhcp request from 10.10.10.12:67 to 10.1.1.1:67  
forwarding dhcp request from 10.10.10.12:67 to 10.2.2.1:67  
got a DHCPOFFER  
from server 10.1.1.1  
got a DHCPREQUEST  
forwarding dhcp request from 10.10.10.12:67 to 10.1.1.1:67  
forwarding dhcp request from 10.10.10.12:67 to 10.2.2.1:67  
got a DHCPOFFER  
from server 10.2.2.1  
got a DHCPACK  
from server 10.1.1.1  
got a DHCPPACK  
from server 10.1.1.1 
```

# DHCP smart relay on interfaces with a secondary IP

DHCP relays can be configured on interfaces with secondary IP addresses. The FortiGate will track the number of unanswered DHCP requests for a client on the interface's primary IP. After three unanswered 

DHCP requests, the FortiGate will forward DHCP requests to DHCP relays configured under the secondary IP using the secondary IP address as the source. After three unanswered DHCP requests, the FortiGate will return to using the primary IP and restart the process. 

```txt
config system interface edit <name> set dhcp-smart-relay {enable | disable} config secondaryip edit <id> set secip-relay-ip <secondary dhcprelay_IP_1> <secondary dhcprelay_IP_2> next end next end 
```

DHCP relay targets under both the primary and secondary IP may be the same or unique. If smart relay is not configured, all requests are forwarded using the primary IP address on the interface. 

# Example

In this example, DHCP smart relay is configured on port5 with a DHCP relay IP address of 10.2.2.1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/70343eee1bc8e7c410696eb16eed972429b1b41a8fc8799f62de7f3df54aebd8.jpg)


# To configure DHCP smart relay on interfaces with a secondary IP:

1. Configure DHCP relay on the interfaces: 

```tcl
config system interface  
edit "port3"  
set vdom "vdom1"  
set ip 10.2.2.2 255.255.255.0  
set allowaccess ping https ssh snmp http telnet  
set type physical  
set snmp-index 5  
next  
edit "port5"  
set vdom "vdom1"  
set dhcp-relay-service enable  
set dhcp-smart-relay enable  
set ip 5.2.2.1 255.255.255.0  
set allowaccess ping https ssh snmp http  
set type physical  
set snmp-index 7  
set secondary-IP enable  
set dhcp-relay-ip "10.2.2.1"  
config secondaryip  
edit 1 
```

```txt
set ip 11.2.2.1 255.255.255.0  
set secip-relay-ip "10.2.2.1"  
set allowaccess ping https ssh snmp http  
next  
end  
next  
end 
```

2. Verify the debug messages to check that the DHCP relay is working. After three unanswered DHCP requests, the request is forwarded to the secondary IP DHCP relay target: 

# diagnose debug application dhcpprelay -1
Debug messages will be on for 30 minutes.
(xid:7ea80e4b) received request message from 0.0.0.0:68 to 255.255.255.255 at port5
(xid:7ea80e4b) got a DHCPCOVER
(xid:7ea80e4b) Warning! can't get server id from client message
Insert option(82), len(7)
found route to 10.2.2.1 via 10.2.2.2 iif=11 oif=9/port3, mode=auto, ifname=
(xid:7ea80e4b) forwarding dhcp request from 5.2.2.1:67 to 10.2.2.1:67
(xid:7ea80e4b) received request message from 0.0.0.0:68 to 255.255.255.255 at port5
(xid:7ea80e4b) got a DHCPCOVER
(xid:7ea80e4b) Warning! can't get server id from client message
Insert option(82), len(7)
found route to 0.2.2.1 via 10.2.2.2 iif=11 oif=9/port3, mode=auto, ifname=
(xid:7ea80e4b) forwarding dhcp request from 5.2.2.1:67 to 10.2.2.1:67
(xid:7ea80e4b) received request message from 0.0.0.0;68 to 255.255.255.255 at port5
(xid:7ea80e4b) got a DHCPCOVER
(xid:7ea80e4b) Warning! can't get server id from client message
Insert option(82), len(7)
found route to 10.2.2.1 via 10.2.2.2 iif=11 oilf=9/port3, mode=auto, ifname=
(xid:7ea80e4b) forwarding dhcp request from 11.2.2.1:67 to 10.2.2.1:67
(xid:7ea80e4b) received request message from 10.2.2.1:67 to 11.2.2.1 at port3
(xid:7ea80e4b) got a DHCPOFFER
(xid:7ea80e4b) from server 10.2.2.1
(xid:7ea80e4b) sending dhcp reply from 11.2.2.1:67 to 255.255.255.255:68
(xid:7ea80e4b) received request message from 0.0.0.0:68 to 255.255.255.255 at port5
(xid:7ea80e4b) got a DHCPREQUEST
Insert option(82), len(7)
found route to 10.2.2.1 via 10.2.2.2 iif=11 oilf=9/port3, mode=auto, ifname=
(xid:7ea80e4b) forwarding dhcp request from 11.2.2.1:67 to 10.2.2.1:67
(xid:7ea $_{8}$ e4b) received request message from 10.2.2.1:67 to 11.2.2.1 at port3
(xid:7ea80e4b) got a DHCPACK
(xid:7ea80e4b) from server 10.2.2.1
(xid:7ea80e4b) sending dhcp reply from 11.2.2.1:67 to 255.255.255.255:68 

# FortiGate DHCP works with DDNS to allow FQDN connectivity to leased IP addresses

As clients are assigned IP addresses, they send back information that would be found in an A record to the FortiGate DHCP server, which can take this information and pass it back to a corporate DNS server so that even devices using leased IP address can be reached using FQDNs. You can configure the settings for this feature using the ddns-update CLI command and some other DDNS related options. Please refer to DDNS update override in the DDNS on page 343 topic for further details. 

# Static routing

Static routing is one of the foundations of firewall configuration. It is a form of routing in which a device uses manually-configured routes. In the most basic setup, a firewall will have a default route to its gateway to provide network access. In a more complex setup with dynamic routing, ADVPN, or SD-WAN involved, you would still likely find static routes being deployed. 

This section explores concepts in using static routing and provides examples in common use cases: 

l Routing concepts on page 522 

l Policy routes on page 537 

l Equal cost multi-path on page 542 

l Dual internet connections on page 546 

The following topics include additional information about static routes: 

l Deploying the Security Fabric on page 4091 

l Security Fabric over IPsec VPN on page 4113 

l Routing on page 960 

l IPsec VPN in an HA environment on page 2888 

l IPsec VPN to Azure with virtual network gateway on page 2706 

l FortiGate as dialup client on page 2727 

l ADVPN with BGP as the routing protocol on page 2928 

l ADVPN with OSPF as the routing protocol on page 2938 

l ADVPN with RIP as the routing protocol on page 2948 

l Basic site-to-site VPN with pre-shared key on page 2655 

l Basic site-to-site VPN with digital certificate on page 2663 

l Site-to-site VPN with overlapping subnets on page 2674 

l Tunneled Internet browsing on page 2773 

l Multiple concurrent SDN connectors on page 4338 

l Packet distribution and redundancy for aggregate IPsec tunnels on page 2894 

l Using BGP tags with SD-WAN rules on page 1346 

# Routing concepts

This section contains the following topics: 

l Default route on page 522 

l Adding or editing a static route on page 522 

l Configuring FQDNs as a destination address in static routes on page 523 

l Routing table on page 524 

l Viewing the routing database on page 527 

l Kernel routing table on page 527 

l Route look-up on page 529 

l Blackhole routes on page 530 

l Reverse path look-up on page 530 

l Asymmetric routing on page 531 

l Routing changes on page 533 

l Static route tags on page 534 

l Defining a preferred source IP for local-out egress interfaces on page 535 

# Default route

The default route has a destination of 0.0.0.0/0.0.0.0, representing the least specific route in the routing table. It is a catch all route in the routing table when traffic cannot match a more specific route. Typically this is configured with a static route with an administrative distance of 10. In most instances, you will configure the next hop interface and the gateway address pointing to your next hop. If your FortiGate is sitting at the edge of the network, your next hop will be your ISP gateway. This provides internet access for your network. 

Sometimes the default route is configured through DHCP. On some entry-level models, the WAN interface is preconfigured in DHCP mode. Once the WAN interface is plugged into the network modem, it will receive an IP address, default gateway, and DNS server. FortiGate will add this default route to the routing table with a distance of 5, by default. This will take precedence over any default static route with a distance of 10. Therefore, take caution when you are configuring an interface in DHCP mode, where Retrieve default gateway from server is enabled. You may disable it and/or change the distance from the Network > Interfaces page when you edit an interface. 

# Adding or editing a static route

To add a static route using the GUI: 

1. Go to Network $>$ Static Routes and click Create New. 

2. Enter the following information: 

Destination 

l Subnet 

Enter the destination IP address and netmask. A value of 0.0.0.0/0.0.0.0 creates a default route. 

<table><tr><td></td><td>• Named Address
Select an address or address group object. Only addresses with static route configuration enabled will appear on the list. This means a geography type address cannot be used.
• Internet Service
Select an Internet Service. These are known IP addresses of popular services across the Internet.</td></tr><tr><td>Interface</td><td>Select the name of the interface that the static route will connect through.</td></tr><tr><td>Gateway Address</td><td>Enter the gateway IP address.
If a DHCP/PPPoE interface is selected, select Dynamic to automatically retrieve the interface&#x27;s dynamic gateway, or select Specify to manually enter the gateway IP address.
If an IPsec VPN interface or SD-WAN creating a blackhole route is selected, the gateway cannot be specified.</td></tr><tr><td>Administrative Distance</td><td>Enter the distance value, which will affect which routes are selected first by different protocols for route management or load balancing.
The default is 10.</td></tr><tr><td>Advanced Options</td><td>Optionally, expand Advanced Options and enter a Priority. When two routes have an equal distance, the route with a lower priority number will take precedence. The default is 1.</td></tr></table>

# 3. Click OK.

# Configuring FQDNs as a destination address in static routes

You can configure FQDN firewall addresses as destination addresses in a static route, using either the GUI or the CLI. 

In the GUI, to add an FQDN firewall address to a static route in the firewall address configuration, enable the Static Route Configuration option. Then, when you configure the static route, set Destination to Named Address. 

# To configure an FQDN as a destination address in a static route using the CLI:

```txt
config firewalladdress edit'Fortinet-Documentation-Website' set type fqdn set fqdn docs.fortinet.com set allow-routing enable next   
end 
```

```powershell
config router static edit 0 set dstaddr Fortinet-Documentation-Website 
```

```txt
... next end 
```

# Routing table

A routing table consists of only the best routes learned from the different routing protocols. The most specific route always takes precedence. If there is a tie, then the route with a lower administrative distance will be injected into the routing table. If administrative distances are also equal, then all the routes are injected into the routing table, and Cost and Priority become the deciding factors on which a route is preferred. If these are also equal, then FortiGate will use Equal cost multi-path on page 542 to distribute traffic between these routes. 

# Viewing the routing table in the GUI

You can view routing tables in the FortiGate GUI under Dashboard $>$ Network $>$ Static & Dynamic Routing by default. Expand the widget to see the full page. Additionally, if you want to convert the widget into a dashboard, click on the Save as Monitor icon on the top right of the page. 

You can also monitor policy routes by toggling from Static & Dynamic to Policy on the top right corner of the page. The active policy routes include policy routes that you created, SD-WAN rules, and Internet Service static routes. It also supports downstream devices in the Security Fabric. 

The following figure show an example of the static and dynamic routes in the Routing Monitor: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/7cd435664ba64699ca7816f2559b8bff442ecf79848b9956a0ee30b8adf06895.jpg)


To view more columns, right-click on the column header to select the columns to be displayed: 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>IP Version</td><td>Shows whether the route is IPv4 or IPv6.</td></tr><tr><td>Network</td><td>The IP addresses and network masks of destination networks that the FortiGate can reach.</td></tr><tr><td>Gateway IP</td><td>The IP addresses of gateways to the destination networks.</td></tr><tr><td>Interfaces</td><td>The interface through which packets are forwarded to the gateway of the destination network.</td></tr><tr><td>Distance</td><td>The administrative distance associated with the route. A lower value means the route is preferable compared to other routes to the same destination.</td></tr><tr><td>Type</td><td>The type values assigned to FortiGate routes (Static, Connected, RIP, OSPF, or BGP): 
• Connected: All routes associated with direct connections to FortiGate interfaces 
• Static: The static routes that have been added to the routing table manually 
• RIP: All routes learned through RIP 
• RIPNG: All routes learned through RIP version 6 (which enables the sharing of routes through IPv6 networks) 
• BGP: All routes learned through BGP 
• OSPF: All routes learned through OSPF 
• OSPF6: All routes learned through OSPF version 6 (which enables the sharing of routes through IPv6 networks) 
• IS-IS: All routes learned through IS-IS 
• HA: RIP, OSPF, and BGP routes synchronized between the primary unit and the subordinate units of a high availability (HA) cluster. HA routes are maintained on subordinate units and are visible only if you're viewing the router monitor from a virtual domain that is configured as a subordinate virtual domain in a virtual cluster.</td></tr><tr><td>Metric</td><td>The metric associated with the route type. The metric of a route influences how the FortiGate dynamically adds it to the routing table. The following are types of metrics and the protocols they are applied to: 
• Hop count: Routes learned through RIP 
• Relative cost: Routes learned through OSPF 
• Multi-Exit Discriminator (MED): Routes learned through BGP. By default, the MED value associated with a BGP route is zero. However, the MED value can be modified dynamically. If the value was changed from the default, the Metric column displays a non-zero value.</td></tr><tr><td>Priority</td><td>In static routes, priorities are 1 by default. When two routes have an equal distance, the route with the lower priority number will take precedence.</td></tr><tr><td>VRF</td><td>Virtual routing and forwarding (VRF) allows multiple routing table instances to co-exist. VRF can be assigned to an Interface. Packets are only forwarded between interfaces with the same VRF.</td></tr><tr><td>Up Since</td><td>The total accumulated amount of time that a route learned through RIP, OSPF, or BGP has been reachable.</td></tr></table>

# Viewing the routing table in the CLI

Viewing the routing table using the CLI displays the same routes as you would see in the GUI. 

If VDOMs are enabled on the FortiGate, all routing-related CLI commands must be run within a VDOM and not in the global context. 


To view the routing table using the CLI:


```csv
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
0 - OSPF, IA - OSPF inter area
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
E1 - OSPF external type 1, E2 - OSPF external type 2
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
* - candidate default
Routing table for VRF=0
S* 0.0.0.0/0 [1/0] via 172.31.0.1, MPLS [1/0]via 192.168.2.1, port1 [1/0] via 192.168.122.1,
port2
S 1.2.3.4/32 [10/0] via 172.16.100.81, VLAN100
C 10.10.2.0/24 is directly connected, hub
C 10.10.2.1/32 is directly connected, hub
O 10.10.10.0/24 [110/101] via 192.168.2.1, port1, 01:54:18
C 10.253.240.0/20 is directly connected, wqt.root
S 110.2.2.122/32 [22/0] via 2.2.2.2, port2, [3/3]
C 172.16.50.0/24 is directly connected, WAN1-VLAN50
C 172.16.60.0/24 is directly connected, WAN2-VLAN60
C 172.16.100.0/24 is directly connected, VLAN100
C 172.31.0.0/30 is directly connected, MPLS
C 172.31.0.2/32 is directly connected, MPLS
B 192.168.0.0/24 [20/0] via 172.31.0.1, MPLS, 00:31:43
C 192.168.2.0/24 is directly connected, port1
C 192.168.20.0/24 is directly connected, port3
C 192.168.99.0/24 is directly connected, Port1-VLAN99
C 192.168.122.0/24 is directly connected, port2
Routing table for VRF=10
C 172.16.101.0/24 is directly connected, VLAN101 
```


Examining an entry:


```txt
B 192.168.0.0/24 [20/0] via 172.31.0.1, MPLS, 00:31:43   
Value Description   
B BGP. The routing protocol used.   
192.168.0.0/24 The destination of this route, including netmask.   
[20/0] 20 indicates an administrative distance of 20 out of a range of 0 to 255. 0 is an additional metric associated with this route, such as in OSPF.   
172.31.0.1 The gateway or next hop.   
MPLS The interface that the route uses. 
```

# Value

# Description

00:31:43 

The age of the route in HH:MM:SS. 

# Viewing the routing database

The routing database consists of all learned routes from all routing protocols before they are injected into the routing table. This likely lists more routes than the routing table as it consists of routes to the same destinations with different distances. Only the best routes are injected into the routing table. However, it is useful to see all learned routes for troubleshooting purposes. 

# To view the routing database using the CLI:

```markdown
# get router info routing-table database  
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP  
0 - OSPF, IA - OSPF inter area  
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area  
> - selected route, * - FIB route, p - stale info  
Routing table for VRF=0  
S >> 0.0.0.0/0 [1/0] via 172.31.0.1, MPLS  
* >> [1/0] via 192.168.2.1, port1  
* >> [1/0] via 192.168.122.1, port2  
S >> 1.2.3.4/32 [10/0] via 172.16.100.81, VLAN100  
C >> 10.10.2.0/24 is directly connected, hub  
C >> 10.10.2.1/32 is directly connected, hub  
O >> 10.10.10.0/24 [110/101] via 192.168.2.1, port1, 02:10:17  
C >> 10.253.240.0/20 is directly connected, wqt.root  
S >> 110.2.2.122/32 [22/0] via 2.2.2.2, port2, [3/3]  
C >> 172.16.50.0/24 is directly connected, WAN1-VLAN50  
C >> 172.16.60.0/24 is directly connected, WAN2-VLAN60  
C >> 172.16.100.0/24 is directly connected, VLAN100  
O >> 172.31.0.0/30 [110/201] via 192.168.2.1, port1, 00:47:36  
C >> 172.31.0.0/30 is directly connected, MPLS 
```

Selected routes are marked by the $>$ symbol. In the above example, the OSPF route to destination 172.31.0.0/30 is not selected. 

# Kernel routing table

The kernel routing table makes up the actual Forwarding Information Base (FIB) that used to make forwarding decisions for each packet. The routes here are often referred to as kernel routes. Parts of this table are derived from the routing table that is generated by the routing daemon. 

# To view the kernel routing table using the CLI:

```txt
get router info kernel  
tab=254vf=0 scope=0 type=1 proto=11 prio=0 0.0.0.0/0.0.0.0/0->0.0.0.0/0 pref=0.0.0.0  
gwy=172.31.0.1 flag=04 hops=0 oif=31(MPLS)  
gwy=192.168.2.1 flag=04 hops=0 oif=3.port1)  
gwy=192.168.122.1 flag=04 hops=0 oif=4.port2)  
tab=254vf=0 scope=0 type=1 proto=17 prio=0 192.168.122.98/255.255.255.255/0->1.1.1.1/32  
pref=0.0.0.0 gwy=192.168.122.1 dev=4.port2)  
tab=254vf=0 scope=0 type=1 proto=17 prio=0 172.31.0.2/255.255.255/0->1.1.1.1/32 pref=0.0.0.0  
gwy=172.31.0.1 dev=3(MPLS)  
tab=254vf=0 scope=0 type=1 proto=17 prio=0 192.168.2.5/255.255.255/0->1.1.1.1/32 pref=0.0.0.0  
gwy=192.168.2.1 dev=3.port1)  
tab=254vf=0 scope=0 type=1 proto=11 prio=0 0.0.0.0/0.0.0.0/0->1.2.3.4/32 pref=0.0.0.0  
gwy=172.16.100.81 dev=20(VLAN100)  
tab=254vf=0 scope=0 type=1 proto=17 prio=0 192.168.122.98/255.255.255/0->8.8.8/32  
pref=0.0.0.0 gwy=192.168.122.1 dev=4.port2) 
```

The kernel routing table entries are: 

```txt
Value Description  
tab Table number: It will either be 254 (unicast) or 255 (multicast).  
vf Virtual domain of the firewall: It is the VDOM index number. If VDOMs are not enabled, this number is 0.  
type Type of routing connection. Valid values include:  
• 0 - unspecific  
• 1 - unicast  
• 2 - local  
• 3 - broadcast  
• 4 - anycast  
• 5 - multicast  
• 6 - blackhole  
• 7 - unreachable  
• 8 - prohibited  
proto Type of installation that indicates where the route came from. Valid values include:  
• 0 - unspecific  
• 2 - kernel  
• 11 - ZebOS routing module  
• 14 - FortiOS  
• 15 - HA  
• 16 - authentication based  
• 17 - HA1 
```

<table><tr><td>Value</td><td>Description</td></tr><tr><td>prio</td><td>Priority of the route. Lower priorities are preferred.</td></tr><tr><td>-&gt;0.0.0.0/0
(-x.x.x.x-mask)</td><td>The IP address and subnet mask of the destination.</td></tr><tr><td>pref</td><td>Preferred next hop along this route.</td></tr><tr><td>gwy</td><td>Gateway: The address of the gateway this route will use.</td></tr><tr><td>dev</td><td>Outgoing interface index: This number is associated with the interface for this route. If VDOMs are enabled, the VDOM is also included here. If an interface alias is set for this interface, it is also displayed here.</td></tr></table>

# Route look-up

Route look-up typically occurs twice in the life of a session. Once when the first packet is sent by the originator and once more when the first reply packet is sent from the responder. When a route look-up occurs, the routing information is written to the session table. If routing changes occur during the life of a session, additional routing look-ups may occur. 

FortiGate performs a route look-up in the following order: 

1. Policy-based routes: If a match occurs and the action is to forward, traffic is forwarded based on the policy route. 

2. Forwarding Information Base, otherwise known as the kernel routing table. 

3. If no match occurs, the packet is dropped. 

# Searching the routing table

When there are many routes in your routing table, you can perform a quick search by using the search bar to specify your criteria, or apply filters on the column header to display only certain routes. For example, if you want to only display static routes, you may use "static" as the search term, or filter by the Type field with value Static. 

Route look-up on the other hand provides a utility for you to enter criteria such as Destination, Destination Port, Source, Protocol and/or Source Interface, in order to determine the route that a packet will take. Once you click Search, the corresponding route will be highlighted. 

You can also use the CLI for a route look-up. The CLI provides a basic route look-up tool. 

# To look-up a route in the CLI:

get router info routing-table details 4.4.4.4   
Routing table for VRF $\equiv$ 0   
Routing entry for 0.0.0.0/0 Known via "static",distance 1,metric 0,best $^ \ast$ 172.31.0.1, via MPLS distance 0 $^ \ast$ 192.168.2.1, via port1 distance 0 $^ \ast$ 192.168.122.1, via port2 distance 0 

# Blackhole routes

Sometimes upon routing table changes, it is not desirable for traffic to be routed to a different gateway. For example, you may have traffic destined for a remote office routed through your IPsec VPN interface. When the VPN is down, traffic will try to re-route to another interface. However, this may not be viable and traffic will instead be routed to your default route through your WAN, which is not desirable. Traffic may also be routed to another VPN, which you do not want. For such scenarios, it is good to define a blackhole route so that traffic is dropped when your desired route is down. Upon reconnection, your desired route is once again added to the routing table and your traffic will resume routing to your desired interface. For this reason, blackhole routes are created when you configure an IPsec VPN using the IPsec wizard. 

# To create a blackhole route in the GUI:

1. Go to Network $>$ Static Routes. 

2. Click Create New. The New Static Route screen appears. 

3. Specify a Destination type. 

4. Select Blackhole from the Interface field. 

5. Type the desired Administrative Distance. 

6. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/93831532547ea7273ed86c2f0c6066a763824eb6665c94b9c4124284b9372d88.jpg)


Route priority for a Blackhole route can only be configured from the CLI. 

# Reverse path look-up

Whenever a packet arrives at one of the interfaces on a FortiGate, the FortiGate determines whether the packet was received on a legitimate interface by doing a reverse look-up using the source IP address in the packet header. This protects against IP spoofing attacks. If the FortiGate does not have a route to the source IP address through the interface on which the packet was received, the FortiGate drops the packet as per Reverse Path Forwarding (RPF) check. There are two modes of RPF – feasible path and strict. The default feasible RPF mode checks only for the existence of at least one active route back to the source using the incoming interface. The strict RPF check ensures the best route back to the source is used as the incoming interface. 

# To configure a strict Reverse Path Forwarding check in the CLI:

```txt
config system settings set strict-src-check enable end 
```

You can remove RPF state checks without needing to enable asymmetric routing by disabling state checks for traffic received on specific interfaces. Disabling state checks makes a FortiGate less secure and should only be done with caution for troubleshooting purposes. 

# To remove Reverse Path Forwarding checks from the state evaluation process in the CLI:

```txt
config system interface edit <interface_name> set src-check disable next end 
```

# Asymmetric routing

Asymmetric routing occurs when request and response packets follow different paths that do not cross the same firewall. 

In the following topology, traffic between PC1 and PC2 takes two different paths. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/a1a3e78ecc530a7902b99a7754b0c6df49b3f4fd3647af8616097ac1099c987b.jpg)


Traffic from PC1 to PC2 goes through the FortiGate, while traffic from PC2 to PC1 does not. 

In TCP, if the packets in the request and response directions follow different paths, the FortiGate will block the packets, since the TCP three-way handshake is not established through the FortiGate. 

# Scenario 1: PC1 starts a TCP connection with PC2

1. The TCP SYN is allowed by the FortiGate. 

2. The TCP SYN/ACK bypasses the FortiGate. 

3. The TCP ACK is blocked by the FortiGate. 

4. Subsequent TCP packets are blocked by the FortiGate. 

# Scenario 2: PC2 starts a TCP connection with PC1

1. The TCP SYN bypasses the FortiGate. 

2. The TCP SYN/ACK is blocked by the FortiGate. 

3. Subsequent TCP packets are blocked by the FortiGate. 

In ICMP, consider the following scenarios. 

# Scenario 1: PC1 pings PC2

1. The ICMP request passes through the FortiGate. A session is created. 

2. The ICMP reply bypasses the FortiGate, but reaches PC1. The ping is successful. 

3. The ICMP request passes through the FortiGate, and it matches the previous session. 

4. The ICMP reply bypasses the FortiGate, but it reaches PC1. The ping is successful. 

5. Subsequent ICMP requests are allowed by the FortiGate. 

# Scenario 2: PC2 pings PC1

1. The ICMP request bypasses the FortiGate, but it reaches PC1. 

2. The ICMP reply passes through the FortiGate. No session is matched, and the packet is dropped. 

3. Subsequent ICMP replies are blocked by the FortiGate. 

If an ICMP request does not pass through the FortiGate, but the response passes through the FortiGate, then by default it blocks the packet as invalid. 

# Permitting asymmetric routing

If required, the FortiGate can be configured to permit asymmetric routing. 

# To permit asymmetric routing:

```txt
config system settings set asymroute enable end 
```

This setting should be used only when the asymmetric routing issue cannot be resolved by ensuring both directions of traffic pass through the FortiGate. 

When asymmetric routing is enabled and occurs, the FortiGate cannot inspect all traffic. Potentially malicious traffic may pass through and compromise the security of the network. 

Asymmetric routing behaves as follows when it is permitted by the FortiGate: 

# TCP packets

# Scenario 1: PC1 starts a TCP connection with PC2

1. The TCP SYN is allowed by the FortiGate. The FortiGate creates a session, checks the firewall policies, and applies the configuration from the matching policy (UTM inspection, NAT, traffic shaping, and so on). 

2. The TCP SYN/ACK bypasses the FortiGate. 

3. The TCP ACK is allowed by the FortiGate. The packet matches the previously created session. 

4. Subsequent TCP packets are allowed by the FortiGate. The packets in the session can also be offloaded where applicable. 

# Scenario 2: PC2 starts a TCP connection with PC1

1. The TCP SYN bypasses the FortiGate. 

2. The TCP SYN/ACK is allowed by the FortiGate. No session is matched. The packet passes to the CPU and is forwarded based on the routing table. 

3. The TCP ACK bypasses the FortiGate. 

4. Subsequent TCP packets are allowed by the FortiGate. The FortiGate acts as a router that only makes routing decisions. No security inspection is performed. 

# ICMP packets

# Scenario 1: PC1 pings PC2

1. There is no difference from when asymmetric routing is disabled. 

# Scenario 2: PC2 pings PC1

1. The ICMP request bypasses the FortiGate, but it reaches PC1. 

2. The ICMP reply passes through the FortiGate. No session is matched. The packet passes to the CPU and is forwarded based on the routing table. 

3. Subsequent ICMP replies are allowed by the FortiGate. The FortiGate acts as a router that only makes routing decisions. No security inspection is performed. 

# UDP packets

Asymmetric routing does not affect UDP packets. UDP packets are checked by the session table regardless of asymmetric routing. A policy is required to allow UDP. 

# Routing changes

When routing changes occur, routing look-up may occur on an existing session depending on certain configurations. 

# Routing changes without SNAT

When a routing change occurs, FortiGate flushes all routing information from the session table and performs new routing look-up for all new packets on arrival by default. You can modify the default behavior using the following commands: 

```txt
config system interface edit <interface> set preserve-session-route enable next end 
```

By enabling preserve-session-route, the FortiGate marks existing session routing information as persistent. Therefore, routing look-up only occurs on new sessions. 

# Routing changes with SNAT

When SNAT is enabled, the default behavior is opposite to that of when SNAT is not enabled. After a routing change occurs, sessions with SNAT keep using the same outbound interface as long as the old route is still active. This may be the case if the priority of the static route was changed. You can modify this default behavior using the following commands. Separate controls are available for IPv4 and IPv6: 

For IPv4: 

```txt
config system global set snat-route-change enable end 
```


For IPv6:


```txt
config system global set ipv6-snat-route-change enable end 
```

By enabling snat-route-change or ipv6-snat-route-change, sessions with SNAT will require new route look-up when a routing change occurs. This will apply a new SNAT to the session. 

# Static route tags

When a static route is configured with a route tag, it is matched in the route map, and then used to set the route's metric and advertise to the BGP neighbor. In the following example, route tag 565 is used, and router R1 receives the advertised route from the FortiGate router R5. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/af14e1b109c0bf24dfa8b69d29926f2100b2260512ed7982fe83ff3c29286505.jpg)


# To configure the FortiGate:


1. Configure the static route:


```txt
config router static  
edit 1  
set dst 77.7.7.7 255.255.255.255  
set distance 2  
set device "R560"  
set tag 565  
next  
end 
```


2. Configure the route map:


```txt
config router route-map  
edit "map1"  
config rule  
edit 2  
set match-tag 565  
set set-metric 2301  
next  
end  
next 
```


3. Configure the BGP neighbor:


```txt
config router bgp config neighbor edit "10.100.1.2" set route-map-out "map1" next end end 
```

On its neighbor side, router R1 receives the advertised route from the FortiGate router R5. 

4. Verify the BGP routing table: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 77.7.7.7/32 [20/2301] via 10.100.1.1 (recursive is directly connected, R150),   
03:18:53, [1/0] 

5. Verify the network community: 

```txt
get router info bgp network 77.7.7.7/32  
VRF 0 BGP routing table entry for 77.7.7.7/32  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Advertised to non peer-group peers:  
2.2.2.2 3.3.3.3 10.100.1.5 2000::2:2:2:2  
Original VRF 0  
20  
10.100.1.1 from 10.100.1.1 (5.5.5.5)  
Origin incomplete metric 2301, localpref 200, valid, external, best  
Last update: Wed Oct 5 16:48:28 2022 
```

# Defining a preferred source IP for local-out egress interfaces

The preferred source IP can be configured on a static route so that local-out traffic is sourced from that IP. In the following example, a source IP is defined per static route. Local traffic that uses the static route will use the source IP instead of the interface IP associated with the route. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/86558af49a6c008030f13cfd05c5eb651f0978add973b88658fcaa7f06d65d16.jpg)


# To configure preferred source IPs for static routes:

1. Configure the static routes: 

```txt
config router static  
edit 22  
set dst 172.17.254.0 255.255.255.0  
set gateway 172.16.200.254  
set preferred-source 1.1.1.1 
```

```txt
set distance 2 set device "port1"   
next edit 23 set dst 172.17.254.0 255.255.255.0 set gateway 172.16.203.2 set preferred-source 1.1.1.2 set distance 2 set device "agg1"   
next   
end 
```

2. Configure the primary DNS server IP address: 

```txt
config system dns set primary 172.17.254.148 end 
```

# To verify the configuration:

1. Verify the kernel routing table: 

get router info kernel   
tab=254vf=0scope $\equiv 0$ type $=$ 1 proto $= 11$ prio $= 1$ 0.0.0.0/0.0.0.0/0->172.17.254.0/24 pref $= 0$ .0.0.0 gwy $= 172$ 16.200.254 flag $= 14$ hops $= 0$ oif $= 9$ (port1) pref $= 1$ 1.1.1.1 gwy $= 172$ 16.203.2 flag $= 14$ hops $= 0$ oif $= 33$ (agg1) pref $= 1$ 1.1.1.2 

2. Verify the routing table for 172.17.254.148: 

get router info routing-table details 172.17.254.148   
Routing table for VRF $\equiv$ 0   
Routing entry for 172.17.254.0/24 Known via "static",distance 2, metric 0, best \* vrf 0 172.16.200.254, via port1, prefix 1.1.1.1 \* vrf 0 172.16.203.2, via agg1, prefix 1.1.1.2 

3. Run a sniffer trace after some traffic passes: 

```txt
diagnose sniffer packet any "host 172.17.254.148" 4 interfaces=[any] filters=[host 172.17.254.148] 1.319811 port1 out 1.1.1.1.1371 -> 172.17.254.148.53: udp 43 1.320095 port1 in 172.17.254.148.53 -> 1.1.1.1.1371: udp 310 1.921718 port1 out 1.1.1.1.1371 -> 172.17.254.148.53: udp 27 2.031520 port1 in 172.17.254.148.53 -> 1.1.1.1.1371: udp 213 
```

When DNS traffic leaves the FortiGate and is routed through port1, the source address 1.1.1.1 is used. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/60afb3e9d4ab0a113f19f249e8d2ddf0cb40c06eb8f3e0b69dc8e0d730831624.jpg)


Individual source IP commands, such as FortiManager source IP and FortiAnalyzer source IP, take precedence over these preferred-source configurations. 

# Policy routes

Policy routing allows you to specify an interface to route traffic. This is useful when you need to route certain types of network traffic differently than you would if you were using the routing table. You can use the incoming traffic's protocol, source or destination address, source interface, or port number to determine where to send the traffic. 

When a packet arrives, the FortiGate starts at the top of the policy route list and attempts to match the packet with a policy. For a match to be found, the policy must contain enough information to route the packet. At a minimum, this requires either the outgoing interface to forward the traffic, or the gateway to route the traffic to, or both. 

If one or both of these are not specified in the policy route, then the FortiGate searches the routing table to find the best active route that corresponds to the policy route: 

l If only the outgoing interface is specified, FortiGate will look up the routing table to find the gateway, filtered by the outgoing interface. 

l If only the gateway is specified, FortiGate will look up the routing table to find the outgoing interface, filtered by the gateway 

If either of these cannot be found, then the policy route does not match the packet. 

When both the outgoing interface and gateway are specified, the FortiGate must still find a route in the routing table ensuring that the gateway is routable over the outgoing interface. If a route cannot be found, then the policy route again does not match the packet. 

In any of these scenarios, the FortiGate continues down the policy route list until it reaches the end. If no matches are found, then the FortiGate does a route lookup using the routing table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/8c1108550e357f2fd29ff1e3ead72264e6311d09281902c4fb1c2d7408008bc6.jpg)


Policy routes are sometimes referred to as Policy-based routes (PBR). 

# Configuring a policy route

In this example, a policy route is configured to send all FTP traffic received at port1 out through port4 and to a next hop router at 172.20.120.23. To route FTP traffic, the protocol is set to TCP (6) and the destination ports are set to 21 (the FTP port). 

# To configure a policy route in the GUI:

1. Go to Network $>$ Policy Routes. 

2. Click Create New $>$ Policy Route. 

3. Configure the following fields: 

Incoming interface 

port1 

Source Address 

0.0.0.0/0.0.0.0 

<table><tr><td>Destination Address</td><td>0.0.0.0/0.0.0.0</td></tr><tr><td>Protocol</td><td>TCP</td></tr><tr><td>Destination ports</td><td>21 - 21</td></tr><tr><td>Type of service</td><td>0x00</td></tr><tr><td>Bit Mask</td><td>0x00</td></tr><tr><td>Outgoing interface</td><td>Enable and select port4</td></tr><tr><td>Gateway address</td><td>172.20.120.23</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/194acaf51867f7ef029d7b78dc626d5eb5dacfb8e59f605e3f15408acbb52cce.jpg)


# 4. Click OK.

# To configure a policy route in the CLI:

```txt
config router policy  
edit 1  
set input-device "port1"  
set src "0.0.0.0/0.0.0.0"  
set dst "0.0.0.0/0.0.0.0"  
set protocol 6  
set start-port 21  
set end-port 21  
set gateway 172.20.120.23  
set output-device "port4"  
set tos 0x00  
set tos-mask 0x00  
next  
end 
```

# Configuring users and groups in policy routes

Users and groups can be added in policy routes, allowing administrators to use users and user groups as source filters. This provides granular control over network traffic, enabling organizations to prioritize resources for specific users or groups. 

# To configure user and groups in policy routes:

1. Configure the users: 

```tcl
config user local
edit "test1"
set type password
setpasswd*****
next
edit "test2"
set type password
setpasswd*****
next
edit "test3"
set type password
setpasswd*****
next
end 
```

2. Configure the user group: 

```txt
config user group edit "group1" set member "test1" "test2" next end 
```

3. Configure the IPv4 routing policy with both a user and a user group as source filters: 

```txt
config router policy  
edit 22  
set dst "10.1.100.1/255.255.255.255"  
set gateway 172.16.200.55  
set output-device "port1"  
set users "test3"  
set groups "group1"  
next  
end 
```

4. Configure the IPv6 routing policy with two users as source filters: 

```tcl
config router policy6  
edit 23  
set dst "2000::55/128"  
set gateway 2000:172:16:200::2  
set output-device "port1" 
```

```txt
set users "test1" "test2" next end 
```

5. Verify that the IPv4 routing policy is using both the user and user group as source filters: 

# diagnose firewall proute list   
list route policy info(vf=root):   
id=22(0x16) dscp_tag $\equiv$ 0xfc 0xfc flags $= 0\times 0$ tos $= 0\times 00$ tos_mask $= 0\times 00$ protocol $= 0$ port $=$ src(0->0):dst (0->0）iif $= 0$ (any)   
path(1): oif $= 7$ (port1) gwy $= 172.16.200.55$ users and groups(2): test3(16777219) group1(1)   
source wildcard(1): 0.0.0.0/0.0.0.0   
destination wildcard(1): 10.1.100.1/255.255.255.255   
hit_count $= 0$ rule_last_used $= 2025 - 02 - 12$ 11:40:34 

6. Verify that the IPv6 routing policy is using both of the assigned users as source filters: 

# diagnose firewall1 proute6 list   
list route policy6 info(vf=root):   
id=23(0x17) flags $= 0\times 0$ tos $= 0\times 00$ tos_mask $= 0\times 00$ protocol $= 0$ port $=$ src(0->0):dst(0->0) iif $\equiv 0$ (any) path(1): oif $= 7$ (port1) gwy $= 2000:172:16:200::2$ users and groups(2): test1(16777217) test2(16777218)   
destination(1): 2000::55/128   
source wildcard(1): ADDR(:)/ADDR(::)   
hit_count $= 0$ last_used $= 2025 - 02 - 12$ 11:47:07 

# Moving a policy route

A routing policy is added to the bottom of the table when it is created. Routing policies can be moved to a different location in the table to change the order of preference. In this example, routing policy 3 will be moved before routing policy 2. 

# To move a policy route in the GUI:

1. Go to Network $>$ Policy Routes. 

2. In the table, select the policy route. 

<table><tr><td colspan="6">+Create New Edit Delete Search</td></tr><tr><td>Seq.#</td><td>Incoming Interface</td><td>Outgoing Interface</td><td>Source</td><td>Destination</td><td>Hit Count</td></tr><tr><td colspan="6">IPv4 ③</td></tr><tr><td>1</td><td>VPN_A_Tunnel (Branch-HQ-A)</td><td>VPN_A_Tunnel (Branch-HQ-A)</td><td></td><td></td><td>0</td></tr><tr><td>2</td><td>VPN_B_Tunnel (Branch-HQ-B)</td><td>VPN_B_Tunnel (Branch-HQ-B)</td><td></td><td></td><td>0</td></tr><tr><td>3</td><td>HQ-MPLS (HQ-MPLS)</td><td>HQ-MPLS (HQ-MPLS)</td><td></td><td></td><td>0</td></tr></table>

3. Drag the selected policy route to the desired position. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/35b2f0edd1adbd17b0d15db9c525a64a5ffa636c2f0dc21c3057a342370f4565.jpg)


# To move a policy route in the CLI:

```txt
config router policy move 3 after 1 end 
```

# ISDB route

An Internet service database (ISDB) route is a special kind of policy route that can be configured on the Static Routes page, where the destination is specifically defined as an Internet service from the ISDB. 

# To configure an ISDB route in the GUI:

1. Go to Network $>$ Static Routes and click Create new. 

2. Set Destination to Internet Service and select a custom or predefined service from the drop-down list. 

3. Specify the Gateway Address and Interface. 

4. Click OK. 

# To configure an ISDB route in the CLI:

```txt
config router static edit <id> set gateway <address of next hop> set device <outgoing interface> set internet-service <Internet service id> next end 
```

# To check the order of the route with respect to other policy routes:

# diagnose firewall proute list   
list route policy info(vf=root):   
id=2113929222(0x7e000006) staticRoute $=$ 6 dscp_tag $\coloneqq$ 0xfc 0xfc flags $= 0\times 0$ tos $= 0\times 00$ tos_mask $= 0\times 00$ protocol $= 0$ port $=$ src(0->0):dst(1->65535）iif $= 0$ (any)   
path(1): oif $= 3$ (port1) gwy $= 10.152.95.88$ source wildcard(1): 0.0.0.0/0.0.0.0   
destination wildcard(1): 0.0.0.0/0.0.0.0   
internet service(1): BuiltIn-Alibaba-DingTalk(4278190117,0,0,0)   
hit_count $= 0$ rule_last_used $= 2025 - 02 - 12$ 09:38:36 

# Policy routes order of precedence

Policy routes can take different forms, including the policy-based, ISDB, and SD-WAN routes. When these routes are evaluated, the following order of precedence is applied: 

Policy-based routes $>$ ISDB routes $>$ SD-WAN routes 

# Equal cost multi-path

Equal cost multi-path (ECMP) is a mechanism that allows a FortiGate to load-balance routed traffic over multiple gateways. Just like routes in a routing table, ECMP is considered after policy routing, so any matching policy routes will take precedence over ECMP. 

ECMP pre-requisites are as follows: 

l Routes must have the same destination and costs. In the case of static routes, costs include distance and priority 

l Routes are sourced from the same routing protocol. Supported protocols include static routing, OSPF, and BGP 

# ECMP and SD-WAN implicit rule

ECMP and SD-WAN implicit rule are essentially similar in the sense that an SD-WAN implicit rule is processed after SD-WAN service rules are processed. See Implicit rule on page 1031 to learn more. 

The following table summarizes the different load-balancing algorithms supported by each: 

<table><tr><td rowspan="2">ECMP</td><td colspan="2">SD-WAN</td><td rowspan="2">Description</td></tr><tr><td>GUI</td><td>CLI</td></tr><tr><td>source-ip-based</td><td>Source IP</td><td>source-ip-based</td><td>Traffic is divided equally between the interfaces. Sessions that start at the same source IP address use the same path.
This is the default selection.</td></tr><tr><td>weight-based</td><td>Sessions</td><td>weight-based</td><td>The workload is distributed based on the number of sessions that are connected through the interface.
The weight that you assign to each interface is used to calculate the percentage of the total sessions allowed to connect through an interface, and the sessions are distributed to the interfaces accordingly.</td></tr><tr><td>usage-based</td><td>Spillover</td><td>usage-based</td><td>The interface is used until the traffic bandwidth exceeds the ingress and egress thresholds that you set for that interface. Additional traffic is then sent through the next interface member.</td></tr><tr><td>source-dest-ip- based</td><td>Source- Destination IP</td><td>source-dest-ip- based</td><td>Traffic is divided equally between the interfaces. Sessions that start at the same source IP address and go to the same destination IP address use the same path.</td></tr><tr><td>Not supported</td><td>Volume</td><td>measured-volume- based</td><td>This mode is supported in SD-WAN only. The workload is distributed based on the number of packets that are going through the interface.</td></tr></table>

# To configure the ECMP algorithm from the CLI:

l At the VDOM level: 

```txt
config system settings
set v4-ecmp-mode {source-ip-based* | weight-based | usage-based | source-dest-ip-based}
end 
```

l If SD-WAN is enabled, the above option is not available and ECMP is configured under the SD-WAN settings: 

```txt
config system sdwan
    set status enable
    set load-balance-mode {source-ip-based* | weight-based | usage-based | source-dest-ip-based | measured-volume-based}
end 
```

For ECMP in IPv6, the mode must also be configured under SD-WAN: 

```txt
# diagnose sys vd list  
system fib version=63  
list virtual firewall1info:  
name=root/root index=0 enabled fib_ver=40 use=168 rt_num=46 asym_rt=0 sip_helper=0, sip nat_trace=1, mc_fwd=0, mc_ttl_nc=0, tpmc_sk_pl=0  
ecmp=source-ip-based, ecmp6=source-ip-based asym_rt6=0 rt6_num=55 strict_src_check=0 dns_log=1  
ses_num=20 ses6_num=0 pkt_num=19154477 
```

# To change the number of paths allowed by ECMP:

```txt
config system settings set ecmp-max-paths <number of paths> end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/9465980ccc446ca07479618d389ca2653870462c541698abbb349ffb9bcc07b9.jpg)


Setting ecmp-max-paths to the lowest value of 1 is equivalent to disabling ECMP. 

# ECMP configuration examples

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/3d879de720ed82d650d2e60f87c70a1a6914f4ca7f1d462f58cc43cffb1cb4e5.jpg)


The following examples demonstrate the behavior of ECMP in different scenarios: 

l Example 1: Default ECMP on page 544 

l Example 2: Same distance, different priority on page 545 

l Example 3: Weight-based ECMP on page 545 

l Example 4: Load-balancing BGP routes on page 546 

# Example 1: Default ECMP

```txt
config router static  
edit 1  
set gateway 172.16.151.1  
set device "port1"  
next  
edit 2  
set gateway 192.168.2.1  
set device "port2"  
next  
end 
```

get router info routing-table all   
Routing table for VRF $\coloneqq 0$ $\begin{array}{rl}{S^{*}}&{0.0.0.0/0[10/0]\mathrm{via}172.16.151.1,\mathrm{port1}}\\{}&{[10/0]\mathrm{via}192.168.2.1,\mathrm{port2}}\\{C}&{172.16.151.0/24\mathrm{is directly connected,}\mathrm{port1}}\\{C}&{192.168.2.0/24\mathrm{is directly connected,}\mathrm{port2}}\end{array}$ 

# Result:

Both routes are added to the routing table and load-balanced based on the source IP. 


Example 2: Same distance, different priority


```txt
config router static edit 1 set gateway 172.16.151.1 set priority 5 set device "port1" next edit 2 set gateway 192.168.2.1 set device "port2" next end # get router info routing-table all Routing table for VRF=0 S\* 0.0.0.0/0 [10/0] via 192.168.2.1, port2 [10/0] via 172.16.151.1, port1, [5/0] C 172.16.151.0/24 is directly connected, port1 C 192.168.2.0/24 is directly connected, port2 
```

# Result:

Both routes are added to the routing table, but traffic is routed to port2 which has a lower priority value with a default of 0. 


Example 3: Weight-based ECMP


```txt
config router static edit 3 set dst 10.10.30.0 255.255.255.0 set weight 80 set device "vpn2HQ1" next edit 5 set dst 10.10.30.0 255.255.255.0 set weight 20 set device "vpn2HQ2" next end # get router info routing-table all Routing table for VRF=0 S 10.10.30.0/24 [10/0] is directly connected, vpn2HQ1, [0/80] [10/0] is directly connected, vpn2HQ2, [0/20] C 172.16.151.0/24 is directly connected, port1 C 192.168.0.0/24 is directly connected, port3 C 192.168.2.0/24 is directly connected, port2 
```

# Result:

Both routes are added to the routing table, but $80 \%$ of the sessions to 10.10.30.0/24 are routed to vpn2HQ1, and $20 \%$ are routed to vpn2HQ2. 

# Example 4: Load-balancing BGP routes

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/b55b767f7eb929bcdd57e269fc2198e88287e5d0399b6913b51f19915a03670e.jpg)


eBGP routes that are advertised to iBGP neighbors by multiple paths may be aggregated if the tie breakers specified in RFC $4 2 7 1 > 9 . 1 . 2 . 2$ have the same attribute. This includes having equal cost IGP metric. RFC conditions f) and g) are not evaluated when forming ECMP this way. 

```txt
config router bgp  
set as 64511  
set router-id 192.168.2.86  
set ebgp-multipath enable  
config neighbor  
edit "192.168.2.84"  
    set remote-as 64512  
    next  
    edit "192.168.2.87"  
    set remote-as 64512  
    next  
end  
end  
# get router info routing-table all  
Routing table for VRF=0  
...  
C 172.16.151.0/24 is directly connected, port1  
C 192.168.0.0/24 is directly connected, port3  
C 192.168.2.0/24 is directly connected, port2  
B 192.168.80.0/24 [20/0] via 192.168.2.84, port2, 00:00:33  
[20/0] via 192.168.2.87, port2, 00:00:33 
```

# Result:

The network 192.168.80.0/24 is advertised by two BGP neighbors. Both routes are added to the routing table, and traffic is load-balanced based on Source IP. 

For multiple BGP paths to be added to the routing table, you must enable ebgp-multipath for eBGP or ibgpmultipath for iBGP. These settings are disabled by default. 

# Dual internet connections

Dual internet connections, also referred to as dual WAN or redundant internet connections, refers to using two FortiGate interfaces to connect to the Internet. This is generally accomplished with SD-WAN, but this legacy solution provides the means to configure dual WAN without using SD-WAN. You can use dual internet connections in several ways: 

l Link redundancy: If one interface goes down, the second interface automatically becomes the main connection. 

l Load sharing: This ensures better throughput. 

l Use a combination of link redundancy and load sharing. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/e82041c78ab513a26801d964830e261b6078df92259f02b3e95e5c9f1cdda450.jpg)


This section describes the following dual internet connection scenarios: 

l Scenario 1: Link redundancy and no load-sharing on page 547 

l Scenario 2: Load-sharing and no link redundancy on page 549 

l Scenario 3: Link redundancy and load-sharing on page 551 

# Scenario 1: Link redundancy and no load-sharing

Link redundancy ensures that if your Internet access is no longer available through a certain port, the FortiGate uses an alternate port to connect to the Internet. 

In this scenario, two interfaces, WAN1 and WAN2, are connected to the Internet using two different ISPs. WAN1 is the primary connection. In the event of a failure of WAN1, WAN2 automatically becomes the connection to the Internet. For this configuration to function correctly, you must configure the following settings: 

l Link health monitor on page 547: To determine when the primary interface (WAN1) is down and when the connection returns. 

l Routing on page 548: Configure a default route for each interface. 

l Security policies on page 549: Configure security policies to allow traffic through each interface to the internal network. 

# Link health monitor

Adding a link health monitor is required for routing failover traffic. A link health monitor confirms the device interface connectivity by probing a gateway or server at regular intervals to ensure it is online and working. When the server is not accessible, that interface is marked as down. 

Set the interval (how often to send a ping) and failtime (how many lost pings are considered a failure). A smaller interval value and smaller number of lost pings results in faster detection, but creates more traffic on your network. 

The link health monitor supports both IPv4 and IPv6, and various other protocols including ping, tcp-echo, udp-echo, http, and twamp. 

# To add a link health monitor (IPv4) using the CLI:

```txt
config system link-monitor  
edit <link-monitor-name>  
set addr-mode ipv4  
set srcintf <interface-name>  
set server <server-IP-address>  
set protocol {ping tcp-echo udp-echo http twamp}  
set gateway-ip <gateway-IP-address>  
set interval <seconds>  
set failtime <retry-attempts>  
set recoverytime <number-of-successful-responses>  
set status enable  
next  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>update- cascade-interface {enable | disable}</td><td>This option is used in conjunction with fail-detect and fail-alert options in interface settings to cascade the link failure down to another interface. See the Bring other interfaces down when link monitor fails KB article for details.</td></tr><tr><td>update-static-route {enable | disable}</td><td>When the link fails, all static routes associated with the interface will be removed.</td></tr></table>

# Routing

You must configure a default route for each interface and indicate your preferred route as follows: 

l Specify different distances for the two routes. The lower of the two distance values is declared active and placed in the routing table. 

Or 

l Specify the same distance for the two routes, but give a higher priority to the route you prefer by defining a lower value. Both routes will be added to the routing table, but the route with a higher priority will be chosen as the best route 

In the following example, we will use the first method to configure different distances for the two routes. You might not be able to connect to the backup WAN interface because the FortiGate does not route traffic out of the backup interface. The FortiGate performs a reverse path look-up to prevent spoofed traffic. If an entry cannot be found in the routing table that sends the return traffic out through the same interface, the incoming traffic is dropped. 

# To configure the routing of the two interfaces using the GUI:

1. Go to Network $>$ Static Routes, and click Create New. 

2. Enter the following information: 

Destination 

For an IPv4 route, enter a subnet of 0.0.0.0/0.0.0.0. 

<table><tr><td></td><td>For an IPv6 route, enter a subnet of : :/0.</td></tr><tr><td>Interface</td><td>Select the primary connection. For example, wan1.</td></tr><tr><td>Gateway Address</td><td>Enter the gateway address.</td></tr><tr><td>Administrative Distance</td><td>Leave as the default of 10.</td></tr></table>

3. Click OK. 

4. Repeat the above steps to set Interface to wan2 and Administrative Distance to 20. 

# To configure the routing of the two interfaces using the CLI:

```tcl
config router{static|static6} edit1 setdst0.0.0.00.0.0.0 set device wan1 set gateway <gateway_address> set distance 10 next edit2 setdst0.0.0.00.0.0.0 set device wan2 set gateway <gateway_address> set distance 20 next end 
```

# Security policies

When you create security policies, you need to configure duplicate policies to ensure that after traffic fails over WAN1, regular traffic is allowed to pass through WAN2, as it did with WAN1. This ensures that failover occurs with minimal effect to users. 

# Scenario 2: Load-sharing and no link redundancy

Load sharing may be accomplished in a few of the following ways of the many possible ways: 

l By defining a preferred route with a lower distance, and specifying policy routes to route certain traffic to the secondary interface. 

l By defining routes with same distance values but different priorities, and specifying policy routes to route certain traffic to the secondary interface. 

l By defining routes with same distance values and priorities, and use equal-cost multi-path (ECMP) routing to equally distribute traffic between the WAN interfaces. 

In our example, we will use the first option for our configuration. In this scenario, because link redundancy is not required, you do not have to configure a link monitor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/0abb27fd33f8a50f74f5fd6bcadfd18a4a414d930aa40bf1ea09a1acf929b170.jpg)


Traffic behaviour without a link monitor is as follows: 

l If the remote gateway is down but the primary WAN interface of a FortiGate is still up, the FortiGate will continue to route traffic to the primary WAN. This results in traffic interruptions. 

l If the primary WAN interface of a FortiGate is down due to physical link issues, the FortiGate will remove routes to it and the secondary WAN routes will become active. Traffic will failover to the secondary WAN. 

# Routing

Configure routing as you did in Scenario 1: Link redundancy and no load-sharing on page 547 above. 

# Policy routes

By configuring policy routes, you can redirect specific traffic to the secondary WAN interface. This works in this case because policy routes are checked before static routes. Therefore, even though the static route for the secondary WAN is not in the routing table, traffic can still be routed using the policy route. 

In this example, we will create a policy route to route traffic from one address group to the secondary WAN interface. 

# To configure a policy route from the GUI:

1. Go to Network $>$ Policy Routes, and click Create New. 

2. Enter the following information: 

<table><tr><td>Incoming interface</td><td>Define the source of the traffic. For example, internal.</td></tr><tr><td>Source Address</td><td>If we prefer to route traffic only from a group of addresses, define an address or address group, and add here.</td></tr><tr><td>Destination Address</td><td>Because we want to route all traffic from the address group here, we do not specify a destination address.</td></tr><tr><td>Protocol</td><td>Specify any protocol.</td></tr><tr><td>Action</td><td>Forward traffic.</td></tr><tr><td>Outgoing interface</td><td>Select the secondary WAN as the outbound interface. For example, wan2.</td></tr><tr><td>Gateway address</td><td>Input the gateway address for your secondary WAN.Because its default route has a higher distance value and is not added to the routing table, the gateway address must be added here.</td></tr></table>

3. Click OK. 

# To configure a policy route from the CLI:

```txt
config router policy edit 1 set input-device "internal" 
```

```txt
set srcaddr "Laptops"  
set gateway <gateway_address>  
set output-device "wan2"  
next  
end 
```

# Security policies

Your security policies should allow all traffic from internal to WAN1. Because link redundancy is not needed, you do not need to duplicate all WAN1 policies to WAN2. You will only need to define policies used in your policy route. 

# Scenario 3: Link redundancy and load-sharing

In this scenario, both the links are available to distribute Internet traffic with the primary WAN being preferred more. Should one of the interfaces fail, the FortiGate will continue to send traffic over the other active interface. The configuration is a combination of both the link redundancy and the load-sharing scenarios. The main difference is that the configured routes have equal distance values, with the route with a higher priority being preferred more. This ensures both routes are active in the routing table, but the route with a higher priority will be the best route. 

# Link health monitor

Link monitor must be configured for both the primary and the secondary WAN interfaces. This ensures that if the primary or the secondary WAN fails, the corresponding route is removed from the routing table and traffic re-routed to the other WAN interface. 

For configuration details, see sample configurations in Scenario 1: Link redundancy and no load-sharing on page 547. 

# Routing

Both WAN interfaces must have default routes with the same distance. However, preference is given to the primary WAN by giving it a higher priority. 


To configure the routing of the two interfaces using the CLI:


```txt
config router{static|static6} edit1 set dst0.0.0.0 0.0.0.0 set device wan1 set gateway <gateway_address> set distance 10 set priority 1 next edit2 set dst0.0.0.0 0.0.0.0 set device wan2 set gateway <gateway_address> 
```

```txt
set distance 10 setpriority 10 next end 
```

# Policy routes

The policy routes configuration is very similar to that of the policy routes in Scenario 2: Load-sharing and no link redundancy on page 549, except that the gateway address should not be specified. When a policy route is matched and the gateway address is not specified, the FortiGate looks at the routing table to obtain the gateway. In case the secondary WAN fails, traffic may hit the policy route. Because there is no gateway specified and the route to the secondary WAN is removed by the link monitor, the policy route will by bypassed and traffic will continue through the primary WAN. This ensures that the policy route is not active when the link is down. 

# Security policies

When you create security policies, you need to configure duplicate policies to ensure that after traffic fails over WAN1, regular traffic is allowed to pass through WAN2, as it was with WAN1. This ensures that failover occurs with minimal effect to users. 

# Dynamic routing

Dynamic routing protocols attempt to build a map of the network topology to identify the best routes to reach different destinations. Instead of manually defining static routes, which is not scalable, dynamic routing typically involves defining neighbors and peer routers that share their network topology and routing updates with each other. Protocols like distance vector, link state, and path vector are used by popular routing protocols. FortiGate supports RIP, OSPF, BGP, and IS-IS, which are interoperable with other vendors. When different dynamic routing protocols are used, the administrative distance of each protocol helps the FortiGate decide which route to pick. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/b0c2ab1a36f0ca1f3683627d9f332d92e751a03f8222ce39cdd933cb9a175821.jpg)


Go to System $>$ Feature Visibility and enable Advanced Routing to configure dynamic routing options in the GUI. See Feature visibility on page 3855 for more information. 

Starting in 7.6.5, FortiGate models with 2 GB or 4 GB of RAM have optimized memory, and routing daemons are started only when routing configurations are detected. Routing daemons can be identified by following names: 

l nsm 

l bgpd 

l pdmd 

l pimd 

l ospfd 

l ospf6d 

l isisd 

l ripngd 

l pim6d 

When the routing daemons are running, you can list the processes with commands such as diagnose sys top and diagnose sys top-mem. 

This section includes: 

l RIP on page 554 

l OSPF on page 575 

l BGP on page 593 

l BFD on page 653 

l Routing objects on page 664 

To view the routing table and perform route look-ups in the GUI, go to Dashboard $>$ Network and expand the Routing widget. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/6d22e70ff7ad10591f077916c099c022553ca0cff8b775ba72d3c55290e3852d.jpg)


# To view the routing table in the CLI:

# get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF $= 0$ S\* 0.0.0.0/0 [5/0] via 192.168.0.1, wan1   
C 10.10.10.0/24 is directly connected, internal   
C 169.254.2.1/32 is directly connected, Dialup-test   
C 172.31.0.0/30 is directly connected, toKVM-MPLS   
C 172.31.0.1/32 is directly connected, toKVM-MPLS   
C 192.168.0.0/24 is directly connected, wan1   
O 192.168.2.0/24 [110/101] via 10.10.10.11, internal, 00:00:26 

```txt
S 192.168.20.0/24 [10/0] via 172.31.0.2, toKVM-MPLS [10/0] via 10.10.10.11, internal 
```

# RIP

Routing Information Protocol (RIP) is a distance-vector routing protocol that is intended for small and relatively homogeneous networks. It works well when there are minimal redundant paths and limited hop counts. FortiGate supports RIP version 1 (RFC 1058), RIP version 2 (RFC 2453), and RIPng (RFC 2080). 

# Basic configuration

To configure the FortiGate to participate in RIP using the most basic configurations in the GUI: 

1. Go to Network > RIP. 

2. Set the Version. 

3. Add the networks that the FortiGate will advertise in and that will participate in RIP. 

4. If the interface settings, such as passive interface, authentication, or enabling send/receive updates, must be edited, add the interfaces to the Interface table. 

5. Click Apply. 

To configure the FortiGate to participate in RIP using the most basic configurations in the CLI: 

```txt
config router rip  
config network  
edit 1  
set prefix < subnet> < netmask>  
next  
end  
config interface  
edit <interface>  
set receive-version 2  
set send-version 2  
next  
end  
end 
```

# Default route injection

Enabling Inject default route (default-information-originate) advertises a default route into the FortiGate's RIP network. 

To enable/disable default route injection in the GUI: 

1. Go to Network > RIP. 

2. Expand the Advanced Options. 

3. Enable/disable Inject Default Route. 

4. Click OK. 

# To enable/disable default route injection in the CLI:

```txt
config router rip set default-information-originate {enable | disable} end 
```

# Default metric

The default metric setting sets the default metric for all redistributed routes. If the default metric is set to five, and static routes are redistributed, then static routes have a metric of five. This value can be overridden by setting a specific metric value for a protocol. For example, the static route metric can be set to two, overriding the default metric. 

```txt
config router rip  
set default-metric 5  
config redistribute "static"  
set status enable  
set metric 2  
end  
end 
```

The default metric is five, but redistributed static routes have a metric of two. So, the default metric is overridden and the metric for redistributed static routes is two. 

# Timers

RIP uses the update, timeout, and garbage timers to regulate its performance. The default timer settings are effective in most configurations. When customizing the settings, you must ensure that the new settings are compatible with your local routers and access servers. 

Go to Network $> R I P$ and expand the Advanced Options to configure the timers in the GUI, or use the CLI: 

```txt
config router rip  
set timeout-timer <seconds>  
set update-timer <seconds>  
set garbage-timer <seconds>  
end 
```

# Update timer

The update timer sets the interval between routing updates. The default value is 30 seconds. Randomness is added to help prevent network congestion due to multiple routers trying to update their neighbors simultaneously. The update timer must be at least three times shorter than the timeout timer. 

If there is significant RIP traffic on the network, you can increase the update timer to send fewer updates. You must apply the same increase to all routers on the network to avoid timeouts that degrade your network speed. 

# Timeout timer

The timeout timer is the maximum amount of time that a reachable route is kept in the routing table since its last update. The default value is 180 seconds. If an update for the route is received before the timeout period elapses, then the timer is reset. The timeout timer should be at least three times longer than the update timer. 

If routers are not responding to updates in time, increasing the timeout timer can help. A longer timeout timer results in longer update periods, and the FortiGate could wait a considerable amount of time for all of the timers to expire on an unresponsive route. 

# Garbage timer

The garbage timer is the amount of time that the FortiGate advertises a route as unreachable before deleting the route from the routing table. The default value is 120 seconds. 

If the timer is short, older routes are removed from the routing table more quickly, resulting in a smaller routing table. This can be useful for large networks, or if the network changes frequently. 

# Authentication and key chain

RIP version 1 (RIPv1) has no authentication. RIP version 2 (RIPv2) uses text passwords or authentication keys to ensure that the routing information exchanged between routers is reliable. For authentication to work, both the sending and receiving routers must be set to use authentication and must be configured with the same password or keys. An authentication key that uses authentication key chains is more secure than a text password because the intervals when the key is valid can be configured. 

A key chain is a list of one or more authentication keys that each have send and receive lifetimes. Keys are used to authenticate routing packets only during the keys specified lifetimes. The FortiGate migrates from one key to the next according to the scheduled lifetimes. The sending and receiving routers should have synchronized system dates and times to ensure that both ends are using the same keys at the same times. You can overlap the key lifetimes to make sure that a key is always available, even if there is some difference in the system times. 

# To configure a text password in the GUI:

1. Go to Network > RIP. 

2. In the Interfaces table, click Create New, or edit an existing interface. 

3. Enable Authentication and select Text or MD5. 

4. Click Change, and enter the password. 

5. Configure the remaining settings as needed. 

6. Click OK. 

7. Click Apply. 

# To configure a text password in the CLI:

```tcl
config router rip  
config interface  
edit <interface>  
set auth-mode {text | md5}  
set auth-string ***  
next  
end  
end 
```

# To configure a key chain with two sequentially valid keys and use it in a RIP interface:

```tcl
config router key-chain  
edit rip_key  
config key  
edit 1  
set accept-l lifetime 09:00:00 23 02 2020 09:00:00 17 03 2020  
set send-l lifetime 09:00:00 23 02 2020 09:00:00 17 03 2020  
set key-string *****  
next  
edit 2  
set accept-l lifetime 09:01:00 17 03 2020 09:00:00 1 04 2020  
set send-l lifetime 09:01:00 17 03 2020 09:00:00 1 04 2020  
set key-string *****  
next  
end  
next 
```

```tcl
config router rip  
config interface  
edit port1  
set auth-keychain "rip_key"  
next  
end  
end 
```

# Passive RIP interfaces

By default, an active RIP interface keeps the FortiGate routing table current by periodically asking neighbors for routes and sending out route updates. This can generate a significant amount of extra traffic in a large network. 

A passive RIP interface listens to updates from other routers, but does not send out route updates. This can reduce network traffic when there are redundant routers in the network that would always send out essentially the same updates. 

This example shows how to configure a passive RIPv2 interface on port1 using MD5 authentication. 

# To configure a passive RIP interface in the GUI:

1. Go to Network > RIP. 

2. In the Interfaces table, click Create New. 

3. Set Interface to the required interface. 

4. Enable Passive. 

5. Enable Authentication and set it to MD5. 

6. Click Change and enter a password. 

7. Set Receive Version to 2. 

8. Click OK. 

# To configure a passive RIP interface in the CLI:

```tcl
config router rip  
set passive-interface "port1"  
config interface  
edit "port1"  
set auth-mode md5  
set auth-string ***  
set receive-version 2  
set send-version 2  
next  
end  
end 
```

# RIP and IPv6

RIP next generation (RIPng) is an extension of RIPv2 that includes support for IPv6. See Basic RIPng example on page 572 and IPv6 tunneling on page 840 for more information. 

# Basic RIP example

In this example, a medium-sized network is configured using RIPv2. 

l Two core routers, RIP Router2 and RIP Router3, connect to the ISP router for two redundant paths to the internet. 

l Two other routers, RIP Router1 and RIP Router4, connect to the two core routers and to different local networks. 

l The ISP router is using RIP for its connections to the core routers, and redistributes its default route to the network - that is, default route injection is enabled. 

l The ISP router uses NAT and has a static route to the internet. None of the other routers use NAT or static routes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/06306f2e0711aeda658ebb343a02db10f1c098bd482030b179a46fd8cd1b2a05.jpg)


All of the FortiGate routers are configured as shown, using netmask 255.255.255.0. Firewall policies have been configured to allow the required traffic to flow across the interfaces. 

<table><tr><td>Router</td><td>Interface</td><td>Interface name</td><td>IP address</td></tr><tr><td rowspan="3">Router1</td><td>port1</td><td>LoSales</td><td>10.11.101.101</td></tr><tr><td>port2</td><td>vd12link0</td><td>10.11.201.101</td></tr><tr><td>port3</td><td>vd13link0</td><td>10.11.202.101</td></tr><tr><td rowspan="4">Router2</td><td>port1</td><td>vd23link0</td><td>10.12.101.102</td></tr><tr><td>port2</td><td>vd12link1</td><td>10.11.201.102</td></tr><tr><td>port3</td><td>vd42link1</td><td>10.14.201.102</td></tr><tr><td>port4</td><td>vdr2link1</td><td>172.20.120.102</td></tr><tr><td rowspan="4">Router3</td><td>port1</td><td>vd23link1</td><td>10.12.101.103</td></tr><tr><td>port2</td><td>vd13link1</td><td>10.11.202.103</td></tr><tr><td>port3</td><td>vd43link1</td><td>10.14.202.103</td></tr><tr><td>port4</td><td>vdr3link1</td><td>172.20.121.103</td></tr><tr><td rowspan="3">Router4</td><td>port1</td><td>LoAccounting</td><td>10.14.101.104</td></tr><tr><td>port2</td><td>vd42link0</td><td>10.14.201.104</td></tr><tr><td>port3</td><td>vd43link0</td><td>10.14.202.104</td></tr><tr><td rowspan="3">ISP Router</td><td>port1</td><td>port1</td><td>To internet</td></tr><tr><td>port2</td><td>vdr2link0</td><td>172.20.120.5</td></tr><tr><td>port3</td><td>vdr3link0</td><td>172.20.121.5</td></tr></table>

After configuring each router, you can check the status of the connections by viewing the RIP database, RIP interfaces, and routing table. See Verifying the configuration on page 565. 

After the network is configured, you can test it to ensure that when network events occur, such as a downed link, routing updates are triggered and converge as expected. See Testing the configuration and routing changes on page 569. 

# ISP router

# To configure the ISP Router in the GUI:

1. Go to Network > RIP. 

2. Set the Version to 2. 

3. Under Networks, add two networks: 

l 172.20.120.0/255.255.255.0 

l 172.20.121.0/255.255.255.0 

4. Add the interfaces: 

a. In the Interfaces table, click Create New. 

b. Set Interface to port2. 

c. Leave the remaining settings as their default values. 

d. Click OK. 

e. Repeat these steps for port3. 

5. Under Advanced Options, enable Inject Default Route. 

This setting allows the ISP router to share its default 0.0.0.0 routes with other routers in the RIP network. 

6. Click Apply. 

# To configure the ISP Router in the CLI:

```tcl
config router rip  
set default-information-originate enable  
config network  
edit 1  
    set prefix 172.20.121.0 255.255.255.0  
    next  
edit 2  
    set prefix 172.20.120.0 255.255.255.0  
    next  
end  
config interface  
edit "port2"  
    set receive-version 2  
    set send-version 2  
    next  
edit "port3"  
    set receive-version 2  
    set send-version 2  
    next 
```

```txt
end end 
```

# Router2 and Router3

Router2 and Router3 RIP configurations have different IP addresses, but are otherwise the same. 

# To configure Router2 and Router3 in the GUI:

1. Go to Network $> R I P$ . 

2. Set the Version to 2. 

3. Under Networks, add the IP addresses for each port: 

<table><tr><td rowspan="4">Router2</td><td>10.12.101.0/255.255.255.0</td></tr><tr><td>10.11.201.0/255.255.255.0</td></tr><tr><td>10.14.201.0/255.255.255.0</td></tr><tr><td>172.20.120.0/255.255.255.0</td></tr><tr><td rowspan="4">Router3</td><td>10.12.101.0/255.255.255.0</td></tr><tr><td>10.11.202.0/255.255.255.0</td></tr><tr><td>10.14.202.0/255.255.255.0</td></tr><tr><td>172.20.121.0/255.255.255.0</td></tr></table>

4. Add the interfaces: 

a. In the Interfaces table, click Create New. 

b. Set Interface to port1. 

c. Leave the remaining settings as their default values. 

d. Click OK. 

e. Repeat these steps for port2, port3, and port4. 

5. Click Apply. 

# To configure Router2 in the CLI:

```tcl
config router rip  
config network  
edit 1  
set prefix 10.12.101.0 255.255.255.0  
next  
edit 2  
set prefix 10.11.201.0 255.255.255.0  
next  
edit 3  
set prefix 10.14.201.0 255.255.255.0  
next  
edit 4 
```

```txt
set prefix 172.20.120.0 255.255.255.0  
next  
end  
config interface  
edit "port1"  
set receive-version 2  
set send-version 2  
next  
edit "port2"  
set receive-version 2  
set send-version 2  
next  
edit "port3"  
set receive-version 2  
set send-version 2  
next  
edit "port4"  
set receive-version 2  
set send-version 2  
next  
end  
end 
```


To configure Router3 in the CLI:


```tcl
config router rip  
config network  
edit 1  
    set prefix 10.12.101.0 255.255.255.0  
next  
edit 2  
    set prefix 10.11.202.0 255.255.255.0  
next  
edit 3  
    set prefix 10.14.202.0 255.255.255.0  
next  
edit 4  
    set prefix 172.20.121.0 255.255.255.0  
next  
end  
config interface  
edit "port1"  
    set receive-version 2  
    set send-version 2  
next  
edit "port2"  
    set receive-version 2  
    set send-version 2  
next  
edit "port3"  
    set receive-version 2  
    set send-version 2 
```

```txt
next edit "port4" set receive-version 2 set send-version 2 next end end 
```

# Router1 and Router4

Router1 and Router4 RIP configurations have different IP addresses, but are otherwise the same. 

# To configure Router1 and Router4 in the GUI:

1. Go to Network > RIP. 

2. Set the Version to 2. 

3. Under Networks, add the IP addresses for each port: 

<table><tr><td rowspan="3">Router1</td><td>10.11.101.0/255.255.255.0</td></tr><tr><td>10.11.201.0/255.255.255.0</td></tr><tr><td>10.11.202.0/255.255.255.0</td></tr><tr><td rowspan="3">Router4</td><td>10.14.101.0/255.255.255.0</td></tr><tr><td>10.14.201.0/255.255.255.0</td></tr><tr><td>10.14.202.0/255.255.255.0</td></tr></table>

4. Add the interfaces: 

a. In the Interfaces table, click Create New. 

b. Set Interface to port1. 

c. For port1 only, enable Passive. 

d. Leave the remaining settings as their default values. 

e. Click OK. 

f. Repeat these steps for port2 and port3, making sure that Passive is disabled. 

5. Click Apply. 

# To configure Router1 in the CLI:

```txt
config router rip  
config network  
edit 1  
set prefix 10.11.101.0 255.255.255.0  
next  
edit 2  
set prefix 10.11.201.0 255.255.255.0  
next  
edit 3 
```

```txt
set prefix 10.11.202.0 255.255.255.0   
next   
end   
set passive-interface "port1"   
config interface edit "port1" set receive-version 2 set send-version 2 next edit "port2" set receive-version 2 set send-version 2 next edit "port3" set receive-version 2 set send-version 2 next   
end 
```


To configure Router4 in the CLI:


```tcl
config router rip  
config network  
edit 1  
set prefix 10.14.101.0 255.255.255.0  
next  
edit 2  
set prefix 10.14.201.0 255.255.255.0  
next  
edit 3  
set prefix 10.14.202.0 255.255.255.0  
next  
end  
set passive-interface "port1"  
config interface  
edit "port1"  
set receive-version 2  
set send-version 2  
next  
edit "port2"  
set receive-version 2  
set send-version 2  
next  
edit "port3"  
set receive-version 2  
set send-version 2  
next  
end 
```

# Verifying the configuration

The interface's names are shown in the debugs. The same commands should also be run on the other routers. 

# To verify the configuration after the ISP router, Router2, and Route3 have been configured:

This verification can be done after the ISP router, Router2, and Router3 have been configured. Only Router2's debugs are shown. 

1. Check the RIP interface information: 

```txt
get router info rip interface   
Router2 is up, line protocol is up RIP is not enabled on this interface   
ssl.Router2 is up, line protocol is up RIP is not enabled on this interface   
vdr2link1 is up, line protocol is up Routing Protocol: RIP Receive RIPv2 packets only Send RIPv2 packets only Passive interface: Disabled Split horizon: Enabled with Poisoned Reversed IP interface address: 172.20.120.102/24   
vd12link1 is up, line protocol is up Routing Protocol: RIP Receive RIPv2 packets only Send RIPv2 packets only Passive interface: Disabled Split horizon: Enabled with Poisoned Reversed IP interface address: 10.11.201.102/24   
vd42link1 is up, line protocol is up Routing Protocol: RIP Receive RIPv2 packets only Send RIPv2 packets only Passive interface: Disabled Split horizon: Enabled with Poisoned Reversed IP interface address: 10.14.201.102/24   
vd23link0 is up, line protocol is up Routing Protocol: RIP Receive RIPv2 packets only Send RIPv2 packets only Passive interface: Disabled Split horizon: Enabled with Poisoned Reversed IP interface address: 10.12.101.102/24 
```

RIP starts exchanging routes as soon as the networks are added to the Router2 and Router3 configurations because the RIP interfaces are active by default, and start sending and receiving 

RIP updates when a matching interface on the subnet is found. The interface configuration allows the interface settings to be fine tuned, in this case to specify only RIPv2 support. 

2. Check the RIP database: 

```txt
get router info rip database Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel, C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP Network Next Hop Metric From If Time 0.0.0.0/0 172.20.120.5 2 172.20.120.5 vdr2link1 02:55 Rc 10.11.201.0/24 1 1 vd12link1 10.11.202.0/24 10.12.101.103 2 10.12.101.103 vd23link0 02:33 Rc 10.12.101.0/24 1 1 vd23link0 Rc 10.14.201.0/24 1 1 vd42link1 10.14.202.0/24 10.12.101.103 2 10.12.101.103 vd23link0 02:33 Rc 172.20.120.0/24 1 1 vdr2link1 10.12.101.103 2 10.12.101.103 vd23link0 02:33 
```

3. Check the routing table: 

# get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF $= 0$ R\* 0.0.0.0/0 [120/2] via 172.20.120.5, vdr2link1, 13:37:23   
C 10.11.201.0/24 is directly connected, vd12link1   
R 10.11.202.0/24 [120/2] via 10.12.101.103, vd23link0, 14:10:01   
C 10.12.101.0/24 is directly connected, vd23link0   
C 10.14.201.0/24 is directly connected, vd42link1   
R 10.14.202.0/24 [120/2] via 10.12.101.103, vd23link0, 14:10:01   
C 172.20.120.0/24 is directly connected, vdr2link1   
R 172.20.121.0/24 [120/2] via 10.12.101.103, vd23link0, 13:20:36 

Router2 has learned the default gateway from the ISP router, and has learned of other networks from Router3. 

4. If firewall policies are correctly configured, the outside network can be reached: 

execute ping-options source 10.11.201.102 # execute ping 8.8.8.8 PING 8.8.8.8 (8.8.8.8): 56 data bytes 64 bytes from 8.8.8.8: icmp_seq=0 ttl=115 time=4.5 ms 64 bytes from 8.8.8.8: icmp_seq=1 ttl=115 time=4.2 ms 64 bytes from 8.8.8.8: icmp_seq=2 ttl=115 time=4.2 ms 64 bytes from 8.8.8.8: icmp_seq=3 ttl=115 time=4.2 ms 64 bytes from 8.8.8.8: icmp_seq=4 ttl=115 time=4.1 ms --- 8.8.8.8 ping statistics --- 5 packets transmitted, 5 packets received, $0\%$ packet loss round-trip min/avg/max = 4.1/4.2/4.5 ms 

```txt
execute traceroute 8.8.8.8  
traceroute to 8.8.8.8 (8.8.8.8), 32 hops max, 3 probe packets per hop, 84 byte packets  
1 172.20.120.5 0.101 ms 0.030 ms 0.014 ms  
2 172.16.151.1 0.169 ms 0.144 ms 0.131 ms  
3 * * * 
```

# To verify the configuration after Router1 and Router4 have also been configured:

This verification can be done after Router1 and Router4 have been configured. Only Router1's debugs are shown. 

# 1. Check the RIP interface information:

```txt
get router info rip interface   
Router1 is up, line protocol is up RIP is not enabled on this interface   
ssl.Router1 is up, line protocol is up RIP is not enabled on this interface   
vd12link0 is up, line protocol is up Routing Protocol: RIP Receive RIPv2 packets only Send RIPv2 packets only Passive interface: Disabled Split horizon: Enabled with Poisoned Reversed IP interface address: 10.11.201.101/24   
vd13link0 is up, line protocol is up Routing Protocol: RIP Receive RIPv2 packets only Send RIPv2 packets only Passive interface: Disabled Split horizon: Enabled with Poisoned Reversed IP interface address: 10.11.202.101/24   
LoSales is up, line protocol is up Routing Protocol: RIP Receive RIPv2 packets only Send RIPv2 packets only Passive interface: Enabled Split horizon: Enabled with Poisoned Reversed IP interface address: 10.11.101.101/24 127.0.0.1/8 
```

# 2. Check the RIP database:

```txt
get router info rip database   
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel, C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP Network Next Hop Metric From If Time R 0.0.0.0/0 10.11.202.103 3 10.11.202.103 vd13link0 02:35 Rc 10.11.101.0/24 1 LoSales 
```

```txt
Rc 10.11.201.0/24 1 vd12link0  
Rc 10.11.202.0/24 1 vd13link0  
R 10.12.101.0/24 10.11.202.103 2 10.11.202.103 vd13link0 02:35  
R 10.14.101.0/24 10.11.202.103 3 10.11.202.103 vd13link0 02:35  
R 10.14.201.0/24 10.11.201.102 2 10.11.201.102 vd12link0 02:30  
R 10.14.202.0/24 10.11.202.103 2 10.11.202.103 vd13link0 02:35  
R 172.20.120.0/24 10.11.201.102 2 10.11.201.102 vd12link0 02:30  
R 172.20.121.0/24 10.11.202.103 2 10.11.202.103 vd13link0 02:35 
```


3. Check the routing table:


# get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF $= 0$ R\* 0.0.0.0/0 [120/3] via 10.11.202.103, vd13link0, 00:09:42   
C 10.11.101.0/24 is directly connected, LoSales   
C 10.11.201.0/24 is directly connected, vd12link0   
C 10.11.202.0/24 is directly connected, vd13link0   
R 10.12.101.0/24 [120/2] via 10.11.202.103, vd13link0, 00:09:42   
R 10.14.101.0/24 [120/3] via 10.11.202.103, vd13link0, 00:09:42   
R 10.14.201.0/24 [120/2] via 10.11.201.102, vd12link0, 00:09:42   
R 10.14.202.0/24 [120/2] via 10.11.202.103, vd13link0, 00:09:42   
R 172.20.120.0/24 [120/2] via 10.11.201.102, vd12link0, 00:09:42   
R 172.20.121.0/24 [120/2] via 10.11.202.103, vd13link0, 00:09:42 

4. If firewall policies are correctly configured, the accounting network and the internet are reachable from the sales network: 

execute ping-options source 10.11.101.101  
# execute ping 10.14.101.104  
PING 10.14.101.104 (10.14.101.104): 56 data bytes  
64 bytes from 10.14.101.104: icmp_seq=0 ttl=254 time=0.1 ms  
64 bytes from 10.14.101.104: icmp_seq=1 ttl=254 time=0.0 ms  
64 bytes from 10.14.101.104: icmp_seq=2 ttl=254 time=0.0 ms  
64 bytes from 10.14.101.104: icmp_seq=3 ttl=254 time=0.0 ms  
64 bytes from 10.14.101.104: icmp_seq=4 ttl=254 time=0.0 ms  
--- 10.14.101.104 ping statistics ---  
5 packets transmitted, 5 packets received, $0\%$ packet loss  
round-trip min/avg/max = 0.0/0.0/0.1 ms 

```txt
execute traceroute 10.14.101.104  
traceroute to 10.14.101.104 (10.14.101.104), 32 hops max, 3 probe packets per hop, 84 byte packets  
1 10.11.202.103 0.079 ms 0.029 ms 0.013 ms  
2 10.14.101.104 0.043 ms 0.020 ms 0.010 ms 
```

execute ping 8.8.8.8  
PING 8.8.8.8 (8.8.8.8): 56 data bytes  
64 bytes from 8.8.8.8: icmp_seq=0 ttl=114 time=4.3 ms  
64 bytes from 8.8.8.8: icmp_seq=1 ttl=114 time=4.1 ms  
--- 8.8.8.8 ping statistics ---  
2 packets transmitted, 2 packets received, $0\%$ packet loss  
round-trip min/avg/max = 4.1/4.2/4.3 ms 

```txt
execute traceroute 8.8.8.8  
traceroute to 8.8.8.8 (8.8.8.8), 32 hops max, 3 probe packets per hop, 84 byte packets  
1 10.11.202.103 0.094 ms 0.036 ms 0.030 ms  
2 172.20.121.5 0.216 ms 0.045 ms 0.038 ms 
```

# Testing the configuration and routing changes

After the network is configured, test it to ensure that when network events occur, such as a downed link, routing updates are triggered and converge as expected. 

In the following examples, we disable certain links to simulate network outages, then verify that routing and connectivity is restored after the updates have converged. 

# Example 1 - ISP router port3 interface goes down

In this example, a link outage occurs on port3 of the ISP router. Consequently, all routers must use Router2, and not Router3, to reach the internet. Note the RIP database before and after the link failure, and the time taken for the route updates to propagate and return to a functioning state. 

Router4's debugs are shown. 

Before: 

```markdown
# get router info rip database
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel,
C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP
Network Next Hop Metric From If Time
R 0.0.0.0/0 10.14.202.103 3 10.14.202.103 vd43link0 02:31
R 10.11.101.0/24 10.14.202.103 3 10.14.202.103 vd43link0 02:31
R 10.11.201.0/24 10.14.201.102 2 10.14.201.102 vd42link0 02:47
R 10.11.202.0/24 10.14.202.103 2 10.14.202.103 vd43link0 02:31
R 10.12.101.0/24 10.14.202.103 2 10.14.202.103 vd43link0 02:31
Rc 10.14.101.0/24 1 1 LoAccounting
Rc 10.14.201.0/24 1 1 vd42link0
Rc 10.14.202.0/24 1 1 vd43link0
R 172.20.120.0/24 10.14.201.102 2 10.14.201.102 vd42link0 02:47
R 172.20.121.0/24 10.14.202.103 2 10.14.202.103 vd43link0 02:31 
```

```markdown
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
0 - OSPF, IA - OSPF inter area
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
E1 - OSPF external type 1, E2 - OSPF external type 2
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area 
```

```txt
\* - candidate default   
Routing table for VRF=0   
R\* 0.0.0.0/0 [120/3] via 10.14.202.103, vd43link0, 02:45:15   
R 10.11.101.0/24 [120/3] via 10.14.202.103, vd43link0, 02:44:49   
R 10.11.201.0/24 [120/2] via 10.14.201.102, vd42link0, 02:45:15   
R 10.11.202.0/24 [120/2] via 10.14.202.103, vd43link0, 02:45:15   
R 10.12.101.0/24 [120/2] via 10.14.202.103, vd43link0, 02:45:15   
C 10.14.101.0/24 is directly connected, LoAccounting   
C 10.14.201.0/24 is directly connected, vd42link0   
C 10.14.202.0/24 is directly connected, vd43link0   
R 172.20.120.0/24 [120/2] via 10.14.201.102, vd42link0, 02:45:15   
R 172.20.121.0/24 [120/2] via 10.14.202.103, vd43link0, 02:45:15 
```

```markdown
# execute traceroute 8.8.8.8
traceroute to 8.8.8.8 (8.8.8.8), 32 hops max, 3 probe packets per hop, 84 byte packets
1 10.14.202.103 0.187 ms 0.054 ms 0.030 ms
2 172.20.121.5 0.117 ms 0.062 ms 0.040 ms
3 *** 
```

# After:

l You might see different routes, and the routes might change, while convergence is occurring. During convergence, the metric for your default route increases to 16. 

```txt
get router info rip database Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel, C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP Network Next Hop Metric From If Time R 0.0.0.0/0 10.14.202.103 16 10.14.202.103 vd43link0 01:50 
```

l After convergence is complete, the RIP database will look similar to the following: 

```txt
# get router info rip database
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel,
C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP
Network Next Hop Metric From If Time
R 0.0.0.0/0 10.14.201.102 3 10.14.201.102 vd42link0 02:53
R 10.11.101.0/24 10.14.202.103 3 10.14.202.103 vd43link0 03:00
R 10.11.201.0/24 10.14.201.102 2 10.14.201.102 vd42link0 02:53
R 10.11.202.0/24 10.14.202.103 2 10.14.202.103 vd43link0 03:00
R 10.12.101.0/24 10.14.202.103 2 10.14.202.103 vd43link0 03:00
Rc 10.14.101.0/24 1 LoAccounting
Rc 10.14.201.0/24 1 vd42link0
Rc 10.14.202.0/24 1 vd43link0
R 172.20.120.0/24 10.14.201.102 2 10.14.201.102 vd42link0 02:53 
```

l The default router should point to Router2, with the same number of hops: 

```txt
get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O-OSPF, IA-OSPF inter area N1-OSPF NSSA external type 1,N2-OSPF NSSA external type 2 E1-OSPF external type 1,E2-OSPF external type 2 
```

```txt
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area * - candidate default  
Routing table for VRF=0  
R* 0.0.0.0/0 [120/3] via 10.14.201.102, vd42link0, 00:05:24  
R 10.11.101.0/24 [120/3] via 10.14.202.103, vd43link0, 02:58:13  
R 10.11.201.0/24 [120/2] via 10.14.201.102, vd42link0, 02:58:39  
R 10.11.202.0/24 [120/2] via 10.14.202.103, vd43link0, 02:58:39  
R 10.12.101.0/24 [120/2] via 10.14.202.103, vd43link0, 02:58:39  
C 10.14.101.0/24 is directly connected, LoAccounting  
C 10.14.201.0/24 is directly connected, vd42link0  
C 10.14.202.0/24 is directly connected, vd43link0  
R 172.20.120.0/24 [120/2] via 10.14.201.102, vd42link0, 02:58:39 
```

```txt
execute traceroute 8.8.8.8  
traceroute to 8.8.8.8 (8.8.8.8), 32 hops max, 3 probe packets per hop, 84 byte packets  
1 10.14.201.102 0.167 ms 0.063 ms 0.029 ms  
2 172.20.120.5 0.117 ms 0.073 ms 0.041 ms  
3 172.16.151.1 0.303 ms 0.273 ms 0.253 ms 
```

# Example 2- Additional link failures on Router2

In addition to the link failure on the ISP router in example, port1 and port3 on Router2 have also failed. This means that Router4 must go through Router3, Router1, Router2, then the ISP router to reach the internet. Note that, for a period of time, some routes' metrics increase to 16. If no better routes are found for these networks, then they eventually disappear. 

After the convergence completes, the RIP database and routing table on Router4 should resemble the following: 

```txt
# get router info rip database
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel,
C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP
Network Next Hop Metric From If Time
R 0.0.0.0/0 10.14.202.103 5 10.14.202.103 vd43link0 02:54
R 10.11.101.0/24 10.14.202.103 3 10.14.202.103 vd43link0 02:54
R 10.11.201.0/24 10.14.202.103 3 10.14.202.103 vd43link0 02:54
R 10.11.202.0/24 10.14.202.103 2 10.14.202.103 vd43link0 02:54
Rc 10.14.101.0/24 1 LoAccounting
Rc 10.14.202.0/24 1 vd43link0
R 172.20.120.0/24 10.14.202.103 4 10.14.202.103 vd43link0 02:54 
```

# get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP 0 - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF $= 0$ R\* 0.0.0.0/0 [120/5] via 10.14.202.103, vd43link0, 00:03:54   
R 10.11.101.0/24 [120/3] via 10.14.202.103, vd43link0, 03:10:12   
R 10.11.201.0/24 [120/3] via 10.14.202.103, vd43link0, 00:03:54 

R 10.11.202.0/24 [120/2] via 10.14.202.103, vd43link0, 03:10:38 

10.14.101.0/24 is directly connected, LoAccounting 

C 10.14.202.0/24 is directly connected, vd43link0 

R 172.20.120.0/24 [120/4] via 10.14.202.103, vd43link0, 00:03:54 

Reaching the internet on the default gateway now requires five hops from Router4: 

# execute traceroute 8.8.8.8 

traceroute to 8.8.8.8 (8.8.8.8), 32 hops max, 3 probe packets per hop, 84 byte packets 

1 10.14.202.103 0.087 ms 0.026 ms 0.012 ms 

2 10.11.202.101 0.045 ms 0.024 ms 0.025 ms 

3 10.11.201.102 0.048 ms 0.024 ms 0.015 ms 

4 172.20.120.5 0.050 ms 0.028 ms 0.019 ms 

5 * * * 

# Basic RIPng example

In this example, a small network is configured with RIP next generation (RIPng). Two FortiGates are connected to the internal network and the ISP, providing some redundancy to help ensure that the internal network can always reach the internet. 

The FortiGates are running in NAT mode with VDOMs disabled, and firewall policies have already been configured to allow traffic to flow across the interfaces. 

All of the internal computers and other network devices support IPv6 addressing and are running RIPng (where applicable), so no static routing is required. Internal network devices only need to know the FortiGate's internal interface network addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/0564aba8021b87490a955a96d9cdf765feb13906f884a20996a3bdb8381d176b.jpg)


<table><tr><td>Router</td><td>Interface (alias)</td><td>IPv6 address</td></tr><tr><td rowspan="2">Router1</td><td>port1 (internal)</td><td>2002:A0B:6565:0:0:0:0:0</td></tr><tr><td>port2 (ISP)</td><td>2002:AC14:7865:0:0:0:0:0</td></tr><tr><td rowspan="2">Router2</td><td>port1 (internal)</td><td>2002:A0B:6566:0:0:0:0:0</td></tr><tr><td>port2 (ISP)</td><td>2002:AC14:7866:0:0:0:0:0</td></tr></table>

On each FortiGate, the interfaces are configured first, and then RIPng. No redistribution or authentication is configured. 

In the RIPng configuration, only the interface names are required. The ISP router and the other FortiGate are configured as neighbors. Declaring the neighbors reduces the discovery traffic when the routers start. 

There is no specific command to include a subnet in the RIP broadcast, and RIPng can only be configured using the CLI. 

# To configure Router1:

1. Configure the interfaces: 

```txt
config system interface  
edit port1  
set allowaccess ping https ssh  
set type physical  
set description "Internal RnD network"  
set alias "internal"  
config ipv6  
set ip6-address 2002:a0b:6565::/0  
end  
next  
edit port2  
set allowaccess ping https ssh  
set type physical  
set description "ISP and Internet"  
set alias "ISP"  
config ipv6  
set ip6-address 2002:ac14:7865::/0  
end  
next  
end 
```

2. Configure RIPng: 

```txt
config router ripng   
config neighbor edit 1 set ip6 2002:a0b:6566:: set interface port1 next edit 2 set ip6 2002:ac14:7805:: set interface port2 next end config interface edit port1 next edit port2 next end 
```

# To configure Router2:

1. Configure the interfaces: 

```txt
config system interface edit port1 
```

```txt
set allowaccess ping https ssh  
set type physical  
set description "Internal RnD network"  
set alias "internal"  
config ipv6  
    set ip6-address 2002:a0b:6566::/0  
end  
next  
edit port2  
    set allowaccess ping https ssh  
    set type physical  
    set description "ISP and Internet"  
    set alias "ISP"  
    config ipv6  
    set ip6-address 2002:ac14:7866::/0  
end  
next  
end 
```

# 2. Configure RIPng:

```txt
config router ripng   
config neighbor edit 1 set ip6 2002:a0b:6565:: set interface port1 next edit 2 set ip6 2002:ac14:7805:: set interface port2 next end config interface edit port1 next edit port2 next end 
```

# Testing the configuration

The following commands can be used to check the RIPng information on the FortiGates, and can help track down issues: 

To view the local scope IPv6 addresses used as next-hops by RIPng on the FortiGate: 

```txt
diagnose ipv6 address list 
```

# To view IPv6 addresses that are installed in the routing table:

# diagnose ipv6 route list 

# To view the IPv6 routing table:

# get router info6 routing-table 

This information is similar to the diagnose ipv6 route list command, but it is presented in an easier to read format. 

# To view the brief output on the RIP information for the interface listed:

# get router info6 rip interface external 

This includes information such as, if the interface is up or down, what routing protocol is being used, and whether passive interface or split horizon is enabled. 

# OSPF

Open Shortest Path First (OSPF) is a link state routing protocol that is commonly used in large enterprise networks with L3 switches, routers, and firewalls from multiple vendors. It can quickly detect link failures, and converge network traffic without networking loops. It also has features to control which routes are propagated, allowing for smaller routing tables, and provides better load balancing on external links when compared to other routing protocols. 

To configure OSPF in the GUI, go to Network > OSPF: 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>Router ID</td><td>A unique ID to identify your router in the network, typically in the format x.x.x.x.</td></tr><tr><td>Areas</td><td>The areas that the router is part of. For each are area, define the Area ID, Type, and Authentication method.</td></tr><tr><td>Networks</td><td>The networks that OSPF is enabled in, and the area that they belong to.</td></tr><tr><td>Interfaces</td><td>OSPF interfaces for transmitting and receiving packets. Configure interface properties, such as Network Type, Cost, Hello interval, and others.</td></tr><tr><td>Advanced Options</td><td>Settings for Inject Default Route, Passive Interfaces, and Redistribute. Redistribution can be enabled by protocol and the metric for each protocol can be configured.</td></tr></table>

This section includes the following topics: 

l Basic OSPF example on page 576 

l OSPFv3 neighbor authentication on page 587 

l OSPF graceful restart upon a topology change on page 589 

l OSPF link detection customization on page 593 

# Basic OSPF example

In this example, three FortiGate devices are configured in an OSPF network. 

l Router1 is the Designated Router (DR). It has the highest priority and the lowest IP address, to ensure that it becomes the DR. 

l Router2 is the Backup Designated Router (BDR). It has a high priority to ensure that it becomes the BDR. 

l Router3 is the Autonomous System Border Router (ASBR). It routes all traffic to the ISP BGP router for internet access. It redistributes routes from BGP and advertises a default route to its neighbors. It can allow different types of routes, learned outside of OSPF, to be used in OSPF. Different metrics can be assigned to these routes to make them more or less preferred than regular OSPF routes. Route maps could be used to further control what prefixes are advertised or received from the ISP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/8de2713e60d112582e62a915851f8014ba65e5437a569170289f5b495569d007.jpg)


<table><tr><td>FortiGate</td><td>Interface</td><td>IP address</td></tr><tr><td rowspan="3">Router1 (DR)</td><td>port1</td><td>10.11.101.1</td></tr><tr><td>port2</td><td>10.11.102.1</td></tr><tr><td>port3</td><td>192.168.102.1</td></tr><tr><td rowspan="3">Router2 (BDR)</td><td>port1</td><td>10.11.101.2</td></tr><tr><td>port2</td><td>10.11.103.2</td></tr><tr><td>port3</td><td>192.168.103.2</td></tr><tr><td rowspan="3">Router3 (ASBR)</td><td>port1</td><td>10.11.102.3</td></tr><tr><td>port2</td><td>10.11.103.3</td></tr><tr><td>port3</td><td>172.20.120.3</td></tr></table>

l Firewall policies are already configured to allow unfiltered traffic in both directions between all of the connected interfaces. 

l The interfaces are already configured, and NAT is only used for connections to public networks. The costs for all of the interfaces is left at 0. 

l The OSPF network belongs to Area 0, and is not connected to any other OSPF networks. All of the routers are part of the backbone 0.0.0.0 area, so no inter-area communications are needed. 

l Router3 redistributes BGP routes into the OSPF AS and peers with the ISP BGP Router over eBGP. For information about configuring BGP, see BGP on page 593. 

l The advertised networks - 10.11.101.0, 10.11.102.0, and 10.11.103.0 - are summarized by 10.11.0.0/16. Additional networks are advertised individually by the /24 subnet. 

# Router1

# To configure Router1 in the GUI:

1. Go to Network > OSPF. 

2. Set Router ID to 10.11.101.1. 

3. In the Areas table, click Create New and set the following: 

<table><tr><td>Area ID</td><td>0.0.0.0</td></tr><tr><td>Type</td><td>Regular</td></tr><tr><td>Authentication</td><td>None</td></tr></table>

4. Click OK. 

5. In the Networks table, click Create New and set the following: 

<table><tr><td>Area</td><td>0.0.0.0</td></tr><tr><td>IP/Netmask</td><td>10.11.0.0 255.255.0.0</td></tr></table>

6. Click OK. 

7. In the Networks table, click Create New again and set the following: 

<table><tr><td>Area</td><td>0.0.0.0</td></tr><tr><td>IP/Netmask</td><td>192.168.102.0 255.255.255.0</td></tr></table>

8. Click OK. 

9. In the Interfaces table, click Create New and set the following: 

<table><tr><td>Name</td><td>Router1-Internal-DR</td></tr><tr><td>Interface</td><td>port1</td></tr><tr><td>Cost</td><td>0</td></tr><tr><td>Priority</td><td>255</td></tr><tr><td>Authentication</td><td>None</td></tr><tr><td>Timers</td><td>• Hello Interval: 10
• Dead Interval: 40</td></tr></table>

10. Click OK. 

11. In the Interfaces table, click Create New again and set the following: 

<table><tr><td>Name</td><td>Router1-External</td></tr><tr><td>Interface</td><td>port2</td></tr><tr><td>Cost</td><td>0</td></tr><tr><td>Authentication</td><td>None</td></tr><tr><td>Timers</td><td>Hello Interval: 10
Dead Interval: 40</td></tr></table>

12. Click OK. 

13. Click Apply. 


To configure Router1 in the CLI:


```tcl
config router ospf  
set router-id 10.11.101.1  
config area  
edit 0.0.0.0  
next  
end  
config ospf-interface  
edit "Router1-Internal-DR"  
set interface "port1"  
set priority 255  
set dead-interval 40  
set hello-interval 10  
next  
edit "Router1-External"  
set interface "port2"  
set dead-interval 40  
set hello-interval 10  
next  
end  
config network  
edit 1  
set prefix 10.11.0.0 255.255.0.0  
next  
edit 2  
set prefix 192.168.102.0 255.255.255.0  
next  
end 
```

# Router2

# To configure Router2 in the GUI:

1. Go to Network > OSPF. 

2. Set Router ID to 10.11.101.2. 

3. In the Areas table, click Create New and set the following: 

<table><tr><td>Area ID</td><td>0.0.0.0</td></tr><tr><td>Type</td><td>Regular</td></tr><tr><td>Authentication</td><td>None</td></tr></table>

4. Click OK. 

5. In the Networks table, click Create New and set the following: 

<table><tr><td>Area</td><td>0.0.0.0</td></tr><tr><td>IP/Netmask</td><td>10.11.0.0 255.255.0.0</td></tr></table>

6. Click OK. 

7. In the Networks table, click Create New again and set the following: 

<table><tr><td>Area</td><td>0.0.0.0</td></tr><tr><td>IP/Netmask</td><td>192.168.103.0 255.255.255.0</td></tr></table>

8. Click OK. 

9. In the Interfaces table, click Create New and set the following: 

<table><tr><td>Name</td><td>Router2-Internal</td></tr><tr><td>Interface</td><td>port1</td></tr><tr><td>Cost</td><td>0</td></tr><tr><td>Priority</td><td>250</td></tr><tr><td>Authentication</td><td>None</td></tr><tr><td>Timers</td><td>• Hello Interval: 10
• Dead Interval: 40</td></tr></table>

10. Click OK. 

11. In the Interfaces table, click Create New again and set the following: 

<table><tr><td>Name</td><td>Router2-External</td></tr><tr><td>Interface</td><td>port2</td></tr><tr><td>Cost</td><td>0</td></tr><tr><td>Authentication</td><td>None</td></tr><tr><td>Timers</td><td>• Hello Interval: 10</td></tr></table>

l Dead Interval: 40 

12. Click OK. 

13. Click Apply. 

# To configure Router2 in the CLI:

```txt
config router ospf  
set router-id 10.11.101.2  
config area  
edit 0.0.0.0  
next  
end  
config ospf-interface  
edit "Router2-Internal"  
set interface "port1"  
set priority 250  
set dead-interval 40  
set hello-interval 10  
next  
edit "Router2-External"  
set interface "port2"  
set dead-interval 40  
set hello-interval 10  
next  
end  
config network  
edit 1  
set prefix 10.11.0.0 255.255.0.0  
next  
edit 2  
set prefix 192.168.103.0 255.255.255.0  
next  
end 
```

# Router3

# To configure Router3 in the GUI:

1. Go to Network > OSPF. 

2. Set Router ID to 10.11.103.3. 

3. Under Default Settings, set Inject default route to Regular Areas. A default route must be present on Router3 to advertise it to other routers. 

4. Enable Redistribute BGP and use the default settings. 

5. In the Areas table, click Create New and set the following: 

Area ID 

0.0.0.0 

Type 

Regular 

Authentication None 

6. Click OK. 

7. In the Networks table, click Create New and set the following: 

Area 0.0.0.0 

IP/Netmask 10.11.0.0 255.255.0.0 

8. Click OK. 

9. In the Interfaces table, click Create New and set the following: 

Name Router3-Internal 

Interface port1 

Cost 0 

Authentication None 

Timers l Hello Interval: 10 

l Dead Interval: 40 

10. Click OK. 

11. In the Interfaces table, click Create New again and set the following: 

Name Router3-Internal2 

Interface port2 

Cost 0 

Authentication None 

Timers l Hello Interval: 10 

l Dead Interval: 40 

12. Click OK. 

13. Click Apply. 

# To configure Router3 in the CLI:

```tcl
config router ospf  
set default-information-originate enable  
set router-id 10.11.103.3  
config area  
edit 0.0.0.0  
next  
end  
config ospf-interface  
edit "Router3-Internal"  
set interface "port1"  
set dead-interval 40  
set hello-interval 10  
next 
```

```txt
edit "Router3-Internal2" set interface "port2" set dead-interval 40 set hello-interval 10 next end config network edit 1 set prefix 10.11.0.0 255.255.0.0 next end config redistribute "bgp" set status enable end 
```


To configure BGP on Router3 in the CLI:


```txt
config router bgp  
set as 64511  
set router-id 1.1.1.1  
config neighbor  
edit "172.20.120.5"  
set remote-as 64512  
next  
end  
config network  
edit 1  
set prefix 172.20.120.0 255.255.255.0  
next  
end  
end 
```

For more information on configuring BGP, see BGP on page 593. 

# Testing the configuration

Both the network connectivity and OSPF routing are tested. When a link goes down, routes should converge as expected. 

# Working state

l Router3: 

```txt
Router3 # get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 10.11.101.1 Full/Backup 00:00:34 10.11.102.1 port1 10.11.101.2 Full/Backup 00:00:38 10.11.103.2 port2 
```

```txt
Router3 # get router info ospf status  
Routing Process "ospf 0" with ID 10.11.103.3  
Process uptime is 18 hours 52 minutes  
Process bound to VRF default  
Conforms to RFC2328, and RFC1583Compatibility flag is disabled  
Supports only single TOS(TOS0) routes  
Supports opaque LSA  
Do not support Restarting  
This router is an ASBR (injecting external routing information)  
SPF schedule delay 5 secs, Hold time between two SPFs 10 secs  
Refresh timer 10 secs  
Number of incoming current DD exchange neighbors 0/5  
Number of outgoing current DD exchange neighbors 0/5  
Number of external LSA 3. Checksum 0x021B78  
Number of opaque AS LSA 0. Checksum 0x000000  
Number of non-default external LSA 2  
External LSA database is unlimited.  
Number of LSA originated 16  
Number of LSA received 100  
Number of areas attached to this router: 1  
Area 0.0.0.0 (BACKBONE)  
Number of interfaces in this area is 2(2)  
Number of fully adjacent neighbors in this area is 2  
Area has no authentication  
SPF algorithm last executed 00:37:36.690 ago  
SPF algorithm executed 13 times  
Number of LSA 6. Checksum 0x03eafa 
```

Router3 # get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O-OSPF, IA-OSPF inter area N1-OSPF NSSA external type 1,N2-OSPF NSSA external type 2 E1-OSPF external type 1,E2-OSPF external type 2 i-IS-IS,L1-IS-IS level-1,L2-IS-IS level-2,ia-IS-IS inter area \* - candidate default   
Routing table for VRF $= 0$ B\* 0.0.0.0/0 [20/0] via 172.20.120.5, port3, 01:10:12   
O 10.11.101.0/24 [110/2] via 10.11.103.2, port2, 00:39:34 [110/2] via 10.11.102.1, port1, 00:39:34   
C 10.11.102.0/24 is directly connected, port1   
C 10.11.103.0/24 is directly connected, port2   
C 172.20.120.0/24 is directly connected, port3   
O 192.168.102.0/24 [110/2] via 10.11.102.1, port1, 02:24:59   
O 192.168.103.0/24 [110/2] via 10.11.103.2, port2, 02:14:32   
B 192.168.160.0/24 [20/0] via 172.20.120.5, port3, 19:08:39   
B 192.168.170.0/24 [20/0] via 172.20.120.5, port3, 01:10:12 

l Router2: 

```txt
Router2 # get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 
```

```txt
10.11.101.1 255 Full/DR 00:00:35 10.11.101.1 port1  
10.11.103.3 1 Full/DR 00:00:38 10.11.103.3 port3 
```

```txt
Router2 # get router info ospf status
Routing Process "ospf 0" with ID 10.11.101.2
Process uptime is 2 hours 53 minutes
Process bound to VRF default
Conforms to RFC2328, and RFC1583Compatibility flag is disabled
Supports only single TOS(TOS0) routes
Supports opaque LSA
Do not support Restarting
SPF schedule delay 5 secs, Hold time between two SPFs 10 secs
Refresh timer 10 secs
Number of incoming current DD exchange neighbors 0/5
Number of outgoing current DD exchange neighbors 0/5
Number of external LSA 3. Checksum 0x021979
Number of opaque AS LSA 0. Checksum 0x000000
Number of non-default external LSA 2
External LSA database is unlimited.
Number of LSA originated 5
Number of LSA received 128
Number of areas attached to this router: 1
Area 0.0.0.0 (BACKBONE)
Number of interfaces in this area is 3(3)
Number of fully adjacent neighbors in this area is 2
Area has no authentication
SPF algorithm last executed 00:47:49.990 ago
SPF algorithm executed 15 times
Number of LSA 6. Checksum 0x03e8fb 
```

```txt
Router2 # get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O-OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF=0   
O\*E2 0.0.0.0/0 [110/10] via 10.11.103.3, port2, 01:03:58   
C 10.11.101.0/24 is directly connected, port1   
O 10.11.102.0/24 [110/2] via 10.11.103.3, port2, 00:49:01 [110/2] via 10.11.101.1, port1, 00:49:01   
C 10.11.103.0/24 is directly connected, port2   
O 192.168.102.0/24 [110/2] via 10.11.101.1, port1, 00:49:01   
C 192.168.103.0/24 is directly connected, port3   
O E2 192.168.160.0/24 [110/10] via 10.11.103.3, port2, 01:39:31   
O E2 192.168.170.0/24 [110/10] via 10.11.103.3, port2, 01:19:39 
```

The default route advertised by Router3 using default-information-originate is considered an OSPF E2 route. Other routes redistributed from BGP are also E2 routes. 

l Router1: 

```txt
Router1 # get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 10.11.101.2 250 Full/Backup 00:00:36 10.11.101.2 port1 10.11.103.3 Full/DR 00:00:37 10.11.102.3 port2 
```

```txt
Router1 # get router info ospf status
Routing Process "ospf 0" with ID 10.11.101.1
Process uptime is 3 hours 7 minutes
Process bound to VRF default
Conforms to RFC2328, and RFC1583Compatibility flag is disabled
Supports only single TOS(TOS0) routes
Supports opaque LSA
Do not support Restarting
SPF schedule delay 5 secs, Hold time between two SPFs 10 secs
Refresh timer 10 secs
Number of incoming current DD exchange neighbors 0/5
Number of outgoing current DD exchange neighbors 0/5
Number of external LSA 3. Checksum 0x02157B
Number of opaque AS LSA 0. Checksum 0x000000
Number of non-default external LSA 2
External LSA database is unlimited.
Number of LSA originated 2
Number of LSA received 63
Number of areas attached to this router: 1
Area 0.0.0.0 (BACKBONE)
Number of interfaces in this area is 3(3)
Number of fully adjacent neighbors in this area is 2
Area has no authentication
SPF algorithm last executed 00:54:08.160 ago
SPF algorithm executed 11 times
Number of LSA 6. Checksum 0x03e6fc 
```

```txt
Router1 # get router info routing-table all  
Routing table for VRF=0  
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP  
O - OSPF, IA - OSPF inter area  
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area  
* - candidate default  
O*E2 0.0.0.0/0 [110/10] via 10.11.102.3, port2, 01:09:48  
C 10.11.101.0/24 is directly connected, port1  
C 10.11.102.0/24 is directly connected, port2  
O 10.11.103.0/24 [110/2] via 10.11.102.3, port2, 00:54:49  
[110/2] via 10.11.101.2, port1, 00:54:49  
C 192.168.102.0/24 is directly connected, port3  
O 192.168.103.0/24 [110/2] via 10.11.101.2, port1, 00:54:49  
O E2 192.168.160.0/24 [110/10] via 10.11.102.3, port2, 01:45:21  
O E2 192.168.170.0/24 [110/10] via 10.11.102.3, port2, 01:25:29 
```

# Link down state

If port1 is disconnected on Router3: 

l Router3: 

```txt
Router3 # get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF=0   
B\* 0.0.0.0/0 [20/0] via 172.20.120.5,VLAN20,01:29:25   
O 10.11.101.0/24 [110/2] via 10.11.103.2, port2, 00:00:09   
C 10.11.103.0/24 is directly connected, port2   
C 172.20.120.0/24 is directly connected, port3   
O 192.168.102.0/24 [110/3] via 10.11.103.2, port2, 00:00:09   
O 192.168.103.0/24 [110/2] via 10.11.103.2, port2, 02:33:45   
B 192.168.160.0/24 [20/0] via 172.20.120.5, port3, 19:27:52   
B 192.168.170.0/24 [20/0] via 172.20.120.5, port3, 01:29:25 
```

l Router2: 

```txt
Router2 # get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O-OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF=0   
O\*E2 0.0.0.0/0 [110/10] via 10.11.103.3, port2, 01:16:36   
C 10.11.101.0/24 is directly connected, port1   
O 10.11.102.0/24 [110/2] via 10.11.101.1, port1, 00:02:27   
C 10.11.103.0/24 is directly connected, port2   
O 192.168.102.0/24 [110/2] via 10.11.101.1, port1, 01:01:39   
C 192.168.103.0/24 is directly connected, port3   
O E2 192.168.160.0/24 [110/10] via 10.11.103.3, port2, 01:52:09   
O E2 192.168.170.0/24 [110/10] via 10.11.103.3, port2, 01:32:17 
```

l Router1: 

```txt
Router1 # get router info routing-table all  
Routing table for VRF=0  
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP  
0 - OSPF, IA - OSPF inter area  
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area  
* - candidate default  
0*E2 0.0.0.0/0 [110/10] via 10.11.101.2, port1, 00:05:14 
```

```txt
C 10.11.101.0/24 is directly connected, port1  
C 10.11.102.0/24 is directly connected, port2  
O 10.11.103.0/24 [110/2] via 10.11.101.2, port1, 00:05:15  
C 192.168.102.0/24 is directly connected, port3  
O 192.168.103.0/24 [110/2] via 10.11.101.2, port1, 01:03:50  
O E2 192.168.160.0/24 [110/10] via 10.11.101.2, port1, 00:05:14  
O E2 192.168.170.0/24 [110/10] via 10.11.101.2, port1, 00:05:14 
```

# OSPFv3 neighbor authentication

OSPFv3 neighbor authentication is available for enhanced IPv6 security. 

# To configure an OSPF6 interface:

```txt
config router ospf6   
config ospf6-interface   
edit <name> set authentication {none | ah | esp | area} set key-rollover-interval <integer> set ipsec-auth-alg {md5 | sha1 | sha256 | sha384 | sha512} set ipsec-enc-alg {null | des | 3des | aes128 | aes192 | aes256} config ipsec-key edit <spi> set auth-key <string> set enc-key <string> next end next end 
```

# To configure an OSPF6 virtual link:

```txt
config router ospf6   
config area   
edit <id>   
config virtual-link   
edit <name> set authentication {none | ah | esp | area} set key-rollover-interval <integer> set ipsec-auth-alg {md5 | sha1 | sha256 | sha384 | sha512} set ipsec-enc-alg {null | des | 3des | aes128 | aes192 | aes256} config ipsec-keys edit <spi> set auth-key <string> set enc-key <string> next end   
next 
```

```txt
end next end end 
```


To configure an OSPF6 area:


```txt
config router ospf6   
config area edit <id> set authentication {none | ah | esp} set key-rollover-interval <integer> set ipsec-auth-alg {md5 | sha1 | sha256 | sha384 | sha512} set ipsec-enc-alg {null | des | 3des | aes128 | aes192 | aes256} config ipsec-keys edit <spi> set auth-key <string> set enc-key <string> next end next end 
```


CLI command descriptions


```txt
Command Description  
<id> Area entry IP address.  
authentication {none | ah | esp | area} Authentication mode: none: Disable authentication ah: Authentication Header esp: Encapsulating Security Payload area: Use the routing area authentication configuration  
key-rollover-interval Enter an integer value (300 - 216000, default = 300).  
<integer>  
ipsec-auth-alg {md5 | sha1 | sha256 | sha384 | sha512} Authentication algorithm.  
ipsec-enc-alg {null | des | 3des | aes128 | aes192 | aes256} Encryption algorithm.  
<spi> Security Parameters Index.  
auth-key Authentication key should be hexadecimal numbers. Key length for each algorithm: MD5: 16 bytes SHA1: 20 bytes 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td></td><td>• SHA256: 32 bytes• SHA384:48 bytes• SHA512:84 bytesIf the key is shorter than the required length, it will be padded with zeroes.</td></tr><tr><td>enc-key &lt;string&gt;</td><td>Encryption key should be hexadecimal numbers.Key length for each algorithm:• DES: 8 bytes• 3DES: 24 bytes• AES128: 16 bytes• AES192: 24 bytes• AES256: 32 bytesIf the key is shorter than the required length, it will be padded with zeroes.</td></tr></table>

# OSPF graceful restart upon a topology change

In OSPF graceful restart mode, the restart-on-topology-change option can be used to keep restarting the router in graceful restart mode when a topology change is detected during a restart. 

```txt
config router ospf set restart-on-topology-change {enable | disable} end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/0f39d42204ec1f4cda7fd629cc0d47850bc0964037cc4c07dff02c13c94ab3a4.jpg)


OSPFv3 graceful restart mode upon a topology change can be used in OSPF6: 

config router ospf6 set restart-on-topology-change {enable | disable} end 

# Example

In this example, a restarting router (one of the FG-300Es in the HA cluster) informs its neighbors using grace LSAs before restarting its OSPF process. When the helper router (the FG-601E) receives the grace LSAs, it enters helper mode to help with the graceful restart until the graceful period expires. It will act as though there are no changes on the restarting router (FG-300E). A generic router simulates a topology change during the restart event. 

If restart-on-topology-change is enabled on the restarting router, it will not exit the graceful restart mode even when a topology change is detected. 

If restart-on-topology-change is disabled on the restarting router, it will exit graceful restart mode when a topology change is detected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/de8236664edad08db33b38f13f8aaed4a0d76198468c48f465b0db85577ae994.jpg)



To configure the restarting router:


```tcl
config router ospf  
set router-id 31.1.1.1  
set restart-mode graceful_restart  
set restart-period 180  
set restart-on-topology-change enable  
config area  
edit 0.0.0.0  
next  
end  
config network  
edit 1  
set prefix 172.16.200.0 255.255.255.0  
next  
edit 2  
set prefix 31.1.1.1 255.255.255.255  
next  
end 
```


To configure the restarting helper router:


```txt
config router ospf  
set router-id 3.3.3.3  
set restart-mode graceful_restart  
config area  
edit 0.0.0.0  
next  
end  
config network  
edit 1  
set prefix 172.16.200.0 255.255.255.0  
next  
edit 2  
set prefix 3.3.3.3 255.255.255.255  
next  
end  
end 
```

# Testing the configuration

# Topology change with continuing graceful restart enabled:

When restart-on-topology-change is enabled and there is a topology change during the HA OSPF graceful restart, the graceful restart will continue. The routes on the helper router (FG-601E) are still there and no traffic will drop. 

```batch
get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 31.1.1.1 1 Full/DR 00:14:47* 172.16.200.31 port1 
```

get router info routing-table ospf   
Routing table for VRF $\coloneqq 0$ 0 21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:09:55   
0 31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:55:31   
0 100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:12:31 

```batch
get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 31.1.1.1 1 Full/DR 00:14:47* 172.16.200.31 port1 
```

```txt
get router info routing-table ospf   
Routing table for VRF=0   
0 21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:10:07   
0 31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:55:43   
0 100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:12:43 
```

```batch
get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 31.1.1.1 1 Full/DR 00:14:38* 172.16.200.31 port1 
```

```txt
get router info routing-table ospf   
Routing table for VRF=0   
0 21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:10:17   
0 31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:55:53   
0 100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:12:53 
```

```txt
get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 31.1.1.1 1 Full/DR 00:00:38 172.16.200.31 port1 
```

get router info routing-table ospf   
Routing table for VRF $\coloneqq 0$ 0 21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:10:37   
0 31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:56:13   
0 100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:13:13 

# Topology change with continuing graceful restart disabled:

When restart-on-topology-change is disabled and there is a topology change during the HA OSPF graceful restart, the graceful restart will exit. The routes on the helper router (FG-601E) are lost and traffic will drop. 

# get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 31.1.1.1 1 Full/DR 00:14:57* 172.16.200.31 port1   
# get router info routing-table ospf Routing table for VRF $\coloneqq$ 0 21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:11:16 0 31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:56:52 0 100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:13:52   
# get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 31.1.1.1 1 Full/DR 00:14:42\* 172.16.200.31 port1   
# get router info routing-table ospf Routing table for VRF $\coloneqq$ 0 21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:11:31 0 31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:57:07 0 100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:14:07   
# get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 31.1.1.1 1 Full/DR 00:14:40\* 172.16.200.31 port 

No routes are lost: 

get router info routing-table ospf   
Routing table for VRF $\coloneqq 0$ 0 31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:57:09   
# get router info ospf neighbor   
OSPF process 0,VRF 0:   
Neighbor ID Pri State Dead Time Address Interface   
31.1.1.1 1 Full/DR 00:14:38\* 172.16.200.31 port1 

No routes are lost: 

```txt
get router info routing-table ospf   
Routing table for VRF=0   
0 31.1.1.1/32 [110/200] via 172.16.200.31, port1, 00:57:11 
```

No routes are lost: 

```txt
get router info routing-table ospf   
Routing table for VRF=0   
0 21.21.21.21/32 [110/300] via 172.16.200.31, port1, 00:04:42   
0 31.1.1.1/32 [110/200] via 172.16.200.31, port1, 01:01:59   
0 100.21.1.0/24 [110/200] via 172.16.200.31, port1, 00:04:42 
```

# OSPF link detection customization

OSPF route detection and interface-down detection can be customized by customizing the Link State Advertisement (LSA) refresh intervals and enabling fast-link failover using the config router ospf command: 

```txt
config router ospf set lsa refresh-interval <integer> config ospf-interface edit <name> set interface <string> set linkdown-fast-failover {enable | disable} next end end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>lsa refresh-interval &lt;integer&gt;</td><td>How often LSA refreshes for OSPF, in seconds (0 to 5, default = 5).</td></tr><tr><td>linkdown-fast-failover {enable | disable}</td><td>Enable/disable fast link failover.
· enable: OSPF updates the link status from up to down and advertises the LSA update as soon as the underlying physical interface goes down.
· disable: Disable the use of OSPF and use the kernal detection and notification instead.</td></tr><tr><td></td><td>Used when the ospf-interface interface attribute is configured, and the type of the underlying interface is VLAN.</td></tr></table>

# BGP

Border Gateway Protocol (BGP) is a standardized routing protocol that is used to route traffic across the internet. It exchanges routing information between Autonomous Systems (AS) on the internet and makes routing decisions based on path, network policies, and rule sets. BGP contains two distinct subsets: internal BGP (iBGP) and external BGP (eBGP). iBGP is intended for use within your own networks. eBGP is used to connect different networks together and is the main routing protocol for the internet backbone. 

To configure BGP in the GUI, go to Network > BGP: 

<table><tr><td>Option</td><td>Description</td></tr><tr><td>Local AS</td><td>The AS number for the local router.</td></tr><tr><td>Router ID</td><td>A unique ID to identify your router in the network, typically in the format x.x.x.x.</td></tr><tr><td>Neighbors</td><td>The neighbors that the FortiGate will be peering with. Configure the remote router&#x27;s AS number, any other properties used for peering with the neighbor, and IPv4 and IPv6 filtering.</td></tr><tr><td>Neighbor Groups</td><td>The neighbor groups that share the same outbound policy configurations.</td></tr><tr><td>Neighbor Ranges</td><td>The source address range of BGP neighbors that will be automatically assigned to a neighbor group.</td></tr><tr><td>Networks</td><td>The IPv4 networks to be advertised to other BGP routers. Choose from: 
• IP/Netmask: Specify the IPv4 address and netmask. 
• Firewall Address: Select an existing firewall address or group with allow-routing enabled. See Using firewall addresses and groups for BGP network prefixes on page 647.</td></tr><tr><td>IPv6 Networks</td><td>The IPv6 networks to be advertised to other BGP routers.</td></tr><tr><td>IPv4 &amp; IPv6 Redistribute</td><td>Enable redistribution by protocol. Specify either All routes, or Filter by route map.</td></tr><tr><td>Dampening</td><td>Enable route flap dampening to reduce the propagation of flapping routes.</td></tr><tr><td>Graceful Restart</td><td>Enable BGP graceful restart, which causes the adjacent routers to keep routes active while the BGP peering is restarted on the FortiGate. This is useful in HA instances when failover occurs.</td></tr><tr><td>Advanced Options</td><td>Various advanced settings, such as Local Preference, Distance internal, Keepalive, Holdtime, and others</td></tr><tr><td>Best Path Selection</td><td>Configure path selection attributes on this router.</td></tr></table>

This section includes the following topics: 

l Basic BGP example on page 595 

l Route filtering with a distribution list on page 604 

l Next hop recursive resolution using other BGP routes on page 608 

l Next hop recursive resolution using ECMP routes on page 609 

l Next hop recursive resolution using IPv6 prefix with on-link flag from route aggregation New on page 610 

l BGP conditional advertisement on page 613 

l BGP error handling per RFC 7606 on page 628 

l BGP next hop tag-match mode on page 629 

l BGP neighbor password on page 635 

l Defining a preferred source IP for local-out egress interfaces on BGP routes on page 636 

l BGP multi-exit discriminator on page 639 

l TCP Authentication Option advanced security measures on page 644 

l Assigning multiple remote Autonomous Systems to a single BGP neighbor group on page 645 

l Using firewall addresses and groups for BGP network prefixes on page 647 

l Troubleshooting BGP on page 649 

# Basic BGP example

In this example, BGP is configured on two FortiGate devices. The FortiGates are geographically separated, and form iBGP peering over a VPN connection. FGT_A also forms eBGP peering with ISP2. 

FGT_A learns routes from ISP2 and redistributes them to FGT_B while preventing any iBGP routes from being advertised. 

The internal networks behind the FortiGates can communicate with each other, and the internal networks behind FGT_B can traverse FGT_A to reach networks that are advertised by ISP2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/173f0165-1bda-4be5-8cb6-e31095afd59d/6890d0d0b26b19d82c4e0d8e5b6ae0562a109bcc5c2c8f4404df3c6c1aafff05.jpg)


l FGT_A and FGT_B have static routes to each other through ISP1. ISP1 does not participate in BGP. 

l The IPsec VPN tunnel between FGT_A and FGT_B is configured with wildcard 0.0.0.0/0 networks for phase2 local and remote selectors. The VPN interfaces have IP addresses already configured and are used for peering between FGT_A and FGT_B. 

l FGT_A is configure to peer with ISP2 on 10.10.108.86. 

l The firewall policies between FGT_A and FGT_B are not NATed. The firewall policies egressing on wan2 are NATed. 

# Configuring iBGP peering

To configure FGT_A to establish iBGP peering with FGT_B in the GUI: 

1. Go to Network > BGP. 

2. Set Local AS to 64511 

3. Set Router ID to 1.1.1.1. 

4. In the Neighbors table, click Create New and set the following: 

<table><tr><td>IP</td><td>10.100.201.88</td></tr><tr><td>Remote AS</td><td>64511</td></tr></table>

5. Click OK. 

6. Under Networks, set IP/Netmask to 192.168.86.0/24. 

7. Click Apply. 

8. In the CLI, set the interface used as the source IP address of the TCP connection (where the BGP session, TCP/179, is connecting from) for the neighbor (update-source) to toFGTB. 

# To configure FGT_A to establish iBGP peering with FGT_B in the CLI:

```txt
config router bgp  
set as 64511  
set router-id 1.1.1.1  
config neighbor  
edit "10.100.201.88"  
set remote-as 64511  
set update-source "toFGTB"  
next  
end  
config network  
edit 1  
set prefix 192.168.86.0 255.255.255.0  
next  
end 
```

# To configure FGT_B to establish iBGP peering with FGT_A in the GUI:

1. Go to Network > BGP. 

2. Set Local AS to 64511 

3. Set Router ID to 2.2.2.2. 

4. In the Neighbors table, click Create New and set the following: 

<table><tr><td>IP</td><td>10.100.201.86</td></tr><tr><td>Remote AS</td><td>64511</td></tr></table>

5. Click OK. 

6. Under Networks, set IP/Netmask to 192.168.88.0/24. 

7. Click Apply. 

8. In the CLI, set the interface used as the source IP address of the TCP connection (where the BGP session, TCP/179, is connecting from) for the neighbor (update-source) to toFGTA. 

# To configure FGT_B to establish iBGP peering with FGT_A in the CLI:

```tcl
config router bgp  
set as 64511  
set router-id 2.2.2.2  
config neighbor  
edit "10.100.201.86"  
set remote-as 64511 
```

```txt
setupdate-source"toFGTA" next end config network edit1 setprefix192.168.88.0255.255.255.0 next end end 
```

# To check the FGT_A and FGT_B peering:

1. Check the BGP neighbors: 

```txt
get router info bgp neighbors 
```

2. Check the networks learned from neighbors: 

```txt
get router info bgp network 
```

3. Check that the routes are added to the routing table: 

```txt
get router info routing-table all 
```

To see the neighborship status, network, and routing table command outputs for the completed example, see Troubleshooting and debugging on page 599. 

# Configuring eBGP peering

By establishing eBGP peering with ISP2, learned routes will have a distance of 20 and will automatically be propagated to iBGP peers. iBGP peers do not change the next hop when they advertise a route. To make FGT_B receive a route with FGT_A as the next hop, and not ISP 2's network, Next hop self (next-hop-self) is enabled for routes advertised to FGT_B. 

Additionally, to peer with another router that is multiple hops away, enable ebg-enforce-multihop in the neighbor configuration. 

In this example, the iBGP routes are automatically advertised to the eBGP neighbor, so a route map is created to deny iBGP routes from being advertised to ISP 2. Prefixes from ISP 2 are advertised to FGT_A and FGT_B, but no prefixes are advertised from FGT_A to ISP 2. 

# To configure FGT_A to establish eBGP peering with ISP 2 in the GUI:

1. Configure a route map to prevent advertisement of iBGP routes to ISP 2: 

a. Go to Network $>$ Routing Objects and click Create New $>$ Route Map. 

b. Set Name to exclude1. 

c. In the Rules table, click Create New. 

d. Set Action to Deny. 

e. Under Other Rule Variables, enable Match origin and set it to IGP. 

f. Click OK. 

g. Click OK. 

2. Update the BGP configuration: 

a. Go to Network > BGP. 

b. In the Neighbors table, click Create New and set the following: 

```txt
IP 10.10.102.87  
Remote AS 64512  
Route map out exclude1 
```

c. Click OK. 

d. In the Neighbors table, edit the previously created entry, 10.100.201.88. 

e. Under IPv4 Filtering, select Next hop self. 

f. Click OK. 

g. Click Apply. 

# To configure FGT_A to establish eBGP peering with ISP 2 in the CLI:

1. Configure a route map to prevent advertisement of iBGP routes to ISP 2: 

```tcl
config router route-map  
edit "exclude1"  
config rule  
edit 1  
set action deny  
set match-origin igp  
next  
end  
next 
```

2. Update the BGP configuration: 

```txt
config router bgp  
config neighbor  
edit "10.10.102.87"  
set remote-as 64512  
set route-map-out "exclude1"  
next  
edit "10.100.201.88"  
set next-hop-self enable  
next  
end  
end 
```

To see the neighborship status, network, and routing table command outputs for the completed example, see Troubleshooting and debugging on page 599. 

# Firewall policies

On FGT_A configure the following policies: 

l Allow the internal subnet to the VPN interface. Do not enable NAT. Enable security profiles as required. 

l Allow the VPN interface to the internal subnet. Do not enable NAT. Enable security profiles as required. 

l Allow the internal subnet to wan2. Enable NAT and security profiles as required. 

l Allow VPN traffic from toFGTA to wan2. Enable NAT and security profiles as required. 

On FGT_B configure the following policies: 

l Allow the internal subnet to the VPN interface. Do not enable NAT. Enable security profiles as required. 

l Allow the VPN interface to the internal subnet. Do not enable NAT. Enable security profiles as required. 


To verify that pinging from FGT_B to FGT_A is successful:


FGT_B # execute ping-options source 192.168.88.88  
FGT_B # execute ping 192.168.86.86  
PING 192.168.86.86 (192.168.86.86): 56 data bytes  
64 bytes from 192.168.86.86: icmp_seq=0 ttl=255 time=0.5 ms  
--- 192.168.86.86 ping statistics ---  
5 packets transmitted, 5 packets received, $0\%$ packet loss  
round-trip min/avg/max = 0.3/0.3/0.5 ms 


To verify that pinging from FGT_B to a subnet in ISP 2 is successful:


FGT_B # execute ping-options source 192.168.88.88  
FGT_B # execute ping 172.16.201.87  
PING 172.16.201.87 (172.16.201.87): 56 data bytes  
64 bytes from 172.16.201.87: icmp_seq=0 ttl=254 time=0.6 ms  
--- 172.16.201.87 ping statistics ---  
5 packets transmitted, 5 packets received, $0\%$ packet loss  
round-trip min/avg/max = 0.4/0.4/0.6 ms  
FGT_B # execute traceroute-options source 192.168.88.88  
FGT_B # execute traceroute 172.16.201.87  
traceroute to 172.16.201.87 (172.16.201.87), 32 hops max, 3 probe packets per hop, 84 byte packets  
1 10.100.201.86 0.315 ms 0.143 ms 0.110 ms  
2 172.16.201.87 0.258 ms 0.144 ms 0.222 ms 

# Troubleshooting and debugging

When troubleshooting issues, logically step through the debugs. For example, if peering cannot be established between FGT_A and FGT_B: 

1. Verify the basic connectivity between the FGT_A wan1 interface and the FGT_B port1 interface. 

2. Verify that the VPN between FGT_A and FGT_B is established. 

3. Verify the connectivity between the VPN interfaces. 

4. Check the neighborship status on each peer. Use the BGP state to help determine the possible issue, for example: 

<table><tr><td>Idle state</td><td>The local FortiGate has not started the BGP process with the neighbor. This could be because the eBGP peer is multiple hops away, but multihop is not enabled.</td></tr><tr><td>Connect</td><td>The local FortiGate has started the BGP process, but has not initiated a TCP connection, possibly due to improper routing.</td></tr><tr><td>Active</td><td>The local FortiGate has initiated a TCP connection, but there is no response. This might indicate issues with the delivery or the response from the remote peer.</td></tr></table>

5. If there are issues establishing the TCP connection, use the command diagnose sniffer packet any 'tcp and port 179' to identify the problem at the packet level. 

The following outputs show instances where all of the configurations are completed, peering has formed, and routes have been exchanged. The debug output during each configuration step might differ from these outputs. These debug outputs can be used to help identify what might be missing or misconfigured on your device. 

# To verify the status of the neighbors:

```txt
FGT_A # get router info bgp neighbors  
VRF 0 neighbor table:  
BGP neighbor is 10.10.102.87, remote AS 64512, local AS 64511, external link  
BGP version 4, remote router ID 192.168.2.87  
BGP state = Established, up for 01:54:37  
Last read 00:00:29, hold time is 180, keepalive interval is 60 seconds  
Configured hold time is 180, keepalive interval is 60 seconds  
Neighbor capabilities:  
    Route refresh: advertised and received (old and new)  
    Address family IPv4 Unicast: advertised and received  
    Address family IPv6 Unicast: advertised and received  
Received 513 messages, 1 notifications, 0 in queue  
Sent 517 messages, 2 notifications, 0 in queue  
Route refresh request: received 0, sent 0  
Minimum time between advertisement runs is 30 seconds  
For address family: IPv4 Unicast  
BGP table version 5, neighbor version 0  
Index 3, Offset 0, Mask 0x8  
Community attribute sent to this neighbor (both)  
Outbound path policy configured  
Route map for outgoing advertisements is *exclude1root  
4 accepted prefixes, 4 prefixes in rib  
0 announced prefixes  
For address family: IPv6 Unicast  
BGP table version 1, neighbor version 0  
Index 3, Offset 0, Mask 0x8  
Community attribute sent to this neighbor (both)  
0 accepted prefixes, 0 prefixes in rib  
0 announced prefixes  
Connections established 4; dropped 3  
Local host: 10.10.102.86, Local port: 20364  
Foreign host: 10.10.102.87, Foreign port: 179 
```