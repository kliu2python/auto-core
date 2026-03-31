```txt
set dpd enable  
set local-gw 35.170.66.108  
set dhgrp 2  
set proposal aes128-sha1  
set keylife 28800  
set remote-gw 3.214.239.164  
set psksecret iCelks@UOb8z4SYMRM6zlx.rU2C3jth  
set dpdRetryinterval 10  
next  
end 
```

# To configure IPsec for the first VPN tunnel:

The IPsec transform set defines the encryption, authentication, and IPsec mode parameters. 

```txt
config vpn ipsec phase2-interface edit "vpn-07e988ccc1d46f749-0" set phase1name "vpn-07e988ccc1d46f749-0" set proposal aes128-sha1 set dhgrp 2 set pfs enable set keylifeconds 3600 next end 
```

# To configure the tunnel interface for the first VPN tunnel:

You must configure a tunnel interface as the logical interface associated with the tunnel. All traffic routed to the tunnel interface must be encrypted and transmitted to the VPC. Similarly, traffic from the VPC will be logically received on this interface. 

You must configure the interface's address with your FortiGate's address. If the address changes, you must recreate the FortiGate and VPN connection with Amazon VPC. 

The tcp-mss option causes the router to reduce the TCP packets' maximum segment size to prevent packet fragmentation. 

```txt
config system interface edit "vpn-07e988ccc1d46f749-0" set vdom "root" set ip 169.254.45.90 255.255.255.255 set allowaccess ping set type tunnel set tcp-mss 1379 set remote-ip 169.254.45.89 set mtu 1427 set interface "wan1" next end 
```

# To configure BGP for the first VPN tunnel:

BGP is used within the tunnel to exchange prefixes between the virtual private gateway and your FortiGate. The virtual private gateway announces the prefix according to your VPC. 

The local BGP autonomous system number (ASN) (65000) is configured as part of your FortiGate. If you must change the ASN, you must recreate the FortiGate and VPN connection with AWS. 

Your FortiGate may announce a default route (0.0.0.0/0) to AWS. This is done using a prefix list and route map in FortiOS. 

```tcl
config router bgp  
set as 65000  
config neighbor  
edit 169.254.45.89  
set remote-as 64512  
next  
end  
end  
config router bgp  
config neighbor  
edit 169.254.45.89  
set capability-default-originate enable  
next  
end  
end  
config router prefix-list  
edit "default-route"  
config rule  
edit 1  
set prefix 0.0.0.0 0.0.0.0  
next  
end  
next  
end  
config router route-map  
edit "routingmap1"  
config rule  
edit 1  
set match-ip-address "default-route"  
next  
end  
next 
```

To advertise additional prefixes to the Amazon VPC, add these prefixes to the network statement and identify the prefix you want to advertise. Ensure that the prefix is present in the routing table of the device with a valid next-hop. If you want to advertise 192.168.0.0/16 to Amazon, you would do the following: 

```txt
config router bgp  
config network  
edit 1  
set prefix 192.168.0.0 255.255.0.0 
```

```txt
next end end 
```

# To configure firewall policies for the first VPN tunnel:

Create a firewall policy permitting traffic from your local subnet to the VPC subnet, and vice-versa. 

This example policy permits all traffic from the local subnet to the VPC. First, view all existing policies using the show firewall policy command. Then, create a new firewall policy starting with the next available policy ID. In this example, running show firewall policy displayed policies 1, 2, 3, and 4, so you would proceed to create policy 5. 

```txt
config firewall policy  
edit 5  
set srcintf "vpn-07e988ccc1d46f749-0"  
set dstintf internal  
set srcaddr all  
set dstaddr all  
set action accept  
set schedule always  
set service ANY  
next  
end  
config firewall policy  
edit 5  
set srcintf internal  
set dstintf "vpn-07e988ccc1d46f749-0"  
set srcaddr all  
set dstaddr all  
set action accept  
set schedule always  
set service ANY  
next  
end 
```

# To configure IKE for the second VPN tunnel:

A policy is established for the supported ISAKMP encryption, authentication, DH, lifetime, and key parameters. These sample configurations fulfill the minimum requirements for AES128, SHA1, and DH Group 2. Category VPN connections in the GovCloud AWS region have a minimum requirement of AES128, SHA2, and DH Group 14. To take advantage of AES256, SHA256, or other DH groups such as 14-18, 22, 23, and 24, you must modify these sample configuration files. Higher parameters are only available for VPNs of category "VPN", not for "VPN-Classic". 

Your FortiGate's external interface's address must be static. Your FortiGate may reside behind a device performing NAT. To ensure NAT traversal can function, you must adjust your firewall rules to unblock UDP port 4500. If not behind NAT, it is recommended to disable NAT traversal. 

Begin configuration in the root VDOM. The interface name must be shorter than 15 characters. It is best if the name is shorter than 12 characters. IPsec DPD causes periodic messages to be sent to ensure a security association remains operational. 

```txt
config vpn ipsec phase1-interface edit vpn-07e988ccc1d46f749-1 set interface "wan1" set dpd enable set local-gw 35.170.66.108 set dhgrp 2 set proposal aes128-sha1 set keylife 28800 set remote-gw 100.25.187.58 set psksecret IjFzyDneUtDdAT4RNmQ85apUG3y4Akre set dpd-reftryinterval 10 next end 
```

# To configure IPsec for the second VPN tunnel:

The IPsec transform set defines the encryption, authentication, and IPsec mode parameters. 

```txt
config vpn ipsec phase2-interface edit "vpn-07e988ccc1d46f749-1" set phase1name "vpn-07e988ccc1d46f749-1" set proposal aes128-sha1 set dhgrp 2 set pfs enable set keylifecseconds 3600 next end 
```

# To configure the tunnel interface for the second VPN tunnel:

You must configure a tunnel interface as the logical interface associated with the tunnel. All traffic routed to the tunnel interface must be encrypted and transmitted to the VPC. Similarly, traffic from the VPC will be logically received on this interface. 

You must configure the interface's address with your FortiGate's address. If the address changes, you must recreate the FortiGate and VPN connection with Amazon VPC. 

The tcp-mss option causes the router to reduce the TCP packets' maximum segment size to prevent packet fragmentation. 

```txt
config system interface edit "vpn-07e988ccc1d46f749-1" set vdom "root" set ip 169.254.44.162 255.255.255.255 set allowaccess ping set type tunnel set tcp-mss 1379 set remote-ip 169.254.44.161 set mtu 1427 set interface "wan1" next end 
```

# To configure BGP for the second VPN tunnel:

BGP is used within the tunnel to exchange prefixes between the virtual private gateway and your FortiGate. The virtual private gateway announces the prefix according to your VPC. 

The local BGP ASN (65000) is configured as part of your FortiGate. If you must change the ASN, you must recreate the FortiGate and VPN connection with AWS. 

Your FortiGate may announce a default route (0.0.0.0/0) to AWS. This is done using a prefix list and route map in FortiOS. 

```tcl
config router bgp  
set as 65000  
config neighbor  
edit 169.254.44.161  
set remote-as 64512  
next  
end  
end  
config router bgp  
config neighbor  
edit 169.254.44.161  
set capability-default-originate enable  
next  
end  
end  
config router prefix-list  
edit "default-route"  
config rule  
edit 1  
set prefix 0.0.0.0 0.0.0.0  
next  
end  
next  
end  
config router route-map  
edit "routingmap1"  
config rule  
edit 1  
set match-ip-address "default-route"  
next  
end  
next 
```

To advertise additional prefixes to the Amazon VPC, add these prefixes to the network statement and identify the prefix you want to advertise. Ensure that the prefix is present in the routing table of the device with a valid next-hop. If you want to advertise 192.168.0.0/16 to Amazon, you would do the following: 

```txt
config router bgp  
config network  
edit 1  
set prefix 192.168.0.0 255.255.0.0 
```

```txt
next end end 
```

# To configure firewall policies for the second VPN tunnel:

Create a firewall policy permitting traffic from your local subnet to the VPC subnet, and vice-versa. 

This example policy permits all traffic from the local subnet to the VPC. First, view all existing policies using the show firewall policy command. Then, create a new firewall policy starting with the next available policy ID. In this example, running show firewall policy displayed policies 1, 2, 3, 4, and 5, so you would proceed to create policy 6. 

```txt
config firewall policy  
edit 6  
set srcintf "vpn-07e988ccc1d46f749-1"  
set dstintf internal  
set srcaddr all  
set dstaddr all  
set action accept  
set schedule always  
set service ANY  
next  
end  
config firewall policy  
edit 6  
set srcintf internal  
set dstintf "vpn-07e988ccc1d46f749-1"  
set srcaddr all  
set dstaddr all  
set action accept  
set schedule always  
set service ANY  
next  
end 
```

# IPsec VPN to Azure with virtual network gateway

This example shows how to configure a site-to-site IPsec VPN tunnel to Microsoft Azure. It shows how to configure a tunnel between each site, avoiding overlapping subnets, so that a secure tunnel can be established. 

# Prerequisites

l A FortiGate with an Internet-facing IP address 

l A valid Microsoft Azure account 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/240a9a7ff4d49fba3e57d17a3b13d94781eebca9b561c739510a4eb368a56125.jpg)


# Sample configuration

This sample configuration shows how to: 

1. Configure an Azure virtual network 

2. Specify the Azure DNS server 

3. Configure the Azure virtual network gateway 

4. Configure the Azure local network gateway 

5. Configure the FortiGate tunnel 

6. Create the Azure firewall object 

7. Create the FortiGate firewall policies 

8. Create the FortiGate static route 

9. Create the Azure site-to-site VPN connection 

10. Check the results 

# To configure an Azure virtual network:

1. Log in to Azure and click New. 

2. In Search the Marketplace, type Virtual network. 

3. Click Virtual network to open the Virtual network pane. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c6b6b91241c4f34a0e397ff5477be1168f5105c6c3e6c3b9fa3fdeb014560584.jpg)


4. At the bottom of the Virtual network pane, click the Select a deployment model dropdown list and select Resource Manager. 

# 5. Click Create.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4866bd45c99c91a0a896c51a66c4ca594dc6bc01dc60c1fae9a09d7a70d73739.jpg)


# Virtual network

Microsoft 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5c1dd1b4f80e2ae4e0defb013a0a69f5ca28ce4b0f778bc83889c2fadceb22ce.jpg)


Create a logicall isolated section in Microsoft Azure with this networking service. You can securely connect it to your on-premises datacenter or a single client machine using an IPsec connection. on Windows Server, mainframes, and UNIX. 

Use Virtual Network to: 

· Build distributed applications 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ed46e64b92864da01e2336df630d30d6d2c0667873bb064022398c68f9bb7332.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e74888fee3ff2833a7a0af8687c3d8a404d6927d50630ffeb7495bb2b5e78792.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/04e81cd564927dcdaff8ba327c0b0aeb0740fe0188e4fc978bb2858cc5b8f800.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/1a475e0ac5889cc81055a390c089e12e3867e9ef9c62275f9898880a70209e5d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4925ad331cbf9c9ac11ff5de4fa1efc821cfa8a696db5046e08dfa94de9bbc60.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e73c11268f9d3892f7880944f8b7062eb83a54ccd176033ad125810179cdd448.jpg)


PUBLISHER 

Microsoft 

USEFUL LINKS 

Documentation 

Select a deployment model 0 

Resource Manager 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/de82593f2edcae52510d9948b201f41ce59e1600e100290590ce75dbae36368e.jpg)


Create 

6. On the Create virtual network pane, enter you virtual network settings, and click Create. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8bc041dcaf55f80daf17cf19e438024c01935673ae70d37b6146562e8817bf68.jpg)


# To specify the Azure DNS server:

1. Open the virtual network you just created. 

2. Click DNS servers to open the DNS servers pane. 

3. Enter the IP address of the DNS server and click Save. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ebf8deaa579dd33a49be3d56e7b0db99e42dffea63ba5041c12918d9ed0184da.jpg)


# To configure the Azure virtual network gateway:

1. In the portal dashboard, go to New. 

2. Search for Virtual Network Gateway and click it to open the Virtual network gateway pane. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/6580c97a5cf042e8fb3fc7eb9fc08c114e899e9668a0e1905de9e63b03cb8d7d.jpg)


3. Click Create Virtual network gateways and enter the settings for your virtual network gateway. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/2443d7926728f786b4c789762a5ae631fc6527c9efa25bbb50fe40c8e5135b5d.jpg)


# 4. If needed, create a Public IP address.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ba30cd88537b9a24c182952c865aba8edb62d3172d1898597ccc4275ddd78017.jpg)


# 5. Click Create.

Creating the virtual network gateway might take some time. When the provisioning is done, you'll receive a notification. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5c1c72e8490f82fc83ca24472b814f723ea57404be4c0f1bfd43edd0672d8931.jpg)


# To configure the Azure local network gateway:

1. In the portal dashboard, click All resources. 

2. Click Add and then click See all. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/dc5a133b85ff86d305347db317cdf6addc6c3853fc5233a7705ae9920d0c94bf.jpg)


3. In the Everything pane, search for Local network gateway and then click Create local network gateway. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/080116b8fe8ceac23ce7be2fc10edca9b7b71a43aa0fe2f11017bbac2e53b27d.jpg)


4. For the IP address, enter the local network gateway IP address, that is, the FortiGate's external IP address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/21a0b0bff22131ea70f8ad6a858bec58cf553ba56c6483d4369ff02cab76f324.jpg)


5. Set the remaining values for your local network gateway and click Create. 

# To configure the FortiGate tunnel:

1. In the FortiGate, go to $V P N > I P$ Wizard. 

2. Enter a Name for the tunnel, click Custom, and then click Next. 

3. Configure the Network settings. 

a. For Remote Gateway, select Static IP Address and enter the IP address provided by Azure. 

b. For Interface, select wan1. 

c. For NAT Traversal, select Disable, 

d. For Dead Peer Detection, select On Idle. 

e. In the Authentication section, select 

4. Configure the Authentication settings. 

a. For Method, select Pre-shared Key and enter the Pre-shared Key. 

b. For IKE, select 2. 

5. Configure the Phase 1 Proposal settings. 

a. Set the Encryption and Authentication combination to the three supported encryption algorithm combinations accepted by Azure. 

l AES256 and SHA1 

l 3DES and SHA1 

l AES256 and SHA256 

b. For Diffie-Hellman Groups, select 2. 

c. Set Key Lifetime (seconds) to 28800. 

6. In Phase 2 Selectors, expand the Advanced section to configure the Phase 2 Proposal settings. 

a. Set the Encryption and Authentication combinations: 

l AES256 and SHA1 

l 3DES and SHA1 

l AES256 and SHA256 

b. Uncheck Enable Perfect Forward Secrecy (PFS). 

c. Set Key Lifetime (seconds) to 27000. 

7. Click OK. 

# To create the Azure firewall object:

1. In the FortiGate, go to Policy & Objects $>$ Addresses. 

2. Create a firewall object for the Azure VPN tunnel. 

# To create the FortiGate firewall policies:

1. In the FortiGate, go to Policy & Objects $>$ Firewall Policy. 

2. Create a policy for the site-to-site connection that allows outgoing traffic. 

a. Set the Source address and Destination address using the firewall objects you just created. 

b. Disable NAT. 

3. Create another policy that allows incoming traffic. 

a. For this policy, reverse the Source address and Destination address. 

4. We recommend limiting the TCP maximum segment size (MSS) being sent and received so as to avoid packet drops and fragmentation. 

To do this, use the following CLI commands on both policies. 

```txt
config firewall policy edit <policy-id> set tcp-mss-sender 1350 set tcp-mss-receiver 1350 next end 
```

# To create the FortiGate static route:

1. In the FortiGate, go to Network $>$ Static Routes. 

2. Create an IPv4 Static Route that forces outgoing traffic going to Azure to go through the route-based tunnel. 

3. Set the Administrative Distance to a value lower than the existing default route value. 

# To create the Azure site-to-site VPN connection:

1. In the Azure portal, locate and select your virtual network gateway. 

2. In the Settings pane, click Connections and then click Add. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/30e24e59879c016e04e29da51e342ea2bdc8e75cf538ca5a6dac51903c5b18bc.jpg)


3. Enter the settings for your connection. Ensure the Shared Key (PSK) matches the Pre-shared Key for the FortiGate tunnel. 

# To check the results:

1. In the FortiGate, go to Monitor $>$ IPsec Monitor and check that the tunnel is up. If the tunnel is down, right-click the tunnel and select Bring Up. 

2. In the FortiGate, go to Log & Report $>$ System Events. 

a. Select an event card to view more information and verify the connection. 

3. In the Azure portal dashboard, click All resources and locate your virtual network gateway. 

a. In your virtual network gateway pane, click Connections to see the status of each connection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/1d2568b3477e6fd3f0c946262d05dded2f9bb26e1abfb64fae496029be24ae3d.jpg)


b. Click a connection to open the Essentials pane to view more information about that connection. 

l If the connection is successful, the Status shows Connected. 

l See the ingress and egress bytes to confirm traffic flowing through the tunnel. 

# IPsec VPN to an Azure with virtual WAN

This is a sample configuration of an IPsec site-to-site VPN connection between an on-premise FortiGate and an Azure virtual network (VNet). This example uses Azure virtual WAN (vWAN) to establish the VPN connection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/521925e93c49ab654afc6bda5769e49a0511988940e3b30b801d48a33e221f77.jpg)


l Azure must use IPsec v2 for this configuration. 

l Azure uses overlapped subnet IP addresses for the IPsec interfaces. 

# To configure IKEv2 IPsec site-to-site VPN to an Azure VPN gateway:

1. In the Azure management portal, configure vWAN-related settings as described in Tutorial: Create a Site-to-Site connection using Azure Virtual WAN. 

If a custom BGP IP address is configured on Azure's vWAN, such as 169.254.21.6 and 169.254.21.7, you must configure the FortiGate remote-IP to the corresponding Custom BGP IP Address value. If a custom BGP IP address is not configured, FortiGate remote-IPs should point to the Default BGP IP Address value. 

2. Download the VPN configuration. The following shows an example VPN configuration: 

```json
{{"configurationVersion":{"LastUpdatedTime":"2019-07-16T22:16:28.0409002Z","Version":"be5c5787-b903-43b1-a237-49eae1b373e4"},
"vpnSiteConfiguration":{
  "Name":"toaws","IPAddress":"3.220.252.93","BgpSetting":{
    "Asn":"BgpPeeringAddress":"169.254.24.25","PeerWeight":"32768","LinkName":"toaws"},
"vpnSiteConnections":[{ "hubConfiguration": {"AddressSpace":"10.1.0.0/16", "Region":"WestUS", "ConnectedSubnets": ["10.2.0.0/16"], "gatewayConfiguration": {"IPvAddresses": {"Instance0":"52.180.90.47", "Instance1":"52.180.89.94"], "BgpSetting": {"Asn":"65515,"BgPpeeringAddresses": {"Instance0":"10.1.0.7", "Instance1":"10.1.0.6"], "PeerWeight":"0}], "connectionConfiguration": {"IsBgpEnabled": true, "PSK":"Fortinet123#","IPsecParameters": {"SDataSizeInKilobytes":"102400000", "SALifeTimeInSeconds":"3600"}}]]} 
```

3. Configure the following on the FortiGate. Note for set proposal, you can select from several proposals. 

```batch
config vpn ipsec phase1-interface edit "toazure1" set interface "port1" set IKE-version 2 set keylife 28800 set peertype any set proposal aes256-sha1 set dhgrp 2 set remote-gw 52.180.90.47 set psksecret \*\*\*\*\*\*\*\* next edit "toazure2" set interface "port1" set IKE-version 2 set keylife 28800 set peertype any set proposal aes256-sha1 set dhgrp 2 set remote-gw 52.180.89.94 set psksecret \*\*\*\*\*\*\*\* next end config vpn ipsec phase2-interface edit "toazure1" set phase1name "toazure1" set proposal aes256-sha1 set dhgrp 2 set keylifecseconds 3600 next edit "toazure2" set phase1name "toazure2" set proposal aes256-sha1 set dhgrp 2 set keylifecseconds 3600 next end config system settings set allow-subnet-overlap enable end config system interface edit "toazure1" 
```

```tcl
set vdom "root" set ip 169.254.24.25 255.255.255.255 set type tunnel set remote-ip 10.1.0.7 255.255.255.255 set snmp-index 4 set interface "port1"   
next edit "toazure2" set vdom "root" set ip 169.254.24.25 255.255.255.255 set type tunnel set remote-ip 10.1.0.6 255.255.255.255 set snmp-index 5 set interface "port1"   
next   
end   
config router bgp set as 7225 set router-id 169.254.24.25 config neighbor edit "10.1.0.7" set remote-as 65515 next edit "10.1.0.6" set remote-as 65515 next end   
config network edit 1 set prefix 172.30.101.0 255.255.255.0 next   
end   
config redistribute "connected" set status enable   
end   
config redistribute "rip"   
end   
config redistribute "ospf"   
end   
config redistribute "static"   
end   
config redistribute "isis"   
end   
config redistribute6 "connected"   
end   
config redistribute6 "rip"   
end   
config redistribute6 "ospf"   
end   
config redistribute6 "static" 
```

```lua
config redistribute6 "isis"
end
end 
```

4. Run diagnose vpn tunnel list. If the configuration was successful, the output should resemble the following: 

```txt
name=toazure1 ver=2 serial=3 172.30.1.83:4500->52.180.90.47:4500 tun_id=52.180.90.47  
bound_if=3 lgwy=static/1 tun=intf/0 mode=auto/1 encaps=none/0  
proxyid_num=1 child_num=0 refcnt=15 ilast=16 olast=36 ad=/0  
stat: rxp=41 txp=41 rxb=5104 txb=2209  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=1  
natt: mode=keepalive draft=0 interval=10 remote_port=4500  
proxyid=toazure1 proto=0 sa=1 ref=2 serial=4  
src: 0:0.0.0.0/0.0.0.0:0  
dst: 0:0.0.0.0/0.0.0.0:0  
SA: ref=3 options=10226 type=00 soft=0 mtu=8926 expire=2463/0B replaywin=2048  
seqno=2a esn=0 replaywin_lastseq=00000029 itn=0  
life: type=01 bytes=0/0 timeout=3300/3600  
dec: spi=c13f7928 esp=aes key=32  
009a86bb0d6f5fee66af7b8232c8c0f22e6ec5c61ba19c93569bd0cd115910a9  
ah=sha1 key=20 f05bfeb0060afa89d4afdfac35960a8a7a4d4856  
enc: spi=b40a6c70 esp=aes key=32  
a1e361075267ba72b39924c5e6c766fd0b08e0548476de2792ee72057fe60d1d  
ah=sha1 key=20 b1d24beb0eb8fdb26de3e7c0b0a3a799548f52f  
dec: pkts/bytes=41/2186, enc: pkts/bytes=41/5120 
```

name=toazure2 ver=2 serial=4 172.30.1.83:4500->52.180.89.94:4500 tun_id=52.180.89.94   
bound_if=3 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/0   
proxyid_num=1 child_num $\equiv$ 0 refcnt $=$ 16 ilast $=$ 16 elast $=$ 16 ad $=$ /0   
stat: rxp=40 txp=40 rxb=4928 txb=2135   
dpd:mode $\equiv$ on-demand on $\equiv$ 1 idle $=$ 20000ms retry $=$ 3 count $\equiv$ 0 seqno $\equiv$ 1   
natt: mode $\equiv$ keepalive draft $\equiv$ 0 interval $=$ 10 remote_port $=$ 4500   
proxyid $\equiv$ toazure2 proto $\equiv$ 0 sa=1 ref $=$ 2 serial=4 src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref=3 options $\equiv$ 10626 type $\equiv$ 00 soft $\equiv$ 0 mtu $\equiv$ 8926 expire $\equiv$ 2427/OB replaywin $\equiv$ 2048 seqno $=$ 29 esn $\equiv$ 0 replaywin_lastseq $\equiv$ 00000028 itn=0 life: type $\equiv$ 01 bytes $\equiv$ 0/0 timeout $=$ 3299/3600 dec: spi=c13f791d esp=aes key $=$ 32   
759898cbbb7fafe448116b1fb0fb6d2f0eb99621ea6ed8dd4417ffdb901eb82be ah $\equiv$ sha1 key $=$ 20 533ec5dc8a1910221e7742b12f9de1b41205622c enc: spi $=$ 67934bfe esp=aes key $=$ 32   
9b5710bfb4ba784722241ec371ba8066629fea bcd75da6f8471915bdeb874ca80 ah $\equiv$ sha1 key $=$ 20 5099fed7edac2b960294094f1a8188ab42f34d7b dec: pkts/bytes $=$ 40/2087,enc: pkts/bytes $=$ 40/4976 

```txt
Routing table for VRF=0  
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP  
O - OSPF, IA - OSPF inter area 
```

```csv
N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2  
E1 - OSPF external type 1, E2 - OSPF external type 2  
i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area  
* - candidate default  
S* 0.0.0.0/0 [5/0] via 172.30.1.1, port1  
B 10.1.0.0/16 [20/0] via 10.1.0.6, toazure2, 00:15:01  
C 10.1.0.6/32 is directly connected, toazure2  
C 10.1.0.7/32 is directly connected, toazure1  
B 10.2.0.0/16 [20/0] via 10.1.0.6, toazure2, 00:15:01  
C 169.254.24.25/32 is directly connected, toazure1  
is directly connected, toazure2  
C 172.30.1.0/24 is directly connected, port1  
C 172.30.101.0/24 is directly connected, port2 
```

# IPSec VPN between a FortiGate and a Cisco ASA with multiple subnets

When a Cisco ASA unit has multiple subnets configured, multiple phase 2 tunnels must be created on the FortiGate to allocate to each subnet (rather than having multiple subnets on one phase 2 tunnel). 

The FortiGate uses the same SPI value to bring up the phase 2 negotiation for all of the subnets, while the Cisco ASA expects different SPI values for each of its configured subnets. Using multiple phase 2 tunnels on the FortiGate creates different SPI values for each subnet. 


To configure multiple phase 2 interfaces in route-based mode:


```txt
config vpn ipsec phase2-interface edit "First subnet" set phase1name "VPN to Cisco" set src-subnet 192.168.227.253 255.255.255.255 set dst-subnet 10.142.0.0 255.255.254.0 next edit "Second subnet" set phase1name "VPN to Cisco" set src-subnet 192.168.227.253 255.255.255.255 set dst-subnet 10.143.0.0 255.255.254.0 next end 
```


To configure multiple phase 2 interfaces in policy-based mode:


```tcl
config vpn ipsec phase2  
edit "First subnet"  
set phase1name "VPN to Cisco"  
set src-subnet 192.168.227.253 255.255.255.255  
set dst-subnet 10.142.0.0 255.255.254.0  
next  
edit "Second subnet" 
```

```txt
set phase1name "VPN to Cisco"  
set src-subnet 192.168.227.253 255.255.255.255  
set dst-subnet 10.143.0.0 255.255.254.0  
next  
end 
```

# Cisco GRE-over-IPsec VPN

This is a sample configuration of a FortiGate VPN that is compatible with Cisco-style VPNs that use GRE in an IPsec tunnel. Cisco products with VPN support often use the GRE protocol tunnel over IPsec encryption. Cisco VPNs can use either transport mode or tunnel mode IPsec. 

# Topology

In this example, LAN1 users are provided with access to LAN2. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/7948f5b188a9ac06bfe90d9df68f5503370b1fe94df422346eb4f6aa2bb742af.jpg)


# Configuring the FortiGate

There are five steps to configure GRE-over-IPsec with a FortiGate and Cisco router: 

1. Enable overlapping subnets. 

2. Configure a route-based IPsec VPN on the external interface. 

3. Configure a GRE tunnel on the virtual IPsec interface. 

4. Configure security policies. 

5. Configure the static route. 

# Enabling overlapping subnets

Overlapping subnets are required because the IPsec and GRE tunnels will use the same addresses. By default, each FortiGate network interface must be on a separate network. This configuration assigns an IPsec tunnel endpoint and the external interface to the same network. 

# To enable overlapping subnets:

```txt
config system settings set allow-subnet-overlap enable end 
```

# Configuring a route-based IPsec VPN

A route-based VPN that use encryption and authentication algorithms compatible with the Cisco router is required. Pre-shared key authentication is used in this configuration. 

# To configure route-based IPsec in the GUI:

1. Go to VPN > IPsec Wizard and select the Custom template. 

2. Enter the tunnel name (tocisco) and click Next. 

3. Enter the following: 

<table><tr><td>Remote Gateway</td><td>Static IP Address</td></tr><tr><td>IP Address</td><td>Cisco router public interface (192.168.5.113)</td></tr><tr><td>Interface</td><td>FortiGate public interface (172.20.120.141)</td></tr><tr><td>Authentication Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared Key</td><td>Entry must match the pre-shared key on the Cisco router</td></tr><tr><td>Mode</td><td>Main (ID Protection)</td></tr><tr><td>Phase 1 Proposal</td><td>3DES-SHA1, AES128-SHA1 (at least one proposal must match the settings on the Cisco router)</td></tr><tr><td>Local Address</td><td>GRE local tunnel endpoint IP address (172.20.120.141)</td></tr><tr><td>Remote Address</td><td>GRE remote tunnel endpoint IP address (192.168.5.113)</td></tr><tr><td>Phase 2 Proposal</td><td>3DES-MD5 (at least one proposal must match the settings on the Cisco router)</td></tr><tr><td>Local Port</td><td>0</td></tr><tr><td>Remote Port</td><td>0</td></tr><tr><td>Protocol</td><td>47</td></tr></table>

4. Click OK. 

5. If the Cisco router is configured to use transport mode IPsec, configure transport mode on the FortiGate: 

```ruby
config vpn phase2-interface edit tocisco_p2 set encapsulation transport-mode next   
end 
```

# To configure route-based IPsec in the CLI:

```txt
config vpn ipsec phase1-interface edit tocisco set interface port1 set proposal 3des-sha1 aes128-sha1 
```

```txt
set remote-gw 192.168.5.113  
set psksecret xxxx xxxx xxxx xxxx  
next  
end 
```

```txt
config vpn ipsec phase2-interface edit tocisco_p2 set phase1name tocisco set proposal 3des-md5 set encapsulation [tunnel-mode | transport-mode] set protocol 47 set src-addr-type ip set dst-start-ip 192.168.5.113 set src-start-ip 172.20.120.141 next end 
```


To add the IPsec tunnel end addresses:


```txt
config system interface edit tocisco set ip 172.20.120.141 255.255.255.255 set remote-ip 192.168.5.113 next   
end 
```

# Configuring the GRE tunnel

The local gateway and remote gateway addresses must match the local and remote gateways of the IPsec tunnel. The GRE tunnel runs between the virtual IPsec public interface on the FortiGate unit and the Cisco router. 


To configure the GRE tunnel:


```txt
config system gre-tunnel  
edit gre1  
set interface tocisco  
set local-gw 172.20.120.141  
set remote-gw 192.168.5.113  
set keepalive-interval <integer>  
set keepalive-failtimes <integer>  
next  
end 
```

The Cisco router configuration requires an address for its end of the GRE tunnel, so you need to add the tunnel end addresses. 

# To add the tunnel end addresses:

```txt
config system interface  
edit gre1  
set ip 10.0.1.1 255.255.255.255  
set remote-ip 10.0.1.2  
next  
end 
```

# Configuring the security policies

Two sets of security policies are required: 

l Policies to allow traffic to pass in both directions between the GRE virtual interface and the IPsec virtual interface. 

l Policies to allow traffic to pass in both directions between the protected network interface and the GRE virtual interface. 

# To configure security policies in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Enter the following to allow traffic between the protected network and the GRE tunnel: 

<table><tr><td>Name</td><td>LANtoGRE</td></tr><tr><td>Incoming Interface</td><td>Interface that connects to the private network behind the FortiGate (port2)</td></tr><tr><td>Outgoing Interface</td><td>GRE tunnel virtual interface (gre1)</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Disable</td></tr></table>

3. Click OK. 

4. Create a new policy and enter the following to allow traffic between the GRE tunnel and the protected network: 

<table><tr><td>Name</td><td>GREtoLAN</td></tr><tr><td>Incoming Interface</td><td>GRE tunnel virtual interface (gre1)</td></tr><tr><td>Outgoing Interface</td><td>Interface that connects to the private network behind the FortiGate (port2)</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Disable</td></tr></table>

# 5. Click OK.

6. Create a new policy and enter the following to allow traffic between the GRE virtual interface and the IPsec virtual interface: 

<table><tr><td>Name</td><td>GREtoIPsec</td></tr><tr><td>Incoming Interface</td><td>GRE tunnel virtual interface (gre1)</td></tr><tr><td>Outgoing Interface</td><td>Virtual IPsec interface (tocisco)</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Disable</td></tr></table>

# 7. Click OK.

8. Create a new policy and enter the following to allow traffic between the IPsec virtual interface and the GRE virtual interface: 

<table><tr><td>Name</td><td>IPsectoGRE</td></tr><tr><td>Incoming Interface</td><td>Virtual IPsec interface (tocisco)</td></tr><tr><td>Outgoing Interface</td><td>GRE tunnel virtual interface (gre1)</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>NAT</td><td>Disable</td></tr></table>

# 9. Click OK.

# To configure security policies in the CLI:

```tcl
config firewall policy  
edit 1  
set name LANtoGRE  
set srcintf port2  
set dstintf gre1  
set srcaddr all  
set dstaddr all  
set action accept  
set schedule always  
set service ALL  
next  
edit 2  
set name GREtoLAN  
set srcintf gre1  
set dstintf port2  
set srcaddr all 
```

```tcl
set dstaddr all   
set action accept   
set schedule always   
set service ALL   
next   
edit 3 set name GREtoIPsec   
set srcintf gre1   
set dstintf tocisco   
set srcaddr all   
set dstaddr all   
set action accept   
set schedule always   
set service ALL   
next   
edit 4 set name IPsectoGRE   
set srcintf tocisco   
set dstintf gre1   
set srcaddr all   
set dstaddr all   
set action accept   
set schedule always   
set service ALL   
next   
end 
```

# Configuring routing

to direct traffic destined for the network behind the Cisco router into the GRE-over-IPsec tunnelTraffic destined for the network behind the Cisco router must be routed to the GRE tunnel. To do this, create a static route 

# To create the static route in the GUI:

1. Go to Network $>$ Static Routes and click Create New. 

2. Enter the following: 

<table><tr><td>Destination</td><td>IP and netmask for the network behind the Cisco router (10.21.101.0 255.255.255.0)</td></tr><tr><td>Interface</td><td>GRE tunnel virtual interface (gre1)</td></tr><tr><td>Administrative Distance</td><td>Leave the default setting</td></tr></table>

3. Click OK. 

# To create the static route in the CLI:

```txt
config router static edit 0 
```

```batch
set device gre1 set dst 10.21.101.0 255.255.255.0 next end 
```

# Configuring the Cisco router

For more information, refer to Configuring and verifying a GRE over IPsec tunnel in the Fortinet Knowledge Base. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/7fc230c9e770c28f3be436adc036a28f8e76ff6bfd771563af45be81652a6379.jpg)


In this type of deployment where you configure GRE over IPsec VPN, NP7 offloading is not natively supported, even though it is supported individually for GRE and for IPsec. 

To workaround this, configure two separate VDOMs where one performs IPsec tunneling and the other performs GRE encapsulation. 

For more information, see the following KB: Technical Tip: GRE $^ +$ IPSec not supported for NP7 offloading. 

# Remote access

Remote access lets users connect to the Internet using a dialup connection over traditional POTS or ISDN telephone lines. Virtual private network (VPN) protocols are used to secure these private connections. 

The following topics provide instructions on configuring remote access: 

l FortiGate as dialup client on page 2727 

l FortiClient as dialup client on page 2736 

l Configure FortiClient SIA for IPsec VPN tunnels on page 2744 

l Add FortiToken multi-factor authentication on page 2753 

l Add LDAP user authentication on page 2754 

l iOS device as dialup client on page 2756 

l IKE Mode Config clients on page 2763 

l L2TP over IPsec on page 2769 

l Tunneled Internet browsing on page 2773 

l Dialup IPsec VPN with certificate authentication on page 2779 

l SAML-based authentication for FortiClient remote access VPNs on page 2789 

l Restricting VPN access to rogue/non-compliant devices with Security Fabric 

l Enhancing IPsec security using EMS SN verification on page 2811 

l IPsec split DNS on page 2811 

l Dialup IPsec VPN using custom TCP port on page 2812 

l IPsec DNS suffix on page 2823 

l SSL VPN to dial-up VPN migration on page 2825 

l SSL VPN tunnel mode to IPsec VPN migration on page 2825 

l LDAP authentication with IKEv2 using UDP or TCP as transport on page 2849 

l Using single or multiple user groups for user authentication on page 2862 

l Enforcing security posture tag match before dial-up IPsec VPN connection on page 2864 

l IPsec IKEv2 VPN 2FA with EAP and certificate authentication on page 2871 

# FortiGate as dialup client

A FortiGate configured as a dial-up client initiates an IPsec VPN connection to a remote IPsec VPN server or IPsec VPN hub (like another FortiGate or a third-party gateway) while using a dynamically assigned WAN IP address. Unlike traditional site-to-site VPNs that require static public IP addresses on both endpoints, the dial-up client relies on dynamic IP allocation, such as through DHCP, making it useful in networks with no static IP availability. It is also suitable for environments where the client FortiGate is located behind a NAT device. 

The dial-up VPN significantly reduces configuration complexity and overhead when deploying new branches. Because the IPsec VPN server or IPsec VPN hub is preconfigured to accept dynamic IPsec connections, there is no need to reconfigure it for each new branch FortiGate deployment. This makes scaling easier, allowing organizations to add new sites without delays. 

In this example, users in the Branch LAN subnet require connectivity with the HQ DMZ subnet to access servers with IPsec VPN. The IP address of the Branch's Internet (port1) interface is assigned dynamically using DHCP. 

The Branch FortiGate is configured as a dialup VPN client to authenticate and connect to the HQ FortiGate. For mutual authentication, a pre-shared key is used. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/54580c707d5b54da71f4b22b805fd02d57326f102eab0a818cdca171196ad33b.jpg)


After the IPsec VPN tunnel is successfully established, PC1 (192.168.111.101) can ping the Finance server (10.100.99.101). 

# To configure the HQ FortiGate as an IPsec VPN dialup server using the VPN Wizard:

1. Go to VPN > VPN Wizard. 

2. Enter a name for the VPN in the Tunnel name field. In this example, vpn-server 

3. Set Select a template to Site to Site. 

4. Click Begin. 

5. Configure the VPN tunnel settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Authentication method</td><td>Pre-shared key</td></tr><tr><td>Pre-shared key</td><td>Enter a suitable key.</td></tr><tr><td></td><td>The same pre-shared key must be configured on the Branch FortiGate.</td></tr><tr><td>IKE</td><td>Version 1</td></tr><tr><td>NAT traversal</td><td>Enable
Set Keepalive frequency to 10.</td></tr></table>

6. Click Next. 

7. Configure the Remote site settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Remote site device type</td><td>FortiGate</td></tr><tr><td>Remote site device</td><td>Behind NAT or dynamic</td></tr><tr><td>Remote site subnets that can access VPN</td><td>192.168.111.0/24 (The Branch’s LAN subnet)</td></tr></table>

8. Click Next. 

9. Configure the Local site settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Outgoing interface that binds to tunnel</td><td>WAN (port1)Disable Create and add interface to zone.</td></tr><tr><td>Local interface</td><td>DMZ (port2)</td></tr><tr><td>Local subnets that can access VPN</td><td>This field automatically uses the IP address related to the selected local interface. In this example, 10.100.99.0/24</td></tr><tr><td>Allow remote site&#x27;s internet traffic through this device</td><td>Disabled</td></tr></table>

10. Click Next. 

11. Review the configuration and, if everything is correct, click Submit. 

The vpn-server IPsec tunnel is configured by the wizard and is visible under VPN > VPN Tunnels. 

# To configure Branch FortiGate as IPsec VPN dialup client using the VPN Wizard:

1. Go to VPN > VPN Wizard. 

2. Enter a name for the VPN in the Tunnel name field. In this example, vpn-client 

3. Set Select a template to Site to Site. 

4. Click Begin. 

5. Configure the VPN tunnel settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Authentication method</td><td>Pre-shared key</td></tr><tr><td>Pre-shared key</td><td>Enter a suitable key. 
The same pre-shared key must be configured on the HQ FortiGate.</td></tr><tr><td>IKE</td><td>Version 1</td></tr><tr><td>NAT traversal</td><td>Enable 
Set Keepalive frequency to 10.</td></tr></table>

6. Click Next. 

7. Configure the Remote site settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Remote site device type</td><td>FortiGate</td></tr><tr><td>Remote site device</td><td>Accessible and static
Set IP/FQDN to 203.0.113.249. The WAN interface IP address of the HQ FortiGate, or its FQDN (the FQDN must resolve to the WAN IP address).</td></tr><tr><td>Route this device&#x27;s internet traffic through the remote site.</td><td>Disabled</td></tr><tr><td>Remote site subnets that can access VPN</td><td>10.100.99.0/24 (The HQ&#x27;s DMZ subnet).</td></tr></table>

8. Click Next. 

9. Configure the Local site settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Outgoing interface that binds to tunnel</td><td>WAN (port1)Disable Create and add interface to zone.</td></tr><tr><td>Local interface</td><td>LAN (port4)</td></tr><tr><td>Local subnets that can access VPN</td><td>This field automatically uses the IP address related to the selected local interface. In this example, 192.168.11.0/24</td></tr><tr><td>Allow remote site&#x27;s internet traffic through this device</td><td>Disabled</td></tr></table>

10. Click Next. 

11. Review the configuration and, if everything is correct, click Submit. The vpn-client IPsec tunnel is configured by the wizard and is visible under VPN > VPN Tunnels. 

# To configure the HQ FortiGate as an IPsec VPN dialup server in the CLI:

1. Configure the WAN interface and default route. The WAN interface is the interface connected to the ISP and it is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the Branch stays unchanged if the WAN 

IP changes on the HQ. The IPsec tunnel is established over the WAN interface. 

```tcl
config system interface  
edit "port1"  
set vdom "root"  
set ip 203.0.113.249 255.255.255.0  
set alias "WAN"  
next  
end  
config router static  
edit 1  
set gateway 203.0.113.250  
set device "port1"  
next  
end 
```

2. Configure address objects for the HQ server DMZ subnet (10.100.99.0/24) and Branch LAN subnet (192.168.111.0/24): 

```txt
config firewalladdress edit"HQServerDMZ" set subnet10.100.99.0255.255.255.0 next edit"BranchLAN" set subnet192.168.111.0255.255.255.0 next end 
```

3. Configure the DMZ interface. 

```txt
config system interface edit "port2" set vdom "root" set alias "DMZ" set ip 10.100.99.1 255.255.255.0 next end 
```

4. Configure the IPsec phase1-interface. 

```txt
config vpn ipsec phase1-interface edit "vpn-server" set type dynamic set interface "port1" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set psksecret \*\*\*\* next end 
```

5. Configure the IPsec phase2-interface. 

```txt
config vpn_ipsec phase2-interface edit "vpn-server" set phase1name "vpn-server" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set src-addr-type name set dst-addr-type name set src-name "HQ Server DMZ" set dst-name "Branch LAN" next end 
```

6. Configure two firewall policies to allow the Branch LAN users to access the HQ DMZ subnet over the IPsec tunnel and vice versa: 

```txt
config firewall policy  
edit1 set name"HQ DMZ to Branch LAN" set srcintf "port2" set dstintf"vpn-server" set action accept set srcaddr"HQ Server DMZ" set dstaddr"Branch LAN" set schedule"always" set service"ALL" next edit2 set name"Branch LAN to HQ DMZ" set srcintf"vpn-server" set dstintf"port2" set action accept set srcaddr"Branch LAN" set dstaddr"HQ Server DMZ" set schedule"always" set service"ALL" next end 
```

# To configure Branch FortiGate as IPsec VPN dialup client in the CLI:

1. Configure the WAN interface and default route. 

The WAN interface is the interface connected to the ISP. It can work in static mode, DHCP (as in this example), or PPPoE. The IPsec tunnel is established over the WAN interface. 

```txt
config system interface edit "port1" set vdom "root" set mode dhcp set alias "WAN" set defaultgw enable 
```

```txt
next end 
```

Setting defaultgw to enable automatically injects a default route with an administrative distance (AD) of five, using the gateway IP address provided in DHCP Option 3 by the DHCP server. If the DHCP server does not supply this information, administrators will need to manually configure a default route. 

2. Configure address objects for the HQ server DMZ subnet (10.100.99.0/24) and Branch LAN subnet (192.168.111.0/24): 

```txt
config firewalladdress edit"HQServerDMZ" setallow-routingenable set subnet10.100.99.0255.255.255.0 next edit"BranchLAN" set subnet192.168.111.0255.255.255.0 next end 
```

Setting allow-routing to enable is optional. It allows address objects to be directly referenced when defining static routes. When this setting is disabled, administrators must manually specify subnets instead of using address objects for static route configuration. Enabling this option streamlines route management and ensures consistency by leveraging predefined address objects. 

3. Configure the LAN interface. 

```txt
config system interface  
edit "port4"  
set vdom "root"  
set alias "LAN"  
set ip 192.168.111.0 255.255.255.0  
next  
end 
```

4. Configure the IPsec phase1-interface. 

```txt
config vpn_ipsec phase1-interface edit "vpn-client" set interface "port1" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 203.0.113.249 set psksecret \*\*\* next end 
```

5. Configure the IPsec phase2-interface. 

```txt
config vpn ipsec phase2-interface edit "vpn-client" set phase1name "vpn-client" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm 
```

```txt
chacha20poly1305 set src-addr-type name set dst-addr-type name set src-name "Branch LAN" set dst-name "HQ Server DMZ" next end 
```

6. Configure the static routes on the Branch to route traffic from the LAN subnet to the DMZ subnet. The blackhole route is important to ensure that IPsec traffic does not match the default route when the IPsec tunnel is down. 

```txt
config router static  
edit 1  
set device "vpn-client"  
set dstaddr "HQ Server DMZ"  
next  
edit 2  
set distance 254  
set blackhole enable  
set dstaddr "HQ Server DMZ"  
next  
end 
```

7. Configure two firewall policies to allow the Branch LAN users to access the HQ DMZ subnet over the IPsec tunnel and vice versa: 

```txt
config firewall policy  
edit1 set name"BranchLANtoHQDMZ" set srcintf"port4" set dstintf"vpn-client" set action accept set srcaddr"BranchLAN" set dstaddr"HQServerDMZ" set schedule"always" set service"ALL" next edit2 set name"HQDMZto BranchLAN" set srcintf"vpn-client" set dstintf"port4" set action accept set srcaddr"HQServerDMZ" set dstaddr"BranchLAN" set schedule"always" set service"ALL" next end 
```

# To verify the tunnel status in the GUI:

1. On the Branch FortiGate, go to Dashboard $>$ Network and expand the IPsec widget. 

2. Find the new tunnel and check the statuses of the Phase 1 and Phase 2 selectors. 

3. If the Phase 2 selector is not up, click on the tunnel, and select Bring Up > All Phase 2 Selectors. 

# To verify the tunnel status in the CLI:

1. Verify the IPsec Phase 1 tunnel status on either the Branch or HQ: 

```txt
Branch # diagnose vpn ike gateway list name vpn-client  
vd: root/0  
name: vpn-client  
version: 1  
interface: port1 3  
addr: 198.51.100.41:4500 -> 203.0.113.249:4500  
tun_id: 203.0.113.249/::203.0.113.249  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 84005s ago  
peer-id: 198.51.100.41  
peer-id-auth: no  
nat: peer  
pending-queue: 0  
IKE SA: created 1/1 established 1/1 time 10/10/10 ms  
IPsec SA: created 1/3 established 1/3 time 10/13/20 ms  
id/spi: 0 1b29fe469e07695f/bb46729f1ce4b621  
direction: initiator  
status: established 84005-84005s ago = 10ms  
proposal: aes128-sha256  
key: 03b3a13938d3691d-b0b74a7a6e480f74  
QKD: no  
PQC-KEM (IKE): no  
PQC-KEM (all IPsec): no  
lifetime/rekey: 86400/2094  
DPD sent/recv: 0000000/00000000  
peer-id: 10.100.66.99 
```

Note that the IPsec tunnel is established using port 4500 due to NAT Traversal (NAT-T) detection, and the Branch FortiGate acts as the initiator, thus functioning as IPsec VPN dialup client. 

2. Verify the IPsec Phase 2 tunnel status on either the Branch or HQ: 

Branch # diagnose vpn tunnel list name vpn-cli list all ipsec tunnel in vd 0 

name $=$ vpn-client ver $^ { = 1 }$ serial $^ { = 1 }$ 198.51.100.41:4500->203.0.113.249:4500 nexthop=203.0.113.1 tun_ id=203.0.113.249 tun_id6=::203.0.113.249 status=up dst_mtu=1200 weight $^ { = 1 }$ bound_if $^ { = 3 }$ real_if $^ { = 3 }$ lgwy $^ { \prime } =$ static/1 tun $\mid =$ intf mode $^ { \ast = }$ auto/1 encap $=$ none/552 options[0228] $=$ npu fragrfc run_state ${ } = 0$ role $=$ primary accept_traffic $^ { = 1 }$ overlay_id=0 

```txt
proxyid_num=1 child_num=0 refcnt=5 ilast=43039795 olast=43039795 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0  
natt: mode=keepalive draft=32 interval=10 remote_port=4500  
fec: egress=0 ingress=0  
proxyid=vpn-client proto=0 sa=1 ref=2 serial=1  
src: 0:192.168.111.0-192.168.111.255:0  
dst: 0:10.100.99.0-10.100.99.255:0  
SA: ref=3 options=30202 type=00 soft=0 mtu=1134 expire=42272/0B replaywin=2048  
seqno=1 esn=0 replaywin_lastseq=0000000 qat=0 rekey=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=42903/43200  
dec: spi=91413880 esp=aes key=16 b8e635145e5ce33fa595c4eba51cabec  
ah=sha1 key=20 148ff3db0deeeb9458fabc072d1ba7ea60500af2  
enc: spi=ae79c01d esp=aes key=16 c95b50e5a29e404813ccd947400c89a6  
ah=sha1 key=20 91e76f45e7c1970c9476c886a9d394b4cffdd863  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgwy=203.0.113.249 npu_lgwy=198.51.100.41 npu_solid=0 dec_npuid=0 enc_npuid=0 
```

Note the decryption, encryption, and authentication keys negotiated in Phase 2 to protect subnets under the src and dst fields. 

# To verify the traffic flow from PC1 to the Finance server:

1. From a PC1 (192.168.111.101), ping the Finance server (10.100.99.101). 

The ping should be successful. 

C:\>ping 10.100.99.101   
Pinging 10.100.99.101 with 32 bytes of data: Reply from 10.100.99.101: bytes $= 32$ time $= 5\mathrm{ms}$ TTL $= 62$ Reply from 10.100.99.101: bytes $= 32$ time $= 2\mathrm{ms}$ TTL $= 62$ Reply from 10.100.99.101: bytes $= 32$ time $= 9\mathrm{ms}$ TTL $= 62$ Reply from 10.100.99.101: bytes $= 32$ time $= 2\mathrm{ms}$ TTL $= 62$ Ping statistics for 10.100.99.101: Packets: Sent $= 4,$ Received $= 4,$ Lost $= 0$ (0% loss), Approximate round trip times in milli-seconds: Minimum $= 2\mathrm{ms},$ Maximum $= 9\mathrm{ms},$ Average $= 4\mathrm{ms}$ 

# To verify the traffic flow on the Branch and HQ FortiGate in the GUI:

1. On either FortiGate, go to Log & Report $>$ Forward Traffic. 

2. Filter the content using the search bar based on the respective Policy ID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/9b1977c7048452e867f75046b87aacd3ed5f2b9c815be438b01c202e41c33ee5.jpg)


To make sure that the logs are collected and shown under Forward Traffic, set Log Allowed Traffic to All Sessions in the corresponding firewall policy configured under Policy & Objects $>$ Firewall Policy. 

# To verify the traffic flow on the Branch and HQ FortiGate in the CLI:

# 1. Verify traffic on the Branch:

```txt
Branch # diagnose sniffer packet any 'host 10.100.99.101 and icmp' 4 0 1  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[host 10.100.99.101 and icmp]  
2025-01-16 08:37:22.515436 port4 in 192.168.111.101 -> 10.100.99.101: icmp: echo request  
2025-01-16 08:37:22.515478 vpn-client out 192.168.111.101 -> 10.100.99.101: icmp: echo request  
2025-01-16 08:37:22.520118 vpn-client in 10.100.99.101 -> 192.168.111.101: icmp: echo reply  
2025-01-16 08:37:22.520141 port4 out 10.100.99.101 -> 192.168.111.101: icmp: echo reply 
```

# 2. Verify traffic on the HQ:

```txt
HQ # diagnose sniffer packet any 'host 10.100.99.101 and icmp' 4 0 1  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[host 10.100.99.101 and icmp]  
2025-01-16 08:37:22.518421 vpn-server in 192.168.111.101 -> 10.100.99.101: icmp: echo request  
2025-01-16 08:37:22.518459 port2 out 192.168.111.101 -> 10.100.99.101: icmp: echo request  
2025-01-16 08:37:22.518900 port2 in 10.100.99.101 -> 192.168.111.101: icmp: echo reply  
2025-01-16 08:37:22.518914 vpn-server out 10.100.99.101 -> 192.168.111.101: icmp: echo reply 
```

For more information, see Performing a sniffer trace or packet capture on page 4627. 

3. Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up: 

```txt
Branch # diagnose vpn ike log filter rem-addr4 203.0.113.249  
Branch # diagnose debug application ike -1  
Branch # diagnose debug enable 
```

For more information, see VPN IPsec troubleshooting on page 3051. 

# FortiClient as dialup client

When FortiGate is configured as a dial-up VPN server, remote FortiClient users with dynamic or unknown IP addresses can establish secure connections over the Internet to access private resources protected by FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d9f52771f74c91a395d7a5313ef698563b501a9406944abc8dcc607f0d1579c0.jpg)


This topic demonstrates using the Remote Access template to configure FortiClient as a dialup client. 

The FortiClient Secure Internet Access (SIA) template for the VPN Wizard also enables the GUI configuration of a remote access IPsec VPN to ensure all FortiClient traffic is routed through the FortiGate IPsec VPN tunnel for security inspection. For more information, see Configure FortiClient SIA for IPsec VPN tunnels on page 2744. 

# Example

In this example, the FortiGate protects a local network (10.10.111.0/24) that a remote FortiClient user needs to securely access over the Internet using a VPN connection. The FortiGate is configured as a dialup VPN server on wan1, and the FortiClient is the dialup IPsec VPN client. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/56f33b14cefba088ed470e31127ba2fad7800073e39ea1a04ec82c6d6cdc12be.jpg)


This example uses IKE version 1. For remote user authentication, a local user is configured to be a part of a local user group on the FortiGate. After completing the initial tunnel configuration using VPN Wizard, the VPN mode is switched to use Aggressive mode so that the FortiGate can utilize Peer IDs for selecting a specific IPsec tunnel when multiple dial-up IPsec tunnels are configured on the same WAN interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e600a725ecee148ce4e504994c57751cc86d1238f6ca9c92aa6f573e42b3b70b.jpg)


In IKE version 1 Aggressive mode, FortiGate utilizes peer IDs as unique identifiers to distinguish and manage multiple dialup tunnels configured on the same WAN interface. During the IPsec negotiation process, FortiClient transmits its configured Local ID, which FortiGate matches against the defined peer IDs to identify the appropriate tunnel. The local ID configured on FortiClient must align with the corresponding peer ID set on FortiGate to successfully establish an IPsec tunnel. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/a83dc2ae87afcf7d91e5e1847301751e9b6672a8f79abeb2f2058eb6f1bbc26c.jpg)


Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later. Also, FortiClient 7.4.4 does not support IPv6. 

# To configure IPsec VPN with FortiClient as the dialup client in the GUI:

1. Configure a local user: 

a. Go to User & Authentication $>$ User Definition and click Create New. 

b. Set the User Type to Local User, then click Next. 

c. Set the Login Credentials, then click Next: 

l Username: vpnuser1 

l Password: Enter a suitable password 

d. Disable Two-factor Authentication, then click Next. 

e. Set User Account Status to Enabled and disable User Group, then click Submit. 

2. Configure a local user group: 

a. Go to User & Authentication $>$ User Groups and click Create New. 

b. Configure the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>vpngroup</td></tr><tr><td>Type</td><td>Firewall</td></tr><tr><td>Members</td><td>vpnuser1</td></tr></table>

# c. Click OK.

For other types of authentication, such as LDAP, PKI, or SAML, see User & Authentication on page 3200. 

3. Go to VPN > VPN Wizard. 

4. Enter a name for the VPN in the Tunnel name field. In this example, for_client 

5. Set Select a template to Remote Access. 

6. Click Begin. 

7. Configure the VPN tunnel settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>VPN client type</td><td>FortiClient</td></tr><tr><td>Authentication method</td><td>Pre-shared key</td></tr><tr><td>Pre-shared key</td><td>Enter a suitable key.
The same pre-shared key is used by the remote user on the FortiClient to connect to the dialup VPN.</td></tr><tr><td>IKE</td><td>Version 1</td></tr><tr><td>NAT traversal</td><td>Enable
Set Keepalive frequency to 10.</td></tr><tr><td>User authentication method</td><td>Phase 1 interface
Select vpgroup from the drop-down list.
Optionally, if you have multiple user groups configured, select Inherit from policy and then specify the groups. See Using single or multiple user groups for user authentication on page 2862 for details.</td></tr><tr><td>DNS Server</td><td>Use System DNS</td></tr><tr><td>Enable IPv4 Split Tunnel</td><td>Enable</td></tr></table>

# 8. Click Next.

9. Configure the Remote Endpoint settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Addresses to assign to connected endpoints</td><td>10.10.2.1-10.10.2.200</td></tr><tr><td>Subnet for connected endpoints</td><td>255.255.255.255</td></tr><tr><td>Security posture gateway matching</td><td>Disable</td></tr><tr><td>EMS SN verification</td><td>Disable</td></tr><tr><td>Save password</td><td>Enable</td></tr><tr><td>Auto Connect</td><td>Disable</td></tr><tr><td>Always up (keep alive)</td><td>Disable</td></tr></table>

10. Click Next. 

11. Configure the Local FortiGate settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Incoming interface that binds to tunnel</td><td>wan1
Disable Create and add interface to zone.</td></tr><tr><td>Local interface</td><td>lan</td></tr><tr><td>Local address</td><td>local_network
Click + to create a new address object with Type set to Subnet and IP/Netmask set to 10.10.111.0/24, if not already configured.</td></tr></table>

12. Click Next. 

13. Review the configuration and, if everything is correct, click Submit. 

14. Go to $V P N > V P N$ Tunnels and edit the for_client VPN. 

15. On the Tunnel Settings tab, under Authentication, set Accepted peer ID to Specific peer ID. 

16. Set Peer ID to dialup1. 

17. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5719c6d21ad1d3b556afd6ac0d33e77fa6fdcfd54c8f8931664abe0627ce3e88.jpg)


The DNS suffix can be configured in the phase 1 configuration using the command set domain <string> .This feature is available only in IKE version 1 and requires enabling unity-support using in the Phase 1 configuration. See IPsec DNS suffix on page 2823 for more information. 

# To configure IPsec VPN with FortiClient as the dialup client in the CLI:

1. Configure a local user: 

```txt
config user local edit "vpnuser1" set type password setpasswd \*\*\*\*\* next end 
```

2. Configure a local user group: 

```txt
config user group edit "vpngroup" set member "vpnuser1" 
```

```txt
next end 
```

3. Configure the internal interface. 

The LAN interface connects to the corporate internal network. Traffic from this interface routes out the IPsec VPN tunnel. Creating an address group for the protected network behind this FortiGate causes traffic to this network group to go through the IPsec tunnel. 

```txt
config system interface edit "lan" set vdom "root" set ip 10.10.111.1 255.255.255.0 next end 
```

```txt
config firewall address edit"local subnet_1" set subnet 10.10.111.0255.255.255.0 next   
end 
```

```ruby
config firewall addrgrp edit"local_network" set member "local_subnet_1" next   
end 
```

4. Configure the WAN interface. 

The WAN interface is the interface connected to the ISP. It can be configured in static mode (as shown here), DHCP, or PPPoE mode. It is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the on the FortiClient stays unchanged if the WAN IP changes on the FortiGate. The IPsec tunnel is established over the WAN interface. 

```txt
config system interface edit "wan1" set vdom "root" set ip 203.0.113.123 255.255.255.0 next end 
```

5. Configure the client address pool. 

You must create a firewall address to assign an IP address to a client from the address pool. 

```txt
config firewalladdress edit"client_range" set type iprange setcomment"VPN client range" set start-ip10.10.2.1 set end-ip 10.10.2.200 next   
end 
```

6. Configure the IPsec phase1-interface. 

PSK is used as the authentication method in this example. Signature authentication is also an option. 

```txt
config vpn ipsec phase1-interface edit "for_client" set type dynamic set interface "wan1" set mode aggressive set peertype one set peerid "dialup1" set net-device enable set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set dpd on-demand set dpd-retryinterval 20 set xauthtype auto set authusrgrp "vpngroup" set assign-ip-from name set ipv4-name "client_range" set dns-mode auto set ipv4-split-include "local_network" set save-password enable set psksecret \*\*\*\* next end 
```

7. Configure the IPsec phase2-interface: 

```txt
config vpn ipsec phase2-interface edit "for_client" set phase1name "for_client" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

8. Configure a firewall policy to allow client traffic flow over the IPsec VPN tunnel to the FortiGate’s lan interface: 

```tcl
config firewall policy  
edit 1  
set name "inbound"  
set srcintf "for_client"  
set dstintf "lan"  
set srcaddr "client_range"  
set dstaddr "local_network"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f0dfb398f4cab473b524221ca47a420ccf14fdea578e362be877ef3e42a9ecf6.jpg)


One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 2862 for details. 

# To configure FortiClient:

1. In FortiClient, go to Remote Access and click Add a new connection. 

2. Set VPN to IPsec VPN and specify a Connection Name. 

3. Set Remote Gateway to the FortiGate wan1 IP address. 

4. Set Authentication Method to Pre-Shared Key and enter the key. 

5. Expand Advanced Settings $>$ Phase 1 and set Local ID to dialup1. 

6. Configure the remaining settings as needed, then click Save. 

7. Go to the Remote Access tab, select the VPN, enter the username and password, then clickConnect. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d774012aa94b550e3a2bc72a92941d60bde0c34acf4d08075ac4ff1d6fde8f62.jpg)


To establish an IPsec tunnel, the Phase 1 and Phase 2 configurations of the dial-up IPsec VPN on FortiGate must precisely match the corresponding settings on FortiClient. 

# To verify the tunnel status in the GUI:

1. On the FortiGate, go to Dashboard $>$ Network and expand the IPsec widget. 

2. Find the new tunnel, for_client_0 in this example, and check the statuses of the Phase 1 and Phase 2 selectors. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f98b3a7d7c390c57a08ce4bcd6176d15c954e289fe80c4b79bddb1faffb2f7e6.jpg)


Successfully established dialup IPsec VPN tunnels are displayed using a parent name followed by an index, creating a structured and organized association with the parent tunnel. For example, the parent name for_client results in tunnel names such as for_client_0, for_client_1, and so on. 

3. Hover the cursor over the tunnel name to see additional details. 

# To verify the tunnel status in the CLI:

1. Verify the IPsec Phase 1 tunnel status on the FortiGate: 

FortiGate# diagnose vpn ike gateway list name for_client_0 

```txt
vd: root/0  
name: for_client_0  
version: 1  
interface: wan1 15  
addr: 203.0.113.123:4500 ->198.51.100.254:64916  
created: 37s ago  
xauth-user: vpnuser1  
assigned IPv4 address: 10.10.2.1/255.255.255.255  
nat: me peer  
IKE SA: created 1/1 established 1/1 time 10/10/10 ms 
```

```txt
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
id/spi: 1 b40a32d878d5e262/8bba553563a498f4  
direction: responder  
status: established 37-37s ago = 10ms  
proposal: aes256-sha256  
key: f4ad7ec3a4fcfd09-787e2e9b7bceb9a7-0dfa183240d838ba-41539863e5378381  
lifetime/rekey: 86400/86092  
DPD sent/recv: 00000000/00000a0e 
```

Note that FortiGate acts as the responder, establishes the IPsec tunnel with remote FortiClient user with IP 198.51.100.254 over UDP NAT-T port 4500 on its wan1 interface, and dynamically assigns a VPN IP of 10.10.2.1 to FortiClient endpoint. The authenticated username is also displayed in xauth-user field. 

2. Verify the IPsec Phase 2 tunnel status on the FortiGate: 

FortiGate # diagnose vpn tunnel list name for_client_0   
list all ipsec tunnel in vd 0   
name=for_client_0 ver=1 serial=3 203.0.113.123:4500->198.51.100.254:64916 tun_ id=198.51.100.254   
bound_if=15 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/984 options[03d8]=npucreate_ dev no-sysctlrgwy-chgrport-chg frag-rfcacceptTraffic=1   
parent=for_client index=0   
proxyid_num=1 child_num=0 refcnt=12 ilast=3 olast=3 ad=/0   
stat: rxp=1 txp=0 rxb=16402 txb=0   
dpd:mode=on-idle on=1 idle=20000ms retry=3 count=0 seqno=0   
natt:mode=keepalive draft=32 interval=10 remote_port=64916   
proxyid=for_client proto=0 sa=1 ref=2 serial=1 add-route src: 0:0.0.0.0-255.255.255.255:0 dst: 0:10.10.2.1-10.10.2.1:0 SA:ref=4 options=2a6 type=00 soft $=$ 0 mtu $=$ 1422 expire $=$ 42867/0B replaywin=2048 seqno $=$ 1 esn $=$ 0 replaywin_lastseq $\coloneqq$ 0000001 itn $=$ 0 life: type $=$ 01 bytes $=$ 0/0 timeout $=$ 43189/43200 dec: spi $=$ 36274d14 esp=aes key $=$ 16 e518b84b3c3b667b79f2e61c64a225a6 ah $\coloneqq$ sha1 key $=$ 20 9ccea544ed042fda800c4fe5d3fd9d8b811984a enc: spi $=$ 8b154deb esp=aes key $=$ 16 9d50f004b45c122e4e9fb7af085c457c ah $\coloneqq$ sha1 key $=$ 20 f1d90b2a311049e23be34967008239637b50a328 dec:pkts/bytes $=$ 1/16330,enc:pkts/bytes $=$ 0/0 npu_flag $\coloneqq$ 02 npu_rgwy $=$ 198.51.100.254 npu_lgwy $=$ 203.0.113.123 npu_solid $=$ 0 dec_npuid $=$ 2 enc_ npuid $=$ 0   
name=for_clientver=1 serial $=$ 2 203.0.113.123:0->0.0.0:0   
bound_if=15 lgwy-static/1 tun=intf/0 mode=dialup/2 encaps $\coloneqq$ none/536 options[0218]=npucreate_dev frag-rfcacceptTraffic=1   
proxyid_num $\coloneqq$ 0 child_num $\coloneqq$ 1 refcnt $\coloneqq$ 11 ilast $\coloneqq$ 350 olast $\coloneqq$ 350 ad=/o stat: rxp $\coloneqq$ 0 tsp $\coloneqq$ 0 rxb $\coloneqq$ 0 txb $\coloneqq$ 0 dpd:mode $\coloneqq$ on-idle on $\coloneqq$ 0 idle $=$ 20000ms retry $\coloneqq$ 3 count $\coloneqq$ 0 seqno $\coloneqq$ 0 natt:mode $\coloneqq$ none draft $\coloneqq$ 0 interval $\coloneqq$ 0 remote_port $\coloneqq$ 0 

Note the decryption, encryption, and authentication keys negotiated in Phase 2 to protect subnets under the src and dst fields. FortiOS also automatically adds the dynamically assigned VPN IP of 10.10.2.1 to its traffic selectors for dialup tunnel for_client_0. 

# To verify traffic through the IPsec tunnel:

1. On the remote FortiClient user with IP 198.51.100.254, initiate ICMP traffic to a machine in the 10.10.111.0/24 network and verify that traffic goes through: 

```txt
ping 10.10.111.3  
PING 10.10.111.3 (10.10.111.3) 56(84) bytes of data.  
64 bytes from 10.10.111.3: icmp_seq=1 ttl=62 time=9.84 ms  
64 bytes from 10.10.111.3: icmp_seq=2 ttl=62 time=0.808 ms 
```

2. On FortiGate, run a sniffer trace for ICMP packets destined to 10.10.111.3: 

```markdown
# diagnose sniffer packet any 'host 10.10.111.3' 4 0 1
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.10.111.3]
2024-11-05 12:06:05.509711 for_client_0 in 10.10.2.1 -> 10.10.111.3: icmp: echo request
2024-11-05 12:06:05.509791 lan out 10.10.2.1 -> 10.10.111.3: icmp: echo request
2024-11-05 12:06:05.518809 lan in 10.10.111.3 -> 10.10.2.1: icmp: echo reply
2024-11-05 12:06:05.518899 for_client_0 out 10.10.111.3 -> 10.10.2.1: icmp: echo reply 
```

The ICMP request packets are received on for_client_0 tunnel interface and routed to the lan interface. ICMP reply packets are received on the lan interface and routed back out on for_client_0 tunnel interface. 

For more information, see Performing a sniffer trace or packet capture on page 4627. 

3. Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up: 

```txt
FortiGate # diagnose vpn ike log filter rem-addr4 198.51.100.254  
FortiGate # diagnose debug application ike -1  
FortiGate # diagnose debug enable 
```

For more information, see VPN IPsec troubleshooting on page 3051. 

# Configure FortiClient SIA for IPsec VPN tunnels

The FortiClient Secure Internet Access (SIA) template for the VPN Wizard enables the configuration of a remote access IPsec VPN to ensure all FortiClient traffic is routed through the FortiGate IPsec VPN tunnel for security inspection. The template allows administrators to select the desired security profile, including certificate or deep inspection, and configure policies to block access to botnet and C&C servers. Additionally, it provides an option to allow remote VPN users access to specified local subnets and local interfaces. 

# To configure IPsec VPN with FortiClient as the dialup client in the GUI:

1. Configure a user and user group: 

a. Go to User & Authentication $>$ User Definition and create a local user. See Users on page 3201. 

b. Go to User & Authentication $>$ User Groups and create a user group with the local user added as a member. See User groups on page 3203. 

2. Go to VPN > VPN Wizard and configure the tunnel settings: 

a. Enter a VPN Tunnel name. 

b. For Select a template, select FortiClient Secure Internet Access (SIA). 

c. Click Begin. 

VPN Wizard 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/584d1359d43ed46d016de2b9704c2fc33c95670312a223ded9320899d2c0c529.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/72fc92a61740d94171d611eb505f2aefea187852284027a370e35a836443a7a7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/0356df41e51761d1212fbb71ff72b09d9cc1f116e9365f97aeabe7bb67e56f57.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c1f82fccb7ba03133d79497d6ae10425339b6266a4273ece31d4c13ad0202a06.jpg)


# FortiClient Secure Internet Access (SIA)

Begin 

3. Configure the following VPN tunnel settings: 

a. Set Authentication method to Pre-shared key. 

b. Enter the Pre-shared key. 

c. Set IKE to Version 2. 

d. For User authentication method, select Phase 1 interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ef6ea4c80215a16e0997a15a018e28ee5a99f3dd06b4826c874ccf567f5754dd.jpg)


One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 2862 for details. 

e. Click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/720a36bd5f66c8fd2c93ae58d5b136356ec35bcc48ad4f3106ea0b1bb736e727.jpg)


4. Configure the following Remote endpoint settings: 

a. In Addresses to assign to connected endpoints, enter the client address range. 

b. Enter the Subnet for connected endpoints. 

c. Enable the FortiClient settings, as needed. 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>Security posture gateway matching</td><td>A tunnel connection will only be established when the endpoint is matched by a security posture tag. See Enforcing security posture tag match before dial-up IPsec VPN connection on page 2864.</td></tr><tr><td>EMS SN verification</td><td>Enable/disable verification of EMS serial number. Requires both the FortiGate and FortiClient endpoints must be connected to the same FortiClient EMS. See Enhancing IPsec security using EMS SN verification on page 2811.</td></tr><tr><td>Save password</td><td>Enable/disable saving username and password on VPN clients.</td></tr><tr><td>Auto Connect</td><td>Enable/disable allowing the VPN client to bring up the tunnel when there is no traffic.</td></tr><tr><td>Always up (keep alive)</td><td>Enable/disable allowing the VPN client to keep the tunnel up when there is no traffic.</td></tr></table>

d. Click Next. 

VPN Wizard - SIA 

Info 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b1f519f094ee5003703719244184f7a7ee6eaa1c61e00375878dba8b0db4a11b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d2feda6893ffb79a13378a25b5212e84c0024cb5117a6cf355c34d0f90b1655a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/6202c803a03fdfe0a252c2ee43e0c9b0ffab203227dda5410ffc0e981523302b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/66873e9b6247161cfd944894848add6a30667ef273152ce5833d3a8b78c469d6.jpg)



Local FortiGate


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/9bfdad9982bf9e0949d373bb4593d2d9190a1544795ce6326d74202825591c1d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ba98e217027b1bd215b04be3ac79e7a30e89a3351b120052f80db3df7cc81b10.jpg)


VPN tunnel 

Remote endpoint 

Addresses to assign to connected endpoints 

10.10.2.1-10.10.2.200 

Subnet for connected endpoints 

255.255.255.255 

FortiClient settings 

Security posture gateway matching ③ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/88aa85b81d4a1cb365031a907c4ec1d3624a25e2b1f923601dba727a7dc8353a.jpg)


EMS SN verification 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b133b5d98217eb89b2a25eaf436535cecb463c425b5c45903a441f6d79a80dc8.jpg)


Save password 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/afab7bf67380414bcc2823438c3806df21a78ce62642e86acc5e4f5d71fea562.jpg)


Auto Connect 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b5397d844da0d10c5d3316225737be9be8539869d19bb4e7a44330663db81f8d.jpg)


Always up (keep alive) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f042842cf1c2e4642672c37623ef36cbf675d7412d81aa7a67ba08f5a180e0a4.jpg)


Next 

Cancel 

5. Configure the following Local FortiGate and Secure Internet Access (SIA) settings: 

a. From the Incoming interface that binds to tunnel dropdown list, select the port. This port may be your WAN interface, or any other interface designated for establishing the IPsec tunnel on. 

b. Enable Local subnets that remote endpoints can access. 

c. Set the Local interface and Local Address. 

d. From the Shared WAN dropdown list, select WAN interface. This interface can also be the same interface used for establishing the IPsec tunnel if your internet access is through it. 

e. Enable the other Secure Internet Access (SIA) fields, as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d9ef5438a4ccd4c325b44df53e50f116f6d3f13d4ad517123c0c8ccf4df76bca.jpg)


The Block external feeds field is an optional feature that allows you to block specific external feeds. After enabling the field, select an Address External Feed or Dynamic Address option to proceed. 

f. Enable the required Security Profiles. 

g. Click Next. 

VPN Wizard - SIA 

Info 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/9d203c1389069c6e9c4a35016c1f4c719ec99cf868e2603efb883024e26646fc.jpg)



FortiClient


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ea9aff938f4378d03f35d2e3d5d050dbcf6ea4f0759e2077214604fb84f464dc.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/acff8f3e8294a235556a5d8fcecaae04d44f10fe4069105ce2be53111d46dd93.jpg)


VPN tunnel 

Remote endpoint 

Local FortiGate 

Incoming interface that binds to tunnel 

Create and add interface to zone 

Local subnets that remote endpoints can access ③ 

Local interface 

Local Address 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/66b0a77e2e6b5e888fc9edf1311d27ba2ab43d2d6cc3b5d955e70b34c48661e1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f6fa88cc463014868c6951df935b876e87aeb1cc862992e447d69963d85c218b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/a2f62c7f9a0063097240b6ddc6335a36a4c72ea9a3688addeac78ff46fbf5880.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ee98d73df58ef3bc64b83cd8d2ea7f467fca3cc4b4868f5cca2c5359ca4fabc7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/66841ef45608b55a6f090d161d00974bf9d0bb7e00682465488838231e932901.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d4bf396e3d0e4fb783544a4aa04c75be34789b8e3ef64b9101b4a90f7ae2b413.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/7568feaf74f8e3af5a6951b2bb474dbe32ca465f8e3376f1c0fe617cd0fefd07.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e7c27cbd2bcf3241e4929057e8d93a8b59646f72b8a41d81f36d88a23b6bf5ea.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/1e97b0f5044cfaa79251ca1eeb65f40b69b49dbe7e0b9ee66bde1d6b511efd17.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/fa418df6ea017c64f8cc7cb514c998d15e5beb54c8f01955658f2ba24712a876.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4f501ad5686ac4112bdd543003f2645f27f323d76fae56b167170954177fcf3f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/a33129a034d44dbaf91394c60dc6a5f051e715a83a1f6311a8f1c13c7f16f626.jpg)


Secure Internet Acces (SIA) 

Shared WAN 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c6b834cda75cc9066b16a4845e08f2537b227bae514a2c5f18a043b8af803fc6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/86e6af652215ea84540d0189d5944ecaded786b3ae64727744543114ddc8a82d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ea1ccb8b1bdb9bb2114c596e0f0c6f4165d8b6743ad8e53e0e90ab58012b825d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f28bbb97e69c7f648233f9e010437d07ac185ee925981138e6bf9e5adb7b9292.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/aecf46188898a1a2afdce0fe1e48135f236c9556387143ddf0c461db35637254.jpg)


Block botnet and C&C servers 

Security Profiles 

Next 

Cancel 

# 6. Click Submit.

VPN Wizard - SIA 

Info 

Review 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f75ac12ae266c2afe827fd2c00262fcbd74f061d33f149f56141d87d4e50d1e4.jpg)


The following entries willbe created as part of the VPN tunnel. 

Addresses 

Address 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5c559c407ccae9be634b944fa41c162b5340816b58904d4c58a6847a709981f8.jpg)


SIA_range 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b9d6dc3dd386e399f361edd8128994b2460e6d79b7b696e3887e381a45a96d7b.jpg)


Interfaces 

VPN IPsec phase1 interface 

SIA 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/228e84ea9fc4a056a3cb5ff2254dc64e5344eb366ace021cc12ca3f390fd2120.jpg)


Zone 

VPN IPsec Phase2 Interface 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/664ee4018f9bf3794a65630502493bf403b0675f777cb61d39f4cfbfbbe1feed.jpg)


Policies 

Botnet deny policy 

vpn_SIA_botnet_deny 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/2913199bf9aaa0c1d8e9ecb75741da135d02f4005933d1237870db810b3eca0f.jpg)


Internet Access Policy 

vpn SIA_utm_allow 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/2a1f90482e2fe0e9f12e356462002d77bcda738b7b0f66929829d6f96e6ab475.jpg)


Back 

Submit 

Cancel 

# To configure IPsec tunnels for FortiClient Secure Internet Access (SIA) in the CLI:

1. Configure the user and user group: 

```lua
config user local  
edit "vpnuser1"  
set type password  
setpasswd******************  
next  
end  
config user group  
edit "vpngroup"  
set member "vpnuser1"  
next  
end 
```

2. Configure the LAN interface, such as port1: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ecdf19c15cc4e1e64f8976bbcfa0aafaa2b0d2505a3c0835abf69232f8036cae.jpg)


Traffic from this interface routes out the IPsec VPN tunnel. Creating an address group for the protected network behind this FortiGate causes traffic to this network group to go through the IPsec tunnel. 

```tcl
config system interface  
edit "port1"  
set vdom "root"  
set ip 192.168.5.4 255.255.255.0  
next  
end  
config firewall address  
edit "local_subnet_1"  
set subnet 192.168.5.0 255.255.255.0  
next  
end  
config firewall addrgrp  
edit "local_network"  
set member "local_subnet_1"  
next  
end 
```

3. Configure the WAN interface for establishing the IPsec tunnel. Additionally, configure a separate WAN interface for internet access if applicable. If both functions use the same interface, configure only that single interface. 

a. Configure the interface on which the IPsec tunnel is established: 

```txt
config system interface edit "port3" set vdom "root" set ip 172.16.200.4 255.255.255.0 next end 
```

b. Configure the interface on which Internet access is enabled: 

```txt
config system interface edit "port2" set vdom "root" set ip 172.17.200.4 255.255.255.0 next end 
```

4. Configure the client address pool: 

```txt
config firewalladdress edit"client_range" set type iprange setcomment"VPN client range" set start-ip10.10.2.1 set end-ip 10.10.2.200 next   
end 
```

5. Configure the IPsec Phase 1 interface: 

```txt
config vpn ipsec phase1-interface edit "SIA" set type dynamic set interface "port3" set Ike-version 2 set peertype any set net-device enable set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set dhgroup 20 21 set eap enable set authusrgrp "vpngroup" set assign-ip-from name set ipv4-start-ip 10.10.2.1 set ipv4-end-ip 10.10.2.200 set dns-mode auto set eap-identity send-request set save-password enable set psksecret \*\*\*\*\*\* set transport auto next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5e78622a238499a149d27d4c5412c55051c7f4e86fcd25a731a41c6222d08572.jpg)


One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 2862 for details. 

6. Configure the IPsec Phase 2 interface: 

```txt
config vpn ipsec phase2-interface edit "SIA" set phase1name "SIA" set dhgroup 20 21 set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

7. Configure the firewall policy to allow client traffic to flow over the IPsec VPN tunnel: 

```batch
config firewall policy   
edit1 set name"vpn_SIA_localisable" set srcintf "SIA" set dstintf "port1" set action accept set srcaddr "SIA_range" set dstaddr "local_network" set schedule "always" set service "ALL" set nat enable   
next   
edit2 set name"vpn_SIA.Botnet_deny" set srcintf "SIA" set dstintf "port2" set srcaddr "all" set internet-service enable set internet-service-name "Botnet-C&C.Server" set schedule "always" set logtraffic all   
next   
edit3 set name"vpn_SIAutomisable" set srcintf "SIA" set dstintf "port2" set action accept set srcaddr "SIA_range" set dstaddr "all" set schedule "always" set service "ALL" set utm-status enable set av-profile "default" set webfilter-profile "default" set dnsfilter-profile "default" set file-filter-profile "default" set ip-sensor "default" set application-list "default" set logtraffic all   
set nat enable 
```

```txt
next end 
```

8. Configure the FortiClient to connect to IPsec tunnel using the IP address configured on port 3. Review the IPsec tunnel details using CLI once it establishes: 

```txt
# diagnose vpn Ike gateway list  
vd: root/0  
name: SIA_0  
version: 2  
interface: port3 7  
addr: 172.16.200.4:500 -> 172.16.200.242:500  
tun_id: 10.10.2.1/::10.0.0.3  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 119s ago  
eap-user: userc  
2FA: no  
peer-id: 172.16.200.242  
peer-id-auth: no  
FortiClient UID: 6108A9179A5C40D7BD57504E15114C1F  
assigned IPv4 address: 10.10.2.1/255.255.255.255  
pending-queue: 0  
PPK: no  
IKE SA: created 1/1 established 1/1 time 20/20/20 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
id/spi: 1 f5244df351756ec7/8183f1f8f03b9f05  
direction: responder  
status: established 119-119s ago = 20ms  
proposal: aes256-sha256  
child: no  
SK_ei: 1d527193fb58b2dd-7019c0a5270cd57c-37e49e110ca64975-072b54563e4c1556  
SK_er: 4b393c9433147a16-eb5f2232fc46af80-bdfa28048275f780-7e7f0bf6da06db2c  
SK_ai: 98ed685e72fdf297-a049598cde672f86-e1e65682148cbe5b-ad6ceca024fcced4  
SK_ar: 655ee500ab17ed12-6fdb69e82ac827ee-21943cd3f206b69a-9e81df2b21ee0aab  
PPK: no  
message-id sent/recv: 0/29  
QKD: no  
PQC-KEM (IKE): no  
PQC-KEM (all IPsec): no  
lifetime/rekey: 86400/86010  
DPD sent/recv: 0000000/00000000  
peer-id: 172.16.200.242 
```

9. Review the tunnel information: 

```txt
diagnose vpn tunnel listlist all ipsec tunnel in vd 0 
```

```txt
name=SIA ver=2 serial=3 172.16.200.4:0->0.0.0.0:0 nexthop= tun_id=10.0.0.2 tun_id6=:10.0.0.2  
status=up dst_mtu=0 weight=1  
bound_if=7 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none/552 options[0228]=npu  
frag-rfc role=primary acceptTraffic=1 overlay_id=0 
```

```txt
proxyid_num=0 child_num=1 refcnt=3 ilast=42968340 olast=42968340 ad=/0 
```

stat: $\text{rxp} = 681$ $\text{txp} = 0$ $\text{rxb} = 92088$ $\text{txb} = 0$ 

```txt
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0 
```

natt:mode=none draft $= 0$ interval $\coloneqq 0$ remote_port $= 0$ 

```txt
fec: egress=0 ingress=0 
```

```txt
name=SIA_0 ver=2 serial=4 172.16.200.4:0->172.16.200.242:0 nexthop= tun_id=10.10.2.1 tun_id6=:10.0.0.3 status=up dst_mtu=0 weight=1 bound_if=7 real_if=0 lgwy-static/1 tun=intf mode=dial_inst/3 encaps=none/74408 options [122a8]=npu rgwy-chg frag-rfc run_state=0 role=primary acceptTraffic=1 overlay_id=0 
```

```txt
parent=SIA index=0 
```

```txt
proxyid_num=1 child_num=0 refcnt=5 ilast=0 olast=42968340 ad=/0 
```

stat: $\text{rxp} = 681$ $\text{txp} = 0$ $\text{rxb} = 92088$ $\text{txb} = 0$ 

```txt
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0 
```

natt:mode=none draft $\coloneqq$ 0 interval $=$ 0 remote_port $=$ 0 

```txt
fec: egress=0 ingress=0 
```

```txt
proxyid=SIA proto=0 sa=1 ref=2 serial=1 add-route 
```

```yaml
src: 0:0.0.0.0-255.255.255.255:0 
```

```yaml
dst: 0:10.10.2.1-10.10.2.1:0 
```

```txt
SA: ref=4 options=6a6 type=00 soft=0 mtu=1280 expire=43058/0B replaywin=2048 
```

```hcl
seqno=1 esn=0 replaywin_lastseq=00000003 qat=0 rekey=0 hash_search_len=1 
```

```txt
life: type=01 bytes=0/0 timeout=43186/43200 
```

```txt
dec: spi=731984eb esp=aes key=16 cff89f9d407cb6e89f385a3cc92d1d2f 
```

```txt
ah=sha1 key=20 aaa09fadca2939fab551eaf1a7c79889ec6f1fb5 
```

```txt
enc: spi=15ee0fee esp=aes key=16 73f1af3beb239e395aa42fe7e6a9687 
```

```txt
ah=sha1 key=20 814b04456e1f04eb8c6fadd057b54baa3dab47fa 
```

```txt
dec:pkts/bytes=3/120, enc:pkts/bytes=0/0 
```

```txt
npu_flag=02 npu_rgwy=172.16.200.242 npu_lgwy=172.16.200.4 npu_sclid=1 dec_npuid=1 enc_npuid=0 
```

# Add FortiToken multi-factor authentication

This configuration adds multi-factor authentication (MFA) to the FortiClient dialup VPN configuration (FortiClient as dialup client on page 2736). It uses one of the two free mobile FortiTokens that is already installed on the FortiGate. 

# To configure MFA using the GUI:

1. Edit the user: 

a. Go to User & Authentication $>$ User Definition and edit local user vpnuser1. 

b. Enable Two-factor Authentication. 

c. For Authentication Type, click FortiToken and select one mobile Token from the list. 

d. Enter the user's Email Address. 

e. Enable Send Activation Code and select Email. 

f. Click Next and click Submit. 

2. Activate the mobile token. 

a. When a FortiToken is added to user vpnuser1, an email is sent to the user's email address. Follow the instructions to install your FortiToken mobile application on your device and activate your token. 

# To configure MFA using the CLI:

1. Edit the user and user group: 

```ruby
config user local
edit "vpnuser1"
set type password
set two-factor fortitoken
set fortitoken <select mobile token for the option list>
set email-to <user's email address>
setpasswd <user's password>
next
end 
```

2. Activate the mobile token. 

a. When a FortiToken is added to user vpnuser1, an email is sent to the user's email address. Follow the instructions to install your FortiToken mobile application on your device and activate your token. 

# Add LDAP user authentication

This configuration adds LDAP user authentication to the FortiClient dialup VPN configuration (FortiClient as dialup client on page 2736). You must have already generated and exported a CA certificate from your AD server. 

# To configure LDAP user authentication using the GUI:

1. Import the CA certificate into FortiGate: 

a. Go to System $>$ Certificates. 

If the Certificates option is not visible, enable it in Feature Visibility. See Feature visibility on page 3855 for details. 

b. Click Import $>$ CA Certificate. 

c. Set Type to File. 

d. Click Upload then find and select the certificate file. 

e. Click OK. 

The CA certificate now appears in the list of External CA Certificates. In this example, it is called CA_ Cert_1. 

f. Optionally, rename the system generated CA_Cert_1 to something more descriptive: 

```ruby
config vpn certificate ca  
    rename CA_Cert_1 to LDAPS-CA  
end 
```

2. Configure the LDAP user: 

a. Go to User & Authentication $>$ LDAP Servers and click Create New. 

b. Set Name to ldaps-server and specify Server IP/Name. 

c. Specify Common Name Identifier and Distinguished Name. 

d. Set Bind Type to Regular. 

e. Specify Username and Password. 

f. Enable Secure Connection and set Protocol to LDAPS. 

g. For Certificate, select LDAP server CA LDAPS-CA from the list. 

h. Click OK. 

3. Add the LDAP user to the user group: 

a. Go to User & Authentication $>$ User Groups and edit the vpngroup group. 

b. In Remote Groups, click Add to add the ldaps-server remote server. 

c. Click OK. 

# To configure LDAP user authentication using the CLI:

1. Import the CA certificate using the GUI. 

2. Configure the LDAP user: 

```txt
config user ldap
edit "ldap-server"
set server "172.20.120.161"
set cnid "cn"
set dn "cn=Users,dc=qa,dc=fortinet,dc=com"
set type regular
set username "CN=Administrator,cn=users,DC=qa,DC=fortinet,DC=com"
set password*****
set group-member-check group-object
set securePEAR
set ca-cert "LDAPs-CA"
set port 636
next
end 
```

3. Add the LDAP user to the user group: 

```txt
config user group edit "vpngroup" append member "ldaps-server" next end 
```

# iOS device as dialup client

When FortiGate is configured as a dialup VPN server, Apple devices, such as iPhones or iPads, with dynamic or unknown IP addresses can establish secure connections over the Internet to access private resources protected by FortiGate. 

In this example, the FortiGate protects a local network (10.10.111.0/24) that a remote user on an iOS device needs to securely access over the Internet using a VPN connection. The FortiGate is configured as a dialup VPN server on wan1, and the iOS device is the dial-up IPsec VPN client. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/00e5b4084f0957681a2e9987bd8677c408759a5f65da9581b4a11ad94d6fcf16.jpg)


You can configure dialup IPsec VPN with an iOS device as the dialup client using the VPN Wizard in the GUI or the CLI. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/fa92bc1977da28a0aa5860928c3ab0486159bc398a4946d3f581efaf593cd333.jpg)


This example shows VPN configurations in IKEv1. Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later. 

# To configure IPsec VPN with an iOS device as the dialup client in the GUI:

1. Configure a local user: 

a. Go to User & Authentication $>$ User Definition and click Create New. 

b. Set the User Type to Local User, then click Next. 

c. Set the Login Credentials, then click Next: 

l Username: vpnuser1 

l Password: Enter a suitable password 

d. Disable Two-factor Authentication, then click Next. 

e. Set User Account Status to Enabled and disable User Group, then click Submit. 

2. Configure a local user group: 

a. Go to User & Authentication $>$ User Groups and click Create New. 

b. Configure the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>vpngroup</td></tr><tr><td>Type</td><td>Firewall</td></tr><tr><td>Members</td><td>vpnuser1</td></tr></table>

c. Click OK. 

For other types of authentication, such as LDAP, PKI, or SAML, see User & Authentication on page 3200. 

3. Go to VPN > VPN Wizard. 

4. Enter a name for the VPN in the Tunnel name field. In this example, ios_client 

5. Set Select a template to Remote Access. 

6. Click Begin. 

7. Configure the VPN tunnel settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>VPN client type</td><td>iOS</td></tr><tr><td>Authentication method</td><td>Pre-shared key</td></tr><tr><td>Pre-shared key</td><td>Enter a suitable key.
The same pre-shared key is used by the remote user on the iOS device to connect to the dialup VPN.</td></tr><tr><td>IKE</td><td>Version 1</td></tr><tr><td>NAT traversal</td><td>Enable
Set Keepalive frequency to 10.</td></tr><tr><td>User group</td><td>vpngroup</td></tr><tr><td>Require &#x27;Group Name&#x27; on VPN client</td><td>Disable</td></tr><tr><td>DNS Server</td><td>Use System DNS</td></tr><tr><td>Enable IPv4 Split Tunnel</td><td>Enable</td></tr></table>

8. Click Next. 

9. Configure the Remote Endpoint settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Addresses to assign to connected endpoints</td><td>10.10.2.1-10.10.2.200</td></tr><tr><td>Subnet for connected endpoints</td><td>255.255.255.255</td></tr></table>

10. Click Next. 

11. Configure the Local FortiGate settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Incoming interface that binds to tunnel</td><td>wan1
Disable Create and add interface to zone.</td></tr><tr><td>Local interface</td><td>lan</td></tr><tr><td>Local address</td><td>local_network
Click + to create a new address object with Type set to Subnet and IP/Netmask set to 10.10.111.0/24, if not already configured.</td></tr></table>

12. Click Next. 

13. Review the configuration and, if everything is correct, click Submit. 

The IPsec VPN is configured and is visible on the VPN > VPN Tunnels page. 

# To configure IPsec VPN with an iOS device as the dialup client in the CLI:

1. Configure a local user: 

```txt
config user local edit "vpnuser1" set type password setpasswd \*\*\*\*\* next end 
```

2. Configure a local user group: 

```txt
config user group edit "vpngroup" set member "vpnuser1" next end 
```

3. Configure the internal interface. 

The LAN interface connects to the corporate internal network. Traffic from this interface routes out the IPsec VPN tunnel. Creating an address group for the protected network behind this FortiGate causes traffic to this network group to go through the IPsec tunnel. 

```txt
config system interface edit "lan" set vdom "root" set ip 10.10.111.1 255.255.255.0 next end 
```

```txt
config firewalladdress edit"local_subnet_1" set subnet 10.10.111.0255.255.255.0 next   
end 
```

```ruby
config firewall addrgrp edit"local_network" set member "local_subnet_1" next   
end 
```

4. Configure the WAN interface. 

The WAN interface is the interface connected to the ISP. It can be configured in static mode (as shown here), DHCP, or PPPoE mode. It is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the on the iOS device stays unchanged if the WAN IP changes on the FortiGate. The IPsec tunnel is established over the WAN interface. 

```txt
config system interface edit "wan1" set vdom "root" set ip 203.0.113.249 255.255.255.0 next end 
```

5. Configure the client address pool. 

You must create a firewall address to assign an IP address to a client from the address pool. 

```ruby
config firewalladdress edit"client_range" set typeiprange setcomment"VPN client range" set start-ip10.10.2.1 set end-ip 10.10.2.200 next   
end 
```

6. Configure the IPsec phase1-interface. 

PSK is used as the authentication method in this example. Signature authentication is also an option. 

```txt
config vpn ipsec phase1-interface edit "ios_client" set type dynamic set interface "wan1" set mode main set peertype any set net-device disable set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set dpd on-demand set dpdRetryinterval 20 set xauthtype auto set authusrgrp "vpngroup" set assign-ip-from name set ipv4-name "client_range" set dns-mode auto set ipv4-split-include "local_network" set save-password enable set psksecret \*\*\*\* next end 
```

7. Configure the IPsec phase2-interface: 

```txt
config vpn_ipsec phase2-interface edit "ios_client" set phase1name "ios_client" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set pfs disable 
```

```txt
next end 
```

8. Configure a firewall policy to allow client traffic flow over the IPsec VPN tunnel to the FortiGate’s lan interface: 

```tcl
config firewall policy  
edit 1  
set name "inbound"  
set srcintf "ios_client"  
set dstintf "lan"  
set srcaddr "client_range"  
set dstaddr "local_network"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

# To configure the iOS device:

1. On the iOS device, go to Settings $>$ General > VPN & Device Management $>$ VPN and select Add VPN Configuration. 

2. Configure the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Type</td><td>IPsec</td></tr><tr><td>Description</td><td>Enter a suitable description.</td></tr><tr><td>Server</td><td>203.0.113.249 (the wan1 IP address of the FortiGate the is configured as the IPsec VPN dialup server)</td></tr><tr><td>Account</td><td>vpnuser1 (the local user configured on the FortiGate)</td></tr><tr><td>Password</td><td>Enter the password configured for the user.</td></tr><tr><td>Secret</td><td>Enter the pre-shared key that is configured on the FortiGate.</td></tr></table>

3. Leave the remaining settings as their default values and press Done. 

4. Go to Settings $>$ General $>$ VPN & Device Management $>$ VPN 

5. Highlight the IPsec VPN configuration (indicated by a checkmark) and press the Not Connected toggle to enable the VPN. 

6. If prompted, enter your user credentials. 

7. The VPN Status changes to Connected and a VPN icon appears at the top of the screen. 

# To verify the tunnel status in the GUI:

1. On the FortiGate, go to Dashboard $>$ Network and expand the IPsec widget. 

2. Find the new tunnel, ios_client_0 in this example, and check the statuses of the Phase 1 and Phase 2 selectors. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/543e67ce888df60f79a972b69c844250301e0ea0f3b9837e45f02c79063658ae.jpg)


Successfully established dialup IPsec VPN tunnels are displayed using a parent name followed by an index, creating a structured and organized association with the parent tunnel. For example, the parent name ios_client results in tunnel names such as ios_client_0, ios_client_1, and so on. 

3. Hover the cursor over the tunnel name to see additional details. 

# To verify the tunnel status in the CLI:

1. Verify the IPsec Phase 1 tunnel status on the FortiGate: 

```txt
FortiGate # diagnose vpn ike gateway list name ios_client_0  
vd: root/0  
name: ios_client_0  
version: 1  
interface: wan1 3  
addr: 203.0.113.249:4500 -> 198.51.100.171:40398  
tun_id: 198.51.100.171/:10.0.0.8  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 22s ago  
xauth-user: vpnuser1  
2FA: no  
peer-id: 0.0.0.0  
peer-id-auth: no  
assigned IPv4 address: 10.10.2.1/255.255.255.255  
nat: me peer  
pending-queue: 0  
IKE SA: created 1/1 established 1/1 time 330/330/330 ms  
IPsec SA: created 1/1 established 1/1 time 280/280/280 ms  
id/spi: 5 456ee87e1ccab0d5/a2d3d3f43d7c1147  
direction: responder  
status: established 22-22s ago = 330ms  
proposal: aes256-sha256  
key: c5b56bf00a715ad4-7332f707363766b5-9d7fc85b5003227c-18ab12ec2a8c4823  
QKD: no  
PQC-KEM (IKE): no  
PQC-KEM (all IPsec): no  
lifetime/rekey: 3600/3307  
DPD sent/recv: 00000000/00000000  
peer-id: 0.0.0.0 
```

Note that FortiGate acts as the responder, establishes the IPsec tunnel with remote iOS device with IP 198.51.100.171 over UDP NAT-T port 4500 on its wan1 interface, and dynamically assigns a VPN IP of 10.10.2.1 to the iOS device. The authenticated username is also displayed in xauth-user field. 

2. Verify the IPsec Phase 2 tunnel status on either the Branch or HQ: 

FortiGate # diagnose vpn tunnel list name ios_client_0   
list ipsec tunnel by names in vd 0   
name=ios_client_0 ver=1 serial=a 203.0.113.249:4500->198.51.100.171:40398   
nexthop=203.0.113.250 tun_id=198.51.100.171 tun_id6 $\coloneqq$ :10.0.0.8 status $\equiv$ up dst_mtu $= 1200$ weight $= 1$ bound_if $= 3$ real_if $= 3$ lgwy $\equiv$ static/1 tun=intf mode=dial_inst/3 encap $\equiv$ none/74664 options   
[123a8]=npu rgwy-chg rport-chg frag-rfc run_state $\equiv 0$ role $\equiv$ primary acceptTraffic $\equiv 1$ overlay_ id $\equiv 0$ parent=ios_client index $\equiv 0$ proxyid_num $\equiv 1$ child_num $\equiv 0$ refcnt $= 7$ ilast $= 42956699$ olast $= 42956699$ ad $= /0$ stat: $\mathrm{rxp} = 0$ txp $= 0$ rxb $= 0$ txb $= 0$ dpd:mode $\equiv$ on-demand on $\equiv 1$ status $\equiv$ ok idle $= 20000\mathrm{ms}$ retry $= 3$ count $= 0$ seqno $= 0$ natt:mode $\equiv$ keepalive draft $= 32$ interval $= 10$ remote_port $= 40398$ fec:egress $\equiv 0$ ingress $\equiv 0$ proxyid=ios_client proto $\equiv 0$ sa $= 1$ ref $= 2$ serial $= 1$ add-route src:0:10.10.111.0-10.10.111.255:0 dst:0:10.10.2.1-10.10.2.1:0 SA:ref $= 3$ options $= 20083$ type $= 00$ soft $= 0$ mtu $= 1118$ expire $= 3032 / 0B$ replaywin $= 2048$ seqno $= 1$ esn $\equiv 0$ replaywin_lastseq $\equiv 00000000$ qat $= 0$ rekey $= 0$ hash_search_len $= 1$ life:type $\equiv 01$ bytes $= 0 / 0$ timeout $= 3588 / 3600$ dec: spi $\equiv$ 1bddf144 esp $\equiv$ aes key $= 32$ 7b869ab5470bcd36ea84772b526081067fedbf3c82347d67da27624d757750c ah $\equiv$ sha256 key $= 32$ e25c84a309cdb0ab1dd2b1fd2953e5c74a4b0b9a8ad20cbcf046edf5edd3174e enc: spi $\equiv 01\mathrm{e}1446$ esp $\equiv$ aes key $= 32$ O3D2fd16ce78591ccc87ff28e8bc74b7a4a11acaab7fe54f5abea9609f02cd1 ah $\equiv$ sha256 key $= 32$ 45a02f1476faa3oafcf55fdb4a058464702983076bf7877ef27201e75e9ba786 dec:pkts/bytes $= 0 / 0,$ enc:pkts/bytes $= 0 / 0$ npu_flag $\equiv 00$ npu_rgwy $= 198.51.100.171$ npu_lgwy $= 203.0.113.249$ npu_solid $= 4$ dec_npuid $\equiv 0$ enc_ npuid $\equiv 0$ 

Note the decryption, encryption, and authentication keys negotiated in Phase 2 to protect subnets under the src and dst fields. FortiOS also automatically adds the dynamically assigned VPN IP of 10.10.2.1 to its traffic selectors for dialup tunnel for_client_0. 

# To verify traffic through the IPsec tunnel:

1. On the iOS device with public IP 198.51.100.171 open an app that has the ping utility and initiate ICMP requests the a machine in the 10.10.111.0/24 network, then verify that traffic goes through: 

```txt
ping 10.10.111.3  
PING 10.10.111.3 (10.10.111.3) 56(84) bytes of data.  
64 bytes from 10.10.111.3: icmp_seq=1 ttl=62 time=9.82 ms  
64 bytes from 10.10.111.3: icmp_seq=2 ttl=62 time=0.809 ms 
```

2. On FortiGate, run a sniffer trace for ICMP packets destined to 10.10.111.3: 

```markdown
# diagnose sniffer packet any 'host 10.10.111.3' 4 0 1  
Using Original Sniffing Mode  
interfaces=[any]  
filters=[host 10.10.111.3]  
2024-11-05 12:06:05.509711 ios_client_0 in 10.10.2.1 -> 10.10.111.3: icmp: echo request 
```

```txt
2024-11-05 12:06:05.509791 lan out 10.10.2.1 -> 10.10.111.3: icmp: echo request  
2024-11-05 12:06:05.518809 lan in 10.10.111.3 -> 10.10.2.1: icmp: echo reply  
2024-11-05 12:06:05.518899 ios_client_0 out 10.10.111.3 -> 10.10.2.1: icmp: echo reply 
```

The ICMP request packets are received on ios_client_0 tunnel interface and routed to the lan interface. ICMP reply packets are received on the lan interface and routed back out on ios_client_0 tunnel interface. 

For more information, see Performing a sniffer trace or packet capture on page 4627. 

3. Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up: 

```txt
FortiGate # diagnose vpn ike log filter rem-addr4 198.51.100.171  
FortiGate # diagnose debug application ike -1  
FortiGate # diagnose debug enable 
```

For more information, see VPN IPsec troubleshooting on page 3051. 

# IKE Mode Config clients

IKE Mode Config allows dialup VPN clients to obtain virtual IP address, network, and DNS configurations amongst others from the VPN server. 

IKE Mode Config can configure the host IP address, domain, DNS addresses ,and WINS addresses. IPsec parameters such as gateway address, encryption, and authentication algorithms must be configured. Several network equipment vendors support IKE Mode Config. 

An IKE Mode Config server or client is configured using config vpn ipsec phase1-interface and involves the following parameters: 

<table><tr><td>Parameter</td><td>Description</td></tr><tr><td>ike-version {1 | 2}</td><td>IKE v1 is the default for FortiGate IPsec VPNs. IKE Mode Config is also compatible with IKE v2.</td></tr><tr><td>modecfg {enable | disable}</td><td>Enable/disable IKE Mode Config.</td></tr><tr><td>type {static | dynamic | ddns}</td><td>If you set type to dynamic, an IKE Mode Config server is created. The other settings create an IKE Mode Config client.</td></tr><tr><td>assign-ip {enable | disable}</td><td>Enable to request an IP address from the server. This configuration is for IKE Mode Config clients only.</td></tr><tr><td>interface &lt;interface_name&gt;</td><td>Specify the physical, aggregate, or VLAN interface to which the IPsec tunnel will be bound.</td></tr><tr><td>proposal &lt;encryption Combination&gt;</td><td>The encryption and authentication settings that the client will accept.</td></tr><tr><td>ip-version {4 | 6}</td><td>By default, IPsec VPNs use IPv4 addressing.</td></tr><tr><td>ipv4-split-include &lt;string&gt;</td><td>Mode Config server configuration. Applicable to IKEv1 and IKEv2.</td></tr><tr><td>ipv6-split-include &lt;string&gt;</td><td></td></tr><tr><td></td><td>Specify the firewall address or address group that represents the subnets that the clients will have access to. This information is sent to the clients so that default traffic should not flow over the IPsec tunnel except for the specified subnets.</td></tr><tr><td>split-include-service</td><td>Mode Config server configuration. Applicable to IKEv1 and IKEv2. Specify the service or service group that represents the services that the clients will have access to. This information is sent to the clients so that default traffic should not flow over the IPsec tunnel except for the specified services.</td></tr><tr><td>ipv4-split-exclude</td><td>Specify the subnets that should not be accessed over the IPsec tunnel. This information is sent to the clients so that all default traffic should flow over the IPsec tunnel except for the specified subnets.</td></tr><tr><td>ipv6-split-exclude</td><td>See Split-exclude in IKEv1.</td></tr><tr><td>domain</td><td>Allows the configuration of a DNS suffix and is available only in IKE v1. To enable this feature, unity-support must be enabled using the set unity-support enable command in the phase 1 configuration. A maximum of one DNS suffix can be specified per IPsec tunnel.</td></tr></table>

# Creating an IKE Mode Config client

In this example, the FortiGate connects to a VPN gateway with a static IP address that can be reached through port 1. Only the port, gateway, and proposal information needs to be configured. All other configuration information will come from the IKE Mode Config server. 

# To configure an IKE Mode Config client:

```txt
config vpn ipsec phase1-interface edit vpn1 set ip-version 4 set type static set remote-gw <gw_address> set interface port1 set proposal 3des-sha1 aes128-sha1 set modecfg enable set assign-ip enable next end 
```

# Creating an IKE Mode Config server

To configure IKE Mode config settings, the following must be configured first : 

```txt
config vpn_ipsec phase1-interface edit "vpn-p1" set type dynamic set interface <interface_name> set Ike-version {1 | 2} set modecfg enable set proposal <encryption_combination> set ip-version {4 | 6} next end 
```

In this example, the FortiGate assigns IKE Mode Config clients addresses in the range of 10.11.101.160 - 10.11.101.180. DNS and WINS server addresses are also provided. The public interface of the FortiGate unit is port1. 

When IKE Mode-Configuration is enabled, multiple server IPs can be defined in IPsec phase 1. 

The ipv4-split-include parameter specifies a firewall address (OfficeLAN), which represents the networks that the clients will have access to. This destination IP address information is sent to the clients. 

# To configure an IKE Mode Config server:

```txt
config vpn ipsec phase1-interface edit "vpn-p1" set type dynamic set interface "wan1" set xauthtype auto set mode aggressive set modecfg enable set proposal 3des-sha1 aes128-sha1 set dpd disable set dhgrp 2 set authusrgrp "FG-Group1" set ipv4-start-ip 10.10.10.10 set ipv4-end-ip 10.10.10.20 set ipv4-dns-server1 1.1.1.1 set ipv4-dns-server2 2.2.2.2 set ipv4-dns-server3 3.3.3.3 set ipv4-wins-server1 4.4.4.4 set ipv4-wins-server2 5.5.5.5 set domain "fgt1c-domain" set banner "fgt11C-banner" set backup-gateway "100.100.100.1" "host1.com" "host2" set ipv4-split-include OfficeLAN next end 
```

# Assigning IP addresses

Once the basic configuration is enabled, you can configure IP address assignment for clients, as well as DNS and WINS server assignments. Usually you will want to assign IP addresses to clients. The easiest way is to assign addresses from a specific range, similar to a DHCP server. 

# To assign an IP from an address range:

```txt
config vpn ipsec phase1-interface edit vpn1 set ip-version 4 set assign-ip enable set assign-ip-from range set ipv4-start-ip <range_start> set ipv4-end-ip <range_end> set ipv4-netmask <netmask> next end 
```

# To assign an IP from a named firewall address or group:

```txt
config vpn ipsec phase1-interface edit vpn1 set type dynamic set assign-ip-from name set ipv4-name <name> set ipv6-name <name> next end 
```

# RADIUS server

If the client is authenticated by a RADIUS server, you can obtain the user’s IP address assignment from the Framed-IP-Address attribute. The user must be authenticated using XAuth. 

The users must be authenticated by a RADIUS server and assigned to the FortiGate user group <grp_name>. Since the IP address is not static, type is set to dynamic and mode-cfg is enabled. With IKE Mode Config, compatible clients can configure themselves with settings provided by the FortiGate. 

# To assign an IP from a RADIUS server:

```txt
config vpn ipsec phase1-interface edit vpn1 set type dynamic set modecfg enable set assign-ip enable set assign-ip-from usrgrp set xauthtype auto set authusrgrp <grp_name> 
```

```txt
next end 
```

# DHCP server

IKE Mode Config can use a remote DHCP server to assign the client IP addresses. Up to eight server addresses can be selected for either IPv4 or IPv6. The DHCP proxy must be enabled first. 

# To assign an IP from a DHCP server:

```html
config system settings set dhcp-proxy enable set dhcp-server-ip <address> set dhcp6-server-ip <address> end 
```

```txt
config vpn ipsec phase1-interface edit vpn1 set modecfg enable set assign-ip-from dhcp next end 
```

# Certificate groups

IKE certificate groups consisting of up to four RSA certificates can be used in IKE phase 1. Since CA and local certificates are global, the IKE daemon loads them once for all VDOMs and indexes them into trees based on subject and public key hash (for CA certificates), or certificate name (for local certificates). Certificates are linked together based on the issuer, and certificate chains are built by traversing these links. This reduces the need to keep multiple copies of certificates that could exist in multiple chains. 

# To configure the IKE local ID:

```txt
config vpn certificate local  
edit <name>  
set IKE-localid <string>  
set IKE-localid-type {asnldn | fqdn}  
next  
end 
```

# Split-exclude

The split-exclude setting specifies that default traffic flows over the IPsec tunnel except for specified subnets. This is the opposite of split-include, which specifies that default traffic should not flow over the IPsec tunnel except for specified subnets. The split-include and split-exclude settings can be specified at the same time. 

# To configure split-exclude:

```txt
config vpn ipsec phase1-interface edit <name> set Ike-version {1 | 2} set type dynamic set modecfg enable set ipv4-split-exclude <string> set ipv6-split-exclude <string> next end 
```

# DNS suffix

The DNS suffix enables DNS resolution of network resources using their hostnames, without requiring clients to specify their fully qualified domain names (FQDN). This feature is particularly useful in environments where users access internal resources over VPN connections. By appending a DNS suffix to unqualified domain names (such as hostnames), it enables end systems to generate FQDNs required for DNS resolution. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f3193c7020dc4755223204d9b4acdbc30df1ecb0766273d34f67818c77932044.jpg)


DNS suffix configuration is natively supported for IKE version 1. Only one DNS suffix is configurable per IPsec tunnel. 

For IKE version 2, DNS suffix is supported when connecting from a Windows FortiClient running 7.4.4 or later. More than one DNS suffix can be configured per IPsec tunnel. 

The configuration of a DNS suffix on an IPsec IKEv1 tunnel requires enabling unity-support in the phase 1 configuration of the IPsec tunnel: 

```txt
config vpn ipsec phase1-interface edit <name> set unity-support enable set domain <string> next end 
```

For more information, see IPsec DNS suffix on page 2823. 

# L2TP over IPsec

This is an example of L2TP over IPsec. 

This example uses a locally defined user for authentication, a Windows PC or Android tablet as the client, and net-device is set to enable in the phase1-interface settings. If net-device is set to disable, only one device can establish an L2TP over IPsec tunnel behind the same NAT device. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/56087291ae9183db682a0ef49710c3d890380ced2dc5d24acbe3163ba090c828.jpg)


# To configure L2TP over an IPsec tunnel using the GUI:

1. Go to VPN > IPsec Wizard. 

2. Enter a VPN Name. In this example, L2tpoIPsec. 

3. Configure the following settings for VPN Setup: 

a. For Template Type, select Remote Access. 

b. For Remote Device Type, select Native and Windows Native. 

c. Click Next. 

4. Configure the following settings for Authentication: 

a. For Incoming Interface, select port9. 

b. For Authentication Method, select Pre-shared Key. 

c. In the Pre-shared Key field, enter your-psk as the key. 

d. For User Group, select L2tpusergroup 

e. Click Next. 

5. Configure the following settings for Policy & Routing: 

a. From the Local Interface dropdown menu, select port10. 

b. Configure the Local Address as 172.16.101.0. 

c. Configure the Client Address Range as 10.10.10.1-10.10.10.100. 

d. Leave the Subnet Mask at its default value. 

e. Click Create. 

# To configure L2TP over an IPsec tunnel using the CLI:

1. Configure the WAN interface and static route on HQ. 

```txt
config system interface  
edit "port9"  
set alias "WAN"  
set ip 22.1.1.1 255.255.255.0  
next  
edit "port10" 
```

```txt
set alias "Internal" set ip 172.16.101.1 255.255.255.0 next   
end   
config router static edit 1 set gateway 22.1.1.2 set device "port9" next   
end 
```

2. Configure IPsec phase1-interface and phase2-interface on HQ. 

```txt
config vpn ipsec phase1-interface edit "L2tpoIPsec" set type dynamic set interface "port9" set peertype any set proposal aes256-md5 3des-sha1 aes192-sha1 set dpd on-idle set dhgrp 2 set net-device enable set psksecret sample set dpd-retryinterval 60 next end config vpn ipsec phase2-interface edit "L2tpoIPsec" set phase1name "L2tpoIPsec" set proposal aes256-md5 3des-sha1 aes192-sha1 set pfs disable set encapsulation transport-mode set l2tp enable next end 
```

3. Configure a user and user group on HQ. 

```txt
config user local edit "usera" set type password setpasswd usera next   
end   
config user group edit"L2tpusergroup" set member "usera" next   
end 
```

4. Configure L2TP on HQ. 

```ruby
config vpn 12tp set status enable set eip 10.10.10.100 set sip 10.10.10.1 set usrgrp "L2tpusergroup"   
end 
```

5. Configure a firewall address that is applied in L2TP settings to assign IP addresses to clients once the L2TP tunnel is established. 

```txt
config firewall address edit"L2TPclients" set type iprange set start-ip 10.10.10.1 set end-ip 10.10.10.100 next   
end 
```

6. Configure a firewall policy. 

```txt
config firewall policy  
edit1 set name"Bridge_IPsec_port9_for_l2tp negotiation" set srcintf"L2tpoIPsec" set dstintf"port9" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"L2TP" next edit2 set srcintf"L2tpoIPsec" set dstintf"port10" set srcaddr"L2TPclients" set dstaddr"172.16.101.0" set action accept set schedule"always" set service"ALL" set nat enable next end 
```

# To view the VPN tunnel list on HQ:

diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
---   
name $=$ L2tpoIPsec_0 ver $\coloneqq$ 1 serial $\coloneqq$ 8 22.1.1.1:0->10.1.100.15:0 tun_id $\coloneqq$ 10.10.100.15 

bound_if=4 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/216 options[00d8]=npu create_dev   
no-sysct1 rgwy-chg   
parent=L2tpoIPsec index=0   
proxyid_num=1 child_num=0 refcnt=13 ilast=0 olast=0 ad=/0   
stat: rxp=470 txp=267 rxb=57192 txb=12679   
dpd:mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0   
natt:mode=none draft=0 interval=0 remote_port=0   
proxyid=L2tpoIPsec proto=17 sa=1 ref=3 serial=1 transport-mode add-route src: 17:22.1.1.1-22.1.1.1:1701 dst: 17:10.1.100.15-10.1.100.15:0 SA: ref=3 options=1a6 type=00 soft=0 mtu=1470 expire=2339/0B replaywin=2048 seqno=10c esn=0 replaywin_lastseq=000001d6 itn=0 life: type=01 bytes=0/0 timeout=3585/3600 dec: spi=ca646443 esp=3des key=24 af62a0ffe85d3d534b5bfba29307aafc8bfda5c3f4650dc ah=sha1 key=20 89b4b67688bed9be49fb86449bb83f8c8d8d7432 enc: spi=700d28a0 esp=3des key=24 5f68906eca8d37d853814188b9e29ac4913420a9c87362c9 ah=sha1 key=20 d37f901ffd0e6ee1e4fdcccebc7fdcc7ad44f0a0a dec:pkts/bytes=470/31698,enc:pkts/bytes=267/21744 npu_flag=00 npu_rgly=10.1.100.15 npu_lgly=22.1.1.1 npu_solid=6 dec_npuid=0 enc_npuid=0   
name=L2tpoIPsec_1 ver=1 serial=a 22.1.1.1:4500->22.1.1.2:64916 tun_id=22.1.1.2 bound_if=4 lgwy-static/1 tun=intf/0 mode=dial_inst/3 encaps none/472 options[01d8]=npu create_dev   
no-sysctl rgwy-chg rport-chg parent=L2tpoIPsec index=1   
proxyid_num=1 child_num=0 refcnt=17 ilast=2 olast=2 ad=/0 stat: rxp=5 tsp=4 rxb=592 txb=249 dpd:mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0 natt:mode=keepalive draft=32 interval=10 remote_port=64916   
proxyid=L2tpoIPsec proto=17 sa=1 ref=3 serial=1 transport-mode add-route src: 17:22.1.1.1-22.1.1.1:1701 dst: 17:22.1.1.2-22.1.1.2:0 SA: ref=3 options=1a6 type=00 soft=0 mtu=1454 expire=28786/OB replaywin=2048 seqno=5 esn=0 replaywin_lastseq=0000005 itn=0 life: type $=$ 01 bytes $=$ 0/0 timeout $=$ 28790/28800 dec: spi = ca646446 esp=aes key $=$ 32 ea60dfbad709b3c63917c3b7299520ff7606756ca15d2eb7cbff349b6562172e ah=m5 key $=$ 16 2f2acfffob556935d0aab8fc5725c8ec enc: spi $=$ 0b514df2 esp=aes key $=$ 32 a8a92c2edoefd7b6e405d8a6b9eb3be5eff573d80be3f830ce694917d634196 ah=m5 key $=$ 16 e426c33a7fe9041bdc5ce8O276Oe8a3d dec:pkts/bytes $=$ 5/245,enc:pkts/bytes $=$ 4/464 npu_flag $=$ 0 npu_rgly $=$ 22.1.1.2 npu_lgly $=$ 22.1.1.1 npu_solid $=$ 8 dec_npuid $=$ 0 enc_npuid $=$ 0 

# To view the L2TP VPN status:

```perl
diagnose debug enable   
# diagnose vpn 12tp status   
HQ # Num of tunnels: 2 
```

```lua
Tunnel ID = 1 (local id), 42 (remote id) to 10.1.100.15:1701
control_seq_num = 2, control_rec_seq_num = 4,
last recv pkt = 2
Call ID = 1 (local id), 1 (remote id), serno = 0, dev=ppp1,
assigned ip = 10.10.10.2
data_seq_num = 0,
tx = 152 bytes (2), rx= 21179 bytes (205)
Tunnel ID = 3 (local id), 34183 (remote id) to 22.1.1.2:58825
control_seq_num = 2, control_rec_seq_num = 4,
last recv pkt = 2
Call ID = 3 (local id), 18820 (remote id), serno = 2032472593, dev=ppp2,
assigned ip = 10.10.10.3
data_seq_num = 0,
tx = 152 bytes (2), rx= 0 bytes (0)
----.
--VD 0: Startup = 10.10.10.1, Endip = 10.10.10.100
enforece-ipsec = false 
```

# Tunneled Internet browsing

This is a sample configuration of tunneled internet browsing using a dialup VPN. To centralize network management and control, all branch office traffic is tunneled to HQ, including Internet browsing. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/20e0514e1af567c36ea9ceb9fd1608b4d36179559292724adcc8ac5a2865632c.jpg)


# To configure a dialup VPN to tunnel Internet browsing using the GUI:

1. Configure the dialup VPN server FortiGate at HQ: 

a. Go to VPN > IPsec Wizard and configure the following settings for VPN Setup: 

i. Enter a VPN name, in this example, HQ. 

ii. For Template Type, select Site to Site. 

iii. For Remote Device Type, select FortiGate. 

iv. For NAT Configuration, select The remote site is behind NAT. 

v. Click Next. 

b. Configure the following settings for Authentication: 

i. For Incoming Interface, select port9. 

ii. For Authentication Method, select Pre-shared Key. 

iii. In the Pre-shared Key field, enter sample as the key. 

iv. Click Next. 

c. Configure the following settings for Policy & Routing: 

i. From the Local Interface dropdown menu, select port10. 

ii. Configure the Local Subnets as 172.16.101.0. 

iii. Configure the Remote Subnets as 0.0.0.0/0. 

iv. For Internet Access, select Share Local. 

v. For Shared WAN, select port9. 

vi. Click Create. 

2. Configure the dialup VPN client FortiGate at a branch: 

a. Go to VPN > IPsec Wizard and configure the following settings for VPN Setup: 

i. Enter a VPN name, in this example, Branch1 or Branch2. 

ii. For Template Type, select Site to Site. 

iii. For Remote Device Type, select FortiGate. 

iv. For NAT Configuration, select The remote site is behind NAT. 

v. Click Next. 

b. Configure the following settings for Authentication: 

i. For IP Address, select Remote Device and enter 22.1.1.1. 

ii. For Outgoing Interface, select wan1. 

iii. For Authentication Method, select Pre-shared Key. 

iv. In the Pre-shared Key field, enter sample as the key. 

v. Click Next. 

c. Configure the following settings for Policy & Routing: 

i. From the Local Interface dropdown menu, select internal. 

ii. Configure the Local Subnets as 10.1.100.0/192.1684.0. 

iii. Configure the Remote Subnets as 0.0.0.0/0. 

iv. For Internet Access, select Use Remote. 

v. Configure the Local Gateway to 15.1.1.1/13.1.1.1. 

vi. Click Create. 

# To configure a dialup VPN to tunnel Internet browsing using the CLI:

1. Configure the WAN interface and static route on the FortiGate at HQ. 

```txt
config system interface  
edit "port9"  
set alias"WAN"  
set ip 22.1.1.1 255.255.255.0  
next  
edit "port10"  
set alias"Internal"  
set ip 172.16.101.1 255.255.255.0  
next  
end  
config router static  
edit 1  
set gateway 22.1.1.2  
set device "port9"  
next  
end 
```

2. Configure IPsec phase1-interface and phase2-interface configuration at HQ. 

```txt
config vpn ipsec phase1-interface edit "HQ" set type dynamic set interface "port9" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set dpd on- idle set psksecret sample set dpd-retryinterval 60 next   
end   
config vpn ipsec phase2-interface edit "HQ" set phase1name "HQ" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next   
end 
```

3. Configure the firewall policy at HQ. 

```tcl
config firewall policy  
edit 1  
set srcintf "HQ"  
set dstintf "port9" "port10"  
set srcaddr "10.1.100.0" "192.168.4.0"  
set dstaddr "all"  
set action accept  
set schedule "always" 
```

```txt
set service "ALL" set nat enable next end 
```

4. Configure the WAN interface and static route on the FortiGate at the branches. 

a. Branch1. 

```txt
config system interface edit "wan1" set ip 15.1.1.2 255.255.255.0 next edit "internal" set ip 10.1.100.1 255.255.255.0 next end config router static edit 1 set gateway 15.1.1.1 set device "wan1" next end 
```

b. Branch2. 

```txt
config system interface edit "wan1" set ip 13.1.1.2 255.255.255.0 next edit "internal" set ip 192.168.4.1 255.255.255.0 next end config router static edit 1 set gateway 13.1.1.1 set device "wan1" next end 
```

5. Configure IPsec phase1-interface and phase2-interface configuration at the branches. 

a. Branch1. 

```txt
config vpn ipsec phase1-interface edit "branch1" set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set dpd on-idle set remote-gw 22.1.1.1 set psksecret sample 
```

```txt
set dpd-refreryinterval 5   
next   
end   
config vpn ipsec phase2-interface edit "branch1" set phase1name "branch1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable set src-subnet 10.1.100.0 255.255.255.0   
next   
end 
```


b. Branch2.


```txt
config vpn ipsec phase1-interface edit "branch2" set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set dpd on-idle set remote-gw 22.1.1.1 set psksecret sample set dpdRetryinterval 5 next   
end   
config vpn ipsec phase2-interface edit "branch2" set phase1name "branch2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable set src-subnet 192.168.4.0 255.255.255.0 next   
end 
```

6. Configure the firewall policy at the branches. 

a. Branch1. 

```tcl
config firewall policy  
edit 1  
set name "outbound"  
set srcintf "internal"  
set dstintf "branch1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 2 
```

```txt
set name "inbound" set srcintf "branch1" set dstintf "internal" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set service "ALL" next end 
```


b. Branch2.


```txt
config firewall policy  
edit1 set name"outbound" set srcintf"internal" set dstintf"branch2" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL" next  
edit2 set name"inbound" set srcintf"branch2" set dstintf"internal" set srcaddr"All" set dstaddr"All" set action accept set schedule"always" set service"ALL" next  
end 
```

7. Configure the static routes at the branches. 


a. Branch1.


```txt
config router static  
edit 2  
set dst 22.1.1.1/32  
set gateway 15.1.1.1  
set device "wan1"  
set distance 1  
next  
edit 3  
set device "branch1"  
set distance 5  
next  
end 
```

b. Branch2. 

```txt
config router static  
edit 2  
set dst 22.1.1.1/32  
set gateway 13.1.1.1  
set device "wan1"  
set distance 1  
next  
edit 3  
set device "branch2"  
set distance 5  
next  
end 
```

8. Optionally, view the VPN tunnel list on a branch with the diagnose vpn tunnel list command: 

list all ipsec tunnel in vd 0   
----   
name=branch1 ver=1 serial=2 15.1.1.2:0->22.1.1.1:0 tun_id=22.1.1.1.1   
bound_if=7 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/536 options[0218]=npu create_dev frag-rfc acceptTraffic $= 1$ proxyid_num=1 child_num=1 refcnt=19 ilast=0 olast=0 ad=r/2   
stat: rxp=1 txp=1661 rxb=65470 txb=167314   
dpd:mode $\equiv$ on- idle on=1 idle $= 5000\mathrm{ms}$ retry $= 3$ count $= 0$ seqno $= 2986$ natt:mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ proxyid $\equiv$ branch1 proto $= 0$ sa $= 1$ ref $= 5$ serial $= 1$ auto-negotiate adr src:0:0.0.0.0/0.0.0.0:0 dst:0:0.0.0.0/0.0.0.0:0 SA:ref $= 6$ options $= 1a227$ type $= 00$ soft $= 0$ mtu $= 1438$ expire $= 697 / 0B$ replaywin $= 1024$ seqno $= 13a$ esn $= 0$ replaywin_lastseq $= 0000000$ itn $= 0$ life: type $= 01$ bytes $= 0 / 0$ timeout $= 2368 / 2400$ dec: spi=c53a8f7e esp=aes key $= 16$ ecee0cd48664d903d3d6822b1f902fd2 ah $\equiv$ sha1 key $= 20$ 2440a189126c222093ca9acd8b37127285f1f8a7 enc: spi $= 6e3636fe$ esp=aes key $= 16$ fdaa20bcc96f74ae9885e824d3efa29d ah $\equiv$ sha1 key $= 20$ 70c0891c769ad8007ea1f31a39978ffbc73242d0 dec:pkts/bytes $= 0 / 16348$ ,enc:pkts/bytes $= 313 / 55962$ npu_flag $\equiv 03$ npu_rgwy $= 22.1.1.1$ npu_lgwy $= 15.1.1.2$ npu_solid $= 1$ dec_npuid $= 1$ enc_npuid $= 1$ 

9. Optionally, view static routing table on a branch with the get router info routing-table static command: 

```txt
Routing table for VRF=0  
S* 0.0.0.0/0 [5/0] is directly connected, branch1  
S* 22.1.1.1/32 [1/0] via 15.1.1.1, wan1 
```

# Dialup IPsec VPN with certificate authentication

In a dialup IPsec VPN setup, a company may choose to use X.509 certificates as their authentication solution for remote users. This method includes the option to verify the remote user using a user certificate, 

instead of a username and password. This method can be simpler for end users. 

Administrators need to issue unique user certificates to each user for remote access management. The user certificate can be verified by the subject field, common name, or the subject identity in the Subject Alternative Name (SAN) field. 

# Subject field verification

This is the basic method that verifies the subject string defined in the PKI user setting matches a substring in the subject field of the user certificate. For example: 

config user peer edit "tgerber" set ca "CA_Cert_2" set subject "CN $\equiv$ tgerber" next   
end 

# Common name verification

In this method, administrators can define the CN string to match the common name (CN) in the subject field of the certificate. For example: 

```batch
config user peer edit "tgerber" set ca "CA_Cert_2" set cn "tgerber" next end 
```

The matching certificate looks like the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/9b3226f7478ef759a861ad8d2fd0491351ef0aa73bc151746506888c95f70aea.jpg)


A PKI user must be created on the FortiGate for each remote user that connects to the VPN with a unique user certificate. 

# Principal name with LDAP integration

In this method, the PKI user setting references an LDAP server. When mfa-mode is set to subject-identity, the UPN in the user certificate’s SAN field is used to look up the user in the LDAP directory. If a match is found, then authentication succeeds. For example: 

```batch
config user peer edit "ldap-peer" set ca "CA_Cert_2" set mfa-server "WIN2K16-KLHOME-LDAPS" set mfa-mode subject-identity next end 
```

The matching certificate looks like the following: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/0e0563392ce236863e8acb3f72dc751ceac98383fb83a690c1ebe1daf24210ef.jpg)


This method is more scalable because only one PKI user needs to be created on the FortiGate. Remote users connect with their unique user certificate that are matched against users in the LDAP server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/aa823c7690085f8b450746ecdca47ccb4687f7476e7764e70439e74e7f04f8a7.jpg)


The two-factor and passwd settings in the user peer configuration are not supported by IPsec. If enabled, the setting will be ignored. 

```txt
config user peer edit <user> set two-factor enable setpasswd \*\*\*\*\*\*\*\* next   
end 
```

# Certificate management

Dialup IPsec VPN with certificate authentication requires careful certificate management planning. Assuming that a company’s private certificate authority (CA) is used to generate and sign all the 

certificates, the following certificates are needed: 

<table><tr><td>Certificate type</td><td>Description</td></tr><tr><td>Server certificate</td><td>The server certificate is used to identify the FortiGate IPsec dialup gateway. A CSR can be generated on the FortiGate and signed by the CA, or the CA can generate the private and public keys and export the certificate package to the FortiGate.</td></tr><tr><td>User certificate</td><td>The user certificate is generated and signed by the CA with unique CNs in the subject field and/or unique Principal Names in the SAN field. They are used to identify the user that is connecting to the VPN. User certificates must be installed on client machines.</td></tr><tr><td>CA certificate</td><td>The root CA certificate, and any subordinate CA that signed the actual user and server certificates, must be imported into the FortiGate and client machines. The CA certificate is used to verify the certificate chain of the server and user certificates.</td></tr></table>

# Example

In this example, a dialup IPsec VPN tunnel is configured with certificate authentication using the subject field verification method and the LDAP integration method. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/80f8e76c5d51e5cd3e1f2afb71b06c666d20c22fa7beabd044d904fd008c9deb.jpg)


The company CA, named root CA, signs all the server and user certificates. The user, tgerber@klhome.local, has a user certificate signed by root CA installed on their endpoint. The corresponding user account is also present under the company’s Active Directory. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/7d2ea62d67bf05913c3f4950258071e4b2348a31df238940473494e2359f240e.jpg)


This example shows VPN configurations in IKEv1. Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later. 

There are five major steps to configure this example: 

1. Importing the certificates 

2. Configuring user authentication 

3. Configuring the VPN 

4. Configuring FortiClient and the endpoints 

5. Testing and verifying the certificate authentication 

# Importing the certificates

The server certificate and CA certificate need to be imported into the FortiGate. 

# To import the server certificate:

1. Go to System $>$ Certificates and select Import $>$ Local Certificate. 

2. For Type, select PKCS #12 Certificate. 

3. Upload the key file exported from the CA and enter the password. 

4. Click OK. The certificate now appears in the Local Certificate section. 

# To import the CA certificate:

1. Go to System $>$ Certificates and select Import $>$ CA Certificate. 

2. For Type, select File. 

3. Upload the CA certificate (usually a .CRT file). This certificate only contains the public key. 

4. Click OK. The certificate now appears in the Remote CA Certificate section. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f9944bfac44ec287c4fddcc529b5fa0488e4282071fcdd06495b023702ce4f07.jpg)


If any subordinate CA is involved in signing the certificates, you need to import its certificate. 

# Configuring user authentication

FortiGate PKI users do not appear in the GUI until at least one PKI user has been created in the CLI. The following instructions create the PKI users in the CLI. 

# To configure PKI users for subject field verification:

1. Create the PKI user and choose the CA certificate that was imported (if the certificate was signed by a subordinate CA, choose the subordinate CA’s certificate): 

config user peer edit "tgerber" set ca "CA_Cert_2" set subject "CN $\equiv$ tgerber" next end 

For an example of CN field matching, see Common name verification. 

2. Create additional users as needed. 

3. Place the users into a peer group: 

```txt
config user peergrp edit "pki-users" set member "tgerber" <user> ... <user> next end 
```

# To configure PKI users for LDAP integration:

1. Configure the LDAP server that users connect to for authentication: 

```batch
config user ldap
edit "WIN2K16-KLHOME-LDAPS"
set server "192.168.20.6"
set cnid "sAMAccountName"
set dn "dc=KLHOME,dc=local"
set type regular
set username "KLHOME\\\\Administrator"
set password*****
set secure ldaps
set ca-cert "CA_Cert_1"
set port 636
next
end 
```

2. Configure the PKI user to reference the LDAP server using the CA certificate that was imported: 

```txt
config user peer  
edit "ldap-peer"  
set ca "CA_Cert_2"  
set mfa-server "WIN2K16-KLHOME-LDAPS"  
set mfa-mode subject-identity  
next  
end 
```

3. Place the user into a peer group: 

```txt
config user peergrp edit "pki-ldap" set member "ldap-peer" next end 
```

# Configuring the VPN

To configure the VPN, the address objects must be defined first so they can be used in the VPN and policy configurations. In this example, the VPN is configured in custom mode to define the authentication settings. 

# To configure the address objects:

1. Create the address range for the dialup clients: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. For Name, enter remote-user-range. 

d. For Type, select IP Range and enter 172.18.200.10-172.18.200.99 in the IP Range field. 

e. Click OK. 

2. Create the address subnet for the destination 192.168.20.0/24: 

a. Click Create new. 

b. For Name, enter 192.168.20.0. 

c. For Type, select Subnet and enter 192.168.20.0/24 in the IP/Netmask field. 

d. Click OK. 

# To configure the IPsec dialup tunnel:

1. Go to VPN > IPsec Tunnels and click Create New $>$ IPsec Tunnel. 

2. Enter a name for the tunnel, Dialup-cert_0. 

3. For Template type, select Custom then click Next. 

4. In the Network section, enter the following: 

<table><tr><td>Remote Gateway</td><td>Dialup User</td></tr><tr><td>Interface</td><td>port1</td></tr><tr><td>Mode Config</td><td>Enable</td></tr><tr><td>Assign IP From</td><td>Range</td></tr><tr><td>IPv4 mode config &gt; Client Address Range</td><td>172.18.200.10-172.18.200.99</td></tr><tr><td>Enable IPv4 Split Tunnel</td><td>Enable</td></tr><tr><td>Accessible Networks</td><td>192.168.20.0</td></tr></table>

5. In the Authentication section, enter the following: 

<table><tr><td>Method</td><td>Signature</td></tr><tr><td>Certificate Name</td><td>Select the server certificate that was imported.</td></tr><tr><td>Mode</td><td>Aggressive</td></tr><tr><td>Peer Options &gt; Accept 
Types</td><td>Peer certificate group</td></tr><tr><td>Peer Options &gt; Peer 
certificate group</td><td>Select the group based on the preferred method: 
• For subject verification, select pki-users. 
• For LDAP integration, select pki-ldap.</td></tr></table>

When IKEv1 is used, aggressive mode should be selected so that the connecting endpoint will provide its peer ID in the first message of the IKE exchange. The peer identifier allows the FortiGate to match the correct tunnel when multiple dialup tunnels are defined. 

6. For Phase 2 Selectors, leave the local and remote selectors as 0.0.0.0/0.0.0.0. 

7. Click OK. 

# To configure the firewall policy:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the following: 

<table><tr><td>Name</td><td>Enter a policy name.</td></tr><tr><td>Incoming interface</td><td>DiaIup-cert_0</td></tr><tr><td>Outgoing Interface</td><td>port3</td></tr><tr><td>Source</td><td>remote-user-range</td></tr><tr><td>Destination</td><td>192.168.20.0</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Service</td><td>ALL</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

3. Configure the other settings as needed. 

4. Click OK. 

# Configuring FortiClient and the endpoints

The following example is configured on a Windows PC with FortiClient 7.0.0. Other configurations may differ slightly. 

The user certificate and CA certificate must be installed on the endpoint device. They may be pushed by the administrator through group policies or another method. This example assumes that the user certificate and CA certificate are already installed on the endpoint. 

# To verify the user and CA certificates:

1. Open the Windows certificate manager (certmgr): 

a. In the Control Panel, type Manage user certificate in the search box. 

b. Click the result, Manage user certificates. 

2. Go to Personal > Certificate. The user certificate should be listed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5bd8416e002732941a838f6eb23fed0df136716910ab5be6c3592dfddd73aceb.jpg)


3. Go to Trusted Root Certification Authorities $>$ Certificates. The company CA certificate should be listed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5810e017d7b6bc8412a67cb4c20e526e12eb23a8683553c0f6a15a0b3dc55792.jpg)


# To configure the FortiClient endpoint settings:

1. In FortiClient, click the Remote Access tab and add a new connection: 

a. If there are no existing connections, click Configure VPN. 

b. If there are existing connections, click the menu icon and select Add a new connection. 

2. Configure the following: 

<table><tr><td>VPN</td><td>IPsec VPN</td></tr><tr><td>Connection Name</td><td>Dialup-cert_0</td></tr><tr><td>Remote Gateway</td><td>192.168.2.5</td></tr><tr><td>Authentication Method</td><td>X.509 Certificate
Select the user certificate, tgerber/root CA, from the dropdown.</td></tr><tr><td>Authentication (XAuth)</td><td>Disable</td></tr></table>

3. Click Save. 

# Testing and verifying the certificate authentication

1. On the client PC, open FortiClient and click the Remote Access tab. 

2. Select the VPN tunnel, Dialup-cert_0, and click Connect. 

If the connection is successful, a FortiClient pop-up will appear briefly indicating that the IKE negotiation succeeded. The Remote Access window now displays VPN Connected and the associated VPN tunnel details. 

3. On the FortiGate, go to Dashboard $>$ Network and locate the IPsec widget to view the VPN tunnel monitor. Click the widget to expand to full view. 

The widget displays tunnel information, including the Peer ID containing the subject field of the user certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d9d556628dd9526a51ae1e8e2731f2cddb2e8c88c6d865b8cc17ed1faefc3610.jpg)


4. Go to Log & Report $>$ System Events and select the VPN Events card. Several tunnel related logs are recorded. 

5. The same logs can be viewed in the CLI: 

```txt
execute log filter category 1 # execute log filter field subtype vpn # execute log display 7: date=2021-08-23 time=15:53:08 eventtime=1629759188862005740 tz=-0700" logid="0101037138" type="event" subtype="vpn" level="notice" vd="root" logdesc="IPsec connection status changed" msg="IPsec connection status change" action="tunnel-up" remip=192.168.2.1 locip=192.168.2.5 remport=64916 locport=4500 outinf="port1" cookies="19f05ebc8c2f7a0d/7716190005538db5" user="CA, ST = British Columbia, L = Burnaby, O = FortiKeith, OU = TAC, CN = tgerber" group="pki-ldap" useralt="C = CA, ST = British Columbia, L = Burnaby, O = FortiKeith, OU = TAC, CN = tgerber" xauthuser="N/A" xauthgroup="N/A" assignip=172.18.200.10 vpntunnel="Dialup-cert_0" tunnelip=172.18.200.10 tunnelid=3418215253 tunneltype="ipsec" duration=0 sentbyte=0 rcvbyte=0 nextstat=0 
```

6. If any issues arise during the connection, run the following debug commands to troubleshoot the issue: 

```txt
diagnose debug application ike -1  
# diagnose debug application fnbamd -1  
# diagnose debug enable 
```

# SAML-based authentication for FortiClient remote access VPNs

SAML-based authentication for FortiClient remote access VPNs can be configured using FortiClient 7.2.4 and later. Support is only available using IKEv2. Two factor authentication using FortiToken push is also supported. 

The FortiGate authd daemon can support SAML authentication by listening for authentication messages from the FortiClient on the TCP port number configured in the auth-ike-saml-port setting (0 - 65535, default $= 1 0 0 1$ ). This setting can be configured in the CLI: 

```txt
config system global set auth-ike-saml-port <integer> end 
```

This allows the FortiGate to act as a SAML service provider (SP) for IKEv2 FortiClient remote access IPsec VPN clients by forwarding the FortiClient’s SAML request to the configured SAML identity provider (IdP) for user authentication. 

In 7.6.1 and later, FortiGate can also listen for SAML authentication messages on the port defined in iketcp-port. This is helpful in the scenario where administrators have configured IPsec VPN over TCP and they are constrained by the port(s) allowed by their ISP provider. Usually in these cases, VPN can only be established on port 443. As such, the single port defined in ike-tcp-port will be used by the iked process to listen for VPN traffic as well as authentication messages. If the packet does not contain the IKE TCP special message, it will pass the traffic to the authd daemon. 

In this scenario, it is recommended to use different ports for ike-tcp-port and auth-ike-saml-port to prevent the authd daemon from accidentally processing IKE TCP packets and dropping them. 

```txt
config system setting set Ike-tcp-port <port listened by iked> end 
```

```txt
config system global set auth-ike-saml-port <unique port> end 
```

Using TCP as transport requires FortiClient 7.4.1 or later. See IPsec VPN over TCP. 

For more information and an example on using a single port for VPN over TCP and SAML authentication, see the community article Using the same TCP port for IPsec SAML authentication and IKE TCP encapsulation in FortiOS v7.6.1. 

The ike-saml-server setting enables a configured SAML server to listen on a FortiGate interface for SAML authentication requests from FortiClient remote access IPsec VPN clients. It must be configured on the interface that is directly receiving the SAML authentication requests from FortiClient. This setting can be configured in the CLI: 

```txt
config system interface edit <name> set Ike-saml-server <saml_server> next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4f15268f168504bb3290952dd5f02197bb38ee4475eaed0b73aa2e30eaa22807.jpg)


The ike-saml-server setting must be configured on the interface that is the first point of contact for FortiClient traffic. 

For example, if FortiClient user SAML authentication traffic is always routed to the FortiGate on the WAN1 interface, then ike-saml-server must be configured for WAN1. If it is configured for WAN2, then the authentication traffic will not reach it on WAN1, even if the FortiGate allows traffic to flow from WAN1 to WAN2. 

FortiClient will validate the certificate presented to it by FortiGate during its initial SAML connection. This certificate can be configured on the FortiGate from the GUI under User & Authentication $>$ Authentication Settings $>$ Certificate under User Authentication Options. To import the certificate on the FortiGate, see Import a certificate on page 3865. 

This certificate can also be configured in the CLI: 

```txt
config user setting set auth-cert <certificate> end 
```

To prevent an invalid server certificate prompt on FortiClient, the certificate’s common name (CN) should match the IPsec VPN remote gateway’s FQDN. If the certificate is signed by a custom Certificate Authority or one that is not well-known, the Certificate Authority’s (CA) certificate should be imported in FortiClient endpoint’s Trusted Root Certificate Authority store. For details on installing a CA certificate on the endpoint, see Installing certificates on the client. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/69fc9c1f3959c33210a804ade9229eda4e4b89d08a03995343179d099dbd39ab.jpg)


Dialup IPsec VPN with SAML using an external browser for authentication is supported starting from FortiOS 7.6.1, FortiClient (Windows) and (macOS) 7.2.5 and 7.4.1 and FortiClient (Linux) 7.4.3. 

# SAML authentication flow with IPsec

The SAML Authentication flow when using IPsec where FortiGate is the Service Provider (SP), FortiAuthenticator, Entra ID, Okta, or another SAML IdP is the Identity Provider (IdP) and FortiClient is the web-browser: 

1. When the FortiClient user clicks on Connect on FortiClient to connect to IPsec VPN Gateway (i.e. FortiGate), FortiClient first initiates a connection to FortiGate on the auth-ike-saml-port configured on FortiGate. 

2. The FortiGate sends a SAML Authentication Requests inside a redirect to FortiClient. The redirect consists of URLs to reach the IdP. 

3. FortiClient uses these redirects to send SAML Authentication Request to the IdP after which the login page on the IdP opens up. 

4. The user authenticates to the IdP using their SAML credentials configured on the IdP. 

5. The IdP sends a SAML Authentication Response that contains the user and group information in form of SAML Assertions to FortiClient. 

6. FortiClient sends a SAML Authentication Response to FortiGate. 

7. The FortiGate consumes the SAML Authentication Response and SAML Assertions after verifying the IdP using its IdP’s certificate and provides FortiClient with a temporary token ID. 

8. FortiClient initiates IPsec tunnel and presents the token ID for authentication. Upon successful verification of token ID, IPsec tunnel establishes. 

# SAML configuration example with different IdPs

The following example shows configuring IPsec with SAML authentication using different IdPs on FortiGate and FortiClient. These examples are based on VPN over UDP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b95939a901ad62a572e6a34b0caba25f61e43d367b106683a6b598419ae8a3ab.jpg)


The configuration steps on the FortiGate, different IdPs and FortiClient are as follows: 

1. Configure IKE-SAML authentication port number on FortiGate. 

2. Configure IPsec VPN certificate on FortiGate. 

3. Configure SAML IdP and SAML SP. 

4. Configure IPsec IKEv2 on FortiGate. 

5. Configure firewall policies on FortiGate. 

6. Configure IPsec VPN profile on FortiClient. 

7. Verify the IPsec connection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8b441f88c5eee38ddd59f34ef254e5a295a19f7b9321fa1a7e4e26cdc859a5a2.jpg)


Only Configuring SAML IdP and SAML SP on page 2793 is unique to individual IdPs. All other steps listed above are the same on FortiGate and FortiClient when using different IdPs. 

# Configuring IKE-SAML authentication port number on FortiGate

Configure a suitable TCP port number for SAML authentication (auth-ike-saml-port) used by FortiGate. This example uses port 9443 and the setting is configurable using the CLI. 

```txt
config system global set auth-ike-saml-port 9443 end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c610cfc443f040ba742ece5b02b452988aaddca3eefc8dc152f1d7f0ca3289be.jpg)


If VPN over TCP is used, then the port defined in ike-tcp-port takes precedence: 

config system setting set ike-tcp-port <port listened by iked> end 

Use the ike-tcp-port in your user.saml definitions. Do not assign the same port to ike-tcp-port and auth-ike-saml-port when VPN over TCP is used. 

# Configuring IPsec VPN certificate

In this step, using either the GUI or the CLI, configure the IPsec VPN certificate that is presented to FortiClient upon its initial connection. 

# To configure the IPsec VPN certificate in the GUI:

1. Go to User & Authentication $>$ Authentication Settings. 

2. Select the certificate from the Certificate dropdown menu. To import the certificate on FortiGate, see Import a certificate on page 3865. 

# To configure the IPsec VPN certificate in the CLI:

If the certificate VPN_Certificate has already been imported on the FortiGate, then use the following CLI commands: 

```txt
config user setting
set auth-cert "VPN_Certificate"
end 
```

# Configuring SAML IdP and SAML SP

The SAML configuration on SP (FortiGate) will vary based on selected IdPs from the list below. Select the preferred combination of SP and IdP as per your requirement from the following list. 

1. Configure FortiAuthenticator as SAML IdP and FortiGate as SAML SP 

2. Configure Microsoft Entra ID as SAML IdP and FortiGate as SAML SP 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4ec65258980c1be9363fafefbc6fae5db248ffdc8c021207234eeea9dda92467.jpg)


SAML IdPs other than FortiAuthenticator or Microsoft Entra ID can be used. Please refer to the documentation of the respective SAML IdP for details. 

# Configuring IPsec IKEv2 on FortiGate

Configuring Remote access VPN on FortiGate enables FortiClient to connect to the IPsec VPN gateway configured on FortiGate. FortiClient 7.2.4 GA and above supports only IKEv2 for SAML authentication. 

Different options can be selected between transport methods such as UDP, TCP, or Auto mode for IKE negotiation and encapsulation of ESP packets. 

Traditionally, dial-up IPsec VPNs have used UDP as the transport protocol for IKE negotiations and encrypted traffic. With recent enhancements, IPsec VPNs can now operate over TCP, providing greater flexibility and compatibility in restrictive network environments. Using TCP as transport is beneficial in scenarios where ISPs, firewalls, or proxy servers only allow inbound and outbound TCP traffic and block UDP traffic. You can also specify a custom TCP port for IPsec communication for both FortiGate and FortiClient. For details on configuring a custom TCP port on FortiClient, see IPsec VPN over TCP. For details on configuring a custom TCP port on FortiGate, see Dialup IPsec VPN using custom TCP port on page 2812. 

Using TCP as transport requires IKEv2 and FortiClient 7.4.1 or later. See IPsec VPN over TCP. 

The example discussed uses full-tunnel IPsec VPN. For split-tunnel configuration and other advanced configurations as per your requirement, see Remote access on page 2726. 

# To configure IPsec VPN on FortiGate with FortiClient as the dialup client:

1. Go to VPN > VPN Tunnels. 

2. Click Create New $>$ Custom IPsec Tunnel. 

3. Configure the following options: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>FCT_SAML</td></tr><tr><td>Comments</td><td>(Optional)</td></tr><tr><td>Network</td><td></td></tr><tr><td>IP Version</td><td>IPv4</td></tr><tr><td>Remote Gateway</td><td>Dialup User</td></tr><tr><td>Interface</td><td>port1
Select the IPsec tunnel gateway interface.</td></tr><tr><td>Mode Config</td><td>Enable
Select IPv4.</td></tr><tr><td>Assign client IP</td><td>Enable
Select Address/Address Group from the dropdown list.</td></tr><tr><td>IPv4 client IP range</td><td>VPN(Client_IP_Range
VPN(Client_IP_Range is configured from 10.212.134.1 to 10.212.134.200. If it is not already created, select Create &gt; Address from the dropdown menu to create a new address object. See IP range on page 1879 for more information.</td></tr><tr><td>Subnet Mask</td><td>255.255.255.255</td></tr><tr><td>DNS</td><td>Specify</td></tr><tr><td>IPv4 DNS</td><td>8.8.8.8</td></tr><tr><td>IPv4 split tunnel</td><td>Disable</td></tr><tr><td>Transport</td><td>UDP
Optionally, if using FortiClient 7.4.1 or later for remote access:
• Select TCP encapsulation to use TCP as transport.
• Select Auto to use Auto mode.</td></tr><tr><td>Authentication</td><td></td></tr><tr><td>Method</td><td>Pre-shared key</td></tr><tr><td>Pre-shared key</td><td>Enter the unique pre-shared key. Use the same key on FortiClient.</td></tr><tr><td>IKE</td><td>version 2</td></tr><tr><td>EAP</td><td>Enable
Select EAP identity request</td></tr><tr><td>Network overlay</td><td>Enable when multiple dialup tunnels are configured. Specify a different network ID for each.</td></tr><tr><td>User group</td><td>Inherit from policy
One or more user groups can be used; see Using single or multiple user groups for user authentication on page 2862.</td></tr></table>


4. In the Phase 2 selectors table click Create New: 


a. Set Name to FCT_SAML. 

b. Click OK. 

5. Click OK. The newly created IPsec tunnel would be now visible under VPN > IPsec Tunnels. 

For other advanced custom configurations as per your requirement, see Remote access on page 2726. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c023af3b90f7f3602a29f43825f4661f6fa7d2b25dcff27d6a2bdd7c80d27cad.jpg)


The SAML group configured, <group-name>, must be either configured inside the IPsec Phase 1 setting, set authusrgrp <group-name>, or in the firewall policy, set groups <group-name>, to allow the traffic to flow through the IPsec tunnel. If the SAML group is configured in both IPsec Phase 1 and firewall policy, the traffic stops to flow through the IPsec tunnel. In the example discussed, it is configured it in the firewall policy. 

See Using single or multiple user groups for user authentication on page 2862 for more information. 

# Configuring firewall policies for IPsec tunnel

# To configure firewall policies for IPsec tunnel:

1. Go to Policy & Object $>$ Firewall Policy. 

2. Click Create New. 

3. Enter the following configuration: 

<table><tr><td>Name</td><td>IPsec to DMZ
Enter the desired name.</td></tr><tr><td>Incoming interface</td><td>FCT_SAML
Select the configured IPsec tunnel.</td></tr><tr><td>Outgoing interface</td><td>DMZ
Select the interfaces that FortiClient needs access to when it connects to VPN.</td></tr><tr><td rowspan="2">Source</td><td>Under Address, select VPN(Client_IP_Range.
Under User, select SAML-FAC-Group (or SAML-ENTRA-ID-Group).</td></tr><tr><td>The group under User is the SAML user group configured in the earlier steps.</td></tr><tr><td>Destination</td><td>DMZ subnet
Click Create if it is not already created. See Subnet on page 1876 for more information.</td></tr><tr><td>Service</td><td>ALL</td></tr></table>

4. Click OK. 

5. As IPsec tunnel configured as full-tunnel, create another policy to allow traffic from IPsec to Internet, to allow FortiClient to access Internet through IPsec tunnel. 

For additional custom settings as per your requirement, see Firewall policy on page 1686. 

# Configuring IPsec VPN profile on FortiClient

# To configure an IPsec VPN profile on FortiClient:

1. In FortiClient, go to Remote Access $>$ Configure VPN or Add a new connection. 

2. Set the following settings to configure an IPsec IKEv2 profile on FortiClient: 

<table><tr><td>Connection Name</td><td>VPN-Tunnel</td></tr><tr><td>Remote Gateway</td><td>&lt;VPN Gateway FQDN&gt; or &lt;VPN Gateway IP&gt;</td></tr><tr><td>Authentication Method</td><td>Pre-shared key with Enable Single Sign On (SSO) for VPN Tunnel enabled.</td></tr><tr><td>Customize port</td><td>9443</td></tr><tr><td colspan="2">Advanced Settings &gt; VPN Settings</td></tr><tr><td>IKE</td><td>Version 2</td></tr><tr><td>Options</td><td>Mode Config</td></tr><tr><td colspan="2">Advanced Settings &gt; Phase 1</td></tr><tr><td>IKE Proposal</td><td>Encryption: AES 128, Authentication: SHA 256 Encryption: AES 256, Authentication: SHA 256</td></tr><tr><td>DH Group</td><td>20, 21</td></tr><tr><td colspan="2">Advanced Settings &gt; Phase 2</td></tr><tr><td>IKE Proposal</td><td>Encryption: AES 128, Authentication: SHA 256 Encryption: AES 256, Authentication: SHA 256</td></tr><tr><td>DH Group</td><td>20</td></tr></table>

3. Make sure that the Phase 1 and Phase 2 settings, including encryption algorithms, authentication methods, Diffie-Hellman (DH) groups, and other parameters, that are configured on FortiClient exactly match the corresponding Phase 1 and Phase 2 settings defined on the FortiGate IPsec tunnel. A mismatch in any of these parameters will cause the tunnel negotiation to fail. 

4. Click Save. 

To explore additional custom options to configure IPsec VPN profile, see Configuring an IPsec VPN connection. 

FortiClient EMS 7.4.4 and later support configuring the Network ID on the IPsec VPN Phase 1 settings in the GUI. For earlier versions, refer to the XML reference guide for IKE settings for details on configuring the <networkid> setting. 

# Verifying IPsec connection

# To verify the IPsec connection in the GUI:

1. On the client PC, open FortiClient and select the Remote Access tab. 

2. Select the VPN tunnel, VPN-Tunnel, and click Connect. 

3. If the connection is successful, a FortiClient pop-up will appear briefly indicating that the IKE negotiation succeeded. The Remote Access window now displays VPN Connected and the associated VPN tunnel details. 

4. In FortiOS, go to Dashboard $>$ Network and locate the IPsec widget. Click the widget to expand to full view and view more details. 

# To verify the IPsec connection in the CLI:

The following debugs are from FortiGate when used with FortiAuthenticator as the IdP. The debugs should be similar for other IdPs depending on the SAML attributes supported and sent by the IdP. 

1. Verify the IKE gateway list: 

```txt
# diagnose vpn ike gateway list  
vd: root/0  
name: FCT_SAML_0  
version: 2  
interface: port1 3  
addr: 10.100.66.99:4500 -> 208.91.115.30:64917  
tun_id: 10.212.134.1/::10.0.0.18  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 33s ago  
eap-user: testuser  
2FA: no  
groups:  
SAML-FAC-Group 5  
peer-id: 172.19.50.196  
peer-id-auth: no  
FortiClient UID: 19E1FA565259468FB46EDAA9D595176F  
assigned IPv4 address: 10.212.134.1/255.255.255.255  
nat: me peer  
PPK: no  
IKE SA: created 1/1 established 1/1 time 1680/1680/1680 ms  
IPsec SA: created 1/1 established 1/1 time 40/40/40 ms  
id/spi: 1049 f883b783547b0c64/f45745cd8b228850  
direction: responder  
status: established 33-31s ago = 1680ms  
proposal: aes256-sha256  
child: no  
SK_ei: 09d0e99e4ee86518-82da5e46c7ef0425-0816ef283fed3ca6-3fa0eeb56ac863a5  
SK_er: 50e94be11ece32f8-aa13e54400e29531-684473a924ff04c5-8ebf45d854a59412  
SK_ai: 3d95ec2deb54cf1-a59a945f0156c214-fe9aa188a96dd70c-f2394e1f7bb647b0 
```

```txt
SK_ar: 0c0a478b800c7c9c-9dc56c05e9657200-7399b15d13ab8ad9-13984182abea936c  
PPK: no  
message-id sent/recv: 0/12  
QKD: no  
lifetime/rekey: 86400/86098  
DPD sent/recv: 00000000/00000000  
peer-id: 172.19.50.196 
```

2. Verify the authd daemon debug output: 

```markdown
# diagnose debug application authd -1
...
[authd_http_on_method_post:5151]: src 10.1.100.253 flag 00008000
[authd_local_saml.auth:5602]: SAML login with UID '19E1FA565259468FB46EDAA9D595176F'.
[authd_http.prepare_javascript_redir:3852]: https://<VPN Gateway FQDN>:9443/saml?0704048f9683e491
... 
```

3. Verify the samld daemon debug output: 

```txt
diagnose debug application smld -1   
</Session>   
smld_send_common-reply [99]: Attr: 17, 31, magic=040c07809dafc13e   
smld_send_common-reply [99]: Attr: 18, 29, 2024-03-19T21:42:21Z   
smld_send_common-reply [95]: Attr: 10, 26, 'username' 'testuser'   
smld_send_common-reply [95]: Attr: 10, 17, 'group' 'IT'   
... 
```

4. Verify the fnbamd daemon debug output: 

```ini
diagnose debug application fnbamd -1   
[2426] handle_req-Rcvd auth cache message   
[133] _sam1_auth_cache.push-Auth cache created, user='19E1FA565259468FB46EDAA9D595176F', SAML_server='saml-fac', vfid=0   
[140] _sam1.auth_cache.push-Hash bucket 227   
[182] _sam1.auth_cache.push-New auth cache entry is created,   
user='19E1FA565259468FB46EDAA9D595176F', expires=1648598587, SAML_server='saml-fac', vfid=0   
[1918] handle_req-Rcvd auth req 994781475 for 19E1FA565259468FB46EDAA9D595176F in ipsec opt=0000000 prot=5   
[466] __compose_group_list_from_req-Group 'saml-fac', type 1   
[971] fnbamd_saml.auth_cache.lookup-Authneticating '19E1FA565259468FB46EDAA9D595176F'.   
[1005] fnbamd_saml.auth_cache.lookup-Authentication passed. 
```

5. Verify the IPsec daemon debug output: 

```txt
# diagnose debug application Ike -1
...
ike V=root:0:FCT_SAML: user 'testuser' authenticated group 'SAML-FAC-Group' 5
ike V=root:0:FCT_SAML:1180: responder preparing EAP pass through message
... 
```

```txt
ike V=root:0:FCT_SAML_0:1180: modecfg assigned (1) IPv4 address 10.212.134.1  
ike V=root:0:FCT_SAML_0:1180: modecfg assigned (2) IPv4 netmask 255.255.255.255  
ike V=root:0:FCT_SAML_0:1180: modecfg send (13) 0:0.0.0.0/0.0.0.0:0  
ike V=root:0:FCT_SAML_0:1180: modecfg send (3) IPv4 DNS(1) 8.8.8.8  
...  
ike V=root:0:FCT_SAML_0: sent tunnel-up message to EMS: (fct-uid=19E1FA565259468FB46EDAA9D595176F, intf=FCT_SAML_0, addr=10.212.134.1, vdom=root)  
ike V=root:0:FCT_SAML_0: user 'testuser' 10.212.134.1 groups 1  
... 
```

# Configuring FortiAuthenticator as SAML IdP and FortiGate as SAML SP

This topic discusses the configuration steps required on FortiAuthenticator to act as the Identity Provider (IdP) and FortiGate to act as Service Provider (SP) during SAML Authentication for IPsec connection, as a part of the overall configuration in SAML-based authentication for FortiClient remote access VPNs on page 2789. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4e005a802460068ff5f437564548109ba0ad50295c1799b46d620cdf363bd03f.jpg)


In FortiOS 7.6.1 and later, if TCP is used as the transport protocol for IPsec connections, you can use the same TCP port for both IKEv2 IPsec tunnels and the SAML Service Provider (SP) configuration. This reduces open ports and helps simplify deployment, particularly in restrictive network environments. When the same port is used, the ike-tcp-port setting takes precedence, and the auth-ike-saml-port setting is irrelevant; FortiGate automatically handles both services over the shared port. Using TCP as transport requires FortiClient 7.4.1 or later. See IPsec VPN over TCP. 

In the example discussed, the following assumptions and configuration steps are used: 

1. FortiAuthenticator is configured with local user (testuser) inside a User group (IT). 

2. This user belongs to a unique realm (samlrealm). 

3. FortiAuthenticator also requires a server certificate (also called as IdP certificate) for itself signed by a well-known CA or trusted by FortiClient endpoint and FortiGate. 

4. The IdP certificate must be imported into FortiGate after which FortiAuthenticator can use the certificate to sign the SAML messages. 

5. FortiAuthenticator must then be configured as SAML IdP and FortiGate as SAML SP. 

# To configure a local user on FortiAuthenticator:

1. Go to Authentication $>$ User Management $>$ Local Users and select Create New. 

2. Enter the following details shown below and leave other settings as the defaults. 

<table><tr><td>Username</td><td>testuser</td></tr><tr><td>Password creation</td><td>Specify a password</td></tr><tr><td>Password</td><td>Enter a desired password</td></tr><tr><td>Password confirmation</td><td>Re-enter the password</td></tr></table>

# 3. Click Save.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/7d3b432c22909bf0aafa28c31abcb55a63ea1ab3befc539618eb9515ef895d6e.jpg)


For more advanced and custom configuration options, see Local users. 

# To configure a user group on FortiAuthenticator:

1. Go to Authentication $>$ User Management $>$ User Groups and select Create New. 

2. To create a user group with a local user: 

a. In the Name field, enter the group name as IT. 

b. Set the Type as Local. 

c. Under Users, from the Available Users table, select testuser and move it to the Chosen Users table. 

# 3. Click Save.

For more advanced options, see User Groups. 

# To configure a user realm on FortiAuthenticator:

1. Go to Authentication $>$ User Management $>$ Realms and select Create New. 

2. Name the realm as samlrealm. 

3. In User source, from the dropdown, select Local Users. 

4. Click Save. 

For more advanced options, see Realms. 

# To import a server certificate on FortiAuthenticator:

1. Go to Certificate Management $>$ End Entities $>$ Local Services and select Import. 

2. Depending on which file format your certificate is in, select the suitable Type. 

3. Select Upload a file to locate the certificate file on your computer. 

4. Click Import. 

See End entities for more information on certificates on FortiAuthenticator. 

# To configure general SAML IdP settings on FortiAuthenticator for SAML:

1. Go to Authentication $>$ SAML IdP $>$ General, and select Enable SAML Identity Provider portal. 

2. Configure the following settings: 

<table><tr><td>Device FQDN</td><td>&lt;FortiAuthenticator FQDN&gt;To configure this setting, you must enter a Device FQDN in the System Information widget in the Dashboard.</td></tr><tr><td>Server address</td><td>&lt;FortiAuthenticator FQDN&gt;Enter the IP address or FQDN of the FortiAuthenticator device. This address must be accessible by the FortiClient endpoint.</td></tr><tr><td>Username input format</td><td>username@realm</td></tr><tr><td>Use default realm when user-provided realm is different from all configured realms</td><td>Disabled</td></tr><tr><td>Realms</td><td>Realm: samlrealm(Optional) Groups &gt; Filter: ITUse Groups and Filter to add specific user groups. These user groups may be local users configured on the FortiAuthenticator itself or remote users populated from different remote authentication servers.See User Groups and Remote users for more information.</td></tr><tr><td>Legacy login sequence</td><td>Disabled</td></tr><tr><td>Default IdP certificate</td><td>&lt;IdP certificate&gt;This certificate is used by IdP to sign SAML messages before sending it to IdP. To import this certificate on FortiAuthenticator see Importing a server certificate. This certificate also needs to be imported on the SP (FortiGate) to be used in the SAML configuration. See Remote certificate on page 3871.</td></tr></table>

3. Select Save to apply any changes that you have made. 

# To configure service provider SAML settings on FortiAuthenticator for SAML:

1. Go to SAML IdP > Service Providers. 

2. Click Create New. 

3. Enter the following: 

<table><tr><td>SP name</td><td>FortiGate
Use any suitable SP name.</td></tr><tr><td>Server certificate</td><td>&lt;IdP certificate&gt;
This certificate is used by IdP to sign SAML messages before sending it to IdP. To import this certificate on FortiAuthenticator, see Importing a server certificate. This certificate also needs to be imported on the SP (FortiGate) to be used in the SAML configuration. See Remote certificate on page 3871.</td></tr><tr><td>IdP Metadata</td><td></td></tr><tr><td>Select an identifier to display IdP info</td><td>Click + to create a new IdP prefix. In the IdP identifier field, enter the prefix as fac and click OK.
Fields such as IdP entity id, IdP single sign-on URL, and IdP single logout URL will populate automatically with this prefix information.
These URLs must be accessible by FortiClient endpoints. Copy and paste this URL information in a separate notepad file as it will be used to configure IdP information on SP (FortiGate) later.</td></tr><tr><td colspan="2">Authentication</td></tr><tr><td>Authentication Method</td><td>Password-only</td></tr><tr><td>Assertion Attributes</td><td>Click + to expand it.
Configure two SAML assertion attributes (username and group) as follows:</td></tr><tr><td colspan="2">Assertion attribute</td></tr><tr><td>SAML attribute</td><td>username</td></tr><tr><td>User attribute</td><td>FortiAuthenticator &gt;Username</td></tr><tr><td colspan="2">Assertion attribute</td></tr><tr><td>SAML attribute</td><td>group</td></tr><tr><td>User attribute</td><td>FortiAuthenticator &gt;Group</td></tr></table>

4. Click Save. 

# To export SAML IdP server certificate and import it on FortiGate:

1. On FortiAuthenticator, go to Certificate Management $>$ End Entities $>$ Local Services. 

2. Select the certificate, <IdP certificate>, by selecting the left checkbox for the certificate entry in the table and clicking Export Certificate. 

3. Go to the file location on your local computer and click Save. 

4. On FortiGate, go to System $>$ Certificates, and from the Create/Import dropdown, select Remote Certificate. 

5. Select Upload to locate and upload the .cer remote certificate from your computer. 

6. Click OK. 

The new certificate is now visible in the System $>$ Certificates page under Remote Certificate. 

# To configure SAML server on FortiGate:

1. Go to User & Authentication $>$ Single Sign-On. 

2. Click Create New. 

3. Enter the Name as saml-fac. 

4. In the Address field, enter the FQDN/IP information in the following format: 

<ipsec-vpn-gateway-fqdn/ip-address>:<saml-ike-authentication-port> 

The Address field is used by FortiClient to initiate IPsec connection to FortiGate. 

If your IPsec VPN is configured to use TCP as the transport protocol on a specific port, the same TCP port can be configured for the saml-ike-authentication-port setting (FortiOS 7.4.1 and later). This 

allows using a shared TCP port for both IPsec VPN and SAML SP configuration. 

5. On the FortiGate, from Service Provider Configuration, copy the following URLs (Entity ID, Assertion consumer service URL, Single logout service URL). In FortiAuthenticator, enter it in Authentication $>$ SAML IdP > Service Providers $>$ FortiGate, inside the SP Metadata fields according to following mapping: 

<table><tr><td>FortiGate settings</td><td>Forti Authenticator settings</td></tr><tr><td>Entity ID</td><td>SP entity ID</td></tr><tr><td>Assertion consumer service URL</td><td>SP ACS (login) URL</td></tr><tr><td>Single logout service URL</td><td>SP SLS (logout) URL</td></tr></table>

The following demonstrates on the FortiGate: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4814c7b4e098e9b75699fd4bc7d1b905a95743693c05f1f83c4e6bf2f2f009d4.jpg)


The following demonstrates on FortiAuthenticator: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/90b0a85531909e5065513930d341401ac4daf84b57a5914c667f781785a27b77.jpg)


6. Click Save on FortiAuthenticator to save the SP URLs. 

7. Return to FortiGate GUI, and click Next. 

Set the Type as Custom.The Entity ID, Assertion consumer service URL, and Single logout service URL fields required are available from FortiAuthenticator. 

8. To copy the following URLs (IdP entity id, IdP single sign-on URL, IdP single logout URL) from FortiAuthenticator, go to Authentication $>$ SAML IdP $>$ Service Providers $>$ FortiGate under IdP Metadata. Copy the URLs from FortiAuthenticator and paste it on FortiGate according to the following mapping: 

<table><tr><td>FortiAuthenticator settings</td><td>FortiGate settings</td></tr><tr><td>IdP entity ID</td><td>Entity ID</td></tr><tr><td>IdP single sign-onURL</td><td>Assertion consumer service URL</td></tr><tr><td>IdP single logout URL</td><td>Single logout service URL</td></tr></table>

The following demonstrates on FortiAuthenticator: 

# Edit SAML Service Provider

SP name: 

IdP prefix: 

Server certificate: 

IdP address: 

.fortidemo.fortinet.com:21443 

IdP entity id: 

http:// 

.fortidemo.fortinet.com:21443/saml-idp/fac/metadata/ 

IdP single sign-on URL: 

https:/i 

.fortidemo.fortinet.com:21443/saml-idp/fac/login/ 

电

IdP single logout URL: 

https:// 

.fortidemo.fortinet.com:21443/saml-idp/fac/logout/ 

电

# The following demonstrates on the FortiGate:

# Identity Provider Configuration

Type 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/50830b97ea8ea5209d7fcaf8510601ba01e288f4a0fc08466b313cae4e399a64.jpg)


Log into your ldentity Provider platform to find the following information. 

Entity ID 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/6cdb003c35f68391c50490300a744af6bb121ec02a7ad92f0df0f579a6e9fe87.jpg)


Fortinet Product 

Custom 

http:// 

.fortidemo.fortinet.com:21443/saml-idp/fa 

Assertion consumer service URL 

https:/ 

.fortidemo.fortinet.com:21443/saml-idp/f 

Single logout service URL 

https:// 

.fortidemo.fortinet.com:21443/saml-idp/f 

9. In the Certificate dropdown, select the IdP certificate that was imported on FortiGate. 

10. Enter the following details in Additional SAML Attributes. 

Attribute used to identify username users 

Attribute used to identify group groups 

11. Click Submit to save the changes. 

# To create SAML user group on FortiGate:

1. Go to User & Authentication $>$ User Groups . 

2. Click Create New. 

3. Enter Name as SAML-FAC-Group. 

4. In Remote Groups, click Add. 

5. From the Remote Server dropdown, select saml-fac SAML server. 

6. In the Groups field, click Specify and enter IT. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/595597429e42c893f083b3c5576ee3a84db2a5928b048d48282551b3e08ac462.jpg)


7. Click OK. 

8. Click OK. 

# To associate SAML server with IPsec gateway interface:

Use FortiGate CLI to bind and associate the SAML server with the VPN gateway interface (port1) as follows: 

```txt
config system interface edit "port1" set Ike-saml-server "saml-fac" next end 
```

Configuring SAML on IdP and SP is now complete. The next step is to use SAML configuration inside IPsec configuration. To configure IPsec, see Configuring IPsec IKEv2 on FortiGate on page 2793. 

# Configuring Microsoft Entra ID as SAML IdP and FortiGate as SAML SP

This topic discusses the configurations steps required if your users are managed through Microsoft Entra ID (formerly Azure Active Directory), as a part of the overall configuration in SAML-based authentication for FortiClient remote access VPNs on page 2789. Microsoft Entra ID will be configured as Identity Provider (IdP) and FortiGate as Service Provider (SP) during SAML Authentication for IPsec connection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/24f00cac59d204ccae21d533bf8e843544b5f045456ea52edcda003ad99b6fd3.jpg)


In FortiOS 7.6.1 and later, if TCP is used as the transport protocol for IPsec connections, you can use the same TCP port for both IKEv2 IPsec tunnels and the SAML Service Provider (SP) configuration. This reduces open ports and helps simplify deployment, particularly in restrictive network environments. When the same port is used, the ike-tcp-port setting takes precedence, and the auth-ike-saml-port setting is irrelevant; FortiGate automatically handles both services over the shared port. 

Using TCP as transport requires FortiClient 7.4.1 or later. See IPsec VPN over TCP. 

# To configure a user on Microsoft Entra ID:

1. Login to the Azure portal (portal.azure.com). 

2. Search for Microsoft Entra ID service in the search bar and click on it. 

3. In the left side menu, go to Users. 

4. Select New user $>$ Create new user. 

5. In the Basic properties: 

a. In the Display name field, enter testuser. 

b. In the User principal name field, enter the username@companydomain.extension. For example, testuser@<mydomain>.onmicrosoft.com. 

c. Select Show password and then write down the value that's displayed in the Password box. 

d. Select Review $^ +$ create. 

6. Select Create. 

# To configure a Security group and add user to it on Microsoft Entra ID:

In this section, we create a security group named IT in Microsoft Entra ID for the testuser. FortiGate will use this security group to grant the user network access through the VPN. 

1. In the Azure portal, navigate to Microsoft Entra ID service. 

2. In the left side menu, go to Groups. 

a. Select New Group. 

b. In the Group type list, select Security. 

c. In the Group name field, enter IT. 

d. (Optional) In the Group description field, enter Group for granting FortiGate VPN access. 

e. For the Microsoft Entra roles can be assigned to the group (Preview) settings, select No. 

f. In the Membership type field, select Assigned. 

g. Under Members, select No members selected. 

h. In the Users and groups dialog field, select testuser from the Users list, and then click Select. 

i. Select Create. 

3. Back in the Groups section in Microsoft Entra ID, find the IT group and note the Object Id. This will be needed later. 

# To configure Enterprise application on Azure portal:

1. Configure user and groups: 

a. In the Azure portal, search for Enterprise applications service in the search bar. 

b. Click on New application and search for FortiGate SSL VPN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/fd19c20efb73dc162babdf95e232e35880c82db90ed4ad9178e291f8c3a7ab50.jpg)


The application is named for “SSL VPN” but should still work with the IPsec VPN configuration. 

c. Once the application is found, select it, change the Name to FortiGate IPsec VPN, and click Create. It may take a few seconds to create the application. 

d. Once the application is created, go to Enterprise application $>$ All applications $>$ FortiGate IPsec VPN. 

e. On the application's overview page, in the Manage section, select Users and groups. 

f. Select Add user/group, then select Users in the Add Assignment dialog. 

g. In the Users and groups dialog, select testuser in the Users list, and then click Select. 

h. (Optional) If you are expecting any role value in the SAML assertion, in the Select Role dialog, select the appropriate role for the user from the list. Click Select. 

i. In the Add Assignment dialog, select Assign. 

2. Configure single sign-on: 

a. Browse to Enterprise application $>$ All applications $>$ FortiGate IPsec VPN application. 

b. In the Manage section, select Single sign-on. 

c. In the Select a single sign-on method page, select SAML. 

d. In the Set up Single Sign-On with SAML page, select Edit for Basic SAML Configuration to edit the settings: 

AnSSOimplementationbasedonfederationprotocolsimprovessecurityreliablityandenduserexperiencesandisasierto implement.ChoseSAMLsinglesign-onwheneverpossbleforexistingapplications thatdonotuseOpenlDConnectorOAuth.earn 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/3e61bf760a7baba5fcfef3e6a4df4fb472ac5511f4e0a1af7878767c887f789d.jpg)


# Basic SAML Configuration

Logout Url (Optional) 

Required 

Required 

Required 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/35ac9c978ab5c714f44e1cd70b9b2332dab4ca81bdc14b0cda623c6f4974c639.jpg)


Edit 

i. In Identifier, enter a URL in the pattern https://<FortiGate IP or FQDN address>:<Custom SAML-IKE port>/remote/saml/metadata 

ii. In Reply URL, enter a URL in the pattern https://<FortiGate IP or FQDN address>:<Custom SAML-IKE port>/remote/saml/login 

iii. In Sign on URL, enter a URL in the pattern https://<FortiGate IP or FQDN address>:< Custom SAML-IKE port >/remote/saml/login 

iv. In Logout URL, enter a URL in the pattern https://<FortiGate IP or FQDN address>:< Custom SAML-IKE port >/remote/saml/logout 

These URLs can be retrieved and copied directly from the FortiGate. Go to To configure SAML server on FortiGate: on page 2802 to get these URLs. 

e. Click Save. 

f. The FortiGate IPsec VPN application expects SAML assertions in a specific format, which requires you to add custom attribute mappings to the configuration. 

g. The claims required by FortiGate IPsec VPN are shown in the following table. Names are casesensitive. 

<table><tr><td>Name</td><td>Source attribute</td></tr><tr><td>username</td><td>user.userprincipalname</td></tr><tr><td>group</td><td>user_groups</td></tr></table>

To create these additional claims: 

i. Next to User Attributes & Claims, select Edit. 

ii. Select Add new claim. 

iii. For Name, enter username. 

iv. For Source attribute, select user.userprincipalname. 

v. Select Save. 

vi. Select Add a group claim. 

vii. Select All groups. 

viii. Under Advanced options, select the Customize the name of the group claim. 

ix. For Name, enter group. 

x. Select Save. 

h. In the Set up Single Sign-On with SAML page, in the SAML Signing Certificate section, select Download next to Certificate (Base64) to download the certificate and save it on your computer. This will be needed in the step To export SAML IdP server certificate and import it on FortiGate: on page 2808 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/55ba4757a93ab4751f3791523c407c52e5cebde6ca20245142987dee48174ea6.jpg)


i. In the SAML Signing Certificate section, click Edit, set Signing Option to Sign SAML response and assertion, then click Save. 

j. In the Set up FortiGate SAML IPsec section, copy the URLs (Login URL, Microsoft Entra Identifier, Logout URL) and paste it inside FortiGate’s SAML server configuration, discussed in To configure SAML server on FortiGate: on page 2808. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/1b11a4d778665d626501a2f9fe8900dcb522a52570080df01f80229cc8b463e0.jpg)


# To export SAML IdP server certificate and import it on FortiGate:

1. On FortiGate, go to System $>$ Certificates, and from the Create/Import dropdown, select Remote Certificate. 

2. Select Upload to locate and upload the .cer remote certificate from your computer. 

3. Click OK. The certificate will now be visible under System $>$ Certificates $>$ Remote Certificate. 

# To configure SAML server on FortiGate:

1. On the FortiGate, go to User & Authentication $>$ Single Sign-On $>$ Create new. 

2. Enter the Name as saml-entra-id. 

3. In the Address field, enter the FQDN/IP information in the following format: 

<ipsec-vpn-gateway-fqdn/ip-address>:<saml-ike-authentication-port> 

The Address field is used by FortiClient to initiate IPsec connection to FortiGate. 

If your IPsec VPN is configured to use TCP as the transport protocol on a specific port, the same TCP port can be configured for the saml-ike-authentication-port setting (FortiOS 7.4.1 and later). This allows using a shared TCP port for both IPsec VPN and SAML SP configuration. 

4. In Service Provider Configuration, copy the following URLs (Entity ID, Assertion consumer service URL, Single logout service URL) and use it in Azure in Enterprise application $>$ All applications $>$ FortiGate IPsec VPN > Single sign-on page $>$ Basic SAML Configuration. Use the following mapping to copy the required values: 

<table><tr><td>FortiGate settings</td><td>Microsoft Entra ID settings</td></tr><tr><td>Entity ID</td><td>Identifier (Entity ID)</td></tr><tr><td>Assertion consumer service URL</td><td>Reply URL (Assertion Consumer Service URL)</td></tr><tr><td>Assertion consumer service URL</td><td>Sign on URL</td></tr><tr><td>Single logout service URL</td><td>Logout URL (Optional)</td></tr></table>

# The following demonstrates on the FortiGate:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/0433a052eea98eff01f0b17dbf1e66113bac0326df36a3f6695b35e0a1b96cf3.jpg)


Input Service Provider Details 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/a288511babbd443105d305de1d33bedea685d5df319d9282853099fa0171e536.jpg)


Input ldentity Provider Details 

Name 

Address? 

Assertion consumer service URL 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8acf41cfca6d0a9d9ab1b10fa48259a5a4f080f23e21c80a8b5ea657be0fed2d.jpg)


Certificate 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/eff5ba2ac2164be9b2c5f5ab1bf6f3b7e5a5f22ba12ee10e4cee51e5229f3aed.jpg)


# The following demonstrates on Microsoft Entra ID:

# Basic SAML Configuration

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8497ba5378524ecb8304335df33912376595c38a5e8d78d8746b84d020ef1546.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e1c30ad02d164aa5f5795ad57c41752079324cc03dea066686c40e5980d25d70.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/bd16b9a83049e9f87f43abd8433df429a47ee958d7e86bec24d123d9b97d2b20.jpg)


Got feedback? 

Microsoft Entra tenant. The default identifier will be the audience of the SAML response for IDP-initiated SSO 

Default 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/066ca85badceb2f95b1a19fb7ec36b4291808fa2ee2f87a7445800827a450694.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/434c8e6287507a6a4a744080855255337671f57ae7886017dfb3ff9715caeea2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/3aa94d2225cc7bf77626e175e819b71b14195f1b077ffd3c609f6ac6a0c76961.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ca5000b616e958ef549054acd4a83678dd3092717587043998c1c928addbb609.jpg)


Patterns: https://*.FORTIGATE-FQDN.com/remote/saml/metadata 

Index 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/90eb477ac50db5464d952f2e6ea3282dce71e17e6ee4e0ec39859f018298cd02.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ac35fc1010fde86cbca7ea08173b9b57ebe5fd6e1d27143136a45e7b65e2aee2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ac4a93d795c13a3270dbf18fdd27fad230471d18e1e92041e988165386d55bed.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c02c1b66b0515fad6785001f1918fc88e46e7d609998d469dab5bf4b99c4b7b9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/763bfca7c88186432733000a0897a64fba3fd62c1e1796177189e4add5031779.jpg)


https:// 

.fortidemo.fortinet.com:9443/remote/saml/logout 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/12ecf03c8474985a026c4061934e31e56e3cf4f3d212a30b5e94c842c4fae384.jpg)


5. On the FortiGate GUI, click Next. 

6. In Identity Provider Details, set the Type as Custom. 

7. Paste the URLs copied from last step of section To configure Enterprise application on Azure portal: on page 2806 according to the following mapping: 

<table><tr><td>Microsoft Entra IDsettings</td><td>FortiGate settings</td></tr><tr><td>Login URL</td><td>Assertion consumer service URL</td></tr><tr><td>Microsoft Entra Identifier</td><td>Entity ID</td></tr><tr><td>Logout URL</td><td>Single logout service URL</td></tr></table>

8. Select the Certificate from the dropdown. This certificate was imported into FortiGate in section To export SAML IdP server certificate and import it on FortiGate: on page 2808. 

9. In the Additional SAML Attributes section, enter the following attributes: 

```txt
Attribute used to identify username users   
Attribute used to identify group groups 
```

10. Click Submit to save the changes. 

# To configure SAML user group on FortiGate:

1. Go to User & Authentication $>$ User Groups $>$ Create New. 

2. Enter Name as SAML-ENTRA-ID-Group. 

3. In Remote Groups, click Add. 

4. From the Remote Server dropdown, select saml-entra-id SAML server. 

5. In Groups, click Specify and paste the Object ID copied in the section To configure a Security group and add user to it on Microsoft Entra ID: on page 2805. 

Add Group Match 

Remote Server 

Groups 

@ saml-entra-id 1 

AnySpecify 

5402a52d-eb6c-4c0f-877d-c6360 

6. Click OK. 

7. Click OK. 

# To associate SAML server with IPsec gateway interface:

Use the FortiGate CLI to bind and associate the SAML server with the VPN gateway interface (port1) as follows: 

```txt
config system interface edit "port1" set Ike-saml-server "saml-entra-id" next end 
```

Configuring SAML on IdP and SP is now complete. The next step is to use SAML configuration inside IPsec configuration. To configure IPsec, see Configuring IPsec IKEv2 on FortiGate on page 2793. 

# Enhancing IPsec security using EMS SN verification

This feature ensures that only licensed FortiClient endpoints can establish an IPsec VPN connection with FortiGate. The FortiGate performs EMS SN verification, and for this feature to work, both the FortiGate and FortiClient endpoints must be connected to the same FortiClient EMS. 

# To enable the EMS SN verification in the CLI:

```txt
config vpn ipsec phase1-interface edit <name> set ems-sn-check {enable | disable} next end 
```

# Command

# Description

set ems-sn-check 

Enable or disable EMS serial number verification. 

# IPsec split DNS

This functionality empowers clients to determine whether DNS traffic should utilize the tunnel’s DNS or the local DNS server for query resolution. This is achieved by letting users specify a list of FQDNs. Only FQDNs that match the specified list are directed to the tunnel for resolution, while all other queries are handled by the local DNS server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e9b945b915497a2ab042b269cd6cc388535bd51fbcf91bbed84949345927e08a.jpg)


The internal-domain-list option is available on IKEv2 phase1 dialup gateways if mode-cfg is enabled. 

# To enable IPsec Split DNS in the CLI:

```txt
config vpn ipsec phase1-interface edit <name> set type dynamic set Ike-version 2 set modecfg enable set dns-mode{manual|auto} set internal-domain-list <domain name> next   
end 
```

# Command

# Description

set internal-domain-list 

One or more internal domain names in quotes separated by spaces. 

Two scenarios need attention: 

1. When there is no split tunnel, or the split tunnel is set to address all, the user must manually select the Enable Local LAN checkbox in the FortiClient by navigating to Advanced Settings $>$ Phase 1. If not, only the FQDN matching the internal-domain-list will be resolved, discarding other DNS queries. However, once this setting is enabled on FortiClient, any non-matching DNS query will be resolved through the local DNS server. 

2. If the dns-mode is set to manual, but the ipv4-dns-server1 is not configured, the VPN tunnel's DNS will default to 0.0.0.0 and all DNS queries will be routed through the local DNS server. 

# Dialup IPsec VPN using custom TCP port

Dialup IPsec VPN traditionally relies on UDP but can now operate over TCP. This enhancement enables VPN traffic from FortiClient to traverse restrictive firewalls that only permit TCP-based traffic. You can configure an IPsec VPN tunnel to exclusively use UDP or TCP, or you can configure the tunnel automatically switch to TCP mode when the firewall blocks UDP. 

In high-latency or congested networks, UDP-based VPN connections may suffer from packet loss or performance degradation. TCP, with its built-in error correction and retransmission mechanisms, enhances the reliability and stability of VPN connections in such environments. 

Dialup IPsec over TCP is particularly advantageous in mobile or dynamic settings such as public WiFi, hotel networks, or cellular data where network conditions and restrictions often vary. This feature ensures more seamless and dependable VPN connectivity across a broader range of scenarios. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c77d97f9a4459c3f0c34cdd8ca363be398e2672454c88a29092125f025de4751.jpg)


The custom TCP port functionality for IPsec is exclusively supported with IKE version 2 (IKEv2), and does not support NPU offloading. 

# Example

In this example, FortiGate is configured as a dialup IPsec server using IKE version 2 (IKEv2) and operating on a custom TCP port (5500). IKEv2 is configured to use EAP for user authentication. The initial setup leverages the VPN wizard to create the dialup IPsec tunnel. After the tunnel is created by the wizard, you use the CLI to customize the IKE settings and enable the use of TCP port 5500. 

On the client side, FortiClient is managed by FortiClient EMS and configured to act as the dialup IPsec client. The client is configured to connect to the FortiGate server over the custom TCP port 5500. This feature requires FortiClient 7.4.1 or later. 

For a detailed description of the steps to configure FortiClient EMS to use the custom TCP port 5500 for IPsec VPN connections, see IPsec VPN over TCP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/a5599a4694799f82e28896f9d33fa02775278a05db588e69768350a39ab526cb.jpg)


# To configure FortiGate as IPsec dialup server using VPN Wizard:

1. Go to VPN > VPN Wizard, and enter the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Tunnel name</td><td>v2_psk-120</td></tr><tr><td>Select a template</td><td>Remote Access</td></tr></table>

2. Click Begin. 

3. Under VPN Tunnel section, enter the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>VPN client type</td><td>FortiClient</td></tr><tr><td>Authentication method</td><td>Pre-shared key</td></tr><tr><td>Pre-shared key</td><td>Enter suitable key</td></tr><tr><td>IKE</td><td>Version 2</td></tr><tr><td>Transport</td><td>Auto
This can be changed to TCP encapsulation in the CLI.</td></tr><tr><td>Use Fortinet encapsulation</td><td>Disable
The Fortinet propriety feature is designed to offload IPsec VPN traffic to Fortinet's NP (Network Processor) ASICs to improve performance.
This command enables or disables encapsulation of ESP (Encapsulating Security Payload) packets within non-standard TCP headers.
· disable: Encapsulates ESP packets using standard TCP headers.
This is the default option.
· enable: Encapsulates ESP packets using non-standard TCP headers.</td></tr><tr><td></td><td>This feature is not supported in the following scenarios:
·When FortiGate is configured as Dialup IPsec VPN server for remote access when using FortiClient as dialup client.
·In multi-vendor environments that use TCP encapsulation for ESP packets.
Make sure that this setting is disabled for these two scenarios to ensure uninterrupted ESP packet flow encapsulated within real TCP headers.</td></tr><tr><td>NAT traversal</td><td>Enable</td></tr><tr><td>Keepalive frequency</td><td>10</td></tr><tr><td>EAP peer identification</td><td>EAP identity request</td></tr><tr><td>User authentication method</td><td>Phase 1 interface
Use dropdown to select user group IPSEC. To configure user groups for authentication, see User groups on page 3203.
(Optional) To use multiple user groups, select Inherit from policy. See Using single or multiple user groups for user authentication on page 2862 for details.</td></tr><tr><td>DNS Server</td><td>Specify</td></tr><tr><td>Server IP</td><td>8.8.8.8</td></tr></table>

VPN Wizard -v2_psk-120 

Settings 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/46aecc0b3b74ea338ea8144143f7ccff956526debfef069742cc9c122653bdaa.jpg)


VPN tunnel 

VPN client type 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f78f2fab1a5b44239c1404e268042c80eabcecf67109259d249f4e7639933c7f.jpg)


Authentication method 

Pre-shared key 

IKE 

Transport ③ 

Use Fortinet encapsulation ③ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4388eaebf6280ce74bd787f306943ff874b9bbd98073deedc6c2fcef85a7b77a.jpg)


Pre-shared key 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ee0e9d3bc8127500b384afee58babaa9662a2117fdf5098706cce369dad5ba5d.jpg)


Version2Version1 Version 1 

UDP UDP 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/09b13c0864895f4d7b7f5d28b037695badf95231a21a32e36bd1fe6f6e154256.jpg)


Signature 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/a4692104844999e4d850be75b2d661feb1f6b5b8fb26c45408abb8aaab6ee154.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/66ef8570386e16d21d169b48bd9557a9c09dba003dee7ce087371cc9613d419a.jpg)


10 10 

NAT traversal 

Keepalive frequency 

EAP peer identification 

User authentication method 

IKEv2 IDi payload 

Phase interface 

IPSEC 

UseSystem DNS 

8.8.8.8 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f3800a9ce3be3feaf160c090c51441b089d64e92abb0b40583879fb9ca25bb87.jpg)


Specify Specify Specify Specify Specify 

4. Click Next. 

5. Under Remote Endpoint section, enter the following: hefollowing: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/410a2365aa009383191a520265ecd5fbb4ad608d809fbb2a6ae4678d47d21cbb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/568945fb9d2af2afa8e1e4dc632fba779ddbd7edc32fc7b3cb041fc1fa3fbe2a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8cb66d121b37032299620bde4f296b55a4c8486c5f5c0fdfd114c891505dfe07.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/08ac52a789f8c95811e6b50715f7968b8c72f8fd1c1c47d31b85b263aa484355.jpg)


VPN Wizard -v2_psk-120 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/810402c526368fd32153d99555a3a31dfc00f9cdc0fce5dac13861e0b3a9f596.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/878775e24f12b1dff94ed4418cc5608adb3e2c46a3cef1107ada27c7bcc7ee11.jpg)



VPN Tunnel


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/96f9db425e62e86460e6a8eca91fc426a83537dcc85a691057b02d54ec162cb3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d452a2423da114231eeffcaa9448975fa32c21d5bd69c63c8b9fb842cb2d7b76.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/932b5027a5ed833e61f5e46075e94c31fae0ab4c028e7bf8bd13cb6c2be7cae7.jpg)


VPN tunnel 

Remote endpoint 

Addresses to assign to connected endpoints 

Subnet for connected endpoints 

FortiClient settings 

Security posture gateway matching ③ 

EMS SN verification 

Save password 

Auto Connect 

Always up (keep alive) 

9.5.6.7-9.5.6.70 

255.255.255.255 

Next 

Cancel 

# 6. Click Next.

7. Under Local FortiGate section, enter the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Incoming interface that binds to tunnel</td><td>wan1 port1</td></tr><tr><td>Create and add interface to Zone</td><td>Enable</td></tr><tr><td>Local interface</td><td>internal (port3)</td></tr><tr><td>Local Address</td><td>internal network</td></tr></table>

VPN Wizard -v2_psk-120 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/0c02dced84e6553eb1332ea248a59568101dc5b7de1d523fb4124bc72aec9eaf.jpg)



Remote Endpoint


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f1d166a4cf4051a5389ac7659e0180d7d54e779e94615774eadeb0d95ff12e62.jpg)



VPN Tunnel


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5887a2febfc8ce1a237b447aa217dde2a71e76b5c833314929d425552380960e.jpg)


VPN tunnel 

Remote endpoint 

Local FortiGate 

Incoming interface that binds to tunnel 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/eb8b183192956745a588ad909f7ce56d43be0539a658de8e25764e3197fde921.jpg)


Create and add interface to zone 

Local interface 

Local Address 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/574c3dba304ea9f6b621135fe53bce8fc94da5ae97516851fa2f892d9ff991ce.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b904584a7e389b51238bdee2567a82993bd1db685d5bc47fc4e178e125e6ddfb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8fb45e3db8107f9b128f3ebe28caba5e656c81a12a6f6ba857cc2eac7a1ea903.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/fd046e7032fe06aff74a01f21b77dbc3a0ad0f6f47cc7457ba1dc7085da147d6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c9c4e21de4b84d0f100413b0991cd0dc18778dcb0406ee6a7c2f76c9240444b3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e89946a322fa9825dae38e8cfa3c3307afe4c353c0251be6c70ec005d6ff8560.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8f225eca7b52e01b03d760ac96ee17d7cf7af88b23122edfecbb7f66db2bfd9c.jpg)


Next 

Cancel 

# 8. Click Next.

9. Under Review section, review the configuration pending configuration by the wizard. 

VPN Wizard -v2_psk-120 

Settings Info 

VPN tunnel 

Remote endpoint 

Local FortiGate 

Review 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/bec2f21255fbf1998ee48bf83fb3dc2db0dc11d1a7ec6e6c72b0a20ad2292c56.jpg)


Thefollowing entries willbe created aspartofthe VPNtunnel. 

# Addresses

Split address group 

v2_psk-120_split 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/bf13580735d9edbcb1b126b94a397261312918b2db67ebc37eae7c29dc75d3ab.jpg)


Address 

D v2_psk-120_range 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e8648a79eed8aa01cdb0b0b3c4dd556b586aca4dcd5b03b294131e2eeaba4c48.jpg)


# Interfaces

VPN IPsec phase1 interface 

v2_psk-120 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c9f78eb5910ae173313962af8095834f316a43225ead231efb42af27828c4330.jpg)


Zone 

vpn_v2_psk-120_zone 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/867299dee92a292df26613a244ebe9df250660d830ee368171e53d4dc6fafa27.jpg)


VPN IPsec Phase2 Interface 

v2_psk-120 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/99318c2fbfaaa0bb2a52571a95a54fed2a554a9c7abb4577172a6c7710e0bf1c.jpg)


# Policies

Remote to local policy 

vpn_v2_psk-120_local_allow 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/62875ff7277f9adbefb369f4c7cc0515351c7f9200095a951a054c533b8c493c.jpg)


Back 

Submit 

Cancel 

# 10. Click Submit.

The tunnel is configured and visible under VPN > VPN Tunnels. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5102937a2153fab4c63892c1f233af586eda1f86aee4e1c18e3fdf5a2e642c76.jpg)


11. Change the transport protocol to TCP encapsulation in the CLI: 

```txt
config vpn ipsec phase1-interface edit "v2_psk-120" set transport tcp next end 
```

# To configure FortiGate as IPsec dialup server using the CLI:

1. Configure a local user: 

```txt
config user local  
edit "ipsec"  
set type password  
setpasswd ***  
next  
end 
```

2. Configure a local user group: 

```txt
config user group edit "IPSEC" set member "ipsec" next end 
```

3. Configure the internal interface and its address group. 

The internal interface connects to the corporate internal network. Traffic from this interface routes out the IPsec VPN tunnel. Creating an address group for the protected network behind this FortiGate causes traffic to this network group to go through the IPsec tunnel. 

```txt
config system interface  
edit "port3"  
set vdom "root"  
set ip 10.100.55.1 255.255.255.0  
set type physical  
set alias "internal"  
next  
end  
config firewall address  
edit "internal network"  
set subnet 10.10.111.0 255.255.255.0  
next  
end  
config firewall addrgrp  
edit "v2_psk-120_split" 
```

```txt
set member "internal network" next end 
```

4. Configure the WAN interface and default route. 

The WAN interface is the interface connected to the ISP and it is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the branch stays unchanged if the WAN IP changes on the HQ. The IPsec tunnel is established over the WAN interface. 

```txt
config system interface  
edit "port1"  
set vdom "root"  
set ip 10.152.35.150 255.255.255.0  
set type physical  
set alias "wan1"  
next  
end  
config router static  
edit 1  
set gateway 10.152.35.151  
set device "port1"  
next  
end 
```

5. Configure IPsec Phase 1 interface: 

```txt
config vpn ipsec phase1-interface edit "v2_psk-120" set type dynamic set interface "port1" set Ike-version 2 set peertype any set net-device disable set modecfg enable set ipv4-dns-server1 8.8.8.8 set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set dhgrp 20 21 set eap enable set eap-identity send-request set authusrgrp "IPSEC" set transport tcp set fortinet-exp disable set ipv4-start-ip 9.5.6.7 set ipv4-end-ip 9.5.6.70 set ipv4-split-include "v2_psk-120_split" set save-password enable set client-auto-negotiate enable set client-keep-alive enable set psksecret \*\*\*\*\*\* next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/240f94ba49e1c4eaeb7d5c1020fa94a80aab24117dbbb9af9a43a033732740b0.jpg)


One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 2862 for details. 

6. Configure IPsec Phase 2 interface: 

```txt
config vpn ipsec phase2-interface edit "v2_psk-120" set phase1name "v2_psk-120" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set dhgrp 20 21 next end 
```

7. Configure firewall policies to allow traffic from IPsec tunnel to internal network: 

```tcl
config firewall policy  
edit 1  
set name "vpn_v2_psk-120_local Allow"  
set srcintf "vpn_v2_psk-120-zone"  
set dstintf "port3"  
set action accept  
set srcaddr "v2_psk-120_range"  
set dstaddr "internal network"  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
end 
```

# To view and modify the TCP port used by IKEv2 using the CLI:

1. On the top-right corner of the FortiGate GUI, click the _> icon to open a CLI console. 

For other methods to connect to CLI, see Connecting to the CLI on page 70. 

2. Enter the following command to see the default TCP IKE port used by FortiGate: 

```txt
show full-configuration system settings | grep IKE-tcp set IKE-tcp-port 443 
```

Notice the setting ike-tcp-port set to 443 by default. 

3. Use the following commands to modify the default TCP port to use a custom port 5500: 

```txt
config system settings set Ike-tcp-port 5500 end 
```

```txt
ike-tcp-port<port> 
```

```txt
Set the TCP port for IKE/IPsec traffic (1 - 65535, default = 443). 
```

When using TCP port 443 for IKE/IPsec traffic, GUI access can be affected for interfaces that are bound to an IPsec tunnel when the GUI admin port is also using port 443. To ensure continued functionality, change either the IKE/IPsec port or the administrative access port. 

# To change the administrative access port:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/9529fa6d85fa3717f8096978af6259d24f0dd2a42f0a997012ed86715dd08d1b.jpg)


```txt
config system global set admin-sport <port> end 
```

```txt
admin-sport <port> Set the administrative access port for HTTPS (1 - 65535, default = 443). 
```

For port conflicts with ZTNA and Agentless VPN, ZTNA and Agentless VPN will take precedence. To avoid any port conflicts with other services, review the FortiOS Ports guide for other incoming ports used on the FortiGate. 

# To verify the VPN connection:

1. Using FortiClient, connect to the IPsec VPN gateway. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b3d4c8995b60f3d6e26d06b3e8b227b18610de5679eaa0c6ad5f6c76da506e1b.jpg)


2. On FortiGate, run diagnose vpn ike gateway list to verify the IPsec VPN tunnel status. Note that addr shows the custom TCP port value, and transport shows TCP: 

```txt
vd: root/0  
name: v2_psk-120_0  
version: 2 
```

```txt
interface: port1 3  
addr: 10.152.35.150:5500 -> 10.152.35.193:54854  
tun_id: 9.5.6.7/::10.0.0.23  
remote_location: 0.0.0.0  
network-id: 0  
transport: TCP  
virtual-interface-addr: 169.254.1.1 -> 169.254.1.1  
created: 592s ago  
eap-user: ipsec  
2FA: no  
peer-id: 120  
peer-id-auth: no  
FortiClient UID: B70BAD123010487E86DB102969115E99  
assigned IPv4 address: 9.5.6.7/255.255.255.255  
nat: me peer  
pending-queue: 0  
PPK: no  
IKE SA: created 1/1 established 1/1 time 80/80/80 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
id/spi: 23 93b6803bdd7cff00/f89d6f9965fbf3a7  
direction: responder  
status: established 592-592s ago = 80ms  
proposal: aes256-sha256  
child: no  
SK_ei: f93108f3f8d9a94e-3e0a78289defb329-4d1ae67365f2cb56-e0d471a57ccb4f8d  
SK_er: 58b37cf4d2e96cb3-cb7e334a48905459-ac8e4ff743c86e5c-630454f2e35b97e6  
SK_ai: fc83b139808121a2-1dd68396d804e28d-bd619c0c4778dbda-9a1eb9e6fdf13808  
SK_ar: edad89ee56bf9ecc-81443426c00c78f5-0574d6b71163a43b-d9ebf04c3ae4b87f  
PPK: no  
message-id sent/recv: 0/124  
QKD: no  
lifetime/rekey: 86400/85537  
DPD sent/recv: 0000000/0000000  
peer-id: 120 
```

3. Run a packet capture using the packet capture tool on FortiGate GUI under Network $>$ Diagnostic tab for wan1(port1) interface with TCP port number 5500. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/87b60d0a89985bbb13d607b7d963d92f33c5ce42bd47a7a1fa65a2b4c69ccbe6.jpg)


For more information, see Using the packet capture tool on page 942. 

4. (Optional) Run the packet capture using the following command: 

diagnose sniffer packet wan1 “port 5500” 4 0 l. 

For more information, see Performing a sniffer trace or packet capture on page 4627. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/dfb903164e204fefea3d1bbcd1dade8f154752ee0a1eb24b4e8beb440f200323.jpg)


Because there is no NP offloading for the RFC compliant version of IPsec over TCP, its performance is lower than standard ESP and ESP over UDP, which fully utilizes NP offloading to accelerate the performance. When picking the transport, it is recommended to configure auto, which allows clients to select the transport automatically, preferring UDP over TCP. 

# IPsec DNS suffix

The DNS suffix enables DNS resolution of network resources using their hostnames, without requiring clients to specify their fully qualified domain names (FQDN). This feature is particularly useful in environments where users access internal resources over VPN connections. By appending a DNS suffix to unqualified domain names (such as hostnames), it enables end systems to generate FQDNs required for DNS resolution. 

When a DNS suffix is configured for an IPsec tunnel, the configuration is pushed to FortiClient during VPN negotiations and is added to the DNS suffix list for the VPN adapter on the endpoint machine. This setting ensures accurate name resolution for unqualified domain names by appending the specified DNS suffix, which is essential for proper DNS resolution. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/2748ff74e64f26291449544c3b095c2bc251edba9456a26e7d8da0ebc2ab7610.jpg)


DNS suffix configuration is natively supported for IKE version 1. Only one DNS suffix is configurable per IPsec tunnel. 

For IKE version 2, DNS suffix is supported when connecting from a Windows FortiClient running 7.4.4 or later. More than one DNS suffix can be configured per IPsec tunnel. 

If we assume that a DNS suffix named example.com is set for an IPsec tunnel, when a VPN client performs DNS query for server1 using only its hostname server1, the end system appends the DNS suffix it to make the FQDN server1.example.com. A DNS query is sent using this FQDN to the DNS servers configured for VPN clients. 

# Split Tunneling:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/850346f506b3f6ce7b7c57a3db43249ed940d9530107a114a5d6b6abab60802c.jpg)


If split tunneling is enabled on the IPsec tunnel, ensure that the address object used for split tunneling includes the IP address of the DNS server used by VPN clients. This ensures that DNS traffic flows correctly through the VPN adapter. Without this configuration, the DNS suffix is not applied, as DNS queries will bypass the VPN adapter. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/1180e2c9b6e21fcfa615d31c1086aade8798828bb522e0dfb8e9b4d6f7aae2fc.jpg)


# Unqualified domains:

The DNS suffix is only appended if VPN clients make DNS queries for unqualified domain names. The DNS suffix is not appended for DNS queries made for FQDNs (such as server1.example.com) or partially qualified domain names (such as server1.example). 

The configuration of a DNS suffix on an IPsec IKEv1 tunnel requires enabling unity-support in the phase 1 configuration of the IPsec tunnel: 

```txt
config vpn ipsec phase1-interface edit <name> set unity-support enable set domain <string> next end 
```

# Command

# Description

unity-support enable 

Enables unity support to allow pushing DNS suffixes to VPN clients. 

domain <string> 

Specify the DNS suffix that is required to be pushed to VPN clients. 

The configuration of a DNS suffix on an IPsec IKEv2 tunnel requires phase 1 to be a dynamic gateway with mode-cfg enabled: 

```txt
config vpn ipsec phase1-interface edit <tunnel_name> set modecfg enable set ike-version 2 set type dynamic set dns-suffix-search example.com next   
end 
```

# Command

# Description

dns-suffix-search <suffix> 

Specify one or more DNS suffixes in quotes separated by spaces. 

# SSL VPN to dial-up VPN migration

FortiOS 7.6.1 and later does not support SSL VPN on some FortiGate models: 

<table><tr><td>FortiGate models</td><td>Supports SSL VPN?</td><td>FortiOS upgrade impact on SSL VPN configuration</td></tr><tr><td>FortiGate models with 2GB of RAM or less</td><td>No</td><td>Deleted during upgrade to FortiOS 7.6.0 or later</td></tr><tr><td>FortiGate models with more than 2GB of RAM</td><td>Yes</td><td>Retained after upgrade to FortiOS 7.6.0 or later</td></tr></table>

See the FortiOS 7.6 Release Notes for information about affected models. 

You may want to use IPsec VPN instead of SSL VPN. Depending on your needs and FortiGate model, you may want to migrate the VPN configuration before or after upgrade to FortiOS 7.6: 

l For information about migrating before upgrade to FortiOS 7.6, see the FortiOS 7.4 SSL VPN to IPsec VPN Migration guide. 

l For information about migrating after upgrade to FortiOS 7.6, see the FortiOS 7.6 SSL VPN to IPsec VPN Migration guide. 

The migration guide covers: 

l Background information, such as a security comparison between SSL VPN and IPsec VPN, the differences between IKEv1 and IKEv2, and information about TLS protocol for tunneling. 

l Design differences between SSL VPN and IPsec VPN to consider, such as authentication methods, user groups, full tunneling versus split tunneling, client address assignments, policy configurations, FortiClient or endpoint configurations, and whether to migrate VPNs before or after FortiOS upgrade. 

l Instructions for configuring IPsec tunnels using the FortiOS IPsec wizard. 

l Instructions for migrating FortiClient endpoint configurations. 

See also SSL VPN tunnel mode to IPsec VPN migration on page 2825. 

# SSL VPN tunnel mode to IPsec VPN migration

In FortiOS 7.6.3 and later, the proprietary SSL VPN tunnel mode is replaced with standards-based IPsec VPN tunnel. Users will be able to configure IPsec to use TCP port 443 for communication. As a result, all existing configurations related to SSL VPN tunnel mode, including associated firewall policies, are not upgraded from previous versions to FortiOS 7.6.3. To get a list of SSL VPN tunnel mode CLI commands that are not supported, see Unsupported SSL VPN tunnel mode commands on page 2840. 

Therefore to ensure uninterrupted remote access, you must manually migrate your SSL VPN tunnel mode configuration to IPsec VPN before upgrading to FortiOS 7.6.3. If your current SSL VPN tunnel mode setup uses TCP port 443 for remote access, IPsec VPN also supports using TCP as its transport that allows IKE negotiation on TCP and encapsulates of ESP packets within TCP header. This configuration uses TCP port 443 by default and is ideal for environments where traditional IPsec traffic on UDP/500 and UDP/4500 is blocked or impeded by ISPs and carrier-grade NAT. Configuring TCP as transport is supported on FortiGate firmware version 7.4.2 and later. See Encapsulate ESP packets within TCP headers. FortiClient is also 

required to be configured to use TCP as transport and is supported in FortiClient version 7.4.1 and later. See IPsec VPN over TCP. 

If you are using SSL VPN web mode, your existing configurations will persist after the upgrade. Thus, SSL VPN web mode remains functional and continues to operate under its new name Agentless VPN, see Agentless VPN on page 3065 for more information. 

FortiGates set up as SSL VPN clients are no longer supported. All existing configurations related to SSL VPN clients, including firewall policies, are not upgraded from previous versions to FortiOS 7.6.3. To configure remote access using IPsec VPN, see FortiGate as dialup client on page 2727. 

This topic includes the following sections: 

l IPsec and SSL VPN comparison on page 2826 

l Migration planning and design considerations on page 2827 

l Migration steps for SSL VPN tunnel mode to IPsec VPN on page 2827 

l Key components comparison on page 2828 

l Examples on page 2830 

l Unsupported SSL VPN tunnel mode commands on page 2840 

l FortiClient XML on page 2842 

# IPsec and SSL VPN comparison

IPsec VPN and SSL VPN tunnel mode each offer distinct advantages, depending on the use case. Some key benefits of IPsec VPN include: 

l Supports both UDP and TCP: IPsec VPN can be configured to work on UDP or TCP or Auto mode as its transport protocols. The Auto mode is a fallback mechanism that automatically switches to IKE negotiation from UDP to TCP if connection attempts using UDP are not successful. 

l Strong security: Uses robust encryption standards to protect data from cyber threats. 

l Efficient performance: Optimized bandwidth usage and low latency improve overall network performance. 

l Seamless integration: Works well with enterprise security policies and authentication mechanisms. 

l Advanced Networking Features: Supports split tunneling, split DNS, traffic shaping, and QoS for better traffic management. 

l Scalability: Suitable for large-scale enterprise deployments with both site-to-site IPsec VPNs and remote access options. 

l Interoperability: Compatible with a wide range of networking devices and operating systems. 

l End-to-End Encryption: Ensures data integrity and confidentiality throughout transmission. 

l Automatic Key Management: Uses protocols like IKEv1, IKEv2 for secure and automated key exchanges. 

l Multi-Factor Authentication (MFA) Support: Enhances security by integrating with strong authentication methods such as LDAP, Radius, SAML, and so on. 

l Resilience: Supports failover and redundancy for high availability and business continuity. 

l Traffic Segmentation: Enables policy-based routing and access controls to restrict and optimize traffic flow. 

l Compliance Readiness: Helps meet security standards and regulatory requirements like GDPR and HIPAA. 

l Device Identity Verification: Uses certificates or pre-shared keys for secure endpoint authentication. 

l Support for Mobile and Remote Users: Efficiently handles varying network conditions, including broadband and cellular connections. 

For more details, see the Migration background section of the SSL VPN to IPsec VPN Migration guide. 

# Migration planning and design considerations

You are strongly advised to plan a detailed migration strategy to transition your SSL VPN tunnel mode configuration to IPsec VPN. Key considerations for a successful migration include: 

1. Assessing current SSL VPN tunnel mode usage and identifying its key configurations on FortiGate. 

2. Ensuring IPsec VPN compatibility with existing authentication methods, routing configurations, and network policies. 

3. Testing the new IPsec VPN configuration before deploying it organization-wide. 

4. Communicating the transition plan to users and providing necessary training on IPsec VPN usage. 

For information about different design considerations when migrating from SSL VPN tunnel mode to IPsec VPN, see Design Considerations. 

# Migration steps for SSL VPN tunnel mode to IPsec VPN

Migrating from SSL VPN tunnel mode to IPsec VPN involves multiple steps, depending on factors such as the migration method (GUI or CLI), whether the FortiGate is managed by FortiManager, and the specific FortiOS version in use. Follow the steps below for a smooth transition: 

1. Back up existing configuration. 

Before making any changes, back up the current SSL VPN tunnel mode configuration to prevent data loss and facilitate rollback if needed. See Backing up and restoring configurations from the GUI on page 3952. 

2. Convert FortiGate and FortiClient configurations in their existing versions. 

The SSL VPN tunnel mode configuration can be converted to IPsec VPN using either the GUI, CLI, or FortiConverter service. 

a. Migrating FortiGate and FortiClient using GUI: 

i. For FortiGate devices running FortiOS 7.4.4 and planned for an upgrade to FortiOS 7.6.3, migration to IPsec VPN is required before upgrading. For detailed steps, see the FortiOS 7.4 SSL VPN to IPsec VPN Migration guide. 

ii. For FortiGate devices running FortiOS 7.6.0, 7.6.1, or 7.6.2 and planned for an upgrade to FortiOS 7.6.3, migration to IPsec VPN is also required before upgrading. For detailed steps, see the FortiOS 7.6 SSL VPN to IPsec VPN Migration guide. 

iii. For FortiClient endpoint configuration migration, see FortiClient endpoint configuration migration. 

b. Migrating FortiGate using CLI and FortiClient using XML configuration: 

i. For CLI-based migration of FortiGate and XML-based configuration migration for FortiClient, see Examples on page 2830. 

c. Use the FortiConverter service to perform the conversion. 

3. Enable IPsec VPN alongside SSL VPN during transition. 

a. Apply the converted IPsec VPN configuration to the current FortiOS version, and configure the IPsec VPN profile in FortiClient EMS. 

b. Deploy the IPsec VPN profile from FortiClient EMS to endpoints. 

4. Verify IPsec VPN functionality. 

Test the IPsec VPN connection between FortiClient and FortiGate to confirm successful migration and ensure reliable IPsec VPN connectivity. 

5. Upgrade steps for FortiGate managed by FortiManager. 

If FortiGate is managed by FortiManager, follow these steps to ensure compatibility and centralized management after completing the IPsec VPN migration on one of the FortiGate devices: 

a. Upgrade FortiManager to version 7.6.3 before upgrading FortiOS to maintain compatibility. 

b. Re-import the new FortiGate configuration to FortiManager 7.6.3 to ensure centralized management consistency. 

c. Use FortiManager to upgrade FortiOS to version 7.6.3. 

d. Re-validate the IPsec VPN configuration after upgrade to confirm full functionality. 

6. Upgrade steps for standalone FortiGate. 

For unmanaged or standalone FortiGate devices: 

a. Upgrade the FortiGate to FortiOS 7.6.3 after completing the IPsec VPN migration. The unsupported SSL VPN tunnel mode configuration is automatically removed after upgrade. For a list of unsupported CLI commands, see Unsupported SSL VPN tunnel mode commands on page 2840. 

b. After upgrade, re-validate the IPsec VPN configuration to ensure IPsec VPN’s functionality. 

7. Enforce IPsec VPN and disable SSL VPN on FortiClient EMS. 

After verifying that IPsec VPN is functioning correctly, update the FortiClient EMS VPN profile: 

a. Remove SSL VPN tunnel mode configurations. 

b. Enforce IPsec VPN usage across all managed endpoints to complete the transition. 

# Key components comparison

This section aims to help you understand how your existing SSL VPN tunnel CLI setup maps to an IPsec VPN CLI setup. By understanding these mappings, you can effectively convert your SSL VPN tunnel configuration to IPsec VPN while maintaining equivalent functionality and security. 

# Key configuration components of SSL VPN tunnel mode on FortiOS

SSL VPN configuration on FortiOS consists of several key elements, each defined by specific CLI settings. The following sections outline these components and their respective configuration commands: 

<table><tr><td>SSL VPN configuration</td><td>Configured under</td><td>Function/Purpose</td><td>CLI reference</td></tr><tr><td>SSL VPN portal</td><td>#config vpn ssl web portal</td><td>Defines portal settings such as user access permissions, bookmarks, and tunnel mode and web mode configurations.</td><td>For FortiOS 7.6.2, see config vpn ssl web portal.</td></tr><tr><td>SSL VPN portal</td><td>#config vpn ssl settings</td><td>Specifies global SSL VPN settings, including listening ports, encryption methods, authentication parameters, and routing options.</td><td>For FortiOS 7.6.2, see config vpn ssl settings.</td></tr><tr><td>Firewall policies</td><td>#config firewall policy</td><td>Defines firewall policies that regulate SSL VPN traffic by specifying source/destination, allowed services, and security rules. The SSL-VPN tunnel interface (ssl.root) is used in the Incoming or Outgoing interface fields.</td><td>For FortiOS 7.6.2, see config firewall policy.</td></tr></table>

# Key configuration components of IPsec VPN tunnel mode on FortiOS

IPsec VPN setup consists of multiple configuration elements, including Phase 1 and Phase 2 settings that establish and maintain the tunnel, as well as firewall policies that control traffic flow. Depending on your use cases, you can configure multiple SSL VPN web portals, each tailored to specific user groups or access requirements. For each SSL VPN web portal, you might also need one or more corresponding IPsec Phase 1 and Phase 2 tunnel configurations to support your current use cases. 

Following is an overview of key configurations of IPsec VPN: 

<table><tr><td>IPsec VPN configuration</td><td>Configured under</td><td>Function/Purpose</td><td>CLI reference</td></tr><tr><td>IPsec Phase 1</td><td>#config vpn ipsec phase1-interface</td><td>Defines phase 1 settings for IPsec VPN tunnels, including authentication, encryption, and key exchange parameters.</td><td>For FortiOS 7.6.2, see config vpn ipsec phase1-interface.</td></tr><tr><td>IPsec Phase 2</td><td>#config vpn ipphase2-interface</td><td>Specifies phase 2 settings for IPsec VPN, including security proposals and traffic selectors.</td><td>For FortiOS 7.6.2, see config vpn ipphase2-interface.</td></tr><tr><td>Firewall policies</td><td>#config firewall policy</td><td>Defines firewall policies that regulate IPsec VPN traffic by specifying source/destination, allowed services, and security rules. The IPsec VPN tunnel interface is used in the Incoming or Outgoing interface fields.</td><td>For FortiOS 7.6.2, see config firewall policy.</td></tr></table>

# Examples

You can convert the SSL VPN tunnel mode settings to IPsec using CLI/XML on FortiGate and FortiClient EMS. Use the following examples to understand your current SSL VPN tunnel mode configuration and its equivalent IPsec VPN configuration after conversion. The XML configuration for SSL VPN tunnel mode to IPsec VPN remains same in both examples. 

The configurations provided in these examples are for demonstration purposes only. Customers must evaluate their own environments and, with the help of these example configurations, develop an IPsec equivalent setup suitable for their transition. It is essential to test and validate the configurations before applying them to production environments. 

# Topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b39e47032a740008684879a641c1a2be239c3f99957e9e8968240c3df7338583.jpg)


# Example 1

Corp1 uses the following SSL VPN tunnel mode configuration. This configuration enables remote users to securely connect to corporate network using SSL VPN tunnel mode configuration. It enforces full tunnel mode, meaning all user traffic is routed through the VPN tunnel without split tunneling. In addition, features such as auto-connect, keep alive, and save password are enabled. 

The following network setup is in use: 

l WAN Interface (listening for SSL VPN connections on port 443): wan1 

l LAN Interface: port1 

l IP address assigned to VPN users: REMOTE-CLIENT-ADDRESS-RANGE 

l User group for user authentication: vpn-user-group 

l Address object for LAN: Local-LAN 

l Other features: auto-connect, keep alive, save password. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/fac68bb5420453c1b4c09d2622aa7be101f165f5cc5515d3e74ee3f0334c3358.jpg)


If your SSL VPN configuration assigns IP addresses to remote clients from multiple IP ranges, you can achieve similar behavior with IPsec VPN using mode config. IPsec mode config supports assigning client IP addresses from multiple IP ranges by referencing an address group that contains the desired IP range objects. During IKE negotiation, the FortiGate dynamically allocates an available IP address from the specified address group to the connecting IPsec client. 

# CLI configuration for SSL VPN on FortiGate:

# 1. SSL VPN web portal:

```txt
config vpn ssl web portal  
edit "full-access"  
set tunnel-mode disable  
set web-mode disable  
next  
edit "my-full-tunnel-portal"  
set tunnel-mode enable  
set auto-connect enable  
set keep-alive enable  
set save-password enable  
set ip-pools "REMOTE-C CLIENT-ADDRESS-RANGE"  
set split-tunneling disable  
next  
end 
```

# 2. SSL VPN settings:

```ruby
config vpn ssl settings
set banned-cipher SHA1 SHA256 SHA384
set servercert "SSL_certIFICATE"
set tunnel-ip-pools "REMOTE-CLIENT-ADDRESS-RANGE"
set port 443
set source-interface "wan1"
set source-address "all"
set default-portal "full-access"
config authentication-rule
edit 1
    set groups "vpn-user-group"
    set portal "my-full-tunnel-portal"
    next
end
end 
```

# 3. SSL VPN firewall policy:

```tcl
config firewall policy  
edit 1  
set name "SSL VPN to LAN"  
set srcintf "ssl.root"  
set dstintf "port1" 
```

```txt
set srcaddr "REMOTE-CLIENT-ADDRESS-RANGE"  
set dstaddr "Local-LAN"  
set schedule "always"  
set service "ALL"  
set groups "vpn-user-group"  
next  
edit 2  
set name "SSL VPN to Internet"  
set srcintf "ssl.root"  
set dstintf "wan1"  
set srcaddr "REMOTE-CLIENT-ADDRESS-RANGE"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set groups "vpn-user-group"  
set nat enable  
next  
end 
```

# XML configuration for SSL VPN on FortiClient EMS

To view the XML configuration on FortiClient EMS for SSL VPN configuration, see the XML configuration for SSL VPN on page 2842 section in FortiClient XML on page 2842. 

# CLI configuration for IPsec VPN on FortiGate

The following configuration provides an equivalent setup to the existing SSL VPN configuration, enabling a seamless migration to IPsec VPN while maintaining secure remote access. 

Using set transport tcp for TCP mode ensures VPN traffic can pass through restrictive firewalls that block UDP traffic but allow TCP, such as port 443 (HTTPS). You can specify a custom port to avoid conflict with the management port on the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/faf10ddf1da2b568f6dd5be5484484916f6f03c465b7917e8fd11d045b3d3014.jpg)


IPsec VPN can be configured to use either pre-shared key (PSK) or certificate-based authentication for peer identity authentication. This deployment example uses PSK for simplicity and ease of configuration. When using certificate-based authentication, administrators must configure a certificate authority (CA), issue certificates to all FortiClient endpoints, and ensure the FortiGate is properly configured to validate client certificates during IKE negotiation. For more information about certificate-based authentication, see Dialup IPsec VPN with certificate authentication on page 2779. 

1. IPsec Phase 1 settings: 

```txt
config vpn ipsec phase1-interface edit "my-full-tunnel" set type dynamic set interface "wan1" set ike-version 2 set peertype any 
```

```txt
set net-device disable  
set modecfg enable  
set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384  
chacha20poly1305-prfsha256  
set eap enable  
set eap-identity send-request  
set authusrgrp "vpn-user-group"  
set network-overlay enable  
set network-id 1  
set transport tcp  
set assign-ip-from name  
set ipv4-name "REMOTE-CENTER-ADDRESS-RANGE"  
set save-password enable  
set client-auto-negotiate enable  
set client-keep-alive enable  
set psksecret ***  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/20cb014dca94794286ad34168aa0b572269ccd41ba4e31ae16852fb70f552e07.jpg)


In IKE version 2, FortiGate utilizes Network ID as unique identifiers to distinguish between multiple dialup tunnels configured on the same WAN interface. During the IPsec negotiation process, FortiClient transmits its configured Network ID, which FortiGate matches against its defined Network IDs to identify the appropriate tunnel. The Network ID configured on FortiClient must align with the corresponding Network ID set on FortiGate to successfully establish an IPsec tunnel. 

2. IPsec Phase 2 settings: 

```txt
config vpn ipsec phase2-interface edit "my-full-tunnel" set phase1name "my-full-tunnel" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

3. Default port number when TCP is used as transport: 

```txt
config system settings set Ike-tcp-port 443 end 
```

4. SSL VPN firewall policy: 

```tcl
config firewall policy  
edit 1  
set name "IPsec VPN to LAN"  
set srcintf "my-full-tunnel"  
set dstintf "port1"  
set action accept 
```

```txt
set srcaddr "REMOTE-CLIENT-ADDRESS-RANGE"  
set dstaddr "Local-LAN"  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set name "IPsec VPN to WAN"  
set srcintf "my-full-tunnel"  
set dstintf "wan1"  
set action accept  
set srcaddr "REMOTE-CLIENT-ADDRESS-RANGE"  
set dstaddr "Local-LAN"  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
end 
```

# XML configuration for IPsec VPN on FortiClient EMS

To view the XML configuration on FortiClient EMS for IPsec VPN configuration, see the XML configuration for IPsec VPN on page 2845 section in FortiClient XML on page 2842. 

# Example 2

Corp2 uses the following SSL VPN tunnel mode configuration. The company has different types of users. Based on their specific requirements, users are assigned different SSL VPN portals, each offering distinct connectivity and security settings. 

l dhcpra: The dhcpra portal enforces full tunneling, ensuring that all internet traffic from VPN users is routed through the FortiGate firewall. VPN users obtain an IP address dynamically from an external DHCP server, with FortiGate acting as a DHCP relay agent to facilitate it. In addition, features such as auto-connect, keep alive and save password enabled. 

l split-dns: The split-dns portal is designed for users who need access to specific corporate networks while allowing direct internet access for non-corporate traffic. VPN users are assigned custom DNS servers for their DNS queries. Certain domains are routed to internal DNS servers using split DNS feature. In addition, features such as auto-connect, keep alive and save password enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/aa0bb4e3c54dab283e76b657b35b2f129fb6c0fa89bf5d657516878398ee58d7.jpg)


If your SSL VPN configuration assigns IP addresses to remote clients from multiple IP ranges, you can achieve similar behavior with IPsec VPN using mode config. IPsec mode config supports assigning client IP addresses from multiple IP ranges by referencing an address group that contains the desired IP range objects. During IKE negotiation, the FortiGate dynamically allocates an available IP address from the specified address group to the connecting IPsec client. 

# CLI configuration for SSL VPN on FortiGate

# 1. SSL VPN web portal:

```txt
config vpn ssl web portal  
edit "full-access"  
set tunnel-mode disable  
set web-mode disable  
next  
edit "dhcpra"  
set tunnel-mode enable  
set ip-mode dhcp  
set client-auto-negotiate enable  
set keep-alive enable  
set save-password enable  
set split-tunneling disable  
set dhcp-ra-giaddr 10.1.1.1  
next  
edit "split-dns"  
set tunnel-mode enable  
set client-auto-negotiate enable  
set keep-alive enable  
set save-password enable  
set dns-server1 10.10.10.8  
set dns-server2 10.10.10.9  
set split-tunneling enable  
config split-dns  
edit 1  
    set domains "domain1.com"  
    set dns-server1 10.10.10.10  
    next  
end  
next 
```

# 2. SSL VPN settings:

```tcl
config vpn ssl settings  
set banned-cipher SHA1 SHA256 SHA384  
set servercert "SSL_Certificate"  
set tunnel-ip-pools "REMOTE-CLIENT-ADDRESS-RANGE"  
set dns-server1 172.17.254.148  
set dns-server2 172.17.254.151  
set port 443  
set source-interface "wan1"  
set source-address "all"  
set source-address6 "all"  
set default-portal "full-access"  
config authentication-rule  
edit 1  
    set group "group-dhcpra"  
    set portal "dhcpra"  
    next 
```

```txt
edit 2 set groups "group-split-dns" set portal "split-dns" next end end 
```

3. SSL VPN firewall policy: 

```txt
config firewall policy  
edit 1  
set name"SSL VPN to LAN"  
set srcintf"ssl.root"  
set dstintf"port1"  
set srcaddr "all"  
set dstaddr "all"  
set schedule"always"  
set service"ALL"  
set groups"group-dhcpra" "group-split-dns"  
next  
edit 2  
set name"SSL-VPN to Internet"  
set srcintf"ssl.root"  
set dstintf"wan1"  
set srcaddr "all"  
set dstaddr "all"  
set schedule"always"  
set service"ALL"  
set nat enable  
set groups"group-dhcpra" "group-split-dns"  
next  
end 
```

# XML configuration for SSL VPN on FortiClient EMS

To view the XML configuration on FortiClient EMS for SSL VPN configuration, see the XML configuration for SSL VPN on page 2842 section in FortiClient XML on page 2842. 

# CLI configuration for IPsec VPN on FortiGate

Since IPsec VPN does not support portals, you may be required to configure separate IPsec VPN tunnels to accommodate the various use cases your current SSL VPN tunnel mode web portals support. Each IPsec VPN tunnel should be configured based on the specific security, authentication, and routing requirements of the associated SSL VPN portal. 

Using set transport tcp for TCP mode ensures VPN traffic can pass through restrictive firewalls that block UDP traffic but allow TCP, such as port 443 (HTTPS). You can specify a custom port to avoid conflict with the management port on the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/421c833a79dd6dcfb183d7809c107b2c4cfa94d9cb06396a39905a5d5c3a50a2.jpg)


IPsec VPN can be configured to use either pre-shared key (PSK) or certificate-based authentication for peer identity authentication. This deployment example uses PSK for simplicity and ease of configuration. When using certificate-based authentication, administrators must configure a certificate authority (CA), issue certificates to all FortiClient endpoints, and ensure the FortiGate is properly configured to validate client certificates during IKE negotiation. For more information about certificate-based authentication, see Dialup IPsec VPN with certificate authentication on page 2779. 


1. IPsec Phase 1 settings:


```txt
config vpn ipsec phase1-interface edit "dhcpra" set type dynamic set interface "wan1" set Ike-version 2 set peertype any set net-device disable set modecfg enable set ipv4-dns-server1 172.17.254.148 set ipv4-dns-server2 172.17.254.151 set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set eax enable set eax-identity send-request set authusrgrp "group-dhcpra" set network-overlay enable set network-id 2 set transport tcp set psksecret \*\*\*\* set save-password enable set client-auto-negotiate enable set client-keep-alive enable next edit "split-dns" set type dynamic set interface "wan1" set Ike-version 2 set authmethod psk set peertype any set net-device disable set modecfg enable set ipv4-dns-server1 10.10.10.8 set ipv4-dns-server2 10.10.10.9 set ipv4-dns-server3 10.10.10.10 set internal-domain-list "domain1.com" set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set eax enable set eax-identity send-request set authusrgrp "group-split-dns" 
```

```txt
set network-overlay enable  
set network-id 3  
set transport tcp  
set psksecret ***  
set assign-ip-from name  
set ipv4-split-include "Local-LAN"  
set ipv4-name "REMOTE-C CLIENT-ADDRESS-RANGE"  
set save-password enable  
set client-auto-negotiate enable  
set client-keep-alive enable  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8c6fd07e9498e404343cf952fc310dc5f968ae13f133df9e5c85eb326d857b1e.jpg)


SSL VPN in tunnel mode supports the configuration of both split DNS and DNS suffix. For dialup IPsec tunnels, the availability of these features depends on the IKE version in use. 

l IKE version 1: Supports DNS suffix configuration but requires enabling unitysupport in the Phase 1 configuration. See IPsec DNS suffix on page 2823. 

l IKE version 2: Supports split DNS. See IPsec split DNS on page 2811. 

When configuring your environment, consider reviewing the existing SSL VPN settings to determine the most suitable IKE version for your requirements. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/87afb3201d3069d143d9bb3e5d6150de9bbd892489b406186b53029e9235047f.jpg)


In IKE version 2, FortiGate utilizes Network ID as unique identifier to distinguish between multiple dialup tunnels configured on the same WAN interface. During the IPsec negotiation process, FortiClient transmits its configured Network ID, which FortiGate matches against its defined Network IDs to identify the appropriate tunnel. The Network ID configured on FortiClient must align with the corresponding Network ID set on FortiGate to successfully establish an IPsec tunnel. 

# 2. IPsec Phase 2 configuration:

```txt
config vpn_ipsec phase2-interface edit "split-dns" set phase1name "split-dns" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next edit "dhcpra" set phase1name "dhcpra" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set dhcp-ipsec enable next end 
```

# 3. IPsec tunnel interface configuration for DHCP relay:

```txt
config system interface edit "dhcpra" set vdom "root" set dhcp-relay-service enable set type tunnel set snmp-index 9 set dhcp-relay-ip "10.1.1.1" set dhcp-relay-type ipsec set interface "wan1" next end 
```

4. Default port number when TCP is used as transport: 

```txt
config system settings set ike-tcp-port 443 end 
```

5. Firewall policy configuration: 

```txt
config firewall policy  
edit1 set name"IPsec to LAN" set srcintf "split-dns" "dhcpra" set dstintf "port1" set action accept set srcaddr "all" set dstaddr "all" set schedule"always" set service "ALL" next edit2 set name "IPsec to Internet" set srcintf "split-dns" "dhcpra" set dstintf "wan1" set action accept set srcaddr "all" set dstaddr "all" set schedule"always" set service "ALL" set nat enable next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/11c3af14469d73e240dc93d1924ddd1ed8c70db4abc19ab3e4cb4cf75db5dbc4.jpg)


The configured user group, <group-name>, must be either configured inside the IPsec Phase 1 setting, set authusrgrp <group-name>, or in the firewall policy, set groups <group-name>, to allow the traffic to flow through the IPsec tunnel. If the user group is configured in both IPsec Phase 1 and firewall policy, the traffic does not flow through the IPsec tunnel. In the example discussed, the user group is configured it in the IPsec tunnel. 

# XML configuration for IPsec VPN on FortiClient EMS

To view the XML configuration on FortiClient EMS for IPsec VPN configuration, see the XML configuration for IPsec VPN on page 2845 section in FortiClient XML on page 2842. 

# Unsupported SSL VPN tunnel mode commands

After upgrade to FortiOS 7.6.3, the following configuration commands for SSL VPN tunnel mode are no longer supported or configurable. These configurations will be lost once upgraded to FortiOS 7.6.3. Administrators should migrate their SSL VPN tunnel-related configuration to IPsec VPN accordingly to avoid remote access issues in FortiOS 7.6.3 or later. 

l SSL VPN settings: 

The commands under config vpn ssl settings related to tunnel mode. 

```txt
config vpn ssl settings
set dtls-hello-timeout
set dtls-heartbeat-idle-timeout
set dtls-heartbeat-interval
set dtls-heartbeat-fail-count
set tunnel-ip-pools
set tunnel-ipv6-pools
set dns-server1
set dns-server2
set wins-server1
set wins-server2
set ipv6-dns-server1
set ipv6-dns-server2
set ipv6-wins-server1
set ipv6-wins-server2
set dtls-tunnel
set dtls-max proto-ver
set dtls-min-proto-ver
set tunnel-connect-without-reauth
set tunnel-user-session-timeout
set tunnel-addr-assigned-method
set ztna-trusted-client 
```

l SSL VPN web portal: 

The following commands under config vpn ssl web portal are no longer available: 

```txt
config vpn ssl web portal  
set tunnel-mode  
set ip-mode  
set auto-connect  
set keep-alive  
set save-password  
set ip-pools  
set split-tunneling  
set split-tunneling-routing-negative 
```

```tcl
set split-tunneling-routing-address  
set dns-server1  
set dns-server2  
set wins-server1  
set wins-server2  
set ipv6-tunnel-mode  
set ipv6-pools  
set ipv6-split-tunneling  
set ipv6-split-tunneling-routing-negate  
set ipv6-split-tunneling-routing-address  
set ipv6-dns-server1  
set ipv6-dns-server2  
set ipv6-wins-server1  
set ipv6-wins-server2  
set client-src-range  
set host-check  
set mac-addr-check  
set os-check  
end 
```

l Host check software configuration: 

```txt
config vpn ssl web host-check-software end 
```

l Host check software configuration: 

The system-wide option to enable or disable SN checks for SSL VPN tunnel connections is no longer configurable: 

```txt
config system global set vpn-ems-sn-check end 
```

After upgrade to FortiOS 7.6.3, the following configuration commands for SSL VPN Client are no longer supported or configurable. These configurations will be lost once upgraded to FortiOS 7.6.3. Administrators should migrate their SSL VPN client-related configuration to IPsec VPN accordingly to avoid remote access issues in FortiOS 7.6.3 or later. 

l SSL VPN Client configuration 

```txt
config vpn ssl client end 
```

l All references to interfaces configured under config system interface with their type set as SSL (that is, set type ssl), including: 

l Interface definitions under config system interface 

l Link monitors referencing SSL interfaces 

l Zone configurations containing SSL interfaces 

l Firewall policies involving SSL interfaces 

# FortiClient XML

To understand the various XML settings available in FortiClient EMS for SSL VPN and IPsec configuration, refer to the XML Reference Guide version that matches your FortiClient EMS version. For example, for FortiClient EMS 7.4.2, refer the FortiClient 7.4.2 XML Reference Guide. 

# XML configuration for SSL VPN

The following XML configuration on FortiClient EMS demonstrates the SSL VPN settings used for Example 1 on page 2830 and Example 2 on page 2834: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/2a19631974691e65823b02246542aa4f03dee309abb0119ee921597f53820ea6.jpg)


The Network ID setting cannot be configured on unmanaged or standalone FortiClient. For managed FortiClient, configuration of the Network ID is supported through FortiClient EMS starting with versions 7.2.6 and later or 7.4.1 and later. 

Only FortiClient version 7.4.1 or later can be configured to use TCP as transport. See IPsec VPN over TCP. 

Ensure that both the EMS server and FortiClient endpoints are running compatible versions to apply and enforce this setting, see EMS compatibility chart. 

```xml
<fortclient_configuration>
    <vpn>
        <options>
            <on_os_start_connect_haspriority>0</on_os_start_connect_haspriority>
            <allow_personnel vpn>0</allow_personnel vpn>
            <on_os_start_connect />
            <disable_connect_disconnect>0</disable_connect_disconnect>
            <keep RUNNING_max_tries>0</keep RUNNING_max_tries>
            <show_negotiation_wnd>0</show_negotiation_wnd>
            <autoconnect_only_when_offset>0</autoconnect_only_when_offset>
            <autoconnect_on_install>0</autoconnect_on_install>
            <minimize_window_on_connect>1</minimize_window_on_connect>
            <secure_remote_access>0</secure_remote_access>
            <certs Require_keysspec>0</certs Require_keyspec>
            <autoconnect_tunnel>sslvpn</autoconnect_tunnel>
            <current_connection_type>ssl</current_connection_type>
            <use_windows_Credentials>0</use_windows_Credentials>
            <suppress vpn_NOTIFICATION>0</suppress vpn_NOTIFICATION>
            <show vpn_before_logon>0</show vpn_before_logon>
            <uselegacy vpn_before_logon>0</uselegacy vpn_before_logon>
            <current_connection_name>sslvpn</current_connection_name>
            <disable internet_check>1</disableinternet_check>
        </options>
        <lockdown>
            <max Attempts>3</max Attempts>
            <grace_period>120</grace_period>
            <exceptions>
                <apps />
                <ips />
                <domains />
                <icdb Domains/> 
```

```xml
</exception>   
<enabled>0</enabled>   
</lockdown>   
<ipsecvpn>   
<connections/>   
<options>   
<check_for_cert_private_key>0</check_for_cert_private_key>   
<usesmcardcert>1</usesmcardcert>   
<uselocalcert>0</uselocalcert>   
<no_dnsregistration>0</no_dnsregistration>   
<usewincert>1</usewincert>   
<use_win_current_user_cert>1</use_win_current_user_cert>   
<enable_udp_checksum>0</enable_udp_checksum>   
<disallow INVALID_SERVER_certificates>0</disallow_INVALID_SERVER_certificates>   
<disable_default-route>0</disable_default-route>   
<block_ipv6>1</block_ipv6>   
<beep_if_error>0</beep_if_error>   
<enhanced_key_usage_mandatory>0</enhanced_key_usage_mandatory>   
<use_win_local_computer_cert>1</use_win_local_computer_cert>   
<show_auth_cert_only>0</show_auth_cert_only>   
<enabled>0</enabled>   
</options>   
</ipsecvpn>   
<enabled>1</enabled>   
<sllvpn>   
<connections>   
<connection>   
{name}sllvpn</name>   
<uid>434A9FE6-7CC5-48C2-83E9-F264B15F076C</uid>   
<machine>0</machine>   
<keepRunning>0</keepRunning>   
<username/>   
<password/>   
<certificate/>   
<pkcs11_lib/>   
<prompt_certificat>0</prompt_certificat>   
<prompt username>1</prompt username>   
<Fgt>1</fgt>   
<disclaimer msg/>   
<sso-enabled>0</sso-enabled>   
<keep_fqdn_resolution_consistency>0</keep_fqdn_resolution_consistency>   
<use_external-browser>0</use_external-browser>   
<azure_auto_login>   
<enabled>0</enabled>   
<azure_app>   
<tenant_name/>   
<client_id/>   
</azure_app>   
</azure_auto_login>   
-single_user_mode>0</single_user_mode>   
<ui> <show Remember_password>1</showRemember_password> 
```

```xml
<show_alwaysup>1</show_alwaysup>
<show_autocomnect>1</show_autocomnect>
<save_username>1</save_username>
</ui>
<warn invalid_server_certificate>1</warn invalid_server_certificate>
<allow_STANDARD_user_use_system_cert>0</allow_STANDARD_user_use_system_d
<redundant_sort_method>0</redundant_sort_method>
<RedundantSortMethod>0</RedundantSortMethod>
<tags>
    <allowed />
    <prohibited />
</tags>
<host_check_failwarning />
<android_cert_path />
<android_cert_source>filesystem</android_cert_source>
<no_vnic dns_server>0</no_vnic dns_server>
< dual_stack>0</dual_stack>
<server>192.0.2.1:443</server>
<on_connect>
    <script>
        <os>windows</os>
        <script />
    </script>
    <script>
        <os>MacOSX</os>
        <script />
    </script>
    <script>
        <os>linux</os>
        <script />
    </script>
</on_connect>
<onDisconnect>
    <script>
        <os>windows</os>
        <script />
    </script>
    <script>
        <os>MacOSX</os>
        <script />
    </script>
    <script>
        <os>linux</os>
        <script />
    </script>
</onDisconnect>
<traffic_control>
    <enabled>0</enabled>
    <mode>1</mode>
</traffic_control>
</connection>
</connections> 
```

```xml
<options> <preferred_dtls_tunnel>0</preferred_dtls_tunnel> <prefer_SSLvpn_dns>1</prefer_SSLvpn_dns> <negative_split_tunnel_metric/> <no_dnsregistration>0</no_dnsregistration> <disallow INVALID_server_certificate>0</disallow_INVALID_server_certificate> <dnscache服务能力_control>0</dnscache服务能力_control> <block_ipv6>1</block_ipv6> <use[gui_saml.auth>0</use[gui_saml.auth> <warn_INVALID_server_certificate>1</warn_INVALID_server_certificate> <show_auth_cert_only>0</show_auth_cert_only> <enabled>1</enabled> </options> </sslvpn> </vpn> <endpoint_control> <ui> <display vpn>1</display vpn> </ui> </endpoint_control> </fortclient_configuration>
```

# XML configuration for IPsec VPN

The following XML configuration on FortiClient EMS demonstrates the VPN settings for Example 1 and Example 2. However, the value for the <networkid> XML tag will vary based on the network ID specified in the corresponding IPsec configuration. 

```xml
<fortclient_configuration>
    <vpn>
        <options>
            <on_os_start_connect_haspriority>0</on_os_start_connect_haspriority>
            <allow_personaletvpns>0</allow_personaletvpns>
            <on_os_start_connect />
            <disable_connect_disconnect>0</disable_connect_disconnect>
            <keepRunningmax_tries>0</keepRunningmax_tries>
            <show_negotiation_wnd>0</show_negotiation_wnd>
            <autoconnect_only_when_offset>0</autoconnect_only_when_offset>
            <autoconnect_on_install>0</autoconnect_on_install>
            <minimize_window_on_connect>1</minimize_window_on_connect>
            <secure_remote_access>0</secure_remote_access>
            <certs Require_keysspec>0</certs Require_keysspec>
            <autoconnect_tunnel>ipsec</autoconnect_tunnel>
            <current_connection_type>ipsec</current_connection_type>
            <use_windowscredentials>0</use_windowscredentials>
            <suppressvpnNotification>0</suppressvpnNotification>
            <show vpn_before_logon>0</show vpn_before_logon>
            <uselegacy vpn_before_logon>0</uselegacy vpn_before_logon>
            <current_connection_name>ipsec</current_connection_name>
            <disable internet_check>1</disable_intemet_check>
        </options>
        <lockdown> 
```

```xml
<max Attempts>3</max Attempts> <grace_period>120</grace_period> <exceptions> <apps/> <ips/> <domains/> <icdb/domains/> </exceptions> <enabled>0</enabled> </lockdown> <ipsecvpn> <connections> <connection> <name>ipsec</name> <uid>A47A1B4A-01C4-4E19-9A21-3981067058B5</uid> <machine>0</machine> <keep RUNNING>0</keep RUNNING> <disclaimer msg/> <single_user_mode>0</single_user_mode> <type>manual</type> <ui> <show Remember password>1</show Remember password> <show_alwaysup>1</show_alwaysup> <show_autocnect>1</show_autocnect> <show_passwd>0</show_passwd> <save username>0</save username> </ui> <redundant_sort_method>0</redundant_sort_method> <tags> <allowed/> <prohibited/> </tags> <host_check_failwarning/> <ike_settings> <server>192.0.2.1</server> <authentication_method>Preshared Key</authentication_method> <transport_mode>1</transport_mode> <tcp_port>443</tcp_port> <udp_port>500</udp_port> <fgt>1</fgt> <prompt_certificat>1</prompt_certificat> <xauth> <use_otp>0</use_otp> <enabled>1</enabled> <prompt_username>1</prompt_username> </xauth> <version>2</version> <mode>aggressive</mode> <key_lif e>86400</key_lif e> <localid/> <implied_SPDO>0</implied_SPDO> <implied_SPDO_timeout>0</implied_SPDO_timeout> 
```

```xml
<nat_traversal>1</nat_traversal> <natalive_freq>5</natalive_freq> <enable_local_lan>0</enable_local_lan> <enable_ike Fragmentation>0</enable_ike Fragmentation> <mode_config>1</mode_config> <dpd>1</dpd> <run_fcauth_system>0</run_fcauth_system> <sso-enabled>0</sso-enabled> <ike_saml_port>443</ike_saml_port> <dpd_retry_count>3</dpd_retry_count> <dpd_retry_interval>5</dpd_retry_interval> <networkid>0</networkid> <auth_data> <preshared_key>Enc 4beb1e1c4306fadaaf3409c77e27861e20b21eb51dc331d082bf4c6c272404f0</preshared_key> </auth_data> <xauth_timeout>120</xauth_timeout> <dhgroup>5;15</dhgroup> <proposals> <proposal>AES128|SHA256</proposal> <proposal>AES256|SHA256</proposal> </proposals> </ike_settings> <ipsec_settings> <remote_networks> <network> <addr>0.0.0.0</addr> <mask>0.0.0.0</mask> </network> <network> <addr></addr> <mask></mask> </network> </remote_networks> <dhgroup>14</dhgroup> <keylife_type>seconds</keylife_type> <keylifeSeconds>43200</keylifeSeconds> <keylife_Kbytes>5200</keylife_Kbytes> <replay_detector>1</replay_detector> <pfs>1</pfs> <use_vip>1</use_vip> <virtualip> <type>modeconfig</type> <ip>0.0.0.0</ip> <mask>0.0.0.0</mask> <dnserver>0.0.0.0</dnserver> <winserver>0.0.0.0</winserver> </virtualip> <proposals> <proposal>AES128|SHA1</proposal> <proposal>AES256|SHA256</proposal> </proposals> 
```

```txt
</ipsec_settings>   
<android_cert_path/>   
<warn invalid_server_certificate>1</warn invalid_server_certificate>   
<on_connect>   
<script>   
os>windows</os>   
<script/>   
</script>   
<script>   
os>MacOSX</os>   
<script/>   
</script>   
<script>   
os>linux</os>   
<script/>   
</script>   
</on_connect>   
<onDisconnect>   
<script>   
os>windows</os>   
<script/>   
</script>   
<script>   
os>MacOSX</os>   
<script/>   
</script>   
<script>   
os>linux</os>   
<script/>   
</script>   
</on Disconnect>   
</connection>   
</connections>   
<options>   
<check_for_cert_private_key>0</check_for_cert_private_key>   
<usesmcardcert>0</usesmcardcert>   
<uselocalcert>0</uselocalcert>   
<no_dnsregistration>0</no_dnsregistration>   
<usewincert>0</usewincert>   
<use_win_current_user_cert>1</use_win_current_user_cert>   
<enableudp_checksum>0</enableudp_checksum>   
<disallow INVALID_SERVER_certificate>0</disallow_INVALID_SERVER_certificate>   
<disable_default-route>0</disable_default-route>   
<block_ipv6>1</block_ipv6>   
<beep_if_error>0</beep_if_error>   
<enhanced_key_usage_mandatory>0</enhanced_key_usage_mandatory>   
<use_win_local_computer_cert>1</use_win_local_computer_cert>   
<show_auth_cert_only>0</show_auth_cert_only> 
```

```xml
<enabled>1</enabled> </options> </ipsecvpn> <enabled>1</enabled> <sslvpn> <connections/> <options> <preferred_dtls_tunnel>0</preferred_dtls_tunnel> <prefer_SSLvpn_dns>1</prefer_SSLvpn_dns> <negative_split_tunnel_metric/> <no_dnsregistration>0</no_dnsregistration> <disallow INVALID_SERVER_certificates>0</disallow_INVALID_SERVER_certificates> <dnscache服务能力_control>0</dnscache服务能力_control> <block_ipv6>1</block_ipv6> <use[gui_saml.auth>0</use[gui_saml.auth> <warn_INVALID_SERVER_certificates>1</warn_INVALID_SERVER_certificates> <show_auth_cert_only>0</show_auth_cert_only> <enabled>0</enabled> </options> </sslvpn> </vpn> <endpoint_control> <ui> <display vpn>1</display vpn> </ui> </endpoint_control> </forticlient_configuration>
```

# LDAP authentication with IKEv2 using UDP or TCP as transport

# EAP-TTLS for LDAP based user authentication in IKEv2

When configuring IPsec VPNs, the user authentication mechanism used depends on the IKE version in use: 

l IKE version 1 uses XAUTH (Extended Authentication) for user authentication. 

l IKE version 2 uses EAP (Extensible Authentication Protocol) for user authentication. 

XAUTH in IKEv1 natively supports LDAP based user authentication. In IKEv2, LDAP based user authentication is not directly supported through all EAP methods. To authenticate users against an LDAP server in IKEv2, you must use EAP-TTLS (Tunneled Transport Layer Security). EAP-TTLS allows credentials to be securely transmitted between FortiClient and FortiGate over a TLS tunnel, ensuring secure user authentication. 

EAP-TTLS configuration is supported on FortiClient EMS and FortiClient version 7.4.3 and later, see EAP-TTLS support for IPsec VPN. 

Both FortiClient and FortiClient EMS must be running compatible versions to enable this functionality, see EMS Compatibility chart. 

# Transport options: UDP, TCP or Auto mode

Different options can be selected between transport methods such as UDP, TCP, or Auto mode for IKE negotiation and encapsulation of ESP packets. 

Traditionally, dial-up IPsec VPNs have used UDP as the transport protocol for IKE negotiations and encrypted traffic. With recent enhancements, IPsec VPNs can now operate over TCP, providing greater flexibility and compatibility in restrictive network environments. Using TCP as transport is beneficial in scenarios where ISPs, firewalls, or proxy servers only allow inbound and outbound TCP traffic and block UDP traffic. You can also specify a custom TCP port for IPsec communication for both FortiGate and FortiClient. For details on configuring a custom TCP port on FortiClient, see IPsec VPN over TCP. For details on configuring a custom TCP port on FortiGate, see Dialup IPsec VPN using custom TCP port on page 2812. 

Requirements for using TCP as transport: 

l IKE version 2 

l FortiClient version 7.4.1 or later, that supports TCP as transport 

In Auto mode, IKE initially uses UDP encapsulation. If the UDP connection fails to establish within the defined time threshold, it uses TCP encapsulation as fallback. 

# To configure the transport mode:

```txt
config vpn ipsec phase1-interface edit <name> set ike-version 2 set transport {auto | udp | tcp} set auto-transport-threshold <integer> next end 
```

# Command

# Description

transport {auto | udp | tcp} 

Set the IKE transport protocol: 

l auto: use UDP transport for IKE, with fallback to TCP transport. 

l udp: use UDP transport for IKE. 

l tcp: use TCP transport for IKE. 

This command is available when ike-version is set to 2. 

auto-transport-threshold <integer> 

How long to wait for the UDP connection to establish before falling back IKE/IPsec traffic to TCP, in seconds (1 - 300, default = 15). 

On FortiClient EMS, you can configure the transport method using the FortiClient EMS GUI (see Example) or the XML tag <transport_mode>. 

The available values for this XML tag element include: 

# Value

# Description

UDP transport mode. This is the default and used for most VPN connections. 

<table><tr><td>Value</td><td>Description</td></tr><tr><td>1</td><td>TCP transport mode. This is recommended for use in restrictive networks.</td></tr><tr><td>2</td><td>Auto mode. FortiOS dynamically selects the transport mode.</td></tr></table>

Here is an example of the <transport_mode> element. It does not include all elements required for a functioning VPN connection: 

```xml
<fortclient_configuration> <vpn> <ipsecvpn> <connections> <connection> <transport_mode>1</transport_mode> </connection> </connections> </vpn> </fortclient_configuration> 
```

Ensure that the transport settings selected on FortiGate match the settings specified on FortiClient. 

# Example

This example demonstrates how to configure an IPsec VPN tunnel using IKEv2 with TCP as the transport protocol and LDAP for user authentication. It also discusses using UDP or Auto mode as transport as an optional step. 

On FortiGate, an LDAP server named LDAP-Server is pre-configured to connect to LDAP directory server and is referenced in user group named LDAP-Group. For configuration steps, see Configuring an LDAP server on page 3225 and User groups on page 3203. 

The Group Name option is configured to match users who belong to the Domain Users group on the LDAP server. As a result, only members of the Domain Users group are permitted to connect to the IPsec VPN. For more information on group-based user matching, see Tracking users in each Active Directory LDAP group on page 3234. 

FortiClient is managed by FortiClient EMS. To enable support for both TCP transport and EAP-TTLS (required for secure LDAP authentication with IKEv2), ensure that both FortiClient and FortiClient EMS are running version 7.4.3 or later. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/15f3cd83b334229466520f3c495b1ae392822dc2293d50bc39e66c069173fbfe.jpg)


# To configure dialup IPsec VPN using IKE version 2 and TCP as transport using GUI:

1. Go to VPN > VPN Wizard. 

2. Enter a name for the VPN in the Tunnel name field. In this example, it is dialup_vpn. 

3. Set Select a template to Remote Access. 

4. Click Begin. 

5. Configure the VPN tunnel settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>VPN client type</td><td>FortiClient</td></tr><tr><td>Authentication method</td><td>Pre-shared key</td></tr><tr><td>Pre-shared key</td><td>Enter a suitable key.
The same pre-shared key is configured on FortiClient EMS to connect to this IPsec tunnel.</td></tr><tr><td>IKE</td><td>Version 2</td></tr><tr><td>Transport</td><td>TCP encapsulation
(Optional) Select UDP for UDP as transport. Ensure that UDP is also configured as desired transport when configuring FortiClient EMS.
(Optional) Select Auto for Auto as transport. Ensure that Auto mode is also configured as desired transport when configuring FortiClient EMS.</td></tr><tr><td>Use Fortinet encapsulation</td><td>Disable
The Fortinet Inc. encapsulation is RFC 8229 compliant alternative to TCP encapsulation. However, it is not supported by FortiClient.</td></tr><tr><td>NAT traversal</td><td>Enable</td></tr><tr><td>Keepalive frequency</td><td>10</td></tr><tr><td>EAP peer identification</td><td>EAP identity request</td></tr><tr><td>User authentication method</td><td>Phase 1 interface
Select LDAP-Group from the dropdown list.
Optionally, if you have multiple user groups configured, select Inherit from policy and then specify the groups. See Using single or multiple user groups for user authentication on page 2862 for details.</td></tr><tr><td>DNS Server</td><td>Use System DNS</td></tr></table>

6. Click Next. 

7. Configure the Remote Endpoint settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Addresses to assign to connected endpoints</td><td>10.10.2.1-10.10.2.200</td></tr><tr><td>Subnet for connected endpoints</td><td>255.255.255.255</td></tr><tr><td>Security posture gateway matching</td><td>Disable</td></tr><tr><td>EMS SN verification</td><td>Disable</td></tr><tr><td>Save password</td><td>Enable</td></tr><tr><td>Auto Connect</td><td>Disable</td></tr><tr><td>Always up (keep alive)</td><td>Disable</td></tr></table>

8. Click Next. 

9. Configure the Local FortiGate settings: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Incoming interface that binds to tunnel</td><td>wan1.port1</td></tr><tr><td>Create and add interface to zone</td><td>Disable</td></tr><tr><td>Local interface</td><td>lan.port2</td></tr><tr><td>Local Address</td><td>local_networkClick + to create a new address object with Type set to Subnet and IP/Netmask set to 10.10.111.0/24, if not already configured.</td></tr></table>

10. Click Next. 

11. Review the configuration and click Submit. 

# To configure dialup IPsec VPN using IKE version 2 and TCP as transport using CLI:

1. Configure a LDAP server on FortiGate: 

```txt
config user ldap
edit "LDAP-Server"
set server "203.0.113.1"
set cnid "sAMAccountName"
set dn "dc=financial,dc=local"
set type regular
set username "financial\administrator"
set password*****
set port 389
next
end 
```

2. Configure a user group that uses the LDAP server along with group matching (group-name): 

```txt
config user group edit "LDAP-Group" set member "LDAP-Server" config match edit 1 set server-name "LDAP-Server" set group-name "CN=Domain Users, CN=Users, DC=financial, DC=local" 
```

```txt
next end next end 
```

3. Configure the internal interface: 

```ruby
config system interface edit "lan" set vdom "root" set ip 10.10.111.1 255.255.255.0 next   
end   
config firewall address edit "local_subnet_1" set subnet 10.10.111.0 255.255.255.0 next   
end   
config firewall addrgrp edit "local_network" set member "local_subnet_1" next   
end 
```

4. Configure the WAN interface. 

The WAN interface is the interface connected to the ISP. It can be configured in static mode (as shown here), DHCP, or PPPoE mode. It is recommended to configure it with a static IP address to ensure that the IPsec VPN configuration on the FortiClient stays unchanged if the WAN IP changes on the FortiGate. The IPsec tunnel is established over the WAN interface. 

```txt
config system interface edit "wan1" set vdom "root" set ip 203.0.113.123 255.255.255.0 next end 
```

5. Configure the client address pool. 

You must create a firewall address to assign an IP address to a client from the address pool. 

```ruby
config firewall address edit"client_range" set type iprange set start-ip 10.10.2.1 set end-ip 10.10.2.200 next   
end 
```

6. Configure the IPsec phase 1 interface: 

```txt
config vpn ipsec phase1-interface edit "dialup vpn" 
```

```tcl
set type dynamic   
set interface "wan1"   
set Ike-version 2   
set peertype any   
set net-device disable   
set modecfg enable   
set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256   
set dhgrp 20 21   
set eap enable   
set eap-identity send-request   
set authusrgrp "LDAP-Group"   
set transport tcp   
set assign-ip-from name   
set ipv4-name "client range"   
set dns-mode auto   
set ipv4-split-include "local_network"   
set save-password enable   
set psksecret \*\*\*\*\*   
next   
end 
```

To use UDP as transport method: 

```txt
config vpn_ipsec phase1-interface edit "dialup vpn" set transport udp next end 
```

Ensure that UDP is also configured as desired transport when configuring FortiClient EMS. To use UDP as transport method and TCP as fallback if UDP is blocked: 

```txt
config vpn ipsec phase1-interface edit "dialup vpn" set transport udp-fallback-tcp next end 
```

Ensure that Auto mode is also configured as desired transport when configuring FortiClient EMS. 

7. Configure the IPsec phase 2 interface: 

```txt
config vpn_ipsec phase2-interface edit "dialup vpn" set phase1name "dialup vpn" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

8. Configure a firewall policy to allow client traffic flow over the IPsec VPN tunnel to the FortiGate’s LAN interface: 

```tcl
config firewall policy  
edit 1  
set name "inbound"  
set srcintf "for_client"  
set dstintf "lan"  
set srcaddr "client_range"  
set dstaddr "local_network"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/deef34761657b5bf4ec2bb36074f021cb8b5d88f6bd0aca8c2259ec1ec01cba7.jpg)


One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. See Using single or multiple user groups for user authentication on page 2862 for details. 

# To configure TCP port for dialup IPsec VPN when IKE version 2 is used with TCP as transport:

```txt
config system settings set ike-tcp-port 443 end 
```

# Command

# Description

ike-tcp-port <port> 

Set the TCP port for IKE/IPsec traffic (1 - 65535, default = 443). 

When using TCP port 443 for IKE/IPsec traffic, GUI access can be affected for interfaces that are bound to an IPsec tunnel when the GUI admin port is also using port 443. To ensure continued functionality, change either the IKE/IPsec port or the administrative access port. 

# To change the administrative access port:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c2df7e9fe3300c4218436999289211b7c7196cc5abadddc057770757e85853f3.jpg)


```txt
config system global set admin-sport <port> end 
```

# Command

# Description

admin-sport <port> 

Set the administrative access port for HTTPS (1 - 65535, default = 443). 

For port conflicts with ZTNA and SSL VPN, ZTNA and SSL VPN will take precedence. To avoid any port conflicts with other services, review the FortiOS Ports guide for other incoming ports used on the FortiGate. 

# To configure the Remote Access profile to use EAP-TTLS with IKEv2 on FortiClient EMS:

1. On FortiClient EMS, navigate to Endpoint Profiles $>$ Remote Access and click Edit on the Default endpoint profile. 

2. Under VPN Tunnels, click Add Tunnel. 

3. Set VPN type as Manual. 

4. Click Next. 

5. Under Basic Settings, enter the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>IPsec-IKEv2</td></tr><tr><td>Remote Gateway</td><td>203.0.113.123</td></tr><tr><td>Authentication Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-Shared Key</td><td>Enter pre-shared key that was configured on FortiGate&#x27;s dialup VPN configuration.</td></tr><tr><td>Prompt forUsername</td><td>Enabled</td></tr></table>

6. Click VPN Settings, enter the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>IKE</td><td>Version 2</td></tr><tr><td>Address Assignment</td><td>Mode Config</td></tr><tr><td>Encapsulation</td><td>IPsec over TCP
(Optional) To use UDP encapsulation, use IKE UDP Port and use the required UDP port. Ensure that FortiGate is also configured to use UDP as transport.
(Optional) To use Auto mode, use Auto and set appropriate IKE TCP Port and IKE UDP Port. Ensure that FortiGate is also configured to use Auto mode as transport.</td></tr><tr><td>IKE TCP Port</td><td>443</td></tr></table>

7. Click Phase 1, enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>IKE Proposal</td><td></td></tr><tr><td>Encryption, 
Authentication</td><td>AES128, SHA256</td></tr><tr><td>Encryption, 
Authentication</td><td>AES256, SHA256</td></tr><tr><td>DH Groups</td><td>20, 21</td></tr><tr><td>Key Life</td><td>86400</td></tr><tr><td rowspan="2">EAP Authentication Method</td><td>EAP-TTLS/PAP</td></tr><tr><td>This setting is available in the GUI of FortiClient 7.4.4 and later. 
Previously, it could only be set using FortiClient 7.4.3 XML.</td></tr><tr><td>Dead Peer Detection</td><td>Enable</td></tr><tr><td>NAT Traversal</td><td>Enable</td></tr></table>

8. Click Phase 2, enter the following details: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>IKE Proposal</td><td></td></tr><tr><td>Encryption, 
Authentication</td><td>AES128, SHA256</td></tr><tr><td>Encryption, 
Authentication</td><td>AES256, SHA256</td></tr><tr><td>DH Groups</td><td>20</td></tr><tr><td>Key Life</td><td>43200</td></tr><tr><td>Enable Replay Detection</td><td>Enable</td></tr><tr><td>Enable Perfect Forward 
Secrecy (PFS)</td><td>Enable</td></tr></table>

9. Click Save to save the VPN Tunnel configuration. 

10. Click Save to save Remote Access endpoint profile. 

11. If using FortiClient 7.4.3, set the EAP Authentication Method using the XML: 

a. Select the same endpoint profile in the Endpoint Profiles $>$ Remote Access tab and click Edit. 

b. Select the XML tab to view XML configuration for the Remote Access profile. 

c. Click Edit. 

d. Edit the XML configuration to include the following: 

```xml
<fortclient_configuration>
    <vpn>
        <ipsecvpn>
            <connections>
                <connection>
                    <name>IKEV2-PSK - EAP_TTLS</name>
                <ike_settings>
                    <authentication_method>Preshared Key</authentication_method>
                <eap_method>2</eap_method>
            </ike_settings>
            </connection>
        </connections>
    </ipsecvpn> 
```

```txt
</vpn>  
</fortclient_configuration> 
```

e. Click Save. 

12. On FortiClient endpoint that received the configuration, in the Remote Access tab, connect to the applicable IPsec VPN tunnel using LDAP credentials. 

# To verify VPN tunnel status using FortiGate GUI:

1. On the FortiGate, go to Dashboard $>$ Network and expand the IPsec widget. 

2. Find the new tunnel, dialup_vpn_0 in this example, and check the statuses of the Phase 1 and Phase 2 selectors. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/653599cfa079eb23c34e3c9c6b556538897e4031dd8043cb814e80da0f7cb7e5.jpg)


Successfully established dialup IPsec VPN tunnels are displayed using a parent name followed by an index, creating a structured and organized association with the parent tunnel. For example, the parent name for_client results in tunnel names such as for_client_0, for_client_1, and so on. 

3. Hover the cursor over the tunnel name to see additional details. 

# To verify VPN tunnel status using FortiGate CLI:

1. Verify the IPsec Phase 1 tunnel status on the FortiGate: 

```ini
# diagnose vpn ike gateway list name dialup vpn_0  
vd: root/0  
name: dialup vpn_0  
version: 2  
interface: wan1 3  
addr: 203.0.113.123:443 -> 198.51.100.254:64007  
tun_id: 10.10.2.1/::10.0.0.5  
remote_location: 0.0.0.0  
network-id: 0  
transport: TCP  
created: 9s ago  
eap-user: johnlocus  
2FA: no  
peer-id: 198.51.100.254  
peer-id-auth: no  
assigned IPv4 address: 10.10.2.1/255.255.255.255  
nat: me peer  
pending-queue: 0  
PPK: no  
IKE SA: created 1/1 established 1/1 time 230/230/230 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
id/spi: 3 b5472a576bc86fea/7ecec65178be8b3b  
direction: responder  
status: established 9-9s ago = 230ms  
proposal: aes128-sha256 
```

```txt
child: no  
SK_ei: 62a33d927768ab2a-a442c4ed38ce0e40  
SK_er: 224fa89374f4acd-b14a17f3bc4991eb  
SK.ai: 6d17a5c8e686c9be-b1348327cc844262-86fb3cee982580bb-b554ab3dcd0d84bf  
SK_ar: b152e2366a159f9f-f371e77f020910d4-f166fd50d0ec2a48-7ea85d1b9f80fb4  
PPK: no  
message-id sent/recv: 0/13  
QKD: no  
PQC-KEM (IKE): no  
PQC-KEM (all IPsec): no  
lifetime/rekey: 86400/86120  
DPD sent/recv: 00000000/00000000  
peer-id: 198.51.100.254 
```

Note that FortiGate acts as the responder, establishes the IPsec tunnel with remote FortiClient user with IP 198.51.100.254 over TCP port 443 on its wan1 interface, and dynamically assigns a VPN IP of 10.10.2.1 to FortiClient endpoint. The authenticated username is also displayed in eap-user field. 

2. Verify the IPsec Phase 2 tunnel status on the FortiGate: 

# diagnose vpn tunnel list name dialup vpn_0   
list ipsec tunnel by names in vd 0   
name=dialup vpn_0 ver=2 serial=5 203.0.113.123:443->198.51.100.254:64007   
nexthop::f07b:1205:c9:ffff:0:0 tun_id=198.51.100.254 tun_id6:::10.0.0.5 status=up dst_mtu=0   
weight=1   
bound_if=3 real_if=0 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74664 options   
[123a8]=npu rgwy-chg rport-chg frag-rfc run_state=0 role=primary acceptTraffic=1 overlay_ id=0   
parent=dialup vpn index=0   
proxyid_num=1 child_num=0 refcnt=7 ilast=297 olast=42968325 ad=/0   
stat: rxp=40 txp=0 rxb=2397 txb=0   
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0   
natt: mode=none draft=0 interval=0 remote_port=0   
proxyid=dialup vpn proto=0 sa=1 ref=2 serial=1 add-route src: 0:0.0.0.0-255.255.255.255:0 dst: 0:10.10.2.1-10.10.2.1:0 SA: ref=3 options=20682 type=00 soft=0 mtu=1280 expire=42891/0B replaywin=2048 seqno=1 esn=0 replaywin_lastseq=00000028 qat=0 rekey=0 hash_search_len=1 life: type=01 bytes=0/0 timeout=43190/43200 dec: spi=cec9531d esp=aes key=16 2d5aad4d9e1485cb6581a22ddb0adc83 ah=sha256 key=32 0ae8d0f3756defc0388d0637481f17da996aa21c146a0cfdf98ff791eae19fd8 enc: spi=594455d1 esp=aes key=16 dc407cae5fb744f6cb6bf12fd4354aa3 ah=sha256 key=32 61dc6744b2bd68a9b27b2249eebac9e9739c07081bfff8e906d595399a51189a dec: pkts/bytes $=$ 40/2397,enc:pkts/bytes $=$ 0/0 npu_flag $\coloneqq$ 0 npu_rgwy $=$ 0.0.0.0 npu_lgwy $=$ 0.0.0.0 npu_solid $=$ 0 dec:npuid $=$ 0 enc_npuid $=$ 0 dec_engid $=$ -1 enc_engid $=$ -1 dec_saidx $=$ -1 enc_saidx $=$ -1 

Note the decryption, encryption, and authentication keys negotiated in Phase 2 to protect subnets under the src and dst fields. FortiOS also automatically adds the dynamically assigned VPN IP of 10.10.2.1 to its traffic selectors for dialup tunnel dialup_vpn_0. 

# To verify traffic through the IPsec tunnel:

1. On the remote FortiClient user with IP address 198.51.100.254, initiate ICMP traffic to a machine in the 10.10.111.0/24 network and verify that traffic goes through: 

```txt
ping 10.10.111.3  
PING 10.10.111.3 (10.10.111.3) 56(84) bytes of data.  
64 bytes from 10.10.111.3: icmp_seq=1 ttl=62 time=9.84 ms  
64 bytes from 10.10.111.3: icmp_seq=2 ttl=62 time=0.808 ms 
```

2. On FortiGate, run a sniffer trace for ICMP packets destined to 10.10.111.3: 

```txt
# diagnose sniffer packet any 'host 10.10.111.3' 4 0 1   
Using Original Sniffing Mode interfaces=[any] filters=[host 10.10.111.3]   
2024-11-05 12:06:05.509711 dialup_vpn_0 in 10.10.2.1 -> 10.10.111.3: icmp: echo request   
2024-11-05 12:06:05.509791 lan out 10.10.2.1 -> 10.10.111.3: icmp: echo request   
2024-11-05 12:06:05.518809 lan in 10.10.111.3 -> 10.10.2.1: icmp: echo reply   
2024-11-05 12:06:05.518899 dialup_vpn_0 out 10.10.111.3 -> 10.10.2.1: icmp: echo reply 
```

The ICMP request packets are received on dialup_vpn_0 tunnel interface and routed to the LAN interface. ICMP reply packets are received on the LAN interface and routed back out on dialup_vpn_0 tunnel interface. 

For more information, see Performing a sniffer trace or packet capture on page 4627. 

3. Optionally, run real time IKE debug using appropriate filters for troubleshooting if the IPsec tunnel does not come up: 

```txt
diagnose vpn ike log filter rem-addr4 198.51.100.254  
# diagnose debug application ike -1  
# diagnose debug enable 
```

For more information, see VPN IPsec troubleshooting on page 3051. 

# To verify LDAP authentication using EAP-TTLS on FortiClient:

1. Ensure that the logging level is set to Debug on FortiClient. 

2. After the VPN tunnel establishes on FortiClient, go to the folder located under C:\%ProgramFiles%\Fortinet\FortiClient\logs\trace\ and open the file FortiIKE_1.log. The following shows expected log output for this feature: 

```powershell
[7868:11132] [FortiIKE 524 info] IPsec daemon start ipsec.exe -s FC_{73EFB30F-1CAD-4a7a-AE2E-150282B6CE25\_000002 -i 2 -g 198.51.100.254 IPsec-IKEv2   
[7868:11132] [FortiIKE 419 debug] EAP-TTLS method loaded   
[7868:11132] [FortiIKE 427 debug] EAP-GTC method loaded   
[7868:11132] [FortiIKE 4939 debug] 0:IPsec-IKEv2:0:initiator received EAP msg   
[7868:11132] [FortiIKE 400 debug] EAP: Initialize selected EAP method: vendor 0 method 21 (TTLs) 
```

[7868:11132] [FortiIKE 145 debug] EAP-TTLS: Phase2 type: PAP [7868:11132] [FortiIKE 4779 debug] 0:IPsec-IKEv2:0: authentication succeeded 

# Using single or multiple user groups for user authentication

User groups enable remote users to authenticate themselves before establishing a connection to the IPsec VPN tunnel. One or more user groups for user authentication can be configured under a single IPsec VPN tunnel. For information about configuring user groups, see User groups on page 3203. 

When configuring dialup or remote access IPsec VPNs, user groups can be specified in either the phase 1 settings or the firewall policy associated with the tunnel. They must not be configured in both. 

The workflow for configuring user groups varies depending on whether the IPsec tunnel is set up using the VPN Wizard or a custom IPsec configuration. 

# VPN Wizard IPsec tunnel configuration

When configuring the tunnel, you can specify one or more user groups in the User authentication method option. 

l Single user group: 

Set User Authentication Method to either: 

l Phase 1 Interface: Select the required user group. 

l Inherit from Policy: Select the user group, which will automatically populate the User/Group fields in the firewall policies created by the wizard. 

l Multiple user groups: 

Set User Authentication Method to Inherit from Policy and select the required user groups. These will be added to the User/Group fields in the firewall policies created by the wizard. 

l For any additional firewall policies created outside the VPN Wizard, administrators must manually assign the appropriate user group or groups in the User/Group fields. 

# Custom IPsec tunnel configuration

The custom IPsec tunnel configuration offers more granular settings to configure IPsec VPN. To configure a custom IPsec VPN tunnel, go to VPN > VPN Tunnels and click Create New $>$ Custom IPsec tunnel. 

l Single user group: 

l GUI: 

In the VPN tunnel configuration, enable XAUTH for IKEv1 or EAP for IKEv2, and either: 

l Set User Group to Specify and select the required user group, or 

l Set User Group to Inherit from Policy and in the policy configuration, specify the user group in the User/group field. 

l CLI: 

For IKEv1, enable XAUTH: 

```txt
config vpn ipsec phase1-interface edit <tunnel-name> set xauthtype {pap | chap | auto} next end 
```

For IKEv2, enable EAP: 

```txt
config vpn ipsec phase1-interface edit <tunnel-name> set eap enable set eap-identity send-request next end 
```

In the VPN tunnel configuration, either: 

l Set the user group (set authusrgrp <group-name>), or 

l Remove any configured user group (unset authusrgrp), then specify the user group in the firewall policy (set groups <group-name>). 

l Multiple user groups: 

l GUI: 

In the VPN tunnel configuration, enable XAUTH for IKEv1 or EAP for IKEv2, and set User Group to Inherit from Policy. In the policy configuration, specify the user groups in the User/group field. 

For IKEv1, enable XAUTH: 

```txt
config vpn ipsec phase1-interface edit <tunnel-name> set xauthtype{pap|chap|auto} next end 
```

For IKEv2, enable EAP: 

```txt
config vpn ipsec phase1-interface edit <tunnel-name> set eap enable set eap-identity send-request next end 
```

In the VPN tunnel configuration, remove any configured user group (unset authusrgrp), then specify the user groups in the firewall policy (set groups <group-name> ... <group-name>). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e7dec6f902097662493220a3c27fefdcd4ea45f66a9e928ee1a26ad5fa2e30cb.jpg)


Starting with FortiClient 7.4.4, IKEv1 is no longer supported on the client. Therefore, plan accordingly when choosing your IKE version. Use IKEv2 if you plan on deploying FortiClient 7.4.4 and later. 

Also, FortiClient 7.4.4 does not support IPv6. 

# Enforcing security posture tag match before dial-up IPsec VPN connection

IPsec dial-up VPN configurations can enforce a ZTNA security posture tag match before clients can establish a VPN tunnel. When a tag is defined on an IKEv2 IPsec tunnel, only the client IP addresses resolved by the tag can establish connection to the tunnel. When multiple tags are used, tags are checked sequentially until a match is made. If no tags match, then the client cannot establish a VPN connection. 

```txt
config vpn ipsec phase1-interface edit <name> set Ike-version 2 set remote-gw-match {any | ipmask | iprange | geography | ztna} set remote-gw-ztna-tags <IPv4 ZTNA posture tags> next end 
```

When set remote-gw-match ztna is enabled, remote-gw-ztna-tags can be configured. 

# Example

A PC (172.16.200.242) makes a connection to the dial-up VPN gateway (172.16.200.4). The following example configuration and outputs show a successful connection with a matching ZTNA security posture tag (EMS1_ZTNA_all_registered_clients) and an unsuccessful connection when a ZTNA security posture tag cannot be matched. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/dabd7e87e198cdb99dcc0a50c06d65869910094ab303eb3dc1bf418918e9ce28.jpg)


It is assumed that the following mandatory pre-configurations are complete before configuring VPN: 

l FortiGate has established a connection with FortiClient EMS and has synchronized the ZTNA security posture tags, including the EMS1_ZTNA_all_registered_clients tag. 

l FortiClient is registered to EMS and has the ZTNA security posture tag (EMS1_ZTNA_all_registered_ clients). 

In this example, the VPN Wizard is used in the GUI to configure the IPsec tunnel and use the ZTNA tag EMS1_ZTNA_all_registered_clients. This requires that IKEv2 is enabled. The example mostly uses the default settings in the wizard, but these can be modified as required by your use case. 

# To configure the VPN gateway with the GUI:

1. Go to VPN > VPN Wizard. 

2. Enter the Tunnel name, such as dialup. 

3. Set Select a Template to Remote Access then click Begin. 

4. Configure the VPN tunnel: 

VPN Wizard - dialup 

Info 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/39a9d3b575ba1adcb7ea0cc9d4a74dd561942be0201b590abcbca1fccdd79a5b.jpg)


VPN tunnel 

VPN client type 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e00f482f843bdf8f7f32e3d5e16845701106b312dde8599b306bb9bc31673abf.jpg)


Authentication method 

Pre-shared key 

IKE 

Transport ③ 

Use Fortinet encapsulation $\textcircled{1}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4ab144e212f8f96078a12ebce4e93a3c0ed685d273685acf9fca0ba75ecbbcc7.jpg)


EnableDisable 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/27362cd0e0650fbdc395124371b62b19bbad4af1257d49eacc2727b8f49e2c14.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/396b0bc9dcb6d1fb63d1cbfc322d6a1230029c79a9de2170a5409c70723b5634.jpg)


IKEv2 IDi payload 

EAP identity request 

Phase 1 interface 

Inherit from policy 

local-group 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/9fa96b5726f0e0b16331470bdbcbdc66b8bbb7af944e2bb255415c9b09635e69.jpg)


Use System DNS 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/84c62b35698fc4daf529bd987b39d4e4570dc4f521f116dd7ea02ad1366dadb0.jpg)


DNS Server 

Enable IPv4 Split Tunnel $\textcircled{1}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/36170bd78036515e39edd0f035a3401a54cea7ce790f7645895807800cfb5721.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f442259a2dcc0c9f516d787615af153eeded313eb1534b5edab7aa4090b38409.jpg)


Next 

Cancel 

VPN client type 

FortiClient 

Authentication method 

Pre-shared key 

Pre-shared key 

Enter the pre-shared key. 

IKE 

Version 2 

Transport 

Auto 

NAT traversal 

Enable 

EAP peer identification 

EAP identity request 

User authentication method 

Phase1 interface 

Select a user group for user authentication from the drop-down list. 

DNS Server 

Use System DNS 

Enable IPv4 Split Tunnel 

Enable 

5. Click Next. 

6. Configure the Remote endpoint: 

VPN Wizard - dialup 

Info 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/af764289c5104578897383a5ea173c7e49e55bb479f2d05a964d9e11dbc94986.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/6a53aef2251bbbb4339ca8b7389b332a8c8fb23697db801ce7ecca95365d5238.jpg)



VPN Tunnel


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/9be2153da5b6b7f0443c85a20282f7ddeb4319c6d0013095794ae5b750febd9d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8c69f57e4c1ab5e7f85282364c76cf27e2c28bf735b0694870618278fccdf662.jpg)


VPN tunnel 

Remote endpoint 

Addresses to assign to connected endpoints 

Subnet for connected endpoints 

FortiClient settings 

Security posture gateway matching $\textcircled{1}$ 

Security posture tags 

EMS SN verification 

Save password 

Auto Connect 

Always up (keep alive) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d66b0cde012eb3b9943352031915371ed94066f1d263bc2f97c50b6cc8cb7d6d.jpg)


IP TAG all_registered_clients 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/75c076765540ea4a7bbbc53606431ba99f03ecab3f82638a1d240b7cfe8be68d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/48ef460239dcaf767470616c068ae92fe816705643ac0d388384406a475486f1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/330b4fe4b7c1da71687f51268d53ca4ca9b878cc1eda866d6c765ba8a0428cd3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f4911b828a3c75cb7a473932fb511507e1b206685b4c6b9570adc168a3347908.jpg)


Next 

Cancel 

<table><tr><td>Addresses to assign to connected endpoints</td><td>Enter the VPN IP address range that needs to be assigned to VPN endpoints: 10.212.134.200-10.212.134.254</td></tr><tr><td>Subnet for connected endpoints</td><td>255.255.255.255</td></tr><tr><td>Security posture gateway matching</td><td>Enable</td></tr><tr><td>Security posture tags</td><td>Add one or more ZTNA Tags, for example: IP TAG all_REGISTERed clients</td></tr><tr><td>EMS SN verification</td><td>Enable</td></tr><tr><td>Save password</td><td>Enable</td></tr><tr><td>Auto Connect</td><td>Disable</td></tr><tr><td>Always up (keep alive)</td><td>Disable</td></tr></table>

7. Click Next. 

8. Configure the Local FortiGate: 

VPN Wizard - dialup 

Info 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/568234e15a11ec6ae9eb746dc85be17758ac2be9fbde6a7ac2b331c19d3199e7.jpg)


VPN tunnel 

田 Remote endpoint

Local FortiGate 

Incoming interface that binds to tunnel 

Create and add interface to zone 

Local interface 

Local Address 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/472da51cac537336a914c887cd9f3b48ab463f2ae98d9b281f87051d9ff3ef0f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f834c0d3fd6e6a1f2b1d00c47e70ec643d48d16da26cb942bdc2821266323c99.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/940aa122be9961b05d0cee25f3eb8e19f8a36fdcaddd134d434335e534b29c30.jpg)


Cancel 

Incoming interface that Select the WAN Interface. binds to tunnel In this example, that is the interface with IP address 172.16.200.4. 

Create and add interface to Enable zone 

Local interface Select the LAN interface. In this example, that is the interface that is connected to PC4. 

Local Address Select a local address to allow access from the VPN. In this example, that is the IP address of PC4. 

# 9. Click Next.

10. Review the configuration. If everything looks correct, click Submit. 

# To configure the VPN gateway with the CLI:

```txt
config vpn ipsec phase1-interface edit "dialup" set type dynamic set interface "port1" set ike-version 2 set peertype any set net-device disable set modecfg enable set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384 chacha20poly1305-prfsha256 set eap enable set eap-identity send-request set authusrgrp "local-group" 
```

```txt
set ems-sn-check enable   
set transport auto   
set remote-gw-match ztna   
set ipv4-start-ip 10.1.1.1   
set ipv4-end-ip 10.1.1.254   
set dns-mode auto   
set ipv4-split-include "dialup_split"   
set save-password enable   
set psksecret xxxxxxx   
set remote-gw-ztna-tags "EMS1_ZTNA_all_REGISTERed_clients"   
next   
end   
config vpn ipsec phase2-interface edit "DY" set phase1name "dialup" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next   
end 
```

# Results

When a client (172.16.200.242) has the appropriate ZTNA security posture tag, it is synchronized to FortiClient EMS and FortiGate. 

# To view the IP address that is resolved to tag:

```markdown
# diagnose firewall dynamic list EMS1_ZTNA_all_REGISTERed_clients   
CMDB name:EMS1_ZTNA_all_registered_clients   
TAG name:all.registered_clients   
EMS1_ZTNA_all_registered_clients:ID(6) ADDR(172.16.200.242)   
Total IP dynamic range blocks: 0.   
Total IP dynamic addresses: 1. 
```

The address resolves to the IP address that is configured on the client endpoint. It does not resolve to the NAT’d public IP address when the client is behind NAT. In other words, the address resolves to the IP Address in the following output, and not the Public IP Address: 

# diagnose endpoint ec-shm list   
Record #0: IP Address $= 172.16.200.242$ MAC Address $= \ast \ast :\ast \ast :\ast \ast :\ast \ast :67:74$ MAC list = VDOM $=$ root (0)TOKEN VDOM $= (-1)$ EMS serial number: FCTEMS*****\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*60ACA9FE283DEEC3B 

```txt
Public IP address:**********  
Quarantined: no  
Online status: online  
Registration status: registered  
On-net status: on-net  
Gateway Interface: port1  
FortiClient version: 7.2.4  
...  
Number of Routes: (1)  
Gateway Route #0:  
- IP:172.16.200.242, MAC: **:**:**:**:67:74, VPN: no  
- Interface:port1, VDOM:root (0), SN: FG5H********** 
```

From the PC1 client, establish a tunnel with the FortiGate VPN gateway. When enabled, the following debug information displays the output when the security posture tag is matched: 

```txt
# diagnose debug application Ike -1
...
ike V=root:0:DY:155: received FCT-UID : 6108A9179A5C40D7BD57504E15114C1F
ike V=root:0:DY:155: received EMS SN : FCTEMS********1EDB589FBC4626
ike V=root:0:DY:155: received EMS tenant ID : **********1EDB589FBC4626
ike V=root:0:DY:155: peer identifier IPV4_ADDR 172.16.200.242
ike V=root:0:DY:155: revalidate gw ID
ike V=root:0:DY:155: gw validation OK
ike V=root:0:DY:155: responder preparing EAP identity request
...
ike V=root:0:FCT:22: responder received AUTH msg
ike V=root:0:FCT:22: peer identifier IPV4_ADDR 172.16.200.242
ike V=root:0:FCT:22: auth verify done
ike V=root:0:FCT:22: responder AUTH continuation
ike V=root:0:FCT:22: authentication succeeded
ike V=root:0:FCT:22: EMS SN check passed
ike V=root:0:FCT:22: EMS ZTNA tags check success ZTNA_all_REGISTERed_clients
ike V=root:0:FCT:22: responder creating new child 
```

The following tunnel output indicates a dial-up tunnel has been established: 

```txt
# diagnose vpn ike gateway list  
vd: root/0  
name: dialup_0  
version: 2  
interface: port1 9  
addr: 172.16.200.4:500 -> 172.16.200.242:500  
tun_id: 10.212.134.200/::10.0.0.5  
remote_location: 0.0.0.0  
network-id: 0  
transport: UDP  
created: 34s ago  
eap-user: userc  
2FA: no  
peer-id: 172.16.200.242  
peer-id-auth: no 
```

```txt
FortiClient UID: 6108A9179A5C40D7BD57504E15114C1F  
assigned IPv4 address: 10.212.134.200/255.255.255.255  
pending-queue: 0  
PPK: no  
IKE SA: created 1/1 established 1/1 time 10/10/10 ms  
IPsec SA: created 1/1 established 1/1 time 0/0/0 ms  
...  
# diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=dialup ver=2 serial=1 172.16.200.4:0->0.0.0.0:0 nexthop= tun_id=10.0.0.1 tun_id6:::10.0.0.1  
status=up dst_mtu=0 weight=1  
bound_if=9 real_if=0 lgwy-static/1 tun=intf mode=dialup/2 encaps=none/552 options[0228]=npu frag-rfc role=primary acceptTraffic=1 overlay_id  
=0  
proxyid_num=0 child_num=1 refcnt=3 ilast=42978277 olast=42978277 ad=/0  
stat: rxp=1290 txp=40 rxb=65588 txb=34472  
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
name=dialup_0 ver=2 serial=5 172.16.200.4:0->172.16.200.242:0 nexthop=172.16.200.242 tun_id=10.212.134.200 tun_id6:::10.0.0.5 status=up dst_mtu=1  
500 weight=1  
bound_if=9 real_if=9 lgwy-static/1 tun=intf mode=dial_inst/3 encaps=none/74408 options[122a8]=nPurgwy-chg frag-rfc run_state=0 role=primary  
acceptTraffic=1 overlay_id=0  
parent=dialup index=0  
... 
```

In the scenario where a client without a matching tag tries to establish a tunnel, the following debug information indicates that the tunnel cannot match the remote IP of the client. 

```txt
ike V=root:0:FCT:23: responder received AUTH msg  
ike V=root:0:FCT:23: peer identifier IPV4_ADDR 172.16.200.242  
ike V=root:0:FCT:23: auth verify done  
ike V=root:0:FCT:23: responder AUTH continuation  
ike V=root:0:FCT:23: authentication succeeded  
ike V=root:0:FCT:23: EMS SN check passed  
ike V=root:0:FCT:23: EMS ZTNA tags check failure, abort  
ike V=root:FCT Negotiate SA Error: EMS ZTNA tags check failed  
ike V=root:0:FCT:23: sending IKE_AUTH ZTNA TAGS check failure notification response 
```

# IPsec IKEv2 VPN 2FA with EAP and certificate authentication

IPsec IKEv2 VPNs now support certificate authentication and EAP authentication at the same time from a dialup FortiClient. With the eap-cert-auth setting enabled, FortiGate will validate the X.509 certificate sent from FortiClient when establishing an IKEv2 tunnel. After it is authenticated, FortiGate will continue to perform EAP authentication. 

```txt
config vpn_ipsec phase1-interface edit <tunnel> set eap enable set eap-cert-auth {*disable | enable} set peer <user peer> next end 
```

<table><tr><td>Setting</td><td>Description</td></tr><tr><td>eap enable</td><td>Enable EAP to perform user authentication.</td></tr><tr><td>eap-cert-auth { * disable | enable}</td><td>Enable/Disable certificate authentication in addition to EAP (default = disable).</td></tr><tr><td>peer &lt;user peer&gt;</td><td>When eap-cert-auth is enabled, the peer certificate is validated if peer &lt;user peer&gt; is configured. If eap-cert-auth is disabled, the peer certificate is not validated even if peer &lt;user peer&gt; is configured.</td></tr></table>

# Example

In this example, FortiClient is configured to use an X.509 certificate and EAP to perform certificate and user authentication. The certificate is issued by a CA that is trusted by the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b29e3b8eaa7fc27713b33077637aace02bc317ab4b27ec6ae2a172dec8cbff63.jpg)


# To configure FortiClient:

1. Go to Remote Access, click the sandwich menu, and select Add a new connection. 

2. Configure the new VPN connection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/3ddf0470acaf0d79c051759722927e04b013dab55f77d0d8adc42325b58c3491.jpg)


<table><tr><td>Field</td><td>Value</td></tr><tr><td>VPN</td><td>IPsec VPN</td></tr><tr><td>Connection Name</td><td>IPsec-EAP-Cert</td></tr><tr><td>Description</td><td>(Optional)</td></tr><tr><td>Remote Gateway</td><td>173.1.1.1</td></tr><tr><td>Authentication Method</td><td>X.509 Certificate</td></tr><tr><td>Authentication (EAP)</td><td>Prompt on login</td></tr><tr><td>Failover SSL VPN</td><td>[None]</td></tr><tr><td colspan="2">Advanced Settings &gt; VPN Settings</td></tr><tr><td>IKE</td><td>Version 2</td></tr><tr><td>Options</td><td>Mode Config</td></tr></table>

# 3. Click Save.

# To configure local users and peer (certificate authentication):

```tcl
config user group
edit "local-group"
set member "usera" "userc" "bi_local"
next
end
config user peer
edit "peer-test3"
set ca "Eternity-CA" 
```

```txt
set subject "test3" next end 
```

A certificate issued by Eternity-CA with test3 in the subject will be trusted by the FortiGate. 

# To configure the IPsec VPN phase1:

```txt
config vpn ipsec phase1-interface edit "fct-eapcert" set type dynamic set interface "port5" set ike-version 2 set authmethod signature set net-device disable set modecfg enable set proposal aes128-sha1 aes256-sha256 set comments "VPN: fct3459 -- Created by VPN wizard" set dhgrp 20 set eap enable set eap-identity send-request set eap-cert-auth enable set wizard-type dialup-forticlient set authusrgrp "local-group" set certificate "test1" set peer "peer-test3" set ipv4-start-ip 3.3.1.1 set ipv4-end-ip 3.3.1.100 set dns-mode auto set ipv4-split-include "fct3459_split1" set save-password enable set client-auto-negotiate enable set client-keep-alive enable next end 
```

The FortiGate will validate the client certificate based on the eap-cert-auth setting. The following examples show different outcomes from different configuration scenarios. 

# Scenario 1: eap-cert-auth is enabled and FortiGate receives a valid and trusted certificate

Using IKE debugs, we can observe the steps when FortiGate receives the connection request with the client certificate, validates it, and continues to perform EAP authentication before establishing the VPN connection. 

```python
# diagnose debug application Ike -1
# diagnose debug enable
ike V=root:0:fct-eapcert:11: received FCT-UID : 4E98BCE511844FA8B161FA5DF047B12C
ike V=root:0:fct-eapcert:11: received peer identifier DER ASN1_DN 'C = CA, ST = BC, L = Burnaby, O = Fortune, OU = QA, CN = test3' 
```

```txt
ike V=root:0:fct-eapcert:11: revalidate gw ID  
ike V=root:0:fct-eapcert:11: gw validation OK  
ike V=root:0:fct-eapcert:11: Validating X.509 certificate  
ike V=root:0:fct-eapcert:11: peer cert, subject='test3', issuer='Eternity-CA'  
ike V=root:0:fct-eapcert:11: peer ID verified  
ike V=root:0:fct-eapcert:11: building fnbam peer candidate list  
ike V=root:0:fct-eapcert:11: FNBAM_GROUP_NAME candidate 'peer-test3'  
ike V=root:0:fct-eapcert:11: certificate validation before eap pending  
ike V=root:0:fct-eapcert:11: fnbam reply 'peer-test3'  
ike V=root:0:fct-eapcert:11: certificate validation complete  
ike V=root:0:fct-eapcert:11: responder preparing EAP identity request  
ike V=root:0:fct-eapcert:11: local cert, subject='test1', issuer='Eternity-CA'  
ike 0:fct-eapcert:11: enc  
...  
ike V=root:0:fct-eapcert:11: sent IKE msg (AUTH_RESPONSE): 173.1.1.1:500->10.1.100.111:500, len=1420, vrf=0, id=e955507be9a857eb/b48a41c47db35bdb:00000001, oif=13  
ike V=root:0: comes 10.1.100.111:500->173.1.1.1:500, ifindex=13, vrf=0, len=92....  
...  
ike V=root:0:fct-eapcert:11: responder received EAP msg  
ike V=root:0:fct-eapcert:11: send EAP message to FNBAM  
ike V=root:0:fct-eapcert:11: initiating EAP authentication  
ike V=root:0:fct-eapcert: EAP user "bi_local"  
ike V=root:0:fct-eapcert: auth group local-group  
ike V=root:0:fct-eapcert: EAP 1600011514 pending  
ike V=root:0:fct-eapcert:11 EAP 1600011514 result FNBAM_CHALLENGED  
ike V=root:0:fct-eapcert: EAP challenged for user "bi_local"  
ike V=root:0:fct-eapcert:11: responder preparing EAP pass through message 
```


Checking the IPsec VPN tunnel list:


```ini
# diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
...  
name=fct-eapcert_0 ver=2 serial=6 173.1.1.1:0->10.1.100.111:0 tun_id=3.3.1.1 tun_id6=:10.0.0.5  
dst_mtu=1500 dpd-link=on weight=1  
bound_if=13 lgwy-static/1 tun=intf mode=dial_inst/3 encaps=none/74408 options[122a8]=npu rgwy-chg  
frag-rfc run_state=0 role=primary acceptTraffic=1 overlay_id=0  
parent=fct-eapcert index=0  
proxyid_num=1 child_num=0 refcnt=5 ilast=1 olast=13 ad=/0  
stat: rxp=2 txp=97 rxb=16460 txb=53465  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
fec: egress=0 ingress=0  
proxyid=fct3459 proto=0 sa=1 ref=6 serial=1 add-route  
src: 0:0.0.0.0-255.255.255:0  
dst: 0:3.3.1.1-3.3.1.1:0 
```

The result shows that the tunnel is established. 

# Scenario 2: eap-cert-auth is enabled and FortiGate receives an invalid certificate

In this example, a user peer object is used that does not trust the issuer Eternity-CA. 

```yaml
# diagnose debug application Ike -1
# diagnose debug enable
ke V=root:0:fct-eapcert:9: received FCT-UID : 4E98BCE511844FA8B161FA5DF047B12C
ike V=root:0:fct-eapcert:9: received peer identifier DER ASN1_DN 'C = CA, ST = BC, L = Burnaby, O =
Fortinet, OU = QA, CN = test3'
ike V=root:0:fct-eapcert:9: revalidate gw ID
ike V=root:0:fct-eapcert:9: gw validation OK
ike V=root:0:fct-eapcert:9: Validating X.509 certificate
ike V=root:0:fct-eapcert:9: peer cert, subject='test3', issuer='Eternity-CA'
ike V=root:0:fct-eapcert:9: peer ID verified
ike V=root:0:fct-eapcert:9: building fnbam peer candidate list
ike V=root:0:fct-eapcert:9: FNBAM_GROUP_NAME candidate 'peer-test3'
ike V=root:0:fct-eapcert:9: certificate validation before eap pending
ike V=root:0:fct-eapcert:9: fnbam cert group matching failed
ike V=root:0:fct-eapcert:9: certificate validation failed 
```

The result shows that the tunnel is not established. 

# Scenario 3: eap-cert-auth is disabled and FortiGate receives an invalid certificate

In this example, eap-cert-auth is disabled, so the incoming peer certificate is not validated. 

```txt
# diagnose debug application Ike -1
# diagnose debug enable
ike V=root:0:fct-eapcert:3: received FCT-UID : 4E98BCE511844FA8B161FA5DF047B12C
ike V=root:0:fct-eapcert:3: received peer identifier DER ASN1_DN 'C = CA, ST = BC, L = Burnaby, O =
Fortinet, OU = QA, CN = test3'
ike V=root:0:fct-eapcert:3: revalidate gw ID
ike V=root:0:fct-eapcert:3: gw validation OK
ike V=root:0:fct-eapcert:3: responder preparing EAP identity request
ike V=root:0:fct-eapcert:3: local cert, subject='test1', issuer='Eternity-CA'
ike 0:fct-eapcert:3: enc
...
ike V=root:0:fct-eapcert:3: responder received EAP msg
ike V=root:0:fct-eapcert:3: send EAP message to FNBAM
ike V=root:0:fct-eapcert:3: initiating EAP authentication
ike V=root:0:fct-eapcert: EAP user "bi_local"
ike V=root:0:fct-eapcert: auth group local-group
ike V=root:0:fct-eapcert: EAP 1600011502 pending
ike V=root:0:fct-eapcert:3 EAP 1600011502 result FNBAM_CHALLENGED
ike V=root:0:fct-eapcert: EAP challenged for user "bi_local"
ike V=root:0:fct-eapcert:3: responder preparing EAP pass through message 
```

Checking the IPsec VPN tunnel list: 

```txt
diagnose vpn tunnel list list all ipsec tunnel in vd 0 ... 
```

name=fct-eapcert_0 ver=2 serial=5 173.1.1.1:0->10.1.100.111:0 tun_id=3.3.1.1 tun_id6=:10.0.0.4 dst_mtu=1500 dpd-link=on weight=1   
bound_if=13 lgwy-static/1 tun=intf mode=dial_inst/3 encaps=none/74408 options[122a8]=npu rgwy-chg frag-rfc run_state $\equiv$ 0 role $\equiv$ primary acceptTraffic $\equiv$ 1 overlay_id $=$ 0   
parent=fct-eapcert index=0   
proxyid_num $\equiv$ 1 child_num $\equiv$ 0 refcnt $\equiv$ 5 ilast $\equiv$ 0 olast $\equiv$ 0 ad=/0   
stat: rxp=641 txp=747 rxb=16325 txb=471587   
dpd: mode $\equiv$ on-demand on $\equiv$ 1 idle $\equiv$ 20000ms retry $\equiv$ 3 count $\equiv$ 0 seqno $\equiv$ 0   
natt: mode $\equiv$ none draft $\equiv$ 0 interval $\equiv$ 0 remote_port $\equiv$ 0   
fec: egress $\equiv$ 0 ingress $\equiv$ 0   
proxyid=fct3459 proto $\equiv$ 0 sa=1 ref=6 serial=1 add-route src: 0:0.0.0.0-255.255.255.255:0 dst: 0:3.3.1.1-3.3.1.1:0 

The result shows that the tunnel is established even though the client sent an untrusted certificate. 

# Aggregate and redundant VPN

The following topics provide instructions on configuring aggregate and redundant VPNs: 

l Manual redundant VPN configuration on page 2876 

l OSPF with IPsec VPN for network redundancy on page 2879 

l IPsec VPN in an HA environment on page 2888 

l Packet distribution and redundancy for aggregate IPsec tunnels on page 2894 

l Packet distribution for aggregate dial-up IPsec tunnels using location ID on page 2906 

l Packet distribution for aggregate static IPsec tunnels in SD-WAN on page 2911 

l Packet distribution for aggregate IPsec tunnels using weighted round robin on page 2916 

l Redundant hub and spoke VPN on page 2917 

# Manual redundant VPN configuration

A FortiGate with two interfaces connected to the internet can be configured to support redundant VPNs to the same remote peer. Four distinct paths are possible for VPN traffic from end to end. If the primary connection fails, the FortiGate can establish a VPN using the other connection. 

# Topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b5b877692304d5b700aad1b1ff12500a7f50199299bd6aedde244d2628ca3bb8.jpg)


The redundant configuration in this example uses route-based VPNs. The FortiGates must operate in NAT mode and use auto-keying. 

This example assumes the redundant VPNs are essentially equal in cost and capability. When the original VPN returns to service, traffic continues to use the replacement VPN until the replacement VPN fails. If the redundant VPN uses more expensive facilities, only use it as a backup while the main VPN is down. 

A redundant configuration for each VPN peer includes: 

l One phase 1 configuration for each path between the two peers with dead peer detection enabled 

l One phase 2 definition for each phase 1 configuration 

l One static route for each IPsec interface with different distance values to prioritize the routes 

l Two firewall policies per IPsec interface, one for each direction of traffic 

# To configure the phase 1 and phase 2 VPN settings:

1. Go to VPN > IPsec Wizard and select the Custom template. 

2. Enter the tunnel name and click Next. 

3. Enter the following phase 1 settings for path 1: 

<table><tr><td>Remote Gateway</td><td>Static IP Address</td></tr><tr><td>IP Address</td><td>Enter the IP address of the primary interface of the remote peer.</td></tr><tr><td>Interface</td><td>Select the primary public interface of this peer.</td></tr><tr><td>Dead Peer Detection</td><td>On-Demand</td></tr></table>

4. Configure the remaining phase 1 and phase 2 settings as needed. 

5. Click OK. 

6. Repeat these steps for the remaining paths. 

a. Path 2: 

<table><tr><td>Remote Gateway</td><td>Static IP Address</td></tr><tr><td>IP Address</td><td>Enter the IP address of the secondary interface of the remote peer.</td></tr><tr><td>Interface</td><td>Select the primary public interface of this peer.</td></tr><tr><td>Dead Peer Detection</td><td>On-Demand</td></tr></table>

b. Path 3: 

<table><tr><td>Remote Gateway</td><td>Static IP Address</td></tr><tr><td>IP Address</td><td>Enter the IP address of the primary interface of the remote peer.</td></tr><tr><td>Interface</td><td>Select the secondary public interface of this peer.</td></tr><tr><td>Dead Peer Detection</td><td>On-Demand</td></tr></table>

c. Path 4: 

<table><tr><td>Remote Gateway</td><td>Static IP Address</td></tr><tr><td>IP Address</td><td>Enter the IP address of the secondary interface of the remote peer.</td></tr></table>

Interface Select the secondary public interface of this peer. 

Dead Peer Detection On-Demand 

# To configure the static routes:

1. Go to Network $>$ Static Routes and click Create New. 

2. In the Destination field, enter the subnet of the private network. 

3. For Interface, select one of the IPsec interfaces on the local peer. 

4. Enter a value for Administrative Distance. 

5. Click OK. 

6. Repeat these steps for the three remaining paths, and enter different values for Administrative Distance to prioritize the paths. 

# To configure the firewall policies:

1. Create the policies for the local primary interface: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Enter the following: 

<table><tr><td>Name</td><td>Enter a name for the policy.</td></tr><tr><td>Incoming Interface</td><td>Select the local interface to the internal (private) network.</td></tr><tr><td>Outgoing Interface</td><td>Select one of the virtual IPsec interfaces.</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Schedule</td><td>Always</td></tr><tr><td>Service</td><td>All</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

c. Click OK. 

d. Click Create New and configure the policy for the other direction of traffic: 

<table><tr><td>Name</td><td>Enter a name for the policy.</td></tr><tr><td>Incoming Interface</td><td>Select one of the virtual IPsec interfaces.</td></tr><tr><td>Outgoing Interface</td><td>Select the local interface to the internal (private) network.</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>Destination</td><td>All</td></tr><tr><td>Schedule</td><td>Always</td></tr><tr><td>Service</td><td>All</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

e. In the policy list, drag the VPN policies above any other policies with similar source and destination addresses. 

2. Repeat these steps to create the policies for the three remaining paths. 

# Creating a backup IPsec interface

A route-based VPN can be configured to act as a backup IPsec interface when the main VPN is out of service. This can only be configured in the CLI. 

The backup feature works on interfaces with static addresses that have dead peer detection enabled. The monitor option creates a backup VPN for the specified phase 1 configuration. 

# To create a backup IPsec interface:

```txt
config vpn ipsec phase1-interface edit main vpn set dpd on-demand set interface port1 set nattraversal enable set psksecret \*\*\*\*\*\* set remote-gw 192.168.10.8 set type static next edit backup vpn set dpd on-demand set interface port2 set monitor main vpn set nattraversal enable set psksecret \*\*\*\*\*\* set remote-gw 192.168.10.8 set type static next end 
```

# OSPF with IPsec VPN for network redundancy

This is a sample configuration of using OSPF with IPsec VPN to set up network redundancy. Route selection is based on OSPF cost calculation. You can configure ECMP or primary/secondary routes by adjusting OSPF path cost. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b8359b9938986f5ba7715208d6c1a2f26c051d4187308c674c9e65c4126d5962.jpg)


Because the GUI can only complete part of the configuration, we recommend using the CLI. 

# To configure OSPF with IPsec VPN to achieve network redundancy using the CLI:

1. Configure the WAN interface and static route. 

Each FortiGate has two WAN interfaces connected to different ISPs. The ISP1 link is for the primary FortiGate and the IPS2 link is for the secondary FortiGate. 

a. Configure HQ1: 

```txt
config system interface edit "port1" set alias to_ISP1 set ip 172.16.200.1 255.255.255.0 next edit "port2" set alias to_ISP2 set ip 172.17.200.1 255.255.255.0 next end config router static edit 1 set gateway 172.16.200.3 set device "port1" next edit 2 set gateway 172.17.200.3 set device "port2" set priority 100 next end 
```

b. Configure HQ2: 

```txt
config system interface  
edit "port25"  
set alias to_ISP1  
set ip 172.16.202.1 255.255.255.0  
next  
edit "port26"  
set alias to_ISP2  
set ip 172.17.202.1 255.255.255.0  
next  
end  
config router static  
edit 1  
set gateway 172.16.202.2  
set device "port25"  
next  
edit 2  
set gateway 172.17.202.2  
set device "port26"  
set priority 100 
```

```txt
next end 
```

2. Configure the internal (protected subnet) interface: 

a. Configure HQ1: 

```txt
config system interface edit "dmz" set ip 10.1.100.1 255.255.255.0 next   
end 
```

b. Configure HQ2: 

```txt
config system interface edit "port9" set ip 172.16.101.1 255.255.255.0 next end 
```

3. Configure IPsec phase1-interface and phase-2 interface. On each FortiGate, configure two IPsec tunnels: a primary and a secondary: 

a. Configure HQ1: 

```txt
config vpn ipsec phase1-interface edit "pri_HQ2" set interface "port1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.202.1 set psksecret sample1 next edit "sec_HQ2" set interface "port2" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.17.202.1 set psksecret sample2 next end config vpn ipsec phase2-interface edit "pri_HQ2" set phase1name "pri_HQ2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "sec_HQ2" set phase1name "sec_HQ2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm 
```

```txt
aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

b. Configure HQ2: 

```txt
config vpn ipsec phase1-interface edit "pri_HQ1" set interface "port25" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.200.1 set psksecret sample1 next edit "sec_HQ1" set interface "port26" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.17.200.1 set psksecret sample2 next end config vpn ipsec phase2-interface edit "pri_HQ1" set phase1name "pri_HQ1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "sec_HQ1" set phase1name "sec_HQ1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

4. Configure an inbound and outbound firewall policy for each IPsec tunnel: 

a. Configure HQ1: 

```tcl
config firewall policy  
edit 1  
set name "pri_inbound"  
set srcintf "pri_HQ2"  
set dstintf "dmz"  
set srcaddr "172.16.101.0"  
set dstaddr "10.1.100.0"  
set action accept  
set schedule "always" 
```

```txt
set service "ALL"   
next   
edit 2 set name "pri_outbound" set srcintf "dmz" set dstintf "pri_HQ2" set srcaddr "10.1.100.0" set dstaddr "172.16.101.0" set action accept set schedule "always" set service "ALL"   
next   
edit 3 set name "sec_inbound" set srcintf "sec_HQ2" set dstintf "dmz" set srcaddr "172.16.101.0" set dstaddr "10.1.100.0" set action accept set schedule "always" set service "ALL"   
next   
edit 4 set name "sec_outbound" set srcintf "dmz" set dstintf "sec_HQ2" set srcaddr "10.1.100.0" set dstaddr "172.16.101.0" set action accept set schedule "always" set service "ALL"   
next   
end 
```

b. Configure HQ2: 

```tcl
config firewall policy  
edit 1  
set name "pri_inbound"  
set srcintf "pri_HQ1"  
set dstintf "port9"  
set srcaddr "10.1.100.0"  
set dstaddr "172.16.101.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set name "pri_outbound"  
set srcintf "port9"  
set dstintf "pri_HQ1"  
set srcaddr "10.1.100.0" 
```

```txt
set dstaddr "172.16.101.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 3  
set name "sec_inbound"  
set srcintf "sec_HQ1"  
set dstintf "port9"  
set srcaddr "10.1.100.0"  
set dstaddr "172.16.101.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 4  
set name "sec_outbound"  
set srcintf "port9"  
set dstintf "sec_HQ1"  
set srcaddr "172.16.101.0"  
set dstaddr "10.1.100.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

5. Assign an IP address to the IPsec tunnel interface: 

a. Configure HQ1: 

```txt
config system interface edit "pri_HQ2" set ip 10.10.10.1 255.255.255.255 set remote-ip 10.10.10.2 255.255.255.255 next edit "sec_HQ2" set ip 10.10.11.1 255.255.255.255 set remote-ip 10.10.11.2 255.255.255.255 next end 
```

b. Configure HQ2: 

```tcl
config system interface  
edit "pri_HQ1"  
set ip 10.10.10.2 255.255.255.255  
set remote-ip 10.10.10.1 255.255.255.255  
next  
edit "sec_HQ1"  
set ip 10.10.11.2 255.255.255.255  
set remote-ip 10.10.11.1 255.255.255.255 
```

```txt
next end 
```

6. Configure OSPF: 

a. Configure HQ1: 

```txt
config router ospf  
set router-id 1.1.1.1  
config area  
edit 0.0.0.0  
next  
end  
config ospf-interface  
edit "pri_HQ2"  
set interface "pri_HQ2"  
set cost 10  
set network-type point-to-point  
next  
edit "sec_HQ2"  
set interface "sec_HQ2"  
set cost 20  
set network-type point-to-point  
next  
end  
config network  
edit 1  
set prefix 10.10.10.0 255.255.255.0  
next  
edit 2  
set prefix 10.10.11.0 255.255.255.0  
next  
edit 3  
set prefix 10.1.100.0 255.255.255.0  
next  
end 
```

b. Configure HQ2: 

```tcl
config router ospf  
set router-id 2.2.2.2  
config area  
edit 0.0.0.0  
next  
end  
config ospf-interface  
edit "pri_HQ1"  
set interface "pri_HQ1"  
set cost 10  
set network-type point-to-point  
next  
edit "sec_HQ1" 
```

```txt
set interface "sec_HQ1" set cost 20 set network-type point-to-point next end config network edit 1 set prefix 10.10.10.0 255.255.255.0 next edit 2 set prefix 10.10.11.0 255.255.255.0 next edit 3 set prefix 172.16.101.0 255.255.255.0 next end end 
```

# To check VPN and OSPF states using diagnose and get commands:

1. Run the HQ1 # diagnose vpn ike gateway list command. The system should return the following: 

```txt
vd: root/0  
name: pri_HQ2  
version: 1  
interface: port1 11  
addr: 172.16.200.1:500 -&gt; 172.16.202.1:500  
virtual-interface-addr: 10.10.10.1 -&gt; 10.10.10.2  
created: 1024s ago  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/3 established 1/2 time 0/5/10 ms  
id/spi: 45 d184777257b4e692/e2432f834aaf5658 direction: responder status: established  
1024-1024s ago = 0ms proposal: aes128-sha256 key: 9ed41fb06c983344-189538046f5ad204  
lifetime/rekey: 86400/85105 DPD sent/recv: 00000003/00000000  
vd: root/0  
name: sec_HQ2  
version: 1  
interface: port2 12  
addr: 172.17.200.1:500 -&gt; 172.17.202.1:500  
virtual-interface-addr: 10.10.11.1 -&gt; 10.10.11.2  
created: 346s ago  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/1 established 1/1 time 0/10/15 ms  
id/spi: 48 d909ed68636b1ea5/163015e73ea050b8 direction: initiator status: established 0-0s  
ago = 0ms proposal: aes128-sha256 key: b9e93c156bdf4562-29db9fbafa256152 lifetime/rekey:  
86400/86099 DPD sent/recv: 00000000/00000000 
```

2. Run the HQ1 # diagnose vpn tunnel list command. The system should return the following: 

```txt
list all ipsec tunnel in vd 0  
name=pri_HQ2 ver=1 serial=1 172.16.200.1:0-&gt;172.16.202.1:0 tun_id=172.16.202.1  
bound_if=11 lgwy=static/1 tun=intf/0 mode=auto/1 encaps=none/528 options[0210]=create_dev frag-
```

```ini
rfc acceptTraffic=1  
proxyid_num=1 child_num=0 refcnt=14 ilast=2 olast=2 ad=/0  
stat: rxp=102 txp=105 rxb=14064 txb=7816  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=3  
natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=pri_HQ2 proto=0 sa=1 ref=2 serial=1 auto-negotiate  
src: 0:0.0.0.0/0.0.0.0 dst: 0:0.0.0.0/0.0.0.0 SA: ref=3 options=18227 type=00 soft=0  
mtu=1438 expire=42254/0B replaywin=2048  
seqno=6a esn=0 replaywin_lastseq=00000067 itn=0  
life: type=01 bytes=0/0 timeout=42932/43200 dec: spi=1071b4ee esp=aes key=16  
032036b24a4ec88da63896b86f3a01db  
ah=sha1 key=20 3962933e24c8da21c65c13bc2c6345d643199cdf  
enc: spi=ec89b7e3 esp=aes key=16 92b1d85ef91faf695fca05843dd91626  
ah=sha1 key=20 2de99d1376506313d9f32df6873902cf6c08e454  
dec: pkts/bytes=102/7164, enc: pkts/bytes=105/14936  
name=sec_HQ2 ver=1 serial=2 172.17.200.1:0-8gt;172.17.202.1:0 tun_id=172.17.202.1  
bound_if=12 lgwy-static/1 tun=intf/0 mode=auto/1 encaps=none/528 options[0210]=create_dev frag-rfc acceptTraffic=1  
proxyid_num=1 child_num=0 refcnt=14 ilast=3 olast=0 ad=/0  
stat: rxp=110 txp=114 rxb=15152 txb=8428  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=3  
natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=sec_HQ2 proto=0 sa=1 ref=2 serial=1 auto-negotiate  
src: 0:0.0.0.0/0.0.0.0 dst: 0:0.0.0.0/0.0.0.0 SA: ref=3 options=18227 type=00 soft=0  
mtu=1438 expire=42927/0B replaywin=2048  
seqno=2 esn=0 replaywin_lastseq=0000002 itn=0  
life: type=01 bytes=0/0 timeout=42931/43200 dec: spi=1071b4ef esp=aes key=16  
bcdcabdb7d1c7c695d1f2e0f5441700a  
ah=sha1 key=20 e7a0034589f82eb1af41efd59d0b2565fef8d5da  
enc: spi=ec89b7e4 esp=aes key=16 23424b69e61f6bdee2b4cdc9f33bea  
ah=sha1 key=20 f9d4744a84d91e5ce95f5984737c2a691a3627e8  
dec: pkts/bytes=1/68, enc: pkts/bytes=1/136 
```

3. Run the HQ1 # get router info ospf neighbor command. The system should return the following: 

```txt
OSPF process 0, VRF 0:  
Neighbor ID Pri State Dead Time Address Interface  
2.2.2.2 1. Full/ - 00:00:37 10.10.10.2 pri_HQ2  
2.2.2.2 1. Full/ - 00:00:32 10.10.11.2 sec_HQ2 
```

4. Run the HQ1 # get router info routing-table ospf command. The system should return the following: 

```txt
Routing table for VRF=0  
0 172.16.101.0/24 [110/20] via 10.10.10.2, pri_HQ2, 00:03:21 
```

In case the primary tunnel is down after route convergence. 

5. Run the HQ1 # get router info routing-table ospf command. The system should return the following: 

```txt
Routing table for VRF=0  
0 172.16.101.0/24 [110/110] via 10.10.11.2, sec_HQ2, 00:00:01 
```

# IPsec VPN in an HA environment

This is a sample configuration of site-to-site IPsec VPN in an HA environment. 

For this example, set up HA as described in the HA topics. When setting up HA, enable the following options to ensure IPsec VPN traffic is not interrupted during an HA failover: 

l session-pickup under HA settings. 

l ha-sync-esp-seqno under IPsec phase1-interface settings. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/6c771d965c50c7a6bed261727f5e3f40907aec4e4e4fdbe346ab89129cce43a5.jpg)


You can configure IPsec VPN in an HA environment using the GUI or CLI. 

In this example, the VPN name for HQ1 is "to_HQ2", and the VPN name for HQ2 is "to_HQ1". 

# To configure IPsec VPN in an HA environment in the GUI:

1. Set up IPsec VPN on HQ1 (the HA cluster): 

a. Go to VPN > IPsec Wizard and configure the following settings for VPN Setup: 

i. Enter a VPN name. 

ii. For Template Type, select Site to Site. 

iii. For Remote Device Type, select FortiGate. 

iv. For NAT Configuration, set No NAT between sites. 

v. Click Next. 

b. Configure the following settings for Authentication: 

i. For Remote Device, select IP Address. 

ii. In the IP address field, enter 172.16.202.1. 

iii. For Outgoing Interface, select port1. 

iv. For Authentication Method, select Pre-shared Key. 

v. In the Pre-shared Key field, enter an example key. 

vi. Click Next. 

c. Configure the following settings for Policy & Routing: 

i. From the Local Interface dropdown menu, select the local interface. 

ii. Configure the Local Subnets as 10.1.100.0/24. 

iii. Configure the Remote Subnets as 172.16.101.0/24. 

iv. Click Create. 

2. Set up IPsec VPN on HQ2: 

a. Go to VPN > IPsec Wizard and configure the following settings for VPN Setup: 

i. Enter a VPN name. 

ii. For Template Type, select Site to Site. 

iii. For Remote Device Type, select FortiGate. 

iv. For NAT Configuration, set No NAT between sites. 

v. Click Next. 

b. Configure the following settings for Authentication: 

i. For Remote Device, select IP Address. 

ii. In the IP address field, enter 172.16.200.1. 

iii. For Outgoing Interface, select port13. 

iv. For Authentication Method, select Pre-shared Key. 

v. In the Pre-shared Key field, enter an example key. 

vi. Click Next. 

c. Configure the following settings for Policy & Routing: 

i. From the Local Interface dropdown menu, select the desired local interface. In this example, it is port9. 

ii. Configure the Local Subnets as 172.16.101.0. 

iii. Configure the Remote Subnets as 10.1.100.0 

iv. Click Create. 

# To configure IPsec VPN in an HA environment using the CLI:

1. Configure HA. In this example, two FortiGates work in active-passive mode. The HA heartbeat interfaces are WAN1 and WAN2: 

```txt
config system ha  
set group-name "FGT-HA"  
set mode a-p  
set password sample  
set hbdev "wan1" 50 "wan2" 50  
set session-pickup enable  
set priority 200  
set override-wait-time 10  
end 
```

2. Configure the WAN interface and default route. The WAN interface is the interface connected to the ISP. It can work in static mode (as shown in this example), DHCP, or PPPoE mode. The IPsec tunnel is established over the WAN interface. 

a. Configure HQ1: 

```txt
config system interface  
edit "port1"  
set vdom "root"  
set ip 172.16.200.1 255.255.255.0  
next  
end  
config router static  
edit 1  
set gateway 172.16.200.3  
set device "port1" 
```

```txt
next end 
```

b. Configure HQ2: 

```txt
config system interface edit "port25" set vdom "root" set ip 172.16.202.1 255.255.255.0 next   
end   
config router static edit 1 set gateway 172.16.202.2 set device "port25" next   
end 
```

3. Configure the internal (protected subnet) interface. The internal interface connects to the corporate internal network. Traffic from this interface routes out the IPsec VPN tunnel. 

a. Configure HQ1: 

```txt
config system interface edit "dmz" set vdom "root" set ip 10.1.100.1 255.255.255.0 next end 
```

b. Configure HQ2: 

```txt
config system interface  
edit "port9"  
set vdom "root"  
set ip 172.16.101.1 255.255.255.0  
next  
end 
```

4. Configure the IPsec phase1-interface. This example uses PSK as the authentication method. You can also use signature authentication. 

a. Configure HQ1: 

```txt
config vpn ipsec phase1-interface edit "to_HQ2" set interface "port1" set peertype any set net-device enable set ha-sync-esp-seqno enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.202.1 set psksecret sample 
```

```txt
next end 
```

b. Configure HQ2: 

```txt
config vpn ipsec phase1-interface edit "to_HQ1" set interface "port25" set peertype any set net-device enable set ha-sync-esp-seqno enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.200.1 set psksecret sample next end 
```

5. Configure the IPsec phase2-interface: 

a. Configure HQ1: 

```txt
config vpn ipsec phase2-interface edit "to_HQ2" set phase1name "to_HQ2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

b. Configure HQ2: 

```txt
config vpn ipsec phase2-interface edit "to_HQ1" set phase1name "to_HQ1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

6. Configure static routes. Two static routes are added to reach the remote protected subnet. The blackhole route is important to ensure IPsec traffic does not match the default route when the IPsec tunnel is down. 

a. Configure HQ1: 

```txt
config router static  
edit 2  
set dst 172.16.101.0 255.255.255.0  
set device "to_HQ2"  
next  
edit 3  
set dst 172.16.101.0 255.255.255.0 
```

```txt
setblackhole enable setdistance254 next   
end 
```

b. Configure HQ2: 

```txt
config router static  
edit 2  
set dst 10.1.100.0 255.255.255.0  
set device "to_HQ1"  
next  
edit 3  
set dst 10.1.100.0 255.255.255.0  
set blackhole enable  
set distance 254  
next  
end 
```

7. Configure two firewall policies to allow bi-directional IPsec traffic flow over the IPsec tunnel: 

a. Configure HQ1: 

```ruby
config firewall policy  
edit1 set name"inbound" set srcintf"to_HQ2" set dstintf"dmz" set srcaddr"172.16.101.0" set dstaddr"10.1.100.0" set action accept set schedule"always" set service"ALL" next  
edit2 set name "outbound" set srcintf"dmz" set dstintf"to_HQ2" set srcaddr"10.1.100.0" set dstaddr"172.16.101.0" set action accept set schedule"always" set service"ALL" next  
end 
```

b. Configure HQ2: 

```tcl
config firewall policy  
edit 1  
set name "inbound"  
set srcintf "to_HQ1"  
set dstintf "port9" 
```

```tcl
set srcaddr "10.1.100.0"  
set dstaddr "172.16.101.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set name "outbound"  
set srcintf "port9"  
set dstintf "to_HQ1"  
set srcaddr "172.16.101.0"  
set dstaddr "10.1.100.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

8. Use the following diagnose commands to check IPsec phase1/phase2 interface status including the sequence number on the secondary FortiGate. The diagnose debug application ike -1 command is the key to troubleshoot why the IPsec tunnel failed to establish. 

a. Run the HQ1 # diagnose vpn ike gateway list command. The system should return the following: 

```txt
vd: root/0  
name: to_HQ2  
version: 1  
interface: port1 11  
addr: 172.16.200.1:500 -> 172.16.202.1:500  
created: 5s ago  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 2/2 established 2/2 time 0/0/0 ms  
id/spi: 12 6e8d0532e7fe8d84/3694ac323138a024 direction: responder status: established  
5-5s ago = 0ms proposal: aes128-sha256 key: b3efb46d0d385aff-7bb9ee241362ee8d  
lifetime/rekey: 86400/86124 DPD sent/recv: 00000000/00000000 
```

b. Run the HQ1 # diagnose vpn tunnel list command. The system should return the following: 

```txt
list all ipsec tunnel in vd 0  
name=to_HQ2 ver=1 serial=1 172.16.200.1:0->172.16.202.1:0 tun_id=172.16.202.1  
bound_if=11 lgwy=static/1 tun=intf/0 mode=auto/1 encaps=none/528 options[0210]=create_dev  
frag-rfc acceptTraffic=1  
proxyid_num=1 child_num=0 refcnt=11 ilast=7 olast=87 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=to_HQ2 proto=0 sa=1 ref=2 serial=1 auto-negotiate  
src: 0:0.0.0.0/0.0.0.0 dst: 0:0.0.0.0/0.0.0.0 SA: ref=3 options=18227 type=00  
soft=0 mtu=1438 expire=42927/0B replaywin=2048  
seqno=1 esn=0 replaywin_lastseq=00000000 itn=0  
life: type=01 bytes=0/0 timeout=42930/43200 dec: spi=ef9ca700 esp=aes key=16  
a2c6584bf654d4f956497b3436f1cfc7 
```

```txt
ah=sha1 key=20 82c5e734bce81e6f18418328e2a11aab7baa021b  
enc: spi=791e898e esp=aes key=16 0ddb4588ba2665c6962491e85a4a8d5a  
ah=sha1 key=20 2054b318d2568a8b12119120f20ecac97ab730b3  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0 
```

ESP seqno synced to primary FortiGate every five minutes, and big gap between primary and secondary to ensure that no packet is dropped after HA failover caused by tcp-replay. Check ESP sequence number synced on secondary FortiGate. 

c. Run the HQ1 # execute ha manage 0 admin command. 

d. Run the HQ1-Sec # diagnose vpn tunnel list command. The system should return the following: 

```txt
list all ipsec tunnel in vd 0  
name=to_HQ2 ver=1 serial=1 172.16.200.1:0->172.16.202.1:0 tun_id=172.16.202.1  
bound_if=11 lgwy=static/1 tun=intf/0 mode=auto/1 encaps=none/528 options[0210]=create_dev  
frag-rfc acceptTraffic=1  
proxyid_num=1 child_num=0 refcnt=11 ilast=13 olast=274 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=to_HQ2 proto=0 sa=1 ref=2 serial=1 auto-negotiate  
src: 0:0.0.0.0/0.0.0.0 dst: 0:0.0.0.0/0.0.0.0 SA: ref=3 options=27 type=00 soft=0  
mtu=1280 expire=42740/0B replaywin=2048  
seqno=47868c01 esn=0 replaywin_lastseq=00000000 itn=0  
life: type=01 bytes=0/0 timeout=42930/43200 dec: spi=e9ca700 esp=aes key=16  
a2c6584bf654d4f956497b3436f1cfc7  
ah=sha1 key=20 82c5e734bce81e6f18418328e2a11aab7baa021b  
enc: spi=791e898e esp=aes key=16 0ddb4588ba2665c6962491e85a4a8d5a  
ah=sha1 key=20 2054b318d2568a8b12119120f20ecac97ab730b3  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0 
```

# Packet distribution and redundancy for aggregate IPsec tunnels

This is a sample configuration of a multiple site-to-site IPsec VPN that uses an IPsec aggregate interface to set up redundancy and traffic load-balancing. The VPN tunnel interfaces must have net-device disabled in order to be members of the IPsec aggregate. 

Each FortiGate has two WAN interfaces connected to different ISPs. OSPF runs over the IPsec aggregate in this configuration. 

The supported load balancing algorithms are: L3, L4, round-robin (default), weighted round-robin, and redundant. The first four options allow traffic to be load-balanced, while the last option (redundant) uses the first tunnel that is up for all traffic. 

Dynamic routing can run on the aggregate interface, and it can be a member interface in SD-WAN (not shown in this configuration). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/1d2e2f8dfc1d4623ad7e4128a803c4c9bd1a8dba8a030f97c1e7259924ef10ac.jpg)


# Configuring the HQ1 FortiGate in the GUI

There are five steps to configure the FortiGate: 

1. Create the IPsec tunnels. 

2. Create the IPsec aggregate. 

3. Configure the firewall policies. 

4. Configure the aggregate VPN interface IPs. 

5. Configure OSPF. 

# To create the IPsec tunnels:

1. Go to VPN > IPsec Wizard and select the Custom template. 

2. For Name, enter pri_HQ2 and click Next. 

3. Enter the following: 

<table><tr><td colspan="2">Phase 1</td></tr><tr><td>IP Address</td><td>172.16.202.1</td></tr><tr><td>Interface</td><td>port1</td></tr><tr><td>Device creation</td><td>Disabled</td></tr><tr><td>Aggregate member</td><td>Enabled</td></tr><tr><td>Authentication Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared Key</td><td>Enter the secure key</td></tr><tr><td>IKE Mode</td><td>Aggressive</td></tr><tr><td>Peer Options Accept Types</td><td>Any peer ID</td></tr><tr><td colspan="2">Phase 2</td></tr><tr><td>Auto-negotiate</td><td>Enable</td></tr></table>

4. Configure the other settings as needed. 

5. Click OK. 

6. Create another tunnel named sec_HQ2 with the following settings: 

# Phase 1

<table><tr><td>IP Address</td><td>172.17.202.1</td></tr><tr><td>Interface</td><td>port2</td></tr><tr><td>Device creation</td><td>Disabled</td></tr><tr><td>Aggregate member</td><td>Enabled</td></tr><tr><td>Authentication Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared Key</td><td>Enter the secure key</td></tr><tr><td>IKE Mode</td><td>Aggressive</td></tr><tr><td>Peer Options Accept Types</td><td>Any peer ID</td></tr><tr><td colspan="2">Phase 2</td></tr><tr><td>Auto-negotiate</td><td>Enable</td></tr></table>

# To create the IPsec aggregate:

1. Go to VPN > IPsec Tunnels and click Create New $>$ IPsec Aggregate. 

2. For Name, enter agg_HQ2. 

3. Select a load balancing algorithm. 

4. From the Tunnel dropdown, select the tunnels that you created previously (pri_HQ2 and sec_HQ2). If required, enter weights for each tunnel. 

5. Click OK. 

# To configure the firewall policies:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Create an inbound traffic policy with the following settings: 

<table><tr><td>Name</td><td>inbound</td></tr><tr><td>Incoming Interface</td><td>agg_HQ2</td></tr><tr><td>Outgoing Interface</td><td>dmz</td></tr><tr><td>Source</td><td>172.16.101.0</td></tr><tr><td>Destination</td><td>10.1.100.0</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Service</td><td>ALL</td></tr></table>

3. Click OK. 

4. Create an outbound traffic policy with the following settings: 

<table><tr><td>Name</td><td>outbound</td></tr><tr><td>Incoming Interface</td><td>dmz</td></tr><tr><td>Outgoing Interface</td><td>agg_HQ2</td></tr><tr><td>Source</td><td>10.1.100.0</td></tr><tr><td>Destination</td><td>172.16.101.0</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Service</td><td>ALL</td></tr></table>

# To configure the aggregate VPN interface IPs:

1. Go to Network $>$ Interfaces and edit agg_HQ2. 

2. For $I P$ , enter 10.10.10.1. 

3. For Remote IP/Netmask, enter 10.10.10.2 255.255.255.255. 

4. Click OK. 

# To configure OSPF:

1. Go to Network > OSPF. 

2. For Router ID, enter 1.1.1.1. 

3. In the Areas table, click Create New. 

a. For Area ID, enter 0.0.0.0. 

b. Click OK. 

4. In the Networks table, click Create New. 

a. Set the Area to 0.0.0.0. 

b. For IP/Netmask, enter 10.1.100.0/24. 

c. Click OK. 

d. Click Create New. 

e. For IP/Netmask, enter 10.10.10.0/24. 

f. Click OK. 

5. Click Apply. 

# Configuring the HQ2 FortiGate in the GUI

There are five steps to configure the FortiGate: 

1. Create the IPsec tunnels. 

2. Create the IPsec aggregate. 

3. Configure the firewall policies. 

4. Configure the aggregate VPN interface IPs. 

5. Configure OSPF. 

# To create the IPsec tunnels:

1. Go to VPN > IPsec Wizard and select the Custom template. 

2. For Name, enter pri_HQ1 and click Next. 

3. Enter the following: 


Phase 1


<table><tr><td>IP Address</td><td>172.16.200.1</td></tr><tr><td>Interface</td><td>port25</td></tr><tr><td>Device creation</td><td>Disabled</td></tr><tr><td>Aggregate member</td><td>Enabled</td></tr><tr><td>Authentication Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared Key</td><td>Enter the secure key</td></tr><tr><td>IKE Mode</td><td>Aggressive</td></tr><tr><td>Peer Options Accept Types</td><td>Any peer ID</td></tr><tr><td colspan="2">Phase 2</td></tr><tr><td>Auto-negotiate</td><td>Enable</td></tr></table>

4. Configure the other settings as needed. 

5. Click OK. 

6. Create another tunnel named sec_HQ1 with the following settings: 


Phase 1


<table><tr><td>IP Address</td><td>172.17.200.1</td></tr><tr><td>Interface</td><td>port26</td></tr><tr><td>Device creation</td><td>Disabled</td></tr><tr><td>Aggregate member</td><td>Enabled</td></tr><tr><td>Authentication Method</td><td>Pre-shared Key</td></tr><tr><td>Pre-shared Key</td><td>Enter the secure key</td></tr><tr><td>IKE Mode</td><td>Aggressive</td></tr><tr><td>Peer Options Accept Types</td><td>Any peer ID</td></tr><tr><td colspan="2">Phase 2</td></tr><tr><td>Auto-negotiate</td><td>Enable</td></tr></table>

# To create the IPsec aggregate:

1. Go to $V P N > I P s e c$ Tunnels and click Create New $>$ IPsec Aggregate. 

2. For Name, enter agg_HQ1. 

3. Select a load balancing algorithm. 

4. From the Tunnel dropdown, select the tunnels that you created previously (pri_HQ1 and sec_HQ1). If required, enter weights for each tunnel. 

5. Click OK. 

# To configure the firewall policies:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Create an inbound traffic policy with the following settings: 

<table><tr><td>Name</td><td>inbound</td></tr><tr><td>Incoming Interface</td><td>agg_HQ1</td></tr><tr><td>Outgoing Interface</td><td>port9</td></tr><tr><td>Source</td><td>10.1.100.0</td></tr><tr><td>Destination</td><td>172.16.101.0</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Service</td><td>ALL</td></tr></table>

3. Click OK. 

4. Create an outbound traffic policy with the following settings: 

<table><tr><td>Name</td><td>outbound</td></tr><tr><td>Incoming Interface</td><td>port9</td></tr><tr><td>Outgoing Interface</td><td>agg_HQ1</td></tr><tr><td>Source</td><td>172.16.101.0</td></tr><tr><td>Destination</td><td>10.1.100.0</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Service</td><td>ALL</td></tr></table>

# To configure the aggregate VPN interface IPs:

1. Go to Network $>$ Interfaces and edit agg_HQ1. 

2. For IP, enter 10.10.10.2. 

3. For Remote IP/Netmask, enter 10.10.10.1 255.255.255.255. 

4. Click OK. 

# To configure OSPF:

1. Go to Network > OSPF. 

2. For Router ID, enter 2.2.2.2. 

3. In the Areas table, click Create New. 

a. For Area ID, enter 0.0.0.0. 

b. Click OK. 

4. In the Networks table, click Create New. 

a. Set the Area to 0.0.0.0. 

b. For IP/Netmask, enter 172.16.101.0/24. 

c. Click OK. 

d. Click Create New. 

e. For IP/Netmask, enter 10.10.10.0/24. 

f. Click OK. 

5. Click Apply. 

# Monitoring the traffic in the GUI

# To monitor the traffic:

1. Go to Dashboard $>$ Network , hover over the IPsec widget, then click Expand to Full Screen. 

2. Expand the aggregate tunnel in the table to view statistics for each aggregate member. 

# Configuring the HQ1 FortiGate in the CLI

There are six steps to configure the FortiGate: 

1. Configure the interfaces. 

2. Configure two IPsec phase 1 and phase 2 interfaces. 

3. Configure the IPsec aggregate. 

4. Configure the firewall policies. 

5. Configure the aggregate VPN interface IPs. 

6. Configure OSPF. 

# To configure the interfaces:

1. Configure port1, port2, and dmz as shown in the topology diagram. 

# To configure two IPsec phase 1 and phase 2 interfaces:

```tcl
config vpn ipsec phase1-interface edit "pri_HQ2" set interface "port1" set peertype any set net-device disable set aggregate-member enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.202.1 set psksecret sample1 next edit "sec_HQ2" 
```

```txt
set interface "port2" set peertype any set net-device disable set aggregate-member enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.17.202.1 set psksecret sample2 next end config vpn ipsec phase2-interface edit "pri_HQ2" set phase1name "pri_HQ2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "sec_HQ2" set phase1name "sec_HQ2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```


To configure the IPsec aggregate:


```txt
config system ipsec-aggregate edit"agg_HQ2" set member "pri_HQ2" "sec_HQ2" next end 
```


To configure the firewall policies:


```tcl
config firewall policy  
edit 1  
set name "inbound"  
set srcintf "agg_HQ2"  
set dstintf "dmz"  
set srcaddr "172.16.101.0"  
set dstaddr "10.1.100.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set name "outbound"  
set srcintf "dmz"  
set dstintf "agg_HQ2"  
set srcaddr "10.1.100.0"  
set dstaddr "172.16.101.0" 
```

```txt
set action accept set schedule "always" set service "ALL" next end 
```

# To configure the aggregate VPN interface IPs:

```txt
config system interface edit "agg_HQ2" set ip 10.10.10.1 255.255.255.255 set remote-ip 10.10.10.2 255.255.255.255 next end 
```

# To configure OSPF:

```txt
config router ospf  
set router-id 1.1.1.1  
config area  
edit 0.0.0.0  
next  
end  
config network  
edit 1  
set prefix 10.1.100.0 255.255.255.0  
next  
edit 2  
set prefix 10.10.10.0 255.255.255.0  
next  
end  
end 
```

# Configuring the HQ2 FortiGate in the CLI

There are six steps to configure the FortiGate: 

1. Configure the interfaces. 

2. Configure two IPsec phase 1 and phase 2 interfaces. 

3. Configure the IPsec aggregate. 

4. Configure the firewall policies. 

5. Configure the aggregate VPN interface IPs. 

6. Configure OSPF. 

# To configure the interfaces:

1. Configure port25, port26, and port9 as shown in the topology diagram. 


To configure two IPsec phase 1 and phase 2 interfaces:


```txt
config vpn ipsec phase1-interface edit "pri_HQ1" set interface "port25" set peertype any set net-device disable set aggregate-member enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.200.1 set psksecret sample1 next edit "sec_HQ1" set interface "port26" set peertype any set net-device disable set aggregate-member enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.17.200.1 set psksecret sample2 next end config vpn ipsec phase2-interface edit "pri_HQ1" set phase1name "pri_HQ1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "sec_HQ1" set phase1name "sec_HQ1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```


To configure the IPsec aggregate:


```txt
config system ipsec-aggregate edit "agg_HQ1" set member "pri_HQ1" "sec_HQ1" next end 
```


To configure the firewall policies:


```tcl
config firewall policy  
edit 1  
set name "inbound"  
set srcintf "agg_HQ1" 
```

```tcl
set dstintf "port9"   
set srcaddr "10.1.100.0"   
set dstaddr "172.16.101.0"   
set action accept   
set schedule "always"   
set service "ALL"   
next   
edit 2   
set name "outbound"   
set srcintf "port9"   
set dstintf "agg_HQ1"   
set srcaddr "172.16.101.0"   
set dstaddr "10.1.100.0"   
set action accept   
set schedule "always"   
set service "ALL"   
next   
end 
```

# To configure the aggregate VPN interface IPs:

```txt
config system interface edit "agg_HQ1" set ip 10.10.10.2 255.255.255.255 set remote-ip 10.10.10.1 255.255.255.255 next end 
```

# To configure OSPF:

```txt
config router ospf  
set router-id 2.2.2.2  
config area  
edit 0.0.0.0  
next  
end  
config network  
edit 1  
set prefix 172.16.101.0 255.255.255.0  
next  
edit 2  
set prefix 10.10.10.0 255.255.255.0  
next  
end  
end 
```

# Monitoring the traffic in the CLI

# To view debugging information:

1. Verify the status of the phase 1 IKE SAs: 

```txt
# diagnose vpn Ike gateway list  
vd: root/0  
name: pri_HQ2  
version: 1  
interface: port1 11  
addr: 172.16.200.1:500 -&gt; 172.16.202.1:500  
tun_id: 172.16.202.1  
created: 1520s ago  
IKE SA: created 1/2 established 1/1 time 10/10/10 ms  
IPsec SA: created 2/2 established 1/1 time 0/0/0 ms  
id/spi: 173 dcdede154681579b/e32f4c48c4349fc0 direction: responder status: established  
1498-1498s ago = 10ms proposal: aes128-sha256 key: d7230a68d7b83def-588b94495cfa9d38  
lifetime/rekey: 86400/84631 DPD sent/recv: 000000d/0000006  
vd: root/0  
name: sec_HQ2  
version: 1  
interface: port2 12  
addr: 172.17.200.1:500 -&gt; 172.17.202.1:500  
created: 1520s ago  
IKE SA: created 1/2 established 1/1 time 10/10/10 ms  
IPsec SA: created 2/2 established 1/1 time 0/0/0 ms  
id/spi: 174 a567bd7bf02a04b5/4251b6254660aee2 direction: responder status: established  
1498-1498s ago = 10ms proposal: aes128-sha256 key: 9f44f500c28d8de6-febaae9d1e6a164c  
lifetime/rekey: 86400/84631 DPD sent/recv: 00000008/0000000c 
```

2. Verify the phase 2 IPsec tunnel SAs: 

```ini
# diagnose vpn tunnel list  
list all ipsec tunnel in vd 0  
name=sec_HQ2 ver=1 serial=2 172.17.200.1:0-&gt;172.17.202.1:0 tun_id=172.17.202.1  
bound_if=5 lgwy-static/1 tun=intf/0 mode=auto/1 encaps=none/512 options[0200]=frag-rfc run_state=1 acceptTraffic=1  
proxyid_num=1 child_num=0 refcnt=7 ilast=5 olast=5 ad=/0  
stat: rxp=39 txp=40 rxb=5448 txb=2732  
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=15  
natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=sec_HQ2 proto=0 sa=1 ref=2 serial=2 auto-negotiate  
src: 0:0.0.0.0/0.0.0.0 dst: 0:0.0.0.0/0.0.0.0 SA: ref=3 options=18227 type=00 soft=0  
mtu=1438 expire=41230/0B replaywin=2048  
seqno=29 esn=0 replaywin_lastseq=00000028 itn=0  
life: type=01 bytes=0/0 timeout=42899/43200 dec: spi=1071b4f9 esp=aes key=16  
1f4ddb78bea8e97650b52d8170b5ece7  
ah=sha1 key=20 cd9bf2de0f49296cf489dd915d7baf6d78bc8f12  
enc: spi=ec89b7ee esp=aes key=16 0546efecd0d1b9ba5944f635896e4404  
ah=sha1 key=20 34599bc7dc25e1ce63ac9615bd50928ce0667dc8  
dec: pkts/bytes=39/2796, enc: pkts/bytes=40/5456 
```

name=pri_HQ2 ver=1 serial=1 172.16.200.1:0-8gt;172.16.202.1:0 tun_id=172.16.202.1   
bound_if=11 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/512 options[0200]=frag-rfc run_ state $=$ 1 acceptTraffic $= 1$ proxyid_num $=$ 1 child_num $= 0$ refcnt $= 5$ ilast $= 15$ olast $= 15$ ad $= /0$ stat: rxp $= 38$ txp $= 39$ rxb $= 5152$ txb $= 2768$ dpd:mode $\equiv$ on-demand on $= 1$ idle $= 20000ms$ retry $= 3$ count $= 0$ seqno $= 20$ natt:mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ proxyid=pri_HQ2 proto $= 0$ sa $= 1$ ref $= 2$ serial $= 2$ auto-negotiate src:0:0.0.0.0/0.0.0.0 dst:0:0.0.0.0/0.0.0.0:SA:ref $= 3$ options $= 18227$ type $= 00$ soft $= 0$ mtu $=$ 1438 expire $= 41231 / 0B$ replaywin $= 2048$ seqno $= 28$ esn $= 0$ replaywin_lastseq $\equiv$ 00000027 itn $= 0$ life:type $= 01$ bytes $= 0 / 0$ timeout $= 42900 / 43200$ dec: spi $\equiv$ 1071b4f8 esp $\equiv$ aes key $= 16$ 142cce377b3432ba41e64128ade6848c ah $\equiv$ sha1key $= 20$ 20e64947e2397123f561584321adc0e7aaOc342d enc: spi $\equiv$ ec89b7ed esp $\equiv$ aes key $= 16$ 2ec13622fd60dacce3d28ebe5fe7ab14 ah $\equiv$ sha1key $= 20$ c1787497508a87f40c73c0db0e835c70b3c3f42d dec:pkts/bytes $= 38 / 2568$ ,enc:pkts/bytes $= 39 / 5432$ 

3. Debug the IPsec aggregation list: 

```txt
diagnose sys ipsec-aggregate list agg_HQ2 algo=RR member=2 run_tally=2 members: pri_HQ2 sec_HQ2 
```

4. Verify the OSPF neighbor information: 

```txt
get router info ospf neighbor OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 2.2.2.2 1. Full/ -00:00:34 10.10.10.2 agg1_HQ2 
```

5. Verify the OSPF routing table: 

```txt
get router info routing-table ospf  
Routing table for VRF=0  
0 172.16.101.0/24 [110/20] via 10.10.10.2, agg1_HQ2, 00:18:43 
```

# Packet distribution for aggregate dial-up IPsec tunnels using location ID

To support per-packet load balancing on aggregate dial-up IPsec tunnels between sites, each spoke must be configured with a location ID. On the hub, per-packet load balancing is performed on the tunnels in the IPsec aggregate that have the same location ID. 

Multiple dial-up VPN tunnels from the same location can be aggregated on the VPN hub and load balanced based on the configured load balance algorithm. 

IPsec traffic cannot be offloaded to the NPU. 

# Example

In this example, an IPsec aggregate tunnel is formed between two dial-up IPsec tunnels in order to support per-packet load balancing. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5a89f6f52a9a48ce2de8656d9eed34450dadbb6fd34caa1b18aca258bba9e4b8.jpg)


# To configure the client FortiGate (FGT-A):

1. Configure the IPsec tunnels: 

```txt
config vpn ipsec phase1-interface edit "client1" set interface "port1" set peertype any set net-device disable set aggregate-member enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.200.4 set psksecret \*\*\*\*\*\*\* next edit "client2" set interface "wan1" set peertype any set net-device disable set aggregate-member enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 173.1.1.1 set psksecret \*\*\*\*\*\*\* next end 
```

2. Configure an aggregate of the IPsec tunnels: 

```txt
config system ipsec-aggregate edit "agg1" set member "client1" "client2" next end 
```

3. Configure the location ID: 

```txt
config system settings set location-id 1.1.1.1 end 
```

# To configure the server FortiGate (FGT-B):

# 1. Configure the IPsec tunnels:

```txt
config vpn ipsec phase1-interface edit "server1" set type dynamic set interface "mgmt1" set peertype any set net-device disable set aggregate-member enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set dpd on- idle set psksecret \*\*\*\*\*\*\*\*\* set dpd-retryinterval 60 next edit "server2" set type dynamic set interface "port27" set peertype any set net-device disable set aggregate-member enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set dpd on- idle set psksecret \*\*\*\*\*\*\*\*\* set dpd-retryinterval 60 next end config vpn ipsec phase2-interface edit "server1" set phase1name "server1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next edit "server2" set phase1name "server2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 next end 
```

# 2. Configure an aggregate of the IPsec tunnels:

```txt
config system ipsec-aggregate edit "server" set member "server1" "server2" next end 
```

# 3. Configure a firewall policy:

```txt
config firewall policyedit1 
```

```txt
set srcintf "server"  
set dstintf "port9"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

# To check the IPsec tunnel and aggregate state:


1. List all of the VPN tunnels:


FGDocs # diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
name $\equiv$ server1 ver $= 1$ serial $= 1$ 172.16.200.4:500->0.0.0.0:500 tun_id $= 1$ .0.0.0 dst_mtu $= 0$ dpd-link $=$ on   
remote_location $= 0$ .0.0.0 weight $= 1$ bound_if $= 4$ lgwy-static/1 tun=tunnel/15 mode=dialup/2 encaps $\equiv$ none/4616 options[1208] $\equiv$ npu frag-   
rfc acceptTraffic $= 1$ overlay_id $= 0$ proxyid_num $= 0$ child_num $= 2$ refcnt $= 4$ ilast $= 14210$ oblast $= 14210$ ad $= /0$ stat: rxp $= 798921$ txp $= 819074$ rxb $= 121435992$ txb $= 68802216$ dpd: mode $\equiv$ on-idle on $= 0$ idle $= 60000\mathrm{ms}$ retry $= 3$ count $= 0$ seqno $= 0$ natt: mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ run_tally $= 0$ name $\equiv$ server2 ver $= 1$ serial $= 2$ 173.1.1.1:500->0.0.0.0:500 tun_id $= 2$ .0.0.0 dst_mtu $= 0$ dpd-link $\equiv$ on   
remote_location $= 0$ .0.0.0 weight $= 1$ bound_if $= 17$ lgwy-static/1 tun=tunnel/15 mode $\equiv$ dialup/2 encap $\equiv$ none/4616 options[1208] $\equiv$ npu frag-   
rfc acceptTraffic $= 1$ overlay_id $= 0$ proxyid_num $= 0$ child_num $= 1$ refcnt $= 3$ ilast $= 14177$ oblast $= 14177$ ad $= /0$ stat: rxp $= 836484$ txp $= 819111$ rxb $= 137429352$ txb $= 80046050$ dpd: mode $\equiv$ on-idle on $= 0$ idle $\equiv 60000\mathrm{ms}$ retry $= 3$ count $= 0$ seqno $= 0$ natt: mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ run_tally $= 0$ name $\equiv$ server1_0 ver $= 1$ serial $= 8$ 172.16.200.4:500->172.16.200.1:500 tun_id $= 172.16.200.1$ dst_   
mtu $\equiv$ 1500 dpd-link $\equiv$ on remote_location $\coloneqq 1.$ .1.1.1 weight $\equiv 1$ bound_if $\equiv 4$ lgwy-static/1 tun=tunnel/15 mode $\equiv$ dial_inst/3 encap $\equiv$ none/4744 options[1288] $\equiv$ npu   
rgwy-chg frag-rfc run_state $\equiv 0$ acceptTraffic $\equiv 1$ overlay_id $= 0$ parent $\equiv$ server1 index $= 0$ proxyid_num $= 1$ child_num $= 0$ refcnt $= 5$ ilast $= 45$ oblast $= 45$ ad $= /0$ stat: rxp $= 17176$ txp $= 17176$ rxb $= 2610752$ txb $= 1442784$ dpd: mode $\equiv$ on-idle on $= 1$ idle $\equiv 60000\mathrm{ms}$ retry $= 3$ count $= 0$ seqno $= 12$ natt: mode $\equiv$ none draft $\equiv 0$ interval $\equiv 0$ remote_port $\equiv 0$ proxyid $\equiv$ server1 proto $\equiv 0$ sa $| = |$ ref $\equiv |^{*}$ serial $\equiv |^{*}$ add-route src: O:O.O.O.O-255.255.255.255:O dst: O:1O.1.1Oo.0-1O.1.1Oo.255:O 

```txt
SA: ref=3 options=2a6 type=00 soft=0 mtu=1438 expire=42342/0B replaywin=2048 seqno=4319 esn=0 replaywin_lastseq=00004319 itn=0 qat=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=43186/43200  
dec: spi=0aef2a07 esp=aes key=16 12738c8a1db02c23bfed73eb3615a5a1 ah=sha1 key=20 0f3edd28e3165d184292b4cd397a6edeef9d20dc  
enc: spi=2cb75665 esp=aes key=16 982b418e40f0bb18b89916d8c92270c0 ah=sha1 key=20 08cbf9bf78a968af5cd7647dfa2a0db066389929  
dec: pkts/bytes=17176/1442784, enc: pkts/bytes=17176/2610752  
npu_flag=00 npu_rgwy=172.16.200.1 npu_lgwy=172.16.200.4 npu_solid=6 dec_npuid=0 enc_npuid=0 
```

```txt
name=server1_1 ver=1 serial=a 172.16.200.4:500->172.16.200.3:500 tun_id=172.16.200.3 dst_mtu=0  
dpd-link=on remote_location=2.2.2.2 weight=1  
bound_if=4 lgwy=static/1 tun=tunnel/15 mode=dial_inst/3 encaps=none/4744 options[1288]=npu  
rgwy-chg frag-rfc run_state=0 acceptTraffic=1 overlay_id=0 
```

```ini
parent=server1 index=1  
proxyid_num=1 child_num=0 refcnt=5 ilast=27 olast=27 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=server1 proto=0 sa=1 ref=2 serial=1 add-route  
src: 0:0.0.0.0-255.255.255.255:0  
dst: 0:0.0.0.0-255.255.255.255:0  
SA: ref=3 options=2a6 type=00 soft=0 mtu=1280 expire=43167/0B replaywin=2048  
seqno=1 esn=0 replaywin_lastseq=0000000 itn=0 qat=0 hash_search_len=1  
life: type=01 bytes=0/0 timeout=43187/43200  
dec: spi=0aef2a0a esp=aes key=16 4b7a17ba9d239e4ae5fe95ec100fca8b  
ah=sha1 key=20 7d3e058088f21e0c4f1c13c297293f06c8b592e7  
enc: spi=7e961809 esp=aes key=16 ecd1aa8657c5a509662aed45002d3990  
ah=sha1 key=20 d159e06c1cf0ded18a4e4ac86cbe5aa0315c21c9  
dec: pkts/bytes=0/0, enc: pkts/bytes=0/0  
npu_flag=00 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.4 npu_solid=9 dec_npuid=0 enc_npuid=0 
```

```shell
name=server2_0 ver=1 serial=7 173.1.1.1:500->11.101.1.1:500 tun_id=11.101.1.1 dst_mtu=1500  
dpd-link=on remote_location=1.1.1.1 weight=1  
bound_if=17 lgwy=static/1 tun=tunnel/15 mode=dial_inst/3 encaps=none/4744 options[1288]=npur  
rgwy-chg frag-rfc run_state=0 acceptTraffic=1 overlay_id=0 
```

```txt
parent = server2 index = 0
proxyid_num = 1 child_num = 0 refcnt = 5 ilast = 45 olast = 45 ad = /0
stat: rxp = 16001 txp = 17179 rxb = 2113664 txb = 1594824
dpd: mode = on-idle on = 1 idle = 60000ms retry = 3 count = 0 seqno = 12
natt: mode = none draft = 0 interval = 0 remote_port = 0
proxyid = server2 proto = 0 sa = 1 ref = 2 serial = 1 add-route
src: 0:0.0.0.0 -255.255.255.255:0
dst: 0:10.1.100.0 -10.1.100.255:0
SA: ref = 6 options = 2a6 type = 00 soft = 0 mtu = 1438 expire = 42342/0B replaywin = 2048
seqno = 431a esn = 0 replaywin_lastseq = 00003e80 itn = 0 qat = 0 hash_search_len = 1
life: type = 01 bytes = 0/0 timeout = 43185/43200
dec: spi = 0aef2a08 esp = aes key = 16 394d4e444e90ccb5184e744d49aabe3c
    ah = sha1 key = 20 faabeea35c2b9b847461cbd263c4856cfb679f342
enc: spi = 2cb75666 esp = aes key = 16 0b3a2fbac4d5610670843fa1925d1207 
```

```txt
ah=sha1 key=20 97e99beff3d8f61a8638f6ef887006a9c323acd4  
dec:pkts/bytes=16001/2113596, enc:pkts/bytes=17179/2762792  
npu_flag=03 npu_rgwy=11.101.1.1 npu_lgwy=173.1.1.1 npu_solid=7 dec_npuid=1 enc_npuid=1 
```

2. List the IPsec aggregate members: 

```txt
diagnose sys ipsec-aggregate list server   
members(3): server1_1 server1_0 server2_0 
```

3. In the GUI, go to Dashboard $>$ Network and expand the IPsec widget to review the traffic distributed over the aggregate members: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/6d0d0eeb425f61cdcece431feeb4997a34378fa81d1ef2067cd59ababe161517.jpg)


# Packet distribution for aggregate static IPsec tunnels in SD-WAN

This is a sample configuration of aggregating IPsec tunnels by using per-packet load-balancing. 

For example, a customer has two ISP connections, wan1 and wan2. On each FortiGate, two IPsec VPN interfaces are created. Next, an ipsec-aggregate interface is created and added as an SD-WAN member. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f8a87af4c0c88100b86932759e0a0fafec022c0db558c68ef9ce8b4f4d4fa4d0.jpg)


# Configuring FortiGate 1

To create two IPsec VPN interfaces: 

```txt
config vpn ipsec phase1-interface edit "vd1-p1" set interface "wan1" 
```

```txt
set peertype any set net-device disable set aggregate-member enable set proposal aes256-sha256 set dhgrp 14 set remote-gw 172.16.201.2 set psksecret ftnt1234 next edit "vd1-p2" set interface "wan2" set peertype any set net-device disable set aggregate-member enable set proposal aes256-sha256 set dhgrp 14 set remote-gw 172.16.202.2 set psksecret ftnt1234 next end 
```

```txt
config vpn ipsec phase2-interface edit "vd1-p1" set phase1name "vd1-p1" next edit "vd1-p2" set phase1name "vd1-p2" next end 
```


To create an IPsec aggregate interface:


```txt
config system ipsec-aggregate  
edit "agg1"  
set member "vd1-p1" "vd1-p2"  
set algorithm L3  
next  
end 
```

```txt
config system interface  
edit "agg1"  
set vdom "root"  
set ip 172.16.11.1 255.255.255.255  
set allowaccess ping  
set remote-ip 172.16.11.2 255.255.255.255  
end 
```


To configure the firewall policy:


```txt
config firewall policyedit1 
```

```txt
set name "1"  
set srcintf "dmz"  
set dstintf ""virtual-wan-link""  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
end 
```


To configure SD-WAN:


```txt
config system sdwan  
set status enable  
config members  
edit 1  
set interface "agg1"  
set gateway 172.16.11.2  
next  
end  
end 
```

# Configuring FortiGate 2


To create two IPsec VPN interfaces:


```txt
config vpn ipsec phase1-interface edit "vd2-p1" set interface "wan1" set peertype any set net-device disable set proposal aes256-sha256 set dhgrp 14 set remote-gw 172.16.200.1 set psksecret ftnt1234 next edit "vd2-p2" set interface "wan2" set peertype any set net-device disable set proposal aes256-sha256 set dhgrp 14 set remote-gw 172.16.203.1 set psksecret ftnt1234 next end 
```

```txt
config vpn ipsec phase2-interface edit "vd2-p1" set phase1name "vd2-p1" next edit "vd2-p2" set phase1name "vd2-p2" next end 
```


To create an IPsec aggregate interface:


```txt
config system ipsec-aggregate  
edit "agg2"  
set member "vd2-p1" "vd2-p2"  
set algorithm L3  
next  
end 
```

```txt
config system interface  
edit "agg2"  
set vdom "root"  
set ip 172.16.11.2 255.255.255.255  
set allowaccess ping  
set remote-ip 172.16.11.1 255.255.255.255  
next  
end 
```


To configure the firewall policy:


```txt
config firewall policy  
edit 1  
set name "1"  
set srcintf "dmz"  
set dstintf ""virtual-wan-link""  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set nat enable  
next  
end 
```


To configure SD-WAN:


```txt
config system sdwan  
set status enable  
config members  
edit 1  
set interface "agg2" 
```

```txt
set gateway 172.16.11.1 next end end 
```

# Related diagnose commands

# To display aggregate IPsec members:

diagnose sys ipsec-aggregate list agg1 algo $= 13$ member $= 2$ run_tally $= 2$ members: vd1-p1 vd1-p2 

# To check the VPN status:

# diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
name=vd1-p1 ver=1 serial=2 172.16.200.1:0->172.16.201.2:0 tun_id=172.16.201.2 dst_mtu=0   
bound_if=10 lgwy=static/1 tun=intf/0 mode=auto/1 encaps=none/520 options[0208]=npu frag-rfc run_ state=1 acceptTraffic $\coloneqq$ 0   
proxyid_num $=$ 1 child_num $=$ 0 refcnt $= 5$ ilast $= 15$ olast $= 676$ ad $= /0$ stat: rxp $=$ 0 txp $=$ 0 rxb $=$ 0 txb $=$ 0   
dpd: mode=on-demand on=1 idle $= 20000ms$ retry $= 3$ count $= 0$ seqno $=$ 0   
natt: mode=none draft $=$ 0 interval $=$ 0 remote_port $=$ 0   
proxyid=vd1-p1 proto $=$ 0 sa $=$ 0 ref $=$ 1 serial $=$ 1 src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0   
name=vd1-p2 ver=1 serial=3 172.16.203.1:0->172.16.202.2:0 tun_id=172.16.202.2 dst_mtu=1500   
bound_if=28 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encap $\equiv$ none/520 options[0208]=npu frag-rfc run_ state=1 acceptTraffic $\coloneqq$ 1   
proxyid_num $=$ 1 child_num $=$ 0 refcnt $= 12$ ilast $= 1$ olast $= 1$ ad $= /0$ stat: rxp $=$ 1 tsp $=$ 1686 rxb $=$ 16602 txb $=$ 111717   
dpd: mode=on-demand on=1 idle $=$ 20000ms retry $= 3$ count $=$ 0 seqno $=$ 0   
natt: mode=none draft $=$ 0 interval $=$ 0 remote_port $=$ 0   
proxyid=vd1-p2 proto $=$ 0 sa $=$ 1 ref $=$ 9 serial $=$ 1 src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0   
SA: ref=4 options $\equiv$ 10226 type $\equiv$ 0 soft $\equiv$ 0 mtu $\equiv$ 1438 expire $\equiv$ 42164/OB replaywin $\equiv$ 2048 seqno $\equiv$ 697 esn $\equiv$ 0 replaywin_lastseq $\equiv$ 00000002 itn $\equiv$ 0 qat $\equiv$ 0 life: type $\equiv$ 01 bytes $\equiv$ 0/0 timeout $\equiv$ 42902/43200 dec: spi=f6ae9f83 esp=aes key $\equiv$ 16 f6855c72295e3c5c49646530e6b96002 ah $\equiv$ sha1 key $= 2\bar{v}$ f983430d6c161d0a4cd9o07c7aeo57f1ffo11334 enc: spi $\equiv$ 8c72ba1a esp=aes key $\equiv$ 16 633o8c532a6ca5c5765f6a9a6O34427 ah $\equiv$ sha1 key $= 2\bar{v}$ e5fe385ed5fOf6a33f1d5O76O1b15743a8c7O187 

dec:pkts/bytes=1/16536, enc:pkts/bytes=1686/223872 

npu_flag $\mathtt { \Gamma } = \mathtt { \Theta } 2$ npu_rgwy=172.16.202.2 npu_lgwy=172.16.203.1 npu_selid=2 dec_npuid=1 enc_npuid=0 

# Packet distribution for aggregate IPsec tunnels using weighted round robin

A weighted round robin algorithm can be used for IPsec aggregate tunnels to distribute traffic by the weight of each member tunnel. 

In this example, the FortiGate has two IPsec tunnels put into IPsec aggregate. Traffic is distributed among the members, with one third over tunnel1, and two thirds over tunnel2. To achieve this, the weighted round robin algorithm is selected, tunnel1 is assigned a weight of 10, and tunnel2 is assigned a weight of 20. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e204cd71e768f10fc032bccfafae600d9eb17dffc869b6ff3d159951c6148d60.jpg)


# To create the IPsec aggregate in the GUI:

1. Go to $V P N > I P s e c$ Tunnels and click Create New $>$ IPsec Tunnel. 

2. Complete the wizard to create the tunnel1 and tunnel2 custom IPsec tunnels. Ensure that Aggregate member is Enabled for each tunnel under the Network $>$ Advanced section. 

3. Go to $V P N > I P s e c$ Tunnels and click Create New $>$ IPsec Aggregate. 

4. Enter a name for the aggregate, such as agg1, and ensure that Algorithm is Weighted Round Robin. 

5. Add tunnel1 as an aggregate members, and set Weight to 10. 

6. Add tunnel2 as a second aggregate members, and set its Weight to 20. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/9d887d91e2fd05f4e47edc31232141892ddb42c44019b091b7239be36c31381e.jpg)


7. Click OK. 

8. To view and monitor the aggregate tunnel statistics, go to the IPsec widget on the Network dashboard. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8e8791808b7a95df4595a6e541d452e9bab0d3609dcb524250785fd4ef4f9767.jpg)


# To create the IPsec aggregate in the CLI:

1. Create the tunnel1 and tunnel2 custom IPsec tunnels with aggregate-member enabled and aggregateweight set for both tunnels: 

```txt
config vpn ipsec phase1-interface edit "tunnel1" ... set aggregate-member enable set aggregate-weight 10 ... next edit "tunnel2" ... set aggregate-member enable set aggregate-weight 20 ... next end 
```

2. Create the IPsec aggregate: 

```txt
config system ipsec-aggregate  
edit "agg1"  
set member "tunnel1" "tunnel2"  
set algorithm weighted-round-robin next  
end 
```

# Redundant hub and spoke VPN

A redundant hub and spoke configuration allows VPN connections to radiate from a central FortiGate unit (the hub) to multiple remote peers (the spokes). Traffic can pass between private networks behind the hub and private networks behind the remote peers. Traffic can also pass between remote peer private networks through the hub. 

This is a sample configuration of hub and spoke IPsec VPN. The following applies for this scenario: 

l The spokes have two WAN interfaces and two IPsec VPN tunnels for redundancy. 

l The secondary VPN tunnel is up only when the primary tunnel is down by dead peer detection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b9a04029af2ed923202acc506510266c8473bdc6591505d81fcdba220386523a.jpg)


Because the GUI can only complete part of the configuration, we recommend using the CLI. 

# To configure redundant hub and spoke VPN using the FortiOS CLI:

1. Configure the hub. 

a. Configure the WAN, internal interface, and static route: 

```txt
config system interface  
edit "port13"  
set alias "WAN"  
set ip 172.16.202.1 255.255.255.0  
next  
edit "port9"  
set alias "Internal"  
set ip 172.16.101.1 255.255.255.0  
next  
end  
config router static  
edit 1  
set gateway 172.16.202.2  
set device "port13"  
next  
end 
```

b. Configure the IPsec phase1-interface and phase2-interface: 

```txt
config vpn ipsec phase1-interface edit "hub" set type dynamic set interface "port13" set peertype any 
```

```txt
set net-device enable  
set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1  
set dpd on-idle  
set psksecret sample  
set dpdRetryinterval 60  
next  
end  
config vpn ipsec phase2-interface  
edit "hub"  
set phase1name "hub"  
set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm  
aes256gcm chacha20poly1305  
next  
end 
```

c. Configure the firewall policy: 

```txt
config firewall policy  
edit1 set name"spoke-hub" set srcintf"hub" set dstintf"port9" set srcaddr"all" set dstaddr"172.16.101.0" set action accept set schedule"always" set service "ALL" next  
edit2 set name"spoke-spoke" set srcintf"hub" set dstintf"hub" set srcaddr"All" set dstaddr"All" set action accept set schedule"always" set service "ALL" next  
end 
```

2. Configure the spokes. 

a. Configure the WAN, internal interface, and static route: 

i. Configure Spoke1: 

```txt
config system interface  
edit "port1"  
set ip 172.16.200.1 255.255.255.0  
next  
edit "wan1"  
set mode dhcp  
set distance 10 
```

```txt
setpriority 100   
next edit "dmz" set ip 10.1.100.1 255.255.255.0   
next   
end   
config router static edit 1 set gateway 172.16.200.2 set device "port1"   
next   
end 
```


ii. Configure Spoke2:


```txt
config system interface edit "wan1" set ip 172.16.200.3 255.255.255.0 next edit "wan2" set mode dhcp set distance 10 set priority 100 next edit "lan1" set ip 192.168.4.1 255.255.255.0 next end config router static edit 1 set gateway 172.16.200.2 set device "wan1" next end 
```

b. Configure IPsec phase1-interface and phase2-interface: 

i. Configure Spoke1: 

```txt
config vpn ipsec phase1-interface edit "primary" set interface "port1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.202.1 set psksecret sample next edit "secondary" set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 
```

```txt
set remote-gw 172.16.202.1  
set monitor "primary"  
set psksecret sample  
next  
end  
config vpn ipsec phase2-interface  
edit "primary"  
set phase1name "primary"  
set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm  
aes256gcm chacha20poly1305  
set auto-negotiate enable  
set src-subnet 10.1.100.0 255.255.255.0  
next  
edit "secondary"  
set phase1name "secondary"  
set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm  
aes256gcm chacha20poly1305  
set auto-negotiate enable  
set src-subnet 10.1.100.0 255.255.255.0  
next  
end 
```


ii. Configure Spoke2:


```txt
config vpn ipsec phase1-interface edit "primary" set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.202.1 set psksecret sample next edit "secondary" set interface "wan2" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set remote-gw 172.16.202.1 set monitor "primary" set psksecret sample next end config vpn ipsec phase2-interface edit "primary" set phase1name "primary" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable set src-subnet 192.168.4.0 255.255.255.0 next edit "secondary" 
```

```txt
set phase1name "secondary" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable set src-subnet 192.168.4.0 255.255.255.0 next end 
```

c. Configure the firewall policy: 

i. Configure Spoke1: 

```txt
config firewall policy  
edit 1  
set srcintf "dmz"  
set dstintf "primary" "secondary"  
set srcaddr "10.1.100.0"  
set dstaddr "172.16.101.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

ii. Configure Spoke2: 

```txt
config firewall policy  
edit 1  
set srcintf "lan1"  
set dstintf "primary" "secondary"  
set srcaddr "192.168.4.0"  
set dstaddr "172.16.101.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

d. Configure the static route: 

i. Configure Spoke1: 

```txt
config router static  
edit 3  
set dst 172.16.101.0 255.255.255.0  
set distance 1  
set device "primary"  
next  
edit 4  
set dst 172.16.101.0 255.255.255.0  
set distance 3  
set device "secondary"  
next  
end 
```

# ii. Configure Spoke2:

```txt
config router static  
edit 3  
set dst 172.16.101.0 255.255.255.0  
set distance 1  
set device "primary"  
next  
edit 4  
set dst 172.16.101.0 255.255.255.0  
set distance 3  
set device "secondary"  
next  
end 
```

# 3. Run diagnose and get commands.

a. Run the Spoke1 # diagnose vpn tunnel list command. The system should return the following: 

name=primary ver=1 serial=1 172.16.200.1:0-&gt;172.16.202.1:0 tun_id=172.16.202.1   
bound_if=11 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encap $\equiv$ none/528 options[0210]=create_dev frag-rfc acceptTraffic=1   
proxyid_num=1 child_num $\equiv$ 0 refcnt=15 ilast $\equiv$ 0 olast $\equiv$ 0 ad $=$ /0   
stat: rxp=1879 txp=1881 rxb=225480 txb=112860   
dpd:mode $\equiv$ on-demand on=1 idle $=$ 20000ms retry $=$ 3 count $\equiv$ 0 seqno $\equiv$ 1   
natt:mode $\equiv$ none draft $\equiv$ 0 interval $\equiv$ 0 remote_port $\equiv$ 0   
proxyid $\equiv$ primary proto $\equiv$ 0 sa=1 ref $\equiv$ 2 serial=2 auto-negotiate src:0:10.1.100.0/255.255.255.0:0 dst:0:0.0.0.0/0.0.0.0:0 SA:ref $\equiv$ 3 options=18227 type $\equiv$ 00 soft $\equiv$ 0 mtu=1438 expire $\equiv$ 41002/OB replaywin $=$ 2048 seqno $=$ 758 esn $\equiv$ 0 replaywin_lastseq $\equiv$ 00000758 itn $\equiv$ 0 life: type $\equiv$ 01 bytes $=$ 0/0 timeout $=$ 42901/43200 dec: spi $\equiv$ 0908732f esp $\equiv$ aes key $=$ 16   
20770dfe67ea22dd8ec32c44d84ef4d5 ah $\equiv$ sha1 key $=$ 20 edc89fc2ec06309ba13de95e7e486f9b795b8707 enc: spi=a1d9eed1 esp $\equiv$ aes key $=$ 16 8eeeea2526fba062e680d941083c8b5d1 ah $\equiv$ sha1 key $=$ 20 f0f5deaf88b2a69046c3154e9f751739b3f411f5 dec:pkts/bytes $=$ 1879/112740,enc:pkts/bytes $=$ 1879/225480   
name=secondary ver=1 serial=2 172.17.200.1:0-&gt;172.16.202.1:0 tun_id $=$ 172.16.202.1   
bound_if $=$ 5 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/528 options[0210]=create_dev frag-rfc acceptTraffic $\equiv$ 0   
proxyid_num=1 child_num $\equiv$ 0 refcnt=10 ilast $\equiv$ 1892 olast $=$ 1892 ad $=$ /O stat: rxp $=$ 0 txp $=$ 0 rxb $=$ 0 txb $=$ 0   
dpd:mode $\equiv$ on-demand on=0 idle $=$ 20000ms retry $=$ 3 count $\equiv$ 0 seqno $\equiv$ 0   
natt:mode $\equiv$ none draft $\equiv$ 0 interval $\equiv$ 0 remote_port $\equiv$ 0   
proxyid=secondary proto $\equiv$ 0 sa=O ref $\equiv$ 2 serial=2 auto-negotiate src: 0:10.1.100.0/255.255.255.0:O dst: 0:0.0.0.0/0.0.0.0:O 

b. Run the Spoke1 # get router info routing-table static command. The system should return the following: 

```txt
Routing table for VRF=0  
S 172.16.101.0/24 [1/0] is directly connected, primary 
```

# ADVPN

Auto-Discovery VPN (ADVPN) allows the central hub to dynamically inform spokes about a better path for traffic between two spokes. 

The following topics provide instructions on configuring ADVPN: 

l IPsec VPN wizard hub-and-spoke ADVPN support on page 2924 

l ADVPN with BGP as the routing protocol on page 2928 

l ADVPN with OSPF as the routing protocol on page 2938 

l ADVPN with RIP as the routing protocol on page 2948 

l UDP hole punching for spokes behind NAT on page 2958 

# IPsec VPN wizard hub-and-spoke ADVPN support

When using the IPsec VPN wizard to create a hub and spoke VPN, multiple local interfaces can be selected. At the end of the wizard, changes can be reviewed, real-time updates can be made to the local address group and tunnel interface, and easy configuration keys can be copied for configuring the spokes. 

When editing a VPN tunnel, the Hub & Spoke Topology section provides access to the easy configuration keys for the spokes, and allows you to add more spokes. 

This example shows the configuration of a hub with two spokes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8b8b1300f626fa6e1880e84b71f7c09514f71be6ee2de9b4b982b620834388a8.jpg)


# To configure the hub:

1. Go to VPN > IPsec Wizard. 

2. Go through the steps of the wizard: 

a. VPN Setup: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/57c77af1c0a5d8ba73f0b82c75dd8ebb70c253607c2538cad12b82cc3df4647d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8fbb2b4504690196715368649d706f45365ce5ee1ebc55b81b76d5f6309ef8db.jpg)


b. Authentication: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/fbdc9391abe4b70c65fcdd19ce24409a88f9a0086c7f6ea86d8977377b37a177.jpg)


c. Tunnel Interface: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f15e54b251994d4259367faaf27d69dc6d470336fcf7305c3d07c7d57ef7dd2b.jpg)


d. Policy & Routing: 

Multiple local interfaces and subnets can be configured. 

<table><tr><td>Local AS</td><td>65400</td></tr><tr><td rowspan="2">Local interface</td><td>port3</td></tr><tr><td>port4</td></tr><tr><td rowspan="2">Local subnets</td><td>174.16.101.0/24</td></tr><tr><td>173.1.1.0/24</td></tr><tr><td>Spoke #1 tunnel IP</td><td>10.10.1.3</td></tr><tr><td>Spoke #2 tunnel IP</td><td>10.10.1.4</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/193d397649b3fc808346f68d977ccee0a3e219fb0d73e8d47411ec7838706726.jpg)


# e. Review Settings:

Confirm that the settings look correct, then click Create. 

# 3. The summary shows details about the set up hub:

l The Local address group and Tunnel interface can be edited directly on this page. 

l Spoke easy configuration keys can be used to quickly configure the spokes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/007f1c2f39bef6a0413544baab0fab46157bd845d10192cbdaf0f8c050eb9aab.jpg)


# 4. Click Show Tunnel List to go to VPN > IPsec Tunnels.

# 5. Edit the VPN tunnel to add more spokes and to copy the spokes' easy configuration keys.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e6e500808559834d816dba0ae0810a52c76184178f554383f3af001c9351edcd.jpg)


# To configure the spokes:

1. Go to VPN > IPsec Wizard. 

2. On the VPN Setup page of the wizard, enter the following: 

<table><tr><td>Name</td><td>spoke1</td></tr><tr><td>Template Type</td><td>Hub-and-Spoke</td></tr><tr><td>Role</td><td>Spoke</td></tr></table>

3.  In the Easy configuration key field, paste the Spoke #1 key from the hub FortiGate, click Apply, then click Next. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ebb72dc0fc6ac70c651bbfa6e824b185d3c3e7e1c541ac4c2587938c1e47d4ce.jpg)


4. Adjust the Authentication settings as required, enter the Pre-shared key, then click Next. 

5. Adjust the Tunnel Interface settings as required, then click Next. 

6. Configure the Policy & Routing settings, then click Next: 

<table><tr><td>Local interface</td><td>wan2</td></tr><tr><td>Local subnets</td><td>10.1.100.0/24</td></tr><tr><td colspan="2">VPN Creation Wizard</td></tr><tr><td>VPN Setup</td><td>Authentication Tunnel Interface Policy &amp; Routing Review Settings</td></tr><tr><td>Local AS</td><td>65400</td></tr><tr><td>Local Interface</td><td>wan2 +</td></tr><tr><td>Local subnets</td><td>10.1.100.0/24</td></tr><tr><td>Hub #1 tunnel IP</td><td>10.10.1.1 Change</td></tr><tr><td></td><td>+</td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td>&lt; Back Next &gt; Cancel</td></tr></table>

7. Review the settings, then click Create. 

8. The summary shows details about the set up spoke. The Local address group and Tunnel interface can be edited directly on this page. 

9. Follow the same steps to configure the second spoke. 

# To check that the tunnels are created and working:

1. On the hub FortiGate, go to Dashboard $>$ Network and expand the IPsec widget. The tunnels to the spokes are established. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/a2013d1902b001bb9961598fdca957af8104a7fdaffe6c7c32e9f44d808d0f47.jpg)


2. On a spoke, go to Dashboard $>$ Network and expand the IPsec widget. The tunnel to the hub and the spoke to spoke shortcut are established. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/80f002400356bb3126a9fdb6eada13d8a92fe8a7a97c5c73b4dcd3dbd3805e52.jpg)


# ADVPN with BGP as the routing protocol

This is a sample configuration of ADVPN with BGP as the routing protocol. The following options must be enabled for this configuration: 

l On the hub FortiGate, IPsec phase1-interface net-device disable must be run. 

l IBGP must be used between the hub and spoke FortiGates. 

l bgp neighbor-group/neighbor-range must be reused. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/6d738a930ad306a3d6874772b9159b8e3f878459307cbc789c1d2f769d416455.jpg)


# To configure ADVPN with BGP as the routing protocol using the CLI:

1. Configure hub FortiGate WAN interface, internal interface, and a static route: 

```txt
config system interface edit "port9" 
```

```txt
set alias"WAN" set ip 22.1.1.1 255.255.255.0 next edit "port10" set alias"Internal" set ip 172.16.101.1 255.255.255.0 next end config router static edit 1 set gateway 22.1.1.2 set device "port9" next end 
```

2. Configure the hub FortiGate: 

a. Configure the hub FortiGate IPsec phase1-interface and phase2-interface: 

```txt
config vpn ipsec phase1-interface edit "advpn-hub" set type dynamic set interface "port9" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 3des-sha256 aes128-sha1 aes256-sha1 3des-sha1 set add-route disable set dpd on-idle set auto-discovery-sender enable set psksecret sample set dpdRetryinterval 5 next end config vpn ipsec phase2-interface edit "advpn-hub" set phase1name "advpn-hub" set proposal aes128-sha1 aes256-sha1 3des-sha1 aes128-sha256 aes256-sha256 3des-sha256 next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/666fc597977941ddc534977adecaf2c00fa46feb4aca8f34de5f63953bcd83a6.jpg)


When net-device is disabled, a tunnel ID is generated for each dynamic tunnel. This ID, in the form of an IP address, is used as the gateway in the route entry to that tunnel. The tunnel-search option is removed in FortiOS 7.0.0 and later. 

b. Configure the hub FortiGate firewall policy: 

```txt
config firewall policy  
edit 1  
set name "spoke2hub" 
```

```tcl
set srcintf "advpn-hub"  
set dstintf "port10"  
set srcaddr "all"  
set dstaddr "172.16.101.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set name "spoke2spoke"  
set srcintf "advpn-hub"  
set dstintf "advpn-hub"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

c. Configure the hub FortiGate's IPsec tunnel interface IP address: 

```batch
config system interface edit "advpn-hub1" set ip 10.10.10.254 255.255.255.255 set remote-ip 10.10.10.253 255.255.255.0 next end 
```

d. Configure the hub FortiGate's BGP: 

```txt
config router bgp  
set as 65412  
config neighbor-group  
edit "advpn"  
    set link-down-failover enable  
    set remote-as 65412  
    set route-reflector-client enable  
    next  
end  
config neighbor-range  
edit 1  
    set prefix 10.10.10.0 255.255.255.0  
    set neighbor-group "advpn"  
    next  
end  
config network  
edit 1  
    set prefix 172.16.101.0 255.255.255.0  
    next  
end 
```

3. Configure the spoke FortiGates: 

a.  Configure the spoke FortiGates' WAN, internal interfaces, and static routes: 

i. Configure Spoke1: 

```txt
config system interface edit "wan1" set alias "primary_WAN" set ip 15.1.1.2 255.255.255.0 next edit "wan2" set alias "secondary_WAN" set ip 12.1.1.2 255.255.255.0 next edit "internal" set ip 10.1.100.1 255.255.255.0 next end config router static edit 1 set gateway 12.1.1.1 set device "wan2" set distance 15 next edit 2 set gateway 15.1.1.1 set device "wan1" next end 
```

ii. Configure the Spoke2: 

```txt
config system interface edit "wan1" set alias "primary_WAN" set ip 13.1.1.2 255.255.255.0 next edit "wan2" set alias "secondary_WAN" set ip 17.1.1.2 255.255.255.0 next edit "internal" set ip 192.168.4.1 255.255.255.0 next end config router static edit 1 set gateway 17.1.1.1 set device "wan2" set distance 15 next edit 2 set gateway 13.1.1.1 
```

```txt
set device "wan1" next end 
```

b. Configure the spoke FortiGates' IPsec phase1-interface and phase2-interface: 

i. Configure Spoke1: 

```txt
config vpn ipsec phase1-interface edit "spoke1" set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idle set auto-discovery-receiver enable set remote-gw 22.1.1.1 set psksecret sample set dpdRetryinterval 5 next edit "spoke1 backups" set interface "wan2" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idele set auto-discovery-receiver enable set remote-gw 22.1.1.1 set monitor "spoke1" set psksecret sample set dpdRetryinterval 5 next end config vpn ipsec phase2-interface edit "spoke1" set phase1name "spoke1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "spoke1 backups" set phase1name "spoke1 backups" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

ii. Configure Spoke2: 

```txt
config vpn ipsec phase1-interface edit "spoke2" set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idle set auto-discovery-receiver enable set remote-gw 22.1.1.1 set psksecret sample set dpdRetryinterval 5 next edit "spoke2 Backup" set interface "wan2" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idele set auto-discovery-receiver enable set remote-gw 22.1.1.1 set monitor "spoke2" set psksecret sample set dpdRetryinterval 5 next end config vpn ipsec phase2-interface edit "spoke2" set phase1name "spoke2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "spoke2 Backup" set phase1name "spoke2 Backup" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

c. Configure the spoke FortiGates' firewall policies: 

i. Configure Spoke1: 

```tcl
config firewall policy  
edit 1  
set name "outbound_advpn"  
set srcintf "internal"  
set dstintf "spoke1" "spoke1_backup"  
set srcaddr "all"  
set dstaddr "all" 
```

```txt
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set name "inbound_advpn"  
set srcintf "spoke1" "spoke1_backup"  
set dstintf "internal"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```


ii. Configure Spoke2:


```ruby
config firewall policy  
edit1 set name"outbound_advpn" set srcintf"internal" set dstintf"spoke2" "spoke2_backup" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL" next edit2 set name"inbound_advpn" set srcintf"spoke2" "spoke2 backups" set dstintf"internal" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL" next end 
```

d. Configure the spoke FortiGates' tunnel interface IP addresses: 

i. Configure Spoke1: 

```txt
config system interface  
edit "spoke1"  
set ip 10.10.10.1 255.255.255.255  
set remote-ip 10.10.10.254 255.255.255.0  
next  
edit "spoke1 backups"  
set ip 10.10.10.2 255.255.255.255  
set remote-ip 10.10.10.254 255.255.255.0 
```

```txt
next end 
```

ii. Configure Spoke2: 

```txt
config system interface edit "spoke2" set ip 10.10.10.3 255.255.255.255 set remote-ip 10.10.10.254 255.255.255.0 next edit "spoke2 Backup" set ip 10.10.10.4 255.255.255.255 set remote-ip 10.10.10.254 255.255.255.0 next end 
```

e. Configure the spoke FortiGates' BGP: 

i. Configure Spoke1: 

```txt
config router bgp  
set as 65412  
config neighbor  
edit "10.10.10.254"  
set advertisement-interval 1  
set link-down-failover enable  
set remote-as 65412  
next  
end  
config network  
edit 1  
set prefix 10.1.100.0 255.255.255.0  
next  
end 
```

ii. Configure Spoke2: 

```txt
config router bgp  
set as 65412  
config neighbor  
edit "10.10.10.254"  
set advertisement-interval 1  
set link-down-failover enable  
set remote-as 65412  
next  
end  
config network  
edit 1  
set prefix 192.168.4.0 255.255.255.0  
next  
end  
end 
```

4. Run diagnose and get commands on Spoke1 to check VPN and BGP states: 

a. Run the diagnose vpn tunnel list command on Spoke1. The system should return the following: 

list all ipsec tunnel in vd 0   
----   
name=spoke1 ver=1 serial=2 15.1.1.2:0->22.1.1.1:0 tun_id=22.1.1.1   
bound_if=7 lgwy=static/1 tun=intf/0 mode=auto/1 encaps=none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $\coloneqq$ 1   
proxyid_num=1 child_num=1 refcnt=19 ilast=1 olast=1 ad=r/2   
stat: rxp $=$ 1 txp $=$ 160 rxb $=$ 16428 txb $=$ 8969   
dpd: mode=on-idle on=1 idle $=$ 5000ms retry $=$ 3 count $=$ 0 seqno $=$ 628   
natt: mode=none draft $=$ 0 interval $=$ 0 remote_port $=$ 0   
proxyid=spoke1 proto $\equiv$ 0 sa=1 ref $=$ 6 serial=1 auto-negotiate adr src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 SA: ref $=$ 6 options $\equiv$ 1a227 type $\equiv$ 00 soft $\equiv$ 0 mtu $=$ 1438 expire $=$ 1225/OB replaywin $=$ 1024 seqno=a1 esn $\equiv$ 0 replaywin_lastseq $\equiv$ 00000002 itn $\equiv$ 0 life: type $\equiv$ 01 bytes $\equiv$ 0/0 timeout $=$ 2369/2400 dec: spi=c53a8f5b esp=aes key $\equiv$ 16 cbe88682ad896a69290027b6dd8f7162 ah $\equiv$ sha1 key $\equiv$ 20 7bb704b388f83783ac76c2ab0b6c9f7DCF78e93b enc: spi $=$ 6e3633fc esp=aes key $\equiv$ 16 1a0da3f4deed3d16becc9dda57537355 ah $\equiv$ sha1 key $\equiv$ 20 368544044bd9b82592d72476ff93d5055056da8d dec:pkts/bytes $\equiv$ 1/16364, enc:pkts/bytes $\equiv$ 160/19168 npu_flag $\equiv$ 03 npu_rgwy $=$ 22.1.1.1 npu_lgwy $=$ 15.1.1.2 npu_solid $\equiv$ 1 dec_npuid $\equiv$ 1 enc_npuid $\equiv$ 1   
name=spoke1 backupsver=1 serial=1 12.1.1.2:0->22.1.1.1:0 tun_id $=$ 22.1.1.1 bound_if $\equiv$ 6 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encaps=none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $\equiv$ 0   
proxyid_num=1 child_num $\equiv$ 0 refcnt=11 ilast $\equiv$ 0 olast $\equiv$ 0 ad=/0 stat: rxp $=$ 0 txp $=$ 0 rxb $=$ 0 txb $=$ 0 dpd: mode=on-idle on=0 idle $=$ 5000ms retry $=$ 3 count $=$ 0 seqno $=$ 0 natt: mode=none draft $\equiv$ 0 interval $\equiv$ 0 remote_port $\equiv$ 0 proxyid=spoke1 backups proto $\equiv$ 0 sa=O ref=2 serial=1 auto-negotiate adr src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:O 

b. Run the get router info bgp summary command on Spoke1. The system should return the following: 

```txt
BGP router identifier 7.7.7.7, local AS number 65412  
BGP table version is 2  
1 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS [[QualityAssurance62/MsgRcvd]]  
[[QualityAssurance62/MsgSent]] [[QualityAssurance62/TblVer]] InQ OutQ Up/Down  
State/PfxRcd  
10.10.10.254 1. 65412 143 142 1. 1. 1. 00:24:45 
```

Total number of neighbors 1 

c. Run the get router info routing-table bgp command on Spoke1. The system should return the following: 

```txt
Routing table for VRF=0  
B 172.16.101.0/24 [200/0] via 10.10.10.254, spoke1, 00:23:57  
B 192.168.4.0/24 [200/0] via 10.10.10.254, spoke1, 00:22:03 
```

d. Generate traffic between the spokes and check the shortcut tunnel and routing table. Run the diagnose vpn tunnel list command on Spoke1. The system should return the following: 

list all ipsec tunnel in vd 0   
name=spoke1 ver=1 serial=2 15.1.1.2:0->22.1.1.1:0 tun_id=22.1.1.1   
bound_if=7 lgwy=static/1 tun=intf/0 mode=auto/1 encaps=none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $\coloneqq$ 1   
proxyid_num=1 child_num=1 refcnt=19 ilast=2 olast $=$ 2 ad=r/2   
stat: rxp=1 txp=268 rxb=16428 txb=31243   
dpd:mode=on-idle on=1 idle $=$ 5000ms retry $=$ 3 count $=$ 0 seqno=714   
natt:mode=none draft $=$ 0 interval $=$ 0 remote_port $=$ 0   
proxyid=spoke1 proto $=$ 0 sa $=$ 1 ref $=$ 6 serial $=$ 1 auto-negotiate adr src:0:0.0.0.0/0.0.0.0:0 dst:0:0.0.0.0/0.0.0.0:0 SA:ref $=$ 6 options $\equiv$ 1a227 type $=$ 00 soft $=$ 0 mtu $=$ 1438 expire $=$ 345/0B replaywin $=$ 1024 seqno=10d esn $=$ 0 replaywin_lastseq $=$ 00000002 itn $=$ 0 life: type $=$ 01 bytes $=$ 0/0 timeout $=$ 2369/2400 dec: spi=c53a8f5b esp=aes key $=$ 16 cbe88682ad896a69290027b6dd8f7162 ah=sha1 key $=$ 20 7bb704b388f83783ac76c2ab0b6c9f7DCF78e93b enc: spi=6e3633fc esp=aes key $=$ 16 1a0da3f4deed3d16beccc9dda57537355 ah=sha1 key $=$ 20 368544044bd9b82592d72476ff93d5055056da8d dec:pkts/bytes $\coloneqq$ 1/16364,enc:pkts/bytes $=$ 268/48320 npu_flag $\coloneqq$ 03 npu_rgwy $\coloneqq$ 22.1.1.1 npu_lgwy $\coloneqq$ 15.1.1.2 npu_solid $\coloneqq$ 1 dec_npuid $\coloneqq$ 1 enc_npuid $\coloneqq$ 1   
name=spoke1 Backup ver=1 serial $\coloneqq$ 1 12.1.1.2:0->22.1.1.1:0 tun_id $\coloneqq$ 22.1.1.1   
bound_if $\coloneqq$ 6 lgwy=static/1 tun=intf/0 mode $\coloneqq$ auto/1 encaps $\coloneqq$ none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $\coloneqq$ 0   
proxyid_num=1 child_num $\coloneqq$ 0 refcnt $\coloneqq$ 11 ilast $\coloneqq$ 8 olast $\coloneqq$ 8 ad=/0 stat: rxp $\coloneqq$ 0 txp $\coloneqq$ 0 rxb $\coloneqq$ 0 txb $\coloneqq$ 0 dpd:mode=on-idle on=O idle $=$ 5000ms retry $=$ 3 count $\coloneqq$ O seqno $\coloneqq$ O natt:mode=none draft $\coloneqq$ O interval $\coloneqq$ O remote_port $\coloneqq$ O proxyid=spoke1 backups proto $\coloneqq$ O sa $\coloneqq$ O ref $\coloneqq$ 2 serial $\coloneqq$ 1 auto-negotiate adr src:0:0.0.0.0/0.0.0.0:0 dst:0:0.0.0.0/0.0.0.0:O   
----   
name=spoke1_0 ver=1 serial $\coloneqq$ 9 15.1.1.2:4500->13.1.1.2:4500 tun_id $\coloneqq$ 13.1.1.2 bound_if $\coloneqq$ 7 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap $\coloneqq$ none/728 options[O2d8]=npu create_dev no-sysctl rgwy-chg frag-rfc acceptTraffic $\coloneqq$ 1   
parent=spoke1 index $\coloneqq$ O 

```txt
proxyid_num=1 child_num=0 refcnt=17 ilast=4 olast=4 ad=r/2  
stat: rxp=1 txp=100 rxb=112 txb=4686  
dpd: mode=on-idle on=1 idle=5000ms retry=3 count=0 seqno=231  
natt: mode=keepalive draft=32 interval=10 remote_port=4500  
proxyid=spoke1 proto=0 sa=1 ref=5 serial=1 auto-negotiate adr  
src: 0:0.0.0.0/0.0.0.0:0  
dst: 0:0.0.0.0/0.0.0.0:0  
SA: ref=6 options=1a227 type=00 soft=0 mtu=1422 expire=447/0B replaywin=1024  
seqno=65 esn=0 replaywin_lastseq=0000002 itn=0  
life: type=01 bytes=0/0 timeout=2368/2400  
dec: spi=c53a8f5c esp=aes key=16 73fd9869547475db78851e6c057ad9b7  
ah=sha1 key=20 6ad3a5b1028f6b33c82ba494a370f13c7f462635  
enc: spi=79cb0f2b esp=aes key=16 52ab0acdc830d58c00e5956a6484654a  
ah=sha1 key=20 baa82aba4106dc60618f6fe95570728656799239  
dec: pkts/bytes=1/46, enc: pkts/bytes=100/11568  
npu_flag=03 npu_rgwy=13.1.1.2 npu_lgwy=15.1.1.2 npu_solid=5 dec_npuid=1 enc_npuid=1 
```

e. Run the get router info routing-tale bgp command. The system should return the following: 

```txt
Routing table for VRF=0  
B 172.16.101.0/24 [200/0] via 10.10.10.254, spoke1, 00:23:57  
B 192.168.4.0/24 [200/0] via 10.10.10.3, spoke1_0, 00:22:03 
```

# ADVPN with OSPF as the routing protocol

This is a sample configuration of ADVPN with OSPF as the routing protocol. The following options must be enabled for this configuration: 

l On the hub FortiGate, IPsec phase1-interface net-device enable must be run. 

l OSPF must be used between the hub and spoke FortiGates. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/af2a1212448b415dce24a35bae4e50ec70151d56057357f35531b58624af49f8.jpg)


# To configure ADVPN with OSPF as the routing protocol using the CLI:

1. Configure hub FortiGate's WAN, internal interface, and static route: 

```txt
config system interface  
edit "port9"  
set alias"WAN"  
set ip 22.1.1.1 255.255.255.0  
next  
edit "port10"  
set alias"Internal"  
set ip 172.16.101.1 255.255.255.0  
next  
end  
config router static  
edit 1  
set gateway 22.1.1.2  
set device "port9"  
next  
end 
```

2. Configure the hub FortiGate: 

a. Configure the hub FortiGate IPsec phase1-interface and phase2-interface: 

```txt
config vpn ipsec phase1-interface edit "advpn-hub" set type dynamic set interface "port9" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 3des-sha256 aes128-sha1 aes256-sha1 3des-sha1 set add-route disable set dpd on-idle set auto-discovery-sender enable set psksecret sample set dpdRetryinterval 5 next end config vpn ipsec phase2-interface edit "advpn-hub" set phase1name "advpn-hub" set proposal aes128-sha1 aes256-sha1 3des-sha1 aes128-sha256 aes256-sha256 3des-sha256 next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f7ab5a093b1e19ce9cac3bd26ced328254be43b60f3c1d5ad60ddf0915cd1152.jpg)


When net-device is disabled, a tunnel ID is generated for each dynamic tunnel. This ID, in the form of an IP address, is used as the gateway in the route entry to that tunnel. The tunnel-search option is removed in FortiOS 7.0.0 and later. 

b. Configure the hub FortiGate firewall policy: 

```txt
config firewall policy  
edit1 set name "spoke2hub" set srcintf"advpn-hub" set dstintf"port10" set srcaddr"all" set dstaddr"172.16.101.0" set action accept set schedule"always" set service"ALL" next  
edit2 set name "spoke2spoke" set srcintf"advpn-hub" set dstintf"advpn-hub" set srcaddr"All" set dstaddr"All" set action accept set schedule"always" set service"ALL" next  
end 
```

c. Configure the hub FortiGate's IPsec tunnel interface IP address: 

```batch
config system interface edit "advpn-hub1" set ip 10.10.10.254 255.255.255.255 set remote-ip 10.10.10.253 255.255.255.0 next end 
```

d. Configure the hub FortiGate's OSPF: 

```tcl
config router ospf  
set router-id 1.1.1.1  
config area  
edit 0.0.0.0  
next  
end  
config network  
edit 1  
set prefix 10.10.10.0 255.255.255.0  
next  
edit 2  
set prefix 172.16.101.0 255.255.255.0  
next  
end  
end 
```

3. Configure the spoke FortiGates: 

a.  Configure the spoke FortiGates' WAN, internal interfaces, and static routes: 

i. Configure Spoke1: 

```txt
config system interface edit "wan1" set alias "primary_WAN" set ip 15.1.1.2 255.255.255.0 next edit "wan2" set alias "secondary_WAN" set ip 12.1.1.2 255.255.255.0 next edit "internal" set ip 10.1.100.1 255.255.255.0 next end config router static edit 1 set gateway 12.1.1.1 set device "wan2" set distance 15 next edit 2 set gateway 15.1.1.1 set device "wan1" next end 
```

ii. Configure the Spoke2: 

```txt
config system interface edit "wan1" set alias "primary_WAN" set ip 13.1.1.2 255.255.255.0 next edit "wan2" set alias "secondary_WAN" set ip 17.1.1.2 255.255.255.0 next edit "internal" set ip 192.168.4.1 255.255.255.0 next end config router static edit 1 set gateway 17.1.1.1 set device "wan2" set distance 15 next edit 2 set gateway 13.1.1.1 set device "wan1" 
```

```txt
next end 
```

b. Configure the spoke FortiGates' IPsec phase1-interface and phase2-interface: 

i. Configure Spoke1: 

```txt
config vpn ipsec phase1-interface edit "spoke1" set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idle set auto-discovery-receiver enable set remote-gw 22.1.1.1 set psksecret sample set dpdRetryinterval 5 next edit "spoke1 backups" set interface "wan2" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idele set auto-discovery-receiver enable set remote-gw 22.1.1.1 set monitor "spoke1" set psksecret sample set dpdRetryinterval 5 next end config vpn ipsec phase2-interface edit "spoke1" set phase1name "spoke1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "spoke1 backups" set phase1name "spoke1 backups" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

ii. Configure Spoke2: 

```txt
config vpn ipsec phase1-interface edit "spoke2" 
```

```txt
set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idle set auto-discovery-receiver enable set remote-gw 22.1.1.1 set psksecret sample set dpdRetryinterval 5 next edit "spoke2 Backup" set interface "wan2" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idle set auto-discovery-receiver enable set remote-gw 22.1.1.1 set monitor "spoke2" set psksecret sample set dpdRetryinterval 5 next end config vpn ipsec phase2-interface edit "spoke2" set phase1name "spoke2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "spoke2 Backup" set phase1name "spoke2 Backup" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

c. Configure the spoke FortiGates' firewall policies: 

i. Configure Spoke1: 

```tcl
config firewall policy  
edit 1  
set name "outbound_advpn"  
set srcintf "internal"  
set dstintf "spoke1" "spoke1_backup"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always" 
```

```txt
set service "ALL"  
next  
edit 2  
set name "inbound_advpn"  
set srcintf "spoke1" "spoke1_backup"  
set dstintf "internal"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```


ii. Configure Spoke2:


```tcl
config firewall policy  
edit1 set name"outbound_advpn" set srcintf"internal" set dstintf"spoke2" "spoke2_backup" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL"   
next edit2 set name"inbound_advpn" set srcintf"spoke2" "spoke2 backups" set dstintf"internal" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL"   
next   
end 
```

d. Configure the spoke FortiGates' tunnel interface IP addresses: 

i. Configure Spoke1: 

```txt
config system interface edit "spoke1" set ip 10.10.10.1 255.255.255.255 set remote-ip 10.10.10.254 255.255.255.0 next edit "spoke1 Backup" set ip 10.10.10.2 255.255.255.255 set remote-ip 10.10.10.254 255.255.255.0 next end 
```

ii. Configure Spoke2: 

```txt
config system interface  
edit "spoke2"  
set ip 10.10.10.3 255.255.255.255  
set remote-ip 10.10.10.254 255.255.255.0  
next  
edit "spoke2 Backup"  
set ip 10.10.10.4 255.255.255.255  
set remote-ip 10.10.10.254 255.255.255.0  
next  
end 
```

e. Configure the spoke FortiGates' OSPF: 

i. Configure Spoke1: 

```txt
config router ospf  
set router-id 7.7.7.7  
config area  
edit 0.0.0.0  
next  
end  
config network  
edit 1  
set prefix 10.10.10.0 255.255.255.0  
next  
edit 2  
set prefix 10.1.100.0 255.255.255.0  
next  
end  
end 
```

ii. Configure Spoke2: 

```txt
config router ospf  
set router-id 8.8.8.8  
config area  
edit 0.0.0.0  
next  
end  
config network  
edit 1  
set prefix 10.10.10.0 255.255.255.0  
next  
edit 2  
set prefix 192.168.4.0 255.255.255.0  
next  
end  
end 
```

4. Run diagnose and get commands on Spoke1 to check VPN and OSPF states: 

a. Run the diagnose vpn tunnel list command on Spoke1. The system should return the following: 

list all ipsec tunnel in vd 0   
----   
name=spoke1 ver=1 serial=2 15.1.1.2:0->22.1.1.1:0 tun_id=22.1.1.1   
bound_if=7 lgwy-static/1 tun=intf/0 mode=auto/1 encaps=none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $\coloneqq$ 1   
proxyid_num=1 child_num=1 refcnt=19 ilast=5 olast $=$ 2 ad=r/2   
stat: rxp=1 txp=263 rxb=16452 txb=32854   
dpd:mode=on-idle on=1 idle $=$ 5000ms retry $=$ 3 count $=$ 0 seqno $= 2283$ natt:mode=none draft $=$ 0 interval $=$ 0 remote_port $=$ 0   
proxyid=spoke1 proto $=$ 0 sa $=$ 1 ref $=$ 5 serial $=$ 1 auto-negotiate adr src:0:0.0.0.0/0.0.0.0:0 dst:0:0.0.0.0/0.0.0.0:0 SA:ref $=$ 6 options $=$ 1a227 type $=$ 00 soft $=$ 0 mtu $=$ 1438 expire $=$ 1057/OB replaywin $=$ 1024 seqno $=$ 108 esn $=$ 0 replaywin_lastseq $=$ 00000003 itn $=$ 0 life: type $=$ 01 bytes $=$ 0/0 timeout $=$ 2371/2400 dec: spi=c53a8f78 esp=aes key $=$ 16 7cc50c5c9df1751f6497a4ad764c5e9a ah $\equiv$ sha1 key $=$ 20 269292ddbf7309a6fc05871e63ed8a5297b5c9a1 enc: spi=6e363612 esp=aes key $=$ 16 42bd49bcded1e85cf74a24d97f10eb601 ah $\equiv$ sha1 key $=$ 20 13964f166aad48790c2e551d6df165d7489f524b dec:pkts/bytes $=$ 1/16394,enc:pkts/bytes $=$ 263/50096 npu_flag $\equiv$ 03 npu_rgwy $=$ 22.1.1.1 npu_lgwy $=$ 15.1.1.2 npu_solid $=$ 1 dec_npuid $=$ 1 enc_npuid $=$ 1   
-----   
name=spoke1 backupsver=1 serial=1 12.1.1.2:0->22.1.1.1:0 tun_id $=$ 22.1.1.1 bound_if $\equiv$ 6 lgwy-static/1 tun=intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $\coloneqq$ 0   
proxyid_num=1 child_num $\equiv$ 0 refcnt=11 ilast=8 olast=8 ad=/0 stat: rxp $\equiv$ 0 tsp $\equiv$ 0 rxb $\equiv$ 0 txb $\equiv$ 0 dpd:mode=on-idle on $\equiv$ 0 idle $=$ 5000ms retry $=$ 3 count $\equiv$ 0 seqno $\equiv$ 0 natt:mode=none draft $\equiv$ 0 interval $\equiv$ 0 remote_port $\equiv$ 0 proxyid=spoke1 backups proto $\equiv$ 0 sa $=$ 0 ref $=$ 2 serial $\equiv$ 1 auto-negotiate adr src:0:0.0.0.0/0.0.0.0:0 dst:0:0.0.0.0/0.0.0.0: 

b. Run the get router info ospf neighbor command on Spoke1. The system should return the following: 

```txt
OSPF process 0, VRF 0: Neighbor ID Pri State Dead Time Address Interface 8.8.8.8 1. Full/ - 00:00:35 10.10.10.254 spoke1 1.1.1.1 1. Full/ - 00:00:35 10.10.10.254 spoke1 
```

c. Run the get router info routing-table ospf command on Spoke1. The system should return the following: 

```txt
Routing table for VRF=0  
0 172.16.101.0/24 [110/110] via 10.10.10.254, spoke1, 00:23:23  
0 192.168.4.0/24 [110/110] via 10.10.10.254, spoke1, 00:22:35 
```

d. Generate traffic between the spokes, then check the shortcut tunnel and routing table. Run the diagnose vpn tunnel list command on Spoke1. The system should return the following: 

list all ipsec tunnel in vd 0   
----   
name=spoke1 ver=1 serial=2 15.1.1.2:0->22.1.1.1:0 tun_id=22.1.1.1   
bound_if=7 lgwy-static/1 tun=intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $= 1$ proxyid_num=1 child_num=1 refcnt=19 ilast=2 olast=2 ad=r/2   
stat: rxp=1 txp=313 rxb=16452 txb=35912   
dpd:mode $\equiv$ on-idle on=1 idle $=$ 5000ms retry $=$ 3 count $=$ 0 seqno=2303   
natt:mode $\equiv$ none draft $\equiv$ 0 interval $\equiv$ 0 remote_port $\equiv$ 0   
proxyid=spoke1 proto $\equiv$ 0 sa=1 ref $\equiv$ 3 serial=1 auto-negotiate adr src:0:0.0.0.0/0.0.0.0:0 dst:0:0.0.0.0/0.0.0.0:0 SA:ref $\equiv$ 6 options $\equiv$ 1a227 type $\equiv$ 00 soft $\equiv$ 0 mtu $=$ 1438 expire $=$ 782/OB replaywin $=$ 1024 seqno=13a esn $\equiv$ 0 replaywin_lastseq $\equiv$ 00000003 itn $\equiv$ 0 life:type $\equiv$ 01 bytes $\equiv$ 0/0 timeout $=$ 2371/2400 dec: spi=c53a8f78 esp=aes key $\equiv$ 16 7cc50c5c9df1751f6497a4ad764c5e9a ah $\equiv$ sha1 key $= 20$ 269292ddbf7309a6fc05871e63ed8a5297b5c9a1 enc: spi $\equiv$ 6e363612 esp=aes key $=$ 16 42bd49bcded1e85cf74a24d97f10eb601 ah $\equiv$ sha1 key $= 20$ 13964f166aad48790c2e551d6df165d7489f524b dec:pkts/bytes $=$ 1/16394,enc:pkts/bytes $=$ 313/56432 npu_flag $\equiv$ 03 npu_rgwy $=$ 22.1.1.1 npu_lgwy $=$ 15.1.1.2 npu_solid $=$ 1 dec_npuid $=$ 1 enc_npuid $=$ 1   
name=spoke1 backupserv=1 serial=1 12.1.1.2:0->22.1.1.1:0 tun_id $=$ 22.1.1.1   
bound_if=6 lgwy $\equiv$ static/1 tun=intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $=$ proxyid_num=1 child_num=0 refcnt=11 ilast=13 olast=13 ad=/o stat:rxp $\equiv$ 0 txp $\equiv$ 0 rxb $\equiv$ 0 txb $\equiv$ 0 dpd:mode $\equiv$ on-idle on=0 idle $=$ 5000ms retry $=$ 3 count $=$ 0 seqno $\equiv$ 0 natt:mode $\equiv$ none draft $\equiv$ 0 interval $\equiv$ 0 remote_port $\equiv$ 0 proxyid=spoke1 backup proto $\equiv$ 0 sa=O ref $\equiv$ 2 serial=1 auto-negotiate adr src:0:0.0.0.0/0.0.0.0:0 dst: $^{\mathrm{~\textit{~}~}}$ 0:0.0.0.0/0.0.0.0:O   
name=spoke1_0 ver=1 serial=e 15.1.1.2:4500->13.1.1.2:4500 tun_id $=$ 13.1.1.2   
bound_if=7 lgwy $\equiv$ static/1 tun=intf/0 mode=dial_inst/3 encaps $\equiv$ none/728 options[O2d8]=npu create_dev no-sysctl rgwy-chg frag-rfc acceptTraffic $=$ parent=spoke1 index=O proxyid_num=1 child_num=O refcnt=19 ilast=4 olast=2 ad=r/2 stat:rxp $\coloneqq$ 641 txp $=$ 1254 rxb $=$ 278648 txb $=$ 161536 dpd:mode $\equiv$ on-idle on=1 idle $=$ 5000ms retry $=$ 3 count $=$ O seqno ${\bf =}$ 184 natt:mode $\equiv$ keepalive draft $=$ 32 interval $=$ 1O remote_port $=$ 45O0 proxyid=spoke1 backup proto $\equiv$ O sa=I ref $\equiv$ 1O serial=I auto-negotiate adr src: $^{\mathrm{~\textit{~}~}}$ O:O.O.O.O/O.O.O.O.O:O dst: $^{\mathrm{~\textit{~}~}}$ O:O.O.O.O/O.O.O.O.O:O SA:ref $\vDash$ 6 options $\vDash$ Ia227 type $\vDash$ O soft $\vDash$ O mtu $=$ 1422 expire $\vDash$ 922/OB replaywin $=$ 1O24 seqno=452 esn $\coloneqq$ O replaywin_lastseq $\coloneqq$ OOOOO28O itn $\coloneqq$ O life: type $\coloneqq$ O1 bytes $=$ O/O timeout $=$ 237O/24Oo dec: spi=c53a8f79 esp=aes key $=$ 16 324f8cf84Oba672cc7abbba46b34eOe 

```txt
ah=sha1 key=20 a40e9aac596b95c4cd83a7f6372916a5ef5aa505  
enc: spi=ef3327b5 esp=aes key=16 5909d6066b303de4520d2b5ae2db1b61  
ah=sha1 key=20 1a42f5625b5a335d8d5282fe83b5d6c6ff26b2a4  
dec: pkt/s/bytes=641/278568, enc: pkt/s/bytes=1254/178586  
npu_flag=03 npu_rgwy=13.1.1.2 npu_lgwy=15.1.1.2 npu_sclid=a dec_npuid=1 enc_npuid=1 
```

e. Run the get router info routing-tale ospf command. The system should return the following: 

```txt
Routing table for VRF=0  
0 172.16.101.0/24 [110/110] via 10.10.10.254, spoke1, 00:27:14  
0 192.168.4.0/24 [110/110] via 10.10.10.3, spoke1_0, 00:26:26 
```

# ADVPN with RIP as the routing protocol

This is a sample configuration of ADVPN with RIP as routing protocol. The following options must be enabled for this configuration: 

l On the hub FortiGate, IPsec phase1-interface net-device disable must be run. 

l RIP must be used between the hub and spoke FortiGates. 

l split-horizon-status enable must be run on the hub FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/332e115f0e2ca00649926d6ee479d1451620995ac991dddf315db0edf9cb12f2.jpg)


# To configure ADVPN with RIP as the routing protocol using the CLI:

1. In the CLI, configure hub FortiGate's WAN, internal interface, and static route: 

```txt
config system interface  
edit "port9"  
set alias "WAN"  
set ip 22.1.1.1 255.255.255.0  
next 
```

```txt
edit "port10" set alias "Internal" set ip 172.16.101.1 255.255.255.0 next   
end   
config router static edit 1 set gateway 22.1.1.2 set device "port9" next   
end 
```

2. Configure the hub FortiGate: 

a. Configure the hub FortiGate IPsec phase1-interface and phase2-interface: 

```txt
config vpn ipsec phase1-interface edit "advpn-hub" set type dynamic set interface "port9" set peertype any set net-device disable set proposal aes128-sha256 aes256-sha256 3des-sha256 aes128-sha1 aes256-sha1 3des-sha1 set add-route disable set dpd on-idle set auto-discovery-sender enable set psksecret sample set dpdRetryinterval 5 next end config vpn ipsec phase2-interface edit "advpn-hub" set phase1name "advpn-hub" set proposal aes128-sha1 aes256-sha1 3des-sha1 aes128-sha256 aes256-sha256 3des-sha256 next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5a91409426770832ac7589b69f533152514f7fb5c056f88fc625a6e53f2db9af.jpg)


When net-device is disabled, a tunnel ID is generated for each dynamic tunnel. This ID, in the form of an IP address, is used as the gateway in the route entry to that tunnel. The tunnel-search option is removed in FortiOS 7.0.0 and later. 

b. Configure the hub FortiGate firewall policy: 

```tcl
config firewall policy  
edit 1  
set name "spoke2hub"  
set srcintf "advpn-hub"  
set dstintf "port10"  
set srcaddr "all" 
```

```txt
set dstaddr "172.16.101.0"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
edit 2  
set name "spoke2spoke"  
set srcintf "advpn-hub"  
set dstintf "advpn-hub"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

c. Configure the hub FortiGate's IPsec tunnel interface IP address: 

```batch
config system interface edit "advpn-hub1" set ip 10.10.10.254 255.255.255.255 set remote-ip 10.10.10.253 255.255.255.0 next end 
```

d. Configure the hub FortiGate's RIP: 

```txt
config router rip  
set default-information-originate enable  
config network  
edit 1  
    set prefix 10.10.10.0 255.255.255.0  
    next  
    edit 2  
    set prefix 172.16.101.0 255.255.255.0  
    next  
end  
config interface  
edit "advpn-hub"  
    set split-horizon-status disable  
    next  
end 
```

3. Configure the spoke FortiGates: 

a.  Configure the spoke FortiGates' WAN, internal interfaces, and static routes: 

i. Configure Spoke1: 

```txt
config system interface edit "wan1" set alias "primary_WAN" 
```

```txt
set ip 15.1.1.2 255.255.255.0  
next  
edit "wan2"  
set alias "secondary_WAN"  
set ip 12.1.1.2 255.255.255.0  
next  
edit "internal"  
set ip 10.1.100.1 255.255.255.0  
next  
end  
config router static  
edit 1  
set gateway 12.1.1.1  
set device "wan2"  
set distance 15  
next  
edit 2  
set gateway 15.1.1.1  
set device "wan1"  
next  
end 
```


ii. Configure the Spoke2:


```txt
config system interface edit "wan1" set alias "primary_WAN" set ip 13.1.1.2 255.255.255.0 next edit "wan2" set alias "secondary_WAN" set ip 17.1.1.2 255.255.255.0 next edit "internal" set ip 192.168.4.1 255.255.255.0 next end config router static edit 1 set gateway 17.1.1.1 set device "wan2" set distance 15 next edit 2 set gateway 13.1.1.1 set device "wan1" next end 
```

b. Configure the spoke FortiGates' IPsec phase1-interface and phase2-interface: 

# i. Configure Spoke1:

```txt
config vpn ipsec phase1-interface edit "spoke1" set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idle set auto-discovery-receiver enable set remote-gw 22.1.1.1 set psksecret sample set dpdRetryinterval 5 next edit "spoke1 backups" set interface "wan2" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on-idele set auto-discovery-receiver enable set remote-gw 22.1.1.1 set monitor "spoke1" set psksecret sample set dpdRetryinterval 5 next end config vpn ipsec phase2-interface edit "spoke1" set phase1name "spoke1" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "spoke1 backups" set phase1name "spoke1 backups" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

# ii. Configure Spoke2:

```txt
config vpn ipsec phase1-interface edit "spoke2" set interface "wan1" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable 
```

```batch
set dpd on- idle   
set auto-discovery-receiver enable   
set remote-gw 22.1.1.1   
set psksecret sample   
set dpd -retryinterval 5   
next edit "spoke2 Backup" set interface "wan2" set peertype any set net-device enable set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 set add-route disable set dpd on- idle set auto-discovery-receiver enable set remote-gw 22.1.1.1 set monitor "spoke2" set psksecret sample set dpd -retryinterval 5 next   
end config vpn ipsec phase2-interface edit "spoke2" set phase1name "spoke2" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next edit "spoke2 Backup" set phase1name "spoke2 Backup" set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 set auto-negotiate enable next end 
```

c. Configure the spoke FortiGates' firewall policies: 

i. Configure Spoke1: 

```txt
config firewall policy  
edit1 set name"outbound_advpn" set srcintf"internal" set dstintf"spoke1" "spoke1_backup" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL" next edit2 set name"inbound_advpn" set srcintf"spoke1" "spoke1 backups 
```

```txt
set dstintf "internal"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
next  
end 
```

ii. Configure Spoke2: 

```ruby
config firewall policy  
edit1 set name"outbound_advpn" set srcintf"internal" set dstintf"spoke2" "spoke2_backup" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL" next edit2 set name"inbound_advpn" set srcintf"spoke2" "spoke2 backups" set dstintf"internal" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service"ALL" next end 
```

d. Configure the spoke FortiGates' tunnel interface IP addresses: 

i. Configure Spoke1: 

```txt
config system interface edit "spoke1" set ip 10.10.10.1 255.255.255.255 set remote-ip 10.10.10.254 255.255.255.0 next edit "spoke1 Backup" set ip 10.10.10.2 255.255.255.255 set remote-ip 10.10.10.254 255.255.255.0 next end 
```

ii. Configure Spoke2: 

```txt
config system interface edit "spoke2" 
```

```txt
set ip 10.10.10.3 255.255.255.255  
set remote-ip 10.10.10.254 255.255.255.0  
next  
edit "spoke2 Backup"  
set ip 10.10.10.4 255.255.255.255  
set remote-ip 10.10.10.254 255.255.255.0  
next  
end 
```

e. Configure the spoke FortiGates' RIP: 

i. Configure Spoke1: 

```txt
config router rip  
config network  
edit 1  
set prefix 10.10.10.0 255.255.255.0  
next  
edit 2  
set prefix 10.1.100.0 255.255.255.0  
next  
end  
end 
```

ii. Configure Spoke2: 

```txt
config router rip  
config network  
edit 1  
set prefix 10.10.10.0 255.255.255.0  
next  
edit 2  
set prefix 192.168.4.0 255.255.255.0  
next  
end  
end 
```

4. Run diagnose and get commands on Spoke1: 

a. Run the diagnose vpn tunnel list command on Spoke1. The system should return the following: 

list all ipsec tunnel in vd 0   
----   
name=spoke1 ver=1 serial=2 15.1.1.2:0->22.1.1.1:0 tun_id=22.1.1.1   
bound_if=7 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $= 1$ proxyid_num=1 child_num=1 refcnt=17 ilast=2 olast=2 ad=r/2   
stat: rxp=1 txp=87 rxb=200 txb=6208   
dpd:mode $\equiv$ on-idle on $\equiv$ 1 idle $=$ 5000ms retry $=$ 3 count $\equiv$ 0 seqno $=$ 1040   
natt:mode $\equiv$ none draft $\equiv$ 0 interval $\equiv$ 0 remote_port $\equiv$ 0   
proxyid=spoke1 proto $\equiv$ 0 sa $\equiv$ 1 ref $\equiv$ 4 serial $\equiv$ 1 auto-negotiate adr src:0:0.0.0.0/0.0.0.0:0 dst:0:0.0.0.0/0.0.0.0:0 

SA: ref=7 options=1a227 type=00 soft=0 mtu=1438 expire=1793/0B replaywin=1024 seqno=57 esn=0 replaywin_lastseq=00000002 itn=0 life: type=01 bytes=0/0 timeout=2370/2400 dec: spi=c53a8f60 esp=aes key=16 6b54e32d54d039196a74d96e96d1cf14 ah=sha1 key=20 e4903474614eafc96eda6400a3a5e88bbcb26a7f enc: spi=6e36349d esp=aes key=16 914a40a7993eda75c4dea2f42905f27d ah=sha1 key=20 8040eb08342edea2dae5eeee058fd054a46688267 dec: pkt/s bytes=1/132, enc: pkt/s bytes=86/11696 npu_flag=03 npu_rgwy=22.1.1.1 npu_lgwy=15.1.1.2 npu_solid=1 dec_npuid=1 enc_npuid=1 ---- name=spoke1 backups ver=1 serial=1 12.1.1.2:0->22.1.1.1:0 tun_id=22.1.1.1 bound_if=6 lgwy=static/1 tun=intf/0 mode=auto/1 encaps=none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $\coloneqq 0$ proxyid_num $=$ 1 child_num $=$ 0 refcnt $=$ 11 ilast $=$ 0 olast $=$ 0 ad $=$ /0 stat: rxp $=$ 0 txp $=$ 0 rxb $=$ 0 txb $=$ 0 dpd: mode=on-idle on $=$ 0 idle $=$ 5000ms retry $=$ 3 count $=$ 0 seqno $=$ 0 natt: mode $=$ none draft $=$ 0 interval $=$ 0 remote_port $=$ 0 proxyid=spoke1 backups proto $=$ 0 sa $=$ 0 ref $=$ 2 serial $=$ 1 auto-negotiate adr src: 0:0.0.0.0/0.0.0.0:0 dst: 0:0.0.0.0/0.0.0.0:0 

b. Run the get router info rip database command on Spoke1. The system should return the following: 

```txt
Codes: R - RIP, Rc - RIP connected, Rs - RIP static, K - Kernel, C - Connected, S - Static, O - OSPF, I - IS-IS, B - BGP Network Next Hop Metric From If Time 1. internal Rc 10.1.100.0/24 1. 1. 1. spoke1 10.10.10.2/32 1. 10.10.10.254 spoke1 02:28 R 172.16.101.0/24 10.10.10.254 1. 10.10.10.254 spoke1 02:44 R 192.168.4.0/24 10.10.10.254 1. 10.10.10.254 
```

c. Run the get router info routing-table rip command on Spoke1. The system should return the following: 

```txt
Routing table for VRF=0  
R 172.16.101.0/24 [120/2] via 10.10.10.254, spoke1, 00:08:38  
R 192.168.4.0/24 [120/3] via 10.10.10.254, spoke1, 00:08:38 
```

d. Generate traffic between the spokes, then check the shortcut tunnel and routing table. Run the diagnose vpn tunnel list command on Spoke1. The system should return the following: 

list all ipsec tunnel in vd 0   
----   
name=spoke1 ver=1 serial=2 15.1.1.2:0->22.1.1.1:0 tun_id=22.1.1.1   
bound_if=7 lgwy=static/1 tun=intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/536 options[0218]=npu create_ dev frag-rfc acceptTraffic $= 1$ proxyid_num=1 child_num $\equiv$ 0 refcnt $\equiv$ 19 ilast $\equiv$ 3 olast $\equiv$ 3 ad $\equiv$ r/2   
stat: rxp $\equiv$ 1 txp $\equiv$ 78 rxb $\equiv$ 200 txb $\equiv$ 5546   
dpd: mode $\equiv$ on- idle on=1 idle $=$ 5000ms retry $=$ 3 count $\equiv$ 0 seqno $\equiv$ 1039 

natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=spoke1 proto=0 sa=1 ref=5 serial=1 auto-negotiate adr  
src: 0:0.0.0.0/0.0.0.0:0  
dst: 0:0.0.0.0/0.0.0.0:0  
SA: ref=7 options=1a227 type=00 soft=0 mtu=1438 expire=1807/0B replaywin=1024 seqno=4e esn=0 replaywin_lastseq=00000002 itn=0  
life: type=01 bytes=0/0 timeout=2370/2400  
dec: spi=c53a8f60 esp=aes key=16 6b54e32d54d039196a74d96e96d1cf14 ah=sha1 key=20 e4903474614eafc6400a3a5e88bbcb26a7f  
enc: spi=6e36349d esp=aes key=16 914a40a7993eda75c4dea2f42905f27d ah=sha1 key=20 8040eb08342edea2dae5eee058fd054a46688267  
dec: pkt/sbytes=1/132, enc:pkt/sbytes=77/10456  
npu_flag=03 npu_rgwy=22.1.1.1 npu_lgwy=15.1.1.2 npu_solid=1 dec_npuid=1 enc_npuid=1  
----  
name=spoke1 Backup ver=1 serial=1 12.1.1.2:0->22.1.1.1:0 tun_id=22.1.1.1  
bound_if=6 lgwy-static/1 tun=intf/0 mode=auto/1 encaps=none/536 options[0218]=npu create_dev_frag-rfc acceptTraffic=0  
proxyid_num=1 child_num=0 refcnt=11 ilast=20 olast=20 ad=/0  
stat: rxp=0 txp=0 rxb=0 txb=0  
dpd: mode=on-idle on=0 idle=5000ms retry=3 count=0 seqno=0  
natt: mode=none draft=0 interval=0 remote_port=0  
proxyid=spoke1 backups proto=0 sa=0 ref=2 serial=1 auto-negotiate adr  
src: 0:0.0.0.0/0.0.0.0:0  
dst: 0:0.0.0.0/0.0.0.0:0  
----  
name=spoke1_0 ver=1 serial=a 15.1.1.2:4500->13.1.1.2:4500 tun_id=13.1.1.2  
bound_if=7 lgwy-static/1 tun=intf/0 mode=dial_inst/3 encapsnone/728 options[02d8]=npu create_dev no-sysctl rgwy-chg frag-rfc acceptTraffic=1  
parent=spoke1 index=0  
proxyid_num=1 child_num=0 refcnt=20 ilast=2 olast=0 ad=r/2  
stat: rxp=1 txp=7 rxb=112 txb=480  
dpd: mode=on-idle on=1 idle=5000ms retry=3 count=0 seqno=0  
natt: mode=keepalive draft=32 interval=10 remote_port=4500  
proxyid=spoke1 proto=0 sa=1 ref=8 serial=1 auto-negotiate adr  
src: 0:0.0.0.0/0.0.0.0:0  
dst: 0:0.0.0.0/0.0.0.0:0  
SA: ref=6 options=1a227 type=00 soft=0 mtu=1422 expire=2358/OB replaywin=1024 seqno=8 esn=0 replaywin_lastseq=0000002 itn=0  
life: type=01 bytes=O/O timeout=2367/24OO  
dec: spi=c53a8f61 esp=aes key=16 c66aa7ae9657o681o8ed47cO48ff56b6 ah=sha1 key=2O 6O66Ic68e2Obbc9I3c2564ade85eO1ea3769e7O3  
enc: spi=79cbf3o esp=aes key=16 bf6c898c2e1c64baaa679ed5d79c3b58 ah=sha1 key = 2O 146ca78be6c34eddb9cd66cc328216eO8682ecbI  
dec: pkt/sbytes $=$ 1/46, enc:pkt/sbytes $=$ 7/992  
npu_flag $\coloneqq$ 03 npu_rgwy $=$ 13.1.1.2 npu_lgwy $=$ 15.1.1.2 npu_solid $=$ 6 dec_npuid $=$ 1 enc_npuid $=$ 1 

e. Run the get router info routing-tale rip command. The system should return the following: 

```txt
Routing table for VRF=0  
R 172.16.101.0/24 [120/2] via 10.10.10.254, spoke1, 00:09:04  
R 192.168.4.0/24 [120/2] via 10.10.10.3, spoke1_0, 00:00:02 
```

# UDP hole punching for spokes behind NAT

UDP hole punching allows ADVPN shortcuts to be established through a UDP hole on a NAT device. The NAT device must support RFC 4787 Endpoint-Independent Mapping. 

In the following example, device 10.1.100.11 behind Spoke1 needs to reach device 192.168.4.33 behind Spoke2. Spoke1 and Spoke2 are behind NAT devices and have established IPsec tunnels to the Hub. The hole punching creates a shortcut between Spoke1 and Spoke2 that bypasses the Hub. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/127a2222de055cc29bed1a5cf3ca6d5070f51279edec29c4735d9e6fe6a0bd70.jpg)


# To verify the ADVPN shortcut is established between both spokes behind NAT:

```txt
# diagnose debug enable
# diagnose debug application ike -1
ike 0: comes 22.1.1.1:4500->12.1.1.2:4500, ifindex=6...
ike 0: IKEv1 exchange=Informational id=3c10fb6a76f1e264/6c7b397100dffc63:58ac7c02 len=204
ike 0: toHub1:35: notify msg received: SHORTCUT-OFFER
ike 0: toHub1: shortcut-offer 10.1.100.11->192.168.4.33 psk 64 ppp 0 ver 1 mode 0
ike 0: looking up shortcut by addr 192.168.4.33, name toHub1
ike 0: toHub1: send shortcut-query 1438189781753480593 d3fdd1bfbc94caee/0000000000000000 12.1.1.2
10.1.100.11->192.168.4.33 psk 64 ttl 32 nat 1 ver 1 mode 0
ike 0: toHub1:35: sent IKE msg (SHORTCUT-QUERY): 12.1.1.2:4500->22.1.1.1:4500, len=236,
id=3c10fb6a76f1e264/6c7b397100dffc63:12e263f7
ike 0: comes 22.1.1.1:4500->12.1.1.2:4500, ifindex=6...
ike 0: IKEv1 exchange=Informational id=3c10fb6a76f1e264/6c7b397100dffc63:4976e1ac len=236
ike 0: toHub1:35: notify msg received: SHORTCUT-REPLY
ike 0: toHub1: recv shortcut-reply 1438189781753480593 d3fdd1bfbc94caee/16aeb5b0f37ee23 14.1.1.3
to 10.1.100.11 psk 64 ppp 0 ver 1 mode 0 nat 55.1.1.2:64916
ike 0: toHub1: iif 22 192.168.4.33->10.1.100.11 route lookup oif 21
ike 0: toHub1: shortcut-reply received from 55.1.1.2:64916, local-nat=yes, peer-nat=yes
ike 0: toHub1: NAT hole punching to peer at 55.1.1.2:64916
ike 0: toHub1: created connection: 0x5e7f58 6 12.1.1.2->55.1.1.2:64916.
<=55.1.1.2:64916 this is UDP hole of NAT device
ike 0: toHub1: adding new dynamic tunnel for 55.1.1.2:64916
ike 0: toHub1_0: added new dynamic tunnel for 55.1.1.2:64916
ike 0: toHub1_0:48: initiator: main mode is sending 1st message...
ike 0: toHub1_0:48: cookie d3fdd1bfbc94caee/16aeb5b0f37ee23
ike 0: toHub1_0:48: sent IKE msg (ident_iisend): 12.1.1.2:4500->55.1.1.2:64916, len=632,
id=d3fdd1bfbc94caee/16aeb5b0f37ee23 
```

ike 0: comes 55.1.1.2:64916->12.1.1.2:4500, ifindex=6....   
ike 0: IKEv1 exchange $\equiv$ Identity Protection id $=$ d3fdd1bfbc94caee/16aeb5b0f37ee23 len=252   
ike 0: toHub1_0:48: initiator: main mode get 1st response...   
...   
ike 0: toHub1_0:48: negotiation result   
ike 0: toHub1_0:48: proposal id = 1:   
ike 0: toHub1_0:48: protocol id = ISAKMP:   
ike 0: toHub1_0:48: trans_id = KEY_IKE.   
ike 0: toHub1_0:48: encapsulation = IKE/none   
ike 0: toHub1_0:48: type $\equiv$ OAKLEY_ENCRYPT_ALG, val $\equiv$ AES_CBC, key-len=128   
ike 0: toHub1_0:48: type $\equiv$ OAKLEY_HASH_ALG, val $\equiv$ SHA2_256.   
ike 0: toHub1_0:48: type $\equiv$ AUTH_METHOD, val $\equiv$ PRESHARED_KEY.   
ike 0: toHub1_0:48: type $\equiv$ OAKLEY_GROUP, val $\equiv$ MODP2048.   
ike 0: toHub1_0:48: ISAKMP SA lifetime=86400   
ike 0: toHub1_0:48: sent Ike msg (ident_i2send): 12.1.1.2:4500->55.1.1.2:64916, len=380, id=d3fdd1bfbc94caee/16aeb5b0f37ee23   
ike 0: comes 55.1.1.2:64916->12.1.1.2:4500, ifindex=6....   
ike 0: IKEv1 exchange $\equiv$ Identity Protection id $=$ d3fdd1bfbc94caee/16aeb5b0f37ee23 len=380   
ike 0: toHub1_0:48: initiator: main mode get 2nd response...   
...   
ike 0: toHub1_0:48: add INITIAL-CONTACT   
ike 0: toHub1_0:48: add INTERFACE-ADDR4 10.10.1.100   
ike 0: toHub1_0:48: sent Ike msg (ident_i3send): 12.1.1.2:4500->55.1.1.2:64916, len=140, id=d3fdd1bfbc94caee/16aeb5b0f37ee23   
ike 0: comes 55.1.1.2:64916->12.1.1.2:4500, ifindex=6....   
ike 0: IKEv1 exchange $\equiv$ Identity Protection id $=$ d3fdd1bfbc94caea/16aeb5b0f37ee23 len=124   
ike 0: toHub1_0:48: initiator: main mode get 3rd response...   
ike 0: toHub1_0:48: received p1 notify type INTERFACE-ADDR4   
ike 0: toHub1_0:48: INTERFACE-ADDR4 10.10.1.102   
ike 0: toHub1_0:48: peer identifier IPV4_ADDR 14.1.1.3   
ike 0: toHub1_0:48: PSK authentication succeeded   
ike 0: toHub1_0:48: authentication OK   
ike 0: toHub1_0:48: established IKE SA d3fdd1bfbc94caea/16aeb5b0f37ee23   
ike 0: toHub1_0:48: auto-discovery receiver   
ike 0: toHub1_0:48: auto-discovery 2   
ike 0: toHub1_0: add R/32 route 10.10.1.102 via 10.10.1.102, intf $\equiv$ toHub1(22)   
ike 0: toHub1_0: add peer route 10.10.1.102   
ike 0: toHub1: schedule auto-negotiate   
ike 0: toHub1_0:48: no pending Quick-Mode negotiations   
ike 0: toHub1_0:toHub1: IPSec SA connect 6 12.1.1.2->55.1.1.2::64916   
ike 0: toHub1_0:toHub1: using existing connection   
ike 0: toHub1_0:toHub1: traffic triggered, serial=1 1:10.1.100..11::2048->| : 192..168..4..33;O   
ike 0: toHub1::toHub1:: config found   
ike 0::toHubl_0::toHubl::IPsec SA connect 6 12.1.1.2->55.1.1.2::64916 negotiating   
ike 0::toHubl_0::48:: cookie d3fddlbfbc94caea/16aeb5bof37ee23::8465e467   
ike 0::toHubl_0::48::toHubl::tontn flags xif, encmode $^{\textrm{\scriptsize I}}\rightarrow \textrm{\scriptsize 3}$ ike 0::toHubl_0::48::toHubl::tontn selector s o.o.o.o.o/o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.o.eo.. 

```txt
ike 0: IKEv1 exchange=Quick id=d3fdd1bfbc94caee/16a1eb5b0f37ee23:8465e467 len=444  
ike 0: toHub1_0:48: toHub1:109: responder selectors 0:0.0.0.0/0.0.0.0:->0:0.0.0.0/0.0.0.0:0  
ike 0: toHub1_0:48: toHub1:109: my proposal:  
...  
...  
ike 0: toHub1_0:48: toHub1:109: add IPsec SA: SPIs=79654cf1/5e9936a5  
ike 0: toHub1_0:48: toHub1:109: IPsec SA dec spi 79654cf1 key 16:5E21180992B8892DE5142E1F53ABD29E  
auth 20:49AA4AE14994A39A138392AC517B6E79D98CA673  
ike 0: toHub1_0:48: toHub1:109: IPsec SA enc spi 5e9936a5 key 16:BE16B8EF4E75F7B3CF97A1D58D996890  
auth 20:2F46B57CAC6F3185BB182F9280312263325F6BAF  
ike 0: toHub1_0:48: toHub1:109: added IPsec SA: SPIs=79654cf1/5e9936a5  
ike 0: toHub1_0:48: toHub1:109: sending SNMP tunnel UP trapp 
```


To verify the spoke-to-spoke IPsec phase 1 tunnel shortcut is established:


```txt
# diagnose vpn ike gateway list  
vd: root/0  
name: toHub1  
version: 1  
interface: wan2 6  
addr: 12.1.1.2:4500 -> 22.1.1.1:4500  
tun_id: 22.1.1.1  
created: 503s ago  
assigned IPv4 address: 10.10.1.100/255.255.255.0  
nat: me  
auto-discovery: 2 receiver  
IKE SA: created 1/1 established 1/1 time 0/0/0 ms  
IPsec SA: created 1/3 established 1/3 time 0/0/0 ms  
id/spi: 35 3c10fb6a76f1e264/6c7b397100dffc63  
direction: initiator  
status: established 503-503s ago = 0ms  
proposal: aes128-sha256  
key: 7fca86063ea2e72f-4efeaa6f1bec23948  
lifetime/rekey: 86400/85596  
DPD sent/recv: 00000000/00000000  
vd: root/0  
name: toHub1_0  
version: 1  
interface: wan2 6  
addr: 12.1.1.2:4500 -> 55.1.1.2:64916  
created: 208s ago  
nat: me peer  
auto-discovery: 2 receiver  
IKE SA: created 1/1 established 1/1 time 20/20/20 ms  
IPsec SA: created 1/1 established 1/1 time 10/10/10 ms  
id/spi: 48 d3fdd1bfbc94caee/16a1eb5b0f37ee23  
direction: initiator  
status: established 208-208s ago = 20ms  
proposal: aes128-sha256 
```

key: 9bcac400d8e14e11-fffde33eaa3a8263 

lifetime/rekey: 86400/85891 

DPD sent/recv: 0000000a/00000000 

# Fabric Overlay Orchestrator

The Fabric Overlay Orchestrator feature is an easy-to-use GUI wizard that simplifies the process of configuring a self-orchestrated SD-WAN overlay within a single Security Fabric. This feature is selforchestrated since no additional tool or device, aside from the FortiGates themselves, is required to orchestrate this configuration. An SD-WAN overlay configuration consists of IPsec and BGP configuration settings. 

Currently, the Fabric Overlay Orchestrator supports a single hub architecture and builds upon an existing Security Fabric configuration. This feature configures the root FortiGate as the SD-WAN overlay hub and the downstream first-level FortiGates as the spokes. 

After configuring the Fabric Overlay, you can complete the SD-WAN deployment by configuring SD-WAN rules. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/359836dd3a908fa6c350505277ba30b2dabf183878301e4f93ff15edd9adcb3d.jpg)


If you cannot view the VPN > Fabric Overlay Orchestrator tree menu, configure the FortiGate as a root or a downstream device in the Security Fabric. See Configuring the root FortiGate and downstream FortiGates on page 3974 for more details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/fd4f35f25eda436ca867c738dac3bf43edd8a1a7ebbd599d0cdc81abc8df45e3.jpg)


The Fabric Overlay Orchestrator does not work when VDOM mode is enabled. 

# This section contains the following topics:

l Prerequisites on page 2961 

l Network topology on page 2962 

l Using the Fabric Overlay Orchestrator on page 2963 

l SPA easy configuration key for FortiSASE on page 2981 

l Fabric Overlay Orchestrator Topology dashboard widget for hub FortiGates on page 2984 

# Prerequisites

Create a single Fortinet Security Fabric with the following components: 

l A root FortiGate and one or more downstream FortiGates all running FortiOS 7.2.4 or later 

l A FortiAnalyzer, or cloud logging using FortiAnalyzer Cloud or FortiGate Cloud 

l For FortiGate Cloud, all downstream devices must belong to the same FortiCloud account For more information about configuring these components, see Configuring the root FortiGate and downstream FortiGates on page 3974, Configuring FortiAnalyzer on page 3984, and Configuring cloud 

logging on page 3986 in the Security Fabric chapter. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4aa0448bf74ea5971a4ebe819a1e70fdeb78fc6cd151698ad4a0c62879310664.jpg)


The Fabric Overlay Orchestrator does not work when VDOM mode is enabled. 

# Network topology

The Fabric Overlay Orchestrator supports configuring an overlay for the following example hub and spoke topology using ADVPN and a single hub. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5f2ff812792a39cc4ffadb162ed6c99e897eaeccbb089fe5be4bc7ca9b1d15eb.jpg)


This topology corresponds to the single datacenter (active-passive gateway) design using the IPsec overlay design of one-to-one overlay mapping per underlay. For more details on these topics, see the SD-WAN Architectures for Enterprise guide. 

In this topology, the datacenter FortiGate (Security Fabric root FortiGate) is the hub, and the branch FortiGates (Security Fabric downstream FortiGates) are the spokes. Each FortiGate has a distinctly defined LAN subnet and loopback interface (lb1) with an IP address within the 10.20.1.0/24 subnet. 

The Fabric Overlay Orchestrator creates loopbacks to act as health check servers that are always up, and they can be accessed by adjacent Fabric devices. When configuring the policy creation option of either automatic or health check on the hub, the Fabric Overlay Orchestrator configures performance SLAs from the hub to the health check servers on 10.20.1.2 and 10.20.1.3 corresponding to the spoke 1 and spoke 2 FortiGates respectively. Likewise, when the Fabric Overlay Orchestrator runs on each spoke, it creates a performance SLA to the hub using its loopback address of 10.20.1.1. 

Instead of using loopbacks, any business-critical applications and resources connected to the LAN of each device can be used as health check servers for performance SLAs. 

# Using the Fabric Overlay Orchestrator

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/a05bf32c9775e8e0d4cd58aa6cc9fa1e8a04694de7348bfe302a70f43f2bdcf7.jpg)


If you cannot view the VPN > Fabric Overlay Orchestrator tree menu, configure the FortiGate as a root or a downstream device in the Security Fabric. See Configuring the root FortiGate and downstream FortiGates on page 3974 for more details. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f0e9b5b92561332747edff18f8f504b33c1fce7b74b997712dc2e46c3713576b.jpg)


The Fabric Overlay Orchestrator does not work when VDOM mode is enabled. 

The following steps should be used to configure a self-orchestrated SD-WAN overlay within a single Security Fabric. These steps must be followed in order, and assume that the prerequisites and network topology are in place. 

1. Configure the root FortiGate using the Fabric Overlay Orchestrator. 

2. Configure one or more downstream FortiGates using the Fabric Overlay Orchestrator. 

3. Configure an overlay on the spoke for an additional incoming interface on the hub (if applicable). 

4. Verify the firewall policies on the hub FortiGate. 

5. Verify the Fabric Overlay created by the Fabric Overlay Orchestrator: 

a. Verify the IPsec VPN tunnels on the hub FortiGate. 

b. Verify BGP routing on the hub FortiGate. 

c. Verify the performance SLAs on the hub FortiGate. 

d. Verify the firewall policies on a spoke FortiGate. 

e. Verify the IPsec VPN tunnels on a spoke FortiGate. 

f. Verify BGP routing on a spoke FortiGate. 

g. Verify the performance SLAs on a spoke FortiGate. 

h. Verify the spoke-to-spoke ADVPN communication. 

6. Configure SD-WAN rules on the hub FortiGate. 

7. Configure SD-WAN rules on the spoke FortiGates. 

When configuring the root and downstream FortiGates, the Fabric Overlay Orchestrator configures the following settings in the background: 

l IPsec overlay configuration (hub and spoke ADVPN tunnels) 

l BGP configuration 

l Policy routing 

l SD-WAN zones 

l SD-WAN performance SLAs 

The FortiGate’s role in the SD-WAN overlay is automatically determined by its role in the Security Fabric. The Fabric root will be the hub, and any first-level downstream devices from the Fabric root will be spokes. 

After using the Fabric Overlay Orchestrator on all FortiGates and verifying the overlay settings, complete the SD-WAN deployment configuration using steps 3 (if applicable), and steps 6 and 7. See SD-WAN rules on page 1022 for more information. 

# Creating firewall policies

The Fabric Overlay Orchestrator can create firewall policies to allow all traffic through the SD-WAN overlay, or firewall policies to just allow health check traffic through it instead. When the Fabric Overlay Orchestrator is enabled on the root FortiGate, there are three Policy creation options: 

l Automatic: automatically create policies for the loopback interface and tunnel overlays. 

l Health check: automatically create a policy for the loopback interface so the SD-WAN health checks are functional. 

l Manual: no policies are automatically created. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/7b4c4e56d3b2e2e97a4d5f00e8e9563aab7bf140425c4683624132856c37928c.jpg)


The Automatic policy creation option creates wildcard allow policies for the tunnel overlays. For some cases, these policies do not provide the necessary granularity to restrict overlay traffic to specific subnets or hosts. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b76de620bc55c2e8f41555151808ce4c9f9e350b243c8eb41dc2512ea2b1563e.jpg)


When the Fabric Overlay Orchestrator is configured on a device, changing the policy creation rule will create new policies based on the rule, but it will not delete existing policies. Deleting existing policies must be performed manually. 

# Configuring the root FortiGate using the Fabric Overlay Orchestrator

# To configure the root FortiGate using the Fabric Overlay Orchestrator:

1. Go to VPN > Fabric Overlay Orchestrator. 

2. Set the Status to Enabled. The Role is automatically selected based on the FortiGate's role in the Security Fabric. Ensure that Hub is selected. The Fabric root must always be the hub. 

3. Set Policy creation to Automatic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/53bfd9c4c70b2006fed0da712913a071cb9f05209de8a7f6cf0d672418988779.jpg)


4. Click Next. The Overlay settings appear. 

5. Select one or more interfaces as the Incoming interface or the underlay link over which the VPN overlay will be built (two incoming interfaces are selected in this example). 

6. Enter the Pre-shared key. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/307a0abf81a1f974ac9de6e933916c3e8f433cfe60497a22677f7453a6d62086.jpg)


7. Click Next. The Local Network settings appear. 

8. Configure routing and local subnets to share the following with the VPN network: 

<table><tr><td>BGP AS</td><td>Optional setting to configure the BGP AS number. By default, this is set to 65400.</td></tr><tr><td>Loopback address block</td><td>Optional setting to configure the loopback IP address. By default, this is set to 10.20.1.1/255.255.255.0.</td></tr><tr><td>Shared interfaces</td><td>Select the interface of the local network to share with the VPN network.</td></tr></table>

Fabric Overlay Orchestrator 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/a7df2344071e30258f9b9d06f104de1d61bcddf823b59740c311231d491e4e73.jpg)


Configurerouting and localsubnets to share withthe VPN network. 

BGP AS 

Loopback address block 

Shared interfaces? 

65400 

10.20.1.1/24 

Internal (port3) 

× 

The orchestrator will create a complete Hub-and-Spoke VPN betweenall participating FortiGates in the Security Fabricand add the tunnels toan SD-WAN zone.The following objects are created automatically: 

·Firewall addresses 

·BGP neighbors 

·Firewall policies 

·SD-WAN performance SLAs 

· SD-WAN zone 

· Hub-and-Spoke ADVPN tunnels 

HUB 

Branch2 

Branch1 

API Preview 

>_ Edit in CLI 

Relevant Documentation 

Video Tutorials 

Back 

Next 

Cancel 

9. Click Next. The Summary page appears. 

10. Review the settings, then click Apply. 

Fabric Overlay Orchestrator 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/05f9ecf34332035eb89897f3b8f5c843d586937a5924bff345544dc646cb0deb.jpg)


Status 

Overlay 

Local Network 

Summary 

Status 

Enabled 

Status 

*Hub 

Role 

Automatic Automatic 

Policy creation 

Overla 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4621389646bc158559385f64e326abc4241b0dffbf1d13f2987762ec7e18ab6a.jpg)


Incoming interface 

WAN1 

WAN2 (port2) 

Local Network 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/567f9a23232c5e10bfb8b2f39324a4c1cf0d1384d3aba241103c270952bee816.jpg)


BGP AS 

65400 

Loopback address block 

10.20.1.1/24 

Shared subnets 

172.16.1.0/30 

Back 

Apply 

Cancel 

The orchestrator will create a complete Hub-and-Spoke VPN between all participating FortiGates in the Security Fabric and add the tunnels to an SD-WAN zone.The following objects are created automatically: 

·Firewall addresses 

· BGP neighbors 

·Firewall policies 

·SD-WAN performance SLAs 

· SD-WAN zone 

· Hub-and-Spoke ADVPN tunnels 

HUB 

Branch2 

Branch1 

0 API Preview 

>_ Edit in CLI 

Relevant Documentation 

Video Tutorials 

Join the Discussion 

An updated Summary page appears with all the settings. 

Fabric Overlay Orchestrator 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/14b34636cd3540c1e511461eb5d1e092133a52a17056ceca1da92cbb840033ec.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/cb6b420f713fc67ca9386de7fd196e2da2397c53a198149f04dae37da1a2144f.jpg)


Incoming interface 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d83e1335e1b7c3043896fb3538ff94d2c601ac642aee1554da0b3061e8ed05c6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/65d2715194c376781d019fe8215bed81db3c498c32e2f85be789ce0428d2f78c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/1384815c30417a04af2601a47f12d889acf7097adb78195f0988984449ea90d5.jpg)


65400 

BGP AS 

∽ F_Hub_loop 

Shared subnets 

+ 

Policies 

Address 

fabric_vpn_10.20.1.1_255.255.255.2551 

172.16.1.0/30fabric_vpn_0_out fabric_vpn_O_in 

fabric_vpn_172.16.1.0_255.255.255.252_1 

Return 

The orchestrator will create a complete Hub-and-Spoke VPN betweenall participatingFortiGatesintheSecurity Fabricand add thetunnels toanSD-WAN zone.The following objectsarecreated automatically: 

· Firewall addresses 

·BGP neighbors 

·Firewall policies 

·SD-WAN performance SLAs 

·SD-WAN zone 

·Hub-and-Spoke ADVPN tunnels 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/a42b36f6c40a10024d21a484d5f57f5138144f7a85f02bff6fe976b43fca42eb.jpg)


HUB 

Branch2 

Branch1 

API Preview 

>_ Edit in CLI 

Relevant Documentation 

Video Tutorials 

Note the following settings in this example: 

<table><tr><td>SD-WAN zone</td><td>Located in the Status section: fabric vpn_sdwan.</td></tr><tr><td>VPN tunnels</td><td>Located in the Overlay section in the Incoming interface table under the Phase 1 Interface column: fabric vpn1 and fabric vpn2.</td></tr><tr><td>BGP</td><td>Located in the Local Network section. The BGP AS is 65400. The Shared subnets are 10.20.1.1/32 and 172.16.1.0/30.</td></tr><tr><td>Loopback interface</td><td>Located in the Local Network section: F_Hub_loop.</td></tr><tr><td>Firewall policies</td><td>Located in two sections:
• Overlay section in the Incoming interface table under the Policy column: Fabric Overlay_0 and Fabric Overlay_1
• Local Network section in the Shared subnets table under the Policies column: fabric vpn_1_in, fabric vpn_0_out, and fabric vpn_0_in</td></tr></table>

# Configuring a downstream FortiGate using the Fabric Overlay Orchestrator

To configure a downstream FortiGate using the Fabric Overlay Orchestrator: 

1. Go to VPN > Fabric Overlay Orchestrator. 

2. Set the Status to Enabled. The Role is automatically selected based on the FortiGate's role in the Security Fabric. Ensure that Spoke is selected. Only downstream first-level FortiGates can be spokes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/e6ad3e94ba5211e54336bfcf5bc5851ca8502d6d21e3b54dcd63b0220e2896a3.jpg)


3. Click Next. The Local Network settings appear. 

4. Configure the routing and local subnets to share with the VPN network in the following fields: 

Shared interfaces 

Select the interface of the local network to share with the VPN network. 

Fabric Overlay Orchestrator 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/fc9175566d7eb62891e87594fd985409a9943bf2d36e857043ffaabc0a79e9db.jpg)


The orchestrator will create a complete Hub-and-Spoke VPN betweenall participating FortiGates in the Security Fabric and add the tunnels to an SD-WAN zone. The following objects are created automatically: 

· Firewall addresses 

· BGP neighbors 

·Firewall policies 

·SD-WAN performance SLAs 

· SD-WAN zone 

· Hub-and-Spoke ADVPN tunnels 

HUB 

Branch1 

Branch2 

0 API Preview 

>_ Edit in CLI 

Relevant Documentation 

Video Tutorials 

5. Click Next. As the downstream FortiGate updates, a Configuring spoke Fabric VPN from root FortiGate message appears The Summary page appears once the update is complete. 

Fabric Overlay Orchestrator 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/f89989cdd6640105b9aa43d1738e2374554ac8ba83599ba894541e931b0f73f1.jpg)


The orchestrator will create a complete Hub-and-Spoke VPN betweenall participatingFortiGates in theSecurity Fabricand add the tunnels to an SD-WAN zone.The following objects are created automatically: 

·Firewalladdresses 

·BGP neighbors 

· Firewall policies 

· SD-WAN performance SLAs 

· SD-WAN zone 

·Hub-and-Spoke ADVPN tunnels 

HUB 

Branch1 

Branch2 

OAPI Preview 

>_ Edit in CLI 

Relevant Documentation 

Video Tutorials 

6. Review the settings, then click Apply. 

An updated Summary page appears with all the settings. 

Fabric Overlay Orchestrator 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/cc61b17c2331c47d9beff5496af6fee494fed0af000ec280561198b97576116f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/31b4f4c68f481a64c6286592e7f33fa658abc9b1f5e32a05dfef6d3c2262b2e4.jpg)


Incoming interface 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/316053fa8cb57c34a2e297ba246209a1eebaa6f1989a4978dd2d02dd8e107a53.jpg)


Phase 1 Interface 

Remote Gateway 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/dead863207a70deb3f7bed86f002f846c160a6d076f8480c38959001bf4c78e2.jpg)


VAN1 (port1) 

fabric_vpn_1 

10.198.5.2 

10.198.6.2 

Local Network 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/7e99d57f759ed1a39a0bf7af698867006751af5bee5a93919c814f0444d3aab5.jpg)


LoopbackinterfaceF_Spoke_loop 

Shared subnets 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/119b33fa6b0b2151fd71fa6b2342a7846408b5c0b84f0d8833c8b4975cf15ef4.jpg)


Subnet 

olicies 

4 fabric_vpn_10.1.1.0_255.255.255.0_1 

fabric_vpn_O_out 

10.20.1.2/32 

fabric_vpn_1_in 

4fabric_vpn_10.20.1.2_255.255.255.255_1 

Return 

The orchestrator will create a complete Hub-and-Spoke VPN betweenallparticipating FortiGates intheSecurityFabricandadd thetunnelstoanSD-WAN zone.Thefollowing objectsarecreated automatically: 

·Firewall addresses 

·BGP neighbors 

·SD-WAN performance SLAs 

·SD-WAN zone 

·Hub-and-Spoke ADVPN tunnels 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/aa9d1391bb07824a4f18e0ad476fdf4007e96b89a0c1912746debdceed8b3539.jpg)


HUB 

Branch1 

Branch2 

API Preview 

>_ Edit in CLI 

Relevant Documentation 

Video Tutorials 

Note the following settings in this example: 

<table><tr><td>SD-WAN zone</td><td>Located in the Status section: fabric_vpn_sdwan.</td></tr><tr><td>VPN tunnels</td><td>Located in the Overlay section in the Incoming interface table under the Phase 1 Interface column: fabric_vpn1.</td></tr><tr><td>BGP</td><td>Located in the Local Network section. The BGP AS is 65400. The Shared subnets are 10.1.1.0/24 and 10.20.1.2/32.</td></tr><tr><td>Loopback interface</td><td>Located in the Local Network section: F_Hub_loop.</td></tr><tr><td>Firewall policies</td><td>Located in the Local Network section in the Shared subnets table under the Policies column: fabric_vpn_0_out, fabric_vpn_0_in, and fabric_vpn_1_in.</td></tr></table>

The loopback IP addresses for the branches are generated based on the index number of the trusted device in the root FortiGate's Security Fabric (HUB) configuration. 

```txt
config system csv  
set status enable  
set group-name "fabric" 
```

```txt
config trusted-list edit "FGVM02TM2200001" set serial "FGVM02TM2200001" set index 1 next edit "FGVM02TM2200002" set serial "FGVM02TM2200002" set index 2 next end end 
```

For example, if Branch1 (index 1) is the first FortiGate and Branch2 (index 2) is the second FortiGate authorized on the root FortiGate, the loopback addresses are generated as follows: 

l Branch1 loopback IP: 10.20.1.2 

l Branch2 loopback IP: 10.20.1.3 

# Configuring an overlay on the spoke for an additional incoming interface on the hub

A hub typically includes two incoming interfaces, but additional interfaces can be configured if needed. On downstream devices, the following warning is displayed on the Fabric Overlay Orchestrator page that The hub has multiple overlays configured but only one of the overlays on this device have been configured. Please manually select which interface to use for the other overlays. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/c2f632c59595766024afdcc2bb27ed0668fb2eb8db7552cbb5df5209c67decbe.jpg)


# To configure an additional incoming interface on a spoke:

1. Go to VPN > Fabric Overlay Orchestrator. 

2. Click Configure Overlays in the warning box. 

3. Navigate to the Overlay section, click the $^ +$ in the Incoming interface field, and select WAN2 (port2) to add it to the overlay. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d25e90cb23da2d7befa25f0e98f62a67fa6fa1256ab4615354d1320e0a05da34.jpg)


4. Click Next, then complete the remaining steps in the GUI wizard. On the Summary page, the additional interface WAN2 (port2) appears in the Incoming interfaces table. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8f34a7bfd78f5170667efadc5dd7b454aada87a7ccdeaf8fef6c56d2fcff60ad.jpg)


# Verifying the firewall policies on the hub FortiGate

Different policies are created on the hub FortiGate based on the Policy creation setting in the Fabric Overlay Orchestrator configuration (Automatic, Health check, or Manual). 

# Automatic

Go to Policy & Objects $>$ Firewall Policy to verify that wildcard firewall policies have been configured on the hub FortiGate. This Fabric Overlay Orchestrator configuration example uses automatic policy creation, and the following firewall policies are configured: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ad5953d4a4a3aeeb2c04403db73b4399c5848063d97fdce47b8c9f9bfe8260ab.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/fb1057611234078d6edfd8bde6644c2d74106e67d86d9e60f7fa311dcdbd59f1.jpg)


The Automatic policy creation option creates wildcard allow policies for the tunnel overlays. For some cases, these policies do not provide the necessary granularity to restrict overlay traffic to specific subnets or hosts. 

# Health check

Go to Policy & Objects $>$ Firewall Policy to verify that a single firewall policy allowing health check traffic to the hub’s loopback has been configured on the hub FortiGate. For example: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/645d157e1818ab1db1b73e9f9db45ae7531618df0afa321bba8c2641ca77e978.jpg)


# Manual

Go to Policy & Objects $>$ Firewall Policy to verify that no firewall policies have been created by the Fabric Overlay Orchestrator. If desired, firewall policies must be manually configured on the hub FortiGate to allow traffic to the loopback interface for health checks and the overlays. 

# Verifying the Fabric Overlay created by the Fabric Overlay Orchestrator

# To verify the IPsec VPN tunnels on the hub:

1. Go to Dashboard $>$ Network and click the IPsec widget to expand it. 

2. Verify that there are two tunnels established for each phase 1 interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/d54728d72b01167d23e9f45677413ab6f93810a8f0432e5b6de952839d70efc5.jpg)


The naming convention <tunnel_name>_<number> indicates the relative order in which the tunnels were established: 

<table><tr><td>fabric vpn_1_0</td><td>VPN tunnel listening on the hub&#x27;s WAN1 incoming interface; established with spoke 1 using its WAN1 interface</td></tr><tr><td>fabric vpn_1_1</td><td>VPN tunnel listening on the hub&#x27;s WAN1 incoming interface; established with spoke 2 using its WAN1 interface</td></tr><tr><td>fabric vpn_2_0</td><td>VPN tunnel listening on the hub&#x27;s WAN2 incoming interface; established with spoke 1 using its WAN2 interface</td></tr><tr><td>fabric vpn_2_1</td><td>VPN tunnel listening on the hub&#x27;s WAN2 incoming interface; established with spoke 2 using its WAN2 interface</td></tr></table>

# Verify the BGP routing on the hub:

1. In the CLI, check the BGP peering status: 

```txt
HUB # get router info bgp summary  
VRF 0 BGP router identifier 10.20.1.1, local AS number 65400  
BGP table version is 11  
1 BGP AS-PATH entries  
0 BGP community entries  
Next peer check timer due in 43 seconds  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
10.10.10.1 4 65400 23 27 11 0 0 00:09:28 2  
10.10.10.2 4 65400 16 16 11 0 0 00:06:36 2  
10.10.11.1 4 65400 14 20 11 0 0 00:09:22 2  
10.10.11.2 4 65400 7 11 11 0 0 00:03:22 2 
```

Total number of neighbors 4 

2. Check the BGP advertised routes: 

```txt
HUB # get router info bgp neighbors 10.10.10.1 advertised-routes  
VRF 0 BGP table version is 11, local router ID is 10.20.1.1  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal  
Origin codes: i - IGP, e - EGP, ? - incomplete  
Network Next Hop Metric LocPrf Weight RouteTag Path  
*>i10.1.1.0/24 10.10.11.1 100 0 0 i<-2>  
*>i10.1.2.0/24 10.10.11.2 100 0 0 i<-2>  
*>i10.1.2.0/24 10.10.10.2 100 0 0 i<-1>  
*>i10.10.10.0/24 10.10.10.253 100 32768 0 i<-1>  
*>i10.10.11.0/24 10.10.10.253 100 32768 0 i<-1>  
*>i10.20.1.1/32 10.10.10.253 100 32768 0 i<-1>  
*>i10.20.1.2/32 10.10.11.1 100 0 0 i<-2>  
*>i10.20.1.3/32 10.10.11.2 100 0 0 i<-2>  
*>i10.20.1.3/32 10.10.10.2 100 0 0 i<-1>  
*>i172.16.1.0/30 10.10.10.253 100 32768 0 i<-1>  
Total number of prefixes 10 
```

3. In the GUI, go to Dashboard $>$ Network and click the Routing widget to expand it. 

4. In the dropdown, select BGP Neighbors. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/65a5f4699d3226442883705b40950c186eebd056be827ba7da4cb6d83e16d0b8.jpg)


# To verify the performance SLAs on the hub:

1. Go to Network > SD-WAN and select the Performance SLAs tab. 

2. Verify that the performance SLAs are automatically created for each spoke. The performance SLA naming uses the serial number of the spoke FortiGate. There are two new entries. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5acd218ade98a5490f77d8d0b89120148ebaba9bde1b0ec038247b84be173e53.jpg)


# To verify the firewall policies on a spoke FortiGate:

Different policies are created on the spoke FortiGates based on the hub's Policy creation setting in the Fabric Overlay Orchestrator configuration (Automatic, Health check, or Manual). The Automatic setting is used in this example. 

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Verify that wildcard firewall policies have been configured. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5dda6d9f7eee5aea275c5d31512a97d5b350e420b2f8b470f6305999b5c7b576.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4d7fd7e509faac9b6204d73e53ca3918191bb8479356d357d6975ea4e241ceb8.jpg)


The Automatic policy creation option creates wildcard allow policies for the tunnel overlays. For some cases, these policies do not provide the necessary granularity to restrict overlay traffic to specific subnets or hosts. 

If the hub's Policy creationsetting is Health Check, a single firewall policy that allows health check traffic to the spoke’s loopback should be configured on the spoke FortiGates: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/49b0ff981aa2226825cdccf10928eb458d7c36598835c4c016e8c30ca66c6f20.jpg)


If the hub's Policy creationsetting is Manual, there should be no new policies created by the Fabric Overlay Orchestrator. If desired, firewall policies must be manually configured on the spoke FortiGates to allow traffic to the loopback interface for health checks and the overlays. 

# To verify the IPsec VPN tunnels on a spoke:

1. Go to Dashboard $>$ Network and click the IPsec widget to expand it. 

2. Verify the IPsec tunnels that go back to the hub. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/8c6598e0d3d459967460de88a596f9e292b46e0aa549c8c2f4454b0e00036ef2.jpg)


# To verify BGP routing on a spoke:

1. In the CLI, check the BGP peering status: 

```txt
Branch1 # get router info bgp summary  
VRF 0 BGP router identifier 10.20.1.2, local AS number 65400  
BGP table version is 5  
1 BGP AS-PATH entries  
0 BGP community entries  
Neighbor V AS MsgRcvd MsgSent TblVer InQ OutQ Up/Down State/PfxRcd  
10.10.10.253 4 65400 41 37 4 0 0 00:23:39 8  
10.10.11.253 4 65400 38 34 4 0 0 00:23:33 8  
Total number of neighbors 2 
```

2. Check the BGP advertised routes: 

```txt
Branch1 # get router info bgp neighbors 10.10.10.253 advertised-routes  
VRF 0 BGP table version is 5, local router ID is 10.20.1.2  
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal  
Origin codes: i - IGP, e - EGP, ? - incomplete  
Network Next Hop Metric LocPrf Weight RouteTag Path 
```

<table><tr><td>*&gt;i10.1.1.0/24</td><td>10.10.10.1</td><td></td><td>100</td><td>32768</td><td>0 i &lt;0/-&gt;</td></tr><tr><td>*&gt;i10.20.1.2/32</td><td>10.10.10.1</td><td></td><td>100</td><td>32768</td><td>0 i &lt;0/-&gt;</td></tr><tr><td colspan="6">Total number of prefixes 2</td></tr></table>

3. In the GUI, go to Dashboard $>$ Network and click the Routing widget to expand it. 

4. In the dropdown, select BGP Neighbors. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/60becf5335c9a084a2f8a0d2b3f69efa7724fe751d42c7279280052e8f3e64c6.jpg)


# To verify the performance SLAs on a spoke:

1. Go to Network $>$ SD-WAN and select the Performance SLAs tab. 

2. Verify that the performance SLA is automatically created for the hub FortiGate. There is a new entry (FABRIC_VPN_HUB). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/ab0ff01f738b8aa0cd113c20ca8573c4394bacf43fc072bf13e6aaccccfb4db4.jpg)


# To verify the spoke-to-spoke ADVPN communication:

1. From Branch1, ping Branch2 (10.20.1.3): 

```txt
Branch1 # exec ping-options source 10.20.1.2  
Branch1 # exec ping 10.20.1.3 
```

PING 10.20.1.3 (10.20.1.3): 56 data bytes  
64 bytes from 10.20.1.3: icmp_seq=0 ttl=254 time=27.7 ms  
64 bytes from 10.20.1.3: icmp_seq=2 ttl=255 time=17.4 ms  
64 bytes from 10.20.1.3: icmp_seq=3 ttl=255 time=17.5 ms  
64 bytes from 10.20.1.3: icmp_seq=4 ttl=255 time=17.4 ms  
--- 10.20.1.3 ping statistics ---  
5 packets transmitted, 4 packets received, $20\%$ packet loss  
round-trip min/avg/max = 17.4/20.0/27.7 ms 

2. Verify the IPsec tunnel summary. 

l In the CLI, enter the following: 

```python
Branch1 # get vpn_ipsec tunnel summary  
'fabric vpn_1_0' 10.198.3.2:0 selectors(total,up): 1/1 rx(pkt,err): 25/0 tx(pkt,err): 26/2  
'fabric vpn_1' 10.198.5.2:0 selectors(total,up): 1/1 rx(pkt,err): 8032/0 tx(pkt,err): 8022/2  
'fabric vpn_2' 10.198.6.2:0 selectors(total,up): 1/1 rx(pkt,err): 7462/0 tx(pkt,err): 7478/1 
```

The fabric_vpn_1_0 tunnel was created for spoke 1-to-spoke 2 communication. 

l In the GUI, go to Dashboard $>$ Network and click the IPsec widget to expand it. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/779fe5cde17a81fc048b14028a9eac042bdf19966372de78a1f55d017ff7273e.jpg)


3. Verify that the performance SLA was updated. Go to Network $>$ SD-WAN and select the Performance SLAs tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/584be57c44d9831cbe2e05e2325e06b0991b47792d5fca7444adb62995662ec3.jpg)


The first performance SLA, fabric_vpn_1, that corresponds to the spoke-to-hub VPN tunnel is shown as up. The second one, fabric_vpn_1 that corresponds to the spoke-to-spoke VPN tunnel (fabric_vpn_1_0) is shown as down since 10.20.1.1 is the IP address corresponding to the hub’s loopback interface that is not present on another spoke. 

# Configuring SD-WAN rules on the hub FortiGate

On the hub, the Fabric Overlay Orchestrator automatically creates a performance SLA that corresponds to each spoke FortiGate using the serial number as the name of the performance SLA. SD-WAN rules must be configured on the hub FortiGate to direct traffic to each of the spokes using these performance SLAs. 

# To configure SD-WAN rules on the hub FortiGate:

1. Go to Network $>$ SD-WAN, select the SD-WAN Rules tab, and click Create New. 

2. Enter a name (such as Hub-To-Br1). 

3. In the Source section, set the Address to the local subnet of the hub. 

4. Configure the following in the Destination section: 

a. Set the Address to the local subnet of the spoke. If an address object does not exist yet, click Create in the slide-out pane and configure the address. 

b. Set the Protocol number as needed (default $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ ANY). 

5. Configure the following in the Outgoing Interfaces section: 

a. Set the Interface selection strategy to Lowest cost (SLA). 

b. Set the Interface preference to the SD-WAN members. 

c. Set Required SLA target to the corresponding performance SLA created by the Fabric Overlay Orchestrator for this the spoke. The name is based on the spoke FortiGate's serial number (FGVM0XXX00000000 #1). 

6. Click OK. 

7. Repeat these steps for the other spoke. Ensure the Name is unique, and that the Destination address corresponds to the local subnet behind the spoke. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/fd5985c9281d2b2a42d353d938d4608cab699e82860434b9136ff7e4cf239818.jpg)


If you need to disable the Fabric Overlay Orchestrator on the hub FortiGate by setting the Status to Disabled, you must first delete any SD-WAN rules on the hub FortiGate created using this procedure to ensure the added configuration does not block the clean-up process. 

# Configuring SD-WAN rules on the spoke FortiGates

On each spoke, the Fabric Overlay Orchestrator automatically creates a performance SLA that corresponds to the hub FortiGate. An SD-WAN rule must be configured on the spoke FortiGates to direct traffic to the hub FortiGate using this performance SLA. 

# To configure an SD-WAN rule on a spoke FortiGate:

1. Go to Network > SD-WAN, select the SD-WAN Rules tab, and click Create New. 

2. Enter a name (such as LAN-to-HUB). 

3. In the Source section, set the Address to the local subnet of the spoke. 

4. Configure the following in the Destination section: 

a. Set the Address to the local subnet of the hub. If an address object does not exist yet, click Create in the slide-out pane and configure the address. 

b. Set the Protocol number as needed (default $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ ANY). 

5. Configure the following in the Outgoing Interfaces section: 

a. Set the Interface selection strategy to Lowest cost (SLA). 

b. Set the Interface preference to the SD-WAN members. 

c. Set Required SLA target to the corresponding performance SLA created by the Fabric Overlay Orchestrator, which is named FABRIC_VPN_HUB#1 by default. 

6. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/4cc8b4b2062f3b56e325d91423d1ff4331d16cd2247fed0eedc9a2acf57800b3.jpg)


If you need to disable the Fabric Overlay Orchestrator on a spoke FortiGate by setting the Status to Disabled, you must first delete any SD-WAN rules on the spoke FortiGate created using this procedure to ensure the added configuration does not block the clean-up process. 

# SPA easy configuration key for FortiSASE

A gutter section is available in the Fabric Overlay Orchestrator page if the FortiSASE SPA license is active. From this section, the user can open a pane that will generate a FortiSASE SPA easy configuration key based on the current Fabric Overlay Orchestrator configuration which can be used in the SPA setup of FortiSASE. 

The easy configuration key is an encode of Base64 of a JSON object. It includes the FortiOS version, gateway, peer IP address, BGP Autonomous Systems (AS), BGP method, and the FortiSASE BGP router subnet. 

# To access the easy configuration key:

# 1. Prepare the two FortiGates:

a. Go to System $>$ FortiGuard and confirm that the FortiGates have a FortiSASE SPA license. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/6848e90678f14f7e3f3dcf8638094457e6da5fc33c06c28b23cc791de96b7ba8.jpg)


b. Configure the Security Fabric in both FortiGates. 

c. Go to VPN > Fabric Overlay Orchestrator and enable it on both FortiGates. See Using the Fabric Overlay Orchestrator on page 2963. 

The FortiSASE Secure Private Access section will be included in the gutter. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/59ad3344d846fbe5b73f0d4278647ceba91a48aad5e39699fca5d06042a20451.jpg)


2. Access the easy configuration key: 

a. In VPN > Fabric Overlay Orchestrator, click View easy configuration keys in the gutter. The View easy configuration keys pane is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/94b6080c75d90c929211d6db897aba192c2ba406db945dc306d568c33dcea6dc.jpg)


b. Select the Incoming interface. 

c. Enter the Gateway. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/2aaa2d64c0ccf38a06c9ada1c617eda7fb148b2fca05a358c33584a19c4e7f72.jpg)


Shared subnets cannot conflict with FortiSASE's internal subnets. 

d. Click Copy beside the Configuration key. 

This easy configuration key can be pasted into FortiSASE when setting up SPA. 

<table><tr><td colspan="2">If the FortiOS administrator makes any changes to BGP or to their IPsec, the configuration key is auto-updated on FortiOS. However, the FortiSASE administrator needs to know to re-copy and paste the configuration into FortiSASE.
Currently, there is no way to detect the above and throw a warning on either FortiSASE nor FortiOS GUI.</td></tr></table>

# Fabric Overlay Orchestrator Topology dashboard widget for hub FortiGates

The Fabric Overlay Orchestrator Topology dashboard widget provides an interactive view of hub and spoke devices previously configured using the Fabric Overlay Orchestrator feature. It can display health-check status, multiple tunnels, resource usage, shortcuts, and so on. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/10bc434532ba5c478bd3a786f52f2596a3eebb35d19f34703b80493e62bcbc61.jpg)


This dashboard widget is only available on the hub or root FortiGate device. 

# To enable the Fabric Overlay Orchestrator Topology widget:

# 1. Go to Dashboard $>$ Status.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/b6f4eb8ea6907b74ac20b4599251d6e2e65905538fb4e70d522dbaa378b901ee.jpg)


# 2. Click Add widget.

# 3. Select Fabric Overlay Orchestrator Topology under Security Fabric.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/5e1c6dfc2874153ab5c123f693119a0daf7e8a120b804701b2487c178a918a22.jpg)


# 4. Enter the Auto-play speed.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/db029463d1b627fd26cdf387edc9c717ee4796a59425f22fbdedd36cd180b3e8.jpg)


5. Click OK. 

6. Click Close. 

# To review hub and spoke details in the Fabric Overlay Orchestrator Topology widget:

# 1. Go to Dashboard $>$ Status.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/7f0fd7a110ebee4c0799370ff054de6a34d99d9a7c1f376fb912442f49ef9102.jpg)


# 2. Click the Fabric Overlay Orchestrator Topology widget to expand it.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/9204286060682d2acfbf2c9178c8de8f34218ba557fcd283a83b9af76553eab9.jpg)


# 3. Review the topology:

l Select a hub or spoke in the topology to view Details, such as Latency, Jitter, and usage information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/743ae84b1ed9124c8871a802ccf0b93366e7f8266d2cc4362d1a0c01810ef843.jpg)


l Hover over a hub or spoke in the topology to view device information, such as Serial Number, Model, and Version information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/025d5188290b7fb8a9cca2d0ba8e7c5556495ded812956a6bd4fa7cf08017e39.jpg)


l Toggle the display options to define what is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/46fd5c8ac4b17ed31eac66c74a183e513fea5901450d2795a2f4c5e7ec68eccc.jpg)


l Use the $^ +$ and - to zoom in and out of the topology. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/2d58132d-0c3c-4683-b81c-9b4fbe0f5148/eb124179a74c74e5e8b9d3980fea9fa40f8463c1c25c4627378864f0423b5cf4.jpg)


# Other VPN topics

The following topics provide instructions on configuring other VPN topics. 

l VPN and ASIC offload on page 2987 

l Encryption algorithms on page 2998 

l Fragmenting IP packets before IPsec encapsulation on page 3006 

l Configure DSCP for IPsec tunnels on page 3006 

l Defining gateway IP addresses in IPsec with mode-config and DHCP on page 3009 

l Windows IKEv2 native VPN with user certificate on page 3010 

l IPsec IKE load balancing based on FortiSASE account information on page 3024 

l IPsec SA key retrieval from a KMS server using KMIP on page 3026 

l Securely exchange serial numbers between FortiGates connected with IPsec VPN on page 3038 

l Multiple interface monitoring for IPsec on page 3042 

l Cross-validation for IPsec VPN on page 3049 

# VPN and ASIC offload

This topic provides a brief introduction to VPN traffic offloading. 

# IPsec traffic processed by NPU

1. Check the device ASIC information. For example, a FortiGate 900D has an NP6 and a CP8. 

```markdown
# get hardware status  
Model name: [[QualityAssurance62/FortiGate]]-900D  
ASIC version: CP8  
ASIC SRAM: 64M  
CPU: Intel(R) Xeon(R) CPU E3-1225 v3 @ 3.20GHz  
Number of CPUs: 4  
RAM: 16065 MB  
Compact Flash: 1925 MB /dev/sda  
Hard disk: 244198 MB /dev/sdb  
USB Flash: not available  
Network Card chipset: [[QualityAssurance62/FortiASIC]] NP6 Adapter (rev.) 
```

2. Check port to NPU mapping. 

```txt
diagnose npu np6 port-list  
Chip XAUI Ports Max Cross-chip Speed offloading  
----  
np6_0 0  
1. port17 1G Yes  
1. port18 1G Yes 
```

```txt
1. port19 1G Yes  
1. port20 1G Yes  
1. port21 1G Yes  
1. port22 1G Yes  
1. port23 1G Yes  
1. port24 1G Yes  
1. port27 1G Yes  
1. port28 1G Yes  
1. port25 1G Yes  
1. port26 1G Yes  
1. port31 1G Yes  
1. port32 1G Yes  
1. port29 1G Yes  
1. port30 1G Yes  
1. portB 10G Yes  
1.  
---  
np6_1 0  
1. port1 1G Yes  
1. port2 1G Yes  
1. port3 1G Yes  
1. port4 1G Yes  
1. port5 1G Yes  
1. port6 1G Yes  
1. port7 1G Yes  
1. port8 1G Yes  
1. port11 1G Yes  
1. port12 1G Yes  
1. port9 1G Yes  
1. port10 1G Yes  
1. port15 1G Yes  
1. port16 1G Yes  
1. port13 1G Yes  
1. port14 1G Yes  
1. portA 10G Yes 
```

3. Configure the option in IPsec phase1 settings to control NPU encrypt/decrypt IPsec packets (enabled by default). 

```txt
config vpn_ipsec phase1/phase1-interface edit "vpn_name" set npu-offload enable/disable next end 
```

4. Check NPU offloading. The NPU encrypted/decrypted counter should tick. The npu_flag 03 flag means that the traffic processed by the NPU is bi-directional. 

```txt
diagnose vpn tunnel list list all ipsec tunnel in vd 0 
```

name $\equiv$ test ver $= 2$ serial $= 1$ 173.1.1.1:0->11.101.1.1:0 tun_id $= 11$ 101.1.1   
bound_if $= 42$ lgwy $\equiv$ static/1 tun $\equiv$ intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/8 options[0008] $\equiv$ npu   
proxyid_num $= 1$ child_num $= 0$ refcnt $= 14$ ilast $= 2$ olast $= 2$ ad $= /0$ stat: rxp $= 12231$ txp $= 12617$ rxb $= 1316052$ txb $= 674314$ dpd:mode $\equiv$ on-demand on $= 1$ idle $= 20000\mathrm{ms}$ retry $= 3$ count $= 0$ seqno $= 0$ natt:mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ proxyid $\equiv$ test proto $= 0$ sa $= 1$ ref $= 4$ serial $= 7$ src:0:0.0.0.0/0.0.0.0:0   
dst:0:0.0.0.0/0.0.0.0:0   
SA:ref $= 6$ options $= 10626$ type $= 00$ soft $= 0$ mtu $= 1438$ expire $= 42921 / 0B$ replaywin $= 2048$ seqno $= 802$ esn $= 0$ replaywin_lastseq $\equiv$ 00000680 itn $\equiv 0$ life: type $\equiv 01$ bytes $= 0 / 0$ timeout $= 42930 / 43200$ dec: spi $\equiv$ e313ac46 esp $\equiv$ aes key $= 16$ 0dcb52642eed18b852b5c65a7dc62958 ah $\equiv$ md5 key $= 16$ c61d9fe60242b9a30e60b1d01da77660   
enc: spi $\equiv$ 706ffe03 esp $\equiv$ aes key $= 16$ 6ad98c204fa70545dbf3d2e33fb7b529 ah $\equiv$ md5 key $= 16$ dcc3b866da155ef73c0aba15ec530e2e   
dec: pkts/bytes $= 1665 / 16352$ ,enc: pkts/bytes $= 2051 / 16826$ npu_flag $\equiv 03$ npu_rgwy $= 11.101.1.1$ npu_lgwy $= 173.1.1.1$ npu_solid $= 6$ dec_npuid $= 2$ enc_npuid $= 2$ 

```txt
FGT_900D # diagnose vpn ipsec st  
All ipsec crypto devices in use:  
NP6_0:  
Encryption (encrypted/decrypted)  
null : 0 1.  
des : 0 1.  
3des : 0 1.  
aes : 0 1.  
aes-gcm : 0 1.  
aria : 0 1.  
seed : 0 1.  
chacha20poly1305 : 0 1.  
Integrity (generated/validated)  
null : 0 1.  
md5 : 0 1.  
sha1 : 0 1.  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1. 
```

```txt
NP6_1: Encryption (encrypted/decrypted)  
null : 14976 15357  
des : 0 1.  
3des : 0 1.  
aes : 1664 2047  
aes-gcm : 0 1.  
aria : 0 1.  
seed : 0 1.  
chacha20poly1305 : 0 1.  
Integrity (generated/validated)  
null : 0 1. 
```

<table><tr><td>md5 : 1664</td><td>2047</td></tr><tr><td>sha1 : 14976</td><td>15357</td></tr><tr><td>sha256 : 0</td><td>1.</td></tr><tr><td>sha384 : 0</td><td>1.</td></tr><tr><td>sha512 : 0</td><td>1.</td></tr></table>


NPU Host Offloading:


<table><tr><td colspan="3">Encryption (encrypted/decrypted)</td></tr><tr><td colspan="2">null : 3</td><td>1.</td></tr><tr><td colspan="2">des : 0</td><td>1.</td></tr><tr><td colspan="2">3des : 0</td><td>1.</td></tr><tr><td colspan="2">aes : 3</td><td>1.</td></tr><tr><td colspan="2">aes-gcm : 0</td><td>1.</td></tr><tr><td colspan="2">aria : 0</td><td>1.</td></tr><tr><td colspan="2">seed : 0</td><td>1.</td></tr><tr><td colspan="2">chacha20poly1305 : 0</td><td>1.</td></tr><tr><td colspan="3">Integrity (generated/validated)</td></tr><tr><td colspan="2">null : 0</td><td>1.</td></tr><tr><td colspan="2">md5 : 3</td><td>1.</td></tr><tr><td colspan="2">sha1 : 3</td><td>1.</td></tr><tr><td colspan="2">sha256 : 0</td><td>1.</td></tr><tr><td colspan="2">sha384 : 0</td><td>1.</td></tr><tr><td colspan="2">sha512 : 0</td><td>1.</td></tr></table>


CP8:


<table><tr><td colspan="3">Encryption (encrypted/decrypted)</td></tr><tr><td colspan="2">null : 1</td><td>1.</td></tr><tr><td colspan="2">des : 0</td><td>1.</td></tr><tr><td colspan="2">3des : 0</td><td>1.</td></tr><tr><td colspan="2">aes : 1</td><td>1.</td></tr><tr><td colspan="2">aes-gcm : 0</td><td>1.</td></tr><tr><td colspan="2">aria : 0</td><td>1.</td></tr><tr><td colspan="2">seed : 0</td><td>1.</td></tr><tr><td colspan="2">chacha20poly1305 : 0</td><td>1.</td></tr><tr><td colspan="3">Integrity (generated/validated)</td></tr><tr><td colspan="2">null : 0</td><td>1.</td></tr><tr><td colspan="2">md5 : 1</td><td>1.</td></tr><tr><td colspan="2">sha1 : 1</td><td>1.</td></tr><tr><td colspan="2">sha256 : 0</td><td>1.</td></tr><tr><td colspan="2">sha384 : 0</td><td>1.</td></tr><tr><td colspan="2">sha512 : 0</td><td>1.</td></tr></table>


SOFTWARE:


<table><tr><td colspan="3">Encryption (encrypted/decrypted)</td></tr><tr><td colspan="2">null : 0</td><td>1.</td></tr><tr><td colspan="2">des : 0</td><td>1.</td></tr><tr><td colspan="2">3des : 0</td><td>1.</td></tr><tr><td colspan="2">aes : 0</td><td>1.</td></tr><tr><td colspan="2">aes-gcm : 29882</td><td>29882</td></tr><tr><td colspan="2">aria : 21688</td><td>21688</td></tr><tr><td colspan="2">seed : 153774</td><td>153774</td></tr><tr><td colspan="2">chacha20poly1305 : 29521</td><td>29521</td></tr></table>

```txt
Integrity (generated/validated)  
null : 59403 59403  
md5 : 0 1.  
sha1 : 175462 175462  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1. 
```

5. If traffic cannot be offloaded by the NPU, the CP will try to encrypt/decrypt the IPsec packets. 

# IPsec traffic processed by CP

1. Check the NPU flag and CP counter. 

# diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
----   
name $=$ test ver $= 2$ serial $= 1$ 173.1.1.1:0->11.101.1.1:0 tun_id $= 11$ 101.1.1   
bound_if $= 42$ lgwy $\equiv$ static/1 tun $\equiv$ intf/0 mode $\equiv$ auto/1 encap $\equiv$ none/0   
proxyid_num $= 1$ child_num $= 0$ refcnt $= 13$ ilast $= 0$ olast $= 0$ ad $= /0$ stat: rxp $= 8418$ txp $= 8418$ rxb $= 1251248$ txb $= 685896$ dpd: mode $\equiv$ on-demand on $= 1$ idle $= 20000\mathrm{ms}$ retry $= 3$ count $= 0$ seqno $= 0$ natt: mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ proxyid $\equiv$ test proto $= 0$ sa $= 1$ ref $= 3$ serial $= 7$ src: $0:0.0.0.0/0.0.0.0:0$ dst: $0:0.0.0.0/0.0.0.0:0$ SA: ref $= 3$ options $= 10226$ type $= 00$ soft $= 0$ mtu $= 1438$ expire $= 42037 / 0B$ replaywin $= 2048$ seqno $= 20e3$ esn $= 0$ replaywin_lastseq $= 000020e3$ itn $= 0$ life: type $= 01$ bytes $= 0 / 0$ timeout $= 42928 / 43200$ dec: spi $\equiv$ e313ac48 esp $\equiv$ aes key $= 16$ 393770842f926266530db6e43e21c4f8 ah $\equiv$ md5 key $= 16$ b2e4e025e8910e95c1745e7855479cca   
enc: spi $\equiv$ 706ffe05 esp $\equiv$ aes key $= 16$ 7ef749610335f9f50e252023926de29e ah $\equiv$ md5 key $= 16$ 0b81e4d835919ab2b8ba8edbd01aec9d   
dec:pkts/bytes $= 8418 / 685896$ , enc:pkts/bytes $= 8418 / 1251248$ npu_flag $= 00$ npu_rgwy $= 11.101.1.1$ npu_lgwy $= 173.1.1.1$ npu_solid $= 6$ dec_npuid $= 0$ enc_npuid $= 0$ FGT-D # diagnose vpn ipsec status   
All ipsec crypto devices in use:   
NP6_0: Encryption (encrypted/decrypted) null : O 1 . des : O 1 . 3des : O 1 . aes : O 1 . aes-gcm : O 1 . aria : O 1 . seed : O 1 . chacha20poly1305 : O 1 . Integrity (generated/validated) null : O 1 . md5 : O 1 . 

```txt
sha1 :0 1.   
sha256 :0 1.   
sha384 :0 1.   
sha512 :0 1. 
```


NP6_1:


```txt
Encryption (encrypted/decrypted)  
null : 14976 15357  
des : 0 1.  
3des : 0 1.  
aes : 1664 2047  
aes-gcm : 0 1.  
aria : 0 1.  
seed : 0 1.  
chacha20poly1305 : 0 1.  
Integrity (generated/validated)  
null : 0 1.  
md5 : 1664 2047  
sha1 : 14976 15357  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1. 
```


NPU Host Offloading:


```txt
Encryption (encrypted/decrypted)  
null : 3 1.  
des : 0 1.  
3des : 0 1.  
aes : 3 1.  
aes-gcm : 0 1.  
aria : 0 1.  
seed : 0 1.  
chacha20poly1305 : 0 1.  
Integrity (generated/validated)  
null : 0 1.  
md5 : 3 1.  
sha1 : 3 1.  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1. 
```

```txt
Encryption (encrypted/decrypted)  
null : 1  
des : 0  
3des : 0  
aes : 8499  
aes-gcm : 0  
aria : 0  
seed : 0  
chacha20poly1305 : 0  
Integrity (generated/validated) 
```

```txt
null : 0 1.  
md5 : 8499 8499  
sha1 : 1 1.  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1.  
SOFTWARE: Encryption (encrypted/decrypted)  
null : 0 1.  
des : 0 1.  
3des : 0 1.  
aes : 0 1.  
aes-gcm : 29882 29882  
aria : 21688 21688  
seed : 153774 153774  
chacha20poly1305 : 29521 29521  
Integrity (generated/validated)  
null : 59403 59403  
md5 : 0 1.  
sha1 : 175462 175462  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1. 
```

2.  Two options are used to control if the CP processes packets. If disabled, packets are processed by the CPU. 

```txt
config system global set ipsec-asic-offload disable set ipsec-hmac-offload disable end 
```

# IPsec traffic processed by CPU

IPsec traffic might be processed by the CPU for the following reasons: 

l Some entry-level models do not have NPUs. 

l NPU offloading and CP IPsec traffic processing manually disabled. 

l Some types of proposals - SEED, ARIA, chacha20poly1305 - are not supported by the NPU or CP. 

l NPU flag set to 00 and software encrypt/decrypt counter ticked. 

diagnose vpn tunnel list   
list all ipsec tunnel in vd 0   
name $=$ test ver $= 2$ serial $= 1$ 173.1.1.1:0->11.101.1.1:0 tun_id $= 11$ .101.1.1   
bound_if $= 42$ lgwy $\equiv$ static/1 tun $\equiv$ intf/0 mode $\equiv$ auto/1 encaps $\equiv$ none/0   
proxyid_num $= 1$ child_num $= 0$ refcnt $= 14$ ilast $= 0$ olast $= 0$ ad $= /0$ stat: rxp $= 12162$ txp $= 12162$ rxb $= 1691412$ txb $= 1008216$ dpd: mode $\equiv$ on-demand on $= 1$ idle $= 20000ms$ retry $= 3$ count $= 0$ seqno $= 0$ natt: mode $\equiv$ none draft $= 0$ interval $= 0$ remote_port $= 0$ 

proxyid $\equiv$ test proto $= 0$ sa $= 1$ ref $= 4$ serial $= 8$ src:0:0.0.0.0/0.0.0.0:0   
dst:0:0.0.0.0/0.0.0.0:0   
SA:ref $= 3$ options $= 10602$ type $= 00$ soft $= 0$ mtu $= 1453$ expire $= 42903 / 0B$ replaywin $= 2048$ seqno $= 2d70$ esn $= 0$ replaywin_lastseq $= 00002d70$ itn $= 0$ life: type $= 01$ bytes $= 0 / 0$ timeout $= 42931 / 43200$ dec: spi $\equiv$ e313ac4d esp $\equiv$ chacha20poly1305 key $= 36$ 812d1178784c1130d1586606e44e1b9ab157e31a09edbed583be1e9cc82e8c9f2655a2cf ah $\equiv$ null key $= 0$ enc: spi $= 706ffe0a$ esp $\equiv$ chacha20poly1305 key $= 36$ f2727e001e2243549b140f1614ae3df82243adb070e60c33911f461b389b05a7a642e11a ah $\equiv$ null key $= 0$ dec: pkts/bytes $= 11631 / 976356$ ,enc: pkts/bytes $= 11631 / 1627692$ npu_flag $= 00$ npu_rgwy $= 11.101.1.1$ npu_lgwy $= 173.1.1.1$ npu_solid $= 7$ dec_npuid $= 0$ enc_npuid $= 0$ 

```txt
FGT_900D # diagnose vpn ipsec status  
All ipsec crypto devices in use:  
NP6_0:  
Encryption (encrypted/decrypted)  
null : 0 1.  
des : 0 1.  
3des : 0 1.  
aes : 0 1.  
aes-gcm : 0 1.  
aria : 0 1.  
seed : 0 1.  
chacha20poly1305 : 0 1.  
Integrity (generated/validated)  
null : 0 1.  
md5 : 0 1.  
sha1 : 0 1.  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1. 
```

```txt
NP6_1: Encryption (encrypted/decrypted)  
null : 14976 15357  
des : 0 1.  
3des : 0 1.  
aes : 1664 2047  
aes-gcm : 0 1.  
aria : 0 1.  
seed : 0 1.  
chacha20poly1305 : 0 1.  
Integrity (generated/validated)  
null : 0 1.  
md5 : 1664 2047  
sha1 : 14976 15357  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1. 
```

<table><tr><td colspan="3">NPU Host Offloading: Encryption (encrypted/decrypted)</td></tr><tr><td colspan="2">null : 3</td><td>1.</td></tr><tr><td colspan="2">des : 0</td><td>1.</td></tr><tr><td colspan="2">3des : 0</td><td>1.</td></tr><tr><td colspan="2">aes : 3</td><td>1.</td></tr><tr><td colspan="2">aes-gcm : 0</td><td>1.</td></tr><tr><td colspan="2">aria : 0</td><td>1.</td></tr><tr><td colspan="2">seed : 0</td><td>1.</td></tr><tr><td colspan="2">chacha20poly1305 : 0</td><td>1.</td></tr><tr><td colspan="3">Integrity (generated/validated)</td></tr><tr><td colspan="2">null : 0</td><td>1.</td></tr><tr><td colspan="2">md5 : 3</td><td>1.</td></tr><tr><td colspan="2">sha1 : 3</td><td>1.</td></tr><tr><td colspan="2">sha256 : 0</td><td>1.</td></tr><tr><td colspan="2">sha384 : 0</td><td>1.</td></tr><tr><td colspan="2">sha512 : 0</td><td>1.</td></tr></table>

<table><tr><td colspan="3">CP8: Encryption (encrypted/decrypted)</td></tr><tr><td colspan="2">null : 1</td><td>1.</td></tr><tr><td colspan="2">des : 0</td><td>1.</td></tr><tr><td colspan="2">3des : 0</td><td>1.</td></tr><tr><td colspan="2">aes : 8865</td><td>8865</td></tr><tr><td colspan="2">aes-gcm : 0</td><td>1.</td></tr><tr><td colspan="2">aria : 0</td><td>1.</td></tr><tr><td colspan="2">seed : 0</td><td>1.</td></tr><tr><td colspan="2">chacha20poly1305 : 0</td><td>1.</td></tr><tr><td colspan="3">Integrity (generated/validated)</td></tr><tr><td colspan="2">null : 0</td><td>1.</td></tr><tr><td colspan="2">md5 : 8865</td><td>8865</td></tr><tr><td colspan="2">sha1 : 1</td><td>1.</td></tr><tr><td colspan="2">sha256 : 0</td><td>1.</td></tr><tr><td colspan="2">sha384 : 0</td><td>1.</td></tr><tr><td colspan="2">sha512 : 0</td><td>1.</td></tr></table>

<table><tr><td colspan="3">SOFTWARE: Encryption (encrypted/decrypted)</td></tr><tr><td colspan="2">null : 0</td><td>1.</td></tr><tr><td colspan="2">des : 0</td><td>1.</td></tr><tr><td colspan="2">3des : 0</td><td>1.</td></tr><tr><td colspan="2">aes : 531</td><td>531</td></tr><tr><td colspan="2">aes-gcm : 29882</td><td>29882</td></tr><tr><td colspan="2">aria : 21688</td><td>21688</td></tr><tr><td colspan="2">seed : 153774</td><td>153774</td></tr><tr><td colspan="2">chacha20poly1305 : 41156</td><td>41156</td></tr><tr><td colspan="3">Integrity (generated/validated)</td></tr><tr><td colspan="2">null : 71038</td><td>71038</td></tr><tr><td colspan="2">md5 : 531</td><td>531</td></tr><tr><td colspan="2">sha1 : 175462</td><td>175462</td></tr><tr><td colspan="2">sha256 : 0</td><td>1.</td></tr></table>

```txt
sha384 :0 1.   
sha512 :0 1. 
```

# Disable automatic ASIC offloading

When auto-asic-offload is set to disable in the firewall policy, traffic is not offloaded and the NPU hosting counter is ticked. 

```yaml
# diagnose vpn ipsec status
All ipsec crypto devices in use:
NP6_0:
Encryption (encrypted/decrypted)
null : 0 1.
des : 0 1.
3des : 0 1.
aes : 0 1.
aes-gcm : 0 1.
aria : 0 1.
seed : 0 1.
chacha20poly1305 : 0 1.
Integrity (generated/validated)
null : 0 1.
md5 : 0 1.
sha1 : 0 1.
sha256 : 0 1.
sha384 : 0 1.
sha512 : 0 1. 
```

```txt
NP6_1: Encryption (encrypted/decrypted)  
null : 14976 15357  
des : 0 1.  
3des : 0 1.  
aes : 110080 2175  
aes-gcm : 0 1.  
aria : 0 1.  
seed : 0 1.  
chacha20poly1305 : 0 1.  
Integrity (generated/validated)  
null : 0 1.  
md5 : 110080 2175  
sha1 : 14976 15357  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1. 
```

```txt
NPU Host Offloading: Encryption (encrypted/decrypted)  
null : 3 1.  
des : 0 1.  
3des : 0 1. 
```

```txt
aes : 111090 1.  
aes-gcm : 0 1.  
aria : 0 1.  
seed : 0 1.  
chacha20poly1305 : 0 1.  
Integrity (generated/validated)  
null : 0 1.  
md5 : 111090 1.  
sha1 : 3 1.  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1. 
```

# CP8:

```txt
Encryption (encrypted/decrypted)  
null : 1  
des : 0  
3des : 0  
aes : 8865  
aes-gcm : 0  
aria : 0  
seed : 0  
chacha20poly1305 : 0  
Integrity (generated/validated)  
null : 0  
md5 : 8865  
sha1 : 1  
sha256 : 0  
sha384 : 0  
sha512 : 0 
```

# SOFTWARE:

```txt
Encryption (encrypted/decrypted)  
null : 0 1.  
des : 0 1.  
3des : 0 1.  
aes : 539 539  
aes-gcm : 29882 29882  
aria : 21688 21688  
seed : 153774 153774  
chacha20poly1305 : 41259 41259  
Integrity (generated/validated)  
null : 71141 71141  
md5 : 539 539  
sha1 : 175462 175462  
sha256 : 0 1.  
sha384 : 0 1.  
sha512 : 0 1. 
```

# Encryption algorithms

This topic provides a brief introduction to IPsec phase 1 and phase 2 encryption algorithms and includes the following sections: 

l IKEv1 phase 1 encryption algorithm 

l IKEv1 phase 2 encryption algorithm 

l IKEv2 phase 1 encryption algorithm 

l IKEv2 phase 2 encryption algorithm 

l HMAC settings 

# IKEv1 phase 1 encryption algorithm

The default encryption algorithm is: 

aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1 

DES is a symmetric-key algorithm, which means the same key is used for encrypting and decrypting data. 

FortiOS supports: 

l des-md5 

l des-sha1 

l des-sha256 

l des-sha384 

l des-sha512 

3DES applies the DES algorithm three times to each data. FortiOS supports: 

l 3des-md5 

l 3des-sha1 

l 3des-sha256 

l 3des-sha384 

l 3des-sha512 

AES is a symmetric-key algorithm with different key lengths (128, 192, and 256 bits). FortiOS supports: 

l aes128-md5 

l aes128-sha1 

l aes128-sha256 

l aes128-sha384 

l aes128-sha512 

l aes192-md5 

l aes192-sha1 

l aes192-sha256 

l aes192-sha384 

l aes192-sha512 

l aes256-md5 

l aes256-sha1 

l aes256-sha256 

l aes256-sha384 

l aes256-sha512 

The ARIA algorithm is based on AES with different key lengths (128, 192, and 256 bits). FortiOS supports: 

l aria128-md5 

l aria128-sha1 

l aria128-sha256 

l aria128-sha384 

l aria128-sha512 

l aria192-md5 

l aria192-sha1 

l aria192-sha256 

l aria192-sha384 

l aria192-sha512 

l aria256-md5 

l aria256-sha1 

l aria256-sha256 

l aria256-sha384 

l aria256-sha512 

SEED is a symmetric-key algorithm. FortiOS supports: 

l seed128-md5 

l seed128-sha1 

l seed128-sha256 

l seed128-sha384 

l seed128-sha512 

Suite-B is a set of AES encryption with ICV in GCM mode. IPsec traffic can be offloaded on NP6XLite and NP7 platforms. They cannot be offloaded on other NP6 processors and below. CP9 supports Suite-B offloading, otherwise packets are encrypted and decrypted by software. FortiOS supports: 

l suite-b-gcm-128 

l suite-b-gcm-256 

See Network processors (NP7, NP7Lite, NP6, NP6XLite, and NP6Lite) and Content processors (CP10, CP9, CP9XLite, CP9Lite) in the Hardware Acceleration guide for more information. 

# IKEv1 phase 2 encryption algorithm

The default encryption algorithm is: 

aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305 

With null encryption, IPsec traffic can offload NPU/CP. FortiOS supports: 

l null-md5 

l null-sha1 

l null-sha256 

l null-sha384 

l null-sha512 

With the DES encryption algorithm, IPsec traffic can offload NPU/CP. FortiOS supports: 

l des-null 

l des-md5 

l des-sha1 

l des-sha256 

l des-sha384 

l des-sha512 

With the 3DES encryption algorithm, IPsec traffic can offload NPU/CP. FortiOS supports: 

l 3des-null 

l 3des-md5 

l 3des-sha1 

l 3des-sha256 

l 3des-sha384 

l 3des-sha512 

With the AES encryption algorithm, IPsec traffic can offload NPU/CP. FortiOS supports: 

l aes128-null 

l aes128-md5 

l aes128-sha1 

l aes128-sha256 

l aes128-sha384 

l aes128-sha512 

l aes192-null 

l aes192-md5 

l aes192-sha1 

l aes192-sha256 

l aes192-sha384 

l aes192-sha512 

l aes256-null 

l aes256-md5 

l aes256-sha1 

l aes256-sha256 

l aes256-sha384 

l aes256-sha512 

With the AESGCM encryption algorithm, IPsec traffic cannot offload NPU/CP. FortiOS supports: 

l aes128gcm 

l aes256gcm 