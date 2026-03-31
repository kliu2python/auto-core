![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/312380a165dacabf995d7128245b8e36f77190467cbc57abc763153004b796ef.jpg)


# To execute multiple speed tests with TCP and UDP connections:

1. Edit the speed test settings: 

```txt
config system speed-test-setting set multiple-tcp-stream 64 end 
```

2. Run the TCP speed test: 

```txt
execute speed-test port1 FTNT_CA_Vancouver TCP  
...  
Run in uploading mode.  
...  
[SUM] 0.00-5.00 sec 559 MBytes 938 Mbits/sec 2165 sender  
[SUM] 0.00-5.01 sec 558 MBytes 933 Mbits/sec receiver  
speed test Done.  
Run in reverse downloading mode.  
...  
[SUM] 0.00-5.01 sec 505 MBytes 846 Mbits/sec 9329 sender  
[SUM] 0.00-5.00 sec 491 MBytes 823 Mbits/sec receiver 
```

3. Run the UDP speed test: 

```batch
execute speed-test port1 FTNT_CA_Vancouver UDP   
...   
Run in uploading mode.   
[7] 0.00-5.00 sec 556 MBytes 933 Mbits/sec 0.000 ms 0/402727 (0%) sender [7] 0.00-5.04 sec 556 MBytes 925 Mbits/sec 0.020 ms 393/402717 (0.098%) receiver   
...   
Run in reverse downloading mode.   
[7] 0.00-5.04 sec 869 MBytes 1.45 Gbits/sec 0.000 ms 0/629383 (0%) sender [SUM] 0.0- 5.0 sec 2 datagrams received out-of-order [7] 0.00-5.00 sec 489 MBytes 821 Mbits/sec 0.005 ms 274103/628393 (44%) receiver 
```

speed test Done. 

# Example 6: executing a manual speed test for debugging NEW

This example provides the steps to enable debug output and manually initiate a speed-test. The debug process is reset to avoid debug output from other applications. 

# To execute a manual speed test with debugging:

1. Enable debug for speed test: 

```txt
# diagnose debug reset
# diagnose debug application speedtest -1
# diagnose debug enable 
```

2. Execute a manual speed test and review the debug output: 

```markdown
# diagnose netlink interface speed-test port1 FTNT_US_Miami UDP  
speed-test test ID is 630000  
[speedtest(8798)] [26] 1.00-2.00 sec 96.2 MBytes 807 Mbits/sec 69680  
[speedtest(8798)] [26] 2.00-3.00 sec 96.5 MBytes 809 Mbits/sec 69848  
[speedtest(8798)] [26] 3.00-4.00 sec 96.2 MBytes 807 Mbits/sec 69670  
[speedtest(8798)] [26] 4.00-5.00 sec 96.4 MBytes 809 Mbits/sec 69830  
[speedtest(8798)] [ID] Interval Transfer Bitrate Jitter Lost/Total  
Datagrams  
[speedtest(8798)] [26] 0.00-5.00 sec 480 MBytes 804 Mbits/sec 0.000 ms 0/347479  
(0%) sender  
[speedtest(8798)] [26] 0.00-5.13 sec 260 MBytes 425 Mbits/sec 0.015 ms  
159066/347240 (46%) receiver  
[speedtest(8798)] client(sender): bytes_recv=272475952, bytes_sent=503149592, sender_time=5.004, recver_time=5.126  
[speedtest(8798)] client(sender): up_speed: 425 Mbits/sec  
[speedtest(8798)]  
[speedtest(8798)] speed test Done.  
[speedtest(8798)] Run in reverse downloading mode.  
[speedtest(8798)] Connecting to host 208.97.222.31, port 5200  
[speedtest(8798)] Reverse mode, remote host 208.97.222.31 is sending  
[speedtest(8798)] [26] local 172.16.206.1 port 17904 connected to 208.97.222.31 port 5200  
[speedtest(8798)] [ID] Interval Transfer Bitrate Jitter Lost/Total  
Datagrams  
[speedtest(8798)] [26] 0.00-1.00 sec 11.7 MBytes 97.4 Mbits/sec 0.071 ms 56797/65238  
(87%)  
[speedtest(8798)] [26] 1.00-2.00 sec 11.4 MBytes 95.8 Mbits/sec 0.057 ms  
100853/109121 (92%)  
[speedtest(8798)] [26] 2.00-3.00 sec 11.6 MBytes 97.7 Mbits/sec 0.077 ms  
104724/113158 (93%)  
[speedtest(8798)] [26] 3.00-4.00 sec 11.7 MBytes 97.8 Mbits/sec 0.064 ms  
106371/114809 (93%)  
[speedtest(8798)] [26] 4.00-5.00 sec 11.7 MBytes 98.0 Mbits/sec 0.013 ms  
108068/116528 (93%) 
```

[speedtest(8798)] [ ID] Interval Transfer Bitrate Jitter Lost/Total   
Datagrams   
[speedtest(8798)] [ 26] 0.00-5.12 sec 731 MBytes 1.20 Gbits/sec 0.000 ms 0/529586   
(0%) sender   
[speedtest(8798)] [SUM] 0.0- 5.1 sec 1 datagrams received out-of-order   
[speedtest(8798)] [ 26] 0.00-5.00 sec 58.1 MBytes 97.3 Mbits/sec 0.013 ms   
476813/518854 (92%) receiver   
[speedtest(8798)] client(recver): bytes_recv=60875368, bytes_sent=766840528, sender_   
time $= 5$ .121,recover_time $= 5$ .004   
[speedtest(8798)] client(recver): down_speed: 97.3 Mbits/sec   
[speedtest(8798)]   
[speedtest(8798)] speed test Done.   
fcron_speedtest_notify_func()-1592: Speed test pid=8798 done   
fcron_speedtest_on_test_finish()-1519: Test 630000 for 'port1' succeed with up=425252,   
down=97319 

3. Disable and reset the debug once finished: 

```txt
diagnose debug reset # diagnose debug disable 
```

# Overlay

The following topics provide instructions on SD-WAN VPN overlays: 

l VPN on page 1203 

l ADVPN on page 1209 

l ADVPN 2.0 on page 1268 

l Self-healing and application protection on page 1308 

# VPN

This section introduces some options available when creating your overlay VPN tunnels, such as the VPN tunnel wizard, and SD-WAN Overlay-as-a-Service. VPN enhancements, such as Forward Error Correction, are introduced as options to increase resiliency or provide QoS traffic shaping: 

l Dual VPN tunnel wizard on page 1203 

l SD-WAN Overlay-as-a-Service on page 1204 

l Interface based QoS on individual child tunnels based on speed test results on page 1206 

# Dual VPN tunnel wizard

This wizard is used to automatically set up multiple VPN tunnels to the same destination over multiple outgoing interfaces. This includes automatically configuring IPsec, routing, and firewall settings, avoiding 

cumbersome and error-prone configuration steps. 

# To create a new SD-WAN VPN interface using the tunnel wizard:

1. Go to Network $>$ SD-WAN, select the SD-WAN Zones tab, and click Create New $>$ SD-WAN Member. 

2. In the Interface drop-down, click +VPN. The Create IPsec VPN for SD-WAN members pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/5105ddb8a948c1e1e70843263ae0499f7f5b0f4457118f3aad810218b30e1d55.jpg)


3. Enter the required information, then click Next. 

4. Review the settings then click Create. 

5. Click Close to return to the SD-WAN page. 

The newly created VPN interface will be highlighted in the Interface drop-down list. 

6. Select the VPN interface to add it as an SD-WAN member, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/d96d5e6db91f6808f56cbdb9864d906c36c077c289227a22f5d7cf3c9be900c9.jpg)


# SD-WAN Overlay-as-a-Service

The FortiCloud Overlay-as-a-Service portal and the FortiGate Cloud Advanced license support SD-WAN overlay. 

SD-WAN overlay is supported through an Overlay-as-a-Service (OaaS) license displayed as SD-WAN Overlay as a Service on the System $>$ FortiGuard page. Each FortiGate used by the FortiCloud Overlay-as-a-Service or FortiGate Cloud portal for SD-WAN overlay must have this license applied to it. 

See the Overlay-as-a-Service Administration Guide and SD-WAN Overlay in the FortiGate Cloud Administration Guide for more information on SD-WAN overlay. 

# To view the status of the OaaS license in the GUI:

1. Go to System $>$ FortiGuard. 

2. Expand License Information. The SD-WAN Overlay as a Service license status is listed as: 

l Licensed: OaaS is currently licensed and will expire on the provided date. 

l Expires Soon: OaaS is currently licensed but will expire soon on the provided date. 

l Expired: The OaaS license has already expired on the provided date. 

l Not Licensed: OaaS has not been licensed. 

# To view the status of the OaaS license in the CLI:

1. Verify that the entitlement can be updated: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/2af5fb3a65a004bcb983f8ceaf9b8b0f44a3eeaa086e91eca064dce0ff97f992.jpg)


The SD-WAN Overlay-as-a-Service license is listed as SWOS in the CLI. 

# diagnose test update info 

System contracts: 

FMWR,Wed Dec 20 16:00:00 2023 

SPAM,Wed Dec 20 16:00:00 2023 

SBCL,Wed Dec 20 16:00:00 2023 

SWNO,Wed Dec 20 16:00:00 2023 

SWNM,Wed Sep 27 17:00:00 2023 

SWOS,Mon Aug 14 17:00:00 2023 

SPRT,Wed Dec 20 16:00:00 2023 

SDWN,Sun Dec 10 16:00:00 2023 

SBCL,Wed Dec 20 16:00:00 2023 

SBEN,Wed Dec 20 16:00:00 2023 

2. Verify that the expiration date log can be generated: 

# execute log display 

1: date=2023-08-10 time=00:00:01 eventtime=1691650800645347120 tz="-0700" logid="0100020138" type="event" subtype="system" level $=$ "warning" vd="root" logdesc="FortiGuard SD-WAN Overlay as a Service license expiring" msg="FortiGuard SD-WAN Overlay Service license will expire in 4 day(s)" 

To ensure FortiGate spoke traffic remains uninterrupted when configuration is orchestrated from SD-WAN Overlay-as-a-Service (OaaS) or FortiGate Cloud, support for an OaaS agent on the FortiGate is available. The OaaS agent communicates with the OaaS controller in FortiCloud, validates and compares the FortiOS configuration, and applies the FortiOS configuration to the FortiGate as a transaction when it has been orchestrated from the OaaS or FortiGate Cloud portal. Secure communication between the OaaS agent and the OaaS controller is achieved using the FGFM management tunnel. 

If any configuration change fails to be applied, then the OaaS agent rolls back all configuration changes that were orchestrated. The OaaS status can be acquired using get oaas status. 

# To determine the status of OaaS:

```txt
get oa status   
Account ID: 78992   
Account: admin@domain.com   
Site: site1   
Configuration version: 4   
Configuration sync status: SUCCESS Target version: 4 Task ID:xxxxxxxxxx Error: 
```

# Interface based QoS on individual child tunnels based on speed test results

In a hub and spoke SD-WAN topology that uses dial-up VPN overlays, QoS can be applied on individual tunnels based on the measured bandwidth between the hub and spokes. The FortiGate can use the built in speed test to dynamically populate the egress bandwidth to individual dial-up tunnels from the hub. 

A bandwidth limit, derived from the speed test, and a traffic shaping profile can be applied on the dial-up IPsec tunnel interface on the hub. A class ID and percentage based QoS settings can be applied to individual child tunnels using a traffic shaping policy and profile. 

# CLI commands

If the interface is an IPsec dial-up server, then egress shaping profile type can only be set to policing; it cannot be set to queuing: 

```txt
config firewallshaping-profileedit<profile-name>set type policingnext  
end 
```

The outbandwidth value is dynamically obtained from the speed test results for each individual child tunnel, and should not be set manually: 

```txt
config system interface edit <dialup-server-phase1-name> set egress-shaping-profile <profile-name> set outbandwidth <bandwidth> next end 
```

# Example

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/90d7b517c4daad40943d09a7cad043188a97a8a53b7448dbee47abd583ef815c.jpg)


In this example, the hub is configured as a VPN dial-up server and both of the spokes are connected to the hub. It is assumed that the VPN configuration is already done, with a dynamic gateway type and kernel device creation (net-device) disabled. Only one SD-WAN interface is used, so there is only one VPN overlay member in the SD-WAN zone. Multiple WAN interfaces and VPN overlays could be used. 

The VPN interfaces and IP addresses are: 

<table><tr><td>FortiGate</td><td>Interface</td><td>IP Address</td></tr><tr><td>FGT_A (Hub)</td><td>hub-phase1</td><td>10.10.100.254</td></tr><tr><td>FGT_B (Spoke)</td><td>spoke11-p1</td><td>10.10.100.2</td></tr><tr><td>FGT_D (Spoke)</td><td>spoke21-p1</td><td>10.10.100.3</td></tr></table>

The hub VPN has two child tunnels, one to each spoke. 

The speed test configuration is shown in Running speed tests from the hub to the spokes in dial-up IPsec tunnels on page 1165. This example shows applying a shaping profile to the hub's tunnel interface in order to apply interface based traffic shaping to the child tunnels. 

A traffic shaping policy is used to match and assign traffic to the classes in the shaping profile. 

# To configure the hub FortiGate (FGT_A) and check the results:

1. Configure the hub FortiGate (FGT_A) as in Running speed tests from the hub to the spokes in dial-up IPsec tunnels on page 1165. 

2. Configure the shaping profile: 

```txt
config firewallshaping-profileedit"profile_1"config shaping-entriesedit 1 
```

```tcl
set class-id 2   
set priority low   
set guaranteed-bandwidth-percentage 10   
set maximum-bandwidth-percentage 10   
next   
edit 2   
set class-id 3   
set priority medium   
set guaranteed-bandwidth-percentage 30   
set maximum-bandwidth-percentage 40   
next   
edit 3   
set class-id 4   
set priority high   
set guaranteed-bandwidth-percentage 20   
set maximum-bandwidth-percentage 60   
next   
end   
set default-class-id 2   
next 
```

3. Configure a traffic shaping policy: 

```txt
config firewall shaping-policy edit2 set service"ALL" set schedule"always" set dstintf"hub-phase1" set class-id3 set srcaddr"all" set dstaddr"all" next   
end 
```

In this example, all traffic through the hub-phase1 interface is put into class ID 3. Class IDs an be assigned based on your traffic requirements. 

4. At the schedules time, the speed test will start for the hub-phase1 interface from the hub to the spokes. The speed test results can then be dynamically applied on individual child tunnels as egress traffic shaping, and the class ID percentage based QoS settings is applicable on them as templates. 

# diagnose vpn tunnel list   
name=hub-phase1_0 ver=2 serial=c 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 dst_ mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1   
egress traffic control: bandwidth=737210(kbps) lock_hit $= 0$ default_class $\coloneqq$ 2 n.active_class $= 3$ class-id=2 allocated-bandwidth=73720(kbps) guaranteed-bandwidth=73720 (kbps) max-bandwidth=73720(kbps) current-bandwidth $\coloneqq 0$ (kbps) priority $=$ low forwarded_bytes $= 52$ 

dropped_packets=0 dropped_bytes=0   
class-id=3 allocated-bandwidth=221163(kbps) guaranteed-bandwidth=221162 max-bandwidth=294883(kbps) current-bandwidth=0(kbps) priority $\equiv$ medium forwarded_bytes $=$ 0 dropped_packets=0 dropped_bytes $=$ 0   
class-id=4 allocated-bandwidth=442325(kbps) guaranteed-bandwidth=147441 max-bandwidth=442325(kbps) current-bandwidth=0(kbps) priority $\equiv$ high forwarded_bytes $=$ 0 dropped_packets=0 dropped_bytes $=$ 0   
name $\equiv$ hub-phase1_1 ver=2 serial $\equiv$ d 172.16.200.1:0->172.16.200.2:0 tun_id=172.16.200.2 dst_ mtu=1500 dpd-link $\equiv$ on remote_location $= 0.0.0.0$ weight $= 1$ egress traffic control: bandwidth=726813(kbps) lock_hit $= 0$ default_class $= 2$ n.active_class $= 3$ class-id=2 allocated-bandwidth=72681(kbps) guaranteed-bandwidth=72681 max-bandwidth=72681(kbps) current-bandwidth $=$ 0 (kbps) priority $\equiv$ low forwarded_bytes $=$ 123 dropped_packets $=$ 0 dropped_bytes $=$ 0   
class-id=3 allocated-bandwidth=218044(kbps) guaranteed-bandwidth=218043 max-bandwidth=290725(kbps) current-bandwidth $=$ 0 (kbps) priority $\equiv$ medium forwarded_bytes $=$ 0 dropped_packets $=$ 0 dropped_bytes $=$ 0   
class-id=4 allocated-bandwidth=436087(kbps) guaranteed-bandwidth=145362 max-bandwidth=436087(kbps) current-bandwidth $=$ 0 (kbps) priority $\equiv$ high forwarded_bytes $=$ 0 droppedILA $=$ 0 dropped_bytes $=$ 0 

The guaranteed and maximum bandwidths equal $10 \%$ of the speed test result, as expected. 

# ADVPN

ADVPN (Auto Discovery VPN) is an IPsec technology that allows a traditional hub-and-spoke VPN’s spokes to establish dynamic, on-demand, direct tunnels between each other to avoid routing through the topology's hub device. The primary advantage is that it provides full meshing capabilities to a standard huband-spoke topology. This greatly reduces the provisioning effort for full spoke-to-spoke low delay reachability and addresses the scalability issues associated with very large fully meshed VPN networks. 

The following topics provide information on ADVPN for SD-WAN: 

l ADVPN and shortcut paths on page 1210 

l Active dynamic BGP neighbor triggered by ADVPN shortcut on page 1223 

l SD-WAN monitor on ADVPN shortcuts on page 1234 

l Hold down time to support SD-WAN service strategies on page 1235 

l Keeping sessions in established ADVPN shortcuts while they remain in SLA on page 1237 

l Using a single IKE elector in ADVPN to match all SD-WAN control plane traffic on page 1248 

l SD-WAN in large scale deployments on page 1256 

# ADVPN and shortcut paths

This topic provides an example of how to use SD-WAN and ADVPN together. 

ADVPN (Auto Discovery VPN) is an IPsec technology that allows a traditional hub-and-spoke VPN’s spokes to establish dynamic, on-demand, direct tunnels between each other to avoid routing through the topology's hub device. The primary advantage is that it provides full meshing capabilities to a standard huband-spoke topology. This greatly reduces the provisioning effort for full spoke-to-spoke low delay reachability, and addresses the scalability issues associated with very large fully meshed VPN networks. 

If a customer's head office and branch offices all have two or more internet connections, they can build a dual-hub ADVPN network. Combined with SD-WAN technology, the customer can load-balance traffic to other offices on multiple dynamic tunnels, control specific traffic using specific connections, or choose better performance connections dynamically. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/ae9b16e43bd84bfea58ced32fd99d979f35a2430fdda480321d9c394e1cbdfc3.jpg)


SD-WAN load-balance mode rules (or services) do not support ADVPN members. Other modes' rules, such as SLA and priority, support ADVPN members. 

This topic covers three parts: 

1. Configure dual-hub ADVPN with multiple branches. 

2. Configure BGP to exchange routing information among hubs and spokes. 

3. Configure SD-WAN on spoke to do load-balancing and control traffic. 


Configuration example


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/29fa40eaf1032a3adbc12c8b0df63cdb49735de9b9bf3c9abc41b06563028500.jpg)


A typical ADVPN configuration with SD-WAN usually has two hubs, and each spoke connects to two ISPs and establishes VPN tunnels with both hubs. 

This example shows a hub-and-spoke configuration using two hubs and one spoke: 

l Hub1 and Hub2 both use wan1 to connect to the ISPs and port10 to connect to internal network. 

l Spoke1 uses wan1 to connect to ISP1 and wan2 to connect to ISP2. 

l wan1 sets up VPN to hub1. 

l wan2 sets up VPN to hub2. 

The SD-WAN is configured on the spoke. It uses the two VPN interfaces as members and two rules to control traffic to headquarters or other spokes using ADVPN VPN interfaces. You can create more rules if required. 

For this example: 

l Use SD-WAN member 1 (via ISP1) and its dynamic shortcuts for financial department traffic if member 1 meets SLA requirements. If it doesn't meet SLA requirements, it will use SD-WAN member 2 (via ISP2). 

l Use SD-WAN member 2 (via ISP2) and its dynamic shortcuts for engineering department traffic. 

l Load balance other traffic going to hubs and other spokes between these two members. 

l Set up all other traffic to go with their original ISP connection. All other traffic does not go through SD-WAN. 

l Set up basic network configuration to let all hubs and spokes connect to their ISPs and the Internet. 

<table><tr><td>Hub internal network</td><td>172.16.101.0/24</td></tr><tr><td>Spoke1 internal network</td><td>10.1.100.0/24</td></tr><tr><td>ADVPN 1 network</td><td>10.10.100.0/24</td></tr><tr><td>ADVPN 2 network</td><td>10.10.200.0/24</td></tr><tr><td>Hub1 wan1 IP</td><td>11.1.1.11</td></tr><tr><td>Hub2 wan1 IP</td><td>11.1.2.11</td></tr><tr><td>Hub1 VPN IP</td><td>10.10.100.254</td></tr><tr><td>Hub2 VPN IP</td><td>10.10.200.254</td></tr><tr><td>Spoke1 to hub1 VPN IP</td><td>10.10.100.2</td></tr><tr><td>Spoke1 to hub2 VPN IP</td><td>10.10.200.2</td></tr><tr><td>Ping server in Headquarters</td><td>11.11.11.11</td></tr><tr><td>Internal subnet of spoke1</td><td>22.1.1.0/24</td></tr><tr><td>Internal subnet of spoke2</td><td>33.1.1.0/24</td></tr><tr><td>Firewall addresses</td><td>Configure hub_subnets and spoke_subnets before using in policies. These can be customized.</td></tr></table>

The GUI does not support some ADVPN related options, such as auto-discovery-sender, auto-discoveryreceiver, auto-discovery-forwarder, and IBGP neighbor-group setting, so this example only provides CLI configuration commands. 

# Hub1 sample configuration


To configure the IPsec phase1 and phase2 interface:


```txt
config vpn ipsec phase1-interface edit "hub-phase1" set type dynamic set interface "wan1" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 3des-sha256 aes128-sha1 aes256-sha1 3des-sha1 set add-route disable set dpd on-idle set auto-discovery-sender enable set psksecret sample set dpdRetryinterval 5 next   
end   
config vpn ipsec phase2-interface edit "hub-phase2" set phase1name "hub-phase1" set proposal aes128-sha1 aes256-sha1 3des-sha1 aes128-sha256 aes256-sha256 3des-sha256 next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/662268749eb79b1f0fe486c62044c86bd0cff4d56c5edd046912cb649a5b8d63.jpg)


When net-device is disabled, a tunnel ID is generated for each dynamic tunnel. This ID, in the form of an IP address, is used as the gateway in the route entry to that tunnel. The tunnel-search option is removed in FortiOS 7.0.0 and later. 


To configure the VPN interface and BGP:


```shell
config system interface edit "hub-phase1" set ip 10.10.100.254 255.255.255.255 set remote-ip 10.10.100.253 255.255.255.0 next   
end   
config router bgp set as 65505 config neighbor-group edit "advpn" set link-down-failover enable set remote-as 65505 set route-reflector-client enable next   
end   
config neighbor-range edit 1 set prefix 10.10.100.0 255.255.255.0 
```

```txt
set neighbor-group "advpn"  
next  
end  
config network  
edit 1  
set prefix 172.16.101.0 255.255.255.0  
next  
edit 2  
set prefix 11.11.11.0 255.255.255.0  
next  
end  
end 
```


To configure the firewall policy:


```tcl
config firewall policy  
edit 1  
set name "spoke2hub"  
set srcintf "hub-phase1"  
set dstintf "port10"  
set srcaddr "spoke_subnets"  
set dstaddr "hub_subnets"  
set action accept  
set schedule "always"  
set service "ALL"  
set comments "allow traffic from spokes to headquarter"  
next  
edit 2  
set name "spoke2spoke"  
set srcintf "hub-phase1"  
set dstintf "hub-phase1"  
set srcaddr "spoke_subnets"  
set dstaddr "spoke_subnets"  
set action accept  
set schedule "always"  
set service "ALL"  
set comments "allow traffic from spokes to spokes"  
next  
edit 3  
set name "internal2spoke"  
set srcintf "port10"  
set dstintf "hub-phase1"  
set srcaddr "hub_subnets"  
set dstaddr "spoke_subnets"  
set action accept  
set schedule "always"  
set service "ALL"  
set comments "allow traffic from headquarter to spokes"  
next  
end 
```

# Hub2 sample configuration

Hub2 configuration is the same as hub1 except the wan1 IP address, VPN interface IP address, and BGP neighbor-range prefix. 


To configure the IPsec phase1 and phase2 interface:


```txt
config vpn ipsec phase1-interface edit "hub-phase1" set type dynamic set interface "wan1" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 3des-sha256 aes128-sha1 aes256-sha1 3des-sha1 set add-route disable set dpd on-idle set auto-discovery-sender enable set psksecret sample set dpdRetryinterval 5 next   
end   
config vpn ipsec phase2-interface edit "hub-phase2" set phase1name "hub-phase1" set proposal aes128-sha1 aes256-sha1 3des-sha1 aes128-sha256 aes256-sha256 3des-sha256 next   
end 
```


To configure the VPN interface and BGP:


```shell
config system interface edit "hub-phase1" set ip 10.10.200.254 255.255.255.255 set remote-ip 10.10.200.253 255.255.255.0 next   
end   
config router bgp set as 65505 config neighbor-group edit "advpn" set link-down-failover enable set remote-as 65505 set route-reflector-client enable next   
end   
config neighbor-range edit 1 set prefix 10.10.200.0 255.255.255.0 set neighbor-group "advpn" next 
```

```txt
end   
config network edit 1 set prefix 172.16.101.0 255.255.255.0 next edit 2 set prefix 11.11.11.0 255.255.255.0 next end   
end 
```


To configure the firewall policy:


```tcl
config firewall policy  
edit 1  
set name "spoke2hub"  
set srcintf "hub-phase1"  
set dstintf "port10"  
set srcaddr "spoke_subnets"  
set dstaddr "hub_subnets"  
set action accept  
set schedule "always"  
set service "ALL"  
set comments "allow traffic from spokes to headquarter"  
next  
edit 2  
set name "spoke2spoke"  
set srcintf "hub-phase1"  
set dstintf "hub-phase1"  
set srcaddr "spoke_subnets"  
set dstaddr "spoke_subnets"  
set action accept  
set schedule "always"  
set service "ALL"  
set comments "allow traffic from spokes to spokes"  
next  
edit 3  
set name "internal2spoke"  
set srcintf "port10"  
set dstintf "hub-phase1"  
set srcaddr "hub_subnets"  
set dstaddr "spoke_subnets"  
set action accept  
set schedule "always"  
set service "ALL"  
set comments "allow traffic from headquarter to spokes"  
next  
end 
```

# Spoke1 sample configuration


To configure the IPsec phase1 and phase2 interface:


```txt
config vpn ipsec phase1-interface edit "spoke1-phase1" set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idle set auto-discovery-receiver enable set remote-gw 11.1.1.11 set psksecret sample set dpdRetryinterval 5 next edit "spoke1-2-phase1" set interface "wan2" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idele set auto-discovery-receiver enable set remote-gw 11.1.2.11 set psksecret sample set dpdRetryinterval 5 next end config vpn ipsec phase2-interface edit "spoke1-phase2" set phase1name "spoke1-phase1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "spoke1-2-phase2" set phase1name "spoke1-2-phase1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```


To configure the VPN interface and BGP:


```txt
config system interface edit "spoke1-phase1" set ip 10.10.100.2 255.255.255.255 set remote-ip 10.10.100.254 255.255.255.0 
```

```txt
next edit "spoke1-2-phase1" set ip 10.10.200.2 255.255.255.255 set remote-ip 10.10.200.254 255.255.255.0 next   
end   
config router bgp set as 65505 config neighbor edit "10.10.100.254" set advertisement-interval 1 set link-down-failover enable set remote-as 65505 next edit "10.10.200.254" set advertisement-interval 1 set link-down-failover enable set remote-as 65505 next   
end   
config network edit 1 set prefix 10.1.100.0 255.255.255.0 next   
end 
```


To configure SD-WAN:


```txt
config system sdwan   
set status enable   
config members edit 1 set interface "spoke1-phase1" next edit 2 set interface "spoke1-2-phase1" next end config health-check edit "ping" set server "11.11.11.11" set members 1 2 config sla edit 1 set latency-threshold 200 set jitter-threshold 50 set packetloss-threshold 5 next end next end 
```

```shell
config service  
edit 1  
set mode sla  
set dst "financial-department"  
config sla  
edit "ping"  
set id 1  
next  
end  
set priority-members 1 2  
next  
edit 2  
set priority-members 2  
set dst "engineering-department"  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/224757becabe1d0053f35f50a1eaea82e6dad01808fb79e7d95f233ac8d5ae63.jpg)


If no SD-WAN zone is specified, members are added to the default virtual-wan-link zone. 

# To configure the firewall policy:

```txt
config firewall policy edit 1 set name "outbound_advpn" set srcintf "internal" set dstintf "virtual-wan-link" set srcaddr "spoke_subnets" set dstaddr "spoke_subnets" "hub_subnets" set action accept set schedule "always" set service "ALL" set comments "allow internal traffic going out to headquarter and other spokes" next edit 2 set name "inbound_advpn" set srcintf "virtual-wan-link" set dstintf "internal" set srcaddr "spoke_subnets" "hub_subnets" set dstaddr "spoke_subnets" set action accept set schedule "always" set service "ALL" set comments "allow headquarter and other spokes traffic coming in" next end 
```

# Troubleshooting ADVPN and shortcut paths

# Before spoke vs spoke shortcut VPN is established

Use the following CLI commands to check status before spoke vs spoke shortcut VPN is established. 

```txt
get router info bgp summary BGP router identifier 2.2.2.2, local AS number 65505 BGP table version is 13 3 BGP AS-PATH entries 0 BGP community entries Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd 10.10.100.254 4 65505 3286 3270 11 0 0 00:02:15 5 10.10.200.254 4 65505 3365 3319 12 0 0 00:02:14 5 Total number of neighbors 2 
```


# get router info routing-table bgp


```txt
Routing table for VRF=0  
B* 0.0.0.0/0 [200/0] via 10.10.200.254, spoke1-2-phase1, 00:00:58 [200/0] via 10.10.100.254, spoke1-phase1, 00:00:58  
B 1.1.1.1/32 [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 00:01:29 [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 00:01:29  
B 11.11.11.0/24 [200/0] via 10.10.200.254, spoke1-2-phase1, 00:01:29 [200/0] via 10.10.100.254, spoke1-phase1, 00:01:29  
B 33.1.1.0/24 [200/0] via 10.10.200.3, spoke1-2-phase1, 00:00:58 [200/0] via 10.10.100.3, spoke1-phase1, 00:00:58 [200/0] via 10.10.200.3, spoke1-2-phase1, 00:00:58 [200/0] via 10.10.100.3, spoke1-phase1, 00:00:58 
```


# diagnose vpn tunnel list list all ipsec tunnel in vd 3


name=spoke1-phase1 ver=1 serial=5 12.1.1.2:0->11.1.1.11:0 tun_id=11.1.1.11 dst_mtu=15324   
bound_if=48 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/536 options[0218] $\equiv$ npu create_dev fragr fc acceptTraffic $= 1$ proxyid_num=1 child_num $\equiv 0$ refcnt $\equiv 22$ ilast $\equiv 0$ olast $\equiv 0$ ad $\equiv r / 2$ stat: rxp $\equiv 1$ txp $\equiv 185$ rxb $\equiv 16428$ txb $\equiv 11111$ dpd: mode $\equiv$ on-demand on $\equiv 1$ idle $= 20000ms$ retry $= 3$ count $= 0$ seqno $= 4$ natt: mode $\equiv$ none draft $\equiv 0$ interval $= 0$ remote_port $= 0$ proxyid=spoke1 proto $\equiv 0$ sa $\equiv 1$ ref $= 4$ serial $= 1$ auto-negotiate adr src:0:0.0.0.0/0.0.0.0:0 dst:0:0.0.0.0/0.0.0.0:0 SA: ref $\equiv 6$ options $\equiv 1a227$ type $= 00$ soft $= 0$ mtu $= 15262$ expire $= 42820 / 0B$ replaywin $= 2048$ seqno $\equiv$ ba esn $= 0$ replaywin_lastseq $= 00000002$ itn $= 0$ qat $= 0$ life: type $= 01$ bytes $= 0 / 0$ timeout $= 42903 / 43200$ dec: spi $\equiv 03e01a2a$ esp $\equiv$ aes key $= 16$ 56e673f0df05186aa657f55cbb631c13 ah $\equiv$ sha1 key $= 20$ b0d50597d9bed763c42469461b03da8041f87e88 

enc: spi=2ead61bc esp=aes key=16 fe0ccd4a3ec19fe6d520c437eb6b8897 ah=sha1 key=20 e3e669bd6df41b88eadaacba66463706f26fb53a dec:pkts/bytes=1/16368, enc:pkts/bytes=185/22360 npu_flag=03 npu_rgwy=11.1.1.11 npu_lgwy=12.1.1.2 npu_solid=0 dec_npuid=1 enc_npuid=1   
name=spoke1-2-phase1 ver=1 serial=6 112.1.1.2:0->11.1.2.11:0 tun_id=11.1.2.11 dst_mtu=15324 bound_if=90 lgwy=static/1 tun=intf/0 mode=auto/1 encaps=none/536 options[0218]=npu create_dev fragrfc acceptTraffic $\equiv$ 1   
proxyid_num $\equiv$ 1 child_num $=$ 0 refcnt $\coloneqq$ 21 ilast $\coloneqq$ 0 olast $\coloneqq$ 0 ad $\coloneqq$ r/2 stat: rxp $\coloneqq$ 1 txp $\coloneqq$ 186 rxb $\coloneqq$ 16498 txb $\coloneqq$ 11163 dpd:mode $\coloneqq$ on-demand on $\coloneqq$ 1 idle $=$ 20000ms retry $=$ 3 count $=$ 0 seqno $=$ 74 natt: mode $\coloneqq$ none draft $\coloneqq$ 0 interval $=$ 0 remote_port $=$ 0 proxyid $\coloneqq$ spoke1-2 proto $=$ 0 sa $=$ 1 ref $=$ 4 serial $=$ 1 auto-negotiate adr src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref $\coloneqq$ 6 options $\coloneqq$ 1a227 type $\coloneqq$ 00 soft $\coloneqq$ 0 mtu $=$ 15262 expire $\coloneqq$ 42818/0B replaywin $=$ 2048 seqno $\coloneqq$ bb esn $\coloneqq$ 0 replaywin_lastseq $\coloneqq$ 00000002 itn $\coloneqq$ 0 qat $=$ 0 life: type $=$ 01 bytes $=$ 0/0 timeout $=$ 42901/43200 dec: spi $=$ 03e01a2b esp=aes key $=$ 16 fe49f5042a5ad236250bf53312db1346 ah $\coloneqq$ sha1 key $=$ 20 5ddb15c8cbc046c284bb1c6425dac2b3e15bec85 enc: spi $=$ 2ead61bd esp=aes key $=$ 16 d6d97be52c3ccc9e88f28a9db64ac46 ah $\coloneqq$ sha1 key $=$ 20 e20916ae6ea2295c2fdb5cbc8b8f5dd8b17f52f1 dec: pkts/bytes $=$ 1/16438, enc: pkts/bytes $=$ 186/22480 npu_flag $\coloneqq$ 03 npu_rgwy $=$ 11.1.2.11 npu_lgwy $=$ 112.1.1.2 npu_solid $=$ 1 dec_npuid $=$ 1 enc_npuid $=$ 1 


# diagnose sys sdwan service4


Service(1): Address Mode(IPV4) flags $= 0 \times 0$ TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla)  
Member sub interface:  
Members:  
1: Seq_num(1), alive, sla(0x1),cfg_order(0), cost(0), selected  
2: Seq_num(2), alive, sla(0x1),cfg_order(1), cost(0), selected  
Dst address: 33.1.1.1-33.1.1.100  
Service(2): Address Mode(IPV4) flags $= 0 \times 0$ TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)  
Member sub interface:  
Members:  
1: Seq_num(2), alive, selected  
Dst address: 33.1.1.101-33.1.1.200 

# diagnose firewall proute list   
list route policy info(vf=vd2):   
id=2132869121 vwl_service $\equiv$ 1 vwl_mbr_seq $=$ 1 dscp_tag $\coloneqq$ 0xff 0xff flags $= 0\times 0$ tos $= 0\times 00$ tos_mask $= 0\times 00$ protocol $= 0$ sport $= 0:65535$ iif $= 0$ dport $= 1$ -65535 oif $= 70$ oif $= 71$ destination(1):33.1.1.1-33.1.1.100   
source wildcard(1):0.0.0.0/0.0.0.0   
id $= 2132869122$ vwl_service $\equiv$ 2 vwl_mbr_seq $=$ 2 dscp_tag $= 0\times 0$ 0xff flags $= 0\times 0$ tos $= 0\times 00$ tos_mask $= 0\times 00$ 

protocol $= 0$ sport $= 0:65535$ iif $= 0$ dport $= 1$ -65535 oif $= 71$ destination(1):33.1.1.101-33.1.1.200   
source wildcard(1):0.0.0.0/0.0.0.0 

# After spoke vs spoke shortcut VPN is established

Use the following CLI commands to check status after spoke vs spoke shortcut VPN is established. 


# get router info routing-table bgp


```txt
Routing table for VRF=0  
B* 0.0.0.0/0 [200/0] via 10.10.200.254, spoke1-2-phase1, 00:01:33  
[200/0] via 10.10.100.254, spoke1-phase1, 00:01:33  
B 1.1.1.1/32 [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 00:02:04  
[200/0] via 11.1.1.1 (recursive via 12.1.1.1), 00:02:04  
B 11.11.11.0/24 [200/0] via 10.10.200.254, spoke1-2-phase1, 00:02:04  
[200/0] via 10.10.100.254, spoke1-phase1, 00:02:04  
B 33.1.1.0/24 [200/0] via 10.10.200.3, spoke1-2-phase1_0, 00:01:33  
[200/0] via 10.10.100.3, spoke1-phase1_0, 00:01:33  
[200/0] via 10.10.200.3, spoke1-2-phase1_0, 00:01:33  
[200/0] via 10.10.100.3, spoke1-phase1_0, 00:01:33 
```


# diagnose sys sdwan service4


Service(1): Address Mode(IPV4) flags $= 0 \times 0$ TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla)  
Member sub interface:  
1: seq_num(1), interface(spoke1-phase1):  
1: spoke1-phase1_0(111)  
2: seq_num(2), interface(spoke1-2-phase1):  
1: spoke1-2-phase1_0(113)  
Members:  
1: Seq_num(1), alive, sla(0x1),cfg_order(0), cost(0), selected  
2: Seq_num(2), alive, sla(0x1),cfg_order(1), cost(0), selected  
Dst address: 33.1.1.1-33.1.1.100  
Service(2): Address Mode(IPV4) flags $= 0 \times 0$ TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)  
Member sub interface:  
1: seq_num(2), interface(spoke1-2-phase1):  
1: spoke1-2-phase1_0(113)  
Members:  
1: Seq_num(2), alive, selected  
Dst address: 33.1.1.101-33.1.1.200 


# diagnose vpn tunnel list


```shell
list all ipsec tunnel in vd 3  
name=spoke1-phase1 ver=1 serial=5 12.1.1.2:0->11.1.1.11:0 tun_id=11.1.1.11 dst_mtu=15324  
bound_if=48 lgwy=static/1 tun=intf/0 mode=auto/1 encaps=none/536 options[0218]=npu create_dev frag-rfc acceptTraffic=1 
```

```ini
proxyid_num=1 child_num=1 refcnt=20 ilast=0 olast=0 ad=r/2
stat: rxp=1 txp=759 rxb=16428 txb=48627
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=4
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=vd2-1 proto=0 sa=1 ref=5 serial=1 auto-negotiate adr
src: 0:0.0.0.0/0.0.0.0:0
dst: 0:0.0.0.0/0.0.0.0:0
SA: ref=6 options=1a227 type=00 soft=0 mtu=15262 expire=42536/0B replaywin=2048
seqno=2f8 esn=0 replaywin_lastseq=0000002 itn=0 qat=0
life: type=01 bytes=0/0 timeout=42898/43200
dec: spi=03e01a42 esp=aes key=16 1f131bda108d33909d49fc2778bd08bb
ah=sha1 key=20 14131d3f0da9b741a2fd13d530b0553aa1f58983
enc: spi=2ead61d8 esp=aes key=16 81ed24d5cd7bb59f4a80dceb5a560e1f
ah=sha1 key=20 d2ccc2f3223ce16514e75f672cd8c4b4f48b681
dec: pkts/bytes=1/16360, enc: pkts/bytes=759/94434
npu_flag=03 npu_rgly=11.1.1.11 npu_lgly=12.1.1.2 npu_solid=0 dec_npuid=1 enc_npuid=1
name=spoke1-2-phase1 ver=1 serial=6 112.1.1.2:0->11.1.2.11:0 tun_id=11.1.2.11 dst_mtu=15324
bound_if=90 lgwy-static/1 tun=intf/0 mode=no/1 encaps none/536 options[0218]=npu create_dev_frag-
rfc acceptTraffic=1
proxyid_num=1 child_num=1 refcnt=19 ilast=0 olast=0 ad=r/2
stat: rxp=1 txp=756 rxb=16450 txb=48460
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=74
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=vd2-2 proto=0 sa=1 ref=5 serial=1 auto-negotiate adr
src: 0:0.0.0.0/0.0.0.0:0
dst: 0:0.0.0.0/0.0.0.0:0
SA: ref=6 options=1a227 type=00 soft=0 mtu=15262 expire=42538/0B replaywin=2048
seqno=2f5 esn=0 replaywin_lastseq=0000002 itn=0 qat=0
life: type=01 bytes=0/0 timeout=42900/43200
dec: spi=03e01a43 esp=aes key=16 7fc87561369f88b56d08bfda769eb45b
ah=sha1 key=20 0ed554ef231c5ac16dc2e71d1907d7347dda33d6
enc: spi=2ead61d9 esp=aes key=16 00286687aa1762e7d8216881d672oef3
ah=sha1 key=20 59d5eec6299ebcf038c190866774e283337d7c3
dec: pkts/bytes=1/16382, enc: pkts/bytes=756/94058
npu_flag=03 npu_rgly=11.1.2.11 npu_lgly=112.1.1.2 npu_solid=1 dec_npuid=1 enc_npuid=1
name=spoke1-phase1_0 ver=1 serial=55 12.1.1.2:0->13.1.1.3:0 tun_id=13.1.1.3 dst_mtu=15324
bound_if=48 lgwy-static/1 tun=intf/0 mode=dial_inst/3 encaps none/728 options[02d8]=npu create_dev
no-sysctl rgwy-chg frag-rfc acceptTraffic=1
parent=vd2-1 index=0
proxyid_num=1 child_num=0 refcnt=18 ilast=8 olast=8 ad=r/2
stat: rxp=0 txp=O rxb =O txb =O
dpd: mode=on-demand on = 1 idle = 20 0 0 ms retry = 3 count = O seqno = O
natt: mode=none draft = 0 interval = 0 remote_port = O
proxyid=vd2-1 proto = 0 sa = 1 ref = 2 serial = 1 auto-negotiate adr
src: 0:O.O.O.O/O.O.O.O.O:
dst: 0:O.O.O.O/O.O.O.O:
SA: ref = 3 options = 1a227 type = 0 soft = 0 mtu = 15262 expire = 42893/OB replaywin = 2048 
```

```ini
seqno=1 esn=0 replaywin_lastseq=00000000 itn=0 qat=0  
life: type=01 bytes=0/0 timeout=42901/43200  
dec: spi=03e01a44 esp=aes key=16 c3b77a98e3002220e2373b73af14df6e  
ah=sha1 key=20 d18d107c248564933874f60999d6082fd7a78948  
enc: spi=864f6dba esp=aes key=16 eb6181806ccb9bac37931f9eadd4d5eb  
ah=sha1 key=20 ab788f7a372877a5603c4ede1be89a592fc21873  
dec: pkt/s bytes=0/0, enc: pkt/s bytes=0/0  
npu_flag=00 npu_rgly=13.1.1.3 npu_lgly=12.1.1.2 npu_sclid=51 dec_npuid=0 enc_npuid=0  
name=spoke1-2-phase1_0 ver=1 serial=57 112.1.1.2:0->113.1.1.3:0 tun_id=113.1.1.3 dst_mtu=15324  
bound_if=90 lgwy-static/1 tun=int/0 mode=dial_inst/3 encaps=none/728 options[02d8]=npu create_dev  
no-sysct1 rgwy-chg frag-rfc acceptTraffic=1  
parent=vd2-2 index=0  
proxyid_num=1 child_num=0 refcnt=17 ilast=5 olast=5 ad=r/2  
stat: rxp=0 tsp=0 rxb=0 txb=0  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=vd2-2 proto=0 sa=1 ref=3 serial=1 auto-negotiate adr  
src: 0:0.0.0.0/0.0.0.0:0  
dst: 0:0.0.0.0/0.0.0.0:0  
SA: ref=3 options=1a227 type=00 soft=0 mtu=15262 expire=42900/OB replaywin=2048  
seqno=1 esn=0 replaywin_lastseq=00000000 itn=0 qat=0  
life: type=01 bytes=0/0 timeout=42901/43200  
dec: spi=03e01a45 esp=aes key=16 0beb519ed9f800e8b4c0aa4e1df7da35  
ah=sha1 key=20 bc9f38db5296cce4208a69f1cc8a9f7ef4803c37  
enc: spi=864f6ddb esp=aes key=16 1d26e3556afcdb9f8e3e33b563b44228  
ah=sha1 key=20 564d05ef6f7437e1fd0a88d5fee7b6567f9d387e  
dec: pkt/s bytes=0/0, enc:pkt/s bytes=0/0  
npu_flag=00 npu_rgly=113.1.1.3 npu_lgly=112.1.1.2 npu_sclid=53 dec_npuid=0 enc_npuid= 
```

# diagnose firewall proute list list route policy info(vf=vd2): 

id=2132869121 vwl_service $=$ 1 vwl_mbr_seq $\equiv$ 1 dscp_tag $\equiv$ 0xff 0xff flags $= 0x0$ tos $= 0x00$ tos_mask $= 0x00$ protocol $= 0$ sport $= 0$ :65535 iif $= 0$ dport $= 1$ -65535 oif $= 111$ oif $= 70$ oif $= 113$ oif $= 71$ destination(1):33.1.1.1-33.1.1.100   
source wildcard(1):0.0.0.0/0.0.0.0   
id $= 2132869122$ vwl_service $= 2$ vwl_mbr_seq $= 2$ dscp_tag $= 0$ xff 0xff flags $= 0x0$ tos $= 0x00$ tos_mask $= 0x00$ protocol $= 0$ sport $= 0$ :65535 iif $= 0$ dport $= 1$ -65535 oif $= 113$ oif $= 71$ destination(1):33.1.1.101-33.1.1.200   
source wildcard(1):0.0.0.0/0.0.0.0 

# Active dynamic BGP neighbor triggered by ADVPN shortcut

When a customer using SD-WAN with ADVPN has numerous IPv4 and IPv6 routes per spoke and there are many spokes in the topology, using ADVPN with a route reflector-based design poses the following challenges: 

l The hub FortiGate will experience high CPU usage due to the amount of processing required to reflect the routes to the spoke FortiGates. 

l Spoke FortiGates will learn many unnecessary routes. 

For such cases, it is more suitable to deploy an IPv4- and IPv6-supported solution without a route-reflector that involves an active dynamic BGP neighbor triggered by an ADVPN shortcut. This solution allows a spoke FortiGate to form a BGP neighbor with another spoke FortiGate only after the shortcut tunnel between them has been established. As a result, the spoke only learns routes from its BGP neighbors. 

# How this solution differs from typical SD-WAN with ADVPN

In a topology where the Spoke 1 and Spoke 2 FortiGates are connected directly to the Hub FortiGate, route reflection will not be enabled. The Hub FortiGate is only configured with each spoke's summary route. An ADVPN shortcut tunnel is established between the Spoke 1 and Spoke 2 FortiGates. The valid routing between the Spoke 1 and Spoke 2 FortiGate is still through the Hub FortiGate at this point. 

When a host behind Spoke 1 tries to connect to a host behind Spoke 2, Spoke 1 first reaches the Hub based on the valid routing table. The Hub determines that the destination is reachable, and the ADVPN shortcut tunnel between the spokes is established. Then, Spoke 1 and Spoke 2 will actively initiate a BGP connection to each other over the shortcut. Once established, they will exchange their routing information using BGP. On both spokes, BGP will resolve those routes on the shortcut and update the routing table accordingly. 

For this solution, the following IPv4/IPv6 BGP configuration settings are required: 

l The hub FortiGate should be configured with neighbor-group and neighbor-range/neighbor-range6. 

l Each spoke FortiGate should be configured with neighbor-group and neighbor-range/neighbor-range6 like the hub. More importantly, each spoke should be configured with set passive disable to ensure spokes are able to initiate dynamic BGP connections between each other. 

l The hub FortiGate should have route reflection disabled (by default) where each neighbor-group setting should have set route-reflector-client disable. 

In the configuration, each of the spokes will form a BGP neighbor relationship with the hub. This is unchanged from the typical SD-WAN with ADVPN configuration. 

# Example

This example configuration contains the following structure: 

l Use SD-WAN member 1 (via ISP1) and its dynamic shortcuts for Financial Department traffic. 

l Use SD-WAN member 2 (via ISP2) and its dynamic shortcuts for Engineering Department traffic. 

l Internal subnets of Spoke 1: 

l IPv4: 22.1.1.0/24 

l IPv6: 2001:22::/64 

l Internal subnets of Spoke 2: 

l IPv4: 33.1.1.0/24 

l Financial Department: 33.1.1.1 to 33.1.1.100 

l Engineering Department: 33.1.1.101 to 33.1.1.200 

l IPv6: 2001:33::/64 

l Financial Department: 2001:33::1 to 2001:33::100 

l Engineering Department: 2001:33::101 to 2001:33::200 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/a1cc4eb55463670e2b7aae566ce9ea147988b13b231d20c3101a53ffa4df6f71.jpg)


# To configure the Hub FortiGate:

1. Configure the BGP settings (neighbor group and ranges): 

```tcl
config router bgp  
set as 65100  
set router-id 10.200.1.1  
set ibgp-multipath enable  
config neighbor-group  
edit "EDGE"  
    set activate6 disable  
    set remote-as 65100  
    set update-source "lo1"  
    set route-reflector-client disable  
    next  
    edit "EDGEv6"  
    set activate disable  
    set remote-as 65100  
    set update-source "lo1"  
    set route-reflector-client disable  
    next  
end  
config neighbor-range  
edit 2  
    set prefix 10.200.1.0 255.255.255.0  
    set neighbor-group "EDGE"  
    next  
end  
config neighbor-range6  
edit 2  
    set prefix6 2001::10:200:1:0/112 
```

```txt
set neighbor-group "EDGEv6"  
next  
end  
config network  
edit 2  
set prefix 10.200.1.0 255.255.255.0  
next  
edit 4  
set prefix 33.0.0.0 255.0.0.0  
next  
edit 5  
set prefix 22.0.0.0 255.0.0.0  
next  
end  
config network6  
edit 4  
set prefix6 2001:33::/32  
next  
edit 2  
set prefix6 2001:22::/32  
next  
end  
end 
```

2. Configure the static routes. 

a. For IPv4: 

```txt
config router static  
edit 33  
set dst 33.0.0.0 255.0.0.0  
set blackhole enable  
set vrf 0  
next  
edit 22  
set dst 22.0.0.0 255.0.0.0  
set blackhole enable  
set vrf 0  
next  
end 
```

b. For IPv6: 

```tcl
config router static6  
edit 33  
set dst 2001:33::/32  
set blackhole enable  
set vrf 0  
next  
edit 22  
set dst 2001:22::/32  
set blackhole enable  
set vrf 0 
```

```txt
next end 
```

The following IPv4 summary routes are advertised: 

l 33.0.0.0/8 

l 22.0.0.0/8 

The following IPv6 summary routes are advertised: 

l 2001:33::/32 

l 2001:22::/32 

Because route reflection has been disabled in this example, initially, Spoke 1 will not know the local subnet of Spoke 2, and Spoke 2 will not know the local subnet of Spoke 1. Therefore, for traffic routing, summary routes are configured on the hub as blackhole routes and then advertised to the spokes using BGP. 

For example, for traffic from the local subnet of Spoke 2 destined for the local subnet of Spoke 1: 

l For the IPv4 case, the summary route 22.0.0.0/8, which includes the local subnet of Spoke 1 (22.1.1.0/24), is advertised to Spoke 2. When Spoke 2 sends traffic destined for 22.1.1.0/24 to the Hub, the Hub forwards this traffic to Spoke 1 since they are BGP neighbors. 

l For the IPv6 case, the summary route 2001:22::/32, which includes the local subnet of Spoke 1 (2001:22::/64), is advertised to Spoke 2. When Spoke 2 sends traffic destined for 2001:22::/64 to the Hub, the Hub forwards this traffic to Spoke 1 since they are BGP neighbors. 

Although traffic from spoke-to-spoke goes through the hub first, it is expected that the spoke will eventually go through the shortcut tunnel. 

# To configure the Spoke 1 FortiGate:

1. Configure the SD-WAN settings: 

```tcl
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "spoke1-1"  
set cost 10  
next  
edit 2  
set interface "spoke-2"  
set cost 20  
next  
end  
config health-check  
edit "ping"  
set server "11.11.11.11"  
set source 10.200.1.100  
set members 1 2 
```

```txt
config sla edit 1 set latency-threshold 200 set jitter-threshold 50 next end next end config service edit 1 set dst "financial-department" set priority-members 1 next edit 2 set dst "engineering-department" set priority-members 2 next edit 61 set addr-mode ipv6 set priority-members 1 set dst6 "financial-department-IPv6" next edit 62 set addr-mode ipv6 set priority-members 2 set dst6 "engineering-department-IPv6" next end end 
```

2. Configure the BGP settings (neighbor group and ranges): 

```tcl
config router bgp  
set as 65100  
set router-id 10.200.1.100  
set ibgp-multipath enable  
config neighbor  
edit "10.200.1.1"  
set activate6 disable  
set remote-as 65100  
set connect-timer 10  
set update-source "lo1"  
next  
edit "2001::10:200:1:1"  
set advertisement-interval 1  
set activate disable  
set remote-as 65100  
set update-source "lo1"  
next  
end  
config neighbor-group  
edit "spokes" 
```

```txt
set activate6 disable set passive disable set remote-as 65100 set update-source "lo1" next edit "spokesv6" set activate disable set passive disable set remote-as 65100 set update-source "lo1" next end config neighbor-range edit 1 set prefix 10.200.1.0 255.255.255.0 set neighbor-group "spokes" next end config neighbor-range6 edit 1 set prefix6 2001::10:200:1:0/112 set neighbor-group "spokesv6" next end config network edit 3 set prefix 22.1.1.0 255.255.255.0 next end config network6 edit 1 set prefix6 2001:22::/64 next end 
```

Verifying the configuration before a spoke-to-spoke shortcut VPN is established 

# IPv4 use case

# To verify the status on Spoke 1:

1. Verify the BGP status: 

```txt
get router info bgp summary  
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100  
BGP table version is 5  
1 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd 
```

```txt
10.200.1.1 4 65100 222 225 3 0 0 00:15:14 3 Total number of neighbors 1 
```

2. Verify the BGP routing table: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 11.11.11.11/32 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11),   
00:15:19 (recursive via spoke1-2 tunnel 111.1.1.11),   
00:15:19, [1/0]   
B 22.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:15:19 (recursive via spoke1-2 tunnel 111.1.1.11),   
00:15:19, [1/0]   
B 33.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:15:19 (recursive via spoke1-2 tunnel 111.1.1.11),   
00:15:19, [1/0] 

# IPv6 use case

# To verify the status on Spoke 1:

1. Verify the BGP status: 

```txt
get router info6 bgp summary  
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100  
BGP table version is 6  
1 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
2001::10:200:1:1 4 65100 223 224 4 0 0 00:15:21 3  
Total number of neighbors 1 
```

2. Verify the BGP routing table: 

get router info6 routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 2001::11:11:11:11/128 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11), 00:15:29 (recursive via spoke1-2 tunnel ::111.1.1.11), 00:15:29, [1024/0]   
B 2001:22::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11), 00:15:29 (recursive via spoke1-2 tunnel ::111.1.1.11), 00:15:29, [1024/0]   
B 2001:33::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11), 00:15:29 (recursive via spoke1-2 tunnel ::111.1.1.11), 00:15:29, [1024/0] 

# Verifying the configuration after a single spoke-to-spoke shortcut VPN is established

# IPv4 use case

To trigger a single spoke-to-spoke shortcut VPN, on host 22.1.1.22, ping the host 33.1.1.33 in the Financial Department. Because of the SD-WAN rule, use SD-WAN member 1 (via ISP1) and its dynamic shortcuts to reach hosts in the Financial Department. 

# To verify the status on Spoke 1:

1. Verify the BGP status: 

```txt
get router info bgp summary  
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100  
BGP table version is 6  
1 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
10.200.1.1 4 65100 252 254 3 0 0 00:17:22 3  
10.200.1.101 4 65100 6 6 5 0 0 00:00:14 1  
Total number of neighbors 2 
```

Spoke 1 has as its BGP neighbors: 

l Hub FortiGate at 10.200.1.1 

l Spoke 2 FortiGate at 10.200.1.101 

2. Verify the BGP routing table: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 11.11.11.11/32 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11),   
00:17:26 (recursive via spoke1-2 tunnel 111.1.1.11),   
00:17:26, [1/0]   
B 22.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:17:26 (recursive via spoke1-2 tunnel 111.1.1.11),   
00:17:26, [1/0]   
B 33.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:17:26 (recursive via spoke1-2 tunnel 111.1.1.11),   
00:17:26, [1/0]   
B 33.1.1.0/24 [200/0] via 10.200.1.101 (recursive via spoke1-1_0 tunnel 13.1.1.3),   
00:00:18, [1/0] 

The remote route learned from Spoke 2 through the spoke1_1_0 tunnel and using BGP is 33.1.1.0/24. 

# IPv6 use case

To trigger a single spoke-to-spoke shortcut VPN over IPv6, on host 2001:22::22/64, ping the host 2001:33::33/64 in the Financial Department. Because of the SD-WAN rule, use SD-WAN member 1 (via ISP1) and its dynamic shortcuts to reach hosts in the Financial Department. 

# To verify the status on Spoke 1:

# 1. Verify the BGP status:

```txt
get router info6 bgp summary  
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100  
BGP table version is 7  
1 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
2001::10:200:1:1 4 65100 253 254 4 0 0 00:17:28 3  
2001::10:200:1:101 4 65100 7 7 6 0 0 00:00:21 1  
Total number of neighbors 2 
```

Spoke 1 has as its BGP neighbors: 

l Hub FortiGate at 2001::10:200:1:1 

l Spoke 2 FortiGate at 2001::10:200:1:101 

# 2. Verify the BGP routing table:

get router info6 routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 2001::11:11:11:11/128 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11), 00:17:30 (recursive via spoke1-2 tunnel ::111.1.1.11), 00:17:30, [1024/0]   
B 2001:22::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11), 00:17:30 (recursive via spoke1-2 tunnel ::111.1.1.11), 00:17:30, [1024/0]   
B 2001:33::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11), 00:17:30 (recursive via spoke1-2 tunnel ::111.1.1.11), 00:17:30, [1024/0]   
B 20O1:33::/64 [2oO/0] via 20O1::1O:2Oo:1:1OoI (recursive via spoke1-1_0 tunnel ::13.1.1.3), 00:OO:24, [1O24/0] 

The remote route learned from Spoke 2 through the spoke1-1_0 tunnel and using BGP is 2001:33::/64. 

# Verifying the configuration after a second spoke-to-spoke shortcut VPN is established

# IPv4 use case

To trigger a second spoke-to-spoke shortcut VPN, on host 22.1.1.22, ping the host 33.1.1.133 in the Engineering Department. Because of the SD-WAN rule, use SD-WAN member 2 (via ISP2) and its dynamic shortcuts to reach hosts in the Engineering Department. 

# To verify the status on Spoke 1:

# 1. Verify the BGP status:

```txt
get router info bgp summary  
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100  
BGP table version is 6  
1 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
10.200.1.1 4 65100 263 265 3 0 0 00:18:12 3  
10.200.1.101 4 65100 17 17 5 0 0 00:01:04 1  
Total number of neighbors 
```

Spoke 1 continues to have its BGP neighbors: 

l Hub FortiGate at 10.200.1.1 

l Spoke 2 FortiGate at 10.200.1.101 

# 2. Verify the BGP routing table:

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 11.11.11.11/32 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11),   
00:18:17 (recursive via spoke1-2 tunnel 111.1.1.11),   
00:18:17, [1/0]   
B 22.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:18:17 (recursive via spoke1-2 tunnel 111.1.1.11),   
00:18:17, [1/0]   
B 33.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:18:17 (recursive via spoke1-2 tunnel 111.1.1.11),   
00:18:17, [1/0]   
B 33.1.1.0/24 [200/0] via 10.200.1.101 (recursive via spoke1-1_0 tunnel 13.1.1.3),   
00:01:09 (recursive via spoke1-2_0 tunnel 113.1.1.3),   
00:01:09, [1/0] 

The remote route learned from Spoke 2 through the spoke1-2_0 tunnel and using BGP is 33.1.1.0/24. 

# IPv6 use case

To trigger a second spoke-to-spoke shortcut VPN over IPv6, on host 2001:22::22/64, ping the host 2001:33::133/64 in the Engineering Department. Because of the SD-WAN rule, use SD-WAN member 2 (via ISP2) and its dynamic shortcuts to reach hosts in the Engineering Department. 

# To verify the status on Spoke 1:

# 1. Verify the BGP status:

```txt
get router info6 bgp summary VRF 0 BGP router identifier 10.200.1.100, local AS number 65100 
```

```txt
BGP table version is 7  
1 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
2001::10:200:1:1 4 65100 264 265 4 0 0 00:18:18 3  
2001::10:200:1:101 4 65100 19 19 6 0 0 00:01:11 1  
Total number of neighbors 2 
```

Spoke 1 continues to have its BGP neighbors: 

l Hub FortiGate at 2001::10:200:1:1 

l Spoke 2 FortiGate at 2001::10:200:1:101 

2. Verify the BGP routing table: 

get router info6 routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 2001::11:11:11:11/128 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11), 00:18:20 (recursive via spoke1-2 tunnel ::111.1.1.11), 00:18:20, [1024/0]   
B 2001:22::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11), 00:18:20 (recursive via spoke1-2 tunnel ::111.1.1.11), 00:18:20, [1024/0]   
B 2001:33::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11), 00:18:20 (recursive via spoke1-2 tunnel ::111.1.1.11), 00:18:20, [1024/0]   
B 20O1:33::/64 [2oO/0] via 2OoI::IOoO:1:IOI (recursive via spoke1-1_0 tunnel ::13.1.1.3), 00:01:14 (recursive via spoke1-2_0 tunnel ::113.1.1.3), 00:01:14, [1O24/0] 

The remote route learned from Spoke 2 through the spoke1-2_0 tunnel and using BGP is 2001:33::/64. 

# SD-WAN monitor on ADVPN shortcuts

SD-WAN monitors ADVPN shortcut link quality by dynamically creating link monitors for each ADVPN link. The dynamic link monitor on the spoke will use ICMP probes and the IP address of the gateway as the monitored server. These ICMP probes will not be counted as actual user traffic that keeps the spoke-tospoke tunnel alive. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/05a35253ac16a8959178d3524cfcf09e7ac14288dc6d684937fec75d31c3d92d.jpg)


l When no shortcut is established: 

```python
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel-1): state(alive), packet-loss(0.000%) latency(0.038), jitter(0.006)sla_map=0x3
Seq(2 tunnel-2): state(alive), packet-loss(0.000%) latency(0.035), jitter(0.004)sla_map=0x3 
```

l When one shortcut is established: 

```python
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel-1): state(alive), packet-loss(0.000%) latency(0.039), jitter(0.003) sla_map=0x3
Seq(1 tunnel-1_0): state(alive), packet-loss(0.000%) latency(0.060), jitter(0.023) sla_map=0x3
Seq(2 tunnel-2): state(alive), packet-loss(0.000%) latency(0.035), jitter(0.002) sla_map=0x3 
```

l When more than one shortcut is established: 

```python
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel-1): state(alive), packet-loss(0.000%) latency(0.036), jitter(0.004) sla_map=0x3
Seq(1 tunnel-1_0): state(alive), packet-loss(0.000%) latency(0.041), jitter(0.009) sla_map=0x3
Seq(2 tunnel-2): state(alive), packet-loss(0.000%) latency(0.030), jitter(0.005) sla_map=0x3
Seq(2 tunnel-2_0): state(alive), packet-loss(0.000%) latency(0.031), jitter(0.004) sla_map=0x3 
```

# Hold down time to support SD-WAN service strategies

In a hub and spoke SD-WAN topology with shortcuts created over ADVPN, a downed or recovered shortcut can affect which member is selected by an SD-WAN service strategy. When a downed shortcut tunnel recovers and the shortcut is added back into the service strategy, the shortcut is held at a low priority until the hold down time has elapsed. 

By default, the hold down time is zero seconds. It can be set to 0 - 10000000 seconds. 

The hold down time also applies to the primary VPN tunnels between hub and spoke devices. 

# To configure the hold down time:

```txt
config system sdwan
    config service
    edit 1
    set hold-down-time <integer>
    next
    end
end 
```

# Example

In this example, the hold down time is set to 15 seconds, and then the SD-WAN service is looked at before and after the hold down elapses after a downed shortcut recovers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/8a3e4714cecfcd14fa0e891e80b56dc02c483df5496faf8b054e867f38dd16b2.jpg)


# To configure the hold down time:

```txt
config system sdwan config service edit 1 set hold-down-time 15 next end end 
```

# To view which SD-WAN member is selected before and after the hold down time elapses:

Before the hold down time has elapsed: 

```txt
# diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x200  
Gen(34), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(priority), link-cost-factorpacket-loss), link-cost-threshold(0), health-check(ping)  
Hold down time(15) seconds, Hold start at 2003 second, now 2010  
Member sub interface(4): 
```

1: seq_num(1), interface(vd2-1): 1: vd2-1_0(86)   
3: seq_num(2), interface(vd2-2): 1: vd2-2_0(88)   
Members(4): 1: Seq_num(1 vd2-1), alive, packet loss: $27.000\%$ , selected 2: Seq_num(2 vd2-2_0), alive, packet loss: $0.000\%$ , selected 3: Seq_num(2 vd2-2), alive, packet loss: $0.000\%$ , selected 4: Seq_num(1 vd2-1_0), alive, packet loss: $61.000\%$ , selected Dst address(1): 33.1.1.101-33.1.1.200 

After the hold down time has elapsed: 

diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x200$ Gen(35), TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ , Protocol(0: 1->65535), Mode(priority), link-cost-factorpacket-loss),   
link-cost-threshold(0), health-check(ping)   
Hold down time(15) seconds, Hold start at 2018 second, now 2019   
Member sub interface(4): 2: seq_num(2),interface(vd2-2): 1: vd2-2_0(88) 3: seq_num(1),interface(vd2-1): 1: vd2-1_0(86) Members(4): 1: Seq_num(2 vd2-2_0), alive, packet loss: $0.000\%$ , selected 2:Seq_num(2 vd2-2), alive, packet loss: $0.000\%$ , selected 3:Seq_num(1 vd2-1), alive, packet loss: $24.000\%$ , selected 4:Seq_num(1 vd2-1_0), alive, packet loss: $44.000\%$ , selected Dst address(1): 33.1.1.101-33.1.1.200 

# Keeping sessions in established ADVPN shortcuts while they remain in SLA

In an SD-WAN hub and spoke configuration where ADVPN is used, when a primary shortcut goes out of SLA, traffic switches to the backup shortcut. During idle timeout, sessions will prefer using the primary parent tunnel and try to establish a new primary shortcut. However, because it is out of SLA, traffic switches back to the backup shortcut, which causes unnecessary traffic interruption. 

The sla-stickiness option keeps existing sessions on the established ADVPN shortcuts while they remain in SLA instead of switching to a new link every idle timeout. New sessions will be routed through the primary shortcut if it is in SLA. 

```tcl
config system sdwan
    config service
    edit <id>
        set mode sla
        set sla-stickiness {enable | disable} 
```

```txt
next end end 
```

The sla-stickiness option can be applied in the following use cases. 

# Use case 1:

1. The sessions will switch over to the backup shortcut due to the primary shortcut being out of SLA. 

2. After an idle timeout, the primary shortcut is torn down, and the routes will be reinstalled on the primary parent tunnel. 

3. When sla-stickiness is enabled, even though the primary parent tunnel is preferred, established ADVPN sessions will remain on the backup shortcut (stickiness) instead of switching to the primary parent tunnel. 

4. New sessions will be routed to the primary parent tunnel and trigger the primary shortcut, then traffic switches to the primary shortcut if it is in SLA. 

# Use case 2:

1. The sessions will switch over to the backup shortcut due to the primary shortcut being out of SLA. 

2. After some time, the primary shortcut becomes in SLA. 

3. When sla-stickiness is enabled, even though primary shortcut is preferred, established ADVPN sessions will remain on the backup shortcut (stickiness) instead of switching to the primary shortcut. 

4. New sessions will be routed through the primary shortcut. 

# Example topology

The following examples demonstrates using the sla-stickiness option. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/08c197ce448c76d32db426f998c5e29daa6f471d2e5c0e9972615f9c6aeaa96e.jpg)


After an idle timeout occurs, existing sessions remain on the spoke12-p1_0 backup shortcut tunnel. New sessions will try to create a shortcut over spoke11-p1, but will fall back to spoke12-p1_0 when it detects spoke11-p1 is out of SLA. 

Only use case 2 is applicable in ADVPN 2.0 with shortcut stickiness. 

# Use case 1 example

# To configure shortcut stickiness for ADVPN shortcuts:

1. Configure SD-WAN on the Spoke_1 FortiGate: 

```txt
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
end  
config health-check  
edit "1"  
set server "9.0.0.1"  
set members 1 2  
config ssl  
edit 1  
next  
end  
next  
end  
config service  
edit 1  
set name "1"  
set mode ssl  
set ssl-stickiness enable  
set dst "all"  
set src "10.1.100.0"  
config ssl  
edit "1"  
set id 1  
next  
end  
set priority-members 1 2  
next  
end 
```

2. Verify the SD-WAN configuration. 

a. Verify the health check status: 

```txt
diagnose sys sdwan health-check Health Check(1): 
```

```txt
Seq(1 spoke11-p1): state(alive), packet-loss(0.000%) latency(0.368), jitter(0.051), mos (4.404), bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x1  
Seq(2 spoke12-p1): state(alive), packet-loss(0.000%) latency(0.211), jitter(0.019), mos (4.404), bandwidth-up(999999), bandwidth-dw(999979), bandwidth-bi(1999978) sla_map=0x1 
```

b. Verify the service status: 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x2200$ use-shortcut-sla sla-stickiness Tie break:cfg Gen(1),TOS $(0\texttt{x} 0 / 0\texttt{x} 0)$ ,Protocol(0:1->65535),Mode(sla),sla compare-order Members(2): 1:Seq_num(1 spoke11-p1), alive,sla(0x1),gid(0),cfg_order(0),local cost(0), selected 2:Seq_num(2 spoke12-p1), alive,sla(0x1),gid(0),cfg_order(1),local cost(0), selected Src address(1): 10.1.100.0-10.1.100.255 Dst address(1): 0.0.0.0-255.255.255.255 

The SD-WAN service rule prefers the primary parent tunnel (spoke11-p1) over the backup parent tunnel (spoke12-p1) before shortcuts are established. 

3. Send traffic from PC-1 to PC-2 to trigger the primary shortcut. Verify the diagnostics. 

a. Run a sniffer trace: 

```txt
# diagnose sniffer packet any 'host 192.168.5.44' 4  
interfaces=[any]  
filters=[host 192.168.5.44]  
14.878761 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request  
14.878905 spoke11-p1 out 10.1.100.22 -> 192.168.5.44: icmp: echo request  
14.879842 spoke11-p1 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
14.880082 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
15.879761 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request  
15.879882 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request  
15.880433 spoke11-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
15.880496 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply 
```

The SD-WAN service rule sends traffic to the parent tunnel (spoke11-p1) initially, and then switches to the primary shortcut tunnel (spoke11-p1_0) once it is established. 

b. Verify the service status: 

```python
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x2200 use-shortcut-sla sha-stickiness
Tie break:cfg
    Gen(2), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sha compare-order
    Member sub interface(3):
        2: seq_num(1), interface(spoke11-p1): 
```

```txt
1: spoke11-p1_0(57)  
Members(3):  
1: Seq_num(1 spoke11-p1_0), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), selected  
2: Seq_num(1 spoke11-p1), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), selected  
3: Seq_num(2 spoke12-p1), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), selected  
Src address(1): 10.1.100.0-10.1.100.255  
Dst address(1): 0.0.0.0-255.255.255.255 
```

The SD-WAN service rule prefers the primary shortcut tunnel (spoke11-p1_0) over other tunnels. 

4. Make the primary shortcut be out of SLA. The traffic will switch to the backup parent tunnel and trigger the backup shortcut. Verify the diagnostics. 

a. Run a sniffer trace: 

```txt
# diagnose sniffer packet any 'host 192.168.5.44' 4  
interfaces=[any]  
filters=[host 192.168.5.44]  
20.588046 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request  
20.588157 spoke12-p1 out 10.1.100.22 -> 192.168.5.44: icmp: echo request  
20.588791 spoke12-p1 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
20.588876 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
21.589079 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request  
21.589190 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request  
21.589661 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
21.589733 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply 
```

When the primary shortcut tunnel goes out of SLA (spoke11-p1_0, alive, sla(0x0)), traffic reroutes to the backup parent tunnel (spoke12-p1) and then to the backup shortcut tunnel (spoke12-p1_0) once established. 

b. Verify the service status: 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x2200$ use-shortcut-sla sla-stickiness Tie break:cfg Gen(23),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0:1->65535),Mode(sla),sla compare-order Member sub interface(4): 1: seq_num(1),interface(spoke11-p1): 1: spoke11-p1_0(62) 3: seq_num(2),interface(spoke12-p1): 1: spoke12-p1_0(63) Members(4): 1:Seq_num(1 spoke11-p1), alive,sla $(0\times 1)$ ,gid(0),cfg_order(0),local cost(0), selected 2:Seq_num(2 spoke12-p1_0),alive,sla $(0\times 1)$ ,gid(0),cfg_order(1),local cost(0), selected 

```txt
3: Seq_num(2 spoke12-p1), alive, sla(0x1), gid(0),cfg_order(1),local cost(0), selected 4:Seq_num(1 spoke11-p1_0),alive,sla(0x0),gid(0),cfg_order(0),local cost(0), selected Src address(1): 10.1.100.0-10.1.100.255 Dst address(1): 0.0.0.0-255.255.255.255 
```

The backup shortcut tunnel (spoke12-p1_0) is now preferred. 

5. After an idle timeout, the primary shortcut is torn down. The primary parent tunnel is now preferred, but traffic is still kept on the backup shortcut due to sla-stickiness being enabled. Verify the diagnostics. 

a. Verify the service status: 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x2200$ use-shortcut-sla sla-stickiness Tie break:cfg Gen(24),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0:1->65535),Mode(sla),sla compare-order Member sub interface(3): 3: seq_num(2),interface(spoke12-p1): 1: spoke12-p1_0(63) Members(3): 1:Seq_num(1 spoke11-p1), alive,sla $(0\times 1)$ ,gid(0),cfg_order(0),local cost(0), selected 2:Seq_num(2 spoke12-p1_0),alive,sla $(0\times 1)$ ,gid(0),cfg_order(1),local cost(0), selected 3:Seq_num(2 spoke12-p1),alive,sla $(0\times 1)$ ,gid(0),cfg_order(1),local cost(0), selected Src address(1): 10.1.100.0-10.1.100.255 Dst address(1): 0.0.0.0-255.255.255.255 

b. Run a sniffer trace: 

```txt
# diagnose sniffer packet any 'host 192.168.5.44' 4
interfaces=[any]
filters=[host 192.168.5.44]
1.065143 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
1.065218 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
1.065471 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
1.065508 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
2.066155 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
2.066198 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
2.066442 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
2.066480 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
3.067201 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
3.067255 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request 
```

```txt
3.067507 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
3.067544 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply 
```

6. Send new traffic from PC1 to PC2. The traffic is routed to the primary parent tunnel and triggers the primary shortcut, then traffic will switch to the primary shortcut if it is in SLA. Verify the connection. 

a. Run a sniffer trace: 

```markdown
# diagnose sniffer packet any 'host 192.168.5.4' 4  
interfaces=[any]  
filters=[host 192.168.5.4]  
17.120310 port2 in 10.1.100.22 -> 192.168.5.4: icmp: echo request  
17.120475 spoke11-p1 out 10.1.100.22 -> 192.168.5.4: icmp: echo request  
17.121096 spoke11-p1 in 192.168.5.4 -> 10.1.100.22: icmp: echo reply  
17.121151 port2 out 192.168.5.4 -> 10.1.100.22: icmp: echo reply  
18.121331 port2 in 10.1.100.22 -> 192.168.5.4: icmp: echo request  
18.121480 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.4: icmp: echo request  
18.121954 spoke11-p1_0 in 192.168.5.4 -> 10.1.100.22: icmp: echo reply  
18.122007 port2 out 192.168.5.4 -> 10.1.100.22: icmp: echo reply  
... 
```

At first, traffic tries to go to the primary parent tunnel so that it can trigger the primary shortcut to establish. The primary shortcut (spoke11-p1_0) is in SLA and new traffic flows through it. 

```txt
14.194066 port2 in 10.1.100.22 -> 192.168.5.4: icmp: echo request  
14.194247 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.4: icmp: echo request  
14.194499 spoke12-p1_0 in 192.168.5.4 -> 10.1.100.22: icmp: echo reply  
14.194565 port2 out 192.168.5.4 -> 10.1.100.22: icmp: echo reply  
15.195093 port2 in 10.1.100.22 -> 192.168.5.4: icmp: echo request  
15.195174 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.4: icmp: echo request  
15.195326 spoke12-p1_0 in 192.168.5.4 -> 10.1.100.22: icmp: echo reply  
15.195361 port2 out 192.168.5.4 -> 10.1.100.22: icmp: echo reply 
```

After the primary shortcut goes out of SLA, the traffic switches to the backup shortcut (spoke12- p1_0). 

b. Verify the service status: 

```python
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x2200 use-shortcut-sla sla-stickiness
Tie break:_cfg
    Gen(36), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla compare-order
    Member sub interface(4):
        1: seq_num(1), interface(spoke11-p1):
            1: spoke11-p1_0(67)
        3: seq_num(2), interface(spoke12-p1):
            1: spoke12-p1_0(66)
        Members(4):
            1: Seq_num(1 poke11-p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
        selected
        2: Seq_num(2 poke12-p1_0), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), 
```

```txt
selected 3:Seq_num(2 spoke12-p1), alive, sla(0x1),gid(0)，cfg_order(1)，local cost(0), selected 4:Seq_num(1 spoke11-p1_0), alive,sla(0x0)，gid(0)，cfg_order(0)，local cost(0), selected Src address(1): 10.1.100.0-10.1.100.255 Dst address(1): 0.0.0.0-255.255.255.255 
```

New traffic switches back to the backup shortcut while the primary shortcut is still out of SLA. 

# Use case 2 example

# To configure shortcut stickiness for ADVPN shortcuts:

1. Configure SD-WAN on the Spoke_1 FortiGate: 

```tcl
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
set advpn-select enable  
set advpn-health-check "1"  
next  
end  
config members  
edit 1  
set interface "spoke11-p1"  
set transport-group 1  
next  
edit 2  
set interface "spoke12-p1"  
set transport-group 2  
next  
end  
config health-check  
edit "1"  
set server "9.0.0.1"  
set members 1 2  
config sla  
edit 1  
next  
end  
next  
end  
config service  
edit 1  
set name "1"  
set mode sla  
set dst "all" 
```

```txt
set src "10.1.100.0"  
set sla-stickiness enable  
config sla  
edit "1"  
set id 1  
next  
end  
set priority-members 1 2  
next  
end 
```

2. Verify the SD-WAN configuration. 

a. Verify the health check status: 

# diagnose sys sdwan health-check   
Health Check(1):   
Seq(1 spoke11-p1): state(alive), packet-loss(0.000%), latency(0.186), jitter(0.040), mos (4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999996), bandwidth-bi (1999995), sla_map $= 0x1$ Seq(2 spoke12-p1): state(alive), packet-loss(0.000%), latency(0.131), jitter(0.018), mos (4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999996), bandwidth-bi (1999995), sla_map $= 0x1$ 

b. Verify the service status: 

```csv
# diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0xc200 use-shortcut-sla use-shortcut sla-stickiness  
Tie break:cfg  
Shortcut priority:3  
Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order  
Members(2):  
1: Seq_num(1 spoke11-p1 virtual-wan-link), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), selected  
2: Seq_num(2 spoke12-p1 virtual-wan-link), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), selected  
Src address(1):  
10.1.100.0-10.1.100.255  
Dst address(1):  
0.0.0.0-255.255.255.255 
```

The SD-WAN service rule prefers the primary parent tunnel (spoke11-p1) over the backup parent tunnel (spoke12-p1) before shortcuts are established. 

3. Send traffic from PC-1 to PC-2 to trigger the primary shortcut. Verify the diagnostics. 

a. Run a sniffer trace: 

```markdown
# diagnose sniffer packet any 'host 192.168.5.44' 4interfaces=[any] filters=[host 192.168.5.44]  
3.323508 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request  
3.323600 spike11-p1 out 10.1.100.22 -> 192.168.5.44: icmp: echo request 
```

```txt
3.324079 spoke11-p1 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
3.324246 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
4.324515 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request  
4.324576 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request  
4.325037 spoke11-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
4.325066 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply 
```

The SD-WAN service rule sends traffic to the parent tunnel (spoke11-p1) initially, and then switches to the primary shortcut tunnel (spoke11-p1_0) once it is established. 

b. Verify the service status: 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0$ xc200 use-shortcut-sla use-shortcut sla-stickiness Tie break:cfg Shortcut priority:3 Gen(27),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(sla),sla-compareorder Member sub interface(3): 2: seq_num(1),interface(spoke11-p1): 1: spoke11-p1_0(82) Members(3): 1:Seq_num(1 spoke11-p1_0 virtual-wan-link), alive,sla(0x1),gid(0),cfg_order(0), local cost(0), selected 2:Seq_num(1 spoke11-p1 virtual-wan-link), alive,sla(0x1),gid(0),cfg_order(0), local cost(0), selected 3:Seq_num(2 spoke12-p1 virtual-wan-link), alive,sla(0x1),gid(0),cfg_order(1), local cost(0), selected Src address(1): 10.1.100.0-10.1.100.255 Dst address(1): 0.0.0.0-255.255.255.255 

The SD-WAN service rule prefers the primary shortcut tunnel (spoke11-p1_0) over other tunnels. 

4. Make the primary shortcut be out of SLA. The traffic will switch to the backup parent tunnel and trigger the backup shortcut. Verify the diagnostics. 

a. Run a sniffer trace: 

```txt
# diagnose sniffer packet any 'host 192.168.5.44' 4
interfaces=[any]
filters=[host 192.168.5.44]
27.299268 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
27.299331 spoke12-p1 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
27.299862 spoke12-p1 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
27.299889 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
28.300301 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
28.300372 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
28.300938 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
28.300970 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply 
```

When the primary shortcut tunnel goes out of SLA (spoke11-p1_0, alive, sla(0x0)), traffic reroutes to the backup parent tunnel (spoke12-p1) and then to the backup shortcut tunnel (spoke12-p1_0) 

once established. 

b. Verify the service status: 

```txt
# diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0xc200 use-shortcut-sla use-shortcut sla-stickiness  
Tie break:cfg  
Shortcut priority:3  
Gen(38), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order  
Member sub interface(4):  
2: seq_num(1), interface(spoke11-p1):  
1: spoke11-p1_0(84)  
3: seq_num(2), interface(spoke12-p1):  
1: spoke12-p1_0(85)  
Members(4):  
1: Seq_num(2 spoke12-p1_0 virtual-wan-link), alive, sla(0x1), gid(0),_cfg_order(1), local cost(0), selected  
2: Seq_num(1 spoke11-p1 virtual-wan-link), alive, sla(0x1), gid(0),_cfg_order(0), local cost(0), selected  
3: Seq_num(2 spoke12-p1 virtual-wan-link), alive, sla(0x1), gid(0),_cfg_order(1), local cost(0), selected  
4: Seq_num(1 spoke11-p1_0 virtual-wan-link), alive, sla(0x0), gid(0),_cfg_order(0), local cost(0), selected  
Src address(1):  
10.1.100.0-10.1.100.255  
Dst address(1):  
0.0.0.0-255.255.255.255 
```

The backup shortcut tunnel (spoke12-p1_0) is now preferred. 

5. After an idle timeout, the primary shortcut is torn down. The primary parent tunnel is now preferred, but traffic is still kept on the backup shortcut due to sla-stickiness being enabled. Verify the diagnostics. 

a. Verify the service status: 

```txt
# diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0xc200 use-shortcut-sla use-shortcut sla-stickiness  
Tie break:cfg  
Shortcut priority:3  
Gen(42), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order  
Member sub interface(4):  
3: seq_num(1), interface(spoke11-p1):  
1: spoke11-p1_0(84)  
4: seq_num(2), interface(spoke12-p1):  
1: spoke12-p1_0(85)  
Members(4):  
1: Seq_num(1 spoke11-p1_0 virtual-wan-link), alive, sla(0x1), gid(0),_cfg_order(0), local cost(0), selected  
2: Seq_num(2 spoke12-p1_0 virtual-wan-link), alive, sla(0x1), gid(0),_cfg_order(1), local cost(0), selected  
3: Seq_num(1 spoke11-p1 virtual-wan-link), alive, sla(0x1), gid(0),_cfg_order(0), local cost(0), selected  
4: Seq_num(2 spoke12-p1 virtual-wan-link), alive, sla(0x1), gid(0),_cfg_order(1), 
```

```txt
local cost(0), selected  
Src address(1): 10.1.100.0-10.1.100.255  
Dst address(1): 0.0.0.0-255.255.255.255 
```

b. Run a sniffer trace: 

```markdown
# diagnose sniffer packet any 'host 192.168.5.44' 4interfaces=[any] filters=[host 192.168.5.44]  
0.636838 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request  
0.636866 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request  
0.637067 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
0.637082 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
1.637876 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request  
1.637900 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request  
1.638090 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
1.638105 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply 
```

6. Send new traffic from PC1 to PC2 and run a sniffer trace. The traffic is routed to the primary shortcut. 

```markdown
# diagnose sniffer packet any 'host 192.168.5.4' 4interfaces=[any]
filters=[host 192.168.5.44]
2.792200 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
2.792302 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
2.792612 spoke11-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
2.792651 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
3.793217 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
3.793273 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
3.793522 spoke11-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
3.793560 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply 
```

# Using a single IKE elector in ADVPN to match all SD-WAN control plane traffic

In the SD-WAN with ADVPN use case, two spokes can communicate with each other on the control plane by an ADVPN shortcut. In order to separate the control traffic from data traffic, the IKE creates a dynamic selector for health check packets sent between the spokes. BGP traffic is also matched by this dynamic IKE selector. Therefore, when spokes establish BGP peering with other spokes, the BGP traffic does not count towards the data traffic and will not impact IPsec idle timeout and shortcut tunnel tear down. 

# Example

In this example, SD-WAN with ADVPN is configured. The IPsec ADVPN shortcut tunnel is required to tear down when it is idle. SD-WAN health checks are configured, and BGP neighbors established between the spokes is required. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/0fadf5e3e74e7fd21144be4f1184b81c28dd89f160ce76279124acc779058479.jpg)


# To configure the Hub FortiGate:

1. Configure the phase 1 interface: 

```txt
config vpn ipsec phase1-interface edit "Hub" set type dynamic set interface "port2" set IKE-version 2 set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set dpd on-idle set auto-discovery-sender enable set psksecret \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* next end 
```

2. Configure the phase 2 interface: 

```txt
config vpn ipsec phase2-interface edit "Hub" set phase1name "Hub" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

3. Configure the VPN interface: 

```txt
config system interface edit "Hub" set vdom "root" 
```

```txt
set ip 10.10.1.250 255.255.255.255  
set allowaccess ping  
set type tunnel  
set remote-ip 10.10.1.254 255.255.255.0  
set snmp-index 50  
set interface "port2"  
next  
end 
```


4. Configure the BGP settings:


```txt
config router bgp  
set as 65412  
config neighbor  
edit "10.10.1.1"  
    set advertisement-interval 0  
    set remote-as 65412  
    set route-reflector-client enable  
    next  
    edit "10.10.1.2"  
    set advertisement-interval 0  
    set remote-as 65412  
    set route-reflector-client enable  
    next  
end  
config network  
edit 1  
    set prefix 174.16.101.0 255.255.255.0  
    next  
end 
```

# To configure the Spoke1 FortiGate:


1. Configure the phase 1 interface:


```txt
config vpn ipsec phase1-interface edit "Spoke1" set interface "port1" set ike-version 2 set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set npu-offload disable set idle-timeout enable set idle-timeoutinterval 5 set auto-discovery-receiver enable set remote-gw 172.16.200.4 set psksecret \*\*\*\*\*\*\*\*\*\* 
```

```txt
next end 
```

2. Configure the phase 2 interface: 

```txt
config vpn ipsec phase2-interface edit "Spoke1" set phase1name "Spoke1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

3. Configure the VPN interface: 

```txt
config system interface edit "Spoke1" set vdom "root" set ip 10.10.1.1 255.255.255.255 set allowaccess ping set type tunnel set remote-ip 10.10.1.254 255.255.255.0 set snmp-index 28 set interface "port1" next end 
```

4. Configure the BGP settings: 

```txt
config router bgp  
set as 65412  
config neighbor  
edit "10.10.1.250"  
set advertisement-interval 0  
set remote-as 65412  
next  
edit "10.10.1.2"  
set remote-as 65412  
next  
end  
config network  
edit 1  
set prefix 10.1.100.0 255.255.255.0  
next  
end 
```

5. Configure the SD-WAN settings: 

```txt
config system sdwan set status enable config zone 
```

```txt
edit "virtual-wan-link"   
next   
end   
config members edit 1 set interface "Spoke1"   
next   
end   
config health-check edit "1" set server "174.16.101.44" set members 0   
next   
end   
end 
```

# To configure the Spoke2 FortiGate:

1. Configure the phase 1 interface: 

```txt
config vpn ipsec phase1-interface edit "Spoke2" set interface "wan1" set Ike-version 2 set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set npu-offload disable set idle-timeout enable set idle-timeoutinterval 5 set auto-discovery-receiver enable set remote-gw 172.16.200.4 set psksecret \*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* next end 
```

2. Configure the phase 2 interface: 

```txt
config vpn ipsec phase2-interface edit "Spoke2" set phase1name "Spoke2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

3. Configure the VPN interface: 

```txt
config system interface edit "Spoke2" 
```

```txt
set vdom "root"  
set ip 10.10.1.2 255.255.255.255  
set allowaccess ping  
set type tunnel  
set remote-ip 10.10.1.254 255.255.255.0  
set snmp-index 15  
set interface "wan1"  
next  
end 
```

4. Configure the BGP settings: 

```txt
config router bgp  
set as 65412  
config neighbor  
edit "10.10.1.250"  
set advertisement-interval 0  
set remote-as 65412  
next  
edit "10.10.1.1"  
set remote-as 65412  
next  
end  
config network  
edit 1  
set prefix 192.168.4.0 255.255.255.0  
next  
end 
```

5. Configure the SD-WAN settings: 

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "Spoke2"  
next  
end  
config health-check  
edit "1"  
set server "174.16.101.44"  
set members 0  
next  
end 
```

# To verify the configuration:

1. Send traffic between the spokes to establish the ADVPN shortcut. 

2. Verify the IPsec tunnel state on the Spoke1 FortiGate: 

Spoke1 # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
name=Spoke1_0 ver=2 serial=7 172.16.200.1:0->172.16.200.3:0 tun_id=10.10.1.2 tun_id=::10.0.0.3 dst_mtu=1500 dpd-link=on weight=1
bound_if=19 lgwy-static/1 tun=intf mode=dial_inst/3 encaps=none/66224 options[102b0]=create_dev_rgwy-chg frag-rfc role=primary acceptTraffic=1 overlay_id=0
parent=Spoke1 index=0
proxyid_num=2 child_num=0 refcnt=6 ilast=0 olast=0 ad=r/2
stat: rxp=0 txp=1 rxb=0 txb=40
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=1
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=Spoke1 proto=0 sa=1 ref=5 serial=2 adr health-check
src: 0:0.0.0.0-255.255.255.255:0
dst: 0:10.10.1.2-10.10.1.2:0
SA: ref=3 options=92626 type=00 soft=0 mtu=1438 expire=43055/0B replaywin=2048
seqno=214 esn=0 replaywin_lastseq=00000213 qat=0 rekey=0 hash_search_len=1
life: type=01 bytes=0/0 timeout=43189/43200
dec: spi=17a473be esp=aes key=16 40dfada9532cefef5563de71ac5908aa1
ah=sha1 key=20 36e967d9b6fce8807132c3923d0edfae6cb6c115
enc: spi=75cde30a esp=aes key=16 9bf08196d6830455a75bc676e04c816f
ah=sha1 key=20 638db13dc4db0a6e5f523047805d18413eea4d4d
dec: pkts/bytes=1060/42958, enc: pkts/bytes=1062/77075
npu_flag=00 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.1 npu_solid=c dec_npuid=0 enc_npuid=0
proxyid=Spoke1 proto=0 sa=1 ref=2 serial=1 adr
src: 0:0.0.0.0-255.255.255.255:0
dst: 0:0.0.0.0-255.255.255.255:0
SA: ref=3 options=12226 type=00 soft=0 mtu=1438 expire=43055/0B replaywin=2048
seqno=2 ensn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1
life: type=01 bytes=0/0 timeout=43189/43200
dec: spi=17a473bd esp=aes key=16 c78e5085857d0c5842e394fc44b38822
ah=sha1 key=20 0bb885a85f77aa491a1209e4d36b7cddd7caf152
enc: spi=75cde309 esp=aes key=16 6717935721e4a25428d6a7a633da75a9
ah=sha1 key=20 eaf09228cf5b9f9db9ac95258786ffbfacead0
dec: pkts/bytes=0/0, enc: pkts/bytes=2/144
npu_flag=00 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.1 npu_solid=b dec_npuid=0 enc_npuid=0
name=Spoke1 ver=2 serial=1 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 tun_id=:::172.16.200.4 dst_mtu=1500 dpd-link=on weight=1
bound_if=19 lgwy-static/1 tun=intf mode=no/1 encapnone/56o options[O23O]=create_dev_frag-rfc role=primary acceptTraffic=1 overlay_id=O
proxyid_num=1 child_num=1 refcnt=5 ilast=O olast=O ad=r/2
stat: rxp=542 tsp=553 rxb=22117 txb=22748
dpd: mode=no-demand on|=idle $=$ 20Ooo ms retry $=$ 3 count $=$ 0 seqno $=$ O 

```txt
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=Spoke1 proto=0 sa=1 ref=4 serial=1 adr  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:0.0.0.0-255.255.255.255:0  
SA: ref=3 options=12226 type=00 soft=0 mtu=1438 expire=42636/0B replaywin=2048  
seqno=22a esn=0 replaywin_lastseq=0000021f qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=42900/43200  
dec: spi=17a473bc esp=aes key=16 eff2dc03b48968bb55b9e3950ebde431  
ah=sha1 key=20 5db42a32aec15bc8a5fe392c256d1ae8ab3b4ef8  
enc: spi=bdc3bd80 esp=aes key=16 d0ec06b61ad572cc8813b599edde8c68  
ah=sha1 key=20 0306850f0184d957e9475da33d7971653a95c233  
dec: pkts/bytes=1084/44234, enc: pkts/bytes=1106/80932  
npu_flag=00 npu_rgly=172.16.200.4 npu_lgly=172.16.200.1 npu_solid=0 dec_npuid=0 enc_npuid=0 
```

The dynamic selector is created (highlighted) for SD-WAN control traffic, SD-WAN health checks, and BGP between spokes traffic. 

3. Verify the BGP neighbors and check the routing table: 

```txt
Spoke1 # get router info bgp summary  
VRF 0 BGP router identifier 172.16.200.1, local AS number 65412  
BGP table version is 8  
1 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
10.10.1.2 4 65412 52 76 7 0 0 00:06:27 1  
10.10.1.250 4 65412 70 69 1 0 0 00:58:44 2  
Total number of neighbors 2 
```

4. Stop sending traffic between the spokes, and wait for a few minutes (idle timeout). 

5. Verify the IPsec tunnel state on the Spoke1 FortiGate: 

```txt
Spoke1 # diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=Spoke1 ver=2 serial=1 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 tun_id=::172.16.200.4 dst_mtu=1500 dpd-link=on weight=1  
bound_if=19 lgwy=static/1 tun=intf mode=auto/1 encaps=none/560 options[0230]=create_devfrag-rfc role=primary acceptTraffic=1 overlay_id=0  
proxyid_num=1 child_num=0 refcnt=4 ilast=0 olast=0 ad=r/2  
stat: rxp=1467 txp=1469 rxb=60190 txb=60214  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=Spoke1 proto=0 sa=1 ref=3 serial=1 adr  
src: 0:0.0.0.0-255.255.255:0  
dst: 0:0.0.0.0-255.255.255:0  
SA: ref=3 options=12226 type=00 soft=0 mtu=1438 expire=42199/0B replaywin=2048 
```

```txt
seqno=5be esn=0 replaywin_lastseq=000005bc qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=42903/43200  
dec: spi=76fdf7d1 esp=aes key=16 b26fdf2dae76665f580d255b67f79df1e  
ah=sha1 key=20 14b0acc3c8c92a0af8ab43ff0437d2141b6d3f65  
enc: spi=bdc3bd85 esp=aes key=16 3eae3ad42aa32d7cdd972dfca286acd1  
ah=sha1 key=20 3655f67ee135f38e3f0790f1c7e3bd19c4a9285c  
dec: pkts/bytes=2934/120380, enc: pkts/bytes=2938/214606  
npu_flag=00 npu_rgwy=172.16.200.4 npu_lgwy=172.16.200.1 npu_solid=0 dec_npuid=0 enc_npuid=0 
```

The shortcut tunnel between the spokes has been torn down. When data traffic is idle, the BGP traffic does not get sent on the data traffic selector, so the tunnel is not kept alive. This behavior is the expected, which consequently allows the shortcut tunnel to be torn down when idle. 

6. Verify the IKE debugs messages to confirm the ADVPN shortcut was torn down: 

```txt
Spoke1 # diagnose debug enable  
Spoke1 # diagnose debug application Ike -1  
...  
ike 0:Spoke1_0: connection idle time-out  
ike 0:Spoke1_0: deleting  
ike 0:Spoke1_0: flushing  
ike 0:Spoke1_0: deleting IPsec SA with SPI 75cde338  
ike 0:Spoke1_0:Spoke1: deleted IPsec SA with SPI 75cde338, SA count: 0  
ike 0:Spoke1_0: sending SNMP tunnel DOWN trap for Spoke1  
ike 0:Spoke1_0: tunnel down event 0.0.0.0  
ike 0:Spoke1_0:Spoke1: delete  
ike 0:Spoke1_0: deleting IPsec SA with SPI 75cde337  
ike 0:Spoke1_0:Spoke1: deleted IPsec SA with SPI 75cde337, SA count: 0  
ike 0:Spoke1_0: sending SNMP tunnel DOWN trap for Spoke1  
ike 0:Spoke1_0: tunnel down event 0.0.0.0  
ike 0:Spoke1_0:Spoke1: delete  
ike 0:Spoke1_0: flushed  
ike 0:Spoke1_0:23:86: send informational  
ike 0:Spoke1_0:23: sent IKE msg (INFORMATIONAL): 172.16.200.1:500->172.16.200.3:500, len=80, vrf=0, id=0304e1284a432105/fa7d3fd75e7f481e:0000004  
ike 0:Spoke1_0: delete connected route 10.10.1.1 -> 10.10.1.2  
ike 0:Spoke1_0: delete dynamic  
ike 0:Spoke1_0: deleted  
ike 0:Spoke1: schedule auto-negotiate  
ike 0: comes 172.16.200.3:500->172.16.200.1:500, ifindex=19, vrf=0...  
ike 0:IKEv2 exchange=INFORMATIONAL_RESPONSE id=0304e1284a432105/fa7d3fd75e7f481e:0000004  
len=80 
```

# SD-WAN in large scale deployments

Phase 2 selectors can be used to inject IKE routes on the ADVPN shortcut tunnel. When configuration method (mode-cfg) is enabled in IPsec phase 1 configuration, enabling mode-cfg-allow-client-selector allows custom phase 2 selectors to be configured. By also enabling the addition of a route to the peer destination selector (add-route) in the phase 1 configuration, IKE routes based on the phase 2 selectors can be injected. This means that routes do not need to be reflected on the hub to propagate them between 

spokes, avoiding possible BGP daemon process load issues and improving network scalability in a largescale ADVPN network. 

Route map rules can apply priorities to BGP routes. On the hub, priorities can be set in a route map's rules, and the route map can be applied on BGP routes. This allows the hub to mark the preferred path learned from the spokes with a priority value (lower priority is preferred), instead of using multiple SD-WAN policy routes on the hub. When a preferred outbound route map (route-map-out-preferable) is also configured in an SD-WAN neighbor on the spoke, deploying SD-WAN rules on the hub to steer traffic from the hub to a spoke is unnecessary. 

SD-WAN members' local cost can be exchanged on the ADVPN shortcut tunnel so that spokes can use the remote cost as tiebreak to select a preferred shortcut. If multiple shortcuts originate from the same member to different members on the same remote spoke, then the remote cost on the shortcuts is used as the tiebreak to decide which shortcut is preferred. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/efb2e8eba3e46afb232f70b34e3b468031f3abc8a59d8099eea7b5aef41d2319.jpg)


In this example, SD-WAN is configured on an ADVPN network with a BGP neighbor per overlay. 

Instead of reflecting BGP routes with the route-reflector on the hub, when the shortcuts are triggered, IKE routes on the shortcuts are directly injected based on the configured phase 2 selectors to allow routes to be exchanged between spokes. 

Routes between the hub and the spokes are exchanged by BGP, and the spokes use the default route to send spoke-to-spoke traffic to the hub and trigger the shortcuts. 

Instead of configuring SD-WAN rules on the hub, different priorities are configured on the BGP routes by matching different BGP communities to steer traffic from the hub to the spokes. 

# To configure Spoke 1:

1. Configure phase 1: 

```txt
config vpn ipsec phase1-interface edit "spoke11-p1" set ike-version 2 set net-device enable set add-route enable set modecfg enable 
```

```txt
set auto-discovery-receiver enable set modecfg-allow-client selector enable set link-cost 11   
...   
next edit "spoke12-p1"   
... set Ike-version 2 set net-device enable set add-route enable set modecfg enable set auto-discovery-receiver enable set modecfg-allow-client selector enable set link-cost 21   
next   
end 
```

2. Configure phase 2: 

```batch
config vpn ipsec phase2-interface edit "spoke11-p2" set src-name "LAN_Net" set dst-name "all" next edit "spoke12-p2" set src-name "LAN_Net" set dst-name "all" next end 
```

3. Configure an address group: 

Spoke 1 uses LAN subnet 10.1-3.100.0/24. 

```txt
config firewallalladdrgrp edit"LAN_Net" set member "10.1.100.0" "10.2.100.0" "10.3.100.0" next   
end 
```

4. Configure route maps: 

l If overlay 1 to the hub is in SLA, attach "65000:1" to the BGP routes advertised to the hub over overlay 1. 

l If overlay 2 to the hub is in SLA, attach "65000:2" to the BGP routes advertised to the hub over overlay 2. 

l If any overlay to the hub is out of SLA, attach "65000:9999" to the BGP routes advertised to the hub over any overlay. 

```batch
config router route-map edit "HUB_CARRIER1" 
```

```txt
config rule edit 1 set set-community "65000:1" next end ... next edit"HUB_CARRIER2" config rule edit 1 set set-community "65000:2" next end ... next edit"HUB_BAD" config rule edit 1 set set-community "65000:9999" next end ... next end 
```

5. Configure BGP and SD-WAN members and neighbors: 

```txt
config router bgp  
set as 65412  
config neighbor  
edit "10.10.15.253"  
set remote-as 65412  
set route-map-out "HUB_BAD"  
set route-map-out-preferable "HUB_CARRIER1"  
...  
next  
edit "10.10.16.253"  
set remote-as 65412  
set route-map-out "HUB_BAD"  
set route-map-out-preferable "HUB_CARRIER2"  
...  
next  
end  
end 
```

```shell
config system sdwan  
config members  
edit 1  
set interface "spoke11-p1" 
```

```txt
set cost 10   
next   
edit 2 set interface "spoke12-p1" set cost 20   
next   
end   
config neighbor edit "10.10.15.253" set member 1 set health-check "1" set sla-id 1 next edit "10.10.16.253" set member 2 set health-check "11" set sla-id 1 next   
end   
end 
```

# To configure Spoke 2:

1. Configure phase 1: 

```txt
config vpn ipsec phase1-interface edit "spoke21-p1" ... set Ike-version 2 set net-device enable set add-route enable set modecfg enable set auto-discovery-receiver enable set modecfg-allow-client selector enable set link-cost 101 ... next edit "spoke22-p1" ... set Ike-version 2 set net-device enable set add-route enable set modecfg enable set auto-discovery-receiver enable set modecfg-allow-client selector enable set link-cost 201 next end 
```

2. Configure phase 2: 

```batch
config vpn ipsec phase2-interface edit "spoke21-p2" ... set src-name "LAN_Net" set dst-name "all" next edit "spoke22-p2" ... set src-name "LAN_Net" set dst-name "all" next end 
```

3. Configure an address group: 

Spoke 2 uses LAN subnet 192.168.5-7.0/24. 

```txt
config firewallalladdrgrp edit"LAN_Net" set member "192.168.5.0" "192.168.6.0" "192.168.7.0" next   
end 
```

4. Configure route maps: 

l If overlay 1 to the hub is in SLA, attach "65000:1" to the BGP routes advertised to the hub over overlay 1. 

l If overlay 2 to the hub is in SLA, attach "65000:2" to the BGP routes advertised to the hub over overlay 2. 

l If any overlay to the hub is out of SLA, attach "65000:9999" to the BGP routes advertised to the hub over any overlay. 

```txt
config router route-map  
edit "HUB_CARRIER1"  
    config rule  
    edit 1  
    set set-community "65000:1"  
    ...  
    next  
    end  
    ...  
    next  
    edit "HUB_CARRIER2"  
    config rule  
    edit 1  
    set set-community "65000:2"  
    ...  
    next  
    end  
    ...  
    next  
    edit "HUB_BAD"  
    config rule 
```

```txt
edit 1 set set-community "65000:9999" next end ... next end 
```

5. Configure BGP and SD-WAN members and neighbors: 

```txt
config router bgp  
set as 65412  
config neighbor  
edit "10.10.15.253"  
set remote-as 65412  
set route-map-out "HUB_BAD"  
set route-map-out-preferable "HUB_CARRIER1"  
...  
next  
edit "10.10.16.253"  
set remote-as 65412  
set route-map-out "HUB_BAD"  
set route-map-out-preferable "HUB_CARRIER2"  
...  
next  
end  
end 
```

```txt
config system sdwan   
config members edit 1 set interface "spoke21-p1" set cost 10 next edit 2 set interface "spoke22-p1" set cost 20 next end config neighbor edit "10.10.15.253" set member 1 set health-check "1" set sla-id 1 next edit "10.10.16.253" set member 2 set health-check "11" set sla-id 1 next 
```

```txt
end end 
```

# To configure the hub:

# 1. Configure the route maps:

l Set the priority to 100 for routes with community 65000:1, indicating that they are in SLA for overlay 1. 

l Set the priority to 200 for routes with community 65000:2, indicating that they are in SLA for overlay 2. 

l Set the priority to 9999 for routes with community 65000:9999, indicating that they are out of SLA for any overlay. 

```tcl
config router route-map  
edit "Set_Pri"  
config rule  
edit 1  
set match-community "comm_65000:1"  
set set-priority 100  
next  
edit 2  
set match-community "comm_65000:2"  
set set-priority 200  
next  
edit 3  
set match-community "comm_65000:9999"  
set set-priority 9999  
next  
end  
next 
```

# 2. Configure BGP:

```tcl
config router bgp  
set as 65412  
config neighbor-group  
edit "advpn"  
    set remote-as 65412  
    set route-map-in "Set_Pri"  
    ...  
next  
edit "advpn2"  
    set remote-as 65412  
    set route-map-in "Set_Pri"  
    ...  
next  
end  
config neighbor-range  
edit 1  
    set prefix 10.10.15.0 255.255.255.0 
```

```txt
set neighbor-group "advpn"  
next  
edit 2  
set prefix 10.10.16.0 255.255.255.0  
set neighbor-group "advpn2"  
next  
end  
end 
```

# To test the configuration:

1. Check the routing tables on the spokes: 

Spoke 1: 

```csv
spoke-1 (root) # get router info routing-table all  
B* 0.0.0.0/0 [200/0] via 10.10.15.253 (recursive is directly connected, spoke11-p1),  
00:01:17, [1/0] // default route to hub  
[200/0] via 10.10.16.253 (recursive is directly connected, spoke12-p1), 00:01:17, [1/0]  
B 9.0.0.0/24 [200/0] via 10.10.15.253 (recursive is directly connected, spoke11-p1),  
00:01:17, [1/0] // route to the server behind hub  
[200/0] via 10.10.16.253 (recursive is directly connected, spoke12-p1), 00:01:17, [1/0]  
C 10.1.100.0/24 is directly connected, port2 // route to PC 1  
C 10.10.15.0/24 is directly connected, spoke11-p1 // overlay 1  
C 10.10.15.1/32 is directly connected, spoke11-p1  
C 10.10.16.0/24 is directly connected, spoke12-p1 // overlay 2  
C 10.10.16.1/32 is directly connected, spoke12-p1 
```

Spoke 2: 

```txt
spoke-2(root)#get router info routing-table all   
B\* 0.0.0.0/0[200/0]via10.10.15.253 (recursive is directly connected, spoke21-p1),   
00:46:14,[1/0] // default route to hub [200/0] via 10.10.16.253 (recursive is directly connected, spoke22-   
p1)，00:46:14，[1/0]   
B 9.0.0.0/24[200/0]via10.10.15.253 (recursive is directly connected, spoke21-p1),   
00:46:18，[1/0] //route to the server behind hub [200/0]via 10.10.16.253 (recursive is directly connected, spoke22-   
p1)，00:46:18，[1/0]   
C 10.10.15.0/24isdirectlyconnected,spoke21-p1 //overlay 1   
C 10.10.15.2/32isdirectlyconnected,spoke21-p1   
C 10.10.16.0/24isdirectlyconnected,spoke22-p1 //overlay 2   
C 10.10.16.2/32isdirectlyconnected,spoke22-p1   
C 192.168.5.0/24isdirectlyconnected,port2 //route to PC 2 
```

2. Send traffic from PC 1 to PC 2 and trigger the shortcut: 

The IKE routes on the shortcut are directly injected based on the phase 2 selectors, and spoke-tospoke traffic then goes directly through the shortcut instead of going through the hub. 

Spoke 1: 

```txt
spoke-1(root) # get router info routing-table static  
S 192.168.5.0/24 [15/0] via spoke11-p1_0 tunnel 172.16.200.4 vrf 0, [1/0]  
S 192.168.6.0/24 [15/0] via spoke11-p1_0 tunnel 172.16.200.4 vrf 0, [1/0]  
S 192.168.7.0/24 [15/0] via spoke11-p1_0 tunnel 172.16.200.4 vrf 0, [1/0] 
```

```txt
spoke-1(root) # diagnose sniffer packet any 'host 192.168.5.44' 4 interfaces=[any] filters=[host 192.168.5.44]  
1.446306 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request  
1.446327 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request  
1.446521 spoke11-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply  
1.446536 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply 
```

Spoke 2: 

```javascript
spoke-2(root)#getrouterinforouting-tablestatic S 10.1.100.0/24[15/0]viaspoke21-p1_0tunnel10.10.15.1vrf0,[1/0] S 10.2.100.0/24[15/0]via spoke21-p1_0tunnel10.10.15.1vrf0,[1/0] S 10.3.100.0/24[15/0]via spoke21-p1_0tunnel10.10.15.1vrf0,[1/0] 
```

3. Confirm that the overlays are in SLA on the spokes: 

Spoke 1: 

```txt
spoke-1(root) # diagnose sys sdwan neighbor  
Neighbor(10.10.15.253): member(1)role(standalone)  
Health-check(1:1) sla-pass selected alive  
Neighbor(10.10.16.253): member(2)role(standalone)  
Health-check(11:1) sla-pass selected alive 
```

Spoke 2: 

```txt
spoke-2(root) # diagnose sys sdwan neighbor  
Neighbor(10.10.15.253): member(1)role(standalone)  
Health-check(1:1) sla-pass selected alive  
Neighbor(10.10.16.253): member(2)role(standalone)  
Health-check(11:1) sla-pass selected alive 
```

4. On the hub, check that the routes received from the spokes have the expected priorities: 

```txt
hub(root) # diagnose ip route list | grep proto=11  
tab=254vf=0 scope=0 type=1 proto=11 prio=100 0.0.0.0/0.0.0.0/0->10.1.100.0/24 pref=0.0.0.0  
gwy=10.10.15.1 dev=101(hub-phase1)  
tab=254vf=0 scope=0 type=1 proto=11 prio=200 0.0.0.0/0.0.0.0/0->10.1.100.0/24 pref=0.0.0.0  
gwy=10.10.16.1 dev=102(hub2-phase1)  
tab=254vf=0 scope=0 type=1 proto=11 prio=100 0.0.0.0/0.0.0.0/0->192.168.5.0/24 pref=0.0.0.0  
gwy=10.10.15.2 dev=101(hub-phase1)  
tab=254vf=0 scope=0 type=1 proto=11 prio=200 0.0.0.0/0.0.0.0/0->192.168.5.0/24 pref=0.0.0.0  
gwy=10.10.16.2 dev=102(hub2-phase1) 
```

The priority set by the hub's route map is based on the community string received from the spoke. The route with a lower priority value is selected, so traffic to Spoke 1 goes out on the hub-phase1 tunnel: 

```txt
hub(root) # diagnose sniffer packet any 'host 9.0.0.2' 4  
interfaces=[any]  
filters=[host 9.0.0.2]  
2.735456 R190 in 9.0.0.2 -> 10.1.100.22: icmp: echo request  
2.735508 hub-phase1 out 9.0.0.2 -> 10.1.100.22: icmp: echo request  
2.735813 hub-phase1 in 10.1.100.22 -> 9.0.0.2: icmp: echo reply  
2.735854 R190 out 10.1.100.22 -> 9.0.0.2: icmp: echo reply 
```

5. If overlay 1 goes out of SLA, the priorities of the routes on the hub are updated and traffic from the hub to Spoke 1 goes through overlay 2: 

Spoke 1: 

```txt
spoke-1 (root) # diagnose sys sdwan neighbor  
Neighbor(10.10.15.253): member(1)role(standalone) Health-check(1:1) sla-fail alive  
Neighbor(10.10.16.253): member(2)role(standalone) Health-check(11:1) sla-pass selected alive 
```

Spoke 2: 

```txt
spoke-2(root) # diagnose sys sdwan neighbor  
Neighbor(10.10.15.253): member(1)role(standalone) Health-check(1:1) sla-fail alive  
Neighbor(10.10.16.253): member(2)role(standalone) Health-check(11:1) sla-pass selected alive 
```

Hub: 

```txt
hub(root) # diagnose ip route list | grep proto=11  
tab=254vf=0 scope=0 type=1 proto=11 prio=200 0.0.0.0/0.0.0.0/0->10.1.100.0/24 pref=0.0.0.0  
gwy=10.10.16.1 dev=102(hub2-phase1)  
tab=254vf=0 scope=0 type=1 proto=11 prio=9999 0.0.0.0/0.0.0.0/0->10.1.100.0/24 pref=0.0.0.0  
gwy=10.10.15.1 dev=101(hub-phase1)  
tab=254vf=0 scope=0 type=1 proto=11 prio=200 0.0.0.0/0.0.0.0/0->192.168.5.0/24 pref=0.0.0.0  
gwy=10.10.16.2 dev=102(hub2-phase1)  
tab=254vf=0 scope=0 type=1 proto=11 prio=9999 0.0.0.0/0.0.0.0/0->192.168.5.0/24 pref=0.0.0.0  
gwy=10.10.15.2 dev=101(hub-phase1) 
```

```txt
hub(root) # diagnose sniffer packet any 'host 9.0.0.2' 4 interfaces=[any] filters=[host 9.0.0.2]  
3.550181 R190 in 9.0.0.2 -> 10.1.100.22: icmp: echo request  
3.550234 hub2-phase1 out 9.0.0.2 -> 10.1.100.22: icmp: echo request  
3.550713 hub2-phase1 in 10.1.100.22 -> 9.0.0.2: icmp: echo reply  
3.550735 R190 out 10.1.100.22 -> 9.0.0.2: icmp: echo reply 
```

6. Verify the service diagnostics on Spoke 1: 

```txt
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
Tie break:cfg 
```

```csv
Gen(4), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla compare-order  
Members(2):  
1: Seq_num(1 spoke11-p1), alive, sla(0x1), gid(0),_cfg_order(0), local cost(10), selected  
2: Seq_num(2 spoke12-p1), alive, sla(0x1), gid(0),_cfg_order(1), local cost(20), selected  
Src address(1):  
10.1.100.0-10.1.100.255  
Dst address(1):  
0.0.0.0-255.255.255.255 
```


7. Verify the service diagnostics on Spoke 2:


# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0\times 200$ use-shortcut-sla Tie break:cfg Gen(2),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0:1->65535),Mode(sla),sla-compare-order Members(2): 1:Seq_num(1 spoke21-p1), alive,sla $(0\times 1)$ ,gid(0),cfg_order(0),local cost(10), selected 2:Seq_num(2 spoke22-p1), alive,sla $(0\times 1)$ ,gid(0),cfg_order(1),local cost(20),selected Src address(1): 192.168.5.0-192.168.5.255 Dst address(1): 0.0.0.0-255.255.255.255 


8. Trigger shortcuts between Spoke 1 and Spoke 2:


l Shortcuts spoke11-p1_1 and spoke11-p1_0 originate from spoke11-p1. 

l spoke11-p1_1 corresponds to spoke21-p1_0 on Spoke 2. 

l spoke11-p1_0 corresponds to spoke22-p1_0 on Spoke 2. 


Spoke 1:


# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x200$ use-shortcut-sla Tie break:cfg Gen(11),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0:1->65535),Mode(sla),sla compare-order Member sub interface(4): 3: seq_num(1),interface(spoke11-p1): 1: spoke11-p1_0(80) 2: spoke11-p1_1(81) Members(4): 1:Seq_num(1 spoke11-p1_1), alive, sla(0x1),gid(0),remote cost(101)，cfg_order(0)，local cost(10)，selected 2:Seq_num(1 spoke11-p1_0),alive,sla(0x1),gid(0),remote cost(201)，cfg_order(0)，local cost(10)，selected 3:Seq_num(1 spoke11-p1),alive,sla(0x1),gid(0)，cfg_order(0)，local cost(10)，selected 4:Seq_num(2 spoke12-p1),alive,sla(0x1),gid(0)，cfg_order(1)，local cost(20)，selected Src address(1): 10.1.100.0-10.1.100.255 

```txt
Dst address(1): 0.0.0.0-255.255.255.255 
```


Spoke 2:


# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x200$ use-shortcut-sla Tie break:cfg Gen(15),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0:1->65535),Mode(sla),sla compare-order Member sub interface(4): 2: seq_num(1),interface(spoke21-p1): 1: spoke21-p1_0(75) 4: seq_num(2),interface(spoke22-p1): 1: spoke22-p1_0(74) Members(4): 1:Seq_num(1 spoke21-p1_0), alive, sla(0x1),gid(0),remote cost(11),cfg_order(0),local cost(10), selected 2:Seq_num(1 spoke21-p1),alive,sla(0x1),gid(0),cfg_order(0),local cost(10),selected 3:Seq_num(2 spoke22-p1_0),alive,sla(0x1),gid(0),remote cost(11),cfg_order(1),local cost(20), selected 4:Seq_num(2 spoke22-p1),alive,sla(0x1),gid(0),cfg_order(1),local cost(20), selected Src address(1): 192.168.5.0-192.168.5.255 Dst address(1): 0.0.0.0-255.255.255.255 

The spoke11-p1_1 shortcut on Spoke 1 is preferred over spoke11-p1_0 due to the lower remote link cost of 101 when they have the same local SD-WAN member cost of 10. 


9. Verify the policy route list on Spoke 1:


# diagnose firewall proute list   
list route policy info(vf=root):   
id=2131755009(0x7f100001) vwl_service $\equiv$ 1(1) vw1_mbr_seq $\equiv$ 1 1 1 2 dscp_tag $=$ 0xfc 0xfc flags $=$ 0x0   
tos $= 0\times 00$ tos_mask $= 0\times 00$ protocol $= 0$ sport $= 0 - 65535$ iif $= 0$ (any) dport $= 1 - 65535$ path(4) oif $= 81$ (spoke11-p1_1) oif $= 80$ (spoke11-p1_0) oif $= 54$ (spoke11-p1) oif $= 55$ (spoke12-p1)   
source(1): 10.1.100.0-10.1.100.255   
destination(1): 0.0.0.0-255.255.255.255   
hit_count=176 last_used $= 2022 - 07 - 12$ 11:56:08 

# ADVPN 2.0

The SD-WAN with ADVPN solution has evolved to version 2.0 with major changes to ADVPN design and operation, including the introduction of edge discovery and path management for ADVPN spokes. 

ADVPN 2.0 incorporates intelligence into the spokes to ensure shortcut tunnels (also known as shortcuts) are established using underlays available on both spokes and chosen based on matching certain link health criteria. In unique circumstances where spokes use different transports than the hub, ADVPN 2.0 can use overlay placeholders to trigger shortcuts between spokes over transports to which hubs are not connected. 

ADVPN 2.0 provides a more flexible SD-WAN solution than the original ADVPN to achieve resiliency against underlay outages or degraded underlay performance because it no longer depends on specific BGP routing designs or mechanisms, including route reflection, BGP next hop recursive resolution, BGP per overlay, and BGP on loopback. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/0620ca15d9d20d50f50187a056e6b7ba70b9c1e14795a8a7d4ab56918692e8e1.jpg)


Currently, ADVPN 2.0 only supports IPv4. 

The following topics describe further details about ADVPN 2.0: 

l SD-WAN with ADVPN 2.0 versus previous ADVPN on page 1269 

l SD-WAN CLI configuration on page 1270 

l Example SD-WAN configurations using ADVPN 2.0 on page 1271 

# SD-WAN with ADVPN 2.0 versus previous ADVPN

With the previous version of ADVPN and SD-WAN, shortcut path selection relied entirely on the overlays between the spokes. The hub and overlays were used to exchange IKE shortcut messages, and policy routes were configured on the hub to ensure shortcuts were established on the same overlay. In addition, user traffic was needed to trigger the process of establishing shortcuts. 

With the latest version of ADVPN and SD-WAN, shortcut path selection is achieved through edge discovery and path management functionality on the ADVPN spokes. 

# 1. Edge discovery:

l Expand IKE Shortcut-Reply message to allow the local spoke (spoke where user traffic is initiated) to obtain the remote spoke (destination spoke for user traffic) WAN link information, which includes IP address, transport group, link quality, link cost, and member configuration order. 

l After shortcut establishment, WAN link information can be exchanged on the shortcut regularly every 5 seconds through UDP traffic. The path management function on the local spoke is regularly updated to pick up changes to remote or local overlays and select the best shortcut path accordingly. 

# 2. Path management:

The local spoke handles the remote spoke WAN link information, calculates the best shortcut path per SD-WAN service or rule, and then advises IKE to establish a shortcut using the selected path. 

l The local spoke directly sends a shortcut-query to a remote spoke to trigger a shortcut after path management chooses a path. 

l Path management can trigger multiple shortcuts for load balancing SD-WAN rules. All created shortcuts use unique underlay paths. Traffic can be load balanced over these multiple shortcuts to use as much of the available WAN bandwidth as possible without wasting idle links if they are healthy. The algorithm to calculate multiple shortcuts for the load balancing service will consider transport group and in-SLA status for local overlays. 

l Spokes can automatically deactivate all shortcuts connecting to the same spoke when user traffic is not observed for a specified time interval. This is achieved by enabling a shared idle timeout setting in the IPsec VPN Phase 1 interface settings for associated overlays. 

l When overlay placeholders are enabled, spokes can use overlay placeholders to trigger shortcuts between spokes over transports to which hubs are not connected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/3df106696807b836071987d69e5f939d153c04b667fe4103adf40751b69c0869.jpg)


Currently, ADVPN 2.0 only supports IPv4. 

# SD-WAN CLI configuration

The config system sdwan command is used to configure ADVPN 2.0 on the spokes: 

```txt
config system sdwan  
config zone  
edit <zone-name>  
set advpn-select {enable | disable}  
set advpn-health-check <health-check name>  
next  
end  
config members  
edit <integer>  
set transport-group <integer>  
next  
end  
config service  
edit <integer>  
set shortcut-priority {enable | disable | auto}  
next  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>advpn-select {enable | disable}</td><td>Enable or disable SDWAN/ADVPN-2.0 (default=disabled).</td></tr><tr><td>advpn-health-check &lt;health-check name&gt;</td><td>Specify the health check for the spoke whose info will be sent to the peer spoke.</td></tr><tr><td>transport-group &lt;integer&gt;</td><td>Specify different group ID between (1 -255) to differentiate link-type, such as Internet, MPLS, LTE, Satellite.</td></tr><tr><td>shortcut-priority {enable | disable | auto}</td><td>Enable or disable making ADVPN shortcut a high priority over overlay parent interfaces, if SLA mode or link cost factor mode conditions are met: 
• enable: enable a high priority of ADVPN shortcut for this service. 
• disable: disable a high priority of ADVPN shortcut for this service. 
• auto: automatically enable a high priority of ADVPN shortcut for this service if ADVPN2.0 is enabled.</td></tr><tr><td>diagnose sys sdwan advpn-session</td><td>Diagnostic command run on local spoke to view remote spoke WAN link information and path manager shortcut path selection. The displayed name is the hostname or HA group name, if in HA.</td></tr></table>

As with the previous version of ADVPN, on the hub, you must enable ADVPN and configure firewall policies between spokes. 

The config vpn ipsec phase1-interface command is used to configure the shared idle timeout for overlays used by ADVPN. 

```typescript
config vpn ipsec phase1-interface edit <phase1-interface name> set idle-timeout {enable | disable} set shared-idle-timeout {enable | disable} set idle-timeoutinterval <integer> next end 
```

# Command

# Description

```txt
idle-timeout {enable | disable} Enable/disable IPsec tunnel idle timeout (default = disable). Must be set to enable when shared-idle-timeout is enabled.   
shared-idle-timeout {enable | disable} Enable/disable shared-idle-timeout on involved overlays (default = disable).   
idle-timeoutinterval IPsec tunnel idle timeout, in minutes (5 - 43200, default = 5). <integer> 
```

The config vpn ipsec phase1-interface command is used to configure overlay placeholders, and shortcut tunnels require each spoke to be configured with these settings: 

```txt
config vpn ipsec phase1-interface edit <placeholder_phase1_INTERFACE_name> set type dynamic .. set net-device enable .. set auto-discovery-dialup-placeholder {enable | disable} next end 
```

# Command

# Description

auto-discovery-dialup- Enable/disable overlay placeholder tunnels (default $=$ disable). placeholder{enable | disable} 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/9a333ad8c953ef8886ded7f409a46143f11dc2358bc66614783877508092f1a6.jpg)


Currently, ADVPN 2.0 only supports IPv4. 

# Example SD-WAN configurations using ADVPN 2.0

The configuration example illustrates the edge discovery and path management processes for a typical hub and spoke topology. This example focuses on SD-WAN configuration for steering traffic and establishing 

shortcuts in the direction from Spoke 1 to Spoke 2. 

l Network Topology on page 1272 

l SD-WAN configuration and health check status on page 1273 

l Scenario 1: Traffic matching SD-WAN rule 1 on page 1276 

l Scenario 2: Traffic matching SD-WAN rule 2 on page 1277 

l Scenario 3: Traffic matching SD-WAN rule 3 on page 1279 

l Scenario 4: Spoke 2 H1_T22 overlay link out-of-SLA on page 1281 

l Scenario 5: Traffic matching SD-WAN rule configured for load balancing on page 1284 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/844c67c4de8ab88e28af7e971f28efb1471be3888df9716f7e82a07a54eaea6c.jpg)


Currently, ADVPN 2.0 only supports IPv4. 

# Network Topology

In this example, BGP per overlay was used for dynamic routing to distribute the LAN routes behind each spoke to the other spoke. However, this was a design choice. You can also use BGP on loopback for this example. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/c8b0a117c6be33fbd697fb821415bc11d499fb7a7ec0d91f40c6fdb19f569233.jpg)


Spokes 1 and 2 have the following VPN overlays between themselves and the hub: 

<table><tr><td>VPN Overlays</td><td>IP address on Spoke 1</td><td>IP address on Spoke 2</td></tr><tr><td>H1_T11</td><td>172.31.80.1/32</td><td>172.31.80.2/32</td></tr><tr><td>H1_T22</td><td>172.31.81.1/32</td><td>172.31.81.2/32</td></tr><tr><td>H1_T33</td><td>172.31.82.1/32</td><td>172.31.82.2/32</td></tr></table>

SD-WAN Rules/Services defined on Spoke 1: 

<table><tr><td></td><td>SD-WAN Rule/Service
1</td><td>SD-WAN Rule/Service
2</td><td>SD-WAN Rule/Service
3</td></tr><tr><td></td><td>H1_T11</td><td>H1_T22</td><td>H1_T33</td></tr><tr><td></td><td>H1_T22</td><td>H1_T11</td><td>H1_T11</td></tr><tr><td></td><td>H1_T33</td><td>H1_T33</td><td>H1_T22</td></tr><tr><td>Strategy for choosing outgoing interfaces</td><td>Lowest cost (SLA)</td><td>Lowest cost (SLA)</td><td>Best quality, link cost factor: packet loss</td></tr></table>

Throughout this example, transport group 1 is used for VPN overlays over Internet links while transport group 2 is used for the VPN overlay over an MPLS link. 

In this example, user traffic is initiated behind Spoke 1 and destined to Spoke 2. Because of this, Spoke 1 is considered the local spoke, and Spoke 2 is considered the remote spoke. 

# SD-WAN configuration and health check status

This section includes: 

l SD-WAN configuration and health check status on Spoke 1: on page 1273 

l SD-WAN configuration and health check status on Spoke 2: on page 1275 

# SD-WAN configuration and health check status on Spoke 1:

```tcl
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
edit "overlay"  
set advpn-select enable  
set advpn-health-check "HUB"  
next  
end  
config members  
edit 1  
set interface "H1_T11"  
set zone "overlay"  
set transport-group 1  
next  
edit 2  
set interface "H1_T22"  
set zone "overlay"  
set transport-group 1  
next  
edit 3  
set interface "H1_T33"  
set zone "overlay" 
```

```ruby
set transport-group 2   
next   
end   
config health-check edit"HUB" set server "172.31.100.100" set members 1 2 3 config sla edit 1 set link-cost-factor latency set latency-threshold 100 next end next   
end   
config service edit 1 set name "1" set mode sla set shortcut-priority enable set dst "spoke-2_LAN-1" "Tunnel_IPs" set src "spoke-1_LAN-1" "Tunnel_IPs" config sla edit"HUB" set id 1 next end set priority-members 1 2 3 next edit 2 set name "2" set mode sla set shortcut-priority enable set dst "spoke-2_LAN-2" "Tunnel_IPs" set src "spoke-1_LAN-1" "Tunnel_IPs" config sla edit"HUB" set id 1 next end set priority-members 2 1 3 next edit 3 set name "3" set mode priority set dst "spoke-2_LAN-3" "Tunnel_IPs" set src "spoke-1_LAN-1" "Tunnel_IPs" set health-check"HUB" set link-cost-factor packet-loss set priority-members 3 1 2 next   
end 
```

```python
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.231), jitter(0.029), mos(4.404), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.193), jitter(0.010), mos(4.404), bandwidth-up(999994), bandwidth-dw(999997), bandwidth-bi(1999991) sla_map=0x1
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.144), jitter(0.007), mos(4.404), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1 
```


SD-WAN configuration and health check status on Spoke 2:


```shell
config system sdwan   
set status enable   
config zone edit "virtual-wan-link" next edit "overlay" set advpn-select enable set advpn-health-check"HUB" next   
end   
config members edit 1 set interface"H1_T11" set zone "overlay" set cost 100 set transport-group 1 next edit 2 set interface"H1_T22" set zone "overlay" set transport-group 1 next edit 3 set interface"H1_T33" set zone "overlay" set transport-group 2 next   
end   
config health-check edit"HUB" set server "172.31.100.100" set members 3 1 2 config ssl edit 1 set link-cost-factor latency set latency-threshold 100 next end 
```

```txt
next end end 
```

```python
# diagnose sys sdcwan health-check
Health Check(HUB):
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.124), jitter(0.009), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.216), jitter(0.043), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.184), jitter(0.012), mos(4.404), bandwidth-up(999994), bandwidth-dw(99998), bandwidth-bi(1999992) sla_map=0x1 
```

# Scenario 1: Traffic matching SD-WAN rule 1

In this scenario, PC1 connected to Spoke 1 initiates an ICMP ping destined for PC1 connected to Spoke 2. Therefore, this user traffic matches SD-WAN rule 1 and triggers shortcut path selection and establishment. 

The Path Manager of Spoke 1 calculates the best shortcut path by comparing transport group, link quality (for SLA mode), link cost, and member configuration order between Spoke 1 and Spoke 2. 

For an SLA mode service, the following algorithm is used to consider endpoints of the best shortcut path: 

1. Overlays with the same transport group 

2. In-SLA overlays 

3. Lowest link-cost overlays 

4. Member configuration order as a final tiebreaker 

Based on this algorithm, the Path Manager on Spoke 1 selects Spoke 1 H1_T11 because it is first in the priority-members order for SD-WAN rule 1, it has the lowest link cost, and it is within SLA. Likewise, the Path Manager on Spoke 1 selects Spoke 2 H1_T22 since it has the lowest link cost compared to Spoke 2 H1_ T11 (which has a cost of 100), it is within SLA, and has the same transport group as Spoke 1 H1_T11. Therefore, the Path Manager of Spoke 1 calculates the best shortcut path as Spoke 1 H1_T11 to Spoke 2 H1_ T22. 

The Path Manager will advise IKE to establish the best shortcut and add it to SD-WAN rule 1 as follows: 

```txt
Branch1_FGT# diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut  
Tie break:cfg  
Shortcut priority:1  
Gen(11), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order  
Member sub interface(4):  
2: seq_num(1), interface(H1_T11):  
1: H1_T11_0(71)  
Members(4):  
1: Seq_num(1 H1_T11_0 overlay), alive, sla(0x1), gid(0),_cfg_order(0), local cost(0),  
selected 2: Seq_num(1 H1_T11 overlay), alive, sla(0x1), gid(0),_cfg_order(0), local cost(0),  
selected  
3: Seq_num(2 H1_T22 overlay), alive, sla(0x1), gid(0),_cfg_order(1), local cost(0), selected  
4: Seq_num(3 H1_T33 overlay), alive, sla(0x1), gid(0),_cfg_order(2), local cost(0), selected  
Src address(2):  
172.31.0.0-172.31.255.255 
```

```txt
10.0.3.0-10.0.3.255  
Dst address(2): 172.31.0.0-172.31.255.255  
10.0.4.0-10.0.4.255 ... 
```

Since shortcut-priority is enabled, we observe that the shortcut is formed over the selected overlay path and prioritized over the parent overlay. 

From the diagnostic command on Spoke 1, we observe the selected shortcut path in bold. (Note that the remote IP matches Spoke 2 H1_T22 in the corresponding table above.) 

```txt
Branch1_FGT# diagnose sys sdwan advpn-session  
Session head(Branch2_FGT-0-overlay:1)  
(1) Service ID(1), last access(7809088), remote health check info(3) Selected path: local(H1_T11, port1) gw: 172.31.3.1 remote IP: 172.31.3.105(172.31.81.2)  
Remote information:  
1: latency: 0.176267 jitter: 0.005733 pktloss: 0.000000 mos: 4.404302 sla: 0x1 cost: 0 transport_group: 1 bandwidth up: 999994 down: 999997 bidirection: 1999991  
ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(::)  
2: latency: 0.119133 jitter: 0.004800 pktloss: 0.000000 mos: 4.404331 sla: 0x1 cost: 0 transport_group: 2 bandwidth up: 999999 down: 999997 bidirection: 1999996  
ipv4: 172.31.4.101(172.31.82.2) ipv6 1410:4b02::f088:93ee:7f00:0(c010:4b02::788a:93ee:7f00:0)  
3: latency: 0.182400 jitter: 0.008800 pktloss: 0.000000 mos: 4.404295 sla: 0x1 cost: 100  
transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996  
ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(d88a:93ee:7f00:0:d88a:93ee:7f00:0) 
```

From the diagnostic command on Spoke 2, we observe the selected shortcut in bold: 

Branch2_FGT# diagnose sys sdwan health-check Health Check(HUB): Seq(3 H1_T33): state(alive), packet-loss $(0.000\%)$ latency(0.122), jitter(0.004), mos(4.404), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map $= 0x1$ Seq(1 H1_T11): state(alive), packet-loss $(0.000\%)$ latency(0.186), jitter(0.011), mos(4.404), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map $= 0x1$ Seq(2 H1_T22): state(alive), packet-loss $(0.000\%)$ latency(0.180), jitter(0.005), mos(4.404), bandwidth-up(999994), bandwidth-dw(999997), bandwidth-bi(1999991) sla_map $= 0x1$ Seq(2 H1_T22_0): state(alive), packet-loss $(0.000\%)$ latency(0.265), jitter(0.011), mos(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map $= 0x1$ 

# Scenario 2: Traffic matching SD-WAN rule 2

In this scenario, PC1 connected to Spoke 1 initiates an ICMP ping destined for PC2 connected to Spoke 2. Therefore, this user traffic matches SD-WAN rule 2, and traffic will go through shortcut H1_T11_0 of Spoke 1 previously established in Scenario 1 above. 

The local spoke sends a shortcut-query to the remote spoke to trigger a shortcut after ADVPN 2.0 path management makes a path decision with updated remote spoke WAN link information, which is received periodically (5 seconds) on the established shortcuts. 

For an SLA mode service, the following algorithm is followed for considering endpoints of the best shortcut path: 

1. Overlays with the same transport group 

2. In-SLA overlays 

# 3. Lowest link-cost overlays

# 4. Member configuration order as a final tiebreaker

Based on this algorithm, the Path Manager on Spoke 1 selects Spoke 1 H1_T22 because it is the first in the priority-members order for SD-WAN rule 2, it has the lowest link cost, and it is within SLA. Likewise, the Path Manager on Spoke 1 selects Spoke 2 H1_T22 since it has the lowest link cost compared to Spoke 2 H1_ T11 (which has a cost of 100), it is within SLA, and has the same transport group as Spoke 1 H1_T11. Therefore, the Path Manager of Spoke 1 calculates the best shortcut path as Spoke 1 H1_T22 to Spoke 2 H1_ T22. 

The Path Manager will advise IKE to establish the best shortcut and add it to SD-WAN rule 2 as follows: 

Branch1_FGT# diagnose sys sdwan service4   
...   
Service(2): Address Mode(IPV4) flags $= 0\times 4200$ use-shortcut-sla use-shortcut Tie break:cfg Shortcut priority:1 Gen(12), TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ , Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla compare-order Member sub interface(5): 3: seq_num(2), interface(H1_T22): 1: H1_T22_0(72) 4: seq_num(1), interface(H1_T11): 1: H1_T11_0(71) Members(5): 1: Seq_num(2 H1_T22_0 overlay), alive, sla(0x1), gid(0),cfg_order(0),local cost(0), selected 2:Seq_num(1 H1_T11_0 overlay), alive,sla(0x1),gid(0),cfg_order(1),local cost(0), selected, last_used=2023-12-05 14:34:07 3:Seq_num(2 H1_T22 overlay), alive,sla(0x1),gid(0),cfg_order(0),local cost(0), selected 4:Seq_num(1 H1_T11 overlay), alive,sla(0x1),gid(0),cfg_order(1),local cost(0), selected 5:Seq_num(3 H1_T33 overlay), alive,sla(0x1),gid(0),cfg_order(2),local cost(0), selected Src address(2): 172.31.0.0-172.31.255.255 10.0.3.0-10.0.3.255 Dst address(2): 172.31.0.0-172.31.255.255 10.0.40.0-10.0.40.255 

The newly selected shortcut is prioritized over the previously selected shortcut as seen in the bolded output above. 

From the diagnostic command on Spoke 1, we observe the selected shortcut path in bold. (Note that the remote IP matches Spoke 2 H1_T22 in the corresponding table above.) 

```txt
Branch1_FGT# diagnose sys sdwan advpn-session  
Session head(Branch2_FGT-0-overlay:2)  
(1) Service ID(1), last access(8024725), remote health check info(3)  
Selected path: local(H1_T11, port1) gw: 172.31.3.1 remote IP: 172.31.3.105(172.31.81.2)  
Remote information:  
1: latency: 0.118267 jitter: 0.004633 pktloss: 0.000000 mos: 4.404331 sla: 0x1 cost: 0 transport_group: 2 bandwidth up: 999999 down: 999997 bidirection: 1999996  
ipv4: 172.31.4.101(172.31.82.2) ipv6 180:adfb::d88a:93ee:7f00:0(d88a:93ee:7f00:0)d88a:93ee:7f00:0)  
2: latency: 0.176067 jitter: 0.006567 pktloss: 0.000000 mos: 4.404301 sla: 0x1 cost: 0 transport_group: 1 bandwidth up: 999994 down: 999997 bidirection: 1999991 
```

```txt
ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(::)   
3: latency: 0.170333 jitter: 0.008133 pktloss: 0.000000 mos: 4.404302 sla: 0x1 cost: 100   
transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996   
ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(c010:4b02::788a:93ee:7f00:0)   
(1) Service ID(2), last access(8024725), remote health check info(3)   
Selected path: local(H1_T22, port2) gw: 172.31.3.5 remote IP: 172.31.3.105(172.31.81.2)   
Remote information:   
1: latency: 0.118267 jitter: 0.004633 pktloss: 0.000000 mos: 4.404331 sla: 0x1 cost: 0 transport_ group: 2 bandwidth up: 999999 down: 999997 bidirection: 1999996   
ipv4: 172.31.4.101(172.31.82.2) ipv6 180:adfb::d88a:93ee:7f00:0(d88a:93ee:7f00:0)   
2: latency: 0.176067 jitter: 0.006567 pktloss: 0.000000 mos: 4.404301 sla: 0x1 cost: 0 transport_ group: 1 bandwidth up: 999994 down: 999997 bidirection: 1999991   
ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(::)   
3: latency: 0.170333 jitter: 0.008133 pktloss: 0.000000 mos: 4.404302 ssl: 0x1 cost: 100   
transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996   
ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(c0lO:4bO2::788a:93ee:7fOo:O)   
... 
```

From the diagnostic command on Spoke 2, we observe the selected shortcut in bold: 

Branch2_FGT# diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(3 H1_T33): state(alive), packet-loss $(0.000\%)$ latency(0.118), jitter(0.005), mos(4.404),   
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map $= 0x1$ Seq(1 H1_T11): state(alive), packet-loss $(0.000\%)$ latency(0.171), jitter(0.005), mos(4.404),   
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map $= 0x1$ Seq(2 H1_T22): state(alive), packet-loss $(0.000\%)$ latency(0.175), jitter(0.006), mos(4.404),   
bandwidth-up(999994), bandwidth-dw(999998), bandwidth-bi(1999992) sla_map $= 0x1$ Seq(2 H1_T22_0): state(alive), packet-loss $(0.000\%)$ latency(0.240), jitter(0.009), mos(4.404),   
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map $= 0x1$ Seq(2 H1_T22_1): state(alive), packet-loss $(0.000\%)$ latency(0.259), jitter(0.019), mos(4.404),   
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map $= 0x1$ 

# Scenario 3: Traffic matching SD-WAN rule 3

In this scenario, PC1 connected to Spoke 1 initiates an ICMP ping destined for PC3 connected to Spoke 2. Therefore, this user traffic matches SD-WAN rule 3, and traffic will go through shortcut H1_T11_0 of Spoke 1 previously established in Scenario 1 above. 

The local spoke sends a shortcut-query to the remote spoke to trigger a shortcut after ADVPN 2.0 path management makes a path decision with updated remote spoke WAN link information, which is received periodically (5 seconds) on the established shortcuts. 

For a best quality mode service, the following algorithm is followed for considering endpoints of the best shortcut path: 

1. Overlays with the same transport group 

2. Best quality overlays (link cost factor of packet loss, in this scenario) 

3. Member configuration order as a final tiebreaker 

Based on this algorithm, the Path Manager on Spoke 1 selects Spoke 1 H1_T33 because it is the first in the priority-members order for SD-WAN rule 3, and it has the best quality link. Likewise, the Path Manager on 

Spoke 1 selects Spoke 2 H1_T33 since it has the same transport group as Spoke 1 H1_T33. Therefore, the Path Manager of Spoke 1 calculates the best shortcut path as Spoke 1 H1_T33 to Spoke 2 H1_T33. 

The Path Manager will advise IKE to establish the best shortcut and add it to SD-WAN rule 3 as follows: 

Branch1_FGT# diagnose sys sdwan service4   
...   
Service(3): Address Mode(IPV4) flags $= 0x4200$ use-shortcut-sla use-shortcut Tie break:cfg Shortcut priority:3 Gen(13),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(priority),link-costfactorpacket-loss), link-cost-threshold(10), health-check(HUB) Member sub interface(6): 4: seq_num(3),interface(H1_T33): 1:H1_T33_0(73) 5: seq_num(1),interface(H1_T11): 1:H1_T11_0(71) 6: seq_num(2),interface(H1_T22): 1:H1_T22_0(72) Members(6): 1:Seq_num(3 H1_T33_0 overlay), alive, packet loss: $0.000\%$ , selected 2:Seq_num(1 H1_T11_0 overlay), alive, packet loss: $0.000\%$ , selected, last_used=2023-12-05 14:38:02 3:Seq_num(2 H1_T22_0 overlay), alive, packet loss: $0.000\%$ , selected 4:Seq_num(3 H1_T33 overlay), alive, packet loss: $0.000\%$ , selected 5:Seq_num(1 H1_T11 overlay), alive, packet loss: $0.000\%$ , selected 6:Seq_num(2 H1_T22 overlay), alive, packet loss: $0.000\%$ , selected Src address(2): 172.31.0.0-172.31.255.255 10.0.3.0-10.0.3.255 Dst address(2): 172.31.0.0-172.31.255.255 10.0.41.0-10.0.41.255 

From the diagnostic command on Spoke 1, we observe the selected shortcut path in bold. (Note that the remote IP matches Spoke 2 H1_T33 in the corresponding table above.) 

```txt
Branch1_FGT# diagnose sys sdwan advpn-session  
Session head(Branch2_FGT-0-overlay:3)  
(1) Service ID(3), last access(8047297), remote health check info(3)  
Selected path: local(H1_T33, port3) gw: 172.31.4.1 remote IP: 172.31.4.101(172.31.82.2)  
Remote information:  
1: latency: 0.116600 jitter: 0.004600 pktloss: 0.000000 mos: 4.404332 sla: 0x1 cost: 0 transport_group: 2 bandwidth up: 999999 down: 999998 bidirection: 1999997  
ipv4: 172.31.4.101(172.31.82.2) ipv6 180:adfb::d88a:93ee:7f00:0(d88a:93ee:7f00:0)  
2: latency: 0.174767 jitter: 0.005533 pktloss: 0.000000 mos: 4.404303 sla: 0x1 cost: 0 transport_group: 1 bandwidth up: 999994 down: 999998 bidirection: 1999992  
ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(c010:4b02::788a:93ee:7f00:0)  
3: latency: 0.172900 jitter: 0.005167 pktloss: 0.000000 mos: 4.404304 sla: 0x1 cost: 100  
transport_group: 1 bandwidth up: 999999 down: 999998 bidirection: 1999997  
ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(::) 
```

From the diagnostic command on Spoke 2, we observe the selected shortcut in bold: 

Branch2_FGT# diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(3 H1_T33): state(alive), packet-loss $(0.000\%)$ latency(0.116), jitter(0.005), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map $= 0x1$ Seq(3 H1_T33_0): state(alive), packet-loss $(0.000\%)$ latency(0.113), jitter(0.005), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map $= 0x1$ Seq(1 H1_T11): state(alive), packet-loss $(0.000\%)$ latency(0.171), jitter(0.004), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map $= 0x1$ Seq(2 H1_T22): state(alive), packet-loss $(0.000\%)$ latency(0.174), jitter(0.008), mos(4.404), bandwidth-up(999994), bandwidth-dw(999998), bandwidth-bi(1999992) sla_map $= 0x1$ Seq(2 H1_T22_0): state(alive), packet-loss $(0.000\%)$ latency(0.239), jitter(0.007), mos(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map $= 0x1$ Seq(2 H1_T22_1): state(alive), packet-loss $(0.000\%)$ latency(0.260), jitter(0.014), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map $= 0x1$ 

# Scenario 4: Spoke 2 H1_T22 overlay link out-of-SLA

In this scenario, we place remote Spoke 2 H1_T22 out-of-SLA and observe that this link quality change is sensed by the local spoke through regular WAN link information updates on shortcuts. Because service 1 and 2 are the only rules that have new best shortcut paths when Spoke 2 H1_T22 is out-of-SLA, the local Spoke 1 will directly send shortcut-queries to the remote Spoke 2 to trigger shortcuts for service 1 and 2 after ADVPN 2.0 path management makes path decisions with updated remote spoke WAN link information. 

For an SLA mode service, the following algorithm is followed for considering endpoints of the best shortcut path: 

1. Overlays with the same transport group 

2. In-SLA overlays 

3. Lowest link-cost overlays 

4. Member configuration order as a final tiebreaker 

Based on this algorithm, the Path Manager on Spoke 1 still selects these Spoke 1 interfaces: 

l SD-WAN Rule 1: H1_T11 

l SD-WAN Rule 2: H1_T22 

These are the first in the priority-members order for SD-WAN rules 1 and 2, respectively. 

Based on the updated WAN link information, the Path Manager on Spoke 1 selects these Spoke 2 interfaces because they are the only remaining in-SLA VPN overlays over Internet links (transport group 1): 

l SD-WAN Rule 1: H1_T11 

l SD-WAN Rule 2: H1_T11 

Therefore, the Path Manager of Spoke 1 calculates the best shortcut paths as follows: 

l SD-WAN Rule 1: Spoke 1 H1_T11 to Spoke 2 H1_T11 

l SD-WAN Rule 2: Spoke 1 H1_T22 to Spoke 2 H1_T11 

The Path Manager will advise IKE to establish the best shortcuts and add them to SD-WAN rules 1 and 2 as follows: 

l For SD-WAN Rule 1, H1_T11_1 is the new best shortcut. 

l For SD-WAN Rule 2, H1_T22_1 is the new best shortcut. 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x4200$ use-shortcut-sla use-shortcut   
Tie break:cfg   
Shortcut priority:1   
Gen(17), TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ , Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla compare-order   
Member sub interface(8): 6: seq_num(1),interface(H1_T11): 1:H1_T11_0(74) 2:H1_T11_1(75) 7: seq_num(2),interface(H1_T22): 1:H1_T22_0(72) 2:H1_T22_1(76) 8: seq_num(3),interface(H1_T33): 1:H1_T33_0(73)   
Members(8): 1:Seq_num(1 H1_T11_0 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(0),local cost(0),select   
2:Seq_num(1 H1_T11_1 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(0),local cost(0),select   
3:Seq_num(2 H1_T22_0 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(1),local cost(0),select   
4:Seq_num(2 H1_T22_1 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(1),local cost(0),select   
5:Seq_num(3 H1_T33_0 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(2),local cost(0),select   
6:Seq_num(1 H1_T11 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(0),local cost(0),select   
7:Seq_num(2 H1_T22 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(1),local cost(0),select   
8:Seq_num(3 H1_T33 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(2),local cost(0),select   
Src address(2): 172.31.0.0-172.31.255.255 10.0.3.0-10.0.3.255 Dst address(2): 172.31.0.0-172.31.255.255 10.0.4.0-10.0.4.255   
Service(2):Address Mode(IPV4) flags $= 0x4200$ use-shortcut-sla use-shortcut   
Tie break:cfg   
Shortcut priority: 1   
Gen(17)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src $(1 - > 65535)$ :dst $(1 - > 65535)$ ,Mode(sla),sla compare-order   
Member sub interface(8): 6: seq_num(2),interface(H1_T22): 1:H1_T22_0(72) 2:H1_T22_1(76) 7: seq_num(1),interface(H1_T11): 1:H1_T11_0(74) 2:H1_T11_1(75) 8: seq_num(3),interface(H1_T33): 1:H1_T33_0(73)   
Members(8): 1:Seq_num(2 H1_T22_0 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(0),local cost(0),select   
2:Seq_num(2 H1_T22_1 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(0),local cost(0),select   
3:Seq_num(1 H1_T11_0 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(1),local cost(0),select   
4:Seq_num(1 H1_T11_0 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(2),local cost(0),select   
5:Seq_num(3 H1_T33_0 overlay), alive,sla $(0\mathrm{x}1)$ ,gid(0),cfg_order(0),local cost(0),select 

```python
7: Seq_num(1 H1_T11 overlay), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), selected  
8: Seq_num(3 H1_T33 overlay), alive, sla(0x1), gid(0),cfg_order(2), local cost(0), selected  
Src address(2):  
    172.31.0.0-172.31.255.255  
    10.0.3.0-10.0.3.255  
Dst address(2):  
    172.31.0.0-172.31.255.255  
    10.0.40.0-10.0.40.255 
```

From the diagnostic command on Spoke 1, we observe the newly selected shortcut paths in bold. (Note that the remote IP 172.31.80.2 matches Spoke 2 H1_T11, which is the VPN overlay over the Internet link with cost 100 in the corresponding table above.) 

```txt
diagnose sys sdwan advpn-session Session head(Branch2_FGT-0-overlay:3 
```

```txt
(1) Service ID(1), last access(8293060), remote health check info(3)  
Selected path: local(H1_T11, port1) gw: 172.31.3.1 remote IP: 172.31.3.101(172.31.80.2)  
Remote information:  
1: latency: 0.119500 jitter: 0.006067 pktloss: 0.000000 mos: 4.404329 sla: 0x1 cost: 0 transport_group: 2 bandwidth up: 999999 down: 999997 bidirection: 1999996  
ipv4: 172.31.4.101(172.31.82.2) ipv6 180:adfb::d88a:93ee:7f00:0(d88a:93ee:7f00:0:d88a:93ee:7f00:0)  
2: latency: 250.170761 jitter: 0.011500 pktloss: 0.000000 mos: 3.992655 sla: 0x0 cost: 0  
transport_group: 1 bandwidth up: 999994 down: 999997 bidirection: 1999991  
ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(c010:4b02::788a:93ee:7f00:0)  
3: latency: 0.182200 jitter: 0.012000 pktloss: 0.000000 mos: 4.404292 sla: 0x1 cost: 100  
transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996  
ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(::)  
(1) Service ID(2), last access(8293060), remote health check info(3)  
Selected path: local(H1_T22, port2) gw: 172.31.3.5 remote IP: 172.31.3.101(172.31.80.2)  
Remote information:  
1: latency: 0.119500 jitter: 0.006067 pktloss: 0.000000 mos: 4.404329 sla: 0x1 cost: 0 transport_group: 2 bandwidth up; 999999 down; 999997 bidirection: 1999996  
ipv4: 172.31.4.101(172.31.82.2) ipv6 180:adfb::d88a:93ee:7f00:0(d88a:93ee:7f00:0:d88a:93ee:7f 
```

From the diagnostic command on Spoke 2, we observe the selected shortcuts in bold: 

Branch2_FGT# diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.120), jitter(0.007), mos(4.404),   
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map $\coloneqq 0x1$ Seq(3 H1_T33_0): state(alive), packet-loss(0.000%) latency(0.128), jitter(0.003), mos(4.404),   
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map $\coloneqq 0x1$ Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.180), jitter(0.008), mos(4.404),   
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map $\coloneqq 0x1$ Seq(1 H1_T11_0): state(alive), packet-loss(0.000%) latency(0.259), jitter(0.023), mos(4.404),   
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map $\coloneqq 0x1$ 

```txt
Seq(1 H1_T11_1): state(alive), packet-loss(0.000%) latency(0.257), jitter(0.014), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1  
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(250.169), jitter(0.009), mos(3.993), bandwidth-up(999994), bandwidth-dw(999997), bandwidth-bi(1999991) sla_map=0x0  
Seq(2 H1_T22_1): state(alive), packet-loss(0.000%) latency(0.245), jitter(0.013), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1  
Seq(2 H1_T22_0): state(alive), packet-loss(0.000%) latency(0.223), jitter(0.005), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1 
```

# Scenario 5: Traffic matching SD-WAN rule configured for load balancing

This example relies on the same Network Topology on page 1272 used above, except Spoke 1 has a single SD-WAN rule/service that uses the load balancing strategy with SLA targets. For details, see Load balancing strategy with SLA targets on page 1047. 

This section shows the SD-WAN configuration, selected IPsec configuration, and health check status on Spoke 1: on page 1284 and Spoke 2: on page 1286: 

# Spoke 1:

```tcl
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
edit "overlay"  
set advpn-select enable  
set advpn-health-check "HUB"  
next  
end  
config members  
edit 1  
set interface "H1_T11"  
set zone "overlay"  
set transport-group 1  
next  
edit 2  
set interface "H1_T22"  
set zone "overlay"  
set transport-group 1  
next  
edit 3  
set interface "H1_T33"  
set zone "overlay"  
set transport-group 2  
next  
end  
config health-check  
edit "HUB"  
set server "172.31.100.100"  
set members 1 2 3 
```

```batch
config sla edit 1 set link-cost-factor latency set latency-threshold 100 next end next next end config service edit 1 set name "1" set load-balance enable set mode sla set dst "CORP_LAT" set src "CORP_LAT" config sla edit"HUB" set id 1 next end set priority-members 1 2 3 next end end config vpn ipsec phase1-interface edit"H1_T11" ... set idle-timeout enable set shared-idle-timeout enable set idle-timeoutinterval 5 ... next end config vpn ipsec phase1-interface edit"H1_T22" ... set idle-timeout enable set shared-idle-timeout enable set idle-timeoutinterval 5 ... next end config vpn ipsec phase1-interface edit"H1_T33" ... set idle-timeout enable set shared-idle-timeout enable set idle-timeoutinterval 5 ... next 
```

```python
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.223), jitter(0.018), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.191), jitter(0.009), mos(4.404), bandwidth-up(999993), bandwidth-dw(999998), bandwidth-bi(1999991) sla_map=0x1
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.139), jitter(0.007), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1 
```

# Spoke 2:

```txt
config system sdwan   
set status enable   
config zone edit "virtual-wan-link" next edit "overlay" set advpn-select enable set advpn-health-check"HUB" next   
end   
config members edit 1 set interface"H1_T11" set zone "overlay" set transport-group 1 next edit 2 set interface"H1_T22" set zone "overlay" set transport-group 1 next edit 3 set interface"H1_T33" set zone "overlay" set transport-group 2 next   
end   
config health-check edit"HUB" set server "172.31.100.100" set members 3 1 2 config sla edit 1 set link-cost-factor latency set latency-threshold 100 next end   
next 
```

```txt
end   
end   
config vpn ipsec phase1-interface edit "H1_T11" ... set idle-timeout enable set shared-idle-timeout enable set idle-timeoutinterval 5 ... next   
end   
config vpn ipsec phase1-interface edit "H1_T22" ... set idle-timeout enable set shared-idle-timeout enable set idle-timeoutinterval 5 ... next   
end   
config vpn ipsec phase1-interface edit "H1_T33" ... set idle-timeout enable set shared-idle-timeout enable set idle-timeoutinterval 5 ... next   
end 
```

# diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.148), jitter(0.021), mos(4.404),   
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map $\coloneqq$ 0x1   
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.183), jitter(0.010), mos(4.404),   
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map $\coloneqq$ 0x1   
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.163), jitter(0.005), mos(4.404),   
bandwidth-up(999994), bandwidth-dw(999998), bandwidth-bi(1999992) sla_map $\coloneqq$ 0x1 

In this scenario, PC1 connected to Spoke 1 initiates an ICMP ping destined for PC1 connected to Spoke 2. Therefore, this user traffic matches SD-WAN rule 1 and triggers shortcut path selection and establishment. 

On Spoke 1, in the IKE debug (diagnose debug application ike -1), debug messages indicate that multiple direct shortcut-query packets are being sent to Spoke 2: 

```txt
ike :VWL_ADVPN_MSG_T_TRIGGER  
ike V=root:0 looking up shortcut by addr 172.31.80.2, resp-name:H1_T11, name H1_T22, peer-addr 172.31.3.101:0  
ike V=root:0:H1_T22: send shortcut-query  
...  
ike :VWL_ADVPN_MSG_T_TRIGGER 
```

```txt
ike V=root:0 looking up shortcut by addr 172.31.81.2, resp-name:H1_T22, name H1_T22, peer-addr 172.31.3.105:0  
ike V=root:0:H1_T22: send shortcut-query  
...  
ike :VWL_ADVPN_MSG_T_TRIGGER  
ike V=root:0 looking up shortcut by addr 172.31.82.2, resp-name:H1_T33, name H1_T33, peer-addr 172.31.4.101:0  
ike V=root:0:H1_T33: send shortcut-query  
... 
```

From the diagnostic command on Spoke 1, observe that multiple shortcuts are triggered in bold based on the ADVPN 2.0 path management calculation where in-SLA overlays within the same transport group were selected. 

```txt
Branch1_FGT# diagnose system sdwan service4  
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut  
Tie break:cfg  
Shortcut priority:3  
Gen(69), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla hash-mode=round-robin)  
Member sub interface(8):  
1: seq_num(1), interface(H1_T11):  
1: H1_T11_0(103)  
2: H1_T11_1(104)  
2: seq_num(2), interface(H1_T22):  
1: H1_T22_0(105)  
2: H1_T22_1(106)  
3: seq_num(3), interface(H1_T33):  
1: H1_T33_0(100)  
Members(8):  
1: Seq_num(1 H1_T11 overlay), alive, sla(0x1), gid(2), num of pass(1), selected  
2: Seq_num(2 H1_T22 overlay), alive, sla(0x1), gid(2), num of pass(1), selected  
3: Seq_num(3 H1_T33 overlay), alive, sla(0x1), gid(2), num of pass(1), selected  
4: Seq_num(3 H1_T33_0 overlay), alive, sla(0x1), gid(2), num of pass(1), selected  
5: Seq_num(1 H1_T11_0 overlay), alive, sla(0x1), gid(2), num of pass(1), selected  
6: Seq_num(1 H1_T11_1 overlay), alive, sla(0x1), gid(2), num of pass(1), selected  
7: Seq_num(2 H1_T22_0 overlay), alive, sla(0x1), gid(2), num of pass(1), selected  
8: Seq_num(2 H1_T22_1 overlay), alive, sla(0x1), gid(2), num of pass(1), selected  
Src address(1):  
10.0.0.0-10.255.255.255  
Dst address(1):  
10.0.0.0-10.255.255.255 
```

From the diagnostic command on Spoke 2, observe the shortcuts in bold: 

```txt
Branch2_FGT# diagnose sys sdwan health-check Health Check(HUB): Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.120), jitter(0.007), mos(4.404), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1 Seq(3 H1_T33_0): state(alive), packet-loss(0.000%) latency(0.128), jitter(0.003), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1 Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.180), jitter(0.008), mos(4.404), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1 
```

```txt
Seq(1 H1_T11_0): state(alive), packet-loss(0.000%) latency(0.259), jitter(0.023), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1  
Seq(1 H1_T11_1): state(alive), packet-loss(0.000%) latency(0.257), jitter(0.014), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1  
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(250.169), jitter(0.009), mos(3.993), bandwidth-up(999994), bandwidth-dw(999997), bandwidth-bi(1999991) sla_map=0x0  
Seq(2 H1_T22_1): state(alive), packet-loss(0.000%) latency(0.245), jitter(0.013), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1  
Seq(2 H1_T22_0): state(alive), packet-loss(0.000%) latency(0.223), jitter(0.005), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1 
```

At this point, PC1 connected to Spoke 1 initiated multiple ICMP pings destined for PC1 connected to Spoke 2. The packet capture diagnostic command on Spoke 1 demonstrates that these ICMP pings have been load balanced over all shortcuts: 

```txt
Branch1_FGT# diagnose sniffer packet any 'host 10.0.4.2' 4 interfaces=[any] filters=[host 10.0.4.2]  
3.481994 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
3.482103 H1_T11_1 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
3.482799 H1_T11_1 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
3.482928 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
4.614480 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
4.614580 H1_T33_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
4.615122 H1_T33_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
4.615152 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
5.286394 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
5.286497 H1_T22_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
5.287129 H1_T22_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
5.287155 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
6.079759 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
6.079883 H1_T22_1 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
6.080496 H1_T22_1 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
6.080537 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
7.983357 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
7.983447 H1_T11_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
7.984078 H1_T11_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
7.984120 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply 
```

Without user traffic traversing the shortcut during the idle interval time, from the diagnostic command on Spoke 1, observe that all shortcuts have been removed: 

Branch1_FGT# diagnose system sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x24200$ use-shortcut-sla use-shortcut Tie break:cfg Shortcut priority:3 Gen(16),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(sla hash-mode=roundrobin) Members(3): 1:Seq_num(1 H1_T11 overlay), alive,sla(0x1),gid(2), num of pass(1), selected 2:Seq_num(2 H1_T22 overlay), alive,sla(0x1),gid(2), num of pass(1), selected 3:Seq_num(3 H1_T33 overlay), alive,sla(0x1),gid(2), num of pass(1), selected 

```txt
Src address(1): 10.0.0.0-10.255.255.255  
Dst address(1): 10.0.0.0-10.255.255.255 
```

# Example SD-WAN overlay placeholders using ADVPN 2.0

In a typical hub and spoke SD-WAN configuration, the hub uses the same underlay transports as the spokes. However, in unique circumstances, spokes may use different transports than the hub. For example, spokes may have direct MPLS connections that are not connected to the hub. Hubs are not necessarily connected to all the same underlay transports as spokes. In these instances, ADVPN 2.0 can use overlay placeholders to trigger shortcuts between spokes over transports to which hubs are not connected. Once the regular shortcut and placeholder shortcuts are established, SD-WAN will steer traffic based on the service rule, such as which link has the best quality. 

In this SD-WAN example, the Hub, Spoke-1, and Spoke-2 all have broadband WAN connections. However, Spoke-1 and Spoke-2 have an additional MPLS connection between them. With ADVPN 2.0 enabled, Spoke-1 and Spoke-2 have regular parent tunnels (H1_T11) to the Hub. Spoke-1 and Spoke-2 also have placeholder parent tunnels configured (Placeholder_MPLS_1), where auto-discovery-dialup-placeholder is enabled and remote-gateway isn't statically specified. As a placeholder tunnel, no connection is established between the spoke and the hub. Instead, the tunnel interface is utilized in the SD-WAN configurations as if it were a regular overlay because shortcuts can be established between spokes in a placeholder overlay. 

Traffic is sent from PC-1 to PC-2. This traffic matches an SD-WAN rule that include two interfaces: a VPN tunnel to the Hub, and a placeholder tunnel. As only the first tunnel is alive, the first bit of traffic goes through this tunnel to the Hub and triggers SHORTCUT_QUERY/SHORTCUT_REPLY exchange with the Hub. When Spoke-1 receives SHORTCUT_REPLY message, which includes WAN and SD-WAN information about Spoke-2's eligible shortcut interfaces, Spoke-1 calculates and creates the shortcut between regular parent tunnels and triggers a shortcut between the placeholder parent tunnels too. 

As the SHORTCUT_REPLY from the Hub contains additional information for a second WAN interface on Spoke-2, a SHORTCUT_QUERY is triggered on Spoke-1 to see if another shortcut can be established. This SHORTCUT_ QUERY utilizes the H1_T11 tunnel to facilitate the SHORTCUT_QUERY/SHORTCUT_REPLY exchange with the Hub. 

Health-checks, which are automatically running on the regular shortcut and the placeholder shortcut, help decide which interface to use for forwarding the remaining traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/c6f1826fa101926b85f13e8b731f535bcf0ceb752f0096cc5ef6486625881fc4.jpg)



Settings on the spoke relevant to the example:


```txt
config vpn ipsec phase1-interface edit <placeholder_phase1_INTERFACE_name> set type dynamic set net-device enable set auto-discovery-dialup-placeholder enable next end 
```

# To enable overlay placeholder tunnels on Spoke-1 and Spoke-2:

1. Configure key components on Spoke-1: 

a. Configure a parent tunnel and a placeholder tunnel: 

Tunnel H1_T11 is the parent tunnel, and tunnel Placeholder_MPLS_1 is the placeholder tunnel: 

```txt
config vpn ipsec phase1-interface edit "H1_T11" set interface "port1" set ike-version 2 set keylife 28800 set peertype any set net-device enable set exchange-ip-addr4 172.31.0.65 set proposal aes256gcm-prfsha384 set add-route disable set dpd on-idle set idle-timeout enable 
```

```txt
set idle-timeoutinterval 5  
set auto-discovery-receiver enable  
set encapsulation vpn-id-ipip  
set network-overlay enable  
set network-id 11  
set transport udp  
set remote-gw 172.31.1.1  
set psksecret ENC  
fRkYaHGx3MoAASxMsHoJS0bbOfphOmBntEpKhZAY8/90jjqJxbmTehe4Z7LOGTvjFRXTULiPBkfpPupnr0JtBo0KJb0  
IoUfJ8zWU3mJttCyfHNaDBXG/t5d0D93iu3ZlRoSs1EBRD7KX5f01QnSHm0maXTJZrKLWVSaRztdOF246z/RbEXFz  
lm4+64ccLHG/3X/Ha1lmMjY3dkVA  
set dpdRetryinterval 5  
next  
edit "Placeholder_MPLS_1"  
set type dynamic  
set interface "port3"  
set Ike-version 2  
set keylife 28800  
set peertype any  
set net-device enable  
set exchange-ip-addr4 172.31.0.65  
set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384  
chacha20poly1305-prfsha256  
set add-route disable  
set dpd on-idle  
set idle-timeout enable  
set idle-timeoutinterval 5  
set auto-discovery-receiver enable  
set auto-discovery-dialup-placeholder enable  
set encapsulation vpn-id-ipip  
set network-overlay enable  
set network-id 250  
set transport udp  
set psksecret ENC  
e3X1BFTNA+fk4Kn7NMLfzJLgLU0Pk6ssX9oJ7VSA2Q371x+oqIRSomFhRyZiErb1j07FmGT/1PUFHAB2BJG7vhNIh0S  
SjEqThai8rIKWqHsIpjHwUAMO/maBzH1iTXZAyjEX0vFiu65QSLAoQzfgXkfX16P82Q1gjIim/GX4phzA+cIYJnfeg  
bqXylFg4fxkqCrYFGFlmMjY3dkVA  
set dpdRetryinterval 60  
next  
end 
```

b. Configure SD-WAN: 

Enable ADVPN 2.0 and health-checks for the overlay. Configure the SD-WAN members and their transport groups. 

```txt
config system sdwan  
set status enable  
config zone  
edit "overlay"  
set advpn-select enable  
set advpn-health-check "HUB"  
next 
```

```txt
end   
config members edit 4 set interface "H1_T11" set zone "overlay" set source 172.31.0.65 set priority 10 set transport-group 1 next edit 13 set interface "Coordinator_MPLS_1" set zone "overlay" set source 172.31.0.65 set priority 10 set transport-group 2 next end   
config health-check edit"HUB" set server "172.31.100.100" set members 4 13 config sla edit 1 set link-cost-factor latency set latency-threshold 100 next end next   
end   
config service edit 1 set name "1" set mode sla set dst "spoke-2_LAN-1" set src "spoke-1_LAN-1" config sla edit"HUB" set id 1 next end set priority-members 4 13 next   
end 
```

2. Configure key components on Spoke-2: 

a. Configure a parent tunnel and a placeholder tunnel: 

Tunnel H1_T11 is the parent tunnel, and tunnel Placeholder_MPLS_1 is the placeholder tunnel: 

```txt
config vpn ipsec phase1-interface edit "H1_T11" 
```

```txt
set interface "port1"   
set ike-version 2   
set keylife 28800   
set peertype any   
set net-device enable   
set exchange-ip-addr4 172.31.0.66   
set proposal aes256gcm-prfsha384   
set add-route disable   
set dpd on-idle   
set idle-timeout enable   
set idle-timeoutinterval 5   
set auto-discovery-receiver enable   
set encapsulation vpn-id-ipip   
set network-overlay enable   
set network-id 11   
set transport udp   
set remote-gw 172.31.1.1   
set psksecret ENC   
7tP6FktH3z3nIpiGoANS/PbxfMOeLf0KCP65MbG2/yBmeAZz0XXcF9XMbnfBtaWhZhoTnGx086ST1aRmLDxCfVu/BM   
6S+j1X0USxSzb6xgwRoaQsFTFxAq/8PYjUzJK7SdPZiJDsCrGas1MR/mTLzFTasA4y9YGteJM+tELW5K0C6Ntrwlq8   
UnAtrdfMGN/3BrLNyllmMjY3dkVA   
set dpd-reftryinterval 5   
next edit "Placeholder_MPLS_1"   
set type dynamic   
set interface "port3"   
set ike-version 2   
set keylife 28800   
set peertype any   
set net-device enable   
set exchange-ip-addr4 172.31.0.66   
set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256   
set add-route disable   
set dpd on-ide   
set idle-timeout enable   
set idle-timeoutinterval 5   
set auto-discovery-receiver enable   
set auto-discovery-dialup-placeholder enable   
set encapsulation vpn-id-ipip   
set network-overlay enable   
set network-id 250   
set transport udp   
set psksecret ENC   
Un++iggqXo1wU8fAArjs9JY5rsAcd8+Xw3WR7MtRVLUObPxt56bAwrP6wQ4gpMt32ABTQ/mAddlq1Mq5LxCV0X+LYa   
xj2vVIulTb1n71Wn1WeTbDXjiTzDbrMnp4fM9+1uBKwy+RJ+u782IpI9WRhCWE/H4LNgZhYzUmyluTCouNoBpJyzdJ   
rekAXOtSvxLJfju/7FlmMjY3dkVA   
set dpd-reftryinterval 60   
next end 
```

b. Configure SD-WAN: 

Enable ADVPN 2.0 and health-checks for the overlay. Configure the SD-WAN members and their transport groups. The internet overlay (H1_T11) is added to transport group 1, and the MPLS overlay (Placeholder_MPLS_1) is added to transport group 2. 

```txt
config system sdwan  
set status enable  
config zone  
edit "overlay"  
set advpn-select enable  
set advpn-health-check "HUB"  
next  
end  
config members  
edit 4  
set interface "H1_T11"  
set zone "overlay"  
set source 172.31.0.66  
set priority 10  
set transport-group 1  
next  
edit 13  
set interface "Coordinator_MPLS_1"  
set zone "overlay"  
set source 172.31.0.66  
set priority 10  
set transport-group 2  
next  
end  
config health-check  
edit "HUB"  
set server "172.31.100.100"  
set members 4 13  
config ssl  
edit 1  
set link-cost-factor latency  
set latency-threshold 100  
next  
end  
next  
end 
```

# To check the health status and traffic:

1. Check the health status on Spoke-1 and Spoke-2, and check the SD-WAN status of Spoke-1: 

a. Check the health of Spoke-1: 

The placeholder tunnel (Placeholder_MPLS_1) is dead. 

```txt
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.235), jitter(0.011), mos 
```

```html
(4.404), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x1  
Seq(13 Placeholder_MPLS_1): state dead, packet-loss(100.000%), sla_map=0x0 
```

b. Check the health of Spoke-2: 

The placeholder tunnel (Placeholder_MPLS_1) is dead. 

```python
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.250), jitter(0.041), mos (4.404), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x1
Seq(13 Placeholder_MPLS_1): state(dead), packet-loss(100.000%), sla_map=0x0 
```

c. Check the SD-WAN status of Spoke-1: 

```txt
# diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut  
Tie break:cfg  
Shortcut priority:3  
Gen(21), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla),sla-compare-order  
Members(2):  
1: Seq_num(4 H1_T11 overlay), alive, sla(0x1), gid(0),cfg_order(0),local cost(0), selected  
2:Seq_num(13 Placeholder_MPLS_1 overlay),dead,sla(0x0),gid(0),cfg_order(1),local cost(0)  
Src address(1):  
10.0.3.0-10.0.3.255  
Dst address(1):  
10.0.4.0-10.0.4.255 
```

2. Send traffic from PC-1 to PC-2: 

When Spoke-1 receives SHORTCUT_REPLY message, which includes SD-WAN information about Spoke-2, Spoke-1 calculates and creates the shortcut between regular parent tunnels, and it triggers a shortcut between the placeholder tunnels too. 

a. Check the health of Spoke-1: 

The health-check is automatically running on the regular shortcut (H1_T11_0) and on the placeholder shortcut (Placeholder_MPLS_1_0). 

# diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.239), jitter(0.017), mos (4.404), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map $\coloneqq$ 0x1   
Seq(4 H1_T11_0): state(alive), packet-loss(0.000%), latency(0.260), jitter(0.010), mos (4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_map $\coloneqq$ 0x1   
Seq(13 Placeholder_MPLS_1): state(dead), packet-loss(100.000%), sla_map $\coloneqq$ 0x0   
Seq(13 Placeholder_MPLS_1_0): state(alive), packet-loss(0.000%), latency(0.139), jitter (0.006), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000), sla_map $\coloneqq$ 0x1 

b. Check the health of Spoke-2: 

The health-check is automatically running on the regular shortcut (H1_T11_0) and on the placeholder shortcut (Placeholder_MPLS_1_0). 

# diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.214), jitter(0.012), mos (4.404), bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map $\coloneqq$ 0x1   
Seq(4 H1_T11_0): state(alive), packet-loss(0.000%), latency(0.296), jitter(0.030), mos (4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_map $\coloneqq$ 0x1   
Seq(13 Placeholder_MPLS_1): state(dead), packet-loss(100.000%), sla_map $\coloneqq$ 0x0   
Seq(13 Placeholder_MPLS_1_0): state(alive), packet-loss(0.000%), latency(0.159), jitter (0.023), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000), sla_map $\coloneqq$ 0x1 

c. Check the SD-WAN status of Spoke-1: 

The regular shortcut (H1_T11_0 overlay) is preferred, because it is the better performing link, as determined by SD-WAN intelligence. 

# diagnose sys sdwan service4   
Service(1):Address Mode(IPV4) flags $= 0x4200$ use-shortcut-sla use-shortcut Tie break:cfg Shortcut priority:3 Gen(33)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(0):src(1->65535):dst(1->65535)，Mode(sla)，sla-compareorder Member sub interface(4): 3:seq_num(4)，interface(H1_T11): 1:H1_T11_0(1152) 4:seq_num(13)，interface(dummy_MPLS_1): 1:dummy_MPLS_1_0(1153) Members(4): 1:Seq_num(4 H1_T11_0 overlay)，alive，sla(0x1)，gid(0)，cfg_order(0)，local cost(0), selected 2:Seq_num(13 Placeholder_MPLS_1_0 overlay)，alive，sla(0x1)，gid(0)，cfg_order(1), local cost(0)，selected 3:Seq_num(4 H1_T11 overlay)，alive，sla(0x1)，gid(0)，cfg_order(0)，local cost(0), selected 4:Seq_num(13 Placeholder_MPLS_1 overlay)，dead，sla(0x0)，gid(0)，cfg_order(1)，local cost(0) Src address(1): 10.0.3.0-10.0.3.255 Dst address(1): 10.0.4.0-10.0.4.255 

3. Diagnose the sniffer packet: 

The first few packets travel over the regular parent tunnel (H1_T11), and then the packets switch to the regular shortcut tunnel (H1_T11_0). 

```txt
diagnose sniffer packet any 'host 10.0.4.2' 4 interfaces=[any] filters=[host 10.0.4.2] 
```

```csv
4.967575 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
4.967976 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
4.969587 H1_T11 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
4.969629 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
5.968744 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
5.968838 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
5.969785 H1_T11 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
5.969842 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
6.969970 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
6.970187 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
9.969251 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
9.969366 H1_T11_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
9.970229 H1_T11_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
9.970278 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
10.969982 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
10.970199 H1_T11_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request 
```

4. When the regular shortcut tunnel (H1_T11_0) is out of SLA, traffic switches to the placeholder shortcut tunnel (Placeholder_MPLS_1). 

a. Diagnose the SD-WAN service: 

The placeholder shortcut tunnel (Placeholder_MPLS_1) is preferred, and the regular shortcut tunnel (H1_T11_0 overlay) is out of SLA. 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x4200$ use-shortcut-sla use-shortcut Tie break:cfg Shortcut priority:3 Gen(87),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(sla),sla-compareorder Member sub interface(4): 2: seq_num(4),interface(H1_T11): 1:H1_T11_0(1167) 4: seq_num(13),interfacePLACEHolder_MPLS_1): 1: Placeholder_MPLS_1_0(1168) Members(4): 1:Seq_num(13 Placeholder_MPLS_1_0 overlay), alive,sla(0x1),gid(0),cfg_order(1), local cost(0), selected 2:Seq_num(4 H1_T11 overlay), alive,sla(0x1),gid(0),cfg_order(0),local cost(0), selected 3:Seq_num(4 H1_T11_0 overlay), alive,sla(0x0),gid(0),cfg_order(0),local cost(0), selected 4:Seq_num(13 Placeholder_MPLS_1 overlay),dead,sla(0x0),gid(0),cfg_order(1),local cost(0) Src address(1): 10.0.3.0-10.0.3.255 Dst address(1): 10.0.4.0-10.0.4.255 

b. Sniff the packet to see the traffic switch to the placeholder shortcut tunnel (Placeholder_MPLS_1_ 0): 

```txt
# diagnose sniffer packet any 'host 10.0.4.2' 4   
interfaces=[any]   
filters=[host 10.0.4.2]   
17.356165 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request   
17.356261 Placeholder_MPLS_1_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request   
17.356857 Placeholder_MPLS_1_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply   
17.356913 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply   
18.361038 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request   
18.361247 Placeholder_MPLS_1_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request 
```

# Example shortcut over distinct underlay path using ADVPN 2.0

When ADVPN 2.0 was introduced, path management between spokes was enhanced to enable each spoke to learn the links from other spokes and use the information to more efficiently build shortcuts. When applied to a service rule that utilizes SLA mode with load-balancing, SD-WAN attempts to build all possible shortcuts using priority members in the service rule and overlays learned from the peer spoke. All created shortcuts use unique underlay paths. Once shortcuts are created on all distinct underlay paths, user traffic is load-balanced between in-SLA shortcuts, rather than between in-SLA shortcuts and parents. 

# Example

In this example with one hub and two spokes, each spoke has one underlay link, and the hub has two underlay links. For redundancy, each spoke builds two overlays to hub: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/173f6fdda640dd909ab445788d238cd12276803c32762597d626caaa68b1697e.jpg)


In a service rule named Corporate-H1 on Spoke-1, both H1_T11 and H1_T22 are named as priority members for this load-balancing rule. Likewise, Spoke-2 has two overlay paths to the hub. Instead of creating 2x2 shortcut paths based on the overlays, this enhancement identifies the single unique underlay path over port1 and creates a shortcut on this path. 

This section reviews the following settings to demonstrate how the ADVPN 2.0 enhancement works: 

l Settings on spokes and hub relevant to the example on page 1300 

l Routing and SD-WAN status on spokes on page 1305 

# Settings on spokes and hub relevant to the example

# Settings on spoke-1 relevant to the example:

```txt
config vpn ipsec phase1-interface edit "H1_T11" set interface "port1" set Ike-version 2 set keylife 28800 set peertype any set net-device enable set exchange-ip-addr4 172.31.0.65 set proposal aes256gcm-prfsha384 set add-route disable set dpd on-ilde set idle-timeout enable set idle-timeoutinterval 5 set auto-discovery-receiver enable set encapsulation vpn-id-ipip set network-overlay enable set network-id 11 set transport udp set remote-gw 172.31.1.1 set psksecret ENC YLI/3/nBszUUEtCxFvYlc18L1y2gjuWXSyBIKXOpQxnRulw+XW8/4P8DD1mMLf5K5jxhk0z05F2mdgrHtiEdH6rzZxRd62Sq6n xPyWT3zf6+KR4yHrej9nn9HjVPNuDPjb2Q0fqInBVyPf8SbcN2adxvaslKYEEIt3wKqz0ZJ4oM3qd5/EuNyCaeZ5mXMEBY9T91 cFlmMjY3dkVA set dpdRetryinterval 5 next edit "H1_T22" set interface "port1" set Ike-version 2 set keylife 28800 set peertype any set net-device enable set exchange-ip-addr4 172.31.0.65 set proposal aes256gcm-prfsha384 set add-route disable set dpd on-ilde set idle-timeout enable set idle-timeoutinterval 5 set auto-discovery-receiver enable set encapsulation vpn-id-ipip setnetwork-overlay enable set network-id 12 set transport udp set remote-gw 172.31.1.5 set psksecret ENC 
```

```txt
x86NW9dT0mEpkJZIKAA819lxkqzcnDngeWHS3hivsfAiQcFpaUm5Bvwo4zsmXeX0n5UWH5CHhn5yxcdw2vtAeuuiwXQH710Tek IBklCD6aHt8zResI1B3bVSq7+eabMQL3RNnw8PI7IBImXpO2xJs5dt4oyxomfkfA8tCOU7w5kiegU7lgUU5BwKJmbKtmE1plD IFlmMjY3dkVA set dpd-retryinterval 5 next   
config system sdwan set status enable config zone edit "virtual-wan-link" next edit "overlay" set advpn-select enable set advpn-health-check "HUB" next edit "underlay" next end config members ... edit 4 set interface "H1_T11" set zone "overlay" set source 172.31.0.65 set priority 10 set transport-group 1 next edit 5 set interface "H1_T22" set zone "overlay" set source 172.31.0.65 set priority 10 set transport-group 1 next ... end config health-check edit "HUB" set server "172.31.100.100" set embed-measured-health enable set sla-fail-log-period 10 set sla-pass-log-period 10 set members 4 5 config sla edit 1 set link-cost-factor latency set latency-threshold 100 next end next end config service 
```

```batch
edit 1 set name "Corporate-H1" set load-balance enable set mode sla set dst "CORP_LAN" set src "CORP_LAN" config sla edit"HUB" set id 1 next end set priority-members 45 next end 
```


Settings on spoke-2 relevant to the example:


```txt
config vpn ipsec phase1-interface edit "H1_T11" set interface "port1" set Ike-version 2 set keylife 28800 set peertype any set net-device enable set exchange-ip-addr4 172.31.0.66 set proposal aes256gcm-prfsha384 set add-route disable set dpd on-idle set idle-timeout enable set idle-timeoutinterval 5 set auto-discovery-receiver enable set encapsulation vpn-id-ipip set network-overlay enable set network-id 11 set transport udp set remote-gw 172.31.1.1 set psksecret ENC nVKierKcpKKdMZjidGD70sHfdsVAQyBkMKzDtXq2Go76J2ASJckRj/N0t8BwepXUjJEVu7FoYsxeilBCeoYrR/6UU3KxgF/0m ZmqMOYL/nQVznStRCKlCT6dCgw4I1+ks6AK8eR0gpR/12xAPCXKImi/G6Y8vCiVCKCYNmbLFYjq26E3g3H9ZLM@WuXyBWyLahh PllmMjY3dkVA set dpdRetryinterval 5 next edit "H1_T22" set interface "port1" set Ike-version 2 set keylife 28800 set peertype any set net-device enable set exchange-ip-addr4 172.31.0.66 set proposal aes256gcm-prfsha384 set add-route disable 
```

```tcl
set dpd on- idle   
set idle-timeout enable   
set idle-timeoutinterval 5   
set auto-discovery-receiver enable   
set encapsulation vpn-id- ipip   
set network-overlay enable   
set network-id 12   
set transport udp   
set remote-gw 172.31.1.5   
set network-id 12   
set transport udp   
set remote-gw 172.31.1.5   
set network-id 12   
set psksecret ENC   
nurNrgSmyldnHa9ngJb66s+cXQlWq43We2qVnJ8rT1Dkpga8ITA6bDC4qnOi/8guo3RGEvG0jfasRBHvuQtXLWf2Fzid3QsNP9   
UPe1+PO2/vJAHhvjPEPgEeJH33vAiFZ9bZR3FqKM0UhbDICtuNrAcAve3v9mnjr19XePrN85yHZt4uggeh3xXNV2hVjEFG7v6n   
2VImMjY3dkVA   
set dpdRetryinterval 5   
next   
config system sdwan   
set status enable   
config zone edit "virtual-wan-link" next edit "overlay" set advpn-select enable set advpn-health-check "HUB" next edit "underlay" next end config members .edit 4 set interface "H1_T11" set zone "overlay" set source 172.31.0.66 set priority 10 set transport-group 1 next edit 5 set interface "H1_T22" set zone "overlay" set source 172.31.0.66 set priority 10 set transport-group 1 next ... end config health-check edit "HUB" set server "172.31.100.100" set embed-measured-health enable set ssl-fail-log-period 10 set ssl-pass-log-period 10 
```

```txt
set members 4 5 config sla edit 1 set link-cost-factor latency set latency-threshold 100 next end next end 
```


Settings on the hub relevant to the example:


```txt
config vpn ipsec phase1-interface edit "EDGE_T1" set type dynamic set interface "port1" set Ike-version 2 set peertype any set net-device disable set exchange-ip-addr4 172.31.0.1 set proposal aes256gcm-prfsha384 set add-route disable set dpd on-ilde set auto-discovery-sender enable set encapsulation vpn-id-ipip set network-overlay enable set network-id 11 set transport udp set psksecret ENC nveTNKiRH+Vw2v0kFCz6V0dGKhrVgPs67H+k1HA322+ICHSW/mPKqMWSduvctoU1Ag1UvTTNUpIYQJ3V8U3U2+01YNrSa76Ut 8EnYEJfXTgRtq8jXbUMJzRoMl29Z4fLjBddLqT1OJCVGMM+5YkbWzICCz9o4Y1VNOAy+XtNPTsRcGaJzezotN1h87fOQEsjdXI /FlmMjY3dkVA set dpdRetryinterval 5 next edit "EDGE_T2" set type dynamic set interface "port2" set Ike-version 2 set peertype any set net-device disable set exchange-ip-addr4 172.31.0.1 set proposal aes256gcm-prfsha384 set add-route disable set dpd on-ilde set auto-discovery-sender enable set encapsulation vpn-id-ipip set network-overlay enable set network-id 12 set transport udp set psksecret ENC 
```

```txt
UHZf3N8MSmzKQRSjmawCen60WiB3It40ByiA2cbTYtLv1785gzmlXRgLvn1mzCM96sW8kC7MCKpCNo/LA2z8MnV5BDzrqrKyY ZTC++NKg80kw9xn1Rf+P2gVs1yoghHF9dTK81SaU4XTNN0/jxKilFz8vqLFi3nEAXNRIk1XMPTdMQcdUUHHXoL6pU1QIzR1Rf/ 21lmMjY3dkVA set dpd-retryinterval 5 next 
```

# Routing and SD-WAN status on spokes

# To view the routing and SD-WAN status on spokes:

1. Check the routing and SD-WAN status on the spokes before the shortcut is initiated. 

a. On spoke-1, the service rule has two equal, viable paths over the parent overlay tunnels to reach the 10.0.4.0/24 network on Spoke-2: 

# diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(4 H1_T11): state(alive), packet-loss $(0.000\%)$ , latency(0.288), jitter(0.034), mos (4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi (1999997), sla_map $= 0x1$ Seq(5 H1_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.215), jitter(0.017), mos (4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi (1999997), sla_map $= 0x1$ Branch1_A_FGT(root)(Interim)# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x24200$ use-shortcut-sla use-shortcut Tie break:cfg Shortcut priority:3 Gen(5)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(0):src $(1 - > 65535)$ :dst $(1 - > 65535)$ ，Mode(sla hashmode=round-robin) Members(2): 1:Seq_num(4 H1_T11 overlay)，alive，sla $(0\mathrm{x}1)$ ,gid(2)，num of pass(1)，selected 2:Seq_num(5 H1_T22 overlay)，alive，sla $(0\mathrm{x}1)$ ,gid(2)，num of pass(1)，selected Src address(1): 10.0.0.0-10.255.255.255 Dst address(1): 10.0.0.0-10.255.255.255   
Branch1_A_FGT(root)(Interim)# get router info routing-table details 10.0.4.0/24   
Routing table for VRF $= 0$ Routing entry for 10.0.4.0/24 Known via "bgp",distance 200,metric 0,best Last update 00:18:24 ago \* vrf 0 172.31.0.66, tag 1 priority 1 (recursive via H1_T11 tunnel 172.31.1.1),tagmatch (recursive via H1_T22 tunnel   
172.31.1.5)，tag-match 

b. On spoke-2: 

# diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(4 H1_T11): state(alive), packet-loss $(0.000\%)$ , latency(0.256), jitter(0.019), mos (4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi (1999996), sla_map $= 0x1$ Seq(5 H1_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.208), jitter(0.007), mos (4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi (1999996), sla_map $= 0x1$ Branch2_FGT(root)(Interim)# get router info routing-table details 10.0.3.0/24   
Routing table for VRF $= 0$ Routing entry for 10.0.3.0/24 Known via "bgp", distance 200, metric 0, best Last update 00:20:22 ago \* vrf 0 172.31.0.65, tag 1 priority 1 (recursive via H1_T11 tunnel 172.31.1.1), tagmatch (recursive via H1_T22 tunnel 172.31.1.5), tag-match 

2. Initiate a ping from PC1 to PC2 to match SLA load-balance service 1 on Spoke-1. This initiates the shortcut path negotiations. 

Instead of triggering all four possible shortcuts on all four overlay paths: 

l local H1_T11 -- remote H1_T11 

l local H1_T11 -- remote H1_T22 

l local H1_T22 -- remote H1_T11 

l local H1_T22 -- remote H1_T22 

Only one shortcut is triggered on the distinct underlay path between two spokes: 

l local port1 -- remote port1 

On spoke-1: 

A bigger gid value (33554434) is assigned to the shortcut, resulting in this path being the preferred for service rule 1. 

Branch1_A_FGT(root) (Interim)# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x24200$ use-shortcut-sla use-shortcut Tie break:cfg Shortcut priority:3 Gen(7),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0):src(1->65535):dst(1->65535),Mode(sla hash-mode=roundrobin) Member sub interface(3): 3: seq_num(4),interface(H1_T11): 1:H1_T11_0(56) Members(3): 1:Seq_num(4 H1_T11_0 overlay), alive, sla(0x1),gid(33554434), num of pass(1), selected 2:Seq_num(5 H1_T22 overlay), alive, sla(0x1),gid(2), num of pass(1), selected 3:Seq_num(4 H1_T11 overlay), alive, sla(0x1),gid(2), num of pass(1), selected Src address(1): 10.0.0.0-10.255.255.255 

```txt
Dst address(1): 10.0.0.0-10.255.255.255 
```

This diagnostic command shows that only one path is calculated to avoid multiple duplicate paths. 

```txt
Branch1_A_FGT(root) (Interim)# diagnose sys sdwan advpn-session  
Session head(Branch2_FGT-0-overlay:1)  
(1) Service ID(1), last access(233927), remote health check info(2)  
Selected path: local(H1_T11, port1) gw: 172.31.3.1 remote IP: 172.31.3.101(172.31.0.66)  
remote gw-name: H1_T11, status: up  
Remote information:  
1: latency: 0.261667 jitter: 0.023933 pktloss: 0.000000 mos: 4.404241 sla: 0x1 cost: 0 remote gw: H1_T11 transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996  
ipv4: 172.31.3.101(172.31.0.66) ipv6::(42:cfc:ec43:9cb8:90a3:82e0:7f00:0)  
2: latency: 0.210367 jitter: 0.012100 pktloss: 0.000000 mos: 4.404278 sla: 0x1 cost: 0 remote gw: H1_T22 transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996  
ipv4: 172.31.3.101(172.31.0.66) ipv6::(7f00:0:78a5:82e0:7f00:0:78a5:82e0) 
```

Finally, health check on the new shortcut indicates the health is good. 

Branch1_A_FGT (root) (Interim)# diagnose sys sdwan health-check Health Check(HUB): Seq(4 H1_T11): state(alive), packet-loss $(0.000\%)$ , latency(0.236), jitter(0.012), mos(4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996), sla map $= 0\times 1$ Seq(4 H1_T11_0): state(alive), packet-loss $(0.000\%)$ , latency(0.268), jitter(0.010), mos(4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla map $= 0\times 1$ Seq(5 H1_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.206), jitter(0.007), mos(4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996), sla map $= 0\times 1$ 

The following sniffer trace shows the switch from parent to shortcut. 

```csv
Branch1_A_FGT(root) (Interim)# diagnose sniffer packet any 'host 10.0.4.2' 4 interfaces=[any]  
filters=[host 10.0.4.2]  
2.436550 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
2.436993 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
2.438112 H1_T11 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
2.438276 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
3.438446 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
3.438529 H1_T11_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request  
3.439346 H1_T11_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
3.439393 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply  
4.439533 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request  
4.439745 H1_T11_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request 
```

The following debug-flow trace shows the change from matching the H1_T11 tunnel initially to matching the H1_T11_0 shortcut tunnel once the shortcut was established. 

```txt
Branch1_A_FGT(root) (Interim)# 
```

```txt
id=65308 trace_id=1 func=print_pkt_detail line=6143 msg="vd-root:0 received a packet(prot=1, 10.0.3.2:7609->10.0.4.2:2048) tun_id=0.0.0.0 from port4. type=8, code=0, id=7609, seq=1."  
id=65308 trace_id=1 func=init_ip_session_common line=6354 msg="allocate a new session-00000336"  
id=65308 trace_id=1 func=rpdb_srv_MATCH_input line=1182 msg="Match policy routing  
id=2130706433: to 10.0.4.2 via ifindex-44"  
id=65308 trace_id=1 func=vf_ip-route_input_common line=2615 msg="find a route: flag=04000000  
gw-172.31.1.1 via H1_T11"  
id=65308 trace_id=1 func\_iprope_tree_check line=528 msg="gnum-100004, use int hash, slot=28,  
len=4"  
id=65308 trace_id=1 func=fw_forward_handler line=1003 msg="Allowed by Policy-1:"  
id=65308 trace_id=1 func=ip_session confirming_final line=3209 msg="npu_state=0x1041000, hook=4"  
id=65308 trace_id=1 func=ids_receive line=464 msg="send to ips"  
id=65308 trace_id=1 func=ipsedev-hard_start_xmit line=669 msg="enter IPSec interface H1_T11,  
tun_id=0.0.0.0"  
id=65308 trace_id=1 func\_do_ipsecdev-hard_start_xmit line=229 msg="output to IPSec tunnel H1_  
T11, tun_id=172.31.1.1, vrf 0"  
id=65308 trace_id=1 func=esp_output4 line=870 msg="IPsec encrypt/auth"  
id=65308 trace_id=1 func=ipse_output_finish line=667 msg="send to 172.31.3.2 via intf-port1"  
id=65308 trace_id=2 func=print_pkt_detail line=6143 msg="vd-root:0 received a packet(proto=1,  
10.0.3.2:7609->10.0.4.2:2048) tun_id=0.0.0.0 from port4. type=8, code=0, id=7609, seq=2."  
id=65308 trace_id=2 func=resolve_ip_tuple_fast line=6251 msg="Find an existing session, id-  
00000336, original direction"  
id=65308 trace_id=2 func=rpdb_srv_MATCH_input line=1182 msg="Match policy routing  
id=2130706433: to 10.0.4.2 via ifindex-61"  
id=65308 trace_id=2 func=vf_ipRoute_input_common line=2615 msg="find a route: flag=04000000  
gw-172.31.3.101 via H1_T11_0"  
id=65308 trace_id=2 func\_iprope_tree_check line=528 msg="gnum-100004, use int hash, slot=28,  
len=4"  
id=65308 trace_id=2 func=ip_session_core_in line=6853 msg="dir-0, tun_id=172.31.1.1"  
id=65308 trace_id=2 func=ipsedev-hard_start_xmit line=669 msg="enter IPSec interface H1_T11_  
O, tun_id=172.31.1.1"  
id=65308 trace_id=2 func\_do_ipsecdev-hard_start_xmit line=229 msg="output to IPSec tunnel H1_  
T11_0, tun_id=172.31.3.101, vrf 0"  
id=65308 trace_id=2 func esp_output4 line=870 msg="IPsec encrypt/auth"  
id=65308 trace_id=2 func=ipse_output_finish line=667 msg="send to 172.31.3.2 via intf-port1" 
```

# Self-healing and application protection

In order to remediate network connectivity problems, SD-WAN proactively measures network conditions such as latency, jitter, and packet loss on WAN links and use these metrics to adjust traffic according to the application service-level agreements (SLAs). This is often referred to as SLA-based path steering and is discussed in SD-WAN rules on page 1022. 

In the same way that applications are evaluated against their specific SLAs, SD-WAN overlay members can be evaluated to determine whether they are healthy or not using SLAs of their own. This enables the SD-WAN to leverage BGP to signal to other nodes in the SD-WAN network that one or more of their members is unhealthy, or out-of-SLA. The nodes can then use this SLA status to prioritize IKE and BGP routes, favoring those that meet performance thresholds (within SLA). This real-time health signaling across nodes improves link visibility, which is especially critical in hub-and-spoke topologies with many connections. By 

offloading the SLA reporting task to spokes, the processing load on hubs is reduced, allowing for increased efficiency and scaling. 

In some situations, there may be no healthy (or in-SLA) links for SD-WAN to direct traffic over. In this case, FortiGate has advanced techniques, such as forward error correction (FEC) and packet duplication, to boost resilience when multiple paths fail. This preserves the user experience and provides business continuity when there would be an outage otherwise. 

This section contains the following topics: 

l Embedded SD-WAN SLA priorities in ICMP probes on page 1309 

l Map SD-WAN member priorities to BGP MED attribute when spoke advertises routes using iBGP to hub on page 1321 

l Adaptive Forward Error Correction on page 1329 

l Duplicate packets based on SD-WAN rules on page 1334 

l Duplicate packets on other zone members on page 1336 

# Embedded SD-WAN SLA priorities in ICMP probes

In SD-WAN hub-and-spoke topologies, each spoke can embed an SLA priority (priority-in-sla and priority-out-sla) in ICMP probes and send them to the hub. The hub can use the received SLA priorities from each spoke to manage route priority for hub-to-spoke traffic. By offloading the evaluation of the spoke and hub routes to each spoke, the processing is spread amongst many FortiGates, instead of all on the hub. 

The priority-in-sla and priority-out-sla settings can be customized for each member of a spoke, allowing different members to have different values when in or out of SLA. This is particularly useful when a spoke has underlays of different types and uses. For example, a spoke that has a broadband connection and an LTE connection will typically prefer to send traffic across the broadband underlay when both are in SLA. 

Spoke-initiated speed tests can also use the embedded information. When configured, a spoke will continually embed an out-of SLA priority into ICMP probes on the overlay during a speed test. The hub will use the received out-of SLA priority information to manage route priorities and detour hub-to-spoke user traffic to other tunnels. This is to ensure that the speed test is not affected by any traffic for the duration of the test. 

# Examples

The SD-WAN topology with ADVPN and BGP neighbor on loopback is used for the following two examples: 

l Example 1: Embedded priority configuration on page 1310 

Example 2: Speed test rerouting based on embedded SLA priorities on page 1317 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/f1e180933b188f36b23a893d2efb83b81eb6e010705142e718ba0ad78a0cb382.jpg)


# Example 1: Embedded priority configuration

In this example, a health check named hub is configured to embed its measured health status. When the health check is in SLA, the spoke sends an in-SLA priority of 10. When it is out of SLA, the spoke sends an out-of-SLA priority of 100. As there are two link-cost-factor thresholds (latency: 100, packet-loss: 50), the spoke sends in-SLA only if both factors are satisfied. 

# To configure the example:

1. Configure SD-WAN and BGP on Spoke_1: 

a. Configure SD-WAN: 

```txt
config system sdwan  
set status enable  
config zone  
edit "overlay"  
next  
end  
config members  
edit 4  
set interface "H1_T11"  
set zone "overlay"  
set source 172.31.0.65  
set priority 10  
set priority-in-sla 10  
set priority-out-sla 20  
next  
edit 5 
```

```txt
set interface "H1_T22" set zone "overlay" set source 172.31.0.65 set priority 10 set priority-in-sla 15 set priority-out-sla 25 next end config health-check edit"HUB" set embed-measured-health enable set sla-id-redistribute 1 set members 4 5 config sla edit 1 set link-cost-factor latency set latency-threshold 50 next end next end 
```

b. Configure BGP: 

```txt
config router bgp  
set as 65001  
set router-id 172.31.0.65  
...  
config neighbor  
edit "172.31.0.1"  
...  
set remote-as 65001  
set update-source "Loopback0"  
next  
end  
config network  
edit 1  
set prefix 10.0.3.0 255.255.255.0  
next  
end  
... 
```

c. View the health-check settings: 

```txt
# diagnose sys sdwan health-check  
Health Check(HUB):  
Seq(4 H1_T11): state(alive), packet-loss(0.000%) latency(0.230), jitter(0.040), mos (4.404), bandwidth-up(999998), bandwidth-dw(999996), bandwidth-bi(1999994) sla_map=0x1  
Seq(5 H1_T22): state(alive), packet-loss(0.000%) latency(0.188), jitter(0.007), mos (4.404), bandwidth-up(999998), bandwidth-dw(999996), bandwidth-bi(1999994) sla_map=0x1 
```

2. Configure SD-WAN and BGP on Spoke_2: 

a. Configure SD-WAN: 

```txt
config system sdwan  
set status enable  
config zone  
edit "overlay"  
next  
end  
config members  
edit 4  
set interface "H1_T11"  
set zone "overlay"  
set source 172.31.0.65  
set priority 10  
set priority-in-sla 30  
set priority-out-sla 40  
next  
edit 5  
set interface "H1_T22"  
set zone "overlay"  
set source 172.31.0.65  
set priority 10  
set priority-in-sla 35  
set priority-out-sla 45  
next  
end  
config health-check  
edit "HUB"  
set embed-measured-health enable  
set sla-id-redistribute 1  
set members 4 5  
config sla  
edit 1  
set link-cost-factor latency  
set latency-threshold 70  
next  
end  
next  
end 
```

b. Configure BGP: 

```txt
config router bgp  
set as 65001  
set router-id 172.31.0.65  
...  
config neighbor  
edit "172.31.0.1"  
...  
set remote-as 65001 
```

```txt
setupdate-source"Loopback0" next end config network edit1 setprefix10.0.4.0255.255.255.0 next end ... end 
```

c. View the health-check settings: 

```python
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%) latency(0.230), jitter(0.040), mos(4.404), bandwidth-up(999998), bandwidth-dw(999996), bandwidth-bi(1999994) sla_map=0x1
Seq(5 H1_T22): state(alive), packet-loss(0.000%) latency(0.188), jitter(0.007), mos(4.404), bandwidth-up(999998), bandwidth-dw(999996), bandwidth-bi(1999994) sla_map=0x1 
```

3. Configure SD-WAN and BGP on the Hub: 

a. Configure SD-WAN: 

```txt
config system sdwan  
set status enable  
config zone  
edit "overlay"  
next  
end  
config members  
edit 1  
set interface "EDGE_T1"  
set zone "overlay"  
next  
edit 2  
set interface "EDGE_T2"  
set zone "overlay"  
next  
end  
config health-check  
edit "Remote_HC"  
set detect-mode remote  
set sha-id-redistribute 1  
set members 1 2  
config sha  
edit 1  
set link-cost-factor remote  
next  
end  
next  
end 
```

In mixed deployments where some spokes may not send the SLA priority and only send SLA status (such as SLA-in or SLA-out), the hub can be configured to set default in-SLA and out-SLA values for routes. The following bold lines could added to the hub configuration: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/f1635a0ad9289e01ff75519872f10fbae548034fd174731e49b525bcc4b893b6.jpg)


```txt
config sla edit 1 set link-cost-factor remote set link-cost-factor-default latency set priority-in-sla 11 set priority-out-sla 101 next   
end 
```


b. Configure BGP:


```txt
config router bgp  
set as 65001  
set router-id 172.31.0.1  
set recursive-inherit-priority enable  
...  
config neighbor-group  
edit "EDGE"  
set remote-as 65001  
set update-source "Loopback0"  
set route-reflector-client enable  
next  
end  
config neighbor-range  
edit 1  
set prefix 172.31.0.64 255.255.255.192  
set neighbor-group "EDGE"  
next  
end  
... 
```


c. View the health-check settings:


The following example shows: 

l rmt_ver $^ { \cdot = 2 }$ indicates that SLA information, SLA status, and overlay priority have been received. 

l rmt_sla $=$ out indicates that received SLA status is out of SLA. 

l rmt_sla=in indicates that received SLA status is in SLA. 

l rmt_prio indicates the received overlay priority value. 

l EDGE_T1_0 is to H1_T11 on Spoke_1, and EDGE_T1_1 is to H1_T11 on Spoke_2. 

l EDGE_T2_1 is to H1_T22 on Spoke_1, and EDGE_T1_0 is to H1_T22 on Spoke_2. 

```txt
diagnose sys sdwan health-check remote Remote Health Check:Remote_HC(1) Passive remote statistics of EDGE_T1(46): 
```

```python
EDGE_T1_0(10.0.0.20): timestamp=06-12 14:04:29, src=172.31.0.65, latency=0.247, jitter=0.028, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_prio=10  
EDGE_T1_1(172.31.0.66): timestamp=06-12 14:04:30, src=172.31.0.66, latency=0.246, jitter=0.031, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_prio=30  
Remote Health Check: Remote_HC(2)  
Passive remote statistics of EDGE_T2(47):  
EDGE_T2_0(10.0.0.15): timestamp=06-12 14:04:30, src=172.31.0.66, latency=0.191, jitter=0.008, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_prio=35  
EDGE_T2_1(172.31.0.65): timestamp=06-12 14:04:29, src=172.31.0.65, latency=0.201, jitter=0.008, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_prio=15 
```

4. After the spokes' overlay priorities are embedded in ICMP probes and transported to the hub, view the routing tables on the hub. 

The hub sets overlay priorities on IKE routes over EDGE_T1 and EDGE_T2. Meanwhile, recursively resolved BGP routes inherit the priorities from those IKE routes. 

a. On the hub, get the static routing table: 

```txt
get router info routing-table static   
Routing table for VRF=0   
S 172.31.0.65/32 [15/0] via EDGE_T1 tunnel 10.0.0.20, [10/0] [15/0] via EDGE_T2 tunnel 172.31.0.65, [15/0] S 172.31.0.66/32 [15/0] via EDGE_T1 tunnel 172.31.0.66, [30/0] [15/0] via EDGE_T2 tunnel 10.0.0.15, [35/0] 
```

b. On the hub, get the BGP routing table: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 10.0.3.0/24 [200/0] via 172.31.0.65 (recursive via EDGE_T1 tunnel 10.0.0.20 [10]),   
01:15:46 (recursive via EDGE_T2 tunnel 172.31.0.65   
[15]), 01:15:46, [1/0]   
B 10.0.4.0/24 [200/0] via 172.31.0.66 (recursive via EDGE_T1 tunnel 172.31.0.66   
[30]), 01:13:46 (recursive via EDGE_T2 tunnel 10.0.0.15 [35]),   
01:13:46, [1/0] 

5. Change the latency on Spoke_1 and Spoke_2, and view the results. 

a. On Spoke_1, increase H1_T11's latency to 60 to make it out of SLA. 

b. On Spoke_2, increase H1_T11's latency to 80 to make it out of SLA. 

c. On Spoke_1, run a health check: 

```txt
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%) latency(60.247), jitter(0.036), mos(4.373), bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995) ssl_map=0x0 
```

Seq(5 H1_T22): state(alive), packet-loss(0.000%) latency(0.218), jitter(0.016), mos (4.404), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996) sla_map=0x 

d. On Spoke_2, run a health check: 

```txt
# diagnose sys sdwan health-check  
Health Check(HUB):  
Seq(4 H1_T11): state(alive), packet-loss(0.000%) latency(80.217), jitter(0.022), mos (4.361), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996) sla_map=0x0  
Seq(5 H1_T22): state(alive), packet-loss(0.000%) latency(0.202), jitter(0.016), mos (4.404), bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995) sla_map=0x1 
```

6. After the hub receives the updated overlay priorities, run a health check on the hub and view the routing tables. 

The hub has updated the route priorities. 

a. Run a health check: 

# diagnose sys sdwan health-check remote   
Remote Health Check: Remote_HC(1) Passive remote statistics of EDGE_T1(46): EDGE_T1_0(10.0.0.20): timestamp=06-12 14:19:26, src=172.31.0.65, latency=60.249, jitter $= 0.031$ , pktloss $= 0.000\%$ , mos $= 4.373$ , SLA id $= 1$ (remote), rmt_ver $= 2$ , rmt_sla $\equiv$ out, rmt_ prio $= 20$ EDGE_T1_1(172.31.0.66): timestamp $= 06 - 12$ 14:19:26, src $= 172.31.0.66$ , latency $= 80.222$ jitter $= 0.021$ , pktloss $= 0.000\%$ , mos $= 4.361$ , SLA id $= 1$ (remote), rmt_ver $= 2$ , rmt_sla $\equiv$ out, rmt_ prio $= 40$ Remote Health Check: Remote_HC(2) Passive remote statistics of EDGE_T2(47): EDGE_T2_0(10.0.0.15): timestamp $= 06 - 12$ 14:19:26, src $= 172.31.0.66$ , latency $= 0.205$ jitter $= 0.011$ , pktloss $= 0.000\%$ , mos $= 4.404$ , SLA id $= 1$ (pass), rmt_ver $= 2$ , rmt_sla $\equiv$ in, rmt_ prio $= 35$ EDGE_T2_1(172.31.0.65): timestamp $= 06 - 12$ 14:19:26, src $= 172.31.0.65$ , latency $= 0.215$ jitter $= 0.009$ , pktloss $= 0.000\%$ , mos $= 4.404$ , SLA id $= 1$ (pass), rmt_ver $= 2$ , rmt_sla $\equiv$ in, rmt_ prio $= 15$ 

b. View the static routing table: 

For EDGE_T1, the priority changed from 10 to 20 and from 30 to 40 because it is out of SLA. 

```txt
get router info routing-table static   
Routing table for VRF=0   
S 172.31.0.65/32 [15/0] via EDGE_T2 tunnel 172.31.0.65, [15/0] [15/0] via EDGE_T1 tunnel 10.0.0.20, [20/0]   
S 172.31.0.66/32 [15/0] via EDGE_T2 tunnel 10.0.0.15, [35/0] [15/0] via EDGE_T1 tunnel 172.31.0.66, [40/0] 
```

c. View the BGP routing table: 

l For 10.0.3.0/24, EDGE_T2 is preferred. Priority for EDGE_T1 changed from 10 to 20. 

l For 10.0.4.0/24, EDGE_T2 is preferred. Priority for EDGE_T1 changed from 30 to 40. 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B 10.0.3.0/24 [200/0] via 172.31.0.65 (recursive via EDGE_T2 tunnel 172.31.0.65 [15]), 00:07:28 (recursive via EDGE_T1 tunnel 10.0.0.20 [20]), 00:07:28, [1/0]   
B 10.0.4.0/24 [200/0] via 172.31.0.66 (recursive via EDGE_T2 tunnel 10.0.0.15 [35]), 00:07:28 (recursive via EDGE_T1 tunnel 172.31.0.66 [40]), 00:07:28, [1/0] 

# Example 2: Speed test rerouting based on embedded SLA priorities

When spoke-initiated speed tests are enabled for this configuration, the out-of SLA priority is used by the hub to choose other routes during the speed test. 

# To configure speed tests:

1. On the hub, enable speed tests and allow them on the underlays and overlays. 

a. Enable speed tests: 

```txt
config system global set speedtest-server enable set speedtestd-ctrl-port 6000 set speedtestd-server-port 7000 end 
```

b. Allow speed tests on the underlays: 

```txt
config system interface edit "port1" set allowaccess ping speed-test next edit "port2" set allowaccess ping speed-test next end 
```

c. Allow speed tests on the overlay, and specify a shaping profile: 

Update the interface to use measured values reported by the speed test for in and out bandwidth. 

```txt
config system interface edit "EDGE_T1" set allowaccess ping speed-test set type tunnel set egress-shaping-profile "profile_1" set outbandwidth-source measured 
```

```tcl
set inbandwidth-source measured   
...   
set interface "port1"   
next   
edit "EDGE_T2"   
...   
set allowaccess ping speed-test   
set type tunnel   
set egress-shaping-profile "profile_1"   
set outbandwidth-source measured   
set inbandwidth-source measured   
...   
set interface "port2"   
next   
end 
```

d. View the shaping profile: 

```txt
config firewallshaping-profile edit"profile_1" set default-class-id 2 config shaping-entries edit 1 set class-id 2 set priority low set guaranteed-bandwidth-percentage 10 set maximum-bandwidth-percentage 10 next edit 2 set class-id 3 set priority medium set guaranteed-bandwidth-percentage 30 set maximum-bandwidth-percentage 40 next edit 3 set class-id 4 set guaranteed-bandwidth-percentage 20 set maximum-bandwidth-percentage 50 next end next end 
```

2. On Spoke_1, schedule speed tests: 

```txt
config system speed-test-schedule edit "H1_T11" set mode TCP set schedules "speed-test" set dynamic-server enable set ctrl-port 6000 
```

```txt
set server-port 7000   
next   
edit "H1_T22" set mode UDP set schedules "speed-test" set dynamic-server enable set ctrl-port 6000 set server-port 7000   
next   
end 
```

Before starting the speed test on Spoke_1, route priorities are based on the received overlay priorities on both H1_T11 and H1_T22 

```txt
HUB(root)(Interim)# get router info routing-table bgp   
Routing table for VRF=0   
B 10.0.3.0/24 [200/0] via 172.31.0.65 (recursive via EDGE_T1 tunnel 10.0.0.20 [10]),   
00:11:56 (recursive via EDGE_T2 tunnel 172.31.0.65 [15]),   
00:11:56, [1/0] 
```

While the speed test is running on H1_T11 of Spoke_1, Spoke_1 will constantly embed out-of SLA overlay priority into probes on H1_T11 and send them to the hub. Then the Hub updates route priorities accordingly and detours hub-to-spoke traffic to H1_T22 to avoid the impact on speed test of H1_T11. EDGE_T2 is preferred, and the EDGE_T1 priority changed from 10 to 20. 

HUB(root)(Interim)# get router info routing-table bgp   
Routing table for VRF $= 0$ Routing table for VRF $= 0$ B 10.0.3.0/24 [200/0] via 172.31.0.65 (recursive via EDGE_T2 tunnel 172.31.0.65 [15]),   
00:03:49 (recursive via EDGE_T1 tunnel 10.0.0.20 [20]),   
00:03:49, [1/0] 

During the speed test on H1_T22 of Spoke_1, Spoke_1 constantly embeds out-of SLA overlay priority into probes on H1_T22 and sends them to the hub. Then the Hub updates route priorities accordingly and detours hub-to-spoke traffic to H1_T11 to avoid the impact on speed test of H1_T22. EDGE_T1 is preferred, and the EDGE_T2 priority changed from 15 to 25. 

```txt
HUB(root) (Interim)# get router info routing-table bgp   
Routing table for VRF=0   
B 10.0.3.0/24 [200/0] via 172.31.0.65 (recursive via EDGE_T1 tunnel 10.0.0.20 [10]),   
00:04:06 (recursive via EDGE_T2 tunnel   
172.31.0.65 [25]), 00:04:06, [1/0] 
```

Once speed test completes, the results are applied on child tunnels as egress-shaping-profile on the hub. 

```txt
HUB(root) (Interim)# diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=EDGE_T1_0 ver=2 serial=22 172.31.1.1:0->172.31.3.1:0 nexthop=172.31.1.2 tun_id=10.0.0.20 tun_id6=:10.0.0.31 status=up dst_mtu=1500 weight=1 
```

dec: spi=9932cb6a esp=aes-gcm key=36   
0819373cc74d0eb2dae8ac559519b756010fb42d2453b1c046429f8aad4d7dcbb507b990 ah=NULL key $\coloneqq 0$ enc: spi=dea67361 esp=aes-gcm key=36   
c2ac45b9c1144d6728b5a7a542d1a35c86d018af35f6f61888dc39f771dc4820e2a40ff ah=NULL key $=$ 0   
dec:pkts/bytes $= 0 / 0$ ,enc:pkts/bytes $= 3789 / 517724$ npu_flag $\equiv 03$ npu_rgwy $= 172.31.3.1$ npu_lgwy $= 172.31.1.1$ npu_sclid $= 26$ dec_npuid $= 1$ enc_npuid $= 1$ npu_ isaidx $= 719$ npu_osaidx $= 39$ egress traffic control: bandwidth=711495(kbps) lock_hit $\equiv 0$ default_class $\equiv 2$ n.active_class $\equiv 3$ class-id=2 allocated-bandwidth=71149(kbps) guaranteed-bandwidth=71149(kbps) max-bandwidth=71149(kbps) current-bandwidth $\equiv 1$ (kbps) priority $=$ lowforwarded_bytes $= 82K$ dropped_packets $= 0$ dropped_bytes $= 0$ class-id=3 allocated-bandwidth=284597(kbps) guaranteed-bandwidth=213448(kbps) max-bandwidth=284597(kbps) current-bandwidth $\equiv 0$ (kbps) priority $=$ mediumforwarded_bytes $= 0$ dropped_packets $= 0$ dropped_bytes $= 0$ class-id=4 allocated-bandwidth=355747(kbps) guaranteed-bandwidth $\equiv 142298$ (kbps) max-bandwidth=355747(kbps) current-bandwidth $\equiv 0$ (kbps) priority $=$ highforwarded_bytes $= 0$ dropped_packets $= 0$ dropped_bytes $= 0$ 

```txt
name=EDGE_T2_1 ver=2 serial=1c 172.31.1.5:0->172.31.3.5:0 nexthop=172.31.1.6 tun_id=172.31.0.65  
tun_id6=:10.0.0.25 status=up dst_mtu=1500 weight=1  
dec: spi=9932cb69 esp=aes-gcm key=36  
01842dbbe1fe98fc6503b491c0768a844d815074950589b48db8a9a00c7505e73a96dc84  
ah=null key=0  
enc: spi=dea67360 esp=aes-gcm key=36  
c2e4cb1065325de7970d6f8edb3cac8829a33420ff79acddd6DCF4012e4614dd92d7b16b  
ah=null key=0  
dec:pkts/bytes=0/0, enc:pkts/bytes=3518/499252  
npu_flag=03 npu_rgwy=172.31.3.5 npu_lgwy=172.31.1.5 npu_solid=27 dec_npuid=1 enc_npuid=1 npu_isaidx=718 npu_osaidx=40  
egress traffic control:  
bandwidth=374876(kbps) lock_hit=0 default_class=2 n.active_class=3  
class-id=2 allocated-bandwidth=37487(kbps) guaranteed-bandwidth=37487(kbps)  
max-bandwidth=37487(kbps) current-bandwidth=2(kbps)  
priority=low forwarded_bytes=78K  
dropped_packets=0 dropped_bytes=0  
class-id=3 allocated-bandwidth=149950(kbps) guaranteed-bandwidth=112462(kbps)  
max-bandwidth=149950(kbps) current-bandwidth=0(kbps)  
priority=medium forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0  
class-id=4 allocated-bandwidth=187438(kbps) guaranteed-bandwidth=74975(kbps)  
max-bandwidth=187438(kbps) current-bandwidth=0(kbps)  
priority=high forwarded_bytes=0  
dropped_packets=0 dropped_bytes=0 
```

# Map SD-WAN member priorities to BGP MED attribute when spoke advertises routes using iBGP to hub

When a spoke advertises routes using iBGP to a hub, SD-WAN member priorities are mapped into the BGP multiple exit discriminator (MED) attribute using the following CLI commands: 

```txt
config system sdwan   
config neighbor edit <bgp-peer-IP> set member num_1> ... num_n> set route-metric {preferable | priority} set health-check <health-check-name> next end   
end 
```

<table><tr><td>Option</td><td>Description</td></tr><tr><td>preferable</td><td>Select neighbor based on its HC to match BGP preferable/unpreferable route_map.</td></tr><tr><td>priority</td><td>Select neighbor based on its members&#x27; priority-in-sla/priority-out-sla value.</td></tr></table>

Routes to prefixes behind spokes are advertised by the SD-WAN hub to eBGP peers on an external network. The relative values of the BGP MED attribute for each hub are used to indicate to eBGP peers the more preferred paths, that is, the preferred hub used to route to spoke prefixes. 

# Example

This example includes one spoke and two hubs: 

l The spoke has two overlays to Hub-1 and Hub-2 respectively. 

l BGP neighbors between the spoke and hubs are over loopback IP addresses 

l SD-WAN is configured on the spoke. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/7321edf5097d7c1fbf1843655df4e4befc2b51ae8411e81f3c49e4d23efa3475.jpg)


# To configure and test the example:

# 1. Configure Hub-1:

The Hub-2 configuration is identical except for the router-id, which reflects the different loopback IP address. 

a. Configure SD-WAN: 

```tcl
config system sdwan  
set status enable  
config zone  
edit "overlay"  
next  
end  
config members  
edit 1  
set interface "EDGE_T1"  
set zone "overlay"  
next  
edit 2  
set interface "EDGE_T2"  
set zone "overlay"  
next  
end  
config health-check  
edit "Remote_HC"  
set detect-mode remote  
set sha-id-redistribute 1  
set members 1 2  
config sha  
edit 1 
```

```txt
set link-cost-factor remote set priority-in-sla 100 set priority-out-sla 200 next end next end end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/12ad97256736ba8a4857f4bd703ed1f4c3a47c35f7777fc5a52e31914e471e48.jpg)


The priority-[in|out]-sla settings are used if a spoke does not send a priority. This is used in legacy configurations where spokes only send in or out for the SLA status. 

b. Configure BGP: 

```txt
config router bgp  
set as 65001  
set router-id 172.31.0.1 //172.31.0.2 for Hub-2  
set recursive-inherit-priority enable  
...  
config neighbor-group  
edit "EDGE"  
set remote-as 65001  
set update-source "Loopback0"  
set route-reflector-client enable  
next  
end  
config neighbor-range  
edit 1  
set prefix 172.31.0.64 255.255.255.192  
set neighbor-group "EDGE"  
next  
end  
... 
```

2. Configure the spoke: 

a. Configure SD-WAN: 

```txt
config system sdwan  
set status enable  
config zone  
edit "overlay"  
next  
end  
config members  
edit 4  
set interface "H1_T11"  
set zone "overlay"  
set source 172.31.0.65  
set priority-in-sla 50 
```

```tcl
set priority-out-sla 100   
next   
edit 5 set interface "H1_T22" set zone "overlay" set source 172.31.0.65 set priority-in-sla 70 set priority-out-sla 120   
next edit 7 set interface "H2_T11" set zone "overlay" set source 172.31.0.65 set priority-in-sla 60 set priority-out-sla 110   
next edit 8 set interface "H2_T22" set zone "overlay" set source 172.31.0.65 set priority-in-sla 80 set priority-out-sla 130   
next   
end   
config health-check   
edit "HUB" set server "172.31.100.100" set embed-measured-health enable set sla-id-redistribute 1 set sla-fail-log-period 10 set sla-pass-log-period 10 set members 4 5 7 8 config sla edit 1 set link-cost-factor latency set latency-threshold 100 next end   
next   
end   
config neighbor edit "172.31.0.1" set member 4 5 set route-metric priority set health-check "HUB"   
next edit "172.31.0.2" set member 7 8 set route-metric priority set health-check "HUB"   
next 
```

```txt
end end 
```


b. Configure BGP:


```txt
config router bgp  
set as 65001  
set router-id 172.31.0.65  
...  
config neighbor  
edit "172.31.0.1"  
......  
set remote-as 65001  
set update-source "Loopback0"  
next  
edit "172.31.0.2"  
...  
set remote-as 65001  
set update-source "Loopback0"  
next  
end  
config network  
edit 1  
set prefix 10.0.3.0 255.255.255.0  
next  
end  
... 
```

The routes with MEDs are advertised to a router on the external network that establishes a BGP neighbor relationship with Hub-1 and Hub-2. When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to the hub with the lower MED. 


3. All overlays are in SLA:


Spoke # diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(4 H1_T11): state(alive), packet-loss $(0.000\%)$ , latency(0.225), jitter(0.035), mos(4.404),   
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map $= 0x1$ Seq(5 H1_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.203), jitter(0.016), mos(4.404),   
bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map $= 0x1$ Seq(7 H2_T11): state(alive), packet-loss $(0.000\%)$ , latency(0.260), jitter(0.035), mos(4.404),   
bandwidth-up(999997), bandwidth-dw(999997), bandwidth-bi(1999994), sla_map $= 0x1$ Seq(8 H2_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.201), jitter(0.018), mos(4.404),   
bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map $= 0x1$ 

When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to Hub-1 with lower MED 50 over Hub-2 with higher MED 60. 

a. Check Hub-1 metric from the external network router: 

```txt
External_Network_Router # get router info bgp neighbors 172.31.0.1 advertised-routes VRF 0 BGP table version is 31, local router ID is 172.31.0.65 
```

Status codes: s suppressed, d damped, h history, * valid, > best, i - internal Origin codes: i - IGP, e - EGP, ? - incomplete 

Network *>i10.0.3.0/24 

Next Hop 172.31.0.65 

50 

LocPrf Weight RouteTag Path 100 32768 0 i <-/-> 

Total number of prefixes 1 

b. Check Hub-2 metric from the external network router: 

External_Network_Router # get router info bgp neighbors 172.31.0.2 advertised-routes VRF 0 BGP table version is 31, local router ID is 172.31.0.65 Status codes: s suppressed, d damped, h history, * valid, > best, i - internal Origin codes: i - IGP, e - EGP, ? - incomplete 

Network *>i10.0.3.0/24 

Next Hop 172.31.0.65 

Metric 60 

LocPrf Weight RouteTag Path 100 32768 0 i <-/-> 

Total number of prefixes 1 

4. Verify that the metric updates when a link becomes out of SLA. 

When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to Hub-2 with lower MED 60 over Hub-1 with higher MED 70. 

# diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(120.225), jitter(0.037), mos(4.338),   
bandwidth-up(999997), bandwidth-dw(999996), bandwidth-bi(1999993), sla_map $\coloneqq$ 0x0   
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(0.203), jitter(0.015), mos(4.404),   
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map $\coloneqq$ 0x1   
Seq(7 H2_T11): state(alive), packet-loss(0.000%), latency(0.249), jitter(0.026), mos(4.404),   
bandwidth-up(999998), bandwidth-dw(999996), bandwidth-bi(1999994), sla_map $\coloneqq$ 0x1   
Seq(8 H2_T22): state(alive), packet-loss(0.000%), latency(0.205), jitter(0.018), mos(4.404),   
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map $\coloneqq$ 0x1 

a. Check Hub-1 metric from the external network router: 

External_Network_Router # get router info bgp neighbors 172.31.0.1 advertised-routes VRF 0 BGP table version is 31, local router ID is 172.31.0.65 Status codes: s suppressed, d damped, h history, * valid, > best, i - internal Origin codes: i - IGP, e - EGP, ? - incomplete 

Network *>i10.0.3.0/24 

Next Hop 172.31.0.65 

Met 70 

LocPrf Weight RouteTag Path 100 32768 0 i <-/-> 

Total number of prefixes 1 

b. Check Hub-2 metric from the external network router: 

External_Network_Router # get router info bgp neighbors 172.31.0.2 advertised-routes VRF 0 BGP table version is 31, local router ID is 172.31.0.65 Status codes: s suppressed, d damped, h history, * valid, > best, i - internal 

Origin codes: i - IGP, e - EGP, ? - incomplete 

Network *>i10.0.3.0/24 

Next Hop 172.31.0.65 

Met 60 

LocPrf Weight RouteTag Path 100 32768 0 i <-/-> 

Total number of prefixes 1 

5. H1_T11 and H2_T11 are out of SLA. 

When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to Hub-1 with lower MED 70 over Hub-2 with higher MED 80. 

Spoke # diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(4 H1_T11): state(alive), packet-loss $(0.000\%)$ , latency(120.194), jitter(0.011), mos(4.338), bandwidth-up(999997), bandwidth-dw(999997), bandwidth-bi(1999994), sla_map $= 0x0$ Seq(5 H1_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.191), jitter(0.008), mos(4.404), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map $= 0\times 1$ Seq(7 H2_T11): state(alive), packet-loss $(0.000\%)$ , latency(120.235), jitter(0.029), mos(4.338), bandwidth-up(999997), bandwidth-dw(999997), bandwidth-bi(1999994), sla_map $= 0\times 0$ Seq(8 H2_T22): state(alive), packet-loss $(0.000\%)$ , latency(0.215), jitter(0.016), mos(4.404), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map $= 0\times 1$ 

a. Check Hub-1 metric from the external network router: 

```txt
External_Network_Router # get router info bgp neighbors 172.31.0.1 advertised-routes  
VRF 0 BGP table version is 31, local router ID is 172.31.0.65  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal  
Origin codes: i - IGP, e - EGP, ? - incomplete 
```

Network *>i10.0.3.0/24 

Next Hop 172.31.0.65 

Met 70 

LocPrf Weight RouteTag Path 100 32768 0 i <-/-> 

Total number of prefixes 1 

b. Check Hub-2 metric from the external network router: 

```txt
External_Network_Router # get router info bgp neighbors 172.31.0.2 advertised-routes VRF 0 BGP table version is 31, local router ID is 172.31.0.65 Status codes: s suppressed, d damped, h history, * valid, > best, i - internal Origin codes: i - IGP, e - EGP, ? - incomplete 
```

Network *>i10.0.3.0/24 

Next Hop 172.31.0.65 

Met 80 

LocPrf Weight RouteTag Path 100 32768 0 i <-/-> 

Total number of prefixes 1 

6. H1_T11, H2_T11, and H1_T22 are out of SLA. 

When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to Hub-2 with lower MED 80 over Hub-1 with higher MED 100. 

```txt
Spoke # diagnose sys sdwan health-check Health Check(HUB): 
```

```txt
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(120.199), jitter(0.016), mos(4.338), bandwidth-up(999997), bandwidth-dw(999996), bandwidth-bi(1999993), sla_map=0x0  
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(120.190), jitter(0.012), mos(4.338), bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map=0x0  
Seq(7 H2_T11): state(alive), packet-loss(0.000%), latency(120.251), jitter(0.022), mos(4.338), bandwidth-up(999997), bandwidth-dw(999996), bandwidth-bi(1999993), sla_map=0x0  
Seq(8 H2_T22): state(alive), packet-loss(0.000%), latency(0.211), jitter(0.014), mos(4.404), bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map=0x1 
```

a. Check Hub-1 metric from the external network router: 

```txt
External_Network_Router # get router info bgp neighbors 172.31.0.1 advertised-routes  
VRF 0 BGP table version is 31, local router ID is 172.31.0.65  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal  
Origin codes: i - IGP, e - EGP, ? - incomplete 
```

Network Next Hop Metric LocPrf Weight RouteTag Path $^{*}$ i10.0.3.0/24 172.31.0.65 100 100 32768 0 i <-/->  
Total number of prefixes 1 

b. Check Hub-2 metric from the external network router: 

```txt
External_Network_Router # get router info bgp neighbors 172.31.0.2 advertised-routes  
VRF 0 BGP table version is 31, local router ID is 172.31.0.65  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal  
Origin codes: i - IGP, e - EGP, ? - incomplete 
```

Network Next Hop Metric LocPrf Weight RouteTag Path $^{*}$ i10.0.3.0/24 172.31.0.65 80 100 32768 0 i <-/->  
Total number of prefixes 1 

7. All of the overlays are out of SLA. 

When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to Hub-1 with lower MED 100 over Hub-2 with higher MED 110. 

Spoke # diagnose sys sdwan health-check   
Health Check(HUB):   
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(120.201), jitter(0.013), mos(4.338),   
bandwidth-up(999997), bandwidth-dw(999997), bandwidth-bi(1999994), sla_map $\coloneqq$ 0x0   
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(120.187), jitter(0.008), mos(4.338),   
bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map $\coloneqq$ 0x0   
Seq(7 H2_T11): state(alive), packet-loss(0.000%), latency(120.251), jitter(0.023), mos(4.338),   
bandwidth-up(999997), bandwidth-dw(999997), bandwidth-bi(1999994), sla_map $\coloneqq$ 0x0   
Seq(8 H2_T22): state(alive), packet-loss(0.000%), latency(120.194), jitter(0.010), mos(4.338),   
bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map $\coloneqq$ 0x0 

a. Check Hub-1 metric from the external network router: 

```txt
External_Network_Router # get router info bgp neighbors 172.31.0.1 advertised-routes VRF 0 BGP table version is 31, local router ID is 172.31.0.65 
```

Status codes: s suppressed, d damped, h history, * valid, > best, i - internal Origin codes: i - IGP, e - EGP, ? - incomplete 

Network *>i10.0.3.0/24 

Next Hop 172.31.0.65 

Metric 100 

LocPrf Weight RouteTag Path 100 32768 0 i <-/-> 

Total number of prefixes 1 

b. Check Hub-2 metric from the external network router: 

External_Network_Router # get router info bgp neighbors 172.31.0.2 advertised-routes VRF 0 BGP table version is 31, local router ID is 172.31.0.65 Status codes: s suppressed, d damped, h history, * valid, > best, i - internal Origin codes: i - IGP, e - EGP, ? - incomplete 

Network *>i10.0.3.0/24 

Next Hop 172.31.0.65 

Metric 110 

LocPrf Weight RouteTag Path 100 32768 0 i <-/-> 

Total number of prefixes 1 

# Adaptive Forward Error Correction

Forward Error Correction (FEC) is used to control and correct errors in data transmission by sending redundant data across the VPN in anticipation of dropped packets occurring during transit. The mechanism sends out x number of redundant packets for every y number of base packets. 

Adaptive FEC considers link conditions and dynamically adjusts the FEC packet ratio: 

l The FEC base and redundant packet relationship is dynamically adjusted based on changes to the network SLA metrics defined in the SD-WAN SLA health checks. For example, when there is no or low packet loss in the network, FEC can work on a low redundant level sending only one redundant packet for every 10 base packets. As packet loss increases, the number of redundant packets sent can rise accordingly. 

l FEC can be applied only to streams that are sensitive to packet loss. For Example, policies that allow the UDP based VoIP protocol can enable FEC, while TCP based traffic policies do not. This reduces unnecessary bandwidth consumption by FEC. 

l Because FEC does not support NPU offloading, the ability to specify streams and policies that do not require FEC allows those traffic to be offloaded. This means that not all traffic suffers a performance impact. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/8af19afe5fcb2532e298f9805eb1fb5e8c77ab1a60e731a060c3ad68c73991cd.jpg)


NPU offload and anti-replay should not be used at the same time when FEC is enabled. 

In this example, an IPsec tunnel is configured between two FortiGates that have FEC enabled and supporting configuration to protect traffic that egresses FortiGate A and ingresses FortiGate B. The tunnel is an SD-WAN zone, and an SLA health-check is used to monitor the quality of the VPN overlay. The intention is to apply FEC to UDP traffic that is passing through the VPN overlay, while allowing all other traffic to pass through without FEC. An FEC profile is configured to adaptively increase redundant levels if the link quality exceeds a $10 \%$ packet loss threshold, or the bandwidth exceeds 950 Mbps. 

The DMZ interface and IPsec tunnel vd1-p1 are SD-WAN members. FEC is enabled on vd1-p1, and healthcheck works on vd1-p1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/bf84d65e30560170430d12827622e9e00e80bfb26d45287f7358c41b3c26faa6.jpg)


# To configure the FortiGates:

1. On FortiGate A, enable FEC for egress traffic and NPU offloading on the IPsec tunnel vd1-p1: 

```txt
config vpn ipsec phase1-interface edit "vd1-p1" set npu-offload enable set fec-egress enable next end 
```

2. On FortiGate B, enable FEC for ingress traffic and NPU offloading on the IPsec tunnel vd1-p1: 

```txt
config vpn ipsec phase1-interface edit "vd1-p1" set npu-offload enable set fec-ingress enable next end 
```

3. On FortiGate A, configure SD-WAN: 

The VPN overlay member (vd1-p1) must be included in the health-check and configured as the higher priority member in the SD-WAN rule. 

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
set members 2  
config sla 
```

```txt
edit 1   
next   
end   
next   
end   
config service   
edit 1   
set name "1"   
set dst "all"   
set src "172.16.205.0"   
set priority-members 2 1   
next   
end   
end 
```

4. On FortiGate A, create a policy to specify performing FEC on UDP traffic, and a policy for other traffic: 

```tcl
config firewall policy  
edit 1  
set srcintf "port5"  
set dstintf "virtual-wan-link"  
set action accept  
set srcaddr "172.16.205.0"  
set dstaddr "all"  
set schedule "always"  
set service "ALL_UID"  
set fec enable  
next  
edit 2  
set srcintf "any"  
set dstintf "any"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
next  
end 
```

5. On FortiGate A, configure FEC mapping to bind network SLA metrics and FEC base and redundant packets: 

```txt
config vpn ipsec fec edit "m1" config mappings edit 1 set base 8 set redundant 2 set packet-loss-threshold 10 next edit 2 set base 9 
```

```txt
set redundant 3 set bandwidth-up-threshold 950000 next end next end 
```

The mappings are matched from top to bottom: packet loss greater than $10 \%$ with eight base and two redundant packets, and then uploading bandwidth greater than 950 Mbps with nine base and three redundant packets. 

6. On FortiGate A, apply the FEC mappings on vd1-p1: 

```txt
config vpn ipsec phase1-interface edit "vd1-p1" set fec-health-check "1" set fec-mapping-profile "m1" set fec-base 10 set fec-redundant 1 next end 
```

The FEC base and redundant values are used when the link quality has not exceeded the limits specified in the FEC profile mapping. If fec-codec is set to xor the base and redundant packet values will not be updated. 

# To verify the results:

1. Send TCP and UDP traffic from PC1 to PC2, then check the sessions on FortiGate A: 

```ini
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=12 expire=3587 timeout=3600 flags=00000000  
socketype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty npu  
statistic(bytes/packets/allow_err): org=112/2/1 reply=112/2/1 tuples=2  
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0  
origin->sink: org pre->post, reply pre->post dev=15->102/102->15 gwy=172.16.209.2/172.16.205.11  
hook=pre dir=org act=noop 172.16.205.11:39176->10.1.100.22:5001(0.0.0.0:0)  
hook=post dir=reply act=noop 10.1.100.22:5001->172.16.205.11:39176(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=2 pol_uuididx=719 auth_info=0 chk_client_info=0 vd=0  
serial=00020f7a tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=2 sdwan_service_id=1  
rpdb_link_id=ff000001 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x5000c00  
npu info: flag=0x82/0x81, offload=8/8, ips_offload=0/0, epid=249/74, ipid=74/86, vlan=0x0000/0x0000  
vlifid=74/249, vtag_in=0x0000/0x0001 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=5/5 
```

```txt
session info: proto=17 proto_state=00 duration=0 expire=180 timeout=0 flags=00000000 socktype=0 sockport=0 av_idx=0 use=4 origin-shaper= reply-shaper= per_ip_shaper= class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255 state=may_dirty fec statistic(bytes/packets/allow_err): org=100366/67/1 reply=0/0/0 tuples=2 tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0 origin->sink: org pre->post, reply pre->post dev=15->102/102->15 gwy=172.16.209.2/0.0.0.0 hook=pre dir=org act=noop 172.16.205.11:49052->10.1.100.22:5001(0.0.0.0:0) hook=post dir-reply act=noop 10.1.100.22:5001->172.16.205.11:49052(0.0.0.0:0) misc=0 policy_id=1 pol_uuididx=593 auth_info=0 chk_client_info=0 vd=0 serial=000210fa tos=ff/ff app_list=0 app=0 url_cat=0 sdwan_mbr_seq=2 sdwan_service_id=1 rpdb_link_id=ff000001 rpdb_svc_id=0 ngfwid=n/a npu_state=0x5040000 no_ofld_reason: non-npu-intf 
```

Non-FEC protected TCP traffic is offloaded, while FEC protected UDP traffic is not offloaded 

2. On FortiGate A, check the health-check result and the corresponding FEC base and redundant packets: 

```txt
# diagnose sys sdwan health-check  
Health Check(1):  
Seq(2 vd1-p1): state(alive), packet-loss(0.000%) latency(0.168), jitter(0.021), bandwidth-up (999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1 
```

Because bandwidth-up is more than 950000kbps, base and redundant are set to 9 and 3: 

diagnose vpn tunnel fec vd1-p1   
egress: enabled $= 1$ base $= 9$ redundant $= 3$ codec $= 0$ timeout $= 10(\mathrm{ms})$ encode $= 6621$ encode_timeout $= 6621$ encode_fail $= 0$ tx_data $= 6880$ tx parity $= 18601$ ingress: enabled $= 0$ timeout $= 0(\mathrm{ms})$ fasm_cnt $= 0$ fasm_full $= 0$ ipsec_fec_chk_fail $= 0$ complete $= 0$ rx_data $= 0$ rx parity $= 0$ recover $= 0$ recover_timeout $= 0$ recover_fail $= 0$ rx $= 0$ rx_fail $= 0$ 

3. Make packet loss more than $10 \%$ , then check the health-check result and the corresponding FEC base and redundant packets again on FortiGate A: 

```python
# diagnose sys sdwan health-check
Health Check(1):
Seq(2 vd1-p1): state(alive), packet-loss(15.000%) latency(0.168), jitter(0.017), bandwidth-up (999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0 
```

Because packet loss is more than $10 \%$ , entry one in FEC mapping is first matched, and base and redundant are set to 8 and 2: 

diagnose vpn tunnel fec vd1-p1   
egress: enabled $= 1$ base $= 8$ redundant $= 2$ codec $= 0$ timeout $= 10(\mathrm{ms})$ encode $= 6670$ encode_timeout $= 6670$ encode_fail $= 0$ tx_data $= 6976$ tx_parity $= 18748$ ingress: enabled $= 0$ timeout $= 0(\mathrm{ms})$ fasm_cnt $= 0$ fasm_full $= 0$ ipsec FEC_chk_fail $= 0$ complete $= 0$ rx_data $= 0$ rx_parity $= 0$ recover $= 0$ recover_timeout $= 0$ recover_fail $= 0$ rx $= 0$ rx_fail $= 0$ 

# Duplicate packets based on SD-WAN rules

SD-WAN duplication rules can specify SD-WAN service rules to trigger packet duplication. This allows the duplication to occur based on an SD-WAN rule instead of the source, destination, and service parameters in the duplication rule. 

1. Packets can be forced to duplicate to all members of the same SD-WAN zone. See Duplicate packets on other zone members on page 1336 for details. 

For example, in Spoke 1 set packet-duplication to force so that when a client sends a packet to the server, it is duplicated to all members of the same zone as long as its health check is alive. If a members health check is dead, then the member is removed from the SD-WAN duplication zone. 

2. Packets can be duplicated to other members of the SD-WAN zone on-demand only when the condition of the link is not good enough. 

Set packet-duplication to on-demand. If sla-match-service is disabled, when all the SLAs of the member exceed threshold (sla_map $= 0$ ), the packet is duplicated. But when the SLAs are within threshold (sla_map! $\mathtt { \Lambda } = 0$ ), the packet is not duplicated. 

If sla-match-service is enabled, then only the SLA health checks and targets used in the service rule need to exceed threshold in order to trigger packet duplication. 

3. Packets can be duplicated to all members of the same SD-WAN zone when the traffic matches one or more regular SD-WAN service rules. 

The following example shows the third type of packet duplication. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/a363fbe5face1be8a95f3dbad848f0180f78a79c0a871039d6c77d261d9360ef.jpg)


In this example, SD-WAN is configured with three members: vpn1, vpn2, and vpn3. Service rule 1 controls all traffic from 10.100.20.0/24 to 172.16.100.0/24 using member 1. 

To send a duplicate of the traffic that matches service rule 1 using member 2, members 1 and 2 are added to the same SD-WAN zone, and a duplication rule is configured with service-id set to 1. 

# To send a duplicate of the traffic that matches service rule 1 using member 2:

```tcl
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
edit "zone2"  
next  
end  
config members  
edit 1  
set interface "vpn1"  
next  
edit 2  
set interface "vpn2"  
next  
edit 3  
set interface "vpn3"  
set zone "zone2"  
next  
end  
config service  
edit 1  
set dst "172.16.100.0"  
set src "10.100.20.0" 
```

```txt
setpriority-members 1   
next   
end   
config duplication   
edit 1   
set service-id 1   
set packet-duplication force   
next   
end   
end 
```

# Duplicate packets on other zone members

When duplication rules are used, packets are duplicated on other good links within the SD-WAN zone and de-duplicated on the destination FortiGate. Use force mode to force duplication on other links within the SD-WAN zone, or use on-demand mode to trigger duplication only when SLA fails on the selected member. 

The duplication rule is configured in the CLI by using the config duplication command. The following options can be configured: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>srcaddr</td><td>Source address or address group names.</td></tr><tr><td>dstaddr</td><td>Destination address or address group names.</td></tr><tr><td>srcaddr6</td><td>Source IPv6 address or IPv6 address group names.</td></tr><tr><td>dstaddr6</td><td>Destination IPv6 address or IPv6 address group names.</td></tr><tr><td>srcintf</td><td>Incoming (ingress) interfaces or zones.</td></tr><tr><td>dstintf</td><td>Outgoing (egress) interfaces or zones.</td></tr><tr><td>service</td><td>Service and service group names.</td></tr><tr><td>packet-duplication</td><td>Configure packet duplication method.
· disable: Disable packet duplication (default).
· force: Duplicate packets across all interface members of the SD-WAN zone.
· on-demand: Duplicate packets across all interface members of the SD-WAN zone based on the link quality.</td></tr><tr><td>packet-de-duplication</td><td>Enable/disable discarding of packets that have been duplicated (default = disable).</td></tr></table>

# Additional settings under config system sdwan

The duplication-max-num <integer> option under config system sdwan is the maximum number of interface members that a packet is duplicated on in the SD-WAN zone (2 - 4, default $= 2$ ). If this value is set to 3, the original packet plus two more copies are created. If there are three member interfaces in the SD-WAN zone and the duplication-max-num is set to 2, the packet duplication follows the configuration order, so the packets are duplicated on the second member. 

The duplication-max-discrepancy <latency> option under config system sdwan is configured to be 250ms by default and accepts a value from 250-1000ms. This latency setting defines the interval in which a duplicate packet received will be dropped when packet-de-duplication is enabled. It is recommended to keep this value at 250ms to minimize the packets cached in memory. However, if the discrepancy in latency between members is high, such as when one transport is through a satellite link, then this value can be adjusted upwards. 

# Example

The packet duplication feature works best in a spoke-spoke or hub-and-spoke topology. In this example, a hub-and-spoke ADVPN topology is used. Before shortcuts are established, Hub 1 forwards the duplicate packets from Spoke 1 to Spoke 2. Once shortcuts are established, Hub 1 is transparent, and duplicate packets are exchanged directly between the spokes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/864e7cfa904260d20d2a72c10b0e42276ce8e315b55aea987708e2895ad6369a.jpg)


# To configure packet duplication between Spoke 1 and Spoke 2:

# 1. Configure Spoke 1:

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
edit "sdwanzone_v4"  
next  
end  
config members  
edit 1  
set interface "t1"  
set zone "sdwanzone_v4"  
next 
```

```txt
edit 4 set interface "t21" set zone "sdwanzone_v4" next edit 2 set interface "t2" set zone "sdwanzone_v4" next end config health-check edit "h1" set server "10.34.1.1" set interval 1000 set failtime 10 set members 1 2 config sla edit 1 set packetloss-threshold 40 next end next end config duplication edit 1 set srcaddr "all" set dstaddr "all" set srcintf "port1" set dstintf "sdwanzone_v4" set service "ALL" set packet-duplication force set packet-de-duplication enable next end end 
```

2. Configure Spoke 2 with similar settings. 

# Routing

The following topics provide instructions on SD-WAN advanced routing: 

l Routing overview on page 1339 

l Dynamic BGP on loopback dual hub example on page 1340 

l Add ADVPN to dynamic BGP on loopback example on page 1345 

l Advanced BGP settings on page 1346 

l Using BGP tags with SD-WAN rules on page 1346 

l BGP multiple path support on page 1350 

l Controlling traffic with BGP route mapping and service rules on page 1352 

l Applying BGP route-map to multiple BGP neighbors on page 1360 

l Using multiple members per SD-WAN neighbor configuration on page 1366 

# Routing overview

In a conventional (non-SD-WAN) design, routing oversees the steering of traffic. It is, therefore, the responsibility of routing to select the best path out of all available options. While different routing techniques to steer traffic are compatible with Fortinet’s SD-WAN implementation, it is recommended to use the SD-WAN intelligence to select the best path to steer traffic. This is the purpose of SD-WAN, as it accounts for various types of link and application qualities, like the health of each path and the type of applications, before steering traffic towards an SD-WAN member. 

In the case of direct internet access on a single site, it is recommended to implement ECMP (Equal cost multi-path) routes over all available paths, and allow SD-WAN rules to then specify the traffic steering. For more information about ECMP, see Equal cost multi-path on page 542. 

In multi-site Hub and Spoke SD-WAN deployments, routes over your SD-WAN overlay network can be learned several ways. Static routing is supported; however, most routing implementations will leverage dynamic routing to ensure their network scales and can respond to changes in the environment. BGP is recommended to exchange routes between all sites over the overlays. When utilizing BGP for dynamic routing, several options for BGP peering are available. 

# BGP per overlay

This is the traditional way of sharing routes between all SD-WAN nodes. BGP per overlay builds an iBGP session using each end of the tunnel as a peer. This reduces the complexity of the deployment but results in a large number of iBGP sessions and routing table updates on the hub device(s). This method of routing is still supported, however it is not recommended. 

# BGP on loopback

In the BGP on loopback design, every Spoke establishes a single iBGP session towards the hub(s). This single iBGP session is terminated on the loopback interface, which uniquely identifies each SD-WAN node (Hub and Spokes). The Spoke advertises its LAN prefix(es) over this single iBGP session per Hub. This method of routing reduces the load on the Hub(s) and is required for ADVPN 2.0. 

# Dynamic BGP versus route reflection

Starting from FOS 7.4, a new method to exchange routes directly between a pair of Spokes by dynamically building a BGP session between them over an ADVPN shortcut was added. This new mechanism is called “Dynamic BGP”. While the Hubs learn all the Spoke routes, they no longer have to re-advertise them to other Spokes, meaning BGP Route Reflection (RR) on the Hubs is no longer required. 

<table><tr><td>Routing method</td><td>BGP per overlay</td><td>BGP on loopback</td></tr><tr><td>BGP add-path</td><td>Required</td><td>No</td></tr><tr><td>Route exchange method</td><td>Route Reflector or Dynamic BGP</td><td>Route Reflector or Dynamic BGP</td></tr><tr><td>Main advantage</td><td>Simplicity</td><td>Reduced routing table
ADVPN 2.0 support</td></tr><tr><td>Main limitations</td><td>Limited scalability
Does not work with ADVPN 2.0</td><td>None</td></tr></table>

# Dynamic BGP on loopback dual hub example

This example shows how to configure SD-WAN for a dual hub topology using dynamic BGP on loopback. The steps assume the spoke and hub FortiGates have configured LAN & WAN interfaces and default routing in place. 

The FortiGates will require further SD-WAN configuration relevant to your business, such as SD-WAN rules for various applications, and firewall policies to permit and deny traffic as required. Similarly, security profiles are not discussed but should be implemented in accordance to the business’s security requirements. 

Note that both hubs share the same IP address for HUB-Lo. This is one of the benefits of BGP on loopback. 

# Spoke

# To configure the spoke:

1. Configure the Loopback interface to be used for BGP peering. 

```txt
config system interface  
edit "Branch-Lo"  
set vdom "root"  
set ip 172.16.0.1 255.255.255.255  
set allowaccess ping  
set type loopback  
next  
end 
```

2. Configure a unique location ID. 

```txt
config system settings set location-id 172.16.0.1 end 
```

3. Configure IKE to inject a static route to reach the loopback on all phase1-interfaces toward the hubs. Note, additional VPN configuration required. See Site-to-site VPN. 

```txt
config vpn ipsec phase1-interface edit HUB1_VPN1 
```

```batch
set exchange-ip-addr4 172.16.0.1  
next  
edit HUB1_VPN2  
set exchange-ip-addr4 172.16.0.1  
next  
edit HUB2_VPN1  
set exchange-ip-addr4 172.16.0.1  
next  
edit HUB2_VPN2  
set exchange-ip-addr4 172.16.0.1  
next  
end 
```


4. Configure BGP:


```txt
config router bgp  
set as 65000  
set router-id 172.16.0.1  
set ibgp-multipath enable  
set recursive next-hop enable  
set graceful_restart enable  
config neighbor  
edit 172.16.255.250  
set soft-reconfiguration enable  
set capability-graceful_restart enable  
set advertisement-interval 1  
set interface " Branch-Lo"  
set update-source " Branch-Lo"  
set connect-timer 1  
set remote-as 65000  
next  
edit 172.16.255.252  
set soft-reconfiguration enable  
set capability-graceful_restart enable  
set advertisement-interval 1  
set interface " Branch-Lo"  
set update-source " Branch-Lo"  
set connect-timer 1  
set remote-as 65000  
next  
end  
config network  
edit 1  
set prefix 10.1.1.0/24  
next  
end  
end 
```

5. Configure SD-WAN members to utilize the loopback as the source for health checks. Extra configuration provided to define SD-WAN interfaces referenced in later steps. This is required as the VPN tunnel interfaces do not have IP addresses assigned. 

```txt
config system sdwan  
config zone edit "virtual-wan-link" next edit "WAN1" next edit "WAN2" next edit "HUB1" next edit "HUB2" next end  
config members edit 1 set interface "port1" set zone "WAN1" next edit 2 set interface "port2" set zone "WAN2" next edit 3 set interface "HUB1-VPN1" set zone "HUB1" set source 172.16.0.1 next edit 4 set interface "HUB1-VPN2" set zone "HUB1" set source 172.16.0.1 next edit 5 set interface "HUB2-VPN1" set zone "HUB2" set source 172.16.0.1 next edit 6 set interface "HUB2-VPN2" set zone "HUB2" set source 172.16.0.1 next end 
```

6. Configure a firewall policy to permit health check probes. 

```txt
edit 4 set name "Health Check Access" set srcintf "Branch-Lo" set dstintf "HUB1" "HUB2" set action accept 
```

```tcl
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "PING BGP"  
next 
```

# Hub

# To configure the hub:

1. 1. Configure the Loopback interfaces to be used for BGP peering and health checks. 

```tcl
edit "HUB-Lo"  
set vdom "root"  
set ip 172.16.255.251 255.255.255.255  
set allowaccess ping  
set type loopback  
next  
edit "BGP-Lo"  
set vdom "root"  
set ip 172.16.255.252 255.255.255.255  
set allowaccess ping  
set type loopback  
next 
```

2. Configure a unique location ID. 

```txt
config system settings set location-id 172.16.255.252 end 
```

3. Configure IKE to inject a static route to reach the loopback on all phase1-interfaces toward the spokes. 

```txt
config vpn ipsec phase1-interface edit VPN1 set exchange-ip-addr4 172.16.255.252 next edit VPN2 set exchange-ip-addr4 172.16.255.252 next end 
```

4. Configure BGP: 

```tcl
config router bgp  
set as 65000  
set router-id 172.16.0.1  
set ibgp-multipath enable  
set recursive next-hop enable  
set graceful_restart enable  
config neighbor group  
edit "EDGE" 
```

```batch
set soft-reconfiguration enable set capability-graceful_restart enable set advertisement-interval 1 set next-hop-self enable set interface "BGP-Lo" set update-source "BGP-Lo" set remote-as 65000 next end config neighbor-range edit 1 set prefix 172.16.0.0 255.255.224.0 set neighbor-group "DYN_BRANCH" next end config network edit 1 set prefix 172.16.0.0 255.255.0.0 set route-map "LOCAL Region" next edit 10 set prefix 10.1.0.0 255.255.0.0 next end end 
```

5. Configure VPN tunnels to be SD-WAN members: 

```txt
config system sdwan  
set status enable  
config zone  
edit "OVERLAYS"  
next  
end  
config members  
edit 1  
set interface "VPN1"  
set zone "OVERLAYS"  
next  
edit 2  
set interface "VPN2"  
set zone "OVERLAYS"  
next  
end  
end 
```

6. Configure a firewall policy to permit health check probes and BGP peering. 

```txt
config firewall policy edit4 setname"HealthCheckAccess" setsrcintf"VPN1" "VPN2" 
```

```txt
set.dstif"HUB-Lo"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule"always"  
set service"ALL"  
next  
edit 5  
set name"Peering"  
set srcintf"VPN1" "VPN2"  
set dstintf"BGP-Lo"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule"always"  
set service"PING" "BGP"  
next  
end 
```

# Add ADVPN to dynamic BGP on loopback example

# Spoke

# To configure the spoke:

1. 1. Define a health check for spoke to hub. Example settings provided for SLA metrics. 

```tcl
config system sdwan  
config health-check  
edit "HUB_HC"  
set server "172.16.255.251"  
set update-cascade-interface disable  
set update-static-route disable  
set sla-fail-log-period 10  
set sla-pass-log-period 10  
set members 3 4 5 6  
config ssl  
edit 1  
set latency-threshold 255  
set jitter-threshold 55  
set packetloss-threshold 1  
next  
end  
next 
```

2. Enable ADVPN 2.0 on the HUB SD-WAN Zones and assign the HUB_HC health-check. 

```tcl
config system sdwan  
config zone  
edit "HUB1"  
set advpn-select enable  
set advpn-health-check "HUB_HC"  
next  
edit "HUB2"  
set advpn-select enable  
set advpn-health-check "HUB_HC"  
next  
end  
end 
```

# Advanced BGP settings

This section includes the following topics about advanced BGP settings: 

l Using BGP tags with SD-WAN rules on page 1346 

l BGP multiple path support on page 1350 

l Controlling traffic with BGP route mapping and service rules on page 1352 

l Applying BGP route-map to multiple BGP neighbors on page 1360 

l Using multiple members per SD-WAN neighbor configuration on page 1366 

l Allow SD-WAN hubs to suppress BGP routes when all links to a spoke are down New on page 1372 

# Using BGP tags with SD-WAN rules

SD-WAN rules can use Border Gateway Protocol (BGP) learned routes as dynamic destinations. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/a344f242f20d5dec6b259bb61a729eab04b1c40ed9702f01153c70d6499bc174.jpg)


In this example, a customer has two ISP connections, wan1 and wan2. wan1 is used primarily for direct access to internet applications, and wan2 is used primarily for traffic to the customer's data center. 

The customer could create an SD-WAN rule using the data center's IP address range as the destination to force that traffic to use wan2, but the data center's IP range is not static. Instead, a BGP tag can be used. 

For this example, wan2's BGP neighbor advertises the data center's network range with a community number of 30:5. 

This example assumes that SD-WAN is enabled on the FortiGate, wan1 and wan2 are added as SD-WAN members in the virtual-wan-link SD-WAN zone, and a policy and static route have been created. See SD-WAN quick start on page 958 for details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/342b908ae61d60e8a2a1fe6eb754ebae416830223d5f39fc8574c00fbb6c3d8b.jpg)


FortiOS supports IPv4 and IPv6 route tags. 

# To configure BGP tags with SD-WAN rules:

1. Configure the community list: 

```txt
config router community-list edit "30:5" config rule edit 1 set action permit set match "30:5" next end next end 
```

2. Configure the route map: 

```txt
config router route-map  
edit "comm1"  
config rule  
edit 1  
set match-community "30:5"  
set set-route-tag 15  
next  
end  
next 
```

3. Configure BGP: 

```txt
config router bgp  
set as xxxxxx  
set router-id xxxx  
config neighbor  
edit "10.100.20.2"  
set soft-reconfiguration enable  
set remote-as xxxxxx  
set route-map-in "comm1"  
next  
end  
end 
```

4. Configure the route tag address object: 

```txt
config firewall address edit"DataCenter-route_tag_15" set type route-tag 
```

```txt
set route-tag 15 next end 
```

5. Configure a firewall policy: 

```txt
config firewall policy  
edit 1  
set name "1"  
set srcintf "dmz"  
set dstintf "virtual-wan-link"  
set srcaddr "all"  
set dstaddr "DataCenter-route_tag_15"  
set action accept  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
end 
```

6. Edit the SD-WAN configuration: 

```txt
config system sdwan  
set status enable  
config members  
edit 1  
    set interface "wan1"  
    set gateway 172.16.20.2  
next  
edit 2  
    set interface "wan2"  
next  
end  
config service  
edit 1  
    set name "DataCenter"  
    set mode manual  
    set priority-members 2  
    set dst "数据中心 routetrigger_15"  
next  
end  
end
```

# Troubleshooting BGP tags with SD-WAN rules

# Check the network community

Use the get router info bgp network command to check the network community: 

get router info bgp network BGP table version is 5, local router ID is 1.1.1.1 Status codes: s suppressed, d damped, h history, \* valid, $>$ best, i - internal, 

S Stale   
Origin codes: i - IGP, e - EGP, ? - incomplete   
Network Next Hop Metric LocPrf Weight RouteTag Path $\text{串} > 0.0.0.0 / 0$ 10.100.1.5 32768 0 ? $\text{串} > 1.1.1.1 / 32$ 0.0.0.0 32768 0 ? $\text{串} > 10.1.100.0 / 24$ 172.16.203.2 32768 0 ? $\text{串} > 10.100.1.0 / 30$ 0.0.0.0 32768 0 ? $\text{串} > 10.100.1.4 / 30$ 0.0.0.0 32768 0 ? $\text{串} > 10.100.1.248 / 29$ 0.0.0.0 32768 0 ? $\text{串} > 10.100.10.0 / 24$ 10.100.1.5 202 10000 15 20 e $\text{串} > 172.16.200.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.16.200.200 / 32$ $0.0.0.0$ 32768 0 ? $\text{串} > 172.16.201.0 / 24$ 172.16.200.4 32768 0 ? $\text{串} > 172.16.203.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.16.204.0 / 24$ 172.16.200.4 32768 0 ? $\text{串} > 172.16.205.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.16.206.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.16.207.1 / 32$ 0.0.0.0 32768 0 ? $\text{串} > 172.16.207.2 / 32$ 0.0.0.0 32768 0 ? $\text{串} > 172.16.212.1 / 32$ 0.0.0.0 32768 0 ? $\text{串} > 172.16.212.2 / 32$ 0.0.0.0 32768 0 ? $\text{串} > 172.17.200.200 / 32$ $0.0.0.0$ 32768 0 ? $\text{串} > 172.27.1.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.27.2.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.27.5.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.27.6.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.27.7.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.27.8.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.29.1.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 172.29.2.0 / 24$ 0.0.0.0 32768 0 ? $\text{串} > 192.$ .168\.1\.O O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\.O\. 

# Check dynamic BGP addresses used in policy routes

Use the diagnose firewall proute list command to check dynamic BGP addresses used in policy routes: 

# diagnose firewall proute list 

list route policy info(vf=root): 

id=4278779905 vwl_service $^ { = 1 }$ (DataCenter) flags $\mathtt { \Pi } = \mathtt { \partial } \mathtt { \partial } \times \mathtt { \partial } \mathtt { \partial }$ tos ${ \tt = } 0 \times 0 \theta$ tos_mask ${ \tt = } 0 \times 0 \theta$ protocol ${ \tt = } \theta$ sport=0:65535 

iif ${ \tt = } \theta$ dport $^ { = 1 }$ -65535 oif ${ \tt - 1 6 }$ 

source wildcard(1): 0.0.0.0/0.0.0.0 

destination wildcard(1): 10.100.11.0/255.255.255.0 

# BGP multiple path support

BGP supports multiple paths, allowing an ADVPN to advertise multiple paths. This allows BGP to extend and keep additional network paths according to RFC 7911. 

In this example, Spoke1 and Spoke2 each have four VPN tunnels that are connected to the Hub with ADVPN. The Spoke-Hub has established four BGP neighbors on all four tunnels. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/f9403b1eb747517630d8f0c3e1b639d7a8d9347d9f0c120086e0cdab43055022.jpg)


Spoke 1 and Spoke 2 can learn four different routes from each other. 

# To configure the hub:

config router bgp 

set as 65505 

set router-id 11.11.11.11 

set ibgp-multipath enable 

set additional-path enable 

set additional-path-select 4 

config neighbor-group 

edit "gr1" 

set capability-default-originate enable 

set remote-as 65505 

set additional-path both 

set adv-additional-path 4 

```batch
set route-reflector-client enable next end config neighbor-range edit 1 set prefix 10.10.0.0 255.255.0.0 set neighbor-group "gr1" next end config network edit 12 set prefix 11.11.11.11 255.255.255.255 next end end 
```


To configure a spoke:


```txt
config router bgp  
set as 65505  
set router-id 2.2.2.2  
set ibgp-multipath enable  
set additional-path enable  
set additional-path-select 4  
config neighbor  
edit "10.10.100.254"  
    set soft-reconfiguration enable  
    set remote-as 65505  
    set additional-path both  
    set adv-additional-path 4  
next  
edit "10.10.200.254"  
    set soft-reconfiguration enable  
    set remote-as 65505  
    set additional-path both  
    set adv-additional-path 4  
next  
edit "10.10.203.254"  
    set soft-reconfiguration enable  
    set remote-as 65505  
    set additional-path both  
    set adv-additional-path 4  
next  
edit "10.10.204.254"  
    set soft-reconfiguration enable  
    set remote-as 65505  
    set additional-path both  
    set adv-additional-path 4  
next  
end  
config network  
edit 3 
```

```batch
set prefix 22.1.1.0 255.255.255.0 next end end 
```


To view the BGP routing table on a spoke:


```txt
Spoke1 # get router info routing-table bgp  
Routing table for VRF=0  
B* 0.0.0.0/0 [200/0] via 10.10.200.254, vd2-2, 03:57:26  
[200/0] via 10.10.203.254, vd2-3, 03:57:26  
[200/0] via 10.10.204.254, vd2-4, 03:57:26  
[200/0] via 10.10.100.254, vd2-1, 03:57:26  
B 1.1.1.1/32 [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 03:57:51  
[200/0] via 11.1.1.1 (recursive via 12.1.1.1), 03:57:51  
[200/0] via 11.1.1.1 (recursive via 12.1.1.1), 03:57:51  
B 11.11.11.1/32 [200/0] via 10.10.200.254, vd2-2, 03:57:51  
[200/0] via 10.10.203.254, vd2-3, 03:57:51  
[200/0] via 10.10.204.254, vd2-4, 03:57:51  
[200/0] via 10.10.100.254, vd2-1, 03:57:51  
B 33.1.1.0/24 [200/0] via 10.10.204.3, vd2-4, 03:57:26  
[200/0] via 10.10.203.3, vd2-3, 03:57:26  
[200/0] via 10.10.200.3, vd2-2, 03:57:26  
[200/0] via 10.10.100.3, vd2-1, 03:57:26  
[200/0] via 10.10.204.3, vd2-4, 03:57:26  
[200/0] via 10.10.203.3, vd2-3, 03:57:26  
[200/0] via 10.10.100.3, vd2-1, 03:57:26  
[200/0] via 10.10.204.3, vd2-4, 03:57:26  
[200/0] via 10.10.284.3, vd2-4, 03:57:26  
[200/0] via 10.10.284.3, vd2-4, 03:57:26  
[200/0] via 10.10.284.3, vd2-4, 03:57:26 
```

# Controlling traffic with BGP route mapping and service rules

SD-WAN allows you to select different outbound WAN links based on performance SLAs. It is important that BGP neighbors are aware of these settings, and changes to them. 

BGP can adapt to changes in SD-WAN link SLAs in the following ways: 

l Applying different route-maps based on the SD-WAN's health checks. For example, different BGP community strings can be advertised to BGP neighbors when SLAs are not met. 

l Traffic can be selectively forwarded based on the active BGP neighbor. If the SD-WAN service's role matches the active SD-WAN neighbor, the service is enabled. If there is no match, then the service is disabled. 

# Example

In this topology, a branch FortiGate has two SD-WAN gateways serving as the primary and secondary gateways. The gateways reside in different datacenters, but have a full mesh network between them. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/8dd55d9c8f1abc8f285d40cf753a453812e3e2ef62a50c79b3911736f33095d6.jpg)


This example shows how route-maps and service rules are selected based on performance SLAs and the member that is currently active. Traffic flows through the primary gateway unless the neighbor's health check is outside of its SLA. If that happens, traffic routes to the secondary gateway. 

BGP NBR1 is the primary neighbor and BGP NBR2 is the secondary neighbor. 

The branch FortiGate's wan1 and wan2 interfaces are members of the SD-WAN. When the SD-WAN neighbor status is primary, it will advertise community 20:1 to BGP NBR1 and 20:5 to BGP NBR2. When the SD-WAN neighbor status is secondary, it will advertise 20:5 to BGP NBR1 and 20:2 to BGP NBR2. 

Only one of the primary or secondary neighbors can be active at one time. The SD-WAN neighbor status is used to decide which neighbor is selected: 

l Primary: The primary neighbor takes precedence if its SLAs are met. 

l Secondary: If the primary neighbor's SLAs are not met, the secondary neighbor becomes active if its SLAs are met. 

l Standalone: If neither the primary or secondary neighbor's SLAs are met, the SD-WAN neighbor status becomes standalone. 

# Route map

SD-WAN is configured to let BGP advertise different communities when the SLA status changes. When the SLA is missed, it triggers BGP to advertise a different community to its BGP neighbor based on its routemap. The BGP neighbors can use the received community string to select the best path to reach the branch. 

# To configure BGP route-maps and neighbors:

1. Configure an access for the routes to be matched: 

```txt
config router access-list edit "net192" config rule edit 1 set prefix 192.168.20.0 255.255.255.0 next end next end 
```

2. Configure the primary neighbor's preferred route-map: 

```tcl
config router route-map  
edit "comm1"  
config rule  
edit 1  
set match-ip-address "net192"  
set set-community "20:1"  
next  
end  
next 
```

3. Configure the secondary neighbor's preferred route-map: 

```tcl
config router route-map  
edit "comm2"  
config rule  
edit 1  
set match-ip-address "net192"  
set set-community "20:2"  
next  
end  
next 
```

4. Configure the failed route-map: 

```tcl
config router route-map  
edit "comm5"  
config rule  
edit 1  
set match-ip-address "net192"  
set set-community "20:5"  
next  
end  
next 
```

# 5. Configure BGP neighbors:

```txt
config router bgp  
set as 65412  
set router-id 1.1.1.1  
set ibgp-multipath enable  
config neighbor  
edit "10.100.1.1"  
    set soft-reconfiguration enable  
    set remote-as 20  
    set route-map-out "comm5"  
    set route-map-out-preferable "comm1"  
    next  
edit "10.100.1.5"  
    set soft-reconfiguration enable  
    set remote-as 20  
    set route-map-out "comm5"  
    set route-map-out-preferable "comm2"  
    next  
end  
end 
```

When SLAs are met, route-map-out-preferable is used. When SLAs are missed, route-map-out is used. 

# To configure SD-WAN:

# 1. Configure the SD-WAN members:

```txt
config system sdwan  
set status enable  
config members  
edit 1  
    set interface "port1"  
    next  
    edit 2  
    set interface "port2"  
    next  
end  
end 
```

# 2. Configure health checks for each member:

```txt
config system sdwan  
config health-check  
edit "ping"  
set server "10.100.2.22"  
set members 1  
configsla  
edit 1  
set link-cost-factor packet-loss  
set packetloss-threshold 1  
next  
end 
```

```txt
next  
edit "ping2"  
set server "10.100.2.23"  
set members 2  
config sla  
edit 1  
set link-cost-factor packet-loss  
set packetloss-threshold 1  
next  
end  
next  
end 
```

3. Configure the SD-WAN neighbors and assign them a role and the health checks used to determine if the neighbor meets the SLA: 

SD-WAN neighbors can only be configured in the CLI. 

```txt
config system sdwan  
config neighbor  
edit "10.100.1.1"  
set member 1  
set role primary  
set health-check "ping"  
set sla-id 1  
next  
edit "10.100.1.5"  
set member 2  
set role secondary  
set health-check "ping2"  
set sla-id 1  
next  
end  
end 
```

# Service rules

Create SD-WAN service rules to direct traffic to the primary neighbor when its SLAs are met, and to the secondary neighbor when the primary neighbor's SLAs are missed. 

# To configure the SD-WAN service rules:

```tcl
config system sdwan  
config service  
edit 1  
set name "Primary-Out"  
set role primary  
set dst "all"  
set src "all"  
set priority-members 1  
next 
```

```txt
edit 2 set name "Secondary-Out" set role secondary set dst "all" set src "all" set priority-members 2 next end end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/e2feac216066051b8927eba20d52ec3f520c19521e807288c8812904841e6e2c.jpg)


If neither the primary nor secondary neighbors are active, the SD-WAN neighbor status becomes standalone. Only service rules with standalone-action enabled will continue to pass traffic. This option is disabled by default. 

# Verification

# To verify when the primary neighbor is passing traffic:

1. Verify the health check status: 

```python
FortiGate-Branch # diagnose sys sdwan health-check  
Health Check(ping):  
Seq(1 port1): state(alive), packet-loss(0.000%) latency(0.569), jitter(0.061) sla_map=0x1  
Health Check(ping2):  
Seq(2 port2): state(alive), packet-loss(0.000%) latency(3.916), jitter(2.373) sla_map=0x1 
```

2. Verify SD-WAN neighbor status: 

```txt
FortiGate-Branch # diagnose sys sdwan neighbor  
SD-WAN neighbor status: hold-down(disable), hold-down-time(0), hold.boot_time(0)  
Selected role(primary) last Secondary_select_time/current_time in seconds 0/572  
Neighbor(10.100.1.1): member(1) role(primary)  
Health-check(ping:1) sla-pass selected alive  
Neighbor(10.100.1.5): member(2) role(secondary)  
Health-check(ping2:1) sla-pass alive 
```

3. Verify service rules status: 

FortiGate-Branch # diagnose sys sdwan service4   
Service(1):Address Mode(IPV4) flags $\coloneqq$ 0x0 Gen(3)，TOS(0x0/0x0)，Protocol(0:1->65535)，Mode(manual) Service role:primary Members: 1:Seq_num(1 port1)，alive,selected Src address: 0.0.0.0-255.255.255.255 Dst address: 0.0.0.0-255.255.255.255 

Service(2): Address Mode(IPV4) flags $= 0 \times 0$ Gen(6), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)  
Service role: secondary, disabled by unselected.  
Members:  
1: Seq_num(2 port2), alive, selected  
Src address:  
0.0.0.0-255.255.255.255  
Dst address:  
0.0.0.0-255.255.255.255 

4. Verify neighbor routers: 

a. Primary neighbor router: 

```txt
FGT-NBR1 # get router info bgp network 192.168.20.0  
BGP routing table entry for 192.168.20.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
64512  
10.100.1.2 from 10.100.1.2 (192.168.122.98)  
Origin IGP metric 0, localpref 100, valid, external, best  
Community: 20:1  
Last update: Thu Apr 30 13:41:40 2020 
```

b. Secondary neighbor router: 

```txt
FGT-NBR2 # get router info bgp network 192.168.20.0  
VRF 0 BGP routing table entry for 192.168.20.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
64512  
10.100.1.6 from 10.100.1.6 (192.168.122.98)  
Origin IGP metric 0, localpref 100, valid, external, best  
Community: 20:5  
Last update: Thu Apr 30 13:41:39 2020 
```

# To verify when the secondary neighbor is passing traffic:

1. Verify the health check status: 

FortiGate-Branch # diagnose sys sdwan health-check   
Health Check(ping):   
Seq(1 port1): state dead), packet-loss $(54.000\%)$ sla_map $= 0x0$ Health Check(ping2):   
Seq(2 port2): state(alive), packet-loss $(0.000\%)$ latency(4.339), jitter(3.701) sla_map $= 0x1$ 

2. Verify SD-WAN neighbor status: 

```txt
FortiGate-Branch # diagnose sys sdwan neighbor  
SD-WAN neighbor status: hold-down(disable), hold-down-time(0), hold.boot_time(0)  
Selected role(secondary) last Secondary_select_time/current_time in seconds 936/936 
```

```txt
Neighbor(10.100.1.1): member(1) role(primary) Health-check(ping:1) sla-fail dead Neighbor(10.100.1.5): member(2) role(secondary) Health-check(ping2:1) sla-pass selected alive 
```


3. Verify service rules status:


FortiGate-Branch # diagnose sys sdwan service4   
Service(1):Address Mode(IPV4) flags $= 0\mathrm{x}0$ Gen(4)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(0:1->65535)，Mode(manual) Service role:primary,disabled by unselected. Members: 1:Seq_num(1 port1)，alive,selected Src address: 0.0.0.0-255.255.255.255 Dst address: 0.0.0.0-255.255.255.255   
Service(2):Address Mode(IPV4) flags $= 0\mathrm{x}0$ Gen(7)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(0:1->65535)，Mode(manual) Service role:secondary Members: 1:Seq_num(2 port2)，alive,selected Src address: 0.0.0.0-255.255.255.255 Dst address: 0.0.0.0-255.255.255.255 


4. Verify neighbor routers:



a. Primary neighbor router:


```txt
FGT-NBR1 # get router info bgp network 192.168.20.0  
BGP routing table entry for 192.168.20.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
64512  
10.100.1.2 from 10.100.1.2 (192.168.122.98)  
Origin IGP metric 0, localpref 100, valid, external, best  
Community: 20:5  
Last update: Thu Apr 30 15:41:58 2020 
```


b. Secondary neighbor router:


```txt
FGT-NBR2 # get router info bgp network 192.168.20.0  
VRF 0 BGP routing table entry for 192.168.20.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
64512 
```

```txt
10.100.1.6 from 10.100.1.6 (192.168.122.98)  
Origin IGP metric 0, localpref 100, valid, external, best  
Community: 20:2  
Last update: Thu Apr 30 15:42:07 2020 
```

# Applying BGP route-map to multiple BGP neighbors

Controlling traffic with BGP route mapping and service rules explained how BGP can apply different routemaps to the primary and secondary SD-WAN neighbors based on SLA health checks. 

In this example, SD-WAN neighbors that are not bound to primary and secondary roles are configured. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/4ccc37d20b51a730ada1dae2169b08bce3af68ecaff67fa80c1848eed4293d37.jpg)


The FortiGate has multiple SD-WAN links and has formed BGP neighbors with both ISPs. 

ISP1 is used primarily for outbound traffic, and has an SD-WAN service rule using the lowest cost algorithm applied to it. When SLAs for ISP1 are not met, it will fail over to the MPLS line. 

Inbound traffic is allowed by both WAN links, with each WAN advertising a community string when SLAs are met. When SLAs are not met, the WAN links advertise a different community string. 

This example uses two SD-WAN links. The topology can be expanded to include more links as needed. 

# To configure BGP route-maps and neighbors:

1. Configure an access list for routes to be matched: 

```txt
config router access-list edit "net192" config rule edit 1 set prefix 192.168.20.0 255.255.255.0 next end next end 
```

2. Configure route-maps for neighbor ISP1: 

```txt
config router route-map  
edit "comm1"  
config rule  
edit 1  
set match-ip-address "net192"  
set set-community "64511:1"  
next 
```

```txt
end   
next   
edit "comm-fail1" config rule edit 1 set match-ip-address "net192" set set-community "64511:5" next   
end   
next   
end 
```

3. Configure route-maps for neighbor ISP2: 

```txt
config router route-map  
edit "comm2"  
config rule  
edit 1  
set match-ip-address "net192"  
set set-community "64522:1"  
next  
end  
next  
edit "comm-fail2"  
config rule  
edit 1  
set match-ip-address "net192"  
set set-community "64522:5"  
next  
end  
next  
end 
```

4. Configure the BGP neighbors: 

```tcl
config router bgp  
set as 64512  
set keepalive-timer 1  
set holdtime-timer 3  
config neighbor  
edit "192.168.2.1"  
set soft-reconfiguration enable  
set remote-as 64511  
set route-map-out "comm-fail1"  
set route-map-out-preferable "comm1"  
next  
edit "172.31.0.1"  
set soft-reconfiguration enable  
set remote-as 64522  
set route-map-out "comm-fail2"  
set route-map-out-preferable "comm2"  
next 
```

```txt
end   
config network edit 1 set prefix 192.168.20.0 255.255.255.0 next   
end   
end 
```

When SLAs are met, route-map-out-preferable is used. When SLAs are missed, route-map-out is used. 

# To configure SD-WAN:

1. Configure the SD-WAN members: 

```txt
config system sdwan  
set status enable  
config members  
edit 1  
    set interface "port1"  
    set gateway 192.168.2.1  
next  
edit 2  
    set interface "MPLS"  
    set cost 20  
next  
end  
end 
```

2. Configure the health checks that must be met: 

```txt
config system sdwan   
config health-check edit "pingserver" set server "8.8.8.8" set members 21 config sla edit 1 set link-cost-factor packet-loss set packetloss-threshold 2 next end next end 
```

3. Configure the SD-WAN neighbors and assign them a role and the health checks used to determine if the neighbor meets the SLA: 

When no role is defined, the default role, standalone, is used. 

```txt
config system sdwan  
config neighbor  
edit "192.168.2.1" 
```

```txt
set member 1 set health-check "pingserver" set sla-id 1 next edit "172.31.0.1" set member 2 set health-check "pingserver" set sla-id 1 next end end 
```

# Service rules

Create SD-WAN service rules to direct traffic to the SD-WAN links based on the lowest cost algorithm The same SLA health check and criteria that are used for the SD-WAN neighbor are used for this SD-WAN service rule. 

When no roles are defined in the service rule, the default role, standalone, is used. 

# To configure the SD-WAN service rule:

```txt
config system sdwan  
config service  
edit 1  
set name "OutboundAll"  
set mode rsa  
set dst "all"  
set src "all"  
config rsa  
edit "pingserver"  
set id 1  
next  
end  
set priority-members 1 2  
next  
end 
```

# Verification

To verify that when both SLAs are met, port1 is selected due to its lower cost: 

1. Verify the health check status: 

```python
FortiGate-Branch # diagnose sys sdwan health-check  
Health Check(pingserver):  
Seq(2 MPLS): state(alive), packet-loss(0.000%) latency(24.709), jitter(14.996) sla_map=0x1  
Seq(1 port1): state(alive), packet-loss(0.000%) latency(28.771), jitter(14.840) sla_map=0x1 
```

2. Verify SD-WAN neighbor status: 

```txt
FortiGate-Branch # diagnose sys sdwan neighbor  
Neighbor(192.168.2.1): member(1) role(standalone)  
Health-check(pingserver:1) sla-pass selected alive  
Neighbor(172.31.0.1): member(2) role(standalone)  
Health-check(pingserver:1) sla-pass selected alive 
```

3. Verify service rules status: 

Because the service role is standalone, it matches both neighbors. The mode (SLA) determines that port1 is lower cost. 

FortiGate-Branch # diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0\times 0$ Gen(1),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0:1->65535),Mode(sla),sla-compare-order Service role: standalone Members: 1:Seq_num(1 port1), alive, sla(0x1),cfg_order(0),cost(0),selected 2:Seq_num(2 MPLS), alive, sla(0x1),cfg_order(1),cost(20), selected Src address: 0.0.0.0-255.255.255.255 Dst address: 0.0.0.0-255.255.255.255 

4. Verify neighbor routers: 

a. Primary neighbor router: 

```txt
FGT-NBR1 # get router info bgp network 192.168.20.0  
BGP routing table entry for 192.168.20.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
64512  
192.168.2.5 from 192.168.2.5 (192.168.122.98)  
Origin IGP metric 0, localpref 100, valid, external, best  
Community: 64511:1  
Last update: Thu Apr 30 23:59:05 2020 
```

b. Secondary neighbor router: 

```txt
FGT-NBR2 # get router info bgp network 192.168.20.0  
VRF 0 BGP routing table entry for 192.168.20.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
64512  
172.31.0.2 from 172.31.0.2 (192.168.122.98)  
Origin IGP metric 0, localpref 100, valid, external, best  
Community: 64522:1  
Last update: Fri May 1 00:11:28 2020 
```

# To verify that when neighbor ISP1 misses SLAs, MPLS is selected and BGP advertises a different community string for ISP1:

1. Verify the health check status: 

FortiGate-Branch # diagnose sys sdwan health-check   
Health Check(pingserver):   
Seq(2 MPLS): state(alive), packet-loss $(0.000\%)$ latency(25.637), jitter(17.820) sla_map $= 0\times 1$ Seq(1 port1): state(dead), packet-loss $(16.000\%)$ sla_map $= 0\times 0$ 

2. Verify SD-WAN neighbor status: 

```txt
FortiGate-Branch # diagnose sys sdwan neighbor  
Neighbor(192.168.2.1): member(1) role(standalone)  
Health-check(pingserver:1) sla-fail dead  
Neighbor(172.31.0.1): member(2) role(standalone)  
Health-check(pingserver:1) sla-pass selected alive 
```

3. Verify service rules status: 

As SLA failed for neighbor ISP1, MPLS is preferred. 

FortiGate-Branch # diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0\times 0$ Gen(3),TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ,Protocol(0:1->65535),Mode(sla),sla-compare-order Service role: standalone Members: 1:Seq_num(2 MPLS), alive, sla $(0\mathrm{x}1)$ ,cfg_order(1),cost(20), selected 2:Seq_num(1 port1),dead,sla $(0\mathrm{x}0)$ ,cfg_order(0),cost(0) Src address: 0.0.0.0-255.255.255.255 Dst address: 0.0.0.0-255.255.255.255 

4. Verify neighbor routers: 

The community received on ISP1 is updated. 

a. Primary neighbor router: 

```txt
FGT-NBR1 # get router info bgp network 192.168.20.0  
BGP routing table entry for 192.168.20.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
64512  
192.168.2.5 from 192.168.2.5 (192.168.122.98)  
Origin IGP metric 0, localpref 100, valid, external, best  
Community: 64511:5  
Last update: Fri May 1 00:33:26 2020 
```

b. Secondary neighbor router: 

```txt
FGT-NBR2 # get router info bgp network 192.168.20.0  
VRF 0 BGP routing table entry for 192.168.20.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
64512  
172.31.0.2 from 172.31.0.2 (192.168.122.98)  
Origin IGP metric 0, localpref 100, valid, external, best  
Community: 64522:1  
Last update: Fri May 1 00:22:42 2020 
```

# Using multiple members per SD-WAN neighbor configuration

SD-WAN BGP neighbor configurations are used to define the SLA health check in which an SD-WAN member must meet to qualify as being up. When the SD-WAN member meets the SLA threshold, the FortiGate will apply the route map defined in the BGP neighbor's route-map-out-preferable option. If the SD-WAN member fails to meet the SLA, the FortiGate will apply the route map defined in the BGP neighbor's route-map-out option instead. This allows the FortiGate to advertise the health of the SD-WAN member to its BGP neighbor by advertising different community strings based on its SLA status. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/d682ebb143163656c3c69a364e700cfa8852d45662175d01660ece090244938e.jpg)


For more information, refer to the following BGP examples: Controlling traffic with BGP route mapping and service rules on page 1352 and Applying BGP route-map to multiple BGP neighbors on page 1360. 

Selecting multiple SD-WAN members allows the SD-WAN neighbor feature to support topologies where there are multiple SD-WAN overlays and/or underlays to a neighbor. The minimum-sla-meet-members option is used to configure the minimum number of members that must be in an SLA per neighbor for the preferable route map to be used. 

```txt
config system sdwan   
config neighbor editip> set member{<seq-num_1>} [<seq-num_2>]...[<seq-num_n>] set minimum-sla-meet-members next end   
end 
```

```txt
member {<seq-num_1>} [<seq-num_2>] ... [<seq-num_n>] Enter the member sequence number list. Multiple members can be defined. 
```

```txt
minimum-sla-meet-members <integer> 
```

Set the minimum number of members that meet SLA when the neighbor is preferred (1 - 255, default $= 1$ ). 

l If the number of in SLA members is less than the minimum-sla-meetmembers value, the default route map will be used. 

l If the number of in SLA members is equal or larger than the minimumsla-meet-members value, the preferable route map will be used. 

# Example

In the following example, the spoke FortiGate has four tunnels: two tunnels to Hub_1 and two tunnels to Hub_2. The spoke has two BGP neighbors: one to Hub_1 and one to Hub-2. BGP neighbors are established on loopback IPs. 

The SD-WAN neighbor plus route-map-out-preferableconfiguration is deployed on the spoke to achieve the following: 

l If any tunnel to Hub_1 or Hub_2 is in SLA, the preferable route map will be applied on the BGP neighbor to Hub_1 or Hub_2. 

l If both tunnels to Hub_1 or Hub_2 are out of SLA, the default route map will be applied on the BGP neighbor to Hub_1 or Hub_2. 

The preferable route map and default route map are used to set different custom BGP communities as the spoke advertises its LAN routes to the hub. Each hub can translate communities into different BGP MED or AS prepends and signal them to the external peers to manipulate inbound traffic, thereby routing traffic to the spoke only when the SLAs are met on at least one of two VPN overlays. In this example, community string 10:1 signals to the neighbor that SLAs are met, and 10:2 signals that SLAs are not met. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/e6be0abf08f3c56b00359de1ced4b4dacc451df925c938521ee3f1e41696fe87.jpg)


# To configure the BGP route maps and neighbors:

1. Configure an access list of prefixes to be matched: 

```txt
config router access-list edit "net10" config rule edit 1 set prefix 10.0.3.0 255.255.255.0 next end next end 
```

2. Configure route maps for neighbors in SLA (preferable) and out of SLA (default): 

```tcl
config router route-map  
edit "in_sla"  
config rule  
edit 1  
set match-ip-address "net10"  
set set-community "10:1"  
next  
end  
next  
edit "out_sla"  
config rule  
edit 1  
set match-ip-address "net10"  
set set-community "10:2"  
next  
end  
next 
```

3. Configure the BGP neighbors: 

```txt
config router bgp  
set router-id 172.31.0.65  
config neighbor  
edit "172.31.0.1"  
    set route-map-out "out_sla"  
    set route-map-out-preferable "in_sla"  
    set update-source "Loopback0"  
next  
edit "172.31.0.2"  
    set route-map-out "out_sla"  
    set route-map-out-preferable "in_sla"  
    set update-source "Loopback0"  
next  
end  
config network  
edit 1  
    set prefix 10.0.3.0 255.255.255.0  
next  
end 
```

# To configure SD-WAN:

1. Configure the SD-WAN members: 

```txt
config system sdwan  
set status enable  
config members  
edit 1 
```

```txt
set interface "H1_T11" set source 172.31.0.65 next edit 4 set interface "H1_T22" set source 172.31.0.65 next edit 6 set interface "H2_T11" set source 172.31.0.65 next edit 9 set interface "H2_T22" set source 172.31.0.65 next end end 
```

2. Configure the health check that must be met: 

```txt
config system sdwan  
config health-check  
edit "HUB"  
set server "172.31.100.100"  
set members 0  
config ssl  
edit 1  
set link-cost-factor latency  
set latency-threshold 100  
next  
end  
next  
end 
```

3. Configure the SD-WAN neighbors: 

```tcl
config system sdwan  
config neighbor  
edit "172.31.0.1"  
set member 1 4  
set health-check "HUB"  
set sla-id 1  
set minimum-sla-meet-members 1  
next  
edit "172.31.0.2"  
set member 6 9  
set health-check "HUB"  
set sla-id 1  
set minimum-sla-meet-members 1  
next 
```

```txt
end end 
```

To verify that when two members to Hub_1/Hub_2 are in SLA, the preferable route map is be applied on BGP neighbors to Hub_1/Hub_2: 

```txt
Branch1_A_FGT(root) # diagnose sys sdwan health-check  
Health Check(HUB):  
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.209), jitter(0.017), mos(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1  
Seq(4 H1_T22): state(alive), packet-loss(0.000%) latency(0.171), jitter(0.004), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1  
Seq(6 H2_T11): state(alive), packet-loss(0.000%) latency(0.175), jitter(0.014), mos(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1  
Seq(9 H2_T22): state(alive), packet-loss(0.000%) latency(0.176), jitter(0.019), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1 
```

```txt
# diagnose sys sdwan neighbor
Neighbor(172.31.0.1): member(14) role(standalone)
Health-check(HUB:1)sla-pass selected alive
Neighbor(172.31.0.2): member(69) role(standalone)
Health-check(HUB:1)sla-pass selected alive 
```

On Hub_1 and Hub_2, the expected communities have been attached into the spoke's LAN route: 

```txt
Hub_1_FGT(root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:1  
Last update: Wed Dec 29 22:38:29 2021 
```

```txt
Hub_2_FGT(root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:1  
Last update: Wed Dec 29 22:43:10 2021 
```

If one member for each neighbor becomes out of SLA, the preferable route map is still applied: 

```txt
Branch1_A_FGT(root) # diagnose sys sdwan health-check Health Check(HUB): 
```

```txt
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(120.207), jitter(0.018), mos(4.338), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x0  
Seq(4 H1_T22): state(alive), packet-loss(0.000%) latency(0.182), jitter(0.008), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1  
Seq(6 H2_T11): state(alive), packet-loss(0.000%) latency(120.102), jitter(0.009), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0  
Seq(9 H2_T22): state(alive), packet-loss(0.000%) latency(0.176), jitter(0.009), mos(4.404), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1 
```

```txt
# diagnose sys sdwan neighbor
Neighbor(172.31.0.1): member(14) role(standalone)
Health-check(HUB:1)sla-pass selected alive
Neighbor(172.31.0.2): member(69) role(standalone)
Health-check(HUB:1)sla-pass selected alive 
```

```txt
Hub_1_FGT(root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:1  
Last update: Thu Dec 30 10:44:47 2021 
```

```txt
Hub_2_FGT(root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:1  
Last update: Wed Dec 29 22:43:10 2021 
```

If both members for Hub_1 become out of SLA, the default route map is applied: 

```txt
Branch1_A_FGT (root) # diagnose sys sdwan health-check  
Health Check(HUB):  
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(120.194), jitter(0.018), mos(4.338), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x0  
Seq(4 H1_T22): state(alive), packet-loss(0.000%) latency(120.167), jitter(0.006), mos(4.338), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0  
Seq(6 H2_T11): state(alive), packet-loss(0.000%) latency(120.180), jitter(0.012), mos(4.338), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0  
Seq(9 H2_T22): state(alive), packet-loss(0.000%) latency(0.170), jitter(0.005), mos(4.404), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1 
```

```txt
# diagnose sys sdwan neighbor
Neighbor(172.31.0.1): member(14) role(standalone) 
```

```txt
Health-check(HUB:1) sla-fail alive  
Neighbor(172.31.0.2): member(69)role(standalone)  
Health-check(HUB:1) sla-pass selected alive 
```

```txt
Hub_1_FGT(root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:2  
Last update: Thu Dec 30 10:57:33 2021 
```

```txt
Hub_2_FGT(root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:1  
Last update: Wed Dec 29 22:43:10 2021 
```

# Allow SD-WAN hubs to suppress BGP routes when all links to a spoke are down NEW

The feature enables hubs to detect when a spoke is dead (no SLA probes over a configurable duration) and suppress routes to that spoke. A BGP route-map-out is used to match this suppression status, and adjusts the multiple exit discriminator (MED) to inform BGP peers of the hub to direct traffic to the spoke through another hub. 

```txt
config system sdwan config health-check edit <name> set update-bgp-route {enable | disable} next end   
end 
```

```txt
config router route-map  
edit <name>  
    config rule  
    edit 1  
    set match-suppress {enable | disable}  
    next  
end 
```

```txt
next end 
```

```txt
config router bgp  
config neighbor  
edit <BGP peer IP>  
set attribute-unchanged med  
set route-map-out "suppressdead_spoke"  
next  
end  
end 
```

# Example

In this example: 

l Spoke-1 has two tunnels, H1_T11 and H1_T22, to Hub-1 and traffic from the external network to spoke-1 normally goes through Hub-1. 

l Spoke-1 has two other tunnels, H2_T11 and H2_T22, to Hub-2 and, if all links and tunnels between Spoke-1 and Hub-1 fail, it is expected that traffic from the external network to Spoke-1 will switchover to Hub-2 by advertising Spoke-1's routes with a higher MED from Hub-1 to the external network. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/b6befeaf5fdfda9dd6ba7e3b19872733cc7eaca2df8712945bb6c3aeed4f5513.jpg)


# To configure Spoke-1:

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
edit "overlay"  
next 
```

```txt
...   
end   
config members   
...   
edit 4 set interface "H1_T11" set zone "overlay" set source 172.31.0.65 ...   
next   
edit 5 set interface "H1_T22" set zone "overlay" set source 172.31.0.65 ...   
next   
...   
edit 7 set interface "H2_T11" set zone "overlay" set source 172.31.0.65 ...   
next   
edit 8 set interface "H2_T22" set zone "overlay" set source 172.31.0.65 ...   
next   
...   
end   
config health-check edit "HUB" set server "172.31.100.100" set embed-measured-health enable set sla-id-redistribute 1 ... set members 4 5 7 8 config sla edit 1 set link-cost-factor latency set latency-threshold 100 next end   
next   
end 
```

# To configure Hub-1:

# 1. Configure SD-WAN:

As long as one probe packet on a member is not received, the member will be considered as dead. If all members to Spoke-1 are dead, then Spoke-1's routes will be flagged as suppressed. failtime can be used to control convergence time. 

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
...  
edit "overlay"  
next  
end  
config members  
edit 1  
set interface "EDGE_T1"  
set zone "overlay"  
next  
edit 2  
set interface "EDGE_T2"  
set zone "overlay"  
next  
...  
end  
config health-check  
edit "rmt"  
set detect-mode remote  
set remote-probe-timeout 1000  
set failtime 1  
set recoverytime 1  
set update-bgp-route enable  
set rsa-id-redistribute 1  
set members 1 2  
config rsa  
edit 1  
set link-cost-factor remote  
...  
next  
end  
end 
```

# 2. Configure route maps:

Suppressed routes are set with an MED of 999, and normal routes with an MED of 10. 

```batch
config router route-map edit "ACTIONsuppressPRESS" config rule 
```

```txt
edit 1 set match-suppress enable set set-metric 999 next edit 2 set set-metric 10 next end next end 
```


3. Configure BGP settings:


```txt
config router bgp   
...   
config neighbor edit "172.31.0.129" set attribute-unchanged med set route-map-out "ACTIONsuppressPRESS" next   
end   
end 
```

# To configure Hub-2:


1. Configure SD-WAN:


```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
...  
edit "overlay"  
next  
end  
config members  
edit 1  
set interface "EDGE_T1"  
set zone "overlay"  
next  
edit 2  
set interface "EDGE_T2"  
set zone "overlay"  
next  
...  
end  
config health-check  
edit "rmt"  
set detect-mode remote 
```

```txt
set remote-probe-timeout 1000   
set failtime 1   
set recoverytime 1   
set update-bgp-route enable   
set sla-id-redistribute 1   
set members 1 2   
config sla edit 1 set link-cost-factor remote next end next end 
```

# 2. Configure route maps:

Suppressed routes are set with an MED of 999, and normal routes with an MED of 20. 

```batch
config router route-map  
edit "ACTION_SUSPEND"  
config rule  
edit 1  
set match-suppress enable  
set set-metric 999  
next  
edit 2  
set set-metric 20  
next  
end  
next 
```

# 3. Configure BGP settings:

```txt
config router bgp   
...   
config neighbor edit "172.31.0.129" set attribute-unchanged med set route-map-out "ACTIONsuppressPRESS" next   
end   
end 
```

# To test the configuration:

1. The SLA status detected by the remote health-check on Hub-1 indicates that the two connections between Hub-1 and Spoke-1 are alive: 

# diagnose sys sdwan health-check remote   
Remote Health Check: rmt(2) Passive remote statistics of EDGE_T2(46):   
EDGE_T2_0(10.0.0.14): timestamp $= 10 - 15$ 15:59:46.694, src $= 172$ .31.0.65, latency $= 0$ .233, jitter $= 0$ .010, pktloss $= 0$ .000%, mos $= 4$ .404, SLA id $= 1$ (pass), rmt_ver $= 2$ , rmt_sla $\equiv$ in, rmt_prio $= 150$ last_sla_change $= 10 - 15$ 15:06:36.610   
Remote Health Check: rmt(1) Passive remote statistics of EDGE_T1(45):   
EDGE_T1_0(172.31.0.65): timestamp $= 10 - 15$ 15:59:46.694, src $= 172$ .31.0.65, latency $= 0$ .276, jitter $= 0$ .029, pktloss $= 0$ .000%, mos $= 4$ .404, SLA id $= 1$ (pass), rmt_ver $= 2$ , rmt_sla $\equiv$ in, rmt_prio $= 100$ last_sla_change $= 10 - 15$ 15:06:36.609 

```txt
DC1_A_FGT(root) (Interim)# diagnose sys link-monitor dynamic-bgp-peers  
172.31.0.65(0): alive-count=2, total=2, route-suppressed=0, last_route_change=10-15  
15:06:33.999 
```

2. The external peer receives Spoke-1's routes from Hub-1 and Hub-2. 

The route received from Hub-1 is set as MED 10 and preferred. The route received from Hub-2 is set as MED 20. 

```txt
get router info bgp network 10.0.3.0/24   
VRF 0 BGP routing table entry for 10.0.3.0/24   
Paths: (2 available, best #1, table Default-IP-Routing-Table)   
Advertised to non peer-group peers: 172.31.0.2   
Advertised to peer-groups: "EDGE"   
Original VRF 0   
65001 172.31.0.1 from 172.31.0.1 (172.31.0.1) Origin IGP distance 20 metric 10, localpref 100, valid, external, best Community: 10:2 Last update: Wed Oct 15 15:06:52 2025   
Original VRF 0   
65001 172.31.0.2 from 172.31.0.2 (172.31.0.2) Origin IGP distance 20 metric 20, localpref 100, valid, external Community: 10:2 Last update: Wed Oct 15 15:00:54 2025 
```

3. Send traffic from external network to Spoke-1's network. The traffic will go through Hub-1 and reach Spoke-1 on H1_T11: 

```txt
# diagnose sniffer packet any 'host 10.0.6.1' 4
interfaces=[any]
filters=[host 10.0.6.1]
9.053176 H1_T11 in 10.0.6.1 -> 10.0.3.2: icmp: echo request
9.053584 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request
9.053689 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply
9.053760 H1_T11 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply 
```

```txt
10.077224 H1_T11 in 10.0.6.1 -> 10.0.3.2: icmp: echo request  
10.077354 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request  
10.077463 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply  
10.077526 H1_T11 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply  
... 
```

4. Disable H1_T11 on Spoke-1. Hub-1 will detect it and consider it as dead, as a result, traffic will switch to H1_T22. 

Once probe packet cannot be received on the member from Spoke-1, no statistics will be shown, and the alive-count is changed from 2 to 1. 

# diagnose sys sdwan health-check remote   
Remote Health Check: rmt(2) Passive remote statistics of EDGE_T2(46):   
EDGE_T2_0(10.0.0.14): timestamp $= 10 - 15$ 16:14:56.136, src $= 172.31.0.65$ , latency $= 0.298$ jitter $= 0.037$ , pktloss $= 0.000\%$ , mos $= 4.404$ , SLA id $= 1$ (pass), rmt_ver $= 2$ , rmt_sla $\equiv$ in, rmt_prio $= 150$ last_sla_change $= 10 - 15$ 15:06:36.610   
Remote Health Check: rmt(1) Passive remote statistics of EDGE_T1(45):   
DC1_A_FGT(root) (Interim)# diagnose sys link-monitor dynamic-bgp-peers   
172.31.0.65(0): alive-count $= 1$ total $= 1$ , route-suppressed $= 0$ , last-route_change $= 10 - 15$ 15:06:33.999 

```txt
diagnose sniffer packet any 'host 10.0.6.1' 4 interfaces=[any] filters=[host 10.0.6.1]   
541.094223 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply   
541.094279 H1_T22 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply   
542.103485 H1_T22 in 10.0.6.1 -> 10.0.3.2: icmp: echo request   
542.103614 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request   
542.103737 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply   
542.103794 H1_T22 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply   
543.113468 H1_T22 in 10.0.6.1 -> 10.0.3.2: icmp: echo request   
543.113602 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request 
```

5. Disable H1_T22 on Spoke-1 as well. All connections between Hub-1 and Spoke-1 are dead. At this point, Spoke-1's routes will be flagged as suppressed and set as med 999, then advertised to the external peer. As a result, traffic will switch over to Hub-2 and reach Spoke-1 on H2_T11. 

The alive-count is also changed from 1 to 0 and the route received from Hub-2 is set as med 20 and preferred. 

```txt
diagnose sys sdwan health-check remote Remote Health Check: rmt(2) Passive remote statistics of EDGE_T2(46): Remote Health Check: rmt(1) Passive remote statistics of EDGE_T1(45): 
```

DC1_A_FGT(root)(Interim)# diagnose sys link-monitor dynamic-bgp-peers   
172.31.0.65(0): alive-count $= 0$ total $= 1$ , route-suppressed $\vDash$ 1, last-route_change $\vDash$ 10-15   
16:29:20.629   
DC3_FGT(root)(Interim)# get router info bgp network 10.0.3.0/24   
VRF 0 BGP routing table entry for 10.0.3.0/24   
Paths: (2 available, best #2, table Default-IP-Routing-Table)   
Advertised to non peer-group peers:   
172.31.0.1   
Advertised to peer-groups:   
"EDGE"   
Original VRF 0   
65001   
172.31.0.1 from 172.31.0.1 (172.31.0.1) Origin IGP distance 20 metric 999, localpref 100, valid, external Community: 10:2 Last update: Wed Oct 15 16:29:21 2025   
Original VRF 0   
65001   
172.31.0.2 from 172.31.0.2 (172.31.0.2) Origin IGP distance 20 metric 20, localpref 100, valid, external, best Community: 10:2 Last update: Wed Oct 15 15:00:54 2025 

```txt
diagnose sniffer packet any 'host 10.0.6.1' 4 interfaces=[any] filters=[host 10.0.6.1]   
141.569312 H2_T11 in 10.0.6.1 -> 10.0.3.2: icmp: echo request   
141.569454 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request   
141.569571 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply   
141.569630 H2_T11 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply   
142.579272 H2_T11 in 10.0.6.1 -> 10.0.3.2: icmp: echo request   
142.579410 port4 out 10.0.6.1 -> 10.0.3.2: icmp: echo request   
142.579535 port4 in 10.0.3.2 -> 10.0.6.1: icmp: echo reply   
142.579599 H2_T11 out 10.0.3.2 -> 10.0.6.1: icmp: echo reply 
```

# Local out traffic

Local out, or self-originating, traffic is traffic that originates from the FortiGate going to external servers and services. The traffic can be from Syslog, FortiAnalyzer logging, FortiGuard services, remote authentication, and others. 

By default, local out traffic relies on routing table lookups to determine the egress interface that is used to initiate the connection. However, many types of local out traffic support selecting the egress interface based on SD-WAN or manually specified interfaces. When manually specifying the egress interface, ensure 

it is the actual physical interface through which traffic exits the FortiGate. In such cases, the source IP address may also be manually configured, even if it is not assigned to that interface. 

Go to Network $>$ Local Out Routing to configure the available types of local out traffic. Some types of traffic can only be configured in the CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/f4247b2ea3f1f7030049758f6f2aec3483c33253d59f183668e40ab5f8c480eb.jpg)


By default Local Out Routing is not visible in the GUI. Go to System $>$ Feature Visibility to enable it. See Feature visibility on page 3855 for more information. 

When VDOMs are enabled, the following entries are available on the local out routing page: 

<table><tr><td>Global view</td></tr><tr><td>External Resources</td></tr><tr><td>AWS_IP_Blacklist</td></tr><tr><td>AWS_MalwareHASH</td></tr><tr><td>Log</td></tr><tr><td>Log FortiAnalyzer Setting</td></tr><tr><td>Log FortiAnalyzer Cloud Setting</td></tr><tr><td>FortiGate Cloud Log Settings</td></tr><tr><td>Log Syslogd Setting</td></tr><tr><td>System</td></tr><tr><td>System DNS</td></tr><tr><td>System FortiGuard</td></tr><tr><td>System FortiSandbox</td></tr></table>

<table><tr><td>VDOM view</td></tr><tr><td>LDAP Servers</td></tr><tr><td>ldap</td></tr><tr><td>Log</td></tr><tr><td>Log FortiAnalyzer Override Settings</td></tr><tr><td>Log Syslogd Override Settings</td></tr><tr><td>RADIUS Servers</td></tr><tr><td>fac_radius_server</td></tr><tr><td>TACACS+</td></tr><tr><td>TACACS</td></tr><tr><td></td></tr><tr><td></td></tr><tr><td></td></tr></table>

If a service is disabled, it is grayed out. To enable it, select the service and click Enable Service. If a service is enabled, there is a Local Out Setting button in the gutter of that service's edit page to directly configure the local-out settings. 

# Examples

# To configure DNS local-out routing:

1. Go to Network $>$ Local Out Routing and double-click System DNS. 

2. For Outgoing interface, select one of the following: 

<table><tr><td>Auto</td><td>Select the outgoing interface automatically based on the routing table.</td></tr><tr><td>SD-WAN</td><td>Select the outgoing interface using the configured SD-WAN interfaces and rules.</td></tr><tr><td>Specify</td><td>Select the outgoing interface from the dropdown.</td></tr></table>

# 3.

# Use Interface IP

Use the primary IP, which cannot be configured by the user. 

# Manually

Selected an IP from the list, if the selected interface has multiple IPs configured. 

If Specify is selected, select a setting for Source IP: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/82341aea3cc745a1705938aa17e02f46a55329180c928528fc5703d1aca8f19e.jpg)


# 4. Click OK.

# To edit local-out settings from a RADIUS server entry:

1. Go to User & Authentication $>$ RADIUS Servers and double-click an entry to edit it. 

2. Click Local Out Setting. 

Edit RADIUS Server 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/92f26c283c07e3a7a82796ef6ed51d5e958c6ce5dd8e6267b5a3aa10738caaa8.jpg)


The Edit Local Out Setting pane opens. 

3. Configure the settings for Outgoing interface and Source IP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/5ef45469236e8a9d1589768cc1b9d291287bd8baf7e7c831130c363903a8c1a1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/de30030f639b979bb21cba3d5019267162700ce5b731c5450d16df81ee1fafa1.jpg)


4. Click OK. 

# To edit multiple entries concurrently:

1. Go to Network $>$ Local Out Routing. 

2. If applicable, select IPv4 or IPv6. IPv4+IPv6 does not support multi-select. 

3. Click Multi-Select Mode. All of the local out settings that can be edited concurrently are shown. 

4. Select the specific entries, or click Select All to select all of the entries. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/cfbc6868e2962e6e7d6b88e26a17006d0d399c510f5e3467e218d80505c2312c.jpg)


5. Click Edit and configure the local out settings as required. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/7ae2cb6d07c384321d7bb10a511dbd5dda979dae5fa7708d716befb7bb9595a8.jpg)


6. Click OK. 

7. Click Exit Multi-Select Mode to return to the normal view. 

# Configuring local out routing in the CLI

Some local out routing settings can only be configured using the CLI. 

# PING

IPv4 and IPv6 pings can be configured to use SD-WAN rules: 

```txt
execute ping-options use-sdwan {yes | no}  
execute ping6-options use-sd-wan {yes | no} 
```

# Traceroute

IPv4 traceroute can be configured to use SD-WAN rules: 

```txt
execute traceroute-options use-sdwan {yes | no} 
```

# Central management

Central management traffic can use SD-WAN rules or a specific interface: 

```txt
config system central-management
    set interface-select-method {auto | sdwan | specify}
    set interface <interface>
end 
```

# NTP server

NTP server traffic can use SD-WAN rules or a specific interface: 

```typescript
config system ntp config ntpserver edit id> set interface-select-method {auto | sdwan | specify} set interface <interface> next end end 
```

# DHCP proxy

DHCP proxy traffic can use SD-WAN rules or a specific interface: 

```txt
config system settings set dhcp-proxy-interface-select-method {auto | sdwan | specify} set dhcp-proxy-interface <interface>   
end 
```

dhcp-proxy-interface-selectmethod {auto | sdwan | specify} 

Select the interface selection method: 

l auto: Set the outgoing interface automatically (default). 

l sdwan: Set the interface by SD-WAN or policy routing rules. 

l specify: Set the interface manually. 

dhcp-proxy-interface <interface> 

Specify the outgoing interface. This option is only available and must be configured when interface-select-method is specify. 

# DHCP relay

DHCP relay traffic can use SD-WAN rules or a specific interface: 

```typescript
config system interface edit <interface> set dhcp-relay-interface-select-method {auto | sdwan | specify} set dhcp-relay-interface <interface> next end 
```

```txt
dhcp-relay-interface-select- Select the interface selection method: method{auto | sdwan | auto: Set the outgoing interface automatically (default). specify} sdwan: Set the interface by SD-WAN or policy routing rules. specify: Set the interface manually. 
```

```txt
dhcp-relay-interface Specify the outgoing interface. This option is only available and must be configured when interface-select-method is specify. 
```

# CA and local certificate renewal with SCEP

Certificate renewal with SCEP traffic can use SD-WAN rules or a specific interface: 

```txt
config vpn certificate setting
    set interface-select-method {auto | sdwan | specify}
    set interface <interface>
end 
```

# IPS TLS protocol active probing

TLS active probing can use SD-WAN rules or a specific interface: 

```tcl
config ips global
config TLS-active-probe
set interface-selection-method {auto | sdwan | specify}
set interface <interface>
set vdom <VDOM>
set source-ip <IPv4 address>
set source-ip6 <IPv6 address>
end
end 
```

```txt
interface-select-method Select the interface selection method:   
{auto | sdwan | specify} auto: Set the outgoing interface automatically (default). sdwan: Set the interface by SD-WAN or policy routing rules. .specify: Set the interface manually.   
interface <interface> Specify the outgoing interface. This option is only available and must be configured when interface-select-method is specify.   
vdom <VDOM> Specify the VDOM. This option is only available and must be configured when interface-select-method is sdwan or specify. 
```

<table><tr><td>source-ip &lt;IPv4 address&gt;</td><td>Specify the source IPv4 address. This option is only available and must be configured when interface-select-method is sdwan or specify.</td></tr><tr><td>source-ip6 &lt;IPv6 address&gt;</td><td>Specify the source IPv6 address. This option is only available and must be configured when interface-select-method is sdwan or specify.</td></tr></table>

# NetFlow and sFlow

NetFlow and sFlow can use SD-WAN rules or a specific interface. 

The netflow command is global, and utilized by the management VDOM. The vdom-netflow command is only available for non-management VDOMs. 

```typescript
config system {netflow | vdom-netflow}
    set interface-select-method {auto | sdwan | specify}
    set interface <interface>
end 
```

```txt
config system {sflow | vdom-sflow}
    config collectors
        edit <id>
            set interface-select-method {auto | sdwan | specify}
        set interface <interface>
    next
end
end 
```

```txt
interface-select-method Select the interface selection method: {auto | sdwan | specify} auto: Set the outgoing interface automatically (default). sdwan: Set the interface by SD-WAN or policy routing rules. specify: Set the interface manually.   
interface <interface> Specify the outgoing interface. This option is only available and must be configured when interface-select-method is specify. 
```

# FortiClient EMS

FortiClient EMS endpoint control traffic can use SD-WAN rules or a specific interface: 

```txt
config endpoint-control fitems  
edit 1  
    set status enable  
    set name ftems1  
    set interface-select-method {auto | sdwan | specify}  
    set interface <interface>  
next  
end 
```

# TACACS+

System log entries can be sent to external TACACS+ accounting servers. TACACS+ traffic can use SD-WAN rules or a specific IP address: 

```txt
config log tacacs+accounting setting set interface-select-method {auto | sdwan | specify} set source-ip <IP address>   
end 
```

# SNMP

SNMP Trap traffic can use SD-WAN rules or a specific interface: 

```shell
config system snmp community  
edit <id>  
    config hosts  
    edit <id>  
    set interface-select-method {auto | sdwan | specify}  
    next  
    end  
config system snmp user  
edit <user>  
    set interface-select-method {auto | sdwan | specify}  
    next  
end 
```

# Security

Effective security within Fortinet's SD-WAN architecture begins with grouping interfaces into logical zones, such as “overlay” and “underlay.” These zones allow administrators to apply tailored firewall rules and security profiles to sets of interfaces serving similar functions. Not only does this simplify configuration, but it also ensures consistency and clarity in enforcing security policies across the network. An additional benefit is a reduction in the needed firewall policies to secure the traffic. As SD-WAN intelligence will steer application traffic between multiple interfaces as link performance fluctuates, the member interfaces grouped into zones are then used as the destination in firewall policies. 

A critical principle of SD-WAN security is applying security at the originating site, particularly in hub-andspoke topologies. This “shift-left” approach helps organizations address vulnerabilities at the earliest stage possible, reducing both cost and risk. By catching threats before they propagate downstream, you minimize potential damage to connected systems and users. This is particularly clear when implementing ADVPN, where spoke to spoke traffic may bypass the hub FortiGate completely. Often hubs typically maintain permissive policies for transit traffic, but will still implement security for policies that protect and provide access to hosted workloads. 

Different traffic paths (e.g., direct internet access vs. corporate datacenter access) call for distinct security treatments. Rather than deploying a one-size-fits-all profiles, using purpose-built security profiles ensures that inspections are efficient and relevant. Mismatching security measures and traffic flows wastes 

resources and can create blind spots or increase false positives. Similarly, tuning each profile to reflect its target traffic type is essential. For example, a profile designed to protect a high-volume application server will have different thresholds, protocols, and inspection requirements compared to one safeguarding user web browsing. 

# Advanced configuration

The following topics provide instructions on SD-WAN advanced configuration: 

l HA on page 1388 

l SD-WAN with FGCP HA on page 1388 

l Configuring SD-WAN in an HA cluster using virtual VLAN switch on page 1395 

l Configuring SD-WAN in an HA cluster using internal hardware switches on page 1398 

l SD-WAN configuration portability on page 1402 

l SD-WAN segmentation over a single overlay on page 1408 

l SD-WAN segmentation over a single overlay using IPv6 on page 1425 

l Copying the DSCP value from the session original direction to its reply direction on page 1433 

l Matching BGP extended community route targets in route maps on page 1437 

l SD-WAN multi-PoP multi-hub large scale design and failover on page 1443 

l SD-WAN traffic shaping and QoS on page 1462 

See also Packet distribution for aggregate static IPsec tunnels in SD-WAN on page 2911. 

# HA

# SD-WAN with FGCP HA

This example shows how to convert a standalone FortiGate SD-WAN solution to a FGCP HA cluster with fullmesh WAN set up. This configuration allows you to load balance your internet traffic between multiple ISP links. It also provides redundancy for your internet connection if your primary ISP in unavailable, or if one of the FortiGates in the HA cluster fails. 

This example assumes that a standalone FortiGate has already been configured for SD-WAN by following the SD-WAN quick start on page 958. 

# Standalone FortiGate:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/bc0b8101eb6d8f4dbc78bed53dfa2b467bb06b492d05bbcb6411797d52899512.jpg)


# FGCP HA cluster:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/216ed7f07f2e3647763131e1a0ce1842b758a72247c3be0ccc4c76b16ebcf079.jpg)


The following devices are required to convert the topology to HA: 

l A second FortiGate that is the same model running the same firmware version. 

l Two switches for connecting each FortiGate's WAN interface to the corresponding ISP modem. 

Before you begin: 

l Ensure that the licenses and subscriptions on both HA members match. 

l Ensure that there are one or more ports reserved for HA heartbeat. 

l Ensure you have physical access to both HA members. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/5fa89f99877d04695b7759f8954faf4614a657abc41acd8e7bef48dee0cc9d36.jpg)


Enabling HA and re-cabling the WAN interfaces will cause network interruptions. 

This procedure should be performed during a maintenance window. 

# Configuring the standalone FortiGate for HA

After running the following commands, the FortiGate negotiates to establish an HA cluster. You might temporarily lose connectivity with the FortiGate as FGCP negotiations take place and the MAC addresses of the FortiGate interfaces are changed to HA virtual MAC addresses. 

This configurations sets the HA mode to active-passive. 

The ha1 and ha2 interfaces are configured as the heartbeat interfaces, with priorities set to 200 and 100 respectively. Setting different priorities for the heartbeat interfaces is a best practice, but is not required. 

If you have more than one cluster on the same network, each cluster should have a different group ID. 

Changing the group ID changes the cluster interface's virtual MAC addresses. If the group IP causes a MAC address conflict on your network, select a different group ID. 

Enabling override and increasing the device priority means that this FortiGate always becomes the primary unit. 

# To configure the standalone FortiGate for HA in the GUI:

1. Go to System $>$ Settings and change the Host name so that the FortiGate can be easily identified as the primary unit. 

2. Go to System > HA and configure the following options: 

<table><tr><td>Mode</td><td>Active-Passive</td></tr><tr><td>Device priority</td><td>250</td></tr><tr><td>Group name</td><td>My-cluster</td></tr><tr><td>Password</td><td>&lt;password&gt;</td></tr><tr><td>Heartbeat interfaces</td><td>ha1 and ha2</td></tr><tr><td>Heartbeat Interface Priority</td><td>port2 (ha1): 200
port3 (ha2): 100</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/36968f9d795e1bb5490ff1e7fd0c359548a7001072cc97d713b1eaa449466ec8.jpg)


Override and the group ID can only be configured from the CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/8716aa07c11d6cf9fb273d3a5b8180640ae032664038b31266314b85314732ab.jpg)


3. Click OK. 

Connectivity with the FortiGate will temporarily be lost. 

# To configure the standalone FortiGate for HA in the CLI:

1. Change the host name so that the FortiGate can be easily identified: 

```txt
config system global set hostname primary_FG end 
```

2. Configure HA: 

```txt
config system ha  
set mode a-p  
set group-id 100  
set group-name My-cluster  
set password <password>  
set priority 250  
set override enable  
set hbdev ha1 200 ha2 100  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/9743787515ad070d17b1d63d2faacdf1d1833d468834843f15d33a49db0d7088.jpg)


If HA mode does not start after running the above steps, ensure that none of the FortiGate's interfaces use DHCP or PPPoE addressing. 

# Configuring the secondary FortiGate for HA

The secondary FortiGate must be the same model and running the same firmware version as the primary FortiGate. The HA settings are the same as the for the primary unit, except the secondary device has a lower priority and override is not enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/77e39a81925e5643c93ef9e8427287e03fa367dca2f0d5ca627655ac6934c66f.jpg)


It is best practice to reset the FortiGate to factory default settings prior to configuring HA. This reduces the chance of synchronization problems. 

# execute factoryreset This operation will reset the system to factory default! Do you want to continue? (y/n) y 

This is unnecessary if the device is new from the factory. 

# To configure the secondary FortiGate for HA in the GUI:

1. Go to System $>$ Settings and change the Host name so that the FortiGate can be easily identified as the backup unit. 

2. Go to System > HA and configure the options the same as for the primary FortiGate, except with a lower priority: 

```txt
Mode Active-Passive Device priority 128 
```

<table><tr><td>Group name</td><td>My-cluster</td></tr><tr><td>Password</td><td>&lt;password&gt;</td></tr><tr><td>Heartbeat interfaces</td><td>ha1 and ha2</td></tr><tr><td>Heartbeat Interface Priority</td><td>port2 (ha1): 200
port3 (ha2): 100</td></tr></table>

3. Click OK. 

# To configure the secondary FortiGate for HA in the CLI:

1. Change the host name so that the secondary FortiGate can be easily identified: 

```txt
config system global set hostname secondary_FG end 
```

2. Configure HA: 

```txt
config system ha  
set mode a-p  
set group-id 100  
set group-name My-cluster  
set password <password>  
set priority 128  
set hbdev ha1 200 ha2 100  
end 
```

# Connecting the heartbeat interfaces between the FortiGates

# To connect and check the heartbeat interfaces:

1. Connect the heartbeat interfaces ha1 and ha2 between the primary and secondary FortiGate. 

a. An HA primary device is selected. Because the primary FortiGate has a higher priority and override enabled, it assumes the role of HA primary. 

b. The secondary FortiGate synchronizes its configuration from the primary device. 

2. Verify that the checksums match between the primary and secondary FortiGates: 

```txt
diagnose sys ha checksum cluster   
\(= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =   
ismanage_primary() \(= 1\) , is_root_primary \() = 1\)   
debugzone   
global:2b e9 81 38 c2 9d 4f db b7 0e 1f 49 42 c6 1e fb root:af a6 48 c5 c2 9a 8b 81 a5 53 fb 27 e9 ae 01 6a all:89 1f 63 77 48 8a 30 ee 57 06 ca eb 71 e6 8e ad   
checksum 
```

```txt
global: 2b e9 81 38 c2 9d 4f db b7 0e 1f 49 42 c6 1e fb root: af a6 48 c5 c2 9a 8b 81 a5 53 fb 27 e9 ae 01 6a all: 89 1f 63 77 48 8a 30 ee 57 06 ca eb 71 e6 8e ad 
```

```txt
=================================== FG5H0XXXXXXXXXXXXX1 
```

is Manage primary() $= 0$ , is_root_primary( $\text{一} = 0$ 

```txt
debugzone 
```

```txt
global: 2b e9 81 38 c2 9d 4f db b7 0e 1f 49 42 c6 1e fb 
```

```txt
root: af a6 48 c5 c2 9a 8b 81 a5 53 fb 27 e9 ae 01 6a 
```

```txt
all: 89 1f 63 77 48 8a 30 ee 57 06 ca eb 71 e6 8e ad 
```

```txt
checksum 
```

```txt
global: 2b e9 81 38 c2 9d 4f db b7 0e 1f 49 42 c6 1e fb 
```

```txt
root: af a6 48 c5 c2 9a 8b 81 a5 53 fb 27 e9 ae 01 6a 
```

```txt
all: 89 1f 63 77 48 8a 30 ee 57 06 ca eb 71 e6 8e ad 
```

If all of the cluster members have identical checksums, then their configurations are synchronized. If the checksums are not the same, wait for a few minutes, then repeat the command. Some parts of the configuration might take a significant amount of time to synchronize (tens of minutes). 

# Connecting other traffic interfaces

After the device configurations are synchronized, you can connect the rest of the traffic interfaces. Making these connections will disrupt traffic as cables are disconnected and reconnected. 

Switches must be used between the cluster and the ISPs, and between the cluster and the internal network, as shown in the topology diagram. 

# Checking cluster operations

The HA Status dashboard widget shows the synchronization status. Hover over the host names of each FortiGate in the widget to verify that they are synchronized and have the same checksum. 

To view more information about the cluster status, including the number of sessions passing through the cluster members, go to System $> H A$ . 

See Check HA synchronization status on page 3626 for more information. 

# Results

1. Browse the internet on a computer in the internal network. 

2. Go to Network $>$ SD-WAN and select the SD-WAN Zones tab to see the bandwidth, volume, and sessions for traffic on the SD-WAN interfaces. See Results on page 964 for details. 

3. Go to Dashboard $>$ Network, and expand the SD-WAN widget to see information about each interface, such as the number of sessions and the bit rate. 

<table><tr><td>Interface</td><td>Status</td><td>Sessions</td><td>Upload</td><td>Download</td></tr><tr><td colspan="5">sd-wan 3</td></tr><tr><td>wan1</td><td>49</td><td>190 bps</td><td>51 bps</td><td></td></tr><tr><td>wan2</td><td>33</td><td>2.97 kbps</td><td>6.75 kbps</td><td></td></tr><tr><td colspan="5">Updated: 14:30:42</td></tr></table>

# Testing HA failover

All traffic should currently be flowing through the primary FortiGate. If it becomes unavailable, traffic fails over to the secondary FortiGate. When the primary FortiGate rejoins the cluster, the secondary FortiGate continues to operate as the primary FortiGate. 

To test this, ping a reliable IP address from a computer in the internal network, and then power off the primary FortiGate. 

There will be a momentary pause in the ping results until traffic diverts to the backup FortiGate, allowing the ping traffic to continue: 

```txt
64 bytes from 184.25.76.114: icmp_seq=69 ttl=52 time=8.719 ms\  
64 bytes from 184.25.76.114: icmp_seq=70 ttl=52 time=8.822 ms\  
64 bytes from 184.25.76.114: icmp_seq=74 ttl=52 time=8.901 ms\  
Request timeout for icmp_seq 75\  
64 bytes from 184.25.76.114: icmp_seq=76 ttl=52 time=8.860 ms\  
64 bytes from 184.25.76.114: icmp_seq=77 ttl=52 time=9.174 ms\  
64 bytes from 184.25.76.114: icmp_seq=83 ttl=52 time=8.639 ms} 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/77a4de27f676508f823f619bd2f39fd130f611f3b41d27c834b097e58608bd04.jpg)


If you are using port monitoring, you can also unplug the primary FortiGate's internet facing interface to test failover. 

After the secondary FortiGate becomes the primary, you can log into the cluster using the same IP address as before the fail over. If the primary FortiGate is powered off, you will be logged into the backup FortiGate. Check the host name to verify what device you have logged into. The FortiGate continues to operate in HA mode, and if you restart the primary FortiGate, it will rejoin the cluster and act as the backup FortiGate. Traffic is not disrupted when the restarted FortiGate rejoins the cluster. 

You can also use the CLI to force an HA failover. See Force HA failover for testing and demonstrations on page 3656 for information. 

# Testing ISP failover

To test a failover of the redundant internet configuration, you need to simulate a failed internet connection to one of the ports. You can do this by disconnecting power from the wan1 switch, or by disconnecting the wan1 interfaces of both FortiGates from ISP1. 

After disconnecting, verify that users still have internet access 

l Go to Dashboard $>$ Network, and expand the SD-WAN widget. The Upload and Download columns for wan1 show that traffic is not going through that interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/34f2aca37f2c69445dc7a5eced641d0cc71b8241a86b2012b937c9a6723b2d9b.jpg)


l Go to Network $>$ SD-WAN and select the SD-WAN Zones tab. The Bandwidth, Volume, and Sessions tabs show that traffic is entirely diverted to wan2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/bb913cf6a24021bd2a3c9a984886b65bec69e7adf02b9f8c71a489dd27777bc4.jpg)


Users on the network should not notice the wan1 failure. If you are using the wan1 gateway IP address to connect to the administrator dashboard, it will appear as though you are still connecting through wan1. 

After verifying a successful failover, reestablish the connection to ISP1. 

# Configuring SD-WAN in an HA cluster using virtual VLAN switch

In this SD-WAN configuration, two FortiGates in an active-passive (A-P) HA pair are used to provide hardware redundancy. Instead of using external switches to provide a mesh network connection to the ISP routers, each FortiGate connects to an ISP and uses a virtual VLAN switch to connect to each other. Virtual VLAN switch mode allows 802.1Q VLANs to be assigned to it, and the configuration of one interface as a trunk port. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/5f0a3f8727d7964e4dd90bad09e5eca2ae9103a64e0b9c3a24e98384bb8b522e.jpg)


Only FortiGate models that support the virtual VLAN switch feature can be used for this solution. See Virtual VLAN switch on page 233 for details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/4f1f2a1ca53c953caec8ad66d6637fef731f706f6fb220c32fe2902c002e91c7.jpg)


# In this topology:

l An HA cluster of two FortiGate 40Fs is used as an example 

l The lan interface is broken up into lan1, lan2 and lan3 

l lan1 is connected between FGT_A and FGT_B and designated as a virtual VLAN switch trunk port 

l lan2 is used for HA heartbeat, connecting the two FortiGates in HA 

l lan3 is connected to the internal network 

l wan is connected to ISP1 on FGT_A 

l port A is connected to ISP on FGT_B 

Two VLANs are created (VLAN 10 and VLAN 20), and assigned to two VLAN switches. Each VLAN switch has the WAN interfaces (wan and port A) as its member. 

When FGT_A is the primary device, it reaches ISP1 directly via the local wan interface and reaches ISP2 via the trunk port towards FGT_B. Packets are tagged/untagged as VLAN 10 as it passes through the trunk before egressing on port A on FGT_B. 

When FGT_B is the primary device, it reaches ISP2 directly via the local port A interface and reaches ISP1 via the trunk port towards FGT_A. Packets are tagged/untagged as VLAN 20 as it passes through the trunk before egressing on the wan interface on FGT_A. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/3b17590c95f342bc79eb23d2c7ad34dab14fcc7cdbbeb8ecb719751a2d6c8e0f.jpg)


Using virtual VLAN switches for an SD-WAN HA configuration, as described in this example, requires fewer interfaces than the hardware switch configuration described in Configuring SD-WAN in an HA cluster using internal hardware switches on page 1398 

A virtual VLAN switch configuration with 2 WAN connections requires 5 interfaces. With 3 WAN connections, a total of 6 interfaces are required. 

For the internal hardware switch solution, each WAN connection requires a corresponding hardware switch interface. With 2 WAN connections, a total of 6 interfaces are needed. With 3 WAN connections, a total of 8 interfaces are needed. 

# HA failover

This is not a standard HA configuration with external switches. In the case of a device failure, one of the ISPs will no longer be available because the switch that is connected to it will be down. 

For example, if FGT_A loses power, HA failover will occur and FGT_B will become the primary unit. Its connection to VLAN 10 over the trunk port will be down, so it will be unable to connect to ISP 1. Its SD-WAN SLAs will be broken, and traffic will only be routed through ISP 2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/88903f7ce1d4af608bd6bf32dad9bd2b6df6101122f80ff68682730fb6b14fbe.jpg)


SD-WAN SLA health checks should be used to monitor the health of each ISP. HA link monitoring will not be possible, since at least one of the WAN interfaces will be down on each FortiGate at all times. 

# Configuration

In the configuration example, it is assumed HA A-P mode is already configured and FGT_A and FGT_B are in sync. 

# To configure the virtual VLAN switch, VLANs and interface settings in the GUI:

1. Enable Virtual VLAN switch from the GUI under the System $>$ Settings page. In the View Settings section, enable VLAN switch mode. Click Apply. 

2. Create a new VLAN switch and assign the wan interface in the GUI. 

a. Go to Network $>$ Interfaces and click Create New $>$ Interface. 

b. Enter the name ISP1 

c. Set the Type to VLAN Switch. 

d. Enter the VLAN ID 10. 

e. Click the $^ +$ and add the Interface Members. Select the interface wan. 

f. Configure the Address (192.168.10.99/24) and Administrative Access settings as needed. 

g. Click OK. 

3. Repeat the same steps for a new VLAN switch and assign the port A interface in the GUI. 

a. Go to Network $>$ Interfaces and click Create New $>$ Interface. 

b. Enter the name ISP2 

c. Set the Type to VLAN Switch. 

d. Enter the VLAN ID 20. 

e. Click the $^ +$ and add the Interface Members. Select the interface ‘a’. 

f. Configure the Address (192.168.20.99/24) and Administrative Access settings as needed. 

g. Click OK 

4. Designate an interface as the trunk port from the CLI: 

```txt
config system interface edit lan1 set trunk enable next end 
```

To configure the virtual VLAN switch, VLANs and interface settings in the CLI: 

```txt
config system global set virtual-switch-vlan enable   
end   
config system virtual-switch edit "ISP1" set physical-switch "sw0" set vlan 10 config port edit "wan" next end next edit "ISP2" set physical-switch "sw0" set vlan 20 config port edit "a" next end next end   
config system interface edit "ISP1" set vdom "root" set ip 192.168.10.99 255.255.255.0 set allowaccess ping set type hard-switch next edit "ISP2" set vdom "root" set ip 192.168.20.99 255.255.255.0 
```

```txt
set allowaccess ping set type hard-switch next end config system interface edit lan1 set trunk enable next end 
```

# To configure SD-WAN in the GUI:

1. On the FortiGate, go to Network > SD-WAN, select the SD-WAN Zones tab, and click Create New > SD-WAN Member. 

2. In the Interface dropdown, select ISP1. 

3. Leave SD-WAN Zone set to virtual-wan-link. 

4. Enter the Gateway address 192.168.10.1. 

5. Click OK. 

6. Repeat these steps to add the second interface (ISP2) with the gateway 192.168.20.1. 

7. Click Apply. 

8. Create a health check: 

a. Go to Network $>$ SD-WAN, select the Performance SLA tab, and click Create New. 

b. Set Name to GW_HC. 

c. Set Protocol to Ping and Servers to 8.8.8.8. 

d. Set Participants to All SD-WAN Members. 

e. Enable SLA Target and leave the default values. 

f. Click OK. 

9. Create SD-WAN rules as needed. The SLA health check can be used to determine when the ISP connections are in or out of SLA, and to failover accordingly. 

10. Configure your firewall policy as needed for the virtual-wan-link SD-WAN zone. 

# Configuring SD-WAN in an HA cluster using internal hardware switches

In this SD-WAN configuration, two FortiGates in an active-passive (A-P) HA pair are used to provide hardware redundancy. Instead of using external switches to provide a mesh network connection to the ISP routers, the FortiGates use their built-in hardware switches to connect to the ISP routers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/92bc3ec549865738f652af5a707c2ba66896bf5916e0c28faa77ff1cb4a9ad17.jpg)


Only FortiGate models that have hardware switches can be used for this solution. Ports in a software switch are not in a forwarding state when a FortiGate is acting as a secondary device in a A-P cluster. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/0d5110528c489d905dffc1ba0ea8ec8aee8dea6ad4c62021707e9cc6d862d3fa.jpg)


In this topology: 

l Two hardware switches are created, HD_SW1 and HD_SW2. 

l HD_SW1 is used to connect to ISP 1 Router and includes the internal1 and internal2 ports. 

l HD_SW2 is used to connect to ISP 2 Router and includes the internal3 and internal4 ports. 

l Another interface on each device is used as the HA heartbeat interface, connecting the two FortiGates in HA. 

The FortiGates create two hardware switches to connect to ISP 1 and ISP2. When FGT_A is the primary device, it reaches ISP 1 on internal1 in HD_SW1 and ISP 2 on internal4 in HD_SW2. When FGT_B is the primary device, it reaches ISP 1 on internal2 in HD_SW1 and ISP 2 on internal3 on HD_SW2. 

# HA failover

This is not a standard HA configuration with external switches. In the case of a device failure, one of the ISPs will no longer be available because the switch that is connected to it will be down. 

For example, If FGT_A loses power, HA failover will occur and FGT_B will become the primary unit. Its connection to internal2 on HD_SW1 will also be down, so it will be unable to connect to ISP 1. Its SD-WAN SLAs will be broken, and traffic will only be routed through ISP 2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/0e79b9f79d25b4846f72f4c23d7e48894a10dd9496b560d70f4d952786504413.jpg)


A link on a hardware switch cannot be monitored in HA monitor, so it is impossible to perform link failure when a port in either of the hardware switches fails. Performing a link failure is unnecessary in this configuration though, because any link failure on the hardware switch will be experienced by both cluster members. SD-WAN SLA health checks should be used to monitor the health of each ISP. 

# Failure on a hardware switch or ISP router

If a hardware switch or switch interface is down, or the ISP router is down, the SD-WAN can detect the broken SLA and continue routing to the other ISP. 

For example, if FGT_A is the primary unit, and ISP 2 Router becomes unreachable, the SLA health checks on SD-WAN will detect the broken SLA and cause traffic to stop routing to ISP 2. 

# Configuration

# To configure the HA A-P cluster with internal hardware switches:

1. Configure two FortiGates with internal switches in an A-P HA cluster (follow the steps in HA activepassive cluster setup on page 3601), starting by connecting the heartbeat interface. 

2. When the HA cluster is up, connect to the primary FortiGate's GUI. 

3. Remove the existing interface members from the default hardware switch: 

a. Go to Network $>$ Interfaces. 

b. In the LAN section, double-click the internal interface to edit it. 

c. In Interface Members, remove all of the interfaces 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/93d5307110f15188ffb6dd4e9fb6c5e3821e6b597d8026b9225d1ecf3b8d5b04.jpg)


d. Click OK. 

4. Configure the hardware switch interfaces for the two ISPs: 

a. Go to Network $>$ Interfaces and click Create New $>$ Interface. 

b. Enter a name (HD_SW1). 

c. Set Type to Hardware Switch. 

d. In Interface Members, add two interfaces (internal1 and internal2). 

e. Set IP/Netmask to 192.168.1.2/24. 

f. Configure the remaining settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/85313eb204df19bd6d6a1be049f25c438b6554f7941e48aebad3d29d994769d2.jpg)


g. Click OK. 

h. Repeat these steps to create a second hardware switch interface (HD_SW2) with two interface members (internal3 and internal4) and IP/Netmask set to 192.168.3.2/24. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/fc50f5698e1338906a0af837c9cb1f7bef799735521c934219f6c84ecb986830.jpg)


# To connect the devices as shown in the topology:

1. Connect the incoming interface to the internal switch on both FortiGates. 

2. On FGT_A, connect internal1 of HD_SW1 to ISP 1 Router. 

3. On FGT_B, connect internal3 of HD_SW2 to ISP 2 Router. 

4. For HD_SW1, connect FGT_A internal2 directly to FGT_B internal2. 

5. For HD_SW2, connect FGT_A internal4 directly to FGT_B internal4. 

# To configure SD-WAN:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/7431a532d2e3e9885f38d979a34ec415d1f4747b5cfb11594736aeb7f6deb53c.jpg)


The primary FortiGate makes all the SD-WAN decisions. 

1. On the primary FortiGate, go to Network $>$ SD-WAN, select the SD-WAN Zones tab, and click Create New > SD-WAN Member. 

2. In the Interface dropdown, select HD_SW1. 

3. Leave SD-WAN Zone set to virtual-wan-link. 

4. Enter the Gateway address 192.168.1.1. 

5. Click OK. 

6. Repeat these steps to add the second interface (HD_SW2) with the gateway 192.168.3.1. 

7. Click Apply. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/f5d0da73183998ef7aeeeb0c6941303207c3914ce294da0d5397a3eb877c3e7b.jpg)


8. Create a health check: 

a. Go to Network $>$ SD-WAN, select the Performance SLA tab, and click Create New. 

b. Set Name to GW_HC. 

c. Set Protocol to Ping and Servers to 8.8.8.8. 

d. Set Participants to All SD-WAN Members. 

e. Enable SLA Target and leave the default values. 

f. Click OK. 

9. Create SD-WAN rules as needed. The SLA health check can be used to determine when the ISP connections are in or out of SLA, and to failover accordingly. 

# SD-WAN configuration portability

When configuring SD-WAN, adding interfaces to members is optional. 

This allows the SD-WAN to be configured without associating any interfaces to SD-WAN members. It also allows a configuration to be copied directly from one device to another, without requiring the devices to have interfaces with the same names. 

After the configuration is created, add interfaces to the members make it functional. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/95cae34eb731db379186753b1763d74dcca3b5b6c83965cabcbabee6020dd38e.jpg)


# Example 1

In this example, we create a template with two SD-WAN members configured without assigned interfaces that are used in a performance SLA and SD-WAN rule. The template can be used to configure new devices, as in Example 2 on page 1406. Interfaces are then assigned to the members, and the configuration becomes active. 

# To create the SD-WAN members in the GUI:

1. Go to Network > SD-WAN, select the SD-WAN Zones tab, and click Create New $>$ SD-WAN Member. 

2. Leave all the settings set to their default values and click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/0a5a3873a9ed8bbaf1e7d21b1328842710f76d90f8706f05ff5edcb52235b1e1.jpg)


3. Repeat the above steps to create a second member. The empty members are listed on the SD-WAN Zones tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/b36dd56051e00a12bbbb604c82fd2118ecd1f3164250f18228387b1a2168ac77.jpg)


The members are disabled until interfaces are configured, but can still be used in performance SLAs and SD-WAN rules. 

# To create a performance SLA in the GUI:

1. Go to Network $>$ SD-WAN and select the Performance SLAs tab. 

2. Click Create New. 

3. Configure the performance SLA, specifying the empty members as participants. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/edc25fd7572e35ea3c6977d8a5ca967a3b2cc82c135cd6c2b9c93b86cc3a4bf5.jpg)


4. Click OK. 

# To create an SD-WAN rule in the GUI:

1. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

2. Configure the rule, adding both members to the Interface preference field: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/01e3f6e849969d604bde9b053eb9767980f22b21976a09ca37743bc9f877e8f3.jpg)


3. Click OK. 

# To assign interfaces to the SD-WAN members in the GUI:

1. Go to Network $>$ SD-WAN and select the SD-WAN Zones tab. 

2. Edit the first member 

3. Set Interface to an actual interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/0cadf996959769284d5812af09f6f761f39b5bb6ab59c16c41716d9d06887efa.jpg)


4. Click OK. 

5. Repeat the above steps to assign an interface to the second member. 

# To configure the SD-WAN in the CLI:

1. Create SD-WAN members: 

```txt
config system sdwan  
set status enable  
config members  
edit 1  
next  
edit 2  
next  
end  
end 
```

2. Create a health check (performance SLA): 

```txt
config system sdwan   
config health-check edit "office" set server "office365.com" set protocol http set sla-fail-log-period 300 set sla-pass-log-period 300 set members 21 config sla edit 1 set latency-threshold 300 set jitter-threshold 200 next edit 2 set link-cost-factor latency set latency-threshold 20 next end next 
```

```txt
end end 
```

3. Create a service (rule): 

```txt
config system sdwan  
config service  
edit 3  
set name "Office365"  
set mode sla  
set internet-service enable  
set internet-service-app-ctrl 33182  
config sla  
edit "office"  
set id 2  
next  
end  
set priority-members 1 2  
next  
end 
```

The SD-WAN configuration can now be used in as a template for new spokes, as in Example 2 on page 1406. 

# Example 2

In this example, the configuration from Example 1 is copied onto a new FortiGate. 

# Using the CLI console and the GUI

# To copy the SD-WAN configuration from the original FortiGate:

1. Optionally, change the console screen paging setting. See Screen paging on page 78 for details. 

2. Open the CLI console. 

3. If necessary, click Clear console to empty the console. 

4. Enter the following command: 

```txt
show system sdwan 
```

5. Either click Download and open the file in a text editor, or click Copy to clipboard and paste the content into a text editor. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/2dce533a102564f1879005d0720f95a81d598b5b1d8622967d2612d15d1eee6e.jpg)


6. Edit the CLI configuration as necessary. For example, the first line that shows the show command should be deleted, and the default health checks can be removed. 

7. If required, save the CLI configuration as a text file. 

# To paste the SD-WAN configuration onto a new FortiGate:

1. Copy the SD-WAN configuration from the text editor. 

2. On the new FortiGate, open the CLI console. 

3. Press $C t r I + v$ to paste the CLI commands. 

4. In necessary, press Enter to apply the last end command. 

The SD-WAN configuration is copied to the new FortiGate. 

If the interfaces do not exist, the SD-WAN members are created without interfaces, and are disabled until interfaces are configured. 

# To assign interfaces to the SD-WAN members:

1. Go to Network $>$ SD-WAN and select the SD-WAN Zones tab. 

2. Edit the first member 

3. Set Interface to an actual interface. 

4. Click OK. 

5. Repeat the above steps to assign an interface to the second member. 

# Using a terminal emulator

The following instructions use PuTTy. The steps may vary in other terminal emulators. 

# To copy the SD-WAN configuration from the original FortiGate:

1. Connect to the FortiGate. See Connecting to the CLI on page 70 for details. 

2. Enter the following command: 

show system sdwan 

3. Select the output, press $C t r I + c$ to copy it, and then paste it into a text editor. 

4. Edit the CLI configuration as necessary. For example, the default health checks can be removed. 

5. If required, save the CLI configuration as a text file. 

# To paste the SD-WAN configuration onto a new FortiGate:

1. Connect to the new FortiGate. See Connecting to the CLI on page 70 for details. 

2. Copy the SD-WAN configuration from the text editor. 

3. Right-click to paste the SD-WAN configuration. 

4. In necessary, press Enter to apply the last end command. 

The SD-WAN configuration is copied to the new FortiGate. 

If the interfaces do not exist, the SD-WAN members are created without interfaces, and are disabled until interfaces are configured. 

# SD-WAN segmentation over a single overlay

SD-WAN, VPN, and BGP configurations support L3 VPN segmentation over a single overlay. In these configurations, a hub and spoke SD-WAN deployment requires that branch sites, or spokes, are able to accommodate multiple companies or departments, and each company's subnet is separated by a different VRF. A subnet on one VRF cannot communicate with a subnet on another VRF between different branches, but can communicate with the same VRF. 

# SD-WAN options

# VRF-aware SD-WAN health checks

SD-WAN on the originating spoke can tag the health check probes with the correct VRF when transmitting to a multi-VRF tunnel. The hub can then forward the probes to the correct health check server in the same VRF as the hub. The IP version (addr-mode) can be either IPv4 or IPv6. 

```txt
config system sdwan  
config health-check  
edit <name>  
set vrf <vrf id>  
set source <address>  
next  
end  
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>vrf &lt;vrf id&gt;</td><td>Virtual Routing Forwarding ID.</td></tr><tr><td>source &lt;address&gt;</td><td>Source IP address used in the health-check packet to the server.</td></tr></table>

# Overlay stickiness

When a hub has multiple overlays, traffic received on one overlay should egress on the same overlay when possible. The service-sla-tie-break option ensures overlay stickiness. In SD-WAN service rules, options are available to ensure that traffic received in a zone stays in that zone. 

```txt
config system sdwan  
config zone  
edit <name>  
set service-sla-tie-break input-device  
next  
end  
config service  
edit <id>  
set input-zone <zone>  
set tie-break input-device  
next  
end  
end 
```

# Command

# Description

```txt
service-sla-tie-break input- Members that meet the SLA are selected by matching the input device. device 
```

```txt
input-zone <zone> 
```

```txt
Source input-zone name. 
```

```txt
tie-break input-device 
```

```txt
Members that meet the SLA are selected by matching the input device. 
```

# IPsec options

# Configurable rate limit for shortcut offers sent by the hub

By default, the hub sends a shortcut offer to a spoke every five seconds. If the hub continues to send offers that keep failing, and there are a large number of spokes, this can cause a high load on the hub. This setting makes the interval between shortcut offers configurable. 

```txt
config vpn ipsec phase1-interface edit <name> set auto-discovery-offer-interval <interval> next end 
```

# Command

# Description

```txt
auto-discovery-offer-interval<interval> 
```

```txt
Interval between shortcut offer messages, in seconds (1 - 300, default = 5). 
```

# Segmentation over a single overlay

Segmentation requires that VRF info is encapsulated within the IPsec VPN tunnel. This setting enables multi-VRF IPSEC tunnels. It is only applicable for forwarding traffic, and cannot be used for local-out traffic. 

```txt
config vpn ipsec phase1-interface edit <name> set encapsulation vpn-id-ipip next end 
```

# Command

# Description

encapsulation vpn-id-ipip VPN ID with IPIP encapsulation. 

# VPN configuration for BGP

The role of a VRF can be specified, along with other VRF details. Up to 252 VRFs can be configured per VDOM for any device. 

```tcl
config router bgp
config vrf
edit <vrf>
set role {standalone | ce | pe}
set rd <string>
set export-rt <route_target>
set import-rt <route_target>
set import-route-map <route_map>
config leak-target
edit <vrf>
set route-map <route-map>
set interface <interface>
next
end
next
end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>role {standalone | ce | pe}</td><td>VRF role: standalone, customer edge (CE), or provider edge (PE).</td></tr><tr><td>rd &lt;string&gt;</td><td>Route Distinguisher: AA|AA:NN. This option is only available when the role is CE.</td></tr><tr><td>export-rt &lt;route_target&gt;</td><td>List of export route target. This option is only available when the role is CE.</td></tr><tr><td>import-rt &lt;route_target&gt;</td><td>List of import route target. This option is only available when the role is CE.</td></tr><tr><td>import-route-map &lt;route_map&gt;</td><td>Import route map. This option is only available when the role is CE.</td></tr><tr><td>route-map &lt;route-map&gt;</td><td>Route map of VRF leaking.</td></tr><tr><td>interface &lt;interface&gt;</td><td>Interface that is used to leak routes to the target VRF.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/c017d8f9795b34981c08924042831d5611e7b63e7e81754d1c51247bb50e0fc1.jpg)


In FortiOS 7.0, config vrf was config vrf-leak, and config leak-target was config target. 

# Display BGP routes by VRF and neighbor

```txt
# diagnose ip router bgp set-filter vrf <vrf>
# diagnose ip router bgp set-filter neighbor <neighbor address>
# diagnose ip router bgp set-filter reset
# execute router clear bgp vpv4 unicast soft {in | out}
# get router info filter show
# get router info filter vrf {vrf | all} 
```

# Examples

In example 1, multiple companies (or departments of a company) share the ADVPN. Company A and company B each have two branches in two different locations. Company A's branches (A-1 and A-2) can talk to each other using the VPN shortcut, but not to company B's branches (B-1 and B-2). Likewise, company B's branches can talk to each other using the VPN shortcut, but not to company A's branches. Traffic can share the tunnels and shortcuts, but cannot be mixed up. 

Example 2 shows that performance SLA health checks can be sent from a spoke's VRF to the loopback on the hub that is in the same VRF. 

Example 3 shows that when traffic is ingress on the hub on one overlay, it will preferably egress on the same overlay. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/4d1f1051e232621a7c1cf648cb62ae065643644e4f5a6e927f79d3e5bd24fcae.jpg)


<table><tr><td>Device</td><td>Interface</td><td>IP Address</td></tr><tr><td rowspan="7">Hub</td><td>vd11-1011</td><td>11.11.11.11</td></tr><tr><td>vd11-1022</td><td>11.11.22.11</td></tr><tr><td>vd11-vlan1</td><td>11.1.1.1.11/24</td></tr><tr><td>tunnel p1</td><td>10.10.100.254</td></tr><tr><td>vd11-vlan2</td><td>11.1.2.1.11/24</td></tr><tr><td>tunnel p2</td><td>10.10.200.254</td></tr><tr><td>vd11-vlan10</td><td>100.1.1.1/24</td></tr><tr><td rowspan="6">Spoke 1</td><td>vd2-vlan12</td><td>12.1.1.2</td></tr><tr><td>tunnel vd2-1</td><td>10.10.100.2</td></tr><tr><td>vd2-vlan112</td><td>112.1.1.2</td></tr><tr><td>tunnel vd2-2</td><td>10.10.200.2</td></tr><tr><td>vd2-vlan22</td><td>22.1.1.2/24</td></tr><tr><td>vd2-vlan221</td><td>22.1.1.2/24</td></tr><tr><td rowspan="6">Spoke 2</td><td>vd3-vlan13</td><td>13.1.1.3</td></tr><tr><td>tunnel vd3-1</td><td>10.10.100.3</td></tr><tr><td>vd2-vlan113</td><td>113.1.1.3</td></tr><tr><td>tunnel vd3-2</td><td>10.10.200.3</td></tr><tr><td>vd3-vlan33</td><td>33.1.1.3/24</td></tr><tr><td>vd3-vlan331</td><td>33.1.1.3/24</td></tr></table>

# Example 1

In this example, two spokes each have two tunnels to the hub. 

l Each spoke has two VRFs behind it that can use the same IP address or subnets. 

l The computers in VRF1 behind spoke 1 can talk to the computers in VRF1 behind spoke 2, but not to any of the computers in the VRF2s behind either spoke. 

l The computers in VRF2 behind spoke 1 can talk to the computers in VRF2 behind spoke 2, but not to any of the computers in the VRF1s behind either spoke. 

# To configure the hub:

```tcl
config router bgp   
set as 65505   
set router-id 11.11.11.11   
set ibgp-multipath enable   
set additional-path enable   
set additional-path-vpvv4 enable   
set cluster-id 11.12.13.14   
set additional-path-select 3   
config neighbor-group edit "gr1" set capability-graceful_restart enable set capability-default-originate enable set next-hop-self-rr enable set soft-reconfiguration-vpvv4 enable set remote-as 65505 set additional-path both set additional-path-vpvv4 both set adv-additional-path 3 set route-reflector-client enable set route-reflector-client-vpvv4 enable next edit "gr2" set capability-graceful_restart enable set capability-default-originate enable set next-hop-self-rr enable set soft-reconfiguration-vpvv4 enable set remote-as 65505 set additional-path both set additional-path-vpvv4 both set adv-additional-path 3 set route-reflector-client enable set route-reflector-client-vpvv4 enable next end config neighbor-range edit 1 set prefix 10.10.100.0 255.255.255.0 set neighbor-group "gr1" next edit 2 set prefix 10.10.200.0 255.255.255.0 set neighbor-group "gr2" next 
```

```txt
end   
config network edit 12 set prefix 11.11.11.11 255.255.255.255 next edit 22 set prefix 11.11.22.11 255.255.255.255 next edit 10 set prefix 100.1.1.0 255.255.255.0 next edit 33 set prefix 11.1.1.0 255.255.255.0 next end config vrf edit "0" set role pe next edit "1" set role ce set rd "1:1" set export-rt "1:1" set import-rt "1:1" next edit "2" set role ce set rd "2:1" set export-rt "2:1" set import-rt "2:1" next end 
```

```txt
config vpn ipsec phase1-interface edit "p1" set type dynamic set interface "vd11-vlan1" set peertype any set net-device disable set proposal aes128-sha1 set add-route disable set dpd on-idle set dhgrp 5 set auto-discovery-sender enable set auto-discovery-offer-interval 10 set encapsulation vpn-id-ipip set psksecret \*\*\*\*\*\*\* set dpd-retryinterval 60 next edit "p2" set type dynamic 
```

```txt
set interface "vd11-vlan2"  
set peertype any  
set net-device disable  
set proposal aes128-sha1  
set add-route disable  
set dpd on-idle  
set dhgrp 5  
set auto-discovery-sender enable  
set auto-discovery-offer-interval 10  
set encapsulation vpn-id-ipip  
set psksecret ******  
set dpd-retryinterval 60  
next  
end 
```

```txt
config vpn ipsec phase2-interface edit "p1" set phase1name "p1" set proposal aes128-sha1 set dhgrp 5 next edit "p2" set phase1name "p2" set proposal aes128-sha1 set dhgrp 5 next end 
```


To configure a spoke:


```tcl
config router bgp  
set as 65505  
set router-id 2.2.2.2  
set ebgp-multipath enable  
set ibgp-multipath enable  
set network-import-check disable  
set additional-path enable  
set additional-path6 enable  
set additional-path-vpv4 enable  
set recursive next-hop enable  
set graceful_restart enable  
set additional-path-select 4  
config neighbor  
edit "10.10.100.254"  
set capability-dynamic enable  
set capability-graceful_restart-vpv4 enable  
set soft-reconfiguration enable  
set soft-reconfiguration-vpv4 enable  
set remote-as 65505  
set additional-path both  
set additional-path-vpv4 both 
```

```txt
set adv-additional-path 3   
next edit "10.10.200.254" set capability-dynamic enable set capability-graceful_restart-vpvv4 enable set soft-reconfiguration enable set soft-reconfiguration-vpvv4 enable set remote-as 65505 set additional-path both set additional-path-vpvv4 both set adv-additional-path 3   
next   
end   
config network edit 3 set prefix 22.1.1.0 255.255.255.0 next edit 4 set prefix 12.12.12.0 255.255.255.0 next   
end   
config vrf edit "0" set role pe next edit "1" set role ce set rd "1:1" set export-rt "1:1" set import-rt "1:1" next edit "2" set role ce set rd "2:1" set export-rt "2:1" set import-rt "2:1" next   
end   
end 
```

```txt
config vpn ipsec phase1-interface edit "vd2-1" set interface "vd2-vlan12" set peertype any set net-device enable set proposal aes128-sha1 set add-route disable set dhgrp 5 set idle-timeout enable set idle-timeoutinterval 5 set auto-discovery-receiver enable set encapsulation vpn-id-ipip 
```

```tcl
set remote-gw 11.1.1.11  
set psksecret ***  
next  
edit "vd2-2"  
set interface "vd2-vlan112"  
set peertype any  
set net-device enable  
set proposal aes128-sha1  
set add-route disable  
set dhgrp 5  
set auto-discovery-receiver enable  
set encapsulation vpn-id-ipip  
set remote-gw 11.1.2.11  
set psksecret ***  
next  
end 
```

```txt
config vpn ipsec phase2-interface edit "vd2-1" set phase1name "vd2-1" set proposal aes128-sha1 set dhgrp 5 set auto-negotiate enable next edit "vd2-2" set phase1name "vd2-2" set proposal aes128-sha1 set dhgrp 5 set auto-negotiate enable next end 
```

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
edit "SASE"  
next  
edit "zon2"  
next  
end  
config members  
edit 1  
set interface "vd2-1"  
set cost 10  
next  
edit 2  
set interface "vd2-2"  
set cost 20  
next  
end 
```

```txt
config health-check edit "ping" set server "11.11.11.11" set members 1 2 config sla edit 1 set latency-threshold 200 set jitter-threshold 50 next end next edit "1" set server "22.1.1.2" set vrf 1 set members 1 2 next end config service edit 2 set mode sla set dst "100-200" config sla edit "ping" set id 1 next end set priority-members 2 set use-shortcut-sla disable next edit 1 set name "test-tag" set mode sla set dst "001-100" config sla edit "ping" set id 1 next end set priority-members 1 2 next end 
```

# To check the spoke 1 routes:

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B\* 0.0.0.0/0 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11 vrf 0),   
04:42:57, [1/0] [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11 vrf 0),   
04:42:57, [1/0]   
B 1.1.1.1/32 [200/0] via 11.1.1.1 [2] (recursive via 12.1.1.1, vd2-vlan12), 04:42:57, [1/0] 

```txt
B 1.222.222.222/32 [200/0] via 11.1.1.1 [2] (recursive via 12.1.1.1, vd2-vlan12), 04:42:57, [1/0]  
B 11.11.11.11/32 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11 vrf 0), 04:42:57, [1/0]  
[200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11 vrf 0), 04:42:57, [1/0]  
B 33.1.1.0/24 [200/0] via 10.10.100.254 [2] (recursive via vd2-1 tunnel 11.1.1.11 vrf 0), 04:42:57, [1/0]  
[200/0] via 10.10.200.254 [2] (recursive via vd2-2 tunnel 11.1.2.11 vrf 0), 04:42:57, [1/0]  
B 100.1.1.0/24 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11 vrf 0), 04:42:57, [1/0]  
[200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2. 
```


VRF1 routes:


```txt
get router info filter vrf 1   
# get router info routing-table bgp   
Routing table for VRF=1   
B V 33.1.1.0/24 [200/0] via 10.10.100.3 [2] (recursive via vd2-1 tunnel 11.1.1.11 vrf 0),   
04:44:11, [1/0] [200/0] via 10.10.200.3 [2] (recursive is directly connected, vd2-2_0),   
04:44:11, [1/0] 
```

# To test the configuration on shortcut 1:

1. From VRF1 of spoke 1 ping VRF1 of spoke 2 and from VRF2 of spoke 1 ping VRF2 spoke 2. Both VRF1 and VRF2 source and destination IP addresses are the same, so you can see how the traffic is isolated 

2. Check sessions on spoke 1: 

The output vd=<vdom ID>:<VRF ID> indicates that sessions are created in and stay in the corresponding VRFs. 

l User at 22.1.1.22 in VRF1 on spoke 1 pings 33.1.1.33 in VRF1 on spoke2. 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=21 expire=42 timeout=0 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper= 
```

per_ip_shaper=   
class_id $\equiv$ 0 ha_id $= 0$ policy_dir $= 0$ tunnel=/ vlan_cos $= 0 / 255$ state $\equiv$ may_dirty   
statistic(bytes/packets/allow_err): org $= 420 / 5 / 1$ reply $= 420 / 5 / 1$ tuples $= 2$ tx speed(Bps/kbps): $0 / 0$ rx speed(Bps/kbps): $0 / 0$ origin->sink: org pre->post, reply pre->post dev $= 89\rightarrow >131 / 131\rightarrow >89$ gwy $= 10.10.200.3 / 22.1.1.22$ hook $\equiv$ pre dir $\equiv$ org act $\equiv$ noop 22.1.1.22:48417->33.1.1.33:8(0.0.0.0:0)   
hook $\equiv$ post dir $\equiv$ reply act $\equiv$ noop 33.1.1.33:48417->22.1.1.22:0(0.0.0.0:0)   
src_mac $\equiv$ 02:4c:a5:fc:6a:7f   
misc $\equiv$ 0 policy_id $= 1$ pol_uuididx $= 566$ auth_info $\equiv$ 0 chk_client_info $\equiv$ 0 vd $\equiv$ 1:1   
serial $= 00092$ eee tos $\equiv$ ff/ff app_list $\equiv$ 0 app $\equiv$ 0 url_cat $\equiv$ 0   
sdwan_mbr_seq $\equiv$ 0 sdwan_service_id $\equiv$ 1   
rpdb_link_id $\equiv$ ff000001 ngfwid=n/a   
npu_state $= 0\times 5040001$ no_offload   
no_ofld_reason: disabled-by-policy non-npu-intf 

l User at 22.1.1.22 in VRF2 on spoke 1 pings 33.1.1.33 in VRF2 on spoke2: 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=4 expire=56 timeout=0 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty  
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2  
tx speed(Bps/kbps): 39/0 rx speed(Bps/kbps): 39/0  
origin->sink: org pre->post, reply pre->post dev=113->131/131->113  
gwy=10.10.200.3/22.1.1.22  
hook=pre dir=org act=noop 22.1.1.22:55841->33.1.1.33:8(0.0.0.0:0)  
hook=post dir-reply act=noop 33.1.1.33:55841->22.1.1.22:0(0.0.0.0:0)  
src_mac=02:4c:a5:fc:6a:7f  
misc=0 policy_id=1 pol_uuididx=566 auth_info=0 chk_client_info=0 vd=1:2  
serial=00092f77 tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=1  
rpdb_link_id=ff00001 ngfwid=n/a  
npu_state=0x5040001 no_offload  
no_ofld_reason: disabled-by-policy non-npu-intf 
```

3. Check sessions on spoke 2: 

The output vd $=$ <vdom ID>:<VRF ID> indicates that sessions are created in and stay in the corresponding VRFs. 

l User at 22.1.1.22 in VRF1 on spoke 1 pings 33.1.1.33 in VRF1 on spoke 2: 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=11 expire=49 timeout=0 flags=00000000  
socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper= 
```

```python
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty npu  
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2  
tx speed(Bps/kbps): 14/0 rx speed(Bps/kbps): 14/0  
origin->sink: org pre->post, reply pre->post dev=132->92/92->132 gwy=33.1.1.33/10.10.200.2  
hook=pre dir=org act=noop 22.1.1.22:27733->33.1.1.33:8(0.0.0.0:0)  
hook=post dir-reply act=noop 33.1.1.33:27733->22.1.1.22:0(0.0.0.0:0)  
misc=0 policy_id=1 pol_uuididx=630 auth_info=0 chk_client_info=0 vd=6:1  
serial=000a29fd tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=00000000 ngfwid=n/a  
npu_state=0x4000001 no_offload  
npu info: flag=0x00/0x82, offload=0/0, ip_s_offload=0/0, epid=0/0, ipid=0/0,  
vlan=0x0000/0x0000  
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0  
no_ofld_reason: disabled-by-policy 
```

l User at 22.1.1.22 in VRF2 on spoke 1 pings 33.1.1.33 in VRF2 on spoke 2: 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=17 expire=43 timeout=0 flags=00000000  
socketype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cost=0/255  
state=may_dirty npu  
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2  
tx speed(Bps/kbps): 9/0 rx speed(Bps/kbps): 9/0  
orgin->sink: org pre->post, reply pre->post dev=132->115/115->132  
gwy=33.1.1.33/10.10.200.2  
hook=pre dir=org act=noop 22.1.1.22:24917->33.1.1.33:8(0.0.0.0:0)  
hook=post dir=reply act=noop 33.1.1.33:24917->22.1.1.22:0(0.0.0.0:0)  
dst_mac=02:4c:a5:fc:6a:7f  
misc=0 policy_id=1 pol_uuididx=630 auth_info=0 chk_client_info=0 vd=6:2  
serial=000a29ca tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x4000001 no_offload  
npu info: flag=0x00/0x82, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0,  
vlan=0x0000/0x0000  
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0  
no_ofld_reason: disabled-by-policy 
```

# To test the configuration on shortcut 2:

1. From VRF1 of spoke 1 ping VRF1 of spoke 2 and from VRF2 of spoke 1 ping VRF2 spoke 2. Both VRF1 and VRF2 source and destination IP addresses are the same, so you can see how the traffic is isolated 

2. Check sessions on spoke 1: 

The output vd $=$ <vdom ID>:<VRF ID> indicates that sessions are created in and stay in the corresponding VRFs. 

l User at 22.1.1.22 in VRF1 on spoke 1 pings 33.1.1.133 in VRF1 on spoke 2: 

```ini
# diagnose sys session listsession info: proto=1 proto_state=00 duration=17 expire=45
timeout=0 flags=0000000 socktype=0 sockport=0 avidx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=336/4/1 reply=336/4/1 tuples=2
tx speed(Bps/kbps): 19/0 rx speed(Bps/kbps): 19/0
origin->sink: org pre->post, reply pre->post dev=89->137/137->89 gwy=10.10.200.3/22.1.1.22
hook=pre dir=org act=noop 22.1.1.22:25968->33.1.1.133:8(0.0.0.0:0)
hook=post dir-reply act=noop 33.1.1.133:25968->22.1.1.22:0(0.0.0.0:0)
src_mac=02:4c:a5:fc:6a:7f
misc=0 policy_id=1 pol_uuididx=566 auth_info=0 chk_client_info=0 vd=1:1
serial=000aa475 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=2
rpdb_link_id=ff000002 ngfwid=n/a
npu_state=0x5040001 no_offload
no_ofld_reason: disabled-by-policy non-npu-intf 
```

l User at 22.1.1.22 in VRF2 on spoke 1 pings 33.1.1.133 in VRF2 on spoke 2: 

```txt
# diagnose sys session listsession info: proto=1 proto_state=00 duration=8 expire=53  
timeout=0 flags=00000000 socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty  
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2  
tx speed(Bps/kbps): 30/0 rx speed(Bps/kbps): 30/0  
origin->sink: org pre->post, reply pre->post dev=113->137/137->113  
gwy=10.10.200.3/22.1.1.22  
hook=pre dir=org act=noop 22.1.1.22:28528->33.1.1.133:8(0.0.0.0:0)  
hook=post dir-reply act=noop 33.1.1.133:28528->22.1.1.22:0(0.0.0.0:0)  
src_mac=02:4c:a5:fc:6a:7f  
misc=0 policy_id=1 pol_uuididx=566 auth_info=0 chk_client_info=0 vd=1:2  
serial=000aa49f tos=ff/ff app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=2  
rpdb_link_id=ff00002 ngfwid=n/a  
npu_state=0x5040001 no_offload  
no_ofld_reason: disabled-by-policy non-npu-intf 
```

3. Check sessions on spoke 2: 

The output vd=<vdom ID>:<VRF ID> indicates that sessions are created in and stay in the corresponding VRFs. 

l User at 22.1.1.22 in VRF1 on spoke 1 pings 33.1.1.133 in VRF1 on spoke 2: 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=24 expire=38 timeout=0 flags=00000000 
```

socktype $= 0$ sockport $\coloneqq 0$ av_idx $\coloneqq 0$ use $= 3$ origin-shaper $=$ reply-shaper $=$ per_ip_shaper $=$ class_id $= 0$ ha_id $= 0$ policy_dir $= 0$ tunnel=/ vlan_cos $= 0 / 255$ state $\equiv$ may_dirty npu   
statistic(bytes/packets/allow_err): org $= 336 / 4 / 1$ reply $= 336 / 4 / 1$ tuples $= 2$ tx speed(Bps/kbps): 13/0 rx speed(Bps/kbps): 13/0   
organ->sink: org pre->post, reply pre->post dev $= 138 - > 92 / 92 - > 138$ gwy $= 33.1.1.133 / 10.10.200.2$ hook $\equiv$ pre dir $\equiv$ org act $\equiv$ noop 22.1.1.22:25968->33.1.1.133:8(0.0.0.0:0)   
hook $\equiv$ post dir $\equiv$ reply act $\equiv$ noop 33.1.1.133:25968->22.1.1.22:0(0.0.0.0:0)   
misc $= 0$ policy_id $= 1$ pol_uuididx $= 630$ auth_info $\equiv 0$ chk_client_info $\equiv 0$ vd $= 6:1$ serial $= 000aa476$ tos $= \mathrm{ff} / \mathrm{ff}$ app_list $= 0$ app $= 0$ url_cat $= 0$ rpdb_link_id $= 00000000$ ngfwid=n/a   
npu_state $= 0\times 4000001$ no_offload   
npu info: flag $= 0\times 00 / 0\times 82$ , offload $= 0 / 0$ , ips_offload $= 0 / 0$ , epid $= 0 / 0$ , ipid $= 0 / 0$ .   
vlan $= 0\times 0000 / 0\times 0000$ vlifid $= 0 / 0$ , vtag_in $= 0\times 0000 / 0\times 0000$ in_npu $= 0 / 0$ , out_npu $= 0 / 0$ , fwd_en $= 0 / 0$ , qid $= 0 / 0$ no_ofld_reason: disabled-by-policy 

l User at 22.1.1.22 in VRF2 on spoke 1 pings 33.1.1.133 in VRF2 on spoke2: 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=15 expire=46 timeout=0 flags=00000000  
socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty npu  
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2  
tx speed(Bps/kbps): 16/0 rx speed(Bps/kbps): 16/0  
origin->sink: org pre->post, reply pre->post dev=138->115/115->138  
gwy=33.1.1.133/10.10.200.2  
hook=pre dir=org act=noop 22.1.1.22:28528->33.1.1.133:8(0.0.0.0:0)  
hook=post dir-reply act=noop 33.1.1.133:28528->22.1.1.22:0(0.0.0.0:0)  
misc=0 policy_id=1 pol_uuididx=630 auth_info=0 chk_client_info=0 vd=6:2  
serial=000aa4a0 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x4000001 no_offload  
npu info: flag=0x00/0x82, offload=0/0, ip_s_offload=0/0, epid=0/0, ipid=0/0,  
vlan=0x0000/0x0000  
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0  
no_ofld_reason: disabled-by-policy 
```

# Example 2

In this example, SLA health checks are sent from a spoke's VRF to the loopback on the hub that is in the same VRF. 

# To configure the health check:

```txt
config system sdwan config health-check edit "1" set server "11.11.22.11" set vrf 1 set source 22.1.1.2 set members 1 2 config bla edit 1 set latency-threshold 200 set jitter-threshold 50 next end next end 
```

# To check the health check status:

```txt
# diagnose sys sdwan health-check status 1
Health Check(1):
Seq(1 vd2-1): state(alive), packet-loss(0.000%) latency(0.023), jitter(0.002), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1
Seq(2 vd2-2): state(alive), packet-loss(0.000%) latency(0.022), jitter(0.002), mos(4.404),
bandwidth-up(0), bandwidth-dw(0), bandwidth-bi(0) sla_map=0x1 
```

# Example 3

In this example, when traffic from spoke 1 arrives at the hub on tunnel 1, it will egress the hub on tunnel 1 to go to other spokes. If traffic arrives on tunnel 2, it will egress on tunnel 2, and not tunnel 1. 

# To configure SD-WAN on the hub:

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
set service-sla-tie-break input-device  
next  
end  
config members  
edit 1  
set interface "p1"  
next  
edit 2  
set interface "p2"  
next  
end 
```

```txt
config health-check edit "1" set server "22.1.1.2" set members 1 2 config sla edit 1 next end next end config service edit 1 set mode sla set dst "all" config sla edit "1" set id 1 next end set priority-members 1 2 set tie-break input-device next end end 
```

# To verify that traffic stays in the same overlay on ingress and egress on the hub:

1. Confirm that the SD-WAN service rule has Tie break set to input-device so that, when SLAs are met on all of the members, traffic prefers to egress on the same member as the input device: 

# diagnose sys sdwan service4   
Service(1): Address Mode(IPV4) flags $= 0x200$ use-shortcut-sla   
Tie break: input-device Gen(1), TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ , Protocol(0: 1->65535), Mode(sla),sla-compare-order Members(2): 1: Seq_num(1 p1), alive, sla(0x1),gid(0),cfg_order(0),local cost(0), selected 2:Seq_num(2 p2), alive, sla(0x1),gid(0),cfg_order(1),local cost(0), selected Dst address(1): 0.0.0.0-255.255.255.255 

2. Use diagnose sniffer packet commands to verify that traffic ingress and egress are on the same overlay. 

# SD-WAN segmentation over a single overlay using IPv6

IPv6 is supported for SD-WAN segmentation over a single overlay. This allows seamless communication between IPv6 devices within virtual routing and forwarding (VRF) overlay networks, benefiting organizations transitioning to IPv6 or operating in a dual-stack environment. 

# Example

In this example, multiple companies (or departments of a company) share the ADVPN. Company A and company B each have two branches in two different locations. Company A's branches (A-1 and A-2) can talk to each other using the VPN shortcut, but not to company B's branches (B-1 and B-2). Likewise, company B's branches can talk to each other using the VPN shortcut, but not to company A's branches. Traffic can share the tunnels and shortcuts, but cannot be mixed up. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/2e9d783e14db7a722b0517e1d6a87389446ae53fd7f80e10cd4505795dcee281.jpg)


In this example, two spokes each have two tunnels to the hub. 

l Each spoke has two VRFs behind it that can use the same IP address or subnets. 

l The computers in VRF1 behind spoke 1 can talk to the computers in VRF1 behind spoke 2, but not to any of the computers in the VRF2s behind either spoke. 

l The computers in VRF2 behind spoke 1 can talk to the computers in VRF2 behind spoke 2, but not to any of the computers in the VRF1s behind either spoke. 

l Loopback addresses are used for communication between the spokes and the hub instead of tunnel IP address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/49c8ae2c62ea4b9bd690b0590e177724483e5aff62d72b66996726bb3e95ca80.jpg)


The exchange-ip-addr6 option allows a loopback IPv6 address to be exchanged between the spokes and the hub in a network. This means that instead of using the tunnel IP address, which is typically used for communication, the loopback IPv6 address is used. 

See config router bgp and config router route-map in the CLI Reference for a comprehensive list of commands. 

# To configure the hub:

# 1. Configure the BGP settings:

```tcl
config router bgp  
set as 65100  
set router-id 10.200.1.1  
set keepalive-timer 5  
set holdtime-timer 15  
set ibgp-multipath enable  
set network-import-check disable  
set additional-path6 enable  
set additional-path-vpv6 enable  
set additional-path-select6 4  
config neighbor-group  
edit "EDGEv6"  
set advertisement-interval 1  
set activate disable  
set activate-vpv4 disable  
set capability-graceful_restart enable  
set next-hop-self-rr6 enable  
set soft-reconfiguration6 enable  
set remote-as 65100  
set update-source "vd11-lo1"  
set additional-path6 both  
set adv-additional-path6 4  
set route-reflector-client6 enable  
set route-reflector-client-vpv6 enable  
next  
end  
config neighbor-range6  
edit 2  
set prefix6 2001::10:200:1:0/112  
set neighbor-group "EDGEv6"  
next  
end  
config network6  
edit 1  
set prefix6 2001::10:200:1:0/112  
next  
end  
config vrf6  
edit "0"  
set role pe  
next  
edit "1"  
set role ce  
set rd "1:1"  
set export-rt "1:1"  
set import-rt "1:1"  
next  
edit "2" 
```

```batch
set role ce set rd "2:1" set export-rt "2:1" set import-rt "2:1" next end end 
```

2. Configure the IPsec phase 1 interface settings: 

```txt
config vpn ipsec phase1-interface edit "p1" set type dynamic set interface "vd11-vlan1" set Ike-version 2 set peertype any set net-device disable set exchange-ip-addr6 2001::10:200:1:1 set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set dpd on- idle set npu-offload disable set dhgrp 5 set auto-discovery-sender enable set encapsulation vpn-id-ipip set psksecret \*\*\*\*\*\*\*\*\* set dpd-retryinterval 60 next edit "p111" set type dynamic set interface "vd11-vlan11" set Ike-version 2 set peertype any set net-device disable set exchange-ip-addr6 2001::10:200:1:1 set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disabled set dpd on- idle set npu-offload disable set dhgrp 5 set auto-discovery-sender enable set encapsulation vpn-id-ipip set psksecret \*\*\*\*\*\*\*\*\* set dpd-retryinterval 60 next end 
```

3. Configure the IPsec phase 2 interface settings: 

```txt
config vpn ipsec phase2-interface edit "p1-v6" set phase1name "p1" set proposal aes128-sha1 set replay disable set src-addr-type subnet6 set dst-addr-type subnet6 next edit "p111-v6" set phase1name "p111" set proposal aes128-sha1 set replay disable set src-addr-type subnet6 set dst-addr-type subnet6 next end 
```

# To configure a spoke:

1. Configure the BGP settings: 

```tcl
config router bgp  
set as 65100  
set router-id 10.200.1.100  
set keepalive-timer 5  
set holdtime-timer 15  
set ibgp-multipath enable  
set additional-path enable  
set additional-path-vpv6 enable  
set recursive next-hop enable  
set tag-resolve-mode merge  
set graceful_restart enable  
set additional-path-select6 4  
config neighbor  
edit "2001::10:200:1:1"  
    set advertisement-interval 1  
    set activate disable  
    set activate-vpv4 disable  
    set capability-dynamic enable  
    set capability-graceful_restart6 enable  
    set capability-graceful_restart-vpv6 enable  
    set soft-reconfiguration6 enable  
    set remote-as 65100  
    set route-map-in6 "tag"  
    set route-map-in-vpv6 "tag"  
    set connect-timer 10  
    set update-source "vd2-lo1"  
    set additional-path both  
    set additional-path-vpv6 both  
    next  
end  
config network6 
```

```txt
edit 1 set prefix6 2001:22::/64 next edit 2 set prefix6 2001::10:200:1:100/128 next end config vrf6 edit "0" set role pe next edit "1" set role ce set rd "1:1" set export-rt "1:1" set import-rt "1:1" next edit "2" set role ce set rd "2:1" set export-rt "2:1" set import-rt "2:1" next end 
```

2. Configure the IPsec phase 1 interface settings: 

```txt
config vpn ipsec phase1-interface edit "vd2-1" set interface "vd2-vlan12" set Ike-version 2 set peertype any set net-device enable set exchange-ip-addr6 2001::10:200:1:100 set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set add-route disable set npu-offload disable set dhgrp 5 set auto-discovery-receiver enable set encapsulation vpn-id-ipip set remote-gw 11.1.1.11 set psksecret \*\*\*\*\*\*\*\* next edit "vd2-2" set interface "vd2-vlan112" set Ike-version 2 set peertype any set net-device enable set exchange-ip-addr6 2001::10:200:1:100 set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 
```

```txt
chacha20poly1305-prfsha256 set add-route disable set npu-offload disable set dhgrp 5 set auto-discovery-receiver enable set encapsulation vpn-id-ipip set remote-gw 111.1.1.11 set psksecret \*\*\*\*\*\*\* next   
end 
```

3. Configure the IPsec phase 2 interface settings: 

```txt
config vpn ipsec phase2-interface edit "vd2-1-6" set phase1name "vd2-1" set proposal aes128-sha1 set dhgrp 5 set replay disable set auto-negotiate enable set src ADDR-type subnet6 set dst ADDR-type subnet6 next edit "vd2-2-6" set phase1name "vd2-2" set proposal aes128-sha1 set dhgrp 5 set replay disable set auto-negotiate enable set src ADDR-type subnet6 set dst ADDR-type subnet6 next end 
```

4. Configure the SD-WAN settings: 

```tcl
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "vd2-1"  
set cost 10  
next  
edit 2  
set interface "vd2-2"  
set cost 20  
next  
end 
```

```txt
config health-check  
edit "ping6"  
set addr-mode ipv6  
set server "2001::10:200:1:1"  
set source6 2001::10:200:1:100  
set members 1 2  
config sla  
edit 1  
next  
end  
next  
end  
config service  
edit 61  
set addr-mode ipv6  
set priority-members 1  
set dst6 "6001-100"  
next  
edit 62  
set addr-mode ipv6  
set priority-members 2  
set dst6 "6100-200"  
next  
end 
```


To check the spoke 1 routes:


get router info6 routing-table bgp   
Routing table for VRF=0   
B 2001::10:200:1:0/112 [200/0] via 2001::10:200:1:1 tag 100 (recursive via vd2-1 tunnel ::11.1.1.11), 1d15h41m   
(recursive via vd2-2 tunnel ::111.1.1.11), 1d15h41m, [1024/0]   
B 2001::10:200:1:101/128 [200/0] via 2001::10:200:1:1 tag 100 (recursive via vd2-1 tunnel ::11.1.1.11), 1d15h41m   
(recursive via vd2-2 tunnel ::111.1.1.11), 1d15h41m, [1024/0]   
Routing table for VRF=1   
B V 2001:33::/64 [200/0] via 2001::10:200:1:101 tag 100 (recursive via vd2-1 tunnel ::11.1.1.11), 1d15h41m   
(recursive via vd2-2 tunnel ::111.1.1.11), 1d15h41m, [1024/0]   
Routing table for VRF=2   
B V 2001:33::/64 [200/0] via 2001::10:200:1:101 tag 100 (recursive via vd2-1 tunnel ::11.1.1.11), 1d15h41m   
(recursive via vd2-2 tunnel ::111.1.1.11), 1d1 $5\mathrm{h}4\mathrm{l}\mathrm{m},$ [1024/0] 

# To test the configuration on shortcut 1:

1. From VRF1 of spoke 1, ping VRF1 of spoke 2. 

2. From VRF2 of spoke 1, ping VRF2 spoke 2. Both VRF1 and VRF2 source and destination IP addresses are the same, so you can see how the traffic is isolated. 

3. Verify the session list: 

```txt
# diagnose sys session6 list  
session6 info: proto=58 proto_state=00 duration=3 expire=59 timeout=0 refresh_dir=both  
flags=00000000 sockport=0 socktype=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/0  
state=may_dirty  
statistic(bytes/packets/allow_err): org=416/4/0 reply=416/4/0 tuples=2  
tx speed(Bps/kbps): 136/1 rx speed(Bps/kbps): 136/1  
origin->sink: org pre->post, reply pre->post dev=100->223/223->100  
hook=pre dir=org act=noop 2001:22::55:398->2001:33::44:128(::::0)  
hook=post dir-reply act=noop 2001:33::44:398->2001:22::55:129(::::0)  
src_mac=02:4c:a5:fc:77:6f  
misc=0 policy_id=1 pol_uuididx=1070 auth_info=0 chk_client_info=0 vd=3:2  
serial=0001104d tos=ff/ff ips_view=0 app_list=0 app=0 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=61  
rpdb_link_id=ff00003d ngfwid=n/a  
npu_state=0x1040001 no_offload  
no_ofld_reason: disabled-by-policy non-npu-intf  
total session6: 1 
```

In the output, vd=<vdom_ID>:<VRF_ID> indicates that sessions are created in and stay in the corresponding VRFs. 

# Copying the DSCP value from the session original direction to its reply direction

In an SD-WAN scenario when DSCP tags are used to mark traffic from the spoke to the hub, it is sometimes desirable for the hub to mark the reply traffic with the same DSSP tags. The diffserv-copy setting in firewall policy configurations allows the DSCP tag to be copied to the reply direction. 

```txt
config firewall policy edit <id> set diffserv-copy {enable | disable} next end 
```

# Example

The use cases in this example are for a hub and spoke SD-WAN deployment. Traffic from the spoke (either real traffic or SLA health check probes) can be marked with a certain DSCP tag when leaving the spoke. QoS may be applied by an upstream device based on the DSCP tag. When the traffic arrives on the hub, the hub may also want to mark the reply traffic to the spoke with the same DSCP tag. This would allow QoS to be applied to the traffic in the reply direction as well, which is traffic in the hub to spoke direction associated with the same session in the spoke to hub direction. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/f4be3f340ef16190b2f048ab9a8dff708f3f9a388d862aa9c06ddcd49c6a2ec2.jpg)


While this topology simplifies the SD-WAN deployment into a single hub and spoke, this feature applies to the following configurations: 

l Multiple spokes (branch sites) 

l One or more hubs (data center sites) 

l Multiple overlays connecting spokes to hubs 

l SD-WAN configured on spokes to pick the best overlay 

# Use case 1: typical forwarding traffic

Traffic originates from the spoke and is destined for a server behind the hub. The spoke marks the traffic with a DSCP tag of 101010. This is done by enabling diffserv-foward on the spoke firewall policy. It can also be accomplished by enabling dscp-forward in an SD-WAN rule. 

The hub allows the traffic in through a firewall policy. By enabling diffserv-copy on the firewall policy, it will mark the reply traffic on the corresponding sessions with the same DSCP tag in which it came. 

# To configure the FortiGates:

1. Configure the firewall policy on the spoke (FortiGate A): 

```tcl
config firewall policy  
edit 1  
set srcintf "port1"  
set dstintf "virtual-wan-link"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all6"  
set dstaddr6 "all6"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set nat enable  
set diffserv-forward enable  
set diffservcode-forward 101010 
```

```txt
next end 
```

2. Configure the firewall policy on the hub (FortiGate B): 

```tcl
config firewall policy  
edit 3  
set srcintf "virtual-wan-link"  
set dstintf "wan1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set auto-asic-offload disable  
set nat enable  
set diffserv-copy enable  
next  
end 
```

# To test the configuration:

1. Generate some forwarding traffic. 

2. Verify that the session’s tos value from the original direction is applied to the reply direction: 

```ini
# diagnose sys session filter policy 3
# diagnose sys session filter dst 172.16.200.55
# diagnose sys session list
session info: proto=1 proto_state=00 duration=35 expire=59 timeout=0 flags=00000000 socktype=0
sockport=0 avidx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255
state=log may_dirty f00
statistic(bytes/packets/allow_err): org=3024/36/1 reply=3024/36/1 tuples=2
tx speed(Bps/kbps): 82/0 rx speed(Bps/kbps): 82/0
origin->sink: org pre->post, reply pre->post dev=20->17/17->20 gwy=172.16.200.55/10.2.2.1
hook=post dir=org act=snat 10.2.2.1:25290->172.16.200.55:8(172.16.200.2:25290)
hook=pre dir-reply act=dnat 172.16.200.55:25290->172.16.200.2:0(10.2.2.1:25290)
misc=0 policy_id=3 pol_uuididx=1097 auth_info=0 chk_client_info=0 vd=3
serial=0000a018 tos=6a/6a app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x400001 no_offload
no_ofld_reason: disabled-by-policy
total session 1 
```

# Use case 2: local-in traffic destined to a loopback interface

SLA health checks from the spoke are destined for a loopback interface on the hub. The health check is marked with a DSCP tag of 000001 by the spoke. When the hub receives the probes to its loopback, it will mark the replies with the same DSCP tags in which it came. 

# To configure the FortiGates:

1. Configure the health check on the spoke (FortiGate A): 

```txt
config system sdwan config health-check edit "ping" set server "1.1.1.1" set diffservcode 000001 set members 0 next end 
```

2. Configure the loopback interface on the hub (FortiGate B): 

```txt
config system interface  
edit "loopback"  
set vdom "vdom1"  
set ip 1.1.1.1 255.255.255.255  
set allowaccess ping https ssh http telnet  
set type loopback  
set role lan  
set snmp-index 35  
next  
end 
```

3. Configure the firewall policy on the hub: 

```tcl
config firewall policy  
edit 1  
set srcintf "virtual-wan-link"  
set dstintf "loopback"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set srcaddr6 "all"  
set dstaddr6 "all"  
set schedule "always"  
set service "ALL"  
set logtraffic all  
set auto-asic-offload disable  
set nat enable  
set diffserv-copy enable  
next  
end 
```

# To test the configuration:

1. Generate some local-in traffic. 

2. Verify that the session’s tos value from the original direction is applied to the reply direction: 

# diagnose sys session list   
session info: proto=1 proto_state=00 duration=1 expire=59 timeout=0 flags=00000000 socktype=0   
socketport $\equiv 0$ av_idx $=$ 0 use $= 3$ origin-shaper $=$ reply-shaper $=$ per_ip_shaper $=$ class_id $\equiv 0$ ha_id $=$ 0 policy_dir $=$ 0 tunnel=/ vlan_cos $= 0 / 0$ state $\equiv$ log local may_dirty   
statistic(bytes/packets/allow_err): org $\equiv$ 80/2/1 reply $\equiv$ 80/2/1 tuples $= 2$ tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0   
orgin->sink: org pre->in, reply out->post dev $= 20 - > 42 / 42 - > 20$ gwy $= 1.1.1.1 / 0.0.0.0$ hook $\equiv$ pre dir $\equiv$ org act $\equiv$ noop 10.2.2.1:15->1.1.1.1:8(0.0.0.0:0)   
hook $\equiv$ post dir $\equiv$ reply act $\equiv$ noop 1.1.1.1:15->10.2.2.1:0(0.0.0.0:0)   
misc $\equiv 0$ policy_id $=$ 1 pol_uuididx $=$ 0 auth_info $\equiv$ 0 chk_client_info $\equiv$ 0 vd $= 3$ serial $\equiv$ 0001a846 tos $=$ 41/41 app_list $\equiv$ 0 app $\equiv$ 0 url_cat $=$ 0   
rpdb_link_id $=$ 0000000 ngfwid=n/a   
npu_state $=$ 0x00001 no_offload   
no_ofld_reason: local disabled-by-policy   
total session 1 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/6a0d3954f736151ecdfcf9c4a08663593b2b7fcdadc03590a396a68b02dd4110.jpg)


Capture packets can also be used verify that the DSCP value from the original direction is applied to the reply direction. 

# Matching BGP extended community route targets in route maps

BGP extended community route targets can be matched in route maps. This can be applied in a scenario where the BGP route reflector receives routes from many VRFs, and instead of reflecting all routes from all VRFs, users only want to reflect routes based on a specific extended community route target. 

# To configure the extended community list:

```tcl
config router extcommunity-list  
edit <name>  
set type {standard | expanded}  
config rule  
edit <id>  
set action {deny | permit}  
set type {rt | soo}  
set match <extended/community_specifications>  
set regex <ordered_list_of_attributes> 
```

```txt
next end next end   
type{standard | expanded} Set the extended community list type (standard or expanded).   
action{deny|permit} Deny or permit route-based operations based on the route's extended community attribute.   
type{rt|soo} Set the extended community type: rt:route target soo:site of origin   
match<extended_community_ specifications> Set the extended community specifications for matching a reserved extended community (community number in AA:NN format; use quotation marks complex expressions, "123:234 345:456").   
regexp <ordered_list_of_ attributes> Set the ordered list of extended community attributes as a regular expression. 
```


To configure the BGP extended community list in the route map:


```tcl
config router route-map edit <name> config rule edit <id> set match-extcommunity <list> set match-extcommunity-exact {enable | disable} next end next end   
match-extcommunity <list> Set the BGP extended community list to match to.   
match-extcommunity-exact Enable/disable exact matching of extended communities. {enable | disable} 
```

# Example

In this example, multiple companies (or departments of a company) share the same hub and spoke VPN infrastructure. Company A and company B each have two branches in two different locations. The goal is for company A’s branches (A-1 and A-2) to be able to communicate only with each other over VPN but not with company B’s branches. Likewise, company B’s branches (B-1 and B-2) can only communicate with each other over VPN but not with company A’s. This is accomplished by placing each branch VLAN into their respective VRFs (VRF1 and VRF2), and encapsulating the VRF information within the VPN tunnel. The hub forms BGP peering with its neighbors, spoke 1 and spoke 2, over each IPsec overlay. The hub’s BGP route reflector reflects the routes to the corresponding VRFs, allowing each spoke to form ADVPN shortcuts with the other spoke for each VRF. 

However, in this scenario, we want A-1 and A-2 to use an ADVPN shortcut, but we do not want B-1 and B-2 to use ADVPN. A route map is configured on the hub to match the desired extended community route target number where only this route target is permitted, and others are denied. This allows the hub’s BGP route reflector to only reflect routes associated with VRF1, allowing the spokes to form an ADVPN shortcut for VRF1. Routes associated with VRF2 are not reflected, and each spoke must route traffic through the hub to reach VRF2 on the other spoke. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/f5d6a587187b650a900f69fb543e5c3b56c1f148a058484a353683f5c491ba6a.jpg)


<table><tr><td>Device</td><td>Interface</td><td>IP Address</td></tr><tr><td rowspan="7">Hub</td><td>vd11-1011</td><td>11.11.11.11</td></tr><tr><td>vd11-1022</td><td>11.11.22.11</td></tr><tr><td>vd11-vlan1</td><td>11.1.1.1.11/24</td></tr><tr><td>tunnel p1</td><td>10.10.100.254</td></tr><tr><td>vd11-vlan2</td><td>11.1.2.1.11/24</td></tr><tr><td>tunnel p2</td><td>10.10.200.254</td></tr><tr><td>vd11-vlan10</td><td>100.1.1.1/24</td></tr><tr><td rowspan="6">Spoke 1</td><td>vd2-vlan12</td><td>12.1.1.2</td></tr><tr><td>tunnel vd2-1</td><td>10.10.100.2</td></tr><tr><td>vd2-vlan112</td><td>112.1.1.2</td></tr><tr><td>tunnel vd2-2</td><td>10.10.200.2</td></tr><tr><td>vd2-vlan22</td><td>22.1.1.2/24</td></tr><tr><td>vd2-vlan221</td><td>22.1.1.2/24</td></tr><tr><td rowspan="4">Spoke 2</td><td>vd3-vlan13</td><td>13.1.1.3</td></tr><tr><td>tunnel vd3-1</td><td>10.10.100.3</td></tr><tr><td>vd2-vlan113</td><td>113.1.1.3</td></tr><tr><td>tunnel vd3-2</td><td>10.10.200.3</td></tr><tr><td></td><td>vd3-vlan33</td><td>33.1.1.3/24</td></tr><tr><td></td><td>vd3-vlan331</td><td>33.1.1.3/24</td></tr></table>

Configure the topology by following the instructions of Example 1 in SD-WAN segmentation over a single overlay on page 1408. Note that when checking the spoke 1 routes in example 1, there is a VRF2 route: 

```txt
Spoke 1 # get router info routing-table bgp  
...  
Routing table for VRF=2  
B V 33.1.1.0/24 [200/0] via 10.10.100.3 [2] (recursive via vd2-1 tunnel 11.1.1.11), 00:00:20, [1/0]  
[200/0] via 10.10.200.3 [2] (recursive via vd2-2 tunnel 11.1.2.11), 00:00:20, [1/0] 
```

The following procedure applies a route map on the hub’s BGP configurations to limit route reflection to only routes matching the external community target of 1:1. This external community target corresponds to BGP paths for VRF1 learned from spoke 1 and spoke 2. The external community target of 2:1 corresponds to BGP paths for VRF2. By not explicitly permitting this target (2:1) in the community list and denying everything other than the permitted target (1:1) in the route map, the VRF2 BGP paths are essentially omitted from being reflected to the spokes. 

# To configure BGP filtering for an extended community route target on the hub:

1. Identify the external community target of VRF1 to be permitted: 

```txt
# get router info bgp network 33.1.1.0/24  
VRF 0 BGP routing table entry for 33.1.1.0/24  
Paths: (2 available, best #2, table Default-IP-Routing-Table)  
Advertised to non peer-group peers:  
    11.1.1.1  
    Advertised to peer-groups:  
    gr1 gr2  
...  
VRF 1 BGP routing table entry for 33.1.1.0/24  
Paths: (2 available, best #2, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0 external duplicated  
Local, (Received from a RR-client)  
    0.0.0.0 from 10.10.100.3 (3.3.3.3)  
    Origin IGP metric 0, localpref 100, valid, internal, best  
Extended Community: RT:1:1  
Receive Path ID: 1  
Advertised Path ID: 1  
Last update: Wed Aug 17 10:31:02 2022  
Original VRF 0 external duplicated  
Local, (Received from a RR-client)  
    0.0.0.0 from 10.10.200.3 (3.3.3.3)  
    Origin IGP metric 0, localpref 100, valid, internal, best  
Extended Community: RT:1:1 
```

```txt
Receive Path ID: 1  
Advertised Path ID: 2  
Last update: Wed Aug 17 10:31:02 2022  
VRF 2 BGP routing table entry for 33.1.1.0/24  
Paths: (2 available, best #2, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0 external duplicated  
Local, (Received from a RR-client)  
0.0.0.0 from 10.10.100.3 (3.3.3.3)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Extended Community: RT:2:1  
Receive Path ID: 1  
Advertised Path ID: 1  
Last update: Wed Aug 17 10:31:02 2022  
Original VRF 0 external duplicated  
Local, (Received from a RR-client)  
0.0.0.0 from 10.10.200.3 (3.3.3.3)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Extended Community: RT:2:1  
Receive Path ID: 1  
Advertised Path ID: 2  
Last update: Wed Aug 17 10:31:02 2022 
```

2. Configure the extended community list: 

```txt
config router extcommunity-list edit "extcomm1" config rule edit 1 set action permit set match "1:1" set type rt next end next end 
```

3. Apply the extended community list to the route map: 

```tcl
config router route-map  
edit "rmp11"  
config rule  
edit 1  
set match-extcommunity "extcomm1"  
next  
edit 2  
set action deny  
next  
end  
next 
```

4. Update the related BGP neighbor group settings: 

```tcl
config router bgp  
config neighbor-group  
edit "gr1"  
set route-map-out-vpv4 "rmp11"  
next  
edit "gr2"  
set route-map-out-vpv4 "rmp11"  
next  
end  
end 
```

5. Refresh the routes: 

```txt
execute router clear bgp all vpv4 unicast out 
```

6. Check the spoke 1 routes. Since the extended community route target is applied, the VFR2 route does not appear in the BGP routing table: 

get router info routing-table bgp   
Routing table for VRF $\coloneqq 0$ B\* 0.0.0.0/0 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11), 03:47:50, [1/0] [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11), 03:47:50, [1/0]   
B 1.1.1.1/32 [200/0] via 11.1.1.1 [2] (recursive via 12.1.1.1, vd2-vlan12), 03:47:50, [1/0]   
B 1.222.222.222/32 [200/0] via 11.1.1.1 [2] (recursive via 12.1.1.1, vd2-vlan12), 03:47:50, [1/0]   
B 11.11.11.1/32 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11), 03:47:50, [1/0] [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.11), 0 3:47:50, [1/0]   
B 33.1.1.0/24 [200/0] via 10.10.100.254 [2] (recursive via vd2-1 tunnel 11.1.1.11), 03:47:21, [1/0] [200/0] via 10.10.200.254 [2] (recursive via vd2-2 tunnel 11.1.2.11), 03:47:21, [1/0]   
Routing table for VRF=1   
BV 11.11.22.11/32 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.11), 03:47:50, [1/0] [200/0] via 10.10.200.254 (recursive via vd2-2 tunnel 11.1.2.1). 03:47:50, [1/0]   
BV 33.1.1.0/24 [200/0] via 10.10.100.3 [2] (recursive via vd2-1 tunnel 11.1.1.1), 03:47:21, [1/0] [200/0] via 10.10.200.3 [2] (recursive via vd2-2 tunnel 11.1.2.1). 03:47:21, [1/0]   
BV 100.1.1.0/24 [200/0] via 10.10.100.254 (recursive via vd2-1 tunnel 11.1.1.1), 03:47:5O, [I/O] [2oO/0] via 1O.o.o.o.(recursive via vd2-2 tunnel 1I.I.I). 03:47:5O, [I/O] 

# SD-WAN multi-PoP multi-hub large scale design and failover

FortiOS 7.2.0 introduced a feature to define the minimum number of SD-WAN interface members that must meet SLA in order for the spoke to select a hub to process its SD-WAN traffic. This design is suitable for a single-PoP multi-hub architecture in order to achieve hub-to-hub failover. See Using multiple members per SD-WAN neighbor configuration on page 1366. 

In FortiOS 7.4.1 and later, the design is enhanced to support a multi-PoP multi-hub architecture in which incoming and outgoing traffic failover between PoPs is supported. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/434cea8f629d78a4855095dfcb0fdc2228463032fe61a10de26b07718b4e0367.jpg)


Based on the preceding diagram, incoming and outgoing traffic to the spoke is preferred over PoP1. If a single hub within PoP1 goes out of SLA, traffic will continue to flow through the PoP. If the minimum number of members to meet SLA in the PoP cannot be met, then traffic will fail over to PoP2. 

The following enhancements have been made to support the multi-PoP failover scenario. 

l Add minimum-sla-meet-members setting in the SD-WAN zone configurations and zone-mode setting in the SD-WAN service configurations: 

```tcl
config system sdwan  
config zone  
edit <name>  
set minimum-sla-meet-members <integer>  
next  
end  
config service  
edit <id>  
set mode sla  
set zone-mode {enable | disable}  
next  
end 
```

When zone-mode is enabled on an SD-WAN service rule, the traffic is steered based on the status of the zone. 

The state of the health check referenced in the SD-WAN service can be defined as follows: 

l If the number of in SLA members in a zone is less than the minimum-sla-meet-members, then the zone's state is out of SLA; otherwise, it is in SLA. 

l If a zone's state is out of SLA, then all members in the zone are out of SLA. 

l If a zone's state is in SLA, then the health check's state of individual members in the zone is determined by its own state. 

l Add service-id setting in the SD-WAN neighbor configurations: 

```txt
config system sdwan  
config neighbor  
edit <bgp_neighbor_ip>  
set member <member_id>  
set service-id <id>  
next  
end  
end 
```

The SD-WAN neighbor’s behavior can be determined by SD-WAN service and naturally synchronizes with SD-WAN service. 

l The SD-WAN service defines priority zones, whose SLA state determines the advertised community preferable string. 

l The SD-WAN service defines the hold-down-time, which determines how long an advertised community preferable string can be kept when it is expected to be changed. 

l Add sla-stickness setting in the SD-WAN service configurations: 

```txt
config system sdwan
    config service
        edit <id>
            set modesla
            set sla-stickiness {enable | disable}
        next
    end
end 
```

The switch-over of an existing session is determined as follows: 

l If the outgoing interface of the session is in SLA, then the session can keep its outgoing interface. 

l Otherwise, the session switches to a preferable path if one exists. 

l Allow the neighbor group to be configured in the SD-WAN neighbor configurations: 

```txt
config system sdwan  
config neighbor  
edit <bgpneighbor_group>  
set member <member_id>  
set health-check <name>  
set sla-id <id>  
next  
end  
end 
```

# Outgoing path control

The outgoing path from spoke to hub operates as follows: 

1. Overlays to the primary and secondary PoP are assigned separately into an SD-WAN primary and secondary zone on the spoke. 

2. One SD-WAN service rule is defined to include these zones as SD-WAN members. 

3. When the primary zone is in SLA (minimum-sla-meet-members is met), the SD-WAN service rule steers traffic to the in SLA overlay members. 

4. When the primary zone is out of SLA (minimum-sla-meet-members is not met), the SD-WAN service rule steers traffic to the in SLA overlay members in the secondary zone. 

5. When the primary zone SLA is recovered: 

a. If sla-stickness is disabled on the SD-WAN service rule, then traffic will wait the duration of the hold-down-time before switching back to in SLA overlays in the primary zone. 

b. If sla-stickness is enabled on the SD-WAN service rule, then existing traffic will be kept on the in SLA overlays on the secondary zone, but new traffic will be steered to in SLA overlays in the primary zone. 

# Incoming path control

The incoming traffic from the core/external peers, to PoP, to spoke operates as follows: 

1. When the primary zone is in SLA, the spoke uses the preferable route map to advertise local routes with the in SLA community to hubs in the primary and secondary PoPs. 

a. Hubs in the primary PoP translate the in SLA community into a short AS path and advertise it to external peers to attract incoming traffic. 

b. Hubs in the secondary PoP translate the in SLA community into a longer AS path and advertise it to external peers to deflect incoming traffic. 

2. If the number of in SLA overlays in the primary zone is less than the minimum-sla-meet-members, then the spoke will use the default route map to advertise routes instead of with an out of SLA community to hubs in the primary PoP. 

a. Hubs in the primary PoP translate the out of SLA community into a longest AS path, and advertise it to external peers to deflect incoming traffic. 

b. As a result, inbound traffic is routed to hubs in the secondary PoP. 

3. When the primary zone SLA is recovered: 

a. The spoke will wait the duration of the predefined hold-down-time in the SD-WAN service rule to use the preferable route map again to advertise routes with the in SLA community to hubs in the primary PoP. 

b. As a result, inbound traffic will be routed back to hubs in the primary PoP. 

# Neighbor group configuration

By configuring the neighbor group for spokes under the hub's SD-WAN neighbor configuration, if all paths from the hub to external peers are detected as out of SLA, then the hub will use the default route map to deny external routes to spokes that belong to this neighbor group defined on the hub. As a result, spokes will skip that specific hub and connect to external peers from other hubs. 

This allows spokes to only measure overlay quality to each hub, and hubs to manage health checks to services by external peers. This significantly decreases the number of health check probes directly from the spoke to services and decreases the overall complexity. The complexity is further simplified by using multiple VRFs or segmentation where each spoke needs to send health check probes. 

# Example

This example configuration contains the following components: 

l Two PoPs: 

l The primary PoP has two hubs (Hub-1 and Hub-2). 

l The secondary PoP has one hub (Hub-3). 

l Spoke-1 has six overlays, with two overlay connections to each hub. 

l Spoke-1 has three BGP neighbors, with one BGP neighbor for each hub. 

l All BGP neighbors are established on loopback IPs. 

l Each hub has two paths to external peers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/5394b3af34bc2255b1a9125d21acb99ae15f04c36ac7100416f17a7dc7cdb510.jpg)


Normally, outbound and inbound traffic go through hubs in the primary PoP. If the number of in SLA overlays to the primary PoP is less than the minimum-sla-meet-members (set to 2 in this example), bi-directional traffic needs to be switched to hubs in the secondary PoP. But when the primary PoP recovers and the minimum-sla-meet-members is met again, bi-directional traffic is forced back to hubs in the primary PoP after the predefined hold-down-time duration. 

The hubs do not require SD-WAN configurations to the spokes. However, they use SD-WAN for connections to external peer routers. 

# Configuring the FortiGates

The following configurations highlight important routing and SD-WAN settings that must be configured on the spoke and the hubs. It is assumed that other configurations such as underlays, IPsec VPN overlays, loopbacks, static routes, and so on are already configured. 

# To configure Spoke-1:

1. Create the primary (PoP1) and secondary (PoP2) zones, and set the minimum-sla-meet-members to 2 on PoP1: 

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
edit "PoP1" 
```

```txt
set minimum-sla-meet-members 2 next edit "PoP2" next end end 
```

2. Add the overlay members to each zone. Four overlays are defined for PoP1, and two overlays are defined for PoP2: 

```txt
config system sdwan config members edit 1 set interface "H1_T11" set zone "PoP1" next edit 2 set interface "H1_T22" set zone "PoP1" next edit 3 set interface "H2_T11" set zone "PoP1" next edit 4 set interface "H2_T22" set zone "PoP1" next edit 5 set interface "H3_T11" set zone "PoP2" next edit 6 set interface "H3_T22" set zone "PoP2" next end 
```

3. Configure a performance SLA health check to a probe server behind the three hubs: 

```tcl
config system sdwan  
config health-check  
edit "Hubs"  
set server "172.31.100.100"  
set source 172.31.0.65  
set members 0  
config ssl  
edit 1  
set link-cost-factor latency  
set latency-threshold 200  
next 
```

```txt
end next end end end 
```

4. Configure the service rule with the following settings: use SLA mode, enable zone mode to steer traffic based on the zone statuses, enable sla-stickiness, and use a 30-second hold down so that upon a recovery, existing sessions will remain on the secondary PoP while new sessions will switch back to the primary PoP once the 30-second duration ends: 

```txt
config system sdwan  
config service  
edit 1  
set mode sla  
set zone-mode enable  
set dst "all"  
set src "CORP LAN"  
set hold-down-time 30  
set sla-stickiness enable  
config sla  
edit "Hubs"  
set id 1  
next  
end  
set priority-zone "PoP1" "PoP2"  
next  
end 
```

Since the PoP1 zone is specified before PoP2, PoP1 is regarded as the primary and preferred over the PoP2 zone. 

5. Configure the in_sla and out_sla route maps that define the communities that are advertised to the hub when the zones are in and out of SLA. 

a. Configure the access list: 

```txt
config router access-list edit "net10" config rule edit 1 set prefix 10.0.3.0 255.255.255.0 next end next end 
```

b. Configure the route maps: 

```txt
config router route-map edit "in_sla" config rule edit 1 
```

```txt
set match-ip-address "net10" set set-community "10:1" next end next edit "out_sla" config rule edit 1 set match-ip-address "net10" set set-community "10:2" next end next end 
```

6. Configure the default route map for out of SLA scenarios, preferable route map for in SLA scenarios, and the local network to be advertised: 

```txt
config router bgp   
config neighbor edit "172.31.0.1" ... set route-map-out "out_sla" set route-map-out-preferable "in_sla" ... next edit "172.31.0.2" ... set route-map-out "out_sla" set route-map-out-preferable "in_sla" ... next edit "172.31.0.129" ... set route-map-out "out_sla" set route-map-out-preferable "in_sla" ... next end config network edit 1 set prefix 10.0.3.0 255.255.255.0 next end ... end 
```

7. Define SD-WAN neighbors for each hub. The minimum-sla-meet-members is configured for the Hub-1 neighbor so that bi-directional traffic goes through Hub-1 as long as the in SLA overlays to Hub-1 are no less than 1. Associate the previously defined service rule to each SD-WAN neighbor: 

```txt
config system sdwan  
config neighbor  
edit "172.31.0.1"  
set member 1 2  
set minimum-sla-meet-members 1  
set service-id 1  
next  
edit "172.31.0.2"  
set member 3 4  
set service-id 1  
next  
edit "172.31.0.129"  
set member 5 6  
set service-id 1  
next  
end  
end 
```

# To configure the hubs:

1. Configure the SD-WAN zone, members, and health check for the external connections to peer routers. Performance SLA health checks are sent to external servers in order to measure the health of the external connections: 

```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "port4"  
next  
edit 2  
set interface "port5"  
next  
end  
config health-check  
edit "external_peers"  
set server "10.0.1.2"  
set members 1 2  
config sla  
edit 1  
set link-cost-factor latency  
set latency-threshold 200  
next  
end  
next  
end 
```

2. Configure the route maps for in and out of SLA scenarios. When out of SLA (one of the external connections is down), external routes are denied to be advertised to the spokes that are part of the neighbor group. 

a. Configure the access list: 

```txt
config router access-list edit "net_Lo" config rule edit 1 set prefix 172.31.200.200 255.255.255.255 next end next end 
```

b. Configure the route maps: 

```tcl
config router route-map  
edit "in_sla"  
config rule  
edit 1  
set match-ip-address "net_Lo"  
next  
end  
next  
edit "out_sla"  
config rule  
edit 1  
set action deny routes  
set match-ip-address "net_Lo"  
next  
end  
next 
```

3. In the BGP settings, configure the external network prefix to advertise. Then configure the neighbor group and neighbor range for the spokes. Configure the preferable and default route maps to define the behavior when the external connections are in and out of SLA: 

```tcl
config router bgp
...
config network
edit 1
    set prefix 172.31.200.200 255.255.255.255
next
end
config neighbor-group
edit "EDGE"
...
set route-map-out "out_sla"
set route-map-out-preferable "in_sla"
... 
```

```txt
next   
end   
config neighbor-range edit 1 set prefix 172.31.0.64 255.255.255.192 set neighbor-group "EDGE" next   
end   
...   
end 
```

4. Configure the SD-WAN neighbor to match the neighbor group that includes spokes as members. Specify that at least one of the external peer connections needs to be up to be considered in SLA: 

```txt
config system sdwan   
config neighbor edit "EDGE" set member 1 2 set minimum-sla-meet-members 1 set health-check "external_peers" set sla-id 1 next end   
end 
```

# Testing and verification

The following tests use diagnostic commands on various FortiGates to verify the connections in the SD-WAN configuration. 

# Test case 1: the primary PoP and Hub-1 are in SLA

# To verify the configuration:

1. Verify the SD-WAN service rules status on Spoke-1. When all six overlays are in SLA on Spoke-1, the primary PoP and primary zone PoP1 are preferred. In particular, the overlay H1_T11 over PoP1 is preferred: 

```txt
Spoke-1 (root) # diagnose sys sdcwan service4  
Service(1): Address Mode(IPV4) flags=0x1c200 use-shortcut-sla use-shortcut sla-stickiness  
Tie break:cfg  
Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla compare-order  
Hold down time(30) seconds, Hold start at 362646 second, now 362646  
Service role: standalone  
Members(6):  
1: Seq_num(1 H1_T11 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected  
2: Seq_num(2 H1_T22 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected  
3: Seq_num(3 H2_T11 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected  
4: Seq_num(4 H2_T22 PoP1), alive, sla(0x1), gid(0),cfg_order(0),local cost(0),selected  
5: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0),cfg_order(1),local cost(0), selected  
6: Seq_num(6 H3_T22 PoP2), alive, sla(0x1),gid(0),cfg_order(1),local cost(0), selected 
```

```txt
Src address(1): 10.0.0.0-10.255.255.255  
Dst address(1): 0.0.0.0-255.255.255.255 
```

2. Verify the BGP learned routes on Hub-1. The local route with in SLA community 10:1 is advertised to all hubs. Though, the AS paths on Hub-1 and Hub-2 are shorter than Hub-3: 

```txt
PoP1-Hub1 (root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:1  
Last update: Mon Jul 17 15:16:57 2023 
```

3. Send traffic from a host behind Spoke-1 to 172.31.200.200. 

4. Run a sniffer trace on Spoke-1. Traffic leaves and returns on the H1_T11 overlay : 

```txt
Spoke-1 (root) # diagnose sniffer packet any 'host 172.31.200.200' 4 interfaces=[any] filters=[host 172.31.200.200]  
5.098248 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
5.098339 H1_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
5.098618 H1_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
5.098750 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply 
```

# Test case 2: a single SD-WAN member on Hub-1 is out of SLA

Hub-1 and PoP1 are still preferred in this scenario. 

# To verify the configuration:

1. Verify the health check status on Spoke-1. The H1_T11 overlay on Hub-1/PoP1 is out of SLA: 

```txt
Spoke-1 (root) # diagnose sys sdwan health-check  
Health Check(Hubs):  
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(220.214), jitter(0.015), mos(4.104), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0  
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.196), jitter(0.014), mos(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1  
Seq(3 H2_T11): state(alive), packet-loss(0.000%) latency(0.173), jitter(0.008), mos(4.404), bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995) sla_map=0x1 
```

2. Verify the SD-WAN neighbor status. The SD-WAN neighbor still displays Hub-1’s zone status as pass/alive: 

```txt
Spoke-1 (root) # diagnose sys sdwan neighbor  
SD-WAN neighbor status: hold-down(disable), hold-down-time(0), hold.boot_time(0)  
Selected role(standalone) last Secondary_select_time/current_time in seconds 0/436439  
Neighbor(172.31.0.1): member(1 2)role(standalone)  
Health-check(:0) sla-pass selected alive  
Neighbor(172.31.0.2): member(3 4)role(standalone)  
Health-check(:0) sla-pass selected alive  
Neighbor(172.31.0.129): member(5 6)role(standalone)  
Health-check(:0) sla-pass selected alive 
```

3. Verify the SD-WAN service rules status. Spoke-1 steers traffic to the H1_T22 overlay through Hub-1: 

Spoke-1 (root) # diagnose sys sdcwan service4  
Service(1): Address Mode(IPV4) flags $= 0 \times 1c200$ use-shortcut-sla use-shortcut sla-stickiness  
Tie break:cfg  
Gen(2), TOS $(0 \times 0 / 0 \times 0)$ , Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla compare-order  
Hold down time(30) seconds, Hold start at 364162 second, now 364162  
Service role: standalone  
Members(6):  
1: Seq_num(2 H1_T22 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected  
2: Seq_num(3 H2_T11 PoP1), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), selected  
3: Seq_num(4 H2_T22 PoP1), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), selected  
4: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), selected  
5: Seq_num(6 H3_T22 PoP2), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), selected  
6: Seq_num(1 H1_T11 PoP1), alive, sla(0x0), gid(0),cfg_order(0), local cost(0), selected  
Src address(1):  
10.0.0.0-10.255.255.255  
Dst address(1):  
0.0.0.0-255.255.255 

4. Verify the BGP learned routes on Hub-1. The hubs continue to receive community 10:1 from the spoke and continue to route incoming traffic through Hub-1: 

```txt
PoP1-Hub1 (root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:1  
Last update: Mon Jul 17 15:16:57 2023 
```

5. Send traffic from a host behind Spoke-1 to 172.31.200.200. 

6. Run a sniffer trace on Spoke-1. Traffic leaves and returns on the H1_T22 overlay: 

```txt
Spoke-1 (root) # diagnose sniffer packet any 'host 172.31.200.200' 4 interfaces=[any] filters=[host 172.31.200.200] 25.299006 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request 25.299080 H1_T22 out 10.0.3.2 -> 172.31.200.200: icmp: echo request 
```

```txt
25.299323 H1_T22 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
25.299349 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply 
```

# Test case 3: both SD-WAN members on Hub-1 are out of SLA

Other in SLA overlays in zone PoP1 though Hub-2 are still preferred over PoP2 in this scenario. 

# To verify the configuration:

1. Verify the health check status on Spoke-1. Both H1_T11 and H1_T22 overlays on Hub-1/PoP1 are out of SLA: 

```txt
Spoke-1 (root) # diagnose sys sdwan health-check  
Health Check(Hubs):  
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(220.220), jitter(0.018), mos(4.103), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0  
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(220.174), jitter(0.007), mos(4.104), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x0  
Seq(3 H2_T11): state(alive), packet-loss(0.000%) latency(0.184), jitter(0.015), mos(4.404), bandwidth-up(999998), bandwidth-dw(99997), bandwidth-bi(1999995) sla_map=0x1  
Seq(4 H2_T22): state(alive), packet-loss(0.000%) latency(0.171), jitter(0.008), mos(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1  
Seq(5 H3_T11): state(alive), packet-loss(0.000%) latency(0.173), jitter(0.011), mos(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1  
Seq(6 H3_T22): state(alive), packet-loss(0.000%) latency(0.179), jitter(0.011), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1 
```

2. Verify the SD-WAN neighbor status. The SD-WAN neighbor displays Hub-1’s zone status as failed. However, SD-WAN Hub-2 is pass/alive: 

```txt
Spoke-1 (root) # diagnose sys sdwan neighbor  
SD-WAN neighbor status: hold-down(disable), hold-down-time(0), hold.boot_time(0)  
Selected role(standalone) last Secondary_select_time/current_time in seconds 0/436535  
Neighbor(172.31.0.1): member(1 2)role(standalone)  
Health-check(:0) sla-fail alive  
Neighbor(172.31.0.2): member(3 4)role(standalone)  
Health-check(:0) sla-pass selected alive  
Neighbor(172.31.0.129): member(5 6)role(standalone)  
Health-check(:0) sla-pass selected alive 
```

3. Verify the SD-WAN service rules status. Spoke-1 steers traffic to the H2_T11 overlay through Hub-2: 

```txt
Spoke-1 (root) # diagnose sys sdcwan service4  
Service(1): Address Mode(IPV4) flags=0x1c200 use-shortcut-sla use-shortcut sla-stickiness  
Tie break:cfg  
Gen(3), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla compare-order  
Hold down time(30) seconds, Hold start at 364489 second, now 364490  
Service role: standalone  
Members(6):  
1: Seq_num(3 H2_T11 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected  
2: Seq_num(4 H2_T22 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected  
3: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected 
```

```csv
4: Seq_num(6 H3_T22 PoP2), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), selected  
5: Seq_num(1 H1_T11 PoP1), alive, sla(0x0), gid(0),cfg_order(0), local cost(0), selected  
6: Seq_num(2 H1_T22 PoP1), alive, sla(0x0), gid(0),cfg_order(0), local cost(0), selected  
Src address(1):  
10.0.0.0-10.255.255.255  
Dst address(1):  
0.0.0.0-255.255.255.255 
```

4. Verify the BGP learned routes on Hub-1 and Hub-2. Hub-2 and Hub-3 continue to receive community 10:1 from Spoke-1, but Hub-1 receives the out of SLA community of 10:2. 

a. On Hub-1: 

```txt
PoP1-Hub1 (root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:2  
Last update: Mon Jul 17 18:08:58 2023 
```

b. On Hub-2: 

```txt
PoP1-Hub2 (root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:1  
Last update: Mon Jul 17 15:31:43 2023 
```

5. Send traffic from a host behind Spoke-1 to 172.31.200.200. 

6. Run a sniffer trace on Spoke-1. Traffic leaves and returns on the H2_T11 overlay: 

```txt
Spoke-1 (root) # diagnose sniffer packet any 'host 172.31.200.200' 4 interfaces=[any] filters=[host 172.31.200.200]  
13.726009 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
13.726075 H2_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
13.726354 H2_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
13.726382 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply 
```

# Test case 4: three SD-WAN members on PoP1 are out of SLA

The number of in SLA overlays in zone PoP1 is less than the minimum-sla-meet-members in zone PoP1. The SD-WAN service rule for Hub-2 is forcibly marked as sla(0x0) or out of SLA. 

# To verify the configuration:

1. Verify the health check status on Spoke-1. All three H1_T11, H1_T22, and H2_T11 overlays on PoP1 are out of SLA: 

```txt
Spoke-1 (root) # diagnose sys sdwan health-check  
Health Check(Hubs):  
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(220.219), jitter(0.019), mos(4.103), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0  
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(220.184), jitter(0.008), mos(4.104), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x0  
Seq(3 H2_T11): state(alive), packet-loss(0.000%) latency(220.171), jitter(0.009), mos(4.104), bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995) sla_map=0x0  
Seq(4 H2_T22): state(alive), packet-loss(0.000%) latency(0.180), jitter(0.013), mos(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1  
Seq(5 H3_T11): state(alive), packet-loss(0.000%) latency(0.174), jitter(0.014), mos(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1  
Seq(6 H3_T22): state(alive), packet-loss(0.000%) latency(0.179), jitter(0.015), mos(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1 
```

2. Verify the SD-WAN neighbor status. The SD-WAN neighbor displays Hub-1 and Hub-2’s zone status as failed: 

```txt
Spoke-1 (root) # diagnose sys sdwan neighbor  
SD-WAN neighbor status: hold-down(disable), hold-down-time(0), hold.boot_time(0)  
Selected role(standalone) last Secondary_select_time/current_time in seconds 0/436605  
Neighbor(172.31.0.1): member(1 2)role(standalone)  
Health-check(:0) sla-fail alive  
Neighbor(172.31.0.2): member(3 4)role(standalone)  
Health-check(:0) sla-fail alive  
Neighbor(172.31.0.129): member(5 6)role(standalone)  
Health-check(:0) sla-pass selected alive 
```

3. Verify the SD-WAN service rules status. Since the minimum SLA members is not met for the primary zone (PoP1), the remaining overlay in PoP1 associated with the SD-WAN service rule is forcibly set to out of SLA. Spoke-1 steers traffic to the H3_T11 overlay through Hub-3: 

```csv
Spoke-1 (root) # diagnose sys sdcwan service4  
Service(1): Address Mode(IPV4) flags=0x1c200 use-shortcut-sla use-shortcut sla-stickiness  
Tie break:cfg  
Gen(6), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order  
Hold down time(30) seconds, Hold start at 365341 second, now 365341  
Service role: standalone  
Members(6):  
1: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected  
2: Seq_num(6 H3_T22 PoP2), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected  
3: Seq_num(1 H1_T11 PoP1), alive, sla(0x0), gid(0), cfg_order(0), local cost(0), selected  
4: Seq_num(2 H1_T22 PoP1), alive, sla(0x0), gid(0),cfg_order(0), local cost(0), selected  
5: Seq_num(3 H2_T11 PoP1), alive, sla(0x0), gid(0),cfg_order(0), local cost(0), selected  
6: Seq_num(4 H2_T22 PoP1), alive, sla(0x0), gid(0),cfg_order(0), local cost(0), selected  
Src address(1):  
10.0.0.0-10.255.255.255 
```

```txt
Dst address(1): 0.0.0.0-255.255.255.255 
```

4. Verify the BGP learned routes on each hub. Hub-3 continues to receive community 10:1 from Spoke-1, but Hub-1 and Hub-2 receive the out of SLA community of 10:2. 

a. On Hub-1: 

```txt
PoP1-Hub1 (root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:2  
Last update: Mon Jul 17 18:22:14 2023 
```

b. On Hub-2: 

```txt
PoP1-Hub2 (root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:2  
Last update: Mon Jul 17 18:37:53 2023 
```

c. On Hub-3: 

```txt
PoP2-Hub3 (root) # get router info bgp network 10.0.3.0/24  
VRF 0 BGP routing table entry for 10.0.3.0/24  
Paths: (1 available, best #1, table Default-IP-Routing-Table)  
Not advertised to any peer  
Original VRF 0  
Local, (Received from a RR-client)  
172.31.0.65 from 172.31.0.65 (172.31.0.65)  
Origin IGP metric 0, localpref 100, valid, internal, best  
Community: 10:1  
Last update: Mon Jul 17 14:39:04 2023 
```

5. Send traffic from a host behind Spoke-1 to 172.31.200.200. 

6. Run a sniffer trace on Spoke-1. Traffic leaves and returns on the H3_T11 overlay: 

```txt
Spoke-1 (root) # diagnose sniffer packet any 'host 172.31.200.200' 4 interfaces=[any] filters=[host 172.31.200.200] 38.501449 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request 38.501519 H3_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request 
```

```txt
38.501818 H3_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
38.501845 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply 
```

# Test case 5: an SD-WAN member on PoP1 recovers

SD-WAN member H2_T11 recovers and brings the number of overlays in SLA back to being above the minimum-sla-meet-members threshold in PoP1. After the hold down time duration (30 seconds), in SLA overlays in zone PoP1 are preferred over PoP2 again. With sla-stickiness enabled, existing traffic is kept on H3_T11, but new traffic is steered to H2_T11. 

# To verify the configuration:

1. Verify the SD-WAN service rules status on Spoke-1. The hold down timer has not yet passed, so H2_T11 is not yet preferred—even though the SLA status is pass/alive: 

Spoke-1 (root) # diagnose sys sdcwan service4   
Service(1): Address Mode(IPV4) flags $= 0$ x1c200 use-shortcut-sla use-shortcut sla-stickiness Tie break:cfg Gen(16), TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ , Protocol(0): src(1->65535):dst(1->65535), Mode(sla),sla-compareorder Hold down time(30) seconds, Hold start at 431972 second, now 432000 Service role: standalone Members(6): 1:Seq_num(5 H3_T11 PoP2), alive, sla(0x1),gid(0),cfg_order(1),local cost(0), selected 2:Seq_num(6 H3_T22 PoP2), alive, sla(0x1),gid(0),cfg_order(1),local cost(0), selected 3:Seq_num(1 H1_T11 PoP1), alive, sla(0x0),gid(0),cfg_order(0),local cost(0), selected 4:Seq_num(2 H1_T22 PoP1), alive, sla(0x0),gid(0),cfg_order(0),local cost(0), selected 5:Seq_num(3 H2_T11 PoP1), alive, sla(0x1),gid(0),cfg_order(0),local cost(0), selected 6:Seq_num(4 H2_T22 PoP1), alive, sla(0x1),gid(0),cfg_order(0),local cost(0), selected 

2. Verify the SD-WAN service rules status again after the hold down timer passes. H2_T11 and H2_T22 from PoP1 are now preferred: 

```csv
Spoke-1 (root) # diagnose sys sdcwan service4  
Service(1): Address Mode(IPV4) flags=0x1c200 use-shortcut-sla use-shortcut sla-stickiness  
Tie break:cfg  
Gen(17), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order  
Hold down time(30) seconds, Hold start at 432003 second, now 432003  
Service role: standalone  
Members(6):  
1: Seq_num(3 H2_T11 PoP1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected  
2: Seq_num(4 H2_T22 PoP1), alive, sla(0x1), gid(0),cfg_order(0), local cost(0), selected  
3: Seq_num(5 H3_T11 PoP2), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), selected  
4: Seq_num(6 H3_T22 PoP2), alive, sla(0x1), gid(0),cfg_order(1), local cost(0), selected  
5: Seq_num(1 H1_T11 PoP1), alive, sla(0x0),gid(0),cfg_order(0), local cost(0), selected  
6: Seq_num(2 H1_T22 PoP1), alive, sla(0x0),gid(0),cfg_order(0), local cost(0), selected 
```

3. Verify the BGP learned routes on Hub-2, which now receives community 10:1 from Spoke-1: 

```txt
PoP1-Hub2(root)#get router info bgp network 10.0.3.0/24   
VRF0 BGProuting table entry for 10.0.3.0/24   
Paths:(1available,best#1,tableDefault-IP-Routing-Table) Not advertised to any peer Original VRF0 Local，(Received from a RR-client) 172.31.0.65from172.31.0.65（172.31.0.65） OriginIGPmetric0,localpref100，valid，internal，best Community:10:1 Last update:TueJul1814:41:322023 
```

4. Send traffic from a host behind Spoke-1 to 172.31.200.200. 

5. Run a sniffer trace on Spoke-1. Because of sla-stickiness, the existing traffic is kept on H3_T11: 

```txt
Spoke-1 (root) # diagnose sniffer packet any 'host 172.31.200.200' 4 interfaces=[any] filters=[host 172.31.200.200]  
0.202708 port4 in 10.0.3.2 -> 172.31.200.200: icmp: echo request  
0.202724 H3_T11 out 10.0.3.2 -> 172.31.200.200: icmp: echo request  
0.202911 H3_T11 in 172.31.200.200 -> 10.0.3.2: icmp: echo reply  
0.202934 port4 out 172.31.200.200 -> 10.0.3.2: icmp: echo reply 
```

# Test case 6: Hub-1 has an in SLA path to external peers

Since Hub-1 has an in SLA path to external peers, it will advertise the external route with destination 172.31.200.200/32 to Spoke-1. 

# To verify the configuration:

1. Verify the health check status on Hub-1. Note that port4 meets SLA, but port5 does not: 

```txt
PoP1-Hub1 (root) # diagnose sys sdwan health-check  
Health Check(external_peers):  
Seq(1 port4): state(alive), packet-loss(0.000%) latency(0.161), jitter(0.009), mos(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1  
Seq(2 port5): state人死亡), packet-loss(100.000%) sla_map=0x0
```

2. Verify the SD-WAN neighbor status. The minimum-sla-meet-members threshold of 1 is still met: 

```txt
PoP1-Hub1(root) # diagnose sys sdwan neighbor  
Neighbor(EDGE): member(1 2)role(standalone)  
Health-check(external_peers:1) sla-pass selected alive 
```

3. Verify the BGP learned routes. Hub-1 still advertises the external route to the Spoke-1 BGP neighbor: 

```txt
PoP1-Hub1(root) # get router info bgp neighbors 172.31.0.65 advertised-routes  
VRF 0 BGP table version is 13, local router ID is 172.31.0.1  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal  
Origin codes: i - IGP, e - EGP, ? - incomplete  
Network Next Hop Metric LocPrf Weight RouteTag Path 
```

$\text{>i172.31.200.200/32}$ 172.31.0.1 100 32768 0 i<-/-> Total number of prefixes 1 

# Test case 7: all external peers on Hub-1 are out of SLA

In this case, Hub-1 will now advertise the default route map, which denies the advertisement of the external route. Spoke-1 will now route traffic to the next hub. 

# To verify the configuration:

1. Verify the health check status on Hub-1. Note that port4 and port5 do not meet SLA: 

PoP1-Hub1(root) # diagnose sys sdwan health-check Health Check(external_peers): Seq(1 port4): state dead), packet-loss(100.000%) sla_map $\coloneqq$ 0x0 Seq(2 port5): state (dead), packet-loss(100.000%) sla_map $= 0\times 0$ 

2. Verify the SD-WAN neighbor status. The minimum-sla-meet-members threshold of 1 is not met: 

```txt
PoP1-Hub1(root) # diagnose sys sdwan neighbor  
Neighbor(EDGE): member(1 2)role(standalone)  
Health-check(external_peers:1) sla-fail dead 
```

3. Verify the BGP learned routes. Hub-1 does not advertise any external routes to the Spoke-1 BGP neighbor: 

```txt
PoP1-Hub1 (root) # get router info bgp neighbors 172.31.0.65 advertised-routes % No prefix for neighbor 172.31.0.65 
```

# SD-WAN traffic shaping and QoS

Use a traffic shaper in a firewall shaping policy to control traffic flow. You can use it to control maximum and guaranteed bandwidth, or put certain traffic to one of the three different traffic priorities: high, medium, or low. 

An advanced shaping policy can classify traffic into 30 groups. Use a shaping profile to define the percentage of the interface bandwidth that is allocated to each group. Each group of traffic is shaped to the assigned speed limit based on the outgoing bandwidth limit configured on the interface. 

For more information, see Traffic shaping on page 1932. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/7ade0319fad77579914fe0f6d29ab2a98e1461d8965a076341eeb0df0e3f6fda.jpg)


# Sample configuration

This example shows a typical customer usage where the customer's SD-WAN uses the default zone, and has two member: wan1 and wan2, each set to 10Mb/s. 

An overview of the procedures to configure SD-WAN traffic shaping and QoS with SD-WAN includes: 

1. Give HTTP/HTTPS traffic high priority and give FTP low priority so that if there are conflicts, FortiGate will forward HTTP/HTTPS traffic first. 

2. Even though FTP has low priority, configure FortiGate to give it a 1Mb/s guaranteed bandwidth on each SD-WAN member so that if there is no FTP traffic, other traffic can use all the bandwidth. If there is heavy FTP traffic, it can still be guaranteed a 1Mb/s bandwidth. 

3. Traffic going to specific destinations such as a VOIP server uses wan1 to forward, and SD-WAN forwards with an Expedited Forwarding (EF) DSCP tag 101110. 

# To configure SD-WAN traffic shaping and QoS with SD-WAN in the GUI:

1. On the FortiGate, add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 958. 

2. Add a firewall policy with Application Control enabled. See Security on page 961. 

3. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaper tab, and edit low-priority. 

a. Enable Guaranteed Bandwidth and set it to 1000 kbps. 

4. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaping Policy tab, and click Create New. 

a. Name the traffic shaping policy, for example, HTTP-HTTPS. 

b. Set the following: 

<table><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Service</td><td>HTTP and HTTPS</td></tr><tr><td>Outgoing interface</td><td>virtual-wan-link</td></tr><tr><td>Shared Shaper</td><td>Enable and set to high-priority</td></tr><tr><td>Reverse Shaper</td><td>Enable and set to high-priority</td></tr></table>

c. Click OK. 

5. Go to Policy & Objects $>$ Traffic Shaping, select the Traffic Shaping Policy tab, and click Create New. 

a. Name the traffic shaping policy, for example, FTP. 

b. Set the following: 

<table><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Service</td><td>FTP, FTP_GET, and FTPPUT</td></tr><tr><td>Outgoing interface</td><td>virtual-wan-link</td></tr><tr><td>Shared Shaper</td><td>Enable and set to low-priority</td></tr><tr><td>Reverse Shaper</td><td>Enable and set to low-priority</td></tr></table>

c. Click OK 

6. Go to Network > SD-WAN, select the SD-WAN Rules tab, and click Create New. 

a. Enter a name for the rule, such as Internet. 

b. In the Destination section, click Address and select the VoIP server that you created in the firewall address. 

c. Under Outgoing Interfaces select Manual. 

d. For Interface preference select wan1. 

e. Click OK. 

7. Use CLI commands to modify DSCP settings. See the DSCP CLI commands below. 

# To configure the firewall policy using the CLI:

```txt
config firewall policy  
edit 1  
set name "1"  
set srcintf "dmz"  
set dstintf "virtual-wan-link"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set utm-status enable  
set ssl-ssh-profile "certificate-inspection"  
set application-list "default"  
set nat enable  
next  
end 
```

# To configure the firewall traffic shaper priority using the CLI:

```txt
config firewallshapertraffic-shaperedit"high-priority"set maximum-bandwidth1048576setper-policy enable 
```

```txt
next edit "low-priority" set guaranteed-bandwidth 1000 set maximum-bandwidth 1048576 set priority low set per-policy enable next end 
```


To configure the firewall traffic shaping policy using the CLI:


```txt
config firewall shaping-policy edit 1 set name"HTTP-https" set service"HTTP" "HTTPS" set dstintf"virtual-wan-link" set traffic-shaper"high-priority" set traffic-shaper-reverse"high-priority" set srcaddr "all" set dstaddr "all" next edit 2 set name"FTP" set service"FTP"FTP_GET"FTPPUT" set dstintf"virtual-wan-link" set traffic-shaper"low-priority" set traffic-shaper-reverse"low-priority" set srcaddr "all" set dstaddr "all" next end 
```


To configure SD-WAN traffic shaping and QoS with SD-WAN in the CLI:


```tcl
config system sdwan  
set status enable  
config members  
edit 1  
    set interface "wan1"  
    set gateway 172.16.20.2  
next  
edit 2  
    set interface "wan2"  
    set gateway 10.100.20.2  
next  
end  
config service  
edit 1  
    set name "SIP"  
    set priority-members 1  
    set dst "voip-server" 
```

```txt
set dscp-forward enable set dscp-forward-tag 101110 next end end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/86cdba07dd69f2c96f99cbbfe1a6614a8902de14be3802a34dd254d3840a9dd8.jpg)


If no SD-WAN zone is specified, members are added to the default virtual-wan-link zone. 


To use the diagnose command to check if specific traffic is attached to the correct traffic shaper:


# diagnose firewall iprobe list 100015   
policy index $= 1$ uuid_idx $\coloneqq 0$ action $\equiv$ accept   
flag (0): shapers: origin $\equiv$ high-priority(2/0/134217728) reply $\equiv$ high-priority(2/0/134217728) cos_fwd $\coloneqq 0$ cos_rev $\coloneqq 0$ group $= 00100015$ av $= 00000000$ au $= 00000000$ split $= 00000000$ host $= 0$ chk_client_info $\coloneqq 0\times 0$ app_list $= 0$ ips_view $= 0$ misc $= 0$ dd_type $= 0$ dd_mode $= 0$ zone(1): 0 -> zone(2): 36 38 source(1): 0.0.0.0-255.255.255.255, uuid_idx $= 6$ dest(1): 0.0.0.0-255.255.255.255, uuid_idx $= 6$ service(2): [6:0x0:0/(1,65535)-(80,80)] helper:auto [6:0x0:0/(1,65535)-(443,443)] helper:auto   
policy index $= 2$ uuid_idx $= 0$ action $\equiv$ accept   
flag (O): shapers: origin $\equiv$ low-priority(4/128000/134217728) reply $\equiv$ low-priority(4/128000/134217728) cos_fwd $\coloneqq 0$ cos_rev $\coloneqq 0$ group $= 00100015$ av $= 00000000$ au $= 00000000$ split $= 00000000$ host $= 0$ chk_client_info $\coloneqq$ 0xO app_list $= 0$ ips_view $= 0$ misc $= 0$ dd_type $= 0$ dd_mode $= 0$ zone(1): O -> zone(2): 36 38 source(1): 0.0.0.0-255.255.255.255, uuid_idx $= 6$ dest(1): 0.0.0.0-255.255.255.255, uuid_idx $= 6$ service(3): [6:OxO:O/(1,65535)-(21,21)] helper:auto [6:OxO:O/(1,65535)-(21,21)] helper:auto [6:OxO:O/(1,65535)-(21,21)] helper:auto 


To use the diagnose command to check if the correct traffic shaper is applied to the session:


```txt
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=11 expire=3599 timeout=3600 flags=00000000  
sockflag=00000000 sockport=0 avidx=0 use=5  
origin-shaper=low-priority prio=4 guarantee 128000Bps max 128000Bps traffic 1050Bps drops OB  
reply-shaper= 
```

per_ip_shaper=   
class_id $= 0$ shaping_policy_id $= 2$ ha_id $= 0$ policy_dir $= 0$ tunnel=/helper $\equiv$ ftp vlan_cost $= 0 / 255$ state $\equiv$ may_dirty npu npd os mif route Preserve   
statistic(bytes/packets/allow_err): org $= 868 / 15 / 1$ reply $= 752 / 10 / 1$ tuples $= 2$ tx speed(Bps/kbps):76/0 rx speed(Bps/kbps):66/0   
origin->sink:org pre->post,reply pre->post dev $= 39 - > 38 / 38 - > 39$ gwy $= 172.16.200.55 / 0.0.0.0$ hook $\equiv$ post dir $\equiv$ org act $\equiv$ snat 10.1.100.11:58241->172.16.200.55:21(172.16.200.1:58241)   
hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 172.16.200.55:21->172.16.200.1:58241(10.1.100.11:58241)   
pos/(before,after) $0 / (0,0)$ ， $0 / (0,0)$ misc $= 0$ policy_id $= 1$ auth_info $= 0$ chk_client_info $= 0$ vd $= 4$ serial $= 0003255f$ tos $= \mathrm{ff} / \mathrm{ff}$ app_list $= 0$ app $= 0$ url_cat $= 0$ sdwan_mbr_seq $= 0$ sdwan_service_id $= 0$ rpdb_link_id $= 00000000$ dd_type $= 0$ dd_mode $= 0$ npu_state $= 0\times 100000$ npu info:flag $= 0x00 / 0x00$ ,offload $= 0 / 0$ ,ips_offload $= 0 / 0$ , Epid $= 0 / 0$ ,ipid $= 0 / 0$ ,vlan $= 0x0000 / 0x0000$ vlifid $= 0 / 0$ ,vtag_in $= 0\times 0000 / 0\times 0000$ in_npu $= 0 / 0$ ,out_npu $= 0 / 0$ ,fwd_en $= 0 / 0$ ,qid $= 0 / 0$ no_ofld_reason:offload-denied helper   
total session 1 


To use the diagnose command to check the status of a shared traffic shaper:


```txt
diagnose firewall shaper traffic-shaper list   
name high-priority   
maximum-bandwidth 131072 KB/sec   
guaranteed-bandwidth 0 KB/sec   
current-bandwidth 0 B/sec   
priority 2   
tos ff   
packets dropped 0   
bytes dropped 0   
name low-priority   
maximum-bandwidth 131072 KB/sec   
guaranteed-bandwidth 125 KB/sec   
current-bandwidth 0 B/sec   
priority 4   
tos ff   
packets dropped 0   
bytes dropped 0   
name high-priority   
maximum-bandwidth 131072 KB/sec   
guaranteed-bandwidth 0 KB/sec   
current-bandwidth 0 B/sec   
priority 2   
policy 1   
tos ff   
packets dropped 0   
bytes dropped 0 
```

```txt
name low-priority  
maximum-bandwidth 131072 KB/sec  
guaranteed-bandwidth 125 KB/sec  
current-bandwidth 0 B/sec  
priority 4  
policy 2  
tos ff  
packets dropped 0  
bytes dropped 0 
```

# Troubleshooting SD-WAN

The following topics provide instructions on SD-WAN troubleshooting: 

l Tracking SD-WAN sessions on page 1468 

l Understanding SD-WAN related logs on page 1468 

l SD-WAN related diagnose commands on page 1472 

l Using SNMP to monitor health check on page 1477 

# Tracking SD-WAN sessions

You can check the destination interface in Dashboard $>$ FortiView Sessions in order to see which port the traffic is being forwarded to. 

The example below demonstrates a source-based load-balance between two SD-WAN members: 

l If the source IP address is an even number, it will go to port13. 

l If the source IP address is an odd number, it will go to port12. 

<table><tr><td colspan="11">FortiView Sessions</td></tr><tr><td colspan="11">Add Filter</td></tr><tr><td>Source</td><td>Device</td><td>Destination</td><td>Application</td><td>Protocol</td><td>Source Port</td><td>Destination Port</td><td>Bytes</td><td>Packets</td><td>Duration (second...</td><td>Destination Interface</td></tr><tr><td>10.2.0.21</td><td>00:00:00:00:00:00</td><td>50.200.244.000</td><td>UDP/123</td><td>UDP</td><td>123</td><td>123</td><td>152 B |</td><td>2 |</td><td>2m 11s</td><td>port12</td></tr><tr><td>10.2.0.15</td><td>00:00:00:00:00:00</td><td>95.217.180.000</td><td>UDP/123</td><td>UDP</td><td>123</td><td>123</td><td>152 B |</td><td>2 |</td><td>1m 49s</td><td>port13</td></tr><tr><td>10.2.0.16</td><td>00:00:00:00:00:00</td><td>4.53.100.000</td><td>UDP/123</td><td>UDP</td><td>123</td><td>123</td><td>152 B |</td><td>2 |</td><td>12s</td><td>port13</td></tr><tr><td>10.1.0.16</td><td>00:00:00:00:00:00</td><td>90.245.170.000</td><td>UDP/123</td><td>UDP</td><td>123</td><td>123</td><td>152 B |</td><td>2 |</td><td>56s</td><td>port13</td></tr><tr><td>10.100.88.4</td><td>00:00:00:00:00:00</td><td>209.020.047.000</td><td>FortiguardSearch</td><td>UDP</td><td>45932</td><td>53</td><td>0 B</td><td>0</td><td>2m 1s</td><td>port12</td></tr><tr><td>10.1.0.11</td><td>00:00:00:00:00:00</td><td>66.80.78.000</td><td>UDP/123</td><td>UDP</td><td>123</td><td>123</td><td>152 B |</td><td>2 |</td><td>58s</td><td>port13</td></tr><tr><td>10.100.88.4</td><td>00:00:00:00:00:00</td><td>209.200.147.000</td><td>FortiguardSearch</td><td>UDP</td><td>44624</td><td>53</td><td>0 B</td><td>0</td><td>1m 36s</td><td>port13</td></tr><tr><td>10.1.0.14</td><td>00:00:00:00:00:00</td><td>50.205.240.000</td><td>UDP/123</td><td>UDP</td><td>123</td><td>123</td><td>152 B |</td><td>2 |</td><td>12s</td><td>port13</td></tr><tr><td>10.1.0.16</td><td>00:00:00:00:00:00</td><td>104.105.082.000</td><td>UDP/123</td><td>UDP</td><td>123</td><td>123</td><td>152 B |</td><td>2 |</td><td>1m 49s</td><td>port13</td></tr><tr><td>10.2.0.16</td><td>00:00:00:00:00:00</td><td>90.217.188.000</td><td>UDP/123</td><td>UDP</td><td>123</td><td>123</td><td>152 B |</td><td>2 |</td><td>58s</td><td>port13</td></tr><tr><td>10.1.0.14</td><td>00:00:00:00:00:00</td><td>206.209.0.000</td><td>UDP/123</td><td>UDP</td><td>123</td><td>123</td><td>152 B |</td><td>2 |</td><td>1m 26s</td><td>port12</td></tr><tr><td>10.2.0.17</td><td>00:00:00:00:00:00</td><td>4.50.160.000</td><td>UDP/123</td><td>UDP</td><td>123</td><td>123</td><td>152 B |</td><td>2 |</td><td>1m 26s</td><td>port12</td></tr><tr><td>10.100.88.4</td><td>00:00:00:00:00:00</td><td>209.220.147.000</td><td>FortiguardSearch</td><td>UDP</td><td>56358</td><td>53</td><td>0 B</td><td>0</td><td>1m 26s</td><td>port13</td></tr><tr><td>10.100.88.4</td><td>00:00:00:00:00:00</td><td>96.40.30.000</td><td>FortiguardSearch</td><td>UDP</td><td>28454</td><td>53</td><td>0 B</td><td>0</td><td>2m 44s</td><td>port13</td></tr><tr><td>10.100.88.2</td><td>00:00:00:00:00:00</td><td>90.40.33.000</td><td>HTTPS.BROWSER</td><td>TCP</td><td>42908</td><td>443</td><td>1.77 kB |</td><td>11 |</td><td>46s</td><td>port13</td></tr><tr><td>10.100.88.4</td><td>00:00:00:00:00:00</td><td>90.45.30.000</td><td>FortiguardSearch</td><td>UDP</td><td>27164</td><td>53</td><td>0 B</td><td>0</td><td>1m 14s</td><td>port13</td></tr></table>

# Understanding SD-WAN related logs

This topic lists the SD-WAN related logs and explains when the logs will be triggered. 

# Health-check detects a failure:

l When health-check detects a failure, it will record a log: 

1: date=2021-04-20 time=17:06:31 eventtime=1618963591590008160 tz="-0700" logid="0100022921" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "system" level $\mathbf { \Psi } _ { \cdot } =$ "critical" vd $=$ "root" logdesc $=$ "Routing information changed" name $^ { \ast = }$ "test" interface $=$ "R150" status $=$ "down" msg="Static route on interface R150 may be removed by health-check test. Route: (10.100.1.2->10.100.2.22 ping-down)" 

l When health-check detects a recovery, it will record a log: 

2: date=2021-04-20 time=17:11:46 eventtime=1618963906950174240 tz="-0700" logid="0100022921" type="event" subtype $^ { \ast = }$ "system" level $=$ "critical" vd="root" logdesc $=$ "Routing information changed" name $^ { \ast = }$ "test" interface $=$ "R150" status $=$ "up" msg="Static route on interface R150 may be added by health-check test. Route: (10.100.1.2->10.100.2.22 ping-up)" 

# Health-check has an SLA target and detects SLA qualification changes:

l When health-check has an SLA target and detects SLA changes, and changes to fail: 

1: date=2021-04-20 time=21:32:33 eventtime $=$ 1618979553388763760 tz="-0700" logid="0113022923" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "sdwan" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd="root" logdesc $=$ "SDWAN status" eventtype $=$ "Health Check" healthcheck $=$ "test" slatargetid $^ { = 1 }$ oldvalue="2" newvalue $=$ "1" msg="Number of pass member changed." 

2: date=2021-04-20 time=21:32:33 eventtime=1618979553388751880 tz="-0700" logid="0113022923" type="event" subtype $^ { \ast = }$ "sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype="Health Check" healthcheck $=$ "test" slatargetid=1 member $=$ "1" msg $=$ "Member status changed. Member out-ofsla." 

l When health-check has an SLA target and detects SLA changes, and changes to pass: 

1: date=2021-04-20 time=21:38:49 eventtime $=$ 1618979929908765200 tz="-0700" logid="0113022923" type="event" subtype $^ { \ast = }$ "sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype $=$ "Health Check" healthcheck $=$ "test" slatargetid $^ { = 1 }$ oldvalue="1" newvalue="2" msg="Number of pass member changed." 

2: date=2021-04-20 time=21:38:49 eventtime=1618979929908754060 tz="-0700" logid="0113022923" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "sdwan" level $\mathbf { \Psi } _ { \cdot } =$ "information" vd="root" logdesc $=$ "SDWAN status" eventtype $=$ "Health Check" healthcheck $=$ "test" slatargetid=1 member $=$ "1" msg $=$ "Member status changed. Member in sla." 

# SD-WAN calculates a link's session/bandwidth over/under its ratio and stops/resumes traffic:

l When SD-WAN calculates a link's session/bandwidth over its configured ratio and stops forwarding traffic: 

1: date=2021-04-20 time=21:55:14 eventtime $=$ 1618980914728863220 tz="-0700" logid="0113022924" type $^ { \ast = }$ "event" subtype $^ { \ast = }$ "sdwan" level="notice" vd="root" logdesc="SDWAN volume status" eventtype $=$ "Volume" interface $^ { \ast = }$ "R160" member="2" msg="Member enters into conservative status with limited ablity to receive new sessions for too much traffic." 

l When SD-WAN calculates a link's session/bandwidth according to its ratio and resumes forwarding traffic: 

```txt
2: date=2021-04-20 time=22:12:52 eventtime=1618981972698753360 tz=-0700" logid="0113022924"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN volume status"
eventtype="Volume" interface="R160" member="2" msg="Member resume normal status to receive new sessions for internal adjustment" 
```

# The SLA mode service rule's SLA qualified member changes:

l When the SLA mode service rule's SLA qualified member changes. In this example R150 fails the SLA check, but is still alive: 

```txt
1: date=2021-04-20 time=22:40:46 eventtime=1618983646428803040 tz=-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" serviceid=1 service="test" seq="2,1" msg="Service prioritized by SLA will be redirected in sequence order." 
```

l When the SLA mode service rule's SLA qualified member changes. In this example R150 changes from fail to pass: 

```txt
2: date=2021-04-20 time=22:41:51 eventtime=1618983711678827920 tz=-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" serviceid=1 service="test" seq="1,2" msg="Service prioritized by SLA will be redirected in sequence order." 
```

# The priority mode service rule member's link status changes:

l When priority mode service rule member's link status changes. In this example R150 changes to better than R160, and both are still alive: 

```txt
1: date=2021-04-20 time=22:56:55 eventtime=1618984615708804760 tz=-0700" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status"
eventtype="Service" serviceid=1 service="test" metric="packet-loss" seq="2,1" msg="Service"
prioritized by performance metric will be redirected in sequence order." 
```

l When priority mode service rule member's link status changes. In this example R160 changes to better than R150, and both are still alive: 

```html
2: date=2021-04-20 time=22:56:58 eventtime=1618984618278852140 tz=-0700" logid="0113022923" type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype="Service" serviceid=1 service="test" metric="packet-loss" seq="1,2" msg="Service prioritized by performance metric will be redirected in sequence order." 
```

# SD-WAN member is used in service and it fails the health-check:

l When SD-WAN member fails the health-check, it will stop forwarding traffic: 

```txt
1: date=2021-04-20 time=23:04:32 eventtime=1618985072898756700 tz=-0700" logid="0113022923" type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status" 
```

eventtype $^ { \ast = }$ "Service" interface $^ { \ast = }$ "R150" member $" =$ "1" serviceid=1 service $=$ "test" gateway=10.100.1.1 msg="Member link is unreachable or miss threshold. Stop forwarding traffic. " 

l When SD-WAN member passes the health-check again, it will resume forwarding logs: 

2: date=2021-04-20 time=23:06:08 eventtime=1618985168018789600 tz="-0700" logid="0113022923" type $=$ "event" subtype $^ { \ast = }$ "sdwan" level $=$ "notice" vd="root" logdesc $=$ "SDWAN status" eventtype $=$ "Service" interface="R150" member $: =$ "1" serviceid=1 service $=$ "test" gateway=10.100.1.1 msg="Member link is available. Start forwarding traffic. " 

# Load-balance mode service rule's SLA qualified member changes:

l When load-balance mode service rule's SLA qualified member changes. In this example R150 changes to not meet SLA: 

1: date=2021-04-20 time=23:10:24 eventtime $=$ 1618985425048820800 tz="-0700" logid="0113022923" type="event" subtype $^ { \ast = }$ "sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype $=$ "Service" serviceid=1 service $^ { \ast = }$ "test" member="2(R160)" msg="Service will be load balanced among members with available routing." 

l When load-balance mode service rule's SLA qualified member changes. In this example R150 changes to meet SLA: 

2: date=2021-04-20 time=23:11:34 eventtime $=$ 1618985494478807100 tz="-0700" logid="0113022923" type $=$ "event" subtype $^ { \ast = }$ "sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype="Service" serviceid $^ { = 1 }$ service $^ { \ast = }$ "test" member="2(R160),1(R150)" msg="Service will be load balanced among members with available routing." 

# SLA link status logs, generated with interval sla-fail-log-period or sla-pass-log-period:

l When SLA fails, SLA link status logs will be generated with interval sla-fail-log-period: 

1: date=2021-04-20 time=23:18:10 eventtime=1618985890469018260 tz="-0700" logid="0113022925" type="event" subtype $^ { \ast = }$ "sdwan" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd="root" logdesc="SDWAN SLA information" eventtype $=$ "SLA" healthcheck="test" slatargetid=1 interface $=$ "R150" status $=$ "up" latency="0.061" jitter="0.004" packetloss="2.000%" inbandwidthavailable $=$ "0kbps" outbandwidthavailable $=$ "200.00Mbps" bibandwidthavailable $^ { \ast = }$ "200.00Mbps" inbandwidthused="1kbps" outbandwidthused $=$ "1kbps" bibandwidthused $=$ "2kbps" slamap $^ { 1 = }$ "0x0" metric $=$ "packetloss" msg $=$ "Health Check SLA status. SLA failed due to being over the performance metric threshold." 

l When SLA passes, SLA link status logs will be generated with interval sla-pass-log-period: 

2: date=2021-04-20 time=23:18:12 eventtime=1618985892509027220 tz="-0700" logid="0113022925" type="event" subtype $^ { \ast = }$ "sdwan" level $\mathbf { \Psi } _ { \cdot } =$ "information" vd="root" logdesc $=$ "SDWAN SLA information" eventtype="SLA" healthcheck $=$ "test" slatargetid=1 interface $^ { 1 = }$ "R150" status $=$ "up" latency="0.060" jitter="0.003" packetloss $=$ "0.000%" inbandwidthavailable $=$ "0kbps" outbandwidthavailable $=$ "200.00Mbps" bibandwidthavailable $^ { \ast = }$ "200.00Mbps" inbandwidthused="1kbps" outbandwidthused $=$ "1kbps" bibandwidthused="2kbps" slamap $^ { 1 = }$ "0x1" msg $=$ "Health Check SLA status." 

# SD-WAN related diagnose commands

This topic lists the SD-WAN related diagnose commands and related output. 

# To check SD-WAN health-check status:

```python
FGT # diagnose sys sdwan health-check  
Health Check(server):  
Seq(1 R150): state(alive), packet-loss(0.000%) latency(0.110), jitter(0.024) sla_map=0x0  
Seq(2 R160): state(alive), packet-loss(0.000%) latency(0.068), jitter(0.009) sla_map=0x0 
```

```python
FGT # diagnose sys sdwan health-check  
Health Check(ping):  
Seq(1 R150): state(alive), packet-loss(0.000%) latency(0.100), jitter(0.017) sla_map=0x0  
Seq(2 R160): state(dead), packet-loss(100.000%) sla_map=0x0 
```

```python
FGT # diagnose sys sdwan health-check google  
Health Check(google):  
Seq(1 R150): state(alive), packet-loss(0.000%) latency(0.081), jitter(0.019) sla_map=0x0  
Seq(2 R160): state(alive), packet-loss(0.000%) latency(0.060), jitter(0.004) sla_map=0x0 
```

# To check SD-WAN member status:

l When SD-WAN load-balance mode is source-ip-based/source-dest-ip-based. 

```txt
FGT # diagnose sys sdwan member  
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024, weight: 0  
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024, weight: 0 
```

l When SD-WAN load-balance mode is weight-based. 

```txt
FGT # diagnose sys sdwan member  
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024, weight: 33  
Session count: 15  
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024, weight: 66  
Session count: 1 
```

l When SD-WAN load-balance mode is measured-volume-based. 

l Both members are under volume and still have room: 

```txt
FGT # diagnose sys sdwan member  
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024, weight: 33  
Config volume ratio: 33, last reading: 218067B, volume room 33MB  
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024, weight: 66  
Config volume ratio: 66, last reading: 202317B, volume room 66MB 
```

l Some members are overloaded and some still have room: 

```txt
FGT # diagnose sys sdwan member  
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024, weight: 0  
Config volume ratio: 33, last reading: 1287767633B, overload volume 517MB  
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024, weight: 63  
Config volume ratio: 66, last reading: 1686997898B, volume room 63MB 
```

l When SD-WAN load balance mode is usage-based/spillover. 

l When no spillover occurs: 

```txt
FGT # diagnose sys sdwan member  
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024, weight: 255  
Egress-spillover-threshold: 400kbit/s, ingress-spillover-threshold: 300kbit/s  
Egress-overbps=0, ingress-overbps=0  
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024, weight: 254  
Egress-spillover-threshold: 0kbit/s, ingress-spillover-threshold: 0kbit/s  
Egress-overbps=0, ingress-overbps=0 
```

l When member has reached limit and spillover occurs: 

```txt
FGT # diagnose sys sdwan member  
Member(1): interface: R150, gateway: 10.100.1.1 2000:10:100:1::1, priority: 0 1024, weight: 255  
Egress-spillover-threshold: 400kbit/s, ingress-spillover-threshold: 300kbit/s  
Egress-overbps=1, ingress-overbps=0  
Member(2): interface: R160, gateway: 10.100.1.5 2000:10:100:1::5, priority: 0 1024, weight: 254  
Egress-spillover-threshold: 0kbit/s, ingress-spillover-threshold: 0kbit/s  
Egress-overbps=0, ingress-overbps=0 
```

l You can also use the diagnose netlink dstmac list command to check if you are over the limit. 

```ini
FGT # diagnose netlink dstmac list R150
dev=R150 mac=00:00:00:00:00:00 vwl rx tcp mss=0 tx tcp mss=0 egress_overspill_
threshold=50000 egress_bytes=100982 egress_over_bps=1 ingress_overspill_threshold=37500
ingress_bytes=40 ingress_over_bps=0 sampler_rate=0 vw1-zone_id=1 intf_qua=0 
```

# To check SD-WAN service rules status:

l Manual mode service rules. 

```txt
FGT # diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x200  
Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)  
Members(2):  
1: Seq_num(1 R150), alive, selected  
2: Seq_num(2 R160), alive, selected  
Dst address(1):  
10.100.21.0-10.100.21.255 
```

l Auto mode service rules. 

```txt
FGT # diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x200  
Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(auto), link-cost-factor(latency), link-cost-threshold(10), health-check(ping)  
Members(2):  
1: Seq_num(2 R160), alive, latency: 0.066, selected  
2: Seq_num(1 R150), alive, latency: 0.093  
Dst address(1):  
10.100.21.0-10.100.21.255 
```

l Priority mode service rules. 

```txt
FGT # diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x200  
Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(priority), link-cost-factor(latency), link-cost-threshold(10), health-check(ping)  
Members(2):  
1: Seq_num(2 R160), alive, latency: 0.059, selected  
2: Seq_num(1 R150), alive, latency: 0.077, selected  
Dst address(1):  
10.100.21.0-10.100.21.255 
```

l Load-balance mode service rules. 

```txt
FGT # diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x200  
Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(load-balance hash-mode=round-robin)  
Members(2):  
1: Seq_num(1 R150), alive, sla(0x1), gid(2), num of pass(1), selected  
2: Seq_num(2 R160), alive, sla(0x1), gid(2), num of pass(1), selected  
Dst address(1):  
10.100.21.0-10.100.21.255 
```

l SLA mode service rules. 

```txt
FGT # diagnose sys sdwan service4  
Service(1): Address Mode(IPV4) flags=0x200  
Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order  
Members(2):  
1: Seq_num(1 R150), alive, sla(0x1), gid(0),cfg_order(0), cost(0), selected  
2: Seq_num(2 R160), alive, sla(0x1), gid(0),cfg_order(1), cost(0), selected  
Dst address(1):  
10.100.21.0-10.100.21.255 
```

# To check interface logs from the past 15 minutes:

```txt
FGT (root) # diagnose sys sdwan intf-sla-log R150  
Timestamp: Wed Apr 21 16:58:27 2021, used inbandwidth: 655bps, used outbandwidth: 81655306bps, used bibandwidth: 81655961bps, tx bys: 3413479982bytes, rx bytes: 207769bytes.  
Timestamp: Wed Apr 21 16:58:37 2021, used inbandwidth: 649bps, used outbandwidth: 81655540bps, 
```

used bibandwidth: 81656189bps, tx bys: 3515590414bytes, rx bytes: 208529bytes. Timestamp: Wed Apr 21 16:58:47 2021, used inbandwidth: 655bps, used outbandwidth: 81655546bps, used bibandwidth: 81656201bps, tx bys: 3617700886bytes, rx bytes: 209329bytes. Timestamp: Wed Apr 21 16:58:57 2021, used inbandwidth: 620bps, used outbandwidth: 81671580bps, used bibandwidth: 81672200bps, tx bys: 3719811318bytes, rx bytes: 210089bytes. Timestamp: Wed Apr 21 16:59:07 2021, used inbandwidth: 620bps, used outbandwidth: 81671580bps, used bibandwidth: 81672200bps, tx bys: 3821921790bytes, rx bytes: 210889bytes. Timestamp: Wed Apr 21 16:59:17 2021, used inbandwidth: 665bps, used outbandwidth: 81688152bps, used bibandwidth: 81688817bps, tx bys: 3924030936bytes, rx bytes: 211926bytes. Timestamp: Wed Apr 21 16:59:27 2021, used inbandwidth: 671bps, used outbandwidth: 81688159bps, used bibandwidth: 81688830bps, tx bys: 4026141408bytes, rx bytes: 212726bytes. 

# To check SLA logs in the past 10 minutes:

FGT (root) # diagnose sys sdwan sla-log ping 1 Timestamp: Wed Apr 21 17:10:11 2021, vdom root, health-check ping, interface: R150, status: up, latency: 0.079, jitter: 0.023, packet loss: $0 . 0 0 0 \%$ . Timestamp: Wed Apr 21 17:10:12 2021, vdom root, health-check ping, interface: R150, status: up, latency: 0.079, jitter: 0.023, packet loss: $0 . 0 0 0 \%$ . Timestamp: Wed Apr 21 17:10:12 2021, vdom root, health-check ping, interface: R150, status: up, latency: 0.081, jitter: 0.024, packet loss: $0 . 0 0 0 \%$ . Timestamp: Wed Apr 21 17:10:13 2021, vdom root, health-check ping, interface: R150, status: up, latency: 0.081, jitter: 0.025, packet loss: $0 . 0 0 0 \%$ . Timestamp: Wed Apr 21 17:10:13 2021, vdom root, health-check ping, interface: R150, status: up, latency: 0.082, jitter: 0.026, packet loss: $0 . 0 0 0 \%$ . Timestamp: Wed Apr 21 17:10:14 2021, vdom root, health-check ping, interface: R150, status: up, latency: 0.083, jitter: 0.026, packet loss: $0 . 0 0 0 \%$ . Timestamp: Wed Apr 21 17:10:14 2021, vdom root, health-check ping, interface: R150, status: up, latency: 0.084, jitter: 0.026, packet loss: $0 . 0 0 0 \%$ . 

# To check Application Control used in SD-WAN and the matching IP addresses:

FGT # diagnose sys sdwan internet-service-app-ctrl-list Gmail(15817 4294836957): 64.233.191.19 6 443 Thu Apr 22 10:10:34 2021 Gmail(15817 4294836957): 142.250.128.83 6 443 Thu Apr 22 10:06:47 2021 Facebook(15832 4294836806): 69.171.250.35 6 443 Thu Apr 22 10:12:00 2021 Amazon(16492 4294836342): 3.226.60.231 6 443 Thu Apr 22 10:10:57 2021 Amazon(16492 4294836342): 52.46.135.211 6 443 Thu Apr 22 10:10:58 2021 Amazon(16492 4294836342): 52.46.141.85 6 443 Thu Apr 22 10:10:58 2021 Amazon(16492 4294836342): 52.46.155.13 6 443 Thu Apr 22 10:10:58 2021 Amazon(16492 4294836342): 54.82.242.32 6 443 Thu Apr 22 10:10:59 2021 YouTube(31077 4294838537): 74.125.202.138 6 443 Thu Apr 22 10:06:51 2021 YouTube(31077 4294838537): 108.177.121.119 6 443 Thu Apr 22 10:08:24 2021 YouTube(31077 4294838537): 142.250.136.119 6 443 Thu Apr 22 10:02:02 2021 YouTube(31077 4294838537): 142.250.136.132 6 443 Thu Apr 22 10:08:16 2021 YouTube(31077 4294838537): 142.250.148.100 6 443 Thu Apr 22 10:07:28 2021 YouTube(31077 4294838537): 142.250.148.132 443 Thu Apr 22 10:10:32 2021 YouTube(31077 4294838537): 172.253.119.91 6 443 Thu Apr 22 10:02:01 2021 YouTube(31077 4294838537): 184.150.64.211 6 443 Thu Apr 22 10:04:36 2021 YouTube(31077 4294838537): 184.150.168.175 6 443 Thu Apr 22 10:02:26 2021 YouTube(31077 4294838537): 184.150.168.211 6 443 Thu Apr 22 10:02:26 2021 

```txt
YouTube(31077 4294838537): 184.150.186.141 6 443 Thu Apr 22 10:02:26 2021  
YouTube(31077 4294838537): 209.85.145.190 6 443 Thu Apr 22 10:10:36 2021  
YouTube(31077 4294838537): 209.85.200.132 6 443 Thu Apr 22 10:02:03 2021 
```

# To check the dynamic tunnel status:

```txt
diagnose sys link-monitor interface <name> <name>_0 
```

For example: 

```txt
# diagnose sys link-monitor interface vd2-2
Interface(vd2-2): state(up, since Tue Jun 15 12:31:28 2021), bandwidth(up:1299bps, down:0bps),
session count(IPv4:2, IPv6:0), tx(2409919 bytes), rx(5292290 bytes), latency(0.03), jitter(0.00),
packet-loss(0.00). 
```

```txt
# diagnose sys link-monitor interface vd2-2 vd2-2_0
Interface(vd2-2_0): state(up, since Tue Jun 15 15:21:52 2021), bandwidth(up:640bps, down:0bps),
session count(IPv4:0, IPv6:0), tx(102242 bytes), rx(16388 bytes), latency(0.03), jitter(0.00),
packet-loss(0.00). 
```

# To check BGP learned routes and determine if they are used in SD-WAN service:

```txt
FGT # get router info bgp network 10.100.11.0/24  
VRF 0 BGP routing table entry for 10.100.11.0/24  
Paths: (2 available, best #2, table Default-IP-Routing-Table)  
Advertised to non peer-group peers:  
10.100.1.1  
Original VRF 0  
20 10  
10.100.1.1 from 10.100.1.1 (5.5.5.5)  
Origin incomplete metric 0, route tag 15, localpref 100, valid, external, best Community: 30:5  
Advertised Path ID: 2  
Last update: Thu Apr 22 10:27:27 2021  
Original VRF 0  
20 10  
10.100.1.5 from 10.100.1.5 (6.6.6.6)  
Origin incomplete metric 0, route tag 15, localpref 100, valid, external, best Community: 30:5  
Advertised Path ID: 1  
Last update: Thu Apr 22 10:25:50 2021 
```

```txt
FGT # diagnose sys sdwan route-tag-list  
Route-tag: 15, address: v4(1), v6(0)Last write/now: 6543391 6566007 service(1), last read route-tag 15 at 6543420  
Prefix(24): Address list(1): 10.100.11.0-10.100.11.255 oif: 50 48 
```

```txt
FGT # diagnose firewall proute list  
list route policy info(vf=root): 
```

```txt
id=2133196801(0x7f260001) vw1.service=1(DataCenter) vw1_mbr_seq=1 2 dscp_tag=0xff 0xff flags=0x40  
order-addr tos=0x00 tos_mask=0x00 protocol=0 sport=0-65535 iif=0 dport=1-65535 oif=48(R150) oif=50  
(R160)  
destination(1): 10.100.11.0-10.100.11.255  
source wildcard(1): 0.0.0.0/0.0.0.0  
hit_count=0 last_used=2021-04-22 10:25:10 
```

# Using SNMP to monitor health check

You can monitor SD-WAN health check related statistics using SNMP. The MIB file can be downloaded by going to System $>$ SNMP and clicking Download FortiGate MIB File. 

The following OIDs can be monitored: 

<table><tr><td>Name</td><td>OID</td><td>Description</td></tr><tr><td>fgVWLHealthCheckLinkNumber</td><td>.1.3.6.1.4.1.12356.101.4.9.1</td><td>The number of health check links in fgVWLHealthCheckLinkTable</td></tr><tr><td>fgVWLHealthCheckLinkTable</td><td>.1.3.6.1.4.1.12356.101.4.9.2</td><td>SD-WAN health check statistics table.
This table has a dependent expansion relationship with fgVdTable.Only health checks with a configured member link are present in this table.</td></tr><tr><td>fgVWLHealthCheckLinkTableEntry</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>SD-WAN health check statistics on a virtual domain.</td></tr><tr><td>fgVWLHealthCheckLinkID</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.1</td><td>SD-WAN health check link ID.
Only health checks with configured member link are present in this table.
Virtual-wan-link health check link IDs are only unique within a virtual domain.</td></tr><tr><td>fgVWLHealthCheckLinkName</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.2</td><td>Health check name.</td></tr><tr><td>fgVWLHealthCheckLinkSeq</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.3</td><td>SD-WAN member link sequence.</td></tr><tr><td>fgVWLHealthCheckLinkState</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.4</td><td>Health check state on a specific member link.</td></tr><tr><td>fgVWLHealthCheckLinkLatency</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.5</td><td>The average latency of a health check on a specific member link within last 30 probes, in float number.</td></tr><tr><td>fgVWLHealthCheckLinkJitter</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.6</td><td>The average jitter of a health check on a specific member link within last 30 probes, in float number.</td></tr><tr><td>fgVWLHealthCheckLinkPacketSend</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.7</td><td>The total number of packets sent by a health check on a specific member link.</td></tr><tr><td>fgVWLHealthCheckLinkPacketRecv</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.8</td><td>The total number of packets received by a health check on a specific member link.</td></tr><tr><td>fgVWLHealthCheckLinkPacketLoss</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.9</td><td>The packet loss percentage of a health check on a specific member link within last 30 probes, in float number.</td></tr><tr><td>fgVWLHealthCheckLinkVdom</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.10</td><td>The VDOM that the link monitor entry exists in. This name corresponds to the fgVdEntName used in fgVdTable.</td></tr><tr><td>fgVWLHealthCheckLinkBandwidthIn</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.11</td><td>The available bandwidth of incoming traffic detected by a health check on a specific member link, in Mbps,</td></tr><tr><td>fgVWLHealthCheckLinkBandwidthOut</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.12</td><td>The available bandwidth of outgoing traffic detected by a health check on a specific member link, in Mbps.</td></tr><tr><td>fgVWLHealthCheckLinkBandwidthBi</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.13</td><td>The available bandwidth of bi-direction traffic detected by a health check on a specific member link, in Mbps.</td></tr><tr><td>fgVWLHealthCheckLinkIfName</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1.14</td><td>SD-WAN member interface name.</td></tr></table>

# Example

This example shows an SD-WAN health check configuration and its collected statistics. 


To configure the SD-WAN health check:


```txt
config system sdwan  
set status enable  
config zone  
edit "virtual-wan-link"  
next  
end  
config members  
edit 1  
set interface "port1"  
set gateway 192.168.2.1  
next  
edit 2  
set interface "MPLS"  
set zone "SD-Zone2"  
set cost 20  
next  
edit 3  
set interface "port2"  
next  
end  
config health-check  
edit "pingserver"  
set server "8.8.8.8"  
set ssl-fail-log-period 10  
set ssl-pass-log-period 20  
set members 2 1 3  
config ssl  
edit 1  
set link-cost-factor jitter packet-loss  
set packetloss-threshold 2  
next  
end  
next  
end 
```


The collected statistics:


```txt
fgVWLHealthCheckLinkID .1.3.6.1.4.1.12356.101.4.9.2.1 1 2 3
fgVWLHealthCheckLinkName .1.3.6.1.4.1.12356.101.4.9.2.1 pingserver pingserver pingserver
fgVWLHealthCheckLinkSeq .1.3.6.1.4.1.12356.101.4.9.2.1 2 1 3
fgVWLHealthCheckLinkState .1.3.6.1.4.1.12356.101.4.9.2.1 0 0 0 
```

<table><tr><td rowspan="2">fgVWLHealthCheckLinkLatency</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>39.302</td><td>43.124</td><td>44.348</td></tr><tr><td>.5</td><td></td><td></td><td></td></tr><tr><td rowspan="2">fgVWLHealthCheckLinkJitter</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>4.346</td><td>3.951</td><td>5.05</td></tr><tr><td>.6</td><td></td><td></td><td></td></tr><tr><td rowspan="2">fgVWLHealthCheckLinkPacketSe
nd</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>3657689</td><td>3657689</td><td>3657689</td></tr><tr><td>.7</td><td></td><td></td><td></td></tr><tr><td rowspan="2">fgVWLHealthCheckLinkPacketRec
v</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>3196258</td><td>3220258</td><td>3219466</td></tr><tr><td>.8</td><td></td><td></td><td></td></tr><tr><td rowspan="2">fgVWLHealthCheckLinkPacketLos
s</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>0</td><td>0</td><td>0</td></tr><tr><td>.9</td><td></td><td></td><td></td></tr><tr><td rowspan="2">fgVWLHealthCheckLinkVdom</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>root</td><td>root</td><td>root</td></tr><tr><td>.10</td><td></td><td></td><td></td></tr><tr><td rowspan="2">fgVWLHealthCheckLinkBandwidth
hIn</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>9999963</td><td>9999937</td><td>9999999</td></tr><tr><td>.11</td><td></td><td></td><td></td></tr><tr><td rowspan="2">fgVWLHealthCheckLinkBandwidth
hOut</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>9999981</td><td>9999953</td><td>9999998</td></tr><tr><td>.12</td><td></td><td></td><td></td></tr><tr><td rowspan="2">fgVWLHealthCheckLinkBandwidth
hBi</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>19999944</td><td>19999890</td><td>19999997</td></tr><tr><td>.13</td><td></td><td></td><td></td></tr><tr><td rowspan="2">fgVWLHealthCheckLinkIfName</td><td>.1.3.6.1.4.1.12356.101.4.9.2.1</td><td>MPLS</td><td>port1</td><td>port2</td></tr><tr><td>.14</td><td></td><td></td><td></td></tr></table>

# SD-WAN cloud on-ramp

In this example, you configure a connection to a new cloud deployment that has some remote servers. SD-WAN is used to steer traffic through the required overlay tunnel. 

The on-premise FortiGate has two internet connections, each with a single VPN connection. The two VPN gateways are configured on the cloud for redundancy, one terminating at the FortiGate-VM, and the other at the native AWS VPN Gateway. 

This example uses AWS as the Infrastructure as a Service (IaaS) provider, but the same configuration can also apply to other services. A full mesh VPN setup is not shown, but can be added later if required. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/09377fff7cb2c628dd1ea7f6e4fce4337adef85ffcb029bd9f0824e62a3e0376.jpg)


To connect to the servers that are behind the cloud FortiGate-VM, virtual IP addresses (VIPs) are configured on port2 to map to the servers: 

l VPN traffic terminating on port1 is routed to the VIP on port2 to access the web servers. 

l VPN traffic terminating on the VPN gateway accesses the VIPs on port2 directly. 

There are four major steps to configure this setup: 

1. Configuring the VPN overlay between the HQ FortiGate and cloud FortiGate-VM on page 1481 

2. Configuring the VPN overlay between the HQ FortiGate and AWS native VPN gateway on page 1486 

3. Configuring the VIP to access the remote servers on page 1490 

4. Configuring the SD-WAN to steer traffic between the overlays on page 1492 

After the configuration is complete, verify the traffic to ensure that the configuration is working as expected, see Verifying the traffic on page 1496. 

# Configuring the VPN overlay between the HQ FortiGate and cloud FortiGate-VM

# Configure the cloud FortiGate-VM

# To create an address for the VPN gateway:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Set Name to local_subnet_10_0_2_0. 

4. Set IP/Netmask to 10.0.2.0/24. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/671b8c939dfc53c8a6e63fb20be40854b490bb873fd940821a51d68859c14c67.jpg)


5. Click OK. 

# To configure a custom IPsec VPN:

1. Go to VPN > IPsec Wizard. 

2. Set Name to Core_Dialup. 

3. Set Template type to Custom. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/1323ccac2e02c1593a3f58a664dad5ad14856537f15e3ff9080e40253fc7a08c.jpg)


4. Click Next. 

5. Configure Network settings: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/bd1a1ad63e64a7bce8f85af621f19520d0c3f6a3914990cffddde9ee201abdce.jpg)


6. Configure Authentication settings: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/3fb21ecdad602276c5f8761c62826054d9342a88a75e6a3f75fbd83786fa5b31.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/2e8a8c176357abba5428a68f1153b44021e0c9c888dc666f779b394601e24ebd.jpg)


7. Leave the default Phase 1 Proposal settings and disable XAUTH. 

8. Configure the Phase 2 Selector settings: 

<table><tr><td>Name</td><td>Ent-Core</td></tr><tr><td>Local Address</td><td>Named Address - local_subnet_10_0_2_0</td></tr><tr><td>Remote Address</td><td>Named Address - all
This setting allows traffic originating from both the remote subnet 10.100.88.0 and the health checks from the VPN interface on the remote FortiGate. For increased security, each subnet can be specified individually.</td></tr></table>

9. Click OK. 

# To configure remote and local tunnel IP addresses:

1. Go to Network $>$ Interfaces and edit the Core_Dialup interface under port1. 

2. Set IP to 172.16.200.1. 

3. Set Remote IP/Netmask to 172.16.200.2 255.255.255.0. This is where remote health check traffic will come from. 

4. Enable Administrative access for HTTPS, PING, and SSH. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/4a78b192080f6fc607a64f6b4cdec4e920d692541536b9ab2a0b468357f2901c.jpg)


5. Click OK. 

# To configure a route to the remote subnet through the tunnel:

1. Go to Network $>$ Static Routes and click Create New. 

2. Set Destination to Subnet and enter the IP address and netmask: 10.100.88.0/255.255.255.0. 

3. Set Interface to Core_Dialup. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/c430ab1933de057897086c3982c473b12e9dfe3e73701ecb62f80f1c175c84f5.jpg)


4. Click OK. 

# To configure a firewall policy to allow traffic from the tunnel to port2:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/012d58a9f4254880f6425a64d490f5067abaf7a54a0c441da8407809d3f244c0.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/092b8675804f6bc5d9beaccfb75a3777caaea462cf64bdc9873b168cf2591be8.jpg)


3. Configure the remaining settings as required. 

4. Click OK. 

# Configure the HQ FortiGate

# To create an address for the VPN gateway:

1. Go to Policy & Objects $>$ Addresses and select Address. 

2. Click Create new. 

3. Set Name to remote_subnet_10_0_2_0. 

4. Set IP/Netmask to 10.0.2.0/24. 

5. Click OK. 

# To configure a custom IPsec VPN:

1. Go to VPN > IPsec Wizard. 

2. Set Name to FGT_AWS_Tun. 

3. Set Template type to Custom. 

4. Click Next. 

5. Configure Network settings: 

<table><tr><td>Remote Gateway</td><td>Static IP Address</td></tr><tr><td>IP Address</td><td>100.21.29.17</td></tr><tr><td>Interface</td><td>port5</td></tr><tr><td>NAT Traversal</td><td>Enable</td></tr></table>

6. Configure Authentication settings: 

<table><tr><td>Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared Key</td><td>Enter the pre-shared key.</td></tr><tr><td>Version</td><td>1</td></tr><tr><td rowspan="2">Mode</td><td>Aggressive</td></tr><tr><td>This setting allows the peer ID to be specified.</td></tr><tr><td>Accept Types</td><td>Any peer ID</td></tr></table>

7. Leave the default Phase 1 Proposal settings, except set Local ID to IaaS. 

8. Disable XAUTH. 

9. Configure the Phase 2 Selector settings: 

<table><tr><td>Name</td><td>FGT Aws_Tun</td></tr><tr><td>Local Address</td><td>Named Address - allThis setting allows traffic originating from both the local subnet 10.100.88.0 and the health checks from the VPN interface. For increased security, each subnet can be specified individually.</td></tr><tr><td>Remote Address</td><td>Named Address - remote subnet_10_0_2_0</td></tr></table>

10. Click OK. 

# To configure local and remote tunnel IP addresses:

1. Go to Network $>$ Interfaces and edit the FGT_AWS_Tun interface under port5. 

2. Set IP to 172.16.200.2. 

3. Set Remote IP/Netmask to 172.16.200.1 255.255.255.0. 

4. Enable Administrative access for HTTPS, PING, and SSH. 

5. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/60ec0cc898f71c42ab3d7c81fadeff2a241ea1d2f3fc2d16f702eabb9c09cc39.jpg)


Routing is defined when creating the SD-WAN interface. The firewall policy is created after the SD-WAN interface is defined. 

# Configuring the VPN overlay between the HQ FortiGate and AWS native VPN gateway

This example uses static routing. It is assumed that the AWS VPN Gateway is already configured, and that proper routing is applied on the corresponding subnet. 

# Verify the AWS configuration

See Creating routing tables and associate subnets in the AWS Administration Guide for configuration details. 

# To check the AWS configuration:

1. Go to Virtual Private Network $( V P N ) >$ Customer Gateways to confirm that the customer gateway defines the FortiGate IP address as its Gateway IP address, in this case 34.66.121.231. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/a7e7ba9e00c2567d56a57cd7d90affb80d612299b27030419e579c0335f320c3.jpg)


2. Go to Virtual Private Network (VPN) > Virtual Private Gateways to confirm that a virtual private gateway (VPG) has been created. In this case it is attached to the Cloud_onRamp VPC that contains the FortiGate and servers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/0f94056aacfeadfbf217ade0755f48bd56d68b04e0b597d79084c35a0147f13c.jpg)


3. Go to Virtual Private Network (VPN) > Site-to-Site VPN Connections to confirm that site-to-site VPN connections have been created and attached to the customer gateway and virtual private gateway. If Routing Options is Static, the IP prefix of the remote subnet on the HQ FortiGate (10.100.88.0) is entered here. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/246c19964c4d2e306d1e264dd9cd62905da4659c888e0db276b76098a770c490.jpg)


AWS site-to-site VPN always creates two VPN tunnels for redundancy. In this example, only Tunnel 1 is used. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/013611cfeba4895f275918e69aa37de975850cb171cc2fd792e10877183c32b2.jpg)


4. Click Download Configuration to download the FortiGate's tunnel configurations. The configuration can be referred to when configuring the FortiGate VPN. 

5. The new VPG is attached to your VPC, but to successfully route traffic to the VPG, proper routing must be defined. Go to Virtual Private Cloud $>$ Subnets, select the Cloud-OnRamp-VPN, and select the Route Table tab to verify that there are at least two routes to send traffic over the VPG. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/0b181724c5e198698733aa53a9bc5d6c39469881cce3e9849cc071ee67822b60.jpg)


l 169.254.0.0/24 defines the tunnel IP address. Health check traffic originating from the FortiGate will come from this IP range. 

l 10.100.0.0/16 defines the remote subnet from the HQ FortiGate. 

l Both routes point to the just created VPG vgw-04xxxx. 

6. On the cloud FortiGate-VM EC2 instances, ensure that port1 and port2 both have Source/Dest. Check set to false. This allows the FortiGate to accept and route traffic to and from a different network. If you launched the instance from the AWS marketplace, this setting defaults to true. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/4186449d83b9c2a681ba58728991b372162525cb67635784c59fc0d8e59cb28c.jpg)


# Configure routing to the VPG on the cloud FortiGate-VM

# To configure routing to the VPG on the cloud FortiGate-VM:

1. Go to Network $>$ Static Routes and click Create New. 

2. Set Destination to Subnet and enter the IP address and netmask: 10.100.88.0/255.255.255.0. 

3. Set Gateway Address to Specify and enter 10.0.2.1. 

4. Set Interface to port2. 

The new route must have the same Administrative Distance as the route that was created for traffic through the Core_Dialup tunnel to ensure that both routes are added to the routing table (see To configure a route to the remote subnet through the tunnel). 

The Gateway Address is arbitrarily set to 10.0.2.1. The VPG does not have an IP address, but the address defined here allows the FortiGate to route traffic out of port2, while AWS routes the traffic based on its routing table. 

5. Click OK. 

6. Go to Network $>$ Static Routes to view the configured static routes: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/1feba8cab33bda1cdf69dee7b95b79d900d2ab8f6e420e542e93f9cc3c7eb99c.jpg)


7. If Optimal dashboards is selected, go to Dashboard $>$ Network and expand the Routing widget to view the routing table. 

If Comprehensive dashboards is selected, go to Dashboard $>$ Routing Monitor and select Static & Dynamic in the widget toolbar to view the routing table: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/691b34e60d8e6e87ee0ed5e1ebf90bd5ea92666363d6d9434d63bfdbb0fb004a.jpg)


# Configure IPsec VPN on the HQ FortiGate

# To configure a custom IPsec VPN:

1. Go to VPN > IPsec Wizard. 

2. Set Name to AWS_VPG. 

3. Set Template type to Custom. 

4. Click Next. 

5. Configure Network settings: 

<table><tr><td>Remote Gateway</td><td>Static IP Address</td></tr><tr><td rowspan="2">IP Address</td><td>34.210.19.225</td></tr><tr><td>This address is taken from the downloaded AWS configuration file.</td></tr><tr><td>Interface</td><td>port1</td></tr><tr><td>NAT Traversal</td><td>Enable</td></tr></table>

6. Configure Authentication settings: 

<table><tr><td>Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared Key</td><td>Enter the pre-shared key.</td></tr><tr><td>Version</td><td>1</td></tr><tr><td>Mode</td><td>Main</td></tr></table>

7. Configure the Phase 1 Proposal settings using information from the downloaded AWS configuration file. 

8. Disable XAUTH. 

9. Configure the Phase 2 Selector settings: 

<table><tr><td>Name</td><td>AWS_VPG</td></tr><tr><td>Local Address</td><td>Named Address - all
This setting allows traffic originating from both the local subnet 10.100.88.0 and the health checks from the VPN interface. For increased security, each subnet can be specified individually.</td></tr><tr><td>Remote Address</td><td>Named Address - remote_subnet_10_0_2_0</td></tr></table>

10. Click OK. 

# To configure local and remote tunnel IP addresses:

1. Go to Network $>$ Interfaces and edit the AWS_VPG interface under port1. 

2. Set IP to 169.254.55.154. 

3. Set Remote IP/Netmask to 169.254.55.153 255.255.255.0. 

4. Enable Administrative access for HTTPS and PING. 

5. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/7b8a55922228960b10ffce12a2408b4af0bafd64f913fd840d25a1ad0a3fe005.jpg)


Routing is defined when creating the SD-WAN interface. The firewall policy is created after the SD-WAN interface is defined. 

# Configuring the VIP to access the remote servers

VIPs, interface IP addresses, and policies are created on the cloud FortiGate-VM to allow access to the remote servers. 

# To configure additional private IPs on AWS for the FortiGate VIP:

1. On the FortiGate EC2 instance, edit the Elastic Network Interface that corresponds to port2. In this example, Network Interface eth1. 

2. Go to Actions $>$ Manage IP Addresses. 

3. Add two private IP address in the 10.0.2.0/24 subnet. 

These address will be used in the VIPs on the FortiGate. This ensures that traffic to these IP addresses is routed to the FortiGate by AWS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/6a96b76d82eb924cbe70a7d2ed552acffe318e7ddc8b36b9c12f92ee039530f3.jpg)


4. Click Yes, Update. 

# To configure VIPs on the cloud FortiGate-VM:

1. Go to Policy & Objects $>$ Virtual IPs and select the Virtual IP tab. 

2. Click Create new. 

3. Configure the following: 

<table><tr><td>Name</td><td>VIP-HTTP</td></tr><tr><td>Interface</td><td>port2</td></tr><tr><td>External IP address/range</td><td>10.0.2.20</td></tr><tr><td>Map to IPv4 address/range</td><td>10.0.3.33</td></tr></table>

New Virtual IP 

Name VIP-HTTP Comments Color Change 

Network 

Interface 

Type 

External IP address/range 

Map to 

IPv4 address/range 

IPv6 address/range 

DMZ Segment (port2) 

Static NAT FQDN 

10.0.2.20 

10.0.3.33 

O Optional Filters 

O Port Forwarding 

OK 

Cancel 

# 4. Click OK.

5. Create a second VIP for the FTP server with the following settings: 

Name VIP-FTP 

Interface port2 

External IP address/range 10.0.2.21 

Map to IPv4 address/range 10.0.3.44 

New Virtual IP 

Name Comments 

Network 

Interface 

Type 

External IP address/range 

IPv4 address/range 

IPv6 address/range 

DMZ Segment (port2) 1 

Static NATFQDN 

10.0.2.21 

10.0.3.44 

O Optional Filters 

O Port Forwarding 

Cancel 

# To configure firewall policies to allow traffic from port2 to port3:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the following: 

Name 

To-WebServer 

<table><tr><td>Incoming Interface</td><td>port2</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>VIP-HTTP</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Enabled</td></tr></table>

3. Configure the remaining settings as required. 

4. Click OK. 

5. Create a second policy for the FTP VIP with the following settings: 

<table><tr><td>Name</td><td>To-FTP</td></tr><tr><td>Incoming Interface</td><td>port2</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>VIP-FTP</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Enabled</td></tr></table>

6. Click OK. 

<table><tr><td>Name</td><td>Source</td><td>Destination</td><td>Schedule</td><td>Service</td><td>Action</td><td>NAT</td><td>Security Profiles</td><td>Log</td><td>Bytes</td></tr><tr><td colspan="10">Core_Dialup → port2 1</td></tr><tr><td>Core_Dialup-to-port2</td><td>all</td><td>local_subnet_10_0_2_0</td><td>always</td><td>ALL</td><td>ACCEPT</td><td>Enabled</td><td>SSL no-inspection</td><td>UTM</td><td>0B</td></tr><tr><td colspan="10">port2→port3 2</td></tr><tr><td>To-WebServer</td><td>all</td><td>VIP-HTP</td><td>always</td><td>ALL</td><td>ACCEPT</td><td>Enabled</td><td>SSL no-inspection</td><td>UTM</td><td>0B</td></tr><tr><td>To-FTP</td><td>all</td><td>VIP-FTP</td><td>always</td><td>ALL</td><td>ACCEPT</td><td>Enabled</td><td>SSL no-inspection</td><td>UTM</td><td>0B</td></tr><tr><td colspan="10">Implicit 1</td></tr></table>

# Configuring the SD-WAN to steer traffic between the overlays

Configure the HQ FortiGate to use two overlay tunnels for SD-WAN, steering HTTPS and HTTP traffic through the FGT_AWS_Tun tunnel, and SSH and FTP throguh the AWS_VPG tunnel. 

1. Add SD-WAN member interfaces 

2. Configure a route to the remote network 

3. Configure firewall policies 

4. Configure a health check 

5. Configure SD-WAN rules 

# To add SD-WAN member interfaces:

1. Go to Network $>$ SD-WAN, select the SD-WAN Zones tab, and click Create New $>$ SD-WAN Member. 

2. Set Interface to AWS_VPG then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/9ea6471e8071661b56e5bfb4df926b607c9f4b8d5855c25c20e544e936716949.jpg)


3. Click Create New $>$ SD-WAN Member again. 

4. Set Interface to FGT_AWS_Tun. 

5. Set Gateway to 172.16.200.1. 

6. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/059d4c36e5850facd5613f07ab263ea6b39affe8c635518ae80b42f6b594c777.jpg)


# To configure a route to the remote network 10.0.2.0/24:

1. Go to Network $>$ Static Routes and click Create New. 

2. Set Destination to Subnet and enter the IP address and netmask: 10.0.2.0/255.255.255.0. 

3. Set Interface to virtual-wan-link. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/0eec95527eaf1ecfc511d768ca49453d91abcf3b90b1f1976403a7ec00e6cf00.jpg)


4. Click OK. 

Individual routes to each tunnel are automatically added to the routing table with the same distance: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/2d78e5e896dd9ead281bb3c3de98eea7165a81345414e8790bfb47626a0b1f5d.jpg)


# To configure firewall policies to allow traffic from the internal subnet to SD-WAN:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the following: 

<table><tr><td>Name</td><td>ISFW-to-laaS</td></tr><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Outgoing Interface</td><td>virtual-wan-link</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Enabled</td></tr></table>

3. Configure the remaining settings as required. 

4. Click OK. 

Once the firewall policies are configured, the VPN tunnels should come up when there is traffic. 

# To configure a health check to monitor the status of the tunnels:

As you are accessing the servers on the 10.0.2.0/24 subnet, it is preferable to use the FortiGate port2 interface as the ping server for detection. This ensures that, if the gateway is not reachable in either tunnel, its routes are brought down and traffic continues on the other tunnel. 

1. Go to Network $>$ SD-WAN, select the Performance SLAs tab, and click Create New. 

2. Configure the following: 

<table><tr><td>Name</td><td>ping_AWS_Gateway</td></tr><tr><td>Protocol</td><td>Ping</td></tr><tr><td>Server</td><td>10.0.2.10</td></tr></table>

# Participants

# Specify

Add AWS_VPG and FGT_AWS_Tun as participants. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/37d51aecf83cf6e333809c3c594d99ddccd06a47abf371a8c59808398f0b1c34.jpg)


# 3. Click OK.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/538ebe4e2f8e798e85c43785033fe42215a99fbf840fc5adbd7d5462bb4dde92.jpg)


Health check probes originate from the VPN interface's IP address. This is why the phase2 selectors are configured with Local Address set to all. 

# To configure SD-WAN rules to steer traffic:

HTTPS and HTTP traffic is steered to the FGT_AWS_Tun tunnel, and SSH and FTP traffic is steered to the AWS_VPG tunnel. The Manual algorithm is used in this example. 

1. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

2. Configure the following: 

<table><tr><td>Name</td><td>http-to-FGT Aws_Tun</td></tr><tr><td>Source Address</td><td>all</td></tr><tr><td>Address</td><td>remote subnet_10_0_2_0</td></tr><tr><td>Protocol</td><td>TCP</td></tr><tr><td>Port range</td><td>80 - 80</td></tr><tr><td>Outgoing Interfaces</td><td>Manual</td></tr><tr><td>Interface preference</td><td>FGT Aws_Tun</td></tr></table>

3. Click OK. 

4. Create other SD-WAN rules as required: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/19d698a29fbb3d309db0ec5581d4f767535dde77ec549d22df8f58db75d58155.jpg)


# Verifying the traffic

# To verify that pings are sent across the IPsec VPN tunnels

l On the HQ FortiGate, run the following CLI command: 

```txt
# diagnose sniffer packet any 'host 10.0.2.10' 4 0 1 interfaces=[any]  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[host 10.0.2.10]  
pcap_snapshot: snaplen raised from 0 to 262144  
2021-06-05 11:35:14.822600 AWS_VPG out 169.254.55.154 -> 10.0.2.10: icmp: echo request  
2021-06-05 11:35:14.822789 FGT Aws_Tun out 172.16.200.2 -> 10.0.2.10: icmp: echo request  
2021-06-05 11:35:14.877862 FGT Aws_Tun in 10.0.2.10 -> 172.16.200.2: icmp: echo reply  
2021-06-05 11:35:14.878887 AWS_VPG in 10.0.2.10 -> 169.254.55.154: icmp: echo reply 
```

l On the cloud FortiGate-VM, run the following CLI command: 

```markdown
# diagnose sniffer packet any 'host 10.0.2.10' 4 0 1 interfaces=[any]
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.0.2.10]
pcap_snapshot: snaplen raised from 0 to 262144
2021-06-05 11:37:57.176329 port2 in 169.254.55.154 -> 10.0.2.10: icmp: echo request
2021-06-05 11:37:57.176363 port2 out 10.0.2.10 -> 169.254.55.154: icmp: echo reply
2021-06-05 11:37:57.176505 Core_Dialup in 172.16.200.2 -> 10.0.2.10: icmp: echo request
2021-06-05 11:37:57.176514 Core_Dialup out 10.0.2.10 -> 172.16.200.2: icmp: echo reply 
```

# To verify the SLA health checks on the HQ FortiGate:

1. Go to Network $>$ SD-WAN, select the Performance SLAs tab, select Packet Loss, and click the ping_AWS_ Gateway SLA: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/5f2701e5f810dcbb2477bc53a4322b78e3f08098e7e391ccee77fd10b83773a8.jpg)


2. Run the following CLI command: 

```python
# diagnose sys sdwan health-check
...
Seq(1 AWS_VPG): state(alive), packet-loss(0.000%) latency(56.221), jitter(0.290) sla_map=0x0
Seq(2 FGT Aws_Tun): state(alive), packet-loss(0.000%) latency(55.039), jitter(0.223) sla_map=0x0 
```

# To verify service rules:

1. Go to Network $>$ SD-WAN and select the SD-WAN Rules tab: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/a7abe30e308b6c3197896579b81a53ced8439b7b12b64e0f307005413acca520.jpg)


2. Run the following CLI command: 

# diagnose sys sdwan service4   
Service(1):Address Mode(IPV4) flags $= 0\times 0$ Gen(1)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(6:80->80)，Mode(manual) Members: 1:Seq_num(2 FGT_AWS_Tun), alive, selected Src address: 0.0.0.0-255.255.255.255 Dst address: 10.0.2.0-10.0.2.255   
Service(2):Address Mode(IPV4) flags $= 0\times 0$ Gen(1)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(6:22->22)，Mode(manual) Members: 1:Seq_num(1 AWS_VPG)，alive,selected Src address: 

```txt
0.0.0.0-255.255.255.255  
Dst address: 10.0.2.0-10.0.2.255  
Service(3): Address Mode(IPV4) flags=0x0  
Gen(1), TOS(0x0/0x0), Protocol(6: 443->443), Mode(manual)  
Members: 1: Seq_num(2 FGT_AWS_Tun), alive, selected  
Src address: 0.0.0.0-255.255.255.255  
Dst address: 10.0.2.0-10.0.2.255  
Service(4): Address Mode(IPV4) flags=0x0  
Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)  
Members: 1: Seq_num(1 AWS_VPG), alive, selected  
Src address: 0.0.0.0-255.255.255.255  
Dst address: 10.0.2.21-10.0.2.21 
```

# To verify that sessions are going to the correct tunnel:

1. Run the following CLI command to verify that HTTPS and HTTP traffic destined for the Web server at 10.0.2.20 uses FGT_AWS_Tun: 

```ini
# diagnose sys session filter dst 10.0.2.20
# diagnose sys session list
session info: proto=6 proto_state=11 duration=2 expire=3597 timeout=3600 flags=00000000
socktype=0 sockport=0 avidx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=FGT Aws_Tun/ vlan_cos=0/255
state=log may_dirty npu f00 csv syncd_log app_valid
statistic(bytes/packets/allow_err): org=593/4/1 reply=3689/5/1 tuples=3
tx speed(Bps/kbps): 264/2 rx speed(Bps/kbps): 1646/13
origin->sink: org pre->post, reply pre->post dev=0->18/18->0 gwy=172.16.200.1/0.0.0.0
hook=post dir=org act=snat 10.100.88.101:55589->10.0.2.20:80(172.16.200.2:55589)
hook=pre dir=reply act=dnat 10.0.2.20:80->172.16.200.2:55589(10.100.88.101:55589)
hook=post dir=reply act=noop 10.0.2.20:80->10.100.88.101:55589(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=00:09:0f:00:03:01
misc=0 policy_id=32 auth_info=0 chk_client_info=0 vd=0
serial=00b7442c tos=ff/ff app_list=2000 app=34050 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id= ff000001 rpdb_svc_id=2154552596 ngfwid=n/a
npu_state=0x3041008
session info: proto=6 proto_state=66 duration=1 expire=3 timeout=3600 flags=00000000 
```

socktype $= 0$ sockport $\coloneqq 0$ av_idx $\coloneqq 0$ use $= 4$ origin-shaper $=$ reply-shaper $=$ per_ip_shaper $=$ class_id $\coloneqq 0$ ha_id $= 0$ policy_dir $= 0$ tunnel $=$ FGT Aws_Tun/ vlan_cost $= 0 / 255$ state $\equiv$ log may_dirty ndr f00 csv syncd log   
statistic(bytes/packets/allow_err): org $\coloneqq$ 48/1/0 reply $= 40 / 1 / 1$ tuples $= 3$ tx speed(Bps/kbps): 26/0 rx speed(Bps/kbps): 22/0   
orgin->sink: org pre->post, reply pre->post dev $= 5 - > 18 / 18 - > 5$ gwy $= 172.16.200.1 / 10.100.88.101$ hook $\equiv$ post dir $\equiv$ org act $\equiv$ snat 10.100.88.101:55621->10.0.2.20:443(172.16.200.2:55621) hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 10.0.2.20:443->172.16.200.2:55621(10.100.88.101:55621) hook $\equiv$ post dir $\equiv$ reply act $\equiv$ noop 10.0.2.20:443->10.100.88.101:55621(0.0.0.0:0) pos/(before,after) $0 / (0,0)$ , $0 / (0,0)$ src_mac $\coloneqq 00:09:0f:00:03:01$ misc $= 0$ policy_id $= 32$ auth_info $= 0$ chk_client_info $= 0$ vd $= 0$ serial $= 00b74b50$ tos $\equiv$ ff/ff app_list $= 2000$ app $= 0$ url_cat $= 0$ sdwan_mbr_seq $\equiv 0$ sdwan_service_id $= 0$ rpdb_link_id $=$ ff000003 rpdb_svc_id $= 2154552596$ ngfwid=n/a   
npu_state $= 0\times 3041008$ 

2. Run the following CLI command to verify that SSH and FTP traffic destined for the FTP server at 10.0.2.21 uses AWS_VPG: 

```ini
# diagnose sys session filter dst 10.0.2.20
# diagnose sys session list
session info: proto=6 proto_state=11 duration=197 expire=3403 timeout=3600 flags=00000000
socketype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=AWS_VPG/ helper=ftp vlan_cos=0/255
state=log may_dirty ndr npu f00 csv syncd log app_valid
statistic(bytes/packets/allow_err): org=580/12/1 reply=863/13/1 tuples=3
tx speed(Bps/kbps): 2/0 rx speed(Bps/kbps): 4/0
origin->sink: org pre->post, reply pre->post dev=5->17/17->5 gwy=169.254.55.153/10.100.88.101
hook=post dir=org act=snat 10.100.88.101:55528->10.0.2.21:21(169.254.55.154:55528)
hook=pre dir-reply act=dnat 10.0.2.21:21->169.254.55.154:55528(10.100.88.101:55528)
hook=post dir-reply act=noop 10.0.2.21:21->10.100.88.101:55528(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=00:09:0f:00:03:01
misc=0 policy_id=32 auth_info=0 chk_client_info=0 vd=0
serial=00b72a5f tos=ff/ff app_list=2000 app=15896 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpcdb_link_id= ff000004 rpdb_svc_id=2149689849 ngfwid=n/a
npu_state=0x3041008
session info: proto=6 proto_state=11 duration=3 expire=3596 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper= 
```

```python
class_id=0 ha_id=0 policy_dir=0 tunnel=AWS_VPG/ vlan_cos=0/255  
state=log may_dirty ndr npu f00 csv syncd_log app_valid  
statistic(bytes/packets/allow_err): org=1496/6/1 reply=1541/5/1 tuples=3  
tx speed(Bps/kbps): 416/3 rx speed(Bps/kbps): 429/3  
origin->sink: org pre->post, reply pre->post dev=5->17/17->5 gwy=169.254.55.153/10.100.88.101  
hook=post dir=org act=snat 10.100.88.101:55644->10.0.2.21:22(169.254.55.154:55644)  
hook=pre dir-reply act=dnat 10.0.2.21:22->169.254.55.154:55644(10.100.88.101:55644)  
hook=post dir-reply act=noop 10.0.2.21:22->10.100.88.101:55644(0.0.0.0:0)  
pos/(before,after) 0/(0,0), 0/(0,0)  
src_mac=00:09:0f:00:03:01  
misc=0 policy_id=32 auth_info=0CHK_client_info=0 vd=0  
serial=00b75287 tos=ff/ff app_list=2000 app=16060 url_cat=0  
sdwan_mbr_seq=0 sdwan_service_id=0  
rpdb_link_id= ff000002 rpdb_svc_id=2149689849 ngfwid=n/a  
npu_state=0x3041008 
```

# To simulate an issue on an overlay VPN tunnel:

On the cloud FortiGate-VM, disable the firewall policy allowing Core_Dialup to port2. 

1. Health-checks through the FGT_AWS_Tun tunnel fail: 

a. Go to Network $>$ SD-WAN, select the Performance SLAs tab, select Packet Loss, and click the ping_ AWS_Gateway SLA: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/a385533c-ec2e-4b3c-a80e-64f9c659caf3/b8921f0711de08998628dc5ce139abce42bd2579ab1b368d3953f7bd311a7b95.jpg)


b. Run the following CLI command: 

```python
# diagnose sys sdwan health-check
...
Seq(1 AWS_VPG): state(alive), packet-loss(0.000%) latency(52.746), jitter(0.713)sla_map=0x0
Seq(2 FGT Aws_Tun): state(dead), packet-loss(19.000%)sla_map=0x0 
```

2. Service rules show that the member is down: 