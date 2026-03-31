a. Go to Network $>$ SD-WAN and select the SD-WAN Rules tab: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/381b35eb43b4fc46283882103b3396f94583ae2337a0dbeb515d7e8d241b56a6.jpg)


b. Run the following CLI command: 

# diagnose sys sdwan service4   
Service(1):Address Mode(IPV4) flags $= 0\mathrm{x}0$ Gen(2)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(6:80->80)，Mode(manual) Members: 1:Seq_num(2 FGT_AWS_Tun)，dead Src address: 0.0.0.0-255.255.255.255 Dst address: 10.0.2.0-10.0.2.255   
Service(2):Address Mode(IPV4) flags $= 0\mathrm{x}0$ Gen(1)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(6:22->22)，Mode(manual) Members: 1:Seq_num(1 AWS_VPG)，alive,selected Src address: 0.0.0.0-255.255.255.255 Dst address: 10.0.2.0-10.0.2.255   
Service(3):Address Mode(IPV4) flags $= 0\mathrm{x}0$ Gen(2)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(6:443->443)，Mode(manual) Members: 1:Seq_num(2 FGT_AWS_Tun)，dead Src address: 0.0.0.0-255.255.255.255 Dst address: 10.0.2.0-10.0.2.255   
Service(4):Address Mode(IPV4) flags $= 0\mathrm{x}0$ Gen(1)，TOS $(0\mathrm{x}0 / 0\mathrm{x}0)$ ，Protocol(0：1->65535)，Mode(manual) Members: 1:Seq_num(1 AWS_VPG)，alive,selected Src address: 0.0.0.0-255.255.255.255 Dst address: 10.0.2.21-10.0.2.21 

3. Sessions are redirected to the working tunnel: 

a. Run the following CLI command: 

# diagnose sys session list   
session info: proto $= 6$ proto_state $= 11$ duration $= 3$ expire $= 3596$ timeout $= 3600$ flags $= 00000000$ socketype $\equiv 0$ socketport $\equiv 0$ av_idx $\equiv 0$ use $= 4$ origin-shaper=   
reply-shaper=   
per_ip_shaper=   
class_id $\equiv 0$ ha_id $\equiv 0$ policy_dir $\equiv 0$ tunnel $\equiv$ AWS_VPG/ vlan\_cos $= 0 / 255$ state $\equiv$ log may_dirty ndr npu f00 csf syncd_log app_valid   
statistic(bytes/packets/allow_err): org $= 504 / 4 / 1$ reply $= 620 / 3 / 1$ tuples $= 3$ tx speed(Bps/kbps): 150/1 rx speed(Bps/kbps): 184/1   
orgin->sink: org pre->post, reply pre->post dev $= 0 - > 17 / 17 - > 0$ gwy $= 169.254.55.153 / 0.0.0.0$ hook $\equiv$ post dir $\equiv$ org act $\equiv$ snat 10.100.88.101:56373->10.0.2.20:80(169.254.55.154:56373)   
hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 10.0.2.20:80->169.254.55.154:56373(10.100.88.101:56373)   
hook $\equiv$ post dir $\equiv$ reply act $\equiv$ noop 10.0.2.20:80->10.100.88.101:56373(0.0.0.0:0)   
pos/(before,after) $0 / (0,0)$ , $0 / (0,0)$ src_mac $\equiv 00:09:0f:00:03:01$ misc $\equiv 0$ policy_id $= 32$ auth_info $\equiv 0$ chk_client_info $= 0$ vd $= 0$ serial $\equiv 0\text{串} 8\text{串} 7\text{串} 99$ tos $\equiv$ ff/ff app_list $= 2000$ app $= 34050$ url_cat $= 0$ rpdb_link_id $\equiv$ 80000000 rpdb_svc_id $\equiv 0$ ngfwid=n/a   
npu_state $= 0\times 3041008$ session info: proto $= 6$ proto_state $= 66$ duration $= 3$ expire $= 1$ timeout $= 3600$ flags $= 00000000$ socktype $\equiv 0$ sockport $\equiv 0$ av_idx $= 0$ use $= 4$ origin-shaper=   
reply-shaper=   
per_ip_shaper=   
class_id $\equiv 0$ ha_id $\equiv 0$ policy_dir $\equiv 0$ tunnel $\equiv$ AWS_VPG/vlan_cost $= 0 / 255$ state $\equiv$ log may_dirty ndr fOo csf syncd log   
statistic(bytes/packets/allow_err): org $= 48 / 1 / 0$ reply $= 40 / 1 / 1$ tuples $= 3$ tx speed(Bps/kbps): 15/0 rx speed(Bps/kbps): 12/0   
orgin->sink: org pre->post, reply pre->post dev $= 5 - > 17 / 17 - > 5$ gwy $= 169.254.55.153 / 10.100.88.101$ hook $\equiv$ post dir $\equiv$ org act $\equiv$ smat 1O.1OO.88.1O1:56383->1O.O.2.2O:443(169.254.55.154:56383)   
hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 1O. O.2.2O:443->169.254.55.154:56383(1O.1OO.88.1O1:56383)   
hook $\equiv$ post dir $\equiv$ reply act $\equiv$ noop 1O. O.2.2O:443->1O.1OO.88.1O1:56383( O.O.O.O.O):   
pos/(before,after) $^{\mathrm{O}} / (\mathrm{O},\mathrm{O})$ , $^{\mathrm{O}} / (\mathrm{O},\mathrm{O})$ src_mac $\equiv 0\text{串} 8\text{串} 9:0\text{f}:0\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O}:\text{O} : = 2$ misc $\equiv 0$ policy_id $= 32$ auth_info $= 0$ chk_client_info $= 0$ vd $= 0$ serial $\equiv 0\text{串} 8\text{串} 7\text{串} 99$ tos $\equiv$ ff/ff app_list $= 2000$ app $= 0$ url_cat $= 0$ rpdb_link_id $= 80000000$ rpdb_svc_id $= 0$ ngfwid=n/a   
npu_state $= 0\times 3041008$ total session 2 

4. Routes to the FGT_AWS_Tun tunnel are removed: 

a. If Optimal dashboards is selected, go to Dashboard $>$ Network and expand the Routing widget to view the routing table. 

If Comprehensive dashboards is selected, go to Dashboard $>$ Routing Monitor and select Static & Dynamic in the widget toolbar to view the routing table: 

<table><tr><td>Network</td><td>Gateway IP</td><td>Interfaces</td><td>Distance</td><td>IP Version</td><td>Type</td></tr><tr><td colspan="6">IPv4 40</td></tr><tr><td>0.0.0.0/0</td><td>10.100.64.254</td><td>Internet_A (port1)</td><td>1</td><td>IPv4</td><td>Static</td></tr><tr><td>0.0.0.0/0</td><td>10.100.65.254</td><td>Internet_B (port5)</td><td>1</td><td>IPv4</td><td>Static</td></tr><tr><td>10.0.2.0/24</td><td>169.254.55.153</td><td>AWS_VPG</td><td>1</td><td>IPv4</td><td>Static</td></tr><tr><td>10.0.10.0/24</td><td>0.0.0.0</td><td>VPN_A_Tunnel (Branch-HQ-A)</td><td>0</td><td>IPv4</td><td>Connected</td></tr><tr><td>10.0.10.1/32</td><td>0.0.0.0</td><td>VPN_A_Tunnel (Branch-HQ-A)</td><td>0</td><td>IPv4</td><td>Connected</td></tr></table>

b. Run the following CLI command: 

```markdown
# get router info routing-table all   
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP O - OSPF, IA - OSPF inter area N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2 E1 - OSPF external type 1, E2 - OSPF external type 2 i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area \* - candidate default   
Routing table for VRF=0   
S\* 0.0.0.0/0 [1/0] via 10.100.64.254, port1 [1/0] via 10.100.65.254, port5   
S 10.0.2.0/24 [1/0] via 169.254.55.153, AWS_VPG   
C 10.0.10.0/24 is directly connected, Branch-HQ-A   
C 10.0.10.1/32 is directly connected, Branch-HQ-A   
... 
```

# Zero Trust Network Access

This section includes information about ZTNA related features: 

l Zero Trust Network Access introduction on page 1504 

l Basic ZTNA configuration on page 1507 

l Establish device identity and trust context with FortiClient EMS on page 1519 

l ZTNA scalability support for concurrent endpoints on page 1525 

l SSL certificate based authentication on page 1528 

l Full versus simple ZTNA policies on page 1530 

l ZTNA advanced configurations on page 1542 

l ZTNA configuration examples on page 1565 

l ZTNA troubleshooting and debugging commands on page 1665 

l ZTNA troubleshooting scenarios on page 1671 

l ZTNA troubleshooting with error messages on page 1676 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

# Zero Trust Network Access introduction

Zero Trust Network Access (ZTNA) is an access control method that uses client device identification, authentication, and security posture tags (formerly ZTNA tags) to provide role-based application access. It gives administrators the flexibility to manage network access for On-net local users and Off-net remote users. Access to applications is granted only after device verification, authenticating the user’s identity, authorizing the user, and then performing context based posture checks using security posture tags. 

Traditionally, a user and a device have different sets of rules for on-net access and off-net VPN access to company resources. With a distributed workforce and access that spans company networks, data centers, and cloud, managing the rules can become complex. User experience is also affected when multiple VPNs are needed to get to various resources. ZTNA can improve this experience. 

# ZTNA application gateway and IP/MAC based access control

l ZTNA application gateway allows users to securely access resources through an SSL encrypted access proxy. This simplifies remote access by eliminating the use of VPNs. 

l IP/MAC based access control combines IP/MAC with security posture tags for identification and security posture check to implement role-based zero trust access. 

# ZTNA telemetry, tags, and policy enforcement

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d6f8b8d7079a5cab48bdc0fdb2c167af8bafc23e07946a9d17b890ecd8a539ac.jpg)


When On-net and Off-net FortiClient endpoints register to FortiClient EMS, device information, log on user information, and security posture are all shared over ZTNA telemetry with the EMS server. Clients also make a certificate signing request to obtain a client certificate from the EMS that is acting as the ZTNA Certificate Authority (CA). 

Based on the client information, EMS applies matching Zero Trust tagging rules to tag the clients. These tags, and the client certificate information, are synchronized with the FortiGate in real-time. This allows the FortiGate to verify the client's identity using the client certificate, and grant access based on the security posture tags applied in the ZTNA policy. 

For more information, see Establish device identity and trust context with FortiClient EMS on page 1519. 

# Application gateway

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/21cdc7e07497bc9283ab156795a5edb16ddf44fb2bd369901ea907badba8142e.jpg)


The FortiGate application gateway can proxy HTTP, SSH, RDP, SMB, FTP, and other TCP traffic over secure connections with the client. This enables seamless access from the client to the protected servers, without needing to form IPsec tunnels. 

# HTTPS access proxy

The FortiGate HTTPS access proxy works as a reverse proxy for the HTTP server. When a client connects to a webpage hosted by the protected server, the address resolves to the FortiGate’s access proxy VIP. The FortiGate proxies the connection and takes steps to authenticate the user. It prompts the user for their certificate on the browser, and verifies this against the ZTNA endpoint record that is synchronized from the EMS. If an authentication scheme, such as SAML authentication, is configured, the client is redirected to a captive portal for sign-on. If this passes, traffic is allowed based on ZTNA policies, and the FortiGate returns the webpage to the client. 

For example configurations, see ZTNA HTTPS access proxy example on page 1566, ZTNA HTTPS access proxy with basic authentication example on page 1577, and ZTNA application gateway with SAML authentication example on page 1602. 

# TCP forwarding access proxy (TFAP)

The TCP forwarding access proxy works as a special type of HTTPS reverse proxy. Instead of proxying traffic to a web server, TCP traffic is tunneled between the client and the access proxy over HTTPS, and forwarded to the protected resource. The FortiClient on the remote endpoint intercepts traffic destined for the protected resources and routes them to the FortiGate proxy gateway. An HTTPS connection is made to the FortiGate’s access proxy VIP, where the client certificate is verified and access is granted based on the ZTNA policies. TCP traffic is forwarded from the FortiGate to the protected resource, and an end to end connection is established. To reduce overhead, you can disable access proxy encryption on the client, as some TCP protocols, like RDP, are already secure. The TCP forwarding access proxy supports UTM scanning and deep inspection for HTTP, HTTPS, SMTP, SMTPS, IMAP, IMAPS, POP3, POP3S, SMB, and CIFS. 

For an example configuration, see ZTNA TCP forwarding access proxy example on page 1585. 

# SSH access proxy

The SSH access proxy provides some benefits to proxying SSH connections over TFAP, including allowing SSH deep inspection, performing optional SSH host-key validation, and allowing one-time user authentication to authenticate the ZTNA SSH access proxy connection and SSH server connection. 

For an example configuration, see ZTNA SSH access proxy example on page 1595. 

# Basic ZTNA configuration components

The basic components required to configure ZTNA application gateway on the FortiGate are: 

1. FortiClient EMS fabric connector and security posture tags. 

2. FortiClient EMS running version 7.0.0 or later or FortiClient EMS Cloud. 

3. FortiClient running 7.0.0 or later. 

4. ZTNA server 

5. ZTNA policy 

6. (Optional) User authentication 

# 7. (Optional) HA configurations

For configuration details, see Basic ZTNA configuration on page 1507. 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

# Basic ZTNA configuration

To deploy a ZTNA application gateway, configure the following components on the FortiGate: 

1. Configure a FortiClient EMS connector on page 1507 

2. Configure a ZTNA server on page 1509 

3. Configure a ZTNA policy on page 1513 

4. Optional authentication on page 1516 

5. Optional HA configurations on page 1519 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/f4c2ff6a98737b967f6ef6c3414d1cb055c8b086219c3c3090ab0365379e4e1c.jpg)


To configure ZTNA in the GUI, go to System $>$ Feature Visibility and enable Zero Trust Network Access. 

# Configure a FortiClient EMS connector

# To add an on-premise FortiClient EMS server in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the FortiClient EMS card. 

2. Set the Status to Enabled for one of the EMS servers. 

3. Enter a name for the connector and the IP address or FQDN of the EMS. 

4. Click OK. 

5. A window appears to verify the EMS server certificate. Click Accept. See FortiClient EMS for more information. 

# To add an on-premise FortiClient EMS server in the CLI:

```txt
config endpoint-control fctems edit <ems-id> set server <server IP or domain> next end 
```

# To add FortiClient EMS Cloud in the GUI:

1. Go to Security Fabric $>$ Fabric Connectors and double-click the FortiClient EMS card. 

2. Set the Status to Enabled for one of the EMS servers. 

3. Set the Type to FortiClient EMS Cloud. 

4. Enter a name for the connector. 

5. Click OK. A window appears to verify the EMS server certificate. 

6. Click Accept. 

See FortiClient EMS for more information. 

# To add FortiClient EMS Cloud in the CLI:

```txt
config endpoint-control fitems edit <ems-id> set fortinetone-cloud-authentication enable set certificate string> next end 
```

# Security posture tags

After the FortiGate connects to the FortiClient EMS, it automatically synchronizes security posture tags (formerly ZTNA tags). Security posture tags are generated from tagging rules configured on the FortiClient EMS. These tagging rules are based on various posture checks that can be applied on the endpoints. See Endpoint Posture Check Reference. 

# To view the synchronized security posture tags in the GUI:

1. Go to Policy & Objects $>$ ZTNA and select the Security Posture Tag tab. 

2. Hover the cursor over a tag name to view more information about the tag, such as its resolved addresses. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7012aee619a1741f165e890512294a2bceb1b17821ca50887a2f313b7aabea75.jpg)


# To create a security posture tag group in the GUI:

1. Go to Policy & Objects $>$ ZTNA and select the Security Posture Tag Group tab. 

2. Click Create New. 

3. Enter a name for the group and select the group members. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7085404ed815516bdedb415f5c80565cd077ddee9c923f73f582f69a8cc32a3b.jpg)


4. Click OK. 

To view the synchronized security posture tags in the CLI: 

```txt
diagnose firewalldynamiceaddress #diagnosefirewalldynamiclist 
```

To create a security posture tag group in the CLI: 

```txt
config firewalladdrgrp edit<groupname> set category ztna-ems-tag set member <members> next   
end 
```

# Configure a ZTNA server

To configure a ZTNA server, define the access proxy VIP and the real servers that clients will connect to. The access proxy VIP is the FortiGate ZTNA gateway that clients make HTTPS connections to. The service/server mappings define the virtual host matching rules and the real server mappings of the HTTPS requests. 

# To create a ZTNA server for HTTPS access proxy in the GUI:

1. Go to Policy & Objects $>$ ZTNA and select the ZTNA Server tab. 

2. Click Create New. 

3. Enter a name for the server. 

4. Select an Interface. The IP address and Port fields are automatically filled in based on the interface selection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/757df55e66bbfb32c2eb439c458df598ce8f481187b61198b3aa479c53a27e6a.jpg)


Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet. 

You may specify the IP address as 0.0.0.0 if an interface other than Any is selected. The ZTNA Application Gateway IP address will dynamically use the primary and secondary IPv4 address of the interface as its external IP address. 

5. Select the Default certificate. Clients will be presented with this certificate when they connect to the access proxy VIP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/fed844d4627451af80611ef502b0e5df2f8e6f8362ad97ee7ecb077dbbaf2aa4.jpg)


6. Add a server mapping: 

a. In the Service/server mapping table, click Create New. 

b. Set Service to HTTPS. 

c. Set Virtual Host to Any Host or Specify. 

l Any Host: Any request that resolves to the access proxy VIP will be mapped to your real servers. For example, if both www.example1.com and www.example2.com resolve to the VIP, then both requests are mapped to your real servers. 

l Specify: Enter the name or IP address of the host that the request must match. For example, if www.example1.com is entered as the host, then only requests to www.example1.com will match. 

d. Configure the path as needed. 

The path can be matched by substring, wildcard, or regular expression. For example, if the virtual host is specified as www.example1.com, and the path substring is map1, then www.example1.com/map1 will be matched. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/6e9478fb8823c6d257822dfb215efd062655cd2ca40ed1855922b3b1642fec29.jpg)


e. In the Server section, enter the server IP address and port number. 

f. Click OK. 

7. Click OK. 

8. Use the CLI to add additional servers and mappings to the ZTNA server. 

After additional servers and mappings are added, the Load balancing option is visible in the GUI and CLI. Starting in FortiOS 7.6.4, certificate verification of the real server is enabled by default. You can manually adjust the setting using the following CLI command: 

```txt
config realservers edit <id> set verify-cert {enable | disable} next end 
```

```txt
config firewallaccess-proxy edit"ZTNA-Server" config api-gateway edit1 config realservers edit0 setip <real server 2 address> set port <real server 2 port> next end next end next 
```

# To create a ZTNA server and access proxy VIP in the CLI:

1. Configure an access proxy VIP: 

```typescript
config firewallvip edit<name> set type access-proxy setextip <external IP> setextinf <external interface> set server-type{https|ssh} setexportport <external port> set empty-cert-action{accept|block|accept-unmanageable} setuser-agent-detect{enable|disable} setclient-cert{enable|disable} setssl-certificate <certificate> next end 
```

2. If the virtual host is specified, configure the virtual host: 

```txt
config firewallaccess-proxy-virtual-hostedit<autogeneratedwhenconfiguredfromGUI>setssl-certificates<certificate>set host<hostnameorIP>set host-type{sub-string|wildcard}nextend 
```

3. Configure the server and path mapping: 

```txt
config firewallaccess-proxy   
edit <name> setvip <vip name> set client-cert{enable| disable} set log-blocked-traffic{enable| disable} config api-gateway edit 1 seturl-map<mapped path> set service{http|https|tcp-forwarding|samlsp} set virtual-host{nameofvirtual-hostifspecified} seturl-map-type{sub-string|wildcard|regex} config realservers edit 1 set addr-type ip setip<ip of real server> set port<port> setstatus{active|standby|disable} sethealth-check{enable| disable} settranslate-host{enable| disable} setverify-cert{enable| disable} next end set ldb-method static 
```

```txt
set persistence none set ssl-dh-bits 2048 set ssl-algorithm high set ssl-min-version TLS-1.1 set ssl-max-version TLS-1.3 next end next end 
```

# Configure a ZTNA policy

A ZTNA policy is used to enforce zero trust role based access control by using security posture tags or tag groups to verify a device’s security posture. A ZTNA policy can also utilize security profiles to protect this traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/2c8e9369bfe76537900455f8a393686302d3c8c2714570d727d46347a100f856.jpg)


In earlier versions, ZTNA rules were special proxy policies that controlled access to the ZTNA servers, and they could be configured from the Policy & Objects > ZTNA > ZTNA Rules tab. However, on this version and above, these special proxy policies are now configured from Policy & Objects $>$ Proxy Policy page. 

There are two ways to configure ZTNA rules in the GUI by using a full or simple ZTNA policy: 

l Full ZTNA policy: The legacy method for configuring access-proxy policies. 

l Simple ZTNA policy: A simplified method for configuring a ZTNA policy using firewall policies. This method covers most functionality of a Full ZTNA policy, except it cannot control access based on destination interface or real server’s destination address. 

# To configure a simple ZTNA policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 

3. Enter a name for the ZTNA policy. 

4. Select the Action. 

5. Set Type to ZTNA. 

6. Select an Incoming Interface and Source. 

7. Add the security posture tags or tag groups that are allowed access. If multiple tags are included, the matching method is set to Any by default. 

8. Select the ZTNA server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/16b0f00e7fbf26df8d0cd399848fe544960c0a85bdcfeba82c13e610e45fd6a5.jpg)


9. Configure the remaining options as needed. 

10. Click OK. 


To configure a simple ZTNA policy in the CLI:


```txt
config firewall policy edit 1 set name <ZTNA policy name> set srcintf <interface> set dstintf "any" set action accept set srcaddr "all" set dstaddr <access proxyvip> set ztna-ems-tag <security posture tags> set schedule "always" set nat enable next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5ed7fdd457aaf85917e22786a6de3ff1a395563bdaa70acaf72ee689199016e2.jpg)


The dstintf command cannot be modified. 

# To configure a full ZTNA policy in the GUI:

1. Go to System $>$ Feature Visibility. 

2. Under Security Features, enable Explicit Proxy. 

3. Click Apply. 

4. Go to Policy & Objects $>$ Proxy Policy. 

5. Click Create New. 

6. Enter a name for the rule. 

7. Select an Incoming Interface and Source. 

8. Add the security posture tags or tag groups that are allowed access. If multiple tags are included, the matching method is set to Any by default. 

9. Select the Destination. 

10. Select the ZTNA Server. 

11. Select the Action. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/543ee001c4639bb62b7e89b7b190c5abb2611e192132c66e7a1263d44886cd94.jpg)


12. Configure the remaining options as needed. 

13. Click OK. 

# To configure a full ZTNA policy in the CLI:

```txt
config firewall proxy-policy edit 1 set name <ZTNA policy name> set proxy access-proxy set access-proxy <access proxy> set srcintf <interface> set srcaddr "all" set transparent {enable | disable} set dstaddr "all" set ztna-ems-tag <security posture tag(s)> set ztna-ems-tag-negate {enable | disable} set ztna-tags-match-logic {or | and} set action accept set schedule "always" 
```

```tcl
set logtraffic all   
set poolname <ip_pool>   
set utm-status enable   
set ssl-ssh-profile <inspection profile>   
next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/bfaca5fd5853bc9845087174e0c42ddf32c464658efa4422c2d032223782d789.jpg)


The transparent and poolname settings cannot be enabled at the same time. Use one setting at a time when configuring ZTNA policies. 

# Optional authentication

To configure authentication to the access proxy, you must configure an authentication scheme and authentication rule in the GUI or CLI. They are used to authenticate proxy-based policies, similar to configuring authentication for explicit and transparent proxy. 

The authentication scheme defines the method of authentication that is applied. For ZTNA, basic HTTP and SAML methods are supported. Each method has additional settings to define the data source to check against. For example, with basic HTTP authentication, a user database can reference an LDAP server, RADIUS server, local database, or other supported authentication servers that the user is authenticated against. 

The authentication rule defines the proxy sources and destinations that require authentication, and which authentication scheme to apply. For ZTNA, active authentication method is supported. The active authentication method references a scheme where users are actively prompted for authentication, like with basic authentication. 

After the authentication rule triggers the method to authenticate the user, a successful authentication returns the groups that the user belongs to. In the ZTNA policy you can define a user or user group as the allowed source. Only users that match that user or group are allowed through the proxy policy. 

# To configure a basic authentication scheme in the GUI:

1. Go to Policy & Objects $>$ Authentication. 

2. Go to the Authentication Schemes tab. 

3. Click Create New. 

4. Enter a name for the scheme. 

5. Set the Method as Basic. 

6. Select the User database as required. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/36389b0829514d4394508c8505ff85713dfe10df874ec3afcfd809d9e20e2a40.jpg)


# 7. Click OK.

# To configure a basic authentication scheme in the CLI:

```txt
config authentication scheme edit <name> set method basic set user-database <auth server> next end 
```

# To configure an authentication rule in the GUI:

1. Go to Policy & Objects $>$ Authentication. 

2. Click Create New. 

3. Enter a name for the rule. 

4. Select the Source Address. 

5. Select the Incoming interface. 

6. Select the Authentication Scheme. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/ead73e07ee733ac3a1d1308cc3ed592c97312b003a1a327a83fc1da0b15b0097.jpg)


# 7. Click OK.

# To configure an authentication rule in the CLI:

```txt
config authentication rule edit <name> set status enable set protocol http set srcintf <interface> set srcaddr <address> set dstaddr <address> set ip-based enable set active-auth-method <active auth scheme> next end 
```

# To apply a user group to a full ZTNA policy in the GUI:

1. Go to Policy & Objects $>$ Proxy Policy. 

2. Edit an existing rule, or click Create New to create a new rule. 

3. Click in the Source field, select the User tab, and select the users and user groups that will be allowed access. 

4. Configure the remaining settings as required. 

5. Click OK. 

# To apply a user group to a full ZTNA policy in the CLI:

```txt
config firewall proxy-policy edit <policy ID> set name <ZTNA policy name> set proxy access-proxy set access-proxy <access proxy> set srcintf <interface> set srcaddr "all" set dstaddr "all" set ztna-ems-tag <security posture tags> set ztna-ems-tag-negate {enable | disable} set ztna-tags-match-logic {or | and} set action accept set schedule "always" set logtraffic all set groups <user group> set utm-status enable set ssl-ssh-profile <inspection profile> next end 
```

The authentication rule and scheme defines the method used to authenticate users. With basic HTTP authentication, a sign in prompt is shown after the client certificate prompt. After the authentication passes, the returned groups that the user is a member of are checked against the user groups that are defined in the ZTNA policy. If a group matches, then the user is allowed access after passing a posture check. 

For basic setup information, see ZTNA HTTPS access proxy with basic authentication example on page 1577. 

For advanced setup information, see ZTNA application gateway with SAML authentication example on page 1602 and ZTNA application gateway with SAML and MFA using FortiAuthenticator example on page 1607. 

# Optional HA configurations

User information and TLS sessions are synchronized between HA members for ZTNA proxy sessions. When a failover occurs, the new primary unit will continue allowing sessions from the logged in users without asking for the client certificate and re-authentication again. 

There are no special configurations for HA. Refer to HA active-passive cluster setup on page 3601 and HA active-active cluster setup on page 3609 to configure your HA cluster. 

# HTTP access proxy vs TCP forwarding access proxy

In an HTTP access proxy connection, there is no configurations needed on the client endpoint. Users can simply access the HTTP website on a browser by entering its URL. For TCP forwarding access proxy, a ZTNA rule must be configured on the FortiClient endpoint. This rule instructs FortiClient to listen to traffic to the destination address and port, and redirects the traffic to the FortiGate access proxy over HTTPS. 

When deciding between using HTTP access proxy or TFAP for accessing web applications, consider the following. 

l Use HTTP access proxy when the protected web application address can be resolved by the remote users publicly. 

l Use TFAP when the protected application address can only be resolved on the internal network. TCP forwarding rules allow the FortiClient to intercept the request to the destination address and forward them to the application gateway. 

For more information, see ZTNA TCP forwarding access proxy example on page 1585. 

# Establish device identity and trust context with FortiClient EMS

How device identity is established through client certificates, and how device trust context is established between FortiClient, FortiClient EMS, and the FortiGate, are integral to ZTNA. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/480c5700962c36f38fc93dfdc43a93954e90e4b2f5a81ccf0c922a77d40a411a.jpg)


# Device roles

# FortiClient

FortiClient endpoints provide the following information to FortiClient EMS when they register to the EMS: 

l Device information (network details, operating system, model, and others) 

l Logged on user information 

l Security posture (On-net/Off-net, antivirus software, vulnerability status, and others) 

It also requests and obtains a client device certificate from the EMS ZTNA Certificate Authority (CA) when it registers to FortiClient EMS. The client uses this certificate to identify itself to the FortiGate. 

# FortiClient EMS

FortiClient EMS issues and signs the client certificate with the FortiClient UID, certificate serial number, and EMS serial number. The certificate is then synchronized to the FortiGate. EMS also shares its EMS ZTNA CA certificate with the FortiGate, so that the FortiGate can use it to authenticate the clients. 

FortiClient EMS uses zero trust tagging rules to tag endpoints based on the information that it has on each endpoint. The tags are also shared with the FortiGate. See Endpoint Posture Check Reference for a list of the endpoint posture checks that EMS can perform. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/f6145b26b865b75ff0fec5c04a20f700618c579f26505740033fc47f4ed5451f.jpg)


Each security posture tag creates two firewall addresses in all VDOMs on a FortiGate. One firewall address is the IP address, and the other firewall address is the MAC address. Because each FortiGate model has a global limit and a per-VDOM limit for the maximum number of supported firewall addresses, the FortiGate model determines the maximum number of security posture tags allowable by that unit, which is the maximum number of firewall address divided by two. For each FortiGate model's limit, see the Maximum Values table. 

# FortiGate

The FortiGate maintains a continuous connection to the EMS server to synchronize endpoint device information, including primarily: 

l FortiClient UID 

l Client certificate SN 

l EMS SN 

l Device credentials (user/domain) 

l Network details (IP and MAC address and routing to the FortiGate) 

When a device's information changes, such as when a client moves from on-net to off-net, or their security posture changes, EMS is updated with the new device information and then updates the FortiGate. The FortiGate's WAD daemon can use this information when processing ZTNA traffic. If an endpoint's security posture change causes it to no longer match the ZTNA policy criteria on an existing session, then the session is terminated. 

# Certificate management on FortiClient EMS

FortiClient EMS has a default_ZTNARootCA certificate generated by default that the ZTNA CA uses to sign CSRs from the FortiClient endpoints. Clicking the refresh button revokes and updates the root CA, forcing updates to the FortiGate and FortiClient endpoints by generating new certificates for each client. Starting with FortiClient EMS 7.4.3, a custom root certificate and key can be uploaded to replace the default certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/238f9afdbf7a81641622a771acef5abf744692dea58ea163f439309aaf11c92a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/945847ac49f9286ecd32a844a085a2d01acf61e93dfa0da84442e4a3c73cae69.jpg)


Do not confuse the EMS CA certificate (ZTNA) with the SSL certificate. The latter is the server certificate that is used by EMS for HTTPS access and fabric connectivity to the EMS server. 

EMS can also manage individual client certificates. To revoke the current client certificate that is used by the endpoint: go to Endpoint $>$ All Endpoints, select the client, and click Action $>$ Revoke Client Certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/35877b233d948b6a18d8d41df71a12bbef4d92f7ba60884a02b4f5c28899530f.jpg)


# Locating and viewing the client certificate on an endpoint

In Windows, FortiClient automatically installs certificates into the certificate store. The certificate information in the store, such as certificate UID and SN, should match the information on EMS and the FortiGate. 

To locate certificates on other operating systems, consult the vendor documentation. 

# To locate the client certificate and EMS ZTNA CA certificate on a Windows PC:

1. In the Windows search box, enter user certificate and click Manage user certificates from the results. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/a2851466f48239273f48616a102f21367dcc83caf62298497f3648ce8581b6ff.jpg)


2. In the certificate manager, go to Certificates - Current User $>$ Personal $>$ Certificates and find the certificate that is issued by the FortiClient EMS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d191d7bd6681f1e4c4bec05b3a28cb9406c55c7727e9bd285508e666aed41a4e.jpg)


3. Right-click on it and select Properties. 

4. The General tab shows the client certificate UID and the issue and expiry dates. The Details tab show the certificate SN. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/07a6ccf5699dfd8a613648c1534cb3cd017500d7297851d0c66232b15c88910b.jpg)


5. Go to the Certificate Path tab to see the full certificate chain. 

6. Select the root CA and click View Certificate to view the details about the EMS ZTNA CA certificate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/dc510dd987d452c1ad3eacb8861c3efcc811855bf1e43bf7edfc0f02f7fce9bc.jpg)


# Verifying that the client information is synchronized to the FortiGate

The following diagnose commands help to verify the presence of matching endpoint record, and information such as the client UID, client certificate SN, and EMS certificate SN on the FortiGate. If any of the information is missing or incomplete, client certificate authentication might fail because the 

corresponding endpoint entry is not found. More in-depth diagnosis would be needed to determine the reason for the missing records. 

<table><tr><td>Command</td><td>Description</td></tr><tr><td># diagnose endpoint ec-shm list &lt;ip&gt; &lt;mac&gt; &lt;EMSserial_number&gt; &lt;EMStenant_id&gt;</td><td>Show the endpoint record list. Optionally, add filters.</td></tr><tr><td># diagnose wad dev query-by uid &lt;uid&gt; &lt;ems sn&gt;&lt;ems tenant id&gt;</td><td>Query from WAD diagnose command by UID.</td></tr><tr><td># diagnose wad dev query-by ipv4 &lt;ip&gt;</td><td>Query from WAD diagnose command by IP address.</td></tr><tr><td># diagnose test application fcnacd 7</td><td>Check the FortiClient NAC daemon ZTNA and route cache.</td></tr><tr><td># diagnose test application fcnacd 8</td><td></td></tr><tr><td>#diagnose test application fcnacd 5</td><td>Force a sync with the FortiClient EMS server.</td></tr></table>

# To check the endpoint record list for IP address 10.0.3.2:

```txt
# diagnose endpoint ec-shm list 10.0.3.2  
Record 0:  
    IP Address = 10.0.3.2  
    MAC Address = 02:09:0f:00:03:03  
    MAC list =  
        VDOM = (-1)  
    EMS serial number: FCTEMS8822001975  
    EMS tenant id: 000000000000000000000000000  
    Client cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0  
    Public IP address: 34.23.223.220  
    Quarantined: no  
    Online status: online  
    Registration status: registered  
    On-net status: on-net  
    Gateway Interface:  
    FortiClient version: 7.2.0  
    AVDB version: 1.0  
    FortiClient app signature version: 23.544  
    FortiClient vulnerability scan engine version: 2.34  
    FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA  
    ...  
    Number of Routes: (0)  
online records: 1; offline records: 0; quarantined records: 0; out-of-sync records: 0 
```

# To check the tags that are processed by the WAD daemon for a particular device:

```txt
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8822001975 000000000000000000000000 
```

```txt
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA  
Attr of type=4, length=0, value(ascii)=  
Attr of type=6, length=1, value(ascii)=true  
Attr of type=5, length=40, value(ascii)=2B8D4FF0E71FE7E064288FE1B4F87E25232092D0  
Attr of type=3, length=66, value(ascii)=ZTNA_Domain-Users_FCTEMS88220019750000000000000000000000000000000000  
Attr of type=3, length=68, value(ascii)=ZTNA_Remote-Allowed_FCTEMS8822001975000000000000000000000000000  
Attr of type=3, length=83, value(ascii)=ZTNA_Group-Membership-Domain-Users_FCTEMS8822001975000000000000000000000000  
Attr of type=3, length=58, value(ascii)=CLASS_Low_FCTEMS8822001975000000000000000000000000000  
Attr of type=3, length=77, value(ascii)=ZTNA_Malicious-File-Detected_FCTEMS8822001975000000000000000000000  
Attr of type=3, length=61, value(ascii)=CLASS_Remote_FCTEMS8822001975000000000000000000 
```

# To check the FortiNAC daemon cache:

```txt
# diagnose test application fcnacd 7  
Entry #1:  
- UID: 9A016B5A6E914B42AD4168C066EB04CA  
- EMS Fabric ID: FCTEMS8822001975:00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001  
- Sys upd time: 2023-05-03 16:48:15.1107479  
- Tag upd time: 2023-05-03 16:48:15.1107479  
llsidx_mask = 0x0000001  
#ID: 0  
UID: 9A016B5A6E914B42AD4168C066EB04CA  
State: sysinfo:1, tag:1, tagsz:1, out-of-sync:0  
Owner:  
Cert SN: 2B8D4FFO71FE7E064288FE1B4F87E25232092D0  
online: Yes  
Route IP: 0.0.0.0  
vfid: 0  
has more:No  
Tags:  
idx: 0, tdl:1 name:Domain-Users  
idx: 1, tdl:1 name:Remote-Allowed  
idx: 2, tdl:1 name:Group-Membership-Domain-Users  
idx: 3, tdl:2 name:Low  
idx: 4, tdl:1 name:Malicious-File-Detected  
idx: 5, tdl:2 name:Remote  
idx: 6, tdl:1 name:all_REGISTERed_clients 
```

# ZTNA scalability support for concurrent endpoints

ZTNA scalability supports up to 50 thousand concurrent endpoints. Communication between FortiOS and FortiClient EMS has efficient queries that request incremental updates. Retrieved device information can be 

written to the FortiClient NAC daemon cache. 

FortiOS can receive tag information from the EMS common tags API. This feature requires FortiClient EMS 7.0.3 or later. 

The APIs api/v1/report/fct/uid_tags and api/v1/report/fct/tags replace the API api/v1/report/fct/host_tags. 

# To use the common tags API capability:

1. Enable the common tags API when connecting the EMS: 

```txt
config endpoint-control fctems  
edit 1  
set status enable  
set name "local.ems"  
set server "10.6.30.213"  
set capabilities fabric-auth silent-approval websocket websocket-malware push-ca-certs  
common-tags-api  
next  
end 
```

2. The FortiGate uses the new APIs to obtain device information from the EMS: 

```ini
[ec_ems_context_submit_work:414] Call submitted successfully. obj-id: 11, desc: REST API to get updates of tag endpoints., entry: api/v1/report/fct-tags.   
[ec_ems_context_submit_work:414] Call submitted successfully. obj-id: 12, desc: REST API to get updates of tags associated with FCT UID., entry: api/v1/report/fct/uid-tags.   
[ec_ezworker_process:334] Processing call for obj-id: 11, entry: "api/v1/report/fct-tags" [dynamic_addr_taclt:215] called (EMS SN N/A). [dynamic_addr_taclt:215] called (EMS SN N/A).   
[ec_ezworker_process:441] Call completed successfully. obj-id: 11, desc: "REST API to get updates of tag endpoints.", entry: "api/v1/report/fct-tags".   
[ec_ezworker_process:334] Processing call for obj-id: 12, entry: "api/v1/report/fct/uid-tags" [ec_recordSynctags_infostore:1419] Received 1 tags for 3D86DF70B85E16CBAD67908A897B4494 with sn FCTEM8888888888 [ec_recordSynctags_infostore:1419] Received 1 tags for DA12930442F13F84D2441F03FCB6A10E with sn FCTEM888888888 [ec_recordSynctags_infostore:1419] Received 1 tags for 25C59C275F257F4C5FBC7F6F5F56788E with sn FCTEM888888888 [ec_ezworker_process:441] Call completed successfully. obj-id: 12, desc: "REST API to get updates of tags associated with FCT UID.", entry: "api/v1/report/fct/uid-tags".   
[ec_ems_context_submit_work:414] Call submitted successfully. obj-id: 7, desc: REST API to get updates about system info., entry: api/v1/report/fct/sysinfo.   
[ec_ems_context_submit_work:414] Call submitted successfully. obj-id: 11, desc: REST API to get updates of tag endpoints., entry: api/v1/report/fct-tags.   
[ec_ezworker_process:334] Processing call for obj-id: 11, entry: "api/v1/report/fct-tags" 
```

```txt
[ec Ez worker process:441] Call completed successfully. obj-id: 11, desc: "REST API to get updates of tag endpoints.", entry: "api/v1/report/fct-tags". (......) 
```

3. Confirm that the device information from the EMS is written to the FortiClient NAC daemon cache: 

```txt
# diagnose endpoint ec-shm list
...
Avatar source: OS
Phone number:
Number of Routes: (1)
Gateway Route #0:
- IP:10.1.91.6, MAC: 4f:8d:c2:73:dd:fe, Indirect: no
- Interface:port2, VFID:1, SN: FG5H1E5999999999
online records: 37174; offline records: 0; quarantined records: 0; out-of-sync records: 0 
```

4. Use the tags that are pulled from the EMS in a firewall address: 

```txt
config firewalladdress edit"FCTEMS88888888888_ZT_AD_MGMT" set type dynamic set sub-type ems-tag set obj-tag"ZT_AD_MGMT" set tag-type "zero_trust" next   
end 
```

5. Check the tags' resolved IP and MAC addresses: 

```txt
# diagnose firewall1 fqdn getinfo-ip FCTEMS8888888888_ZT_AD_MGMT  
getinfo FCTEMS8888888888_ZT_AD_MGMT id:114 generation:106 count:187 data_len:6160 flag 0 
```

```txt
# diagnose firewall1 fqdn getinfo-mac MAC_FCTEMS8888888888_ZT_AD_MGMT  
getinfo MAC_FCTEMS8888888888_ZT_AD_MGMT id:163 generation:105 count:371 data_len:2226 flag 0 
```

```txt
diagnose firewalldynamice address FCTEMS8888888888_ZT_AD_MGMT CMDB name: FCTEMS8888888888_ZT_AD_MGMT TAGname:ZT_AD_MGMT FCTEMS8888888888_ZT_AD_MGMT:ID(114) ADDR(10.1.10.4) (.....) ADDR(10.1.99.195) Total IP dynamic range blocks: 190.   
Total IP dynamic addresses: 281. 
```

```python
# diagnose firewall dynamic address MAC_FCTEMS8888888888_ZT_AD_MGMT
CMDB name: MAC_FCTEMS8888888888_ZT_AD_MGMT
TAG name: ZT_AD_MGMT
MAC_FCTEMS8888888888_ZT_AD_MGMT: ID(163)
    MAC(52:f1:9d:06:1c:db)
    MAC(4b:77:2b:db:82:15) 
```

```txt
MAC(df:6e:9e:d9:04:1e) Total MAC dynamic addresses: 393. 
```

# SSL certificate based authentication

A client certificate is obtained when an endpoint registers to EMS. FortiClient automatically submits a CSR request and the FortiClient EMS signs and returns the client certificate. This certificate is stored in the operating system's certificate store for subsequent connections. The endpoint information is synchronized between the FortiGate and FortiClient EMS. When an endpoint disconnects or is unregistered from EMS, its certificate is removed from the certificate store and revoked on EMS. The endpoint obtains a certificate again when it reconnects to EMS. 

By default, client certificate authentication is enabled on the access proxy, so when the HTTPS request is received the FortiGate's WAD process challenges the client to identify itself with its certificate. The FortiGate makes a decision based on the following possibilities: 

1. If the client responds with the correct certificate that the client UID and certificate SN can be extracted from: 

l If the client UID and certificate SN match the record on the FortiGate, the client is allowed to continue with the ZTNA proxy rule processing. 

l If the client UID and certificate SN do not match the record on the FortiGate, the client is blocked from further ZTNA proxy rule processing. 

2. If the client cancels and responds with an empty client certificate: 

l If empty-cert-action is set to accept, the client is allowed to continue with ZTNA proxy rule processing. 

l If empty-cert-action is set to block, the client is blocked from further ZTNA proxy rule processing. 

# To configure the client certificate actions:

```txt
config firewallvip
edit <name>
    set client-cert {enable | disable}
    set empty-cert-action {accept | block | accept-unmanageable}
next
end 
```

# To override these settings on a virtual host:

```txt
config firewallaccess-proy-virtual-hostedit<host>set empty-cert-action{accept|block|accept-unmanageable}set client-cert{enable|disable}nextend 
```

# Example

In this example, a client connects to qa.fortinet.com and is prompted for a client certificate. 

l client-cert is set to enable, and empty-cert-action is set to block. 

l The ZTNA server is configured, and a ZTNA policy is set to allow this client. 

l The domain resolves to the FortiGate access proxy VIP. 

# Scenario 1:

When prompted for the client certificate, the client clicks OK and provides a valid certificate that is verified by the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1602be97986f29e1fbd1c2dfe4157921119d07d6673cb44ded2d2e793faf123d.jpg)


# Result:

The client passes SSL certificate authentication and is allowed to access the website. 

# Scenario 2:

When prompted for the client certificate, the client clicks Cancel, resulting in an empty certificate response to the access proxy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/b9430dc6b23e391112ee08b9588f2382cc2cbd4b681b25dc562d2927cc354c99.jpg)


# Result:

Because the certificate response is empty and empty-cert-action is set to block, the WAD daemon blocks the connection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1c66f089587b5867968bae156203c758fd47a5407b5513d6a2b957493cdbe74f.jpg)


Currently, the Microsoft Edge, Google Chrome, and Safari browsers are supported by ZTNA. 

# Full versus simple ZTNA policies

There are two ways to configure ZTNA rules in the GUI by using a full or simple ZTNA policy. 

# Full ZTNA policy

In a full ZTNA policy, the CLI configuration remains the same as previous versions. Administrators can configure ZTNA policies from the Policy & Objects $>$ Proxy Policy page, and by setting the Type to ZTNA. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/cccf0ce303db3a1e85c667820dd2d3ddc65928b8ec2a7696f23dcc86b8fe06c4.jpg)


# Simple ZTNA policy

In a simple ZTNA policy, a regular firewall policy is used for policy management. When creating a new firewall policy, administrators can configure a ZTNA policy by setting the Type to ZTNA. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9c408470954c98e41d44cc73ac7c07759b5d966c159aaecf6af7a247671e961c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/ed1d9750787b2f7f5505f75850bf23e0c8774959f3a96b1a9298ccfa6475fd61.jpg)


A simple ZTNA policy cannot control access based on the destination interface or the real server’s destination address. See the Examples on page 1532 section for detailed configurations. 

# Authentication for ZTNA policies

Authentication remains largely the same between both ZTNA policy configuration modes. You can specify user groups under Source to define the groups in which the access control applies to. However, the underlying authentication schemes and rules must still be in place to direct the traffic to the ZTNA application gateway. 

# Authentication for regular firewall policies

Authentication for regular firewall policies is traditionally handled by authd, which does not require an authentication scheme and rules to be configured in order to function. This enhancement allows authentication for regular firewall policies to be handled by WAD so that the authentication scheme and rules are used to determine the type of authentication and the traffic that requires authentication. This option is disabled by default, but can be enabled as follows: 

```txt
config firewall auth-portal
set proxy-auth {enable | disable}
end 
```

# Redirecting a simple ZTNA policy to a full ZTNA policy

An option is added so that after matching a simple ZTNA policy, the traffic can be redirected for a full ZTNA policy match. This setting can only be configured from the CLI, and it is disabled by default. 

```txt
config firewall policy edit <id> set ztna-policy-redirect{enable|disable} next end 
```

For example, a client has both tag A and tag B. In the simple ZTNA policy, the client matches a policy that requires tag A for a posture check. If they are using the ztna-policy-redirect option, then it will also require a full ZTNA policy match. 

If a full ZTNA policy allows either tag A or tag B or all traffic in general, then the traffic is allowed. Otherwise, if a full ZTNA policy explicitly denies one of the tags, the traffic will be denied. 

If no full ZTNA policy is matched, then the traffic is implicitly denied. 

# Examples

The following examples demonstrate how to configure a ZTNA policy using the full and simple ZTNA policy modes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/30079cdc467e26e1fc1c3bbd1badf3e59081a798fd6a78bc8dfcd0315f71305c.jpg)


It is assumed that the following settings are already configured: 

l EMS connection and EMS tags (Malicious-File-Detected and FortiAD.Info) 

l ZTNA server configuration (ZTNA-webserver) 

l Authentication scheme and rule 

# Configuring a full ZTNA policy

# To configure a full ZTNA policy in the GUI:

1. Go to Policy & Objects $>$ Proxy Policy and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>ZTNA-webserver</td></tr><tr><td>Type</td><td>ZTNA</td></tr><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Destination</td><td>Webserver1 (10.88.0.3/32)</td></tr><tr><td>ZTNA Server</td><td>ZTNA-webserver</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

3. Click OK. 

# To configure a full ZTNA policy in the CLI:

```txt
config firewall proxy-policy edit 1 set name"ZTNA-webserver" set proxy access-proxy set access-proxy"ZTNA-webserver" set srcintf "port3" set srcaddr "all" set dstaddr "Webserver1" set action accept set schedule "always" next end 
```

When traffic is allowed, the ZTNA logs show traffic passing through policy 1 on a policy called ZTNAwebserver, which is a proxy policy. 

# To verify the traffic logs:

```txt
# execute log filter category traffic
# execute log filter field subtype ztna
# execute log display
9 logs found.
9 logs returned.
1: date=2023-03-06 time=20:16:11 eventtime=1678162572109525759 tz=-0800" logid="0005000024" 
```

```txt
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=28597  
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3  
dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=20140 srcuuid="b458a65a-f759-51ea-d7dfef2e750026d1" service="tcp/9443" proxyapptype="http" proto=6 action="accept" policyid=1  
policyptype="proxy-policy" poluuid="1c0a04b8-bc85-51ed-48ba-7d43279fb899" policymname="ZTNA-webserver" duration=3604 gatewayid=1 vip="ZTNA-webserver" accessproxy="ZTNA-webserver"  
clientdevicemanageable="manageable" wanin=303150 rcvbyte=303150 wanout=3755 lanin=2813  
sentbyte=2813 lanout=304697 appcat="unscanned" 
```

# Configuring a simple ZTNA policy

# To configure a simple ZTNA policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>ZTNA-webserver-fp</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr><tr><td>Type</td><td>ZTNA</td></tr><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>ZTNA server</td><td>ZTNA-webserver</td></tr></table>

3. Click OK. 

# To configure a simple ZTNA policy in the CLI:

```txt
config firewall policy edit9 set name"ZTNA-webserver-fp" set srcintf"port3" set dstintf"any" set action accept set srcaddr "all" set dstaddr"ZTNA-webserver" set schedule"always" set service"ALL" next end 
```

When traffic is allowed, the ZTNA logs show traffic passing through policy 9 on a policy called ZTNAwebserver-fp, which is a firewall policy. 

# To verify the traffic logs:

```txt
execute log filter category traffic # execute log filter field subtype ztna # execute log display 14 logs found. 10 logs returned. 1: date=2023-03-06 time=23:01:55 eventtime=1678172515724776640 tz=-0800" logid="0005000024" type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=31687 srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3 dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=28076 srcuuid="b458a65a-f759-51ea-d7dfef2e750026d1" service="tcp/9443" proxyapertype="http" proto=6 action="accept" policyid=9 policytype="proxy-policy" poluuid="1f1d5036-bcaa-51ed-1d28-687edafe9439" policymname="ZTNA-webserver-fp" duration=75 gatewayid=1 vip="ZTNA-webserver" accessproxy="ZTNA-webserver" clientdevicemanageable="manageable" wanin=3445 rcvbyte=3445 wanout=1189 lanin=2358 sentbyte=2358 lanout=4759 appcat="unscanned" 
```

# Configuring a ZTNA simple policy with security posture tags and authentication

In this example, a simple ZTNA policy uses the FortiAD.Info tag for a posture check and authentication against a pre-configured Active Directory server where the user tsmith resides. The authentication scheme and rule have already been configured as follows: 

```shell
config authentication scheme edit"ZTNA-Auth-scheme" set method basic set user-database "LDAP-fortiad" next end 
```

```txt
config authentication rule edit "ZTNA-Auth-rule" set srcintf "port3" set srcaddr "all" set active-auth-method "ZTNA-Auth-scheme" next end 
```

# To append security posture tag and authentication settings to the simple ZTNA policy:

1. Go to Policy & Objects $>$ Firewall Policy and edit the ZTNA-webserver-fp policy. 

2. For the Source field, click the $^ +$ and add the user group named LDAP-Remote-Allowed-Group. 

3. For the Security Posture Tag field, click the $^ +$ and add the FortiAD.Info tag. 

4. Click OK. 

# To verify the configuration:

1. Connect to the web server from a client. 

2. After selecting the client certificate, the browser will prompt for a username and password. Enter the username (tsmith) and their password. 

Upon a successful authentication, the user can access the web server. 

3. On the FortiGate, verify that the logs for the allowed traffic show the user tsmith and the tag EMS1_ ZTNA_FortiAD.Info: 

```txt
execute log filter field subtype ztna # execute log display 18 logs found. 10 logs returned. 1: date=2023-03-06 time=23:25:23 eventtime=1678173923745891128 tz=-0800" logid="0005000024" type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=32017 srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3 dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=29615 srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" service="tcp/9443" proxyapptype="http" proto=6 action="accept" policyid=9 policytype="proxy-policy" poluuid="1f1d5036-bcaa-51ed-1d28-687edafe9439" policymname="ZTNA-webserver-fp" duration=106 user="tsmith" group="LDAP-Remote-Allowed-Group" authserver="LDAP-fortiad" gatewayid=1 vip="ZTNA-webserver" accessproxy="ZTNA-webserver" clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable" clientdevicetags="MAC EMS1_ZTNA_all_REGISTERed_clients/EMS1_ZTNA_all_REGISTERed_clients/MAC EMS1_ZTNA_FortiAD.Info/EMS1_ZTNA_FortiAD.Info" emsconnection="online" wanin=301793 rcvbyte=301793 wanout=3331 lanin=2877 sentbyte=2877 lanout=333000 fctuid="9A016B5A6E914B42AD4168C066EB04CA" appcat="unscanned" 
```

# Types of security posture tags

Security posture tags are tags retrieved from FortiClient EMS once a FortiGate is connected to an EMS through the security fabric connector. FortiGate can retrieve different categories of tags from EMS: 

<table><tr><td>Category</td><td>Description</td></tr><tr><td>Security posture tags (Zero trust tags in earlier EMS versions)</td><td>Generated from tagging rules configured on FortiClient EMS. Tags are based on various posture checks that can be applied to the endpoints. Tags are synchronized from EMS to FortiGate by default.</td></tr><tr><td>Classification tags</td><td>Custom tags manually assigned by the EMS administrator to endpoints.</td></tr><tr><td>FortiGuard outbreak alert tags</td><td>Outbreak alerts inform EMS about vulnerabilities on an application or endpoint that is part of a recent outbreak. See FortiGuard Outbreak Alerts.</td></tr><tr><td>Fabric tags</td><td>Fabric tags are retrieved from FortiAnalyzer to EMS when endpoint logs trigger indicators of compromise (IOC) on a specific endpoint.</td></tr></table>

For more information about each type of tag on FortiClient EMS, see Fabric Devices. 

By default, only security posture tags/zero trust tags are synchronized from EMS to FortiGate. On EMS, you can enable other tags to be synchronized. 

# To synchronize classification tags from EMS:

1. From FortiClient EMS, go to Endpoints $>$ All Endpoints. 

2. Select an endpoint to view its summary. 

3. Under Classification Tags, click Add to add a new custom tag. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/12ee399241cd510dd2f316f07c2ec6dd7569f7098a3b5df13f0a593c8cc0f887.jpg)


4. From Fabric & Connectors $>$ Fabric Devices, find the FortiGate that requires the use of these tags. 

5. Click Edit to update its synchronization settings. 

6. Under Tag Types Being Shared, select all types that apply. In this example, Classification Tags is selected in addition to the default Zero Trust Tags. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/0c02e1d90da7892c3cd09304acfcdbbd1e491bad393bcca7b75a1227a6e69c1c.jpg)


# Alias

# Tag Types Being Shared

<table><tr><td>Zero Trust Tags</td><td>Classification Tags</td></tr><tr><td>Outbreak Tags</td><td>Fabric Tags</td></tr></table>

# FortiClient Endpoint Sharing (for IP/Mac NAC use only)

Update 

Cancel 

# 7. Click Update to save.

8. On the FortiGate, go to Policy & Objects $>$ ZTNA. Switch to the Security Posture Tags tab. 

Aside from the Security Posture type tags generated from tagging rules, Classification type tags are also retrieved. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/56c04689267491fe12e8bd951d33e5a856a45d7eca66da142dbe49d0484e5321.jpg)


# IP versus MAC security posture tags

FortiOS utilizes security posture tags in ZTNA policies and standard firewall policies, however each policy type uses different information from within the tag. 

# ZTNA policy

ZTNA policies allow users to securely access resources through an encrypted access proxy. This simplifies remote access by reducing the need for remote access VPN and allowing only specific application access. ZTNA policies do not rely on the IP address or MAC address of the connecting clients. Instead, the aim of ZTNA is to provide device identification, user authentication, and role-based application access. This means that using an IP or MAC security posture tag will yield the same result. 

# Firewall policy

Firewall policies use ZTNA security posture tags in the source and destination fields to provide an additional factor for identification when implementing role-based zero trust access. This means that the tag address type (IP or MAC) is considered by the FortiGate and must be selected appropriately. These policies typically apply to local on-net users, and may also be used for remote users when paired with VPNs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/a2cea80b7e9eb09e42bf5096c01b57ba5ddbaffc693cd9c8c1cd4ae607cc7fac.jpg)


FortiGate will only learn the IP/MAC address information of directly connected FortiClient endpoints (for example, the gateway of the FortiClient). FortiGates may also learn the IP and MAC address for FortiClient endpoints that are directly connected to another FortiGate when EMS has been configured to share this tagging information with other FortiGates in a Security Fabric. See Configuring EMS to share tagging information with multiple FortiGates for more details. 

# Using any versus all tags inside a ZTNA policy

When configuring the ZTNA policy to control access, the Security posture tags option can be set to Any or All: 

l When set to Any, an endpoint must satisfy only one of the defined security posture tags to pass this check. 

l When set to All, an endpoint must satisfy all of the defined security posture tags to pass this check. 

# Example 1: Using the Any of tag

1. A simple ZTNA policy is configured where the Security posture tag is set to Any of, with the tags FortiAD and Low-Risk. 

Security posture tag 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/f3e6dc89038b0350a60b05afec330f714a2ee2a3f088a28f71b98224ef255508.jpg)


Allof 

IPTAG 

FortiAD 

Low-Risk 

2. An endpoint with only the FortiAD tag connects. 

3. The endpoint can connect to the server. 

4. From the CLI, ZTNA logs indicate that the traffic was allowed. 

# execute log filter field subtype ztna 

# execute log display 

… 

2: date=2025-01-07 time=10:57:00 eventtime=1736276220378088305 tz="-0800" logid="0005000024" 

```txt
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=17322  
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10  
dstport=9043 dstintf="root" dstintfrole="undefined" sessionid=8876 srcuuid="b458a65a-f759-51ea-d7df-ref2e750026d1" service="tcp/9043" proxyapertype="http" proto=6 action="accept"  
policyid=17 policytype="policy" poluuid="8065fc36-cd28-51ef-cd5a-84f5ae253c13"  
policyname="ZTNA-webserver-allow" appcat="unscanned" duration=0 vip="ZTNA-webserver"  
accessproxy="ZTNA-webserver" clientdevicemanageable="unknown" clientcert="no" wanin=0  
rcvbyte=0 wanout=0 lanin=1764 sentbyte=1764 lanout=3049 
```

# Example 2: Using the All of tag

1. A simple ZTNA policy is configured where the Security posture tag is set to All of, with the tags FortiAD and Low-Risk. 

Security posture tag 

Any of 

All of 

IPTAG 

FortiAD 

Low-Risk 

2. An endpoint with the following tags connects: 

l Low (this is a different tag than Low-Risk, the tag configured in the policy) 

l Windows-Endpoint 

l FortiAD 

l Windows10 

l all_registered_clients 

3. It is unable to connect to the server, and a denied message appears. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/25ef57d0fe2a6a964b26851029b00f25dc2bbc0e845b2d6b5ce6324e2d61dc4a.jpg)


# ZTNA Policy Denied

```txt
Error Code: 065  
Error Message: The page you requested has been blocked because the tags didn't match any policy.  
Certificate Information: Serial number: E86DF  
Device Information: Endpoint device ID: 4  
Device Tags: All tags attached to the endpoint: [0]CLASS Windows-Endpoint_FCTEMSi; [1]Belongs to FortiAD domain; [2]Running Win10; [3]ZTNA_all REGISTERed_clients_FCTEMS[4]CLASS_Low_FCTEMS882409363800 
```

4. From the CLI, ZTNA logs indicate that the implicit policy denied traffic. Tags are logged under clientdevicetags, and it indicates the tags registered to the endpoint. Low-Risk is not associated with this endpoint. 

```txt
execute log filter field subtype ztna  
# execute log display  
5 logs found.  
5 logs returned. 
```

```txt
7: date=2025-03-25 time=14:17:42 eventtime=1742937461544682088 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=192.168.34.43 srcport=56662
srcintf="port1" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=192.168.34.181 dstport=443 dstintf="root" dstintfrole="undefined" sessionid=2811
service="HTTPS" proxyapertype="http" proto=6 action="deny" policyid=0 policytype="policy"
trandisp="dnat" tranip=192.168.34.181 tranport=443 appcat="unscanned" duration=0 vip="ZTNA-server" accessproxy="ZTNA-server" clientdeviceid="4197282468E54B0080CA170C8536A596"
clientdevicemanageable="manageable" clientdeviceems="FCTEMS8824093638"
clientdevicetags="CLASS_Windows-Endpoint/FortiAD/Windows10/all_REGISTERed_clients/CLASS_Low"
clientcert="yes" emsconnection="online" msg="Traffic denied because failed to match a policy or proxy-policy" wanin=0 rcvdbyte=0 wanout=0 lanin=3710 sentbyte=3710 lanout=7061
fctuid="4197282468E54B0080CA170C8536A596" crscore=30 craction=13107 crlevel="high" 
```

# ZTNA advanced configurations

This section includes the following ZTNA advanced configurations: 

l Access control of unmanageable and unknown devices on page 1542 

l HTTP2 connection coalescing and concurrent multiplexing for ZTNA on page 1548 

l Fabric integration with FortiGSLB on page 1551 

l ZTNA agentless web-based application access on page 1555 

# Access control of unmanageable and unknown devices

The ZTNA application gateway can determine whether a client device that does not have FortiClient installed is a mobile device that is considered unmanageable, or is not a mobile device that is considered unknown. The ZTNA application gateway tags the device as either EMS_ALL_UNMANAGEABLE_CLIENTS or EMS_ ALL_UNKNOWN_CLIENTS respectively. The FortiGate WAD process achieves this by either matching device TLS fingerprints against a library or learning information from the HTTP User-Agent header if the set useragent-detect setting is enabled. 

# Configuring the ZTNA access proxy and proxy policy

The EMS_ALL_UNMANAGEABLE_CLIENTS and EMS_ALL_UNKNOWN_CLIENTS tags allow for ZTNA access control of unmanageable and unknown devices using a proxy policy. The accept-unmanageable option for the emptycert-action setting allows unmanageable clients to continue ZTNA proxy rule processing. 

```txt
config firewallvip edit<name> set type access-proxy set client-cert enable set user-agent-detect{enable| disable} set empty-cert-action{accept|block|accept-unmanageable} next   
end 
```

type access-proxy 

Configure an access proxy. 

client-cert enable 

Enable requesting client certificate. 

user-agent-detect {enable | disable} 

Enable/disable detecting the device type by HTTP User-Agent if no client certificate is provided (default $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ enable). 

empty-cert-action {accept | block | acceptunmanageable} 

Set the action for an empty client certificate: 

l accept: accept the SSL handshake if the client certificate is empty. 

l block: block the SSL handshake if the client certificate is empty. 

l accept-unmanageable: accept the SSL handshake only if the end point is unmanageable. 

The user-agent-detect and empty-cert-action settings can only be configured in the CLI. 

```txt
config firewall proxy-policy
edit <id>
    set ztna-ems-tag {EMS_ALL_UNMANAGEABLECLIENTS | EMS_ALL UNKNOWNCLIENTS}
    next
end 
```

```txt
ztna-ems-tag {EMS_ALL_ UNMANAGEABLECLIENTS | Set the EMS tag names: EMS_ALL_UNMANAGEABLECLIENTS: match any device that is unmanageable. EMS_ALL_UNKNOWNCLIENTS: match any device that is not recognized. 
```

Consider the following use cases. 

l Case 1: if a client device sends a TLS client hello in a mobile pattern, then WAD will try to match its TLS fingerprint with a WAD original library and mark it with an EMS_ALL_UNMANAGEABLE_CLIENTS tag. 

l Case 2: if WAD cannot match the TLS fingerprint with an original library but user-agent-detect is enabled (under config firewall access-proxy), WAD will try to learn the device type from client request's User-Agent header. If it matches a mobile device, then it is still marked with an EMS_ALL_ UNMANAGEABLE_CLIENTS tag. 

l Case 3: if WAD cannot match the TLS fingerprint with an existing original or temporary library, or cannot learn it from User-Agent header, or user-agent-detect is disabled, then it will mark the device as EMS_ALL_UNKNOWN_CLIENTS. 

In the access proxy settings, if empty-cert-action is set to accept-unmanageable, then only case 1 and 2 would go through the proxy policy. Case 3 would be denied, and a replacement message page would appear. 

# To configure ZTNA policy access control of unmanageable devices:

1. Configure the client certificate actions: 

```txt
config firewallvip edit“ztna_server” set client-cert enable set user-agent-detect enable set empty-cert-action accept next end 
```

2. Configure the proxy policy with the ZTNA EMS tag to control device access: 

```txt
config firewall proxy-policy edit 1 set proxy access-proxy set access-proxy"ztna_server" set srcintf"port2" set srcaddr "all" set dstaddr "all" set ztna-ems-tag"EMS_ALL_UNMANAGEABLECLIENTS" next end 
```

# Configuring dynamic address local tags

Like other security posture tags,EMS_ALL_UNMANAGEABLE_CLIENTS and EMS_ALL_UNKNOWN_CLIENTS are dynamic addresses on the FortiGate. The following diagnostic commands can be used to view local tag information: 

l diagnose firewall dynamic address: a list of unmanageable and unknown clients’ IP addresses associated with the EMS_ALL_MANAGEABLE_CLIENTS and EMS_ALL_UNKNOWN_CLIENTS dynamic addresses, respectively, is displayed. 

l diagnose user-device-store device memory list: when device detection is enabled on a FortiGate interface that has a layer 2 connection to unmanageable and unknown device clients, then a client’s device information is displayed. 

# To verify the list of dynamic firewall addresses in the CLI:

```txt
(vdom1) # diagnose firewall dynamic address  
List all dynamic addresses:  
IP dynamic addresses in VDOM vdom1(vfid: 1):  
...  
CMDB name: EMS_ALL_UNMANAGEABLECLIENTS  
EMS_ALL_UNMANAGEABLECLIENTS: ID(101)  
ADDR(10.1.100.22)  
Total IP dynamic range blocks: 1.  
Total IP dynamic addresses: 1.  
CMDB name: EMS_ALL_UNKNOWNCLIENTS  
EMS_ALL_UNKNOWNCLIENTS: ID(154)  
Total IP dynamic range blocks: 0.  
Total IP dynamic addresses: 0.  
... 
```

# To verify the client device information in the CLI:

```python
(vdom1) # diagnose user-device-store device memory list  
Record #1:  
    ...  
    device_info  
    ...  
    'is_online' = 'true'  
    'is_ems_REGISTERed' = 'false'  
    'active_start_time' = '1668811449'  
    'is_fortiguard_src' = 'false'  
    'tags' = 'EMS_ALL_UNMANAGEABLECLIENTS'  
    ...  
    interface_info 
```

# To view the local tag information in the GUI:

1. Go to Policy & Objects $>$ ZTNA and select the Security Posture Tag tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d5a1c1c240f64912425ead483ecb7f74bc0273dab99820a7e51d08694160c04c.jpg)


2. Hover over a tag to view the tooltip, which displays matched endpoints and resolved addresses. 

# To apply a local tag in a full ZTNA policy:

1. Go to Policy & Objects $>$ Proxy Policy. 

2. Click Create New, or select and edit an existing entry. 

3. In the Security Posture Tag field, click the $^ +$ to add tags. The local tags appear in the IP section. 

4. Configure the other settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/eb45ad1b20ee7edf1e94decb277d7a6d1b6ccd7a7f0abba373b6ce98faaface9.jpg)


5. Click OK. 

Local tag information is also available in the following GUI widgets and pages: 

l Dashboard $>$ FortiClient widget 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/f7c601b682f3d25dee9d3065bdc4a858aef013e4355c38d720ccb1aa6b2d8d62.jpg)


l Security Fabric $>$ Asset Identity Center page 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/32241130cba2f16c8a982698d3c1009cec5c65254f598b7e954bc48842db33a0.jpg)


# Viewing ZTNA traffic logs

ZTNA traffic logs include the following fields related to unmanageable and unknown devices. 

l Client connection status with EMS server with possible values of unknown, offline, or online: 

l CLI $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ emsconnection 

l GUI = EMS Connection 

l Device manageability status with possible values of unknown, manageable, or unmanageable: 

l CLI = clientdevicemanageable 

l GUI $\underline { { \underline { { \mathbf { \delta \pi } } } } }$ Client Device Manageable 

The device manageability status can have one of the following values: 

l Unknown: traffic from a client with an unknown TLS fingerprint and where the user agent information is not available for learning. 

l Manageable: traffic from a non-mobile device (platform or operating system), with a known TLS fingerprint, or where the user agent information is available for learning. 

l Unmanageable: traffic from a mobile device with a known mobile TLS fingerprint or user agent information is available for learning. 

# To view the ZTNA traffic logs in the CLI:

```txt
(vdom1)# execute log filter category 0  
(vdom1)# execute log filter field subtype ztna  
(vdom1)# execute log display 
```

```txt
1: date=2022-11-18 time=14:23:57 eventtime=1668810238188622828 tz=-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=41400
srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.207 dstport=443 dstintf="port1" dstintfrole="undefined" sessionid=12147
service="HTTPS" proxyapertype="http" proto=6 action="accept" policyid=1 policytype="proxy-policy"
poluuid="03a79dd2-6775-51ed-19a0-444a0314f1a0" policymname="ztna_rulemobile" duration=0
gatewayid=1 vip="ztna_server" accessproxy="ztna_server" clientdeviceid="pf-mobile;os-unknown;app-
safari" clientdevicemanageable="unmanageable" clientdevicetags="EMS_ALL_UNMANAGEABLECLIENTS"
emssconnection="unknown" wanin=1884 rcvbyte=1884 wanout=833 lanin=960 sentbyte=960 lanout=3046
fctuid="pf-mobile;os-unknown;app-safari" appcat="unscanned" 
```

```txt
3: date=2022-11-18 time=14:23:52 eventtime=1668810232937847134 tz=-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=46392
srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.209 dstport=443 dstintf="port1" dstintfrole="undefined" sessionid=12144
service="HTTPS" proxyapertype="http" proto=6 action="accept" policyid=2 policytype="proxy-policy"
poluuid="141b7db8-6785-51ed-32a5-58d696e60e2d" duration=0 gatewayid=1 vip="ztna_server2"
accessproxy="ztna_server2" clientdeviceid="pf-pc;os-unknown;app-curl"
clientdevicemanageable="manageable" clientdevicetags="EMS_ALL_UNKNOWNCLIENTS"
emssconnection="unknown" wanin=1907 rcvbyte=1907 wanout=699 lanin=861 sentbyte=861 lanout=3089
fctuid="pf-pc;os-unknown;app-curl" appcat="unscanned" 
```

```txt
5: date=2022-11-18 time=14:23:42 eventtime=1668810222897968134 tz=-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=46390
srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.18.62.68 dstport=4443 dstintf="vdom1" dstintfrole="undefined" sessionid=12134
service="tcp/4443" proxyapertype="http" proto=6 action="deny" policyid=0 policytype="proxy-policy"
duration=0 vip="ztna_server2" accessproxy="ztna_server2" clientdevicemanageable="unknown"
msg="Denied: failed to match a proxy-policy" wanin=0 rcvbyte=0 wanout=0 lanin=806 sentbyte=806
lanout=2661 appcat="unscanned" crscore=30 caction=131072 crlevel="high" 
```

# To view the ZTNA traffic logs in the GUI:

1. Go to Log & Report $>$ ZTNA Traffic. 

2. Select an entry and click Details. 

3. Check the Client Device Manageable and EMS Connection fields. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9ce0f8f488d91530eb0bc3cc96885bf39e414938d508322676b12416bf5b964c.jpg)


# HTTP2 connection coalescing and concurrent multiplexing for ZTNA

HTTP2 connection coalescing and concurrent multiplexing allows multiple HTTP2 requests to share the same TLS connection when the destination IP is the same, and the host names are compatible in the certificate. In ZTNA scenarios, the FortiGate application gateway may accept multiple HTTP2 requests to the same ZTNA server destined to different virtual hosts on the same real server. These HTTP2 requests can share the same TLS connection between the FortiGate and the real server so that the handshake does not need to be performed multiple times for multiple connections. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1cb86a0397c0f86ec0882ee3e6c03d479059708f0504de201d390355a177a56d.jpg)


In order for the FortiGate to match the SNI (Server Name Indication), this SNI value must appear under the SAN extension on the server certificate. Configuring the SNI value under the CN alone will not work. 

# To configure the ZTNA access proxy:

```txt
config firewallaccess-proxy edit<name> setsvr-pool-multiplex{enable|disable} setsvr-pool-ttl<integer> setsvr-pool-server-max-request<integer> next   
end 
```

```txt
svr-pool-multiplex {enable | Enable/disable server pool multiplexing. When enabled, share the connected server in HTTP, HTTPS, and web portal API gateway. 
```

<table><tr><td>svr-pool-ttl &lt;integer&gt;</td><td>Set the time-to-live in the server pool for idle connections to servers (in seconds, 0 - 2147483647, default = 15).</td></tr><tr><td>svr-pool-server-max-request &lt;integer&gt;</td><td>Set the maximum number of requests that servers in server pool handle before disconnecting (0 - 2147483647, default = 0).</td></tr></table>

# Example

In this example, multiple clients submit requests in HTTP2. The requests hit the VIP address, and then FortiGate opens a session between itself (172.16.200.6) and the server (172.16.200.99). The coalescing occurs in this session as the multiple streams share the same TLS session to connect to the same destination server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/16e3f46c048423310891f8e10099e88b39e8f2821782f3bb5188c386e81006d7.jpg)


# To configure connection coalescing and concurrent multiplexing with ZTNA:

1. Configure the VIP: 

```txt
config firewallvip edit"vip-ztna" set type access-proxy setextip10.1.100.223 setextinf"port2" set server-type https set client-cert disable seth2-support enable setexport443 setssl-certificate "Fortinet_SSL" next end 
```

2. Configure the ZTNA server and path mapping: 

```txt
config firewallaccess-proxy edit"ztna" setvip"vip-ztna" set svr-pool-multiplex enable config api-gateway edit1 seturl-map "/a" setvirtual-host"a.ftnt.com" config realservers edit1 setip 172.16.200.99 next 
```

```txt
end   
next   
edit 2 seturl-map"/b" set virtual-host "b.ftnt.com" config realservers edit1 setip 172.16.200.99 next end   
next   
end   
next 
```

3. Configure the ZTNA policy: 

```txt
config firewall proxy-policy edit 3 set proxy access-proxy set access-proxy "ztna" set srcintf "port2" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set logtraffic all set utm-status enable set ssl-ssh-profile "deep-inspection-clone" set av-profile "av" next end 
```

4. Get the clients to access a.ftnt.com and b.ftnt.com. The clients share access with the same real server and certificate ( ${ \mathsf { C N } } = ^ { * }$ .ftnt.com). The FortiGate shares the first TLS connection with second TLS connection. 

5. Verify the sniffer packet capture on the FortiGate server side. There is one client hello. 

<table><tr><td>No.</td><td>^</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td><td>Info</td></tr><tr><td>1</td><td>0.000000</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="3">74 7688 → 443 [SYN] Seq=0 Win=65535 Len=0 MS=1460 SACK_PERM=1 TVal=806055 TSecR=0 WS=4096</td></tr><tr><td>2</td><td>0.000115</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TCP</td><td colspan="3">74 443 → 7688 [SYN, ACK] Seq=0 Ack=1 Win=65160 Len=0 MS=1460 SACK_PERM=1 TVal=834657448 TSecR=806055 WS=128</td></tr><tr><td>3</td><td>0.000127</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="3">66 7688 → 443 [ACK] Seq=1 Ack=1 Win=176128 Len=0 TVal=806055 TSecR=834657448</td></tr><tr><td>4</td><td>0.000162</td><td>172.16.200.6</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="3">344 [Client Hello]</td></tr><tr><td>5</td><td>0.000262</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TCP</td><td colspan="3">66 443 → 7688 [ACK] Seq=1 Ack=279 Win=64896 Len=0 TVal=834657448 TSecR=806055</td></tr><tr><td>6</td><td>0.006877</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="3">1514 Server Hello</td></tr><tr><td>7</td><td>0.006882</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="3">66 7688 → 443 [ACK] Seq=279 Ack=1449 Win=176128 Len=0 TVal=806055 TSecR=834657455</td></tr><tr><td>8</td><td>0.006883</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="3">825 Certificate, Server Key Exchange, Server Hello Done</td></tr><tr><td>9</td><td>0.006890</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="3">66 7688 → 443 [ACK] Seq=279 Ack=2288 Win=176128 Len=0 TVal=806055 TSecR=834657455</td></tr><tr><td>10</td><td>0.017158</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="3">215 Client Key Exchange, Change Cipher Spec</td></tr><tr><td>11</td><td>0.017171</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="3">111 Encrypted Handshake Message</td></tr><tr><td>12</td><td>0.017266</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TCP</td><td colspan="3">66 443 → 7688 [ACK] Seq=2288 Ack=473 Win=64768 Len=0 TVal=834657465 TSecR=806056</td></tr><tr><td>13</td><td>0.017686</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="3">117 Change Cipher Spec, Encrypted Handshake Message</td></tr><tr><td>14</td><td>0.017773</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="3">123 Application Data</td></tr><tr><td>15</td><td>0.022509</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="3">66 7688 → 443 [ACK] Seq=473 Ack=2316 Win=176128 Len=0 TVal=806057 TSecR=834657466</td></tr><tr><td>16</td><td>0.022582</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="3">177 Application Data</td></tr><tr><td>17</td><td>0.022590</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="3">145 Application Data</td></tr><tr><td>18</td><td>0.022686</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TCP</td><td colspan="3">66 443 → 7688 [ACK] Seq=2316 Ack=663 Win=64640 Len=0 TVal=834657471 TSecR=806057</td></tr><tr><td>19</td><td>0.022935</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="3">122 Application Data</td></tr><tr><td>20</td><td>0.022987</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td colspan="3">260 Application Data</td></tr><tr><td>21</td><td>0.022993</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TCP</td><td colspan="3">66 7688 → 443 [ACK] Seq=663 Ack=2566 Win=176128 Len=0 TVal=806057 TSecR=834657471</td></tr><tr><td>22</td><td>0.023285</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td colspan="3">108 Application Data</td></tr><tr><td>23</td><td>0.065172</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TCP</td><td colspan="3">66 443 → 7688 [ACK] Seq=2566 Ack=705 Win=64640 Len=0 TVal=834657513 TSecR=806057</td></tr></table>

6. Disable server pool multiplexing: 

```txt
config firewallaccess-proxyedit"ztna" 
```

```txt
setvip"vip-ztna" setsvr-pool-multiplex disable next end 
```

7. Verify the sniffer packet capture. This time, the FortiGate does not coalesce the TLS connection, so there are two client hellos. 

<table><tr><td>No.</td><td>Time</td><td>Source</td><td>Destination</td><td>Protocol</td><td>Length</td><td>Info</td></tr><tr><td>1</td><td>27 3.209425</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td>815 Certificate, Server Key Exchange, Server Hello Done</td><td></td></tr><tr><td>2</td><td>13 0.017192</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td>119 Change Cipher Spec, Encrypted Handshake Message</td><td></td></tr><tr><td>3</td><td>32 3.219623</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td>119 Change Cipher Spec, Encrypted Handshake Message</td><td></td></tr><tr><td>4</td><td>0.000160</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td>346 Client Hello</td><td></td></tr><tr><td>5</td><td>23 3.201384</td><td>172.16.200.6</td><td>172.16.200.99</td><td>[TLSv1.2]</td><td>346 Client Hello</td><td></td></tr><tr><td>6</td><td>10 0.016623</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td>217 Client Key Exchange, Change Cipher Spec</td><td></td></tr><tr><td>7</td><td>29 3.219146</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td>217 Client Key Exchange, Change Cipher Spec</td><td></td></tr><tr><td>8</td><td>11 0.016635</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td>113 Encrypted Handshake Message</td><td></td></tr><tr><td>9</td><td>30 3.219157</td><td>172.16.200.6</td><td>172.16.200.99</td><td>TLSv1.2</td><td>113 Encrypted Handshake Message</td><td></td></tr><tr><td>10</td><td>6 0.006115</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td>1516 Server Hello</td><td></td></tr><tr><td>11</td><td>25 3.209418</td><td>172.16.200.99</td><td>172.16.200.6</td><td>TLSv1.2</td><td>1516 Server Hello</td><td></td></tr></table>

# Fabric integration with FortiGSLB

Fabric integration between the FortiGate and FortiGSLB allows a FortiGate to publish custom host and domain names directly to FortiGSLB. This enables external IPs on VIPs used in ZTNA server objects to be published with the host and domain names directly to FortiGSLB, where its DNS service can provide nameserver lookups for the FQDNs. 

In a basic use case, the hostname, domain name, and external IP of a ZTNA server can be published, and any subsequent updates to the address are immediately pushed to FortiGSLB. 

1.Push ZTNA VIP, hostname, and domain name 

2.Query DNS 

3Receive IP 

4．Access ZTNA server 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/bbee2cafbbf7b1ee1acd74dfd579500813f4bc31cfffade3189bb96454481b86.jpg)


Protected servers 

& rescources 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/01ff33299a32ddf9af8c0df0d22d8c0455071221bf901edf5dea8705d363e92e.jpg)


In more advanced setup, an FQDN may map to different external IPs, which can be load balanced by FortiGSLB. 

1.Push ZTNA VIP, hostname, and domain name 

2.Query DNS 

3Receive IP 

4．Access ZTNA server 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/4de93417fdc3750b0388c56e5c5bd1c1a1dcc4def08a91f06968cbcf4de1ff24.jpg)


Protected servers 

& rescources 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/14ce30f7fd08edd40182ad6aa7b93d85c1194beadf4fab882a6de175e12765e1.jpg)



FortiGSLB


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/fc5a57dc1ecc8318e7fae2cdc9674f0b6b903cd9ff57601307d1d35cd92cc163.jpg)


In addition, FortiGSLB can perform health checks on the external IPs, and then return the link with the better metrics. See How to add FortiGate SD-WAN Inbound Load Balancing to FortiGSLB in the FortiGSLB Handbook for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/3e3c6d36fbda3955ad3980985925b140e3566084c12258c03b54aa9a6dcc6173.jpg)


This feature requires a valid FortiGSLB account contract (FGCS). If no valid FGCS contract is found, the CLI will return a warning message during configurations: 

No license detected for FortiGSLB. GSLB configuration and statistics will not be reported unless the account is licensed. 

# To enable VIP and ZTNA server integration with the FortiGSLB Cloud service:

```txt
config system global
    set fortigslb-integration {enable | disable}
end 
```

# To configure the FortiGSLB setting in the VIP:

```txt
config firewallvip edit <name> set one-click-gssl-server{enable|disable} set gssl-hostname <string> set gssl-domain-name <string> config gssl-public-ips edit <id> set ip <IP_address> next end next end 
```

```txt
one-click-gslb-server {enable | disable} Enable/disable integration with FortiGSLB.  
gssl-hostname <string> Enter the hostname portion of the FQDN that will be used within the configured FortiGSLB domain.  
gssl-domain-name <string> Enter the domain name of the FQDN that will be used within the configured FortiGSLB domain.  
ip <IP_address> Enter the custom publicly accessible IP address that overrides the external IP address (extip). This setting is optional. 
```

# Example

In this example, a FortiGate has three WAN interfaces, each configured with different VIPs that are used in ZTNA server objects that point to the same real server. These VIPs are configured with the same GSLB hostname and domain name. As a result, the hostname and domain name are mapped to three different 

addresses and sent to FortiGSLB. FortiGSLB’s default setting will perform load balancing and respond to DNS queries by returning the addresses in a round-robin fashion. 

# To configure FortiGSLB integration:

1. Enable integration with FortiGSLB in the global settings: 

```txt
config system global set fortigslb-integration enable end 
```

2. Enable integration with FortiGSLB on each firewall VIP: 

```txt
config firewallvip   
edit"ztna_vip1" set type access-proxy set server-type https set extip 172.18.62.66 setextinf "port2" set one-click-gssl-server enable set gssl-hostname "qa.test" set gssl-domain-name "wangd.com" setexport4443 set ssl-certificate "default.test.com"   
next   
edit"ztna_vip2" set type access-proxy set server-type https setextip 172.18.62.67 setextinf "port3" set one-click-gssl-server enable set gssl-hostname "qa.test" setgssl-domain-name"wangd.com" setexport4443 setssl-certificate "default.test.com"   
next   
edit"ztna_vip3" set type access-proxy set server-type https setextip 172.18.62.68 setextinf "port4" set one-click-gssl-server enable set gssl-hostname "qa.test" setgssl-domain-name"wangd.com" config gssl-public-ips edit1 set ip 172.18.62.69 next   
end   
setextport4443   
setssl-certificate"default.test.com" 
```

```txt
next end 
```


3. Enable debugs:


```txt
# diagnose debug application cloudapid -1
# diagnose debug enable 
```


A successful connection will produce output similar to the following:


```jsonl
<4234> 10 cloudapi CURL-debug()-19: Curl HEADER OUT: POST /api/v1.0/one-click-glb-fgt/modifyconfig HTTP/2  
Host: 1clickfgt.fortigslb-cloud.com  
Accept: application/json  
Content-Type: application/json  
Content-Length: 553  
<4234> 10 cloudapi CURL-debug()-19: Curl DATA OUT: {"members": ["vdom_name":"vdom1","name_key":"ztna_vip1","type":"ztna","ip_list": ["172.18.62.66"], "host":"qa.test","domain":"wangd.com"], {"vdom_name":"vdom1","name_key":"ztna_vip2","type":"ztna","ip_list": ["172.18.62.67"], "host":"qa.test","domain":"wangd.com}], {"vdom_name":"vdom1","name_key":"ztna_vip3","type":"ztna","ip_list": ["172.18.62.69"], "host":"qa.test","domain":"wangd.com"], "ha_cluster": ["sn":"FG181FTK22902632","host_name":"FGT1801F-ZTNA"], {"sn":"FG181FTK22902625","host_name":"FGT1801F-ZTNA}], "timestamp":"2023-11-23 00:28:43"} 
```

# Verification

Upon successfully passing the hostname, domain name, and IP address mappings to FortiGSLB, clients that are using FortiGSLB’s DNS for DNS resolution can now get responses to their queries. Results on consecutive queries return the IP addresses in a round-robin fashion. 


First query:


```html
fosqa@ztna-client4:~/ztnaPytest\$dig @15.197.150.26 qa.test.wangd.com;<>DiG 9.16.1-Ubuntu<> @15.197.150.26 qa.test.wangd.com; (1 server found)  
;;global options:+cmd  
;;Got answer:  
;;->>HEADER<-- opcode:QUERY, status:NOERROR,id:33860  
;;flags:qr aa rd;QUERY:1,ANSWER:1,AUTHORITY:1,ADDITIONAL:2  
;;WARNING:recursionrequestedbutnotavailable  
;;OPT PSEUDOSECTION:  
;;EDNS:version:0,flags::;udp:4096  
;;QUESTION SECTION:  
qa.test.wangd.com. IN A  
;;ANSWER SECTION:  
qa.test.wangd.com. 5 IN A 172.18.62.66  
;;AUTHORITY SECTION: 
```

```txt
wangd.com. 86400 IN NS defaultprimary.wangd.com.  
;; ADDITIONAL SECTION:  
defaultprimary.wangd.com. 86400 IN A 15.197.150.26  
;; Query time: 15 msec  
;; SERVER: 15.197.150.26#53(15.197.150.26)  
;; WHEN: Thu Nov 16 10:56:23 PST 2023  
;; MSG SIZE rcvd: 107 
```

# Second query:

```txt
fosqa@ztna-client4:~/ztnaPytest\$dig @15.197.150.26qa.test.wangd.com ;<>>>DiG 9.16.1-Ubuntu <>>>@15.197.150.26qa.test.wangd.com ... ;;QUESTION SECTION: ;qa.test.wangd.com. IN A ;; ANSWER SECTION: qa.test.wangd.com. 5 IN A 172.18.62.69 
```

# Third query:

```html
fosqa@ztna-client4:~/ztnaPytest\$dig @15.197.150.26 qa.test.wangd.com ;<>>>DiG 9.16.1-Ubuntu <>>> @15.197.150.26 qa.test.wangd.com ... ;;QUESTION SECTION: ;qa.test.wangd.com. IN A ;; ANSWER SECTION: qa.test.wangd.com. 5 IN A 172.18.62.67 
```

# ZTNA agentless web-based application access

A ZTNA web portal is available to provide end-user access to applications without FortiClient or client certificate checks. The ZTNA portal handles authentication and authorization of traffic destined for the protected resources. It is implemented entirely in WAD. 

When end-users connect to the ZTNA web portal, they are directed to a login page: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/527e4ad084cc043508a65c1cbd43d0b87ceb213d8d57dfd1d9b619f5a0502a0f.jpg)


Once logged in, end-users can access bookmarks defined by the administrator: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/298c54a52d2ce159a721b7f0c87abd2f641076aeb32355477d00476f4fba5e49.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/453636300d92e73f9f8f4303046499c6bdd1d04d0e24ca1b89f9e80cdd94dc94.jpg)


For web applications, the client must resolve the FQDN to the ZTNA portal VIP. In addition, when accessing the web application, end users are presented with the certificate configured on the ZTNA portal VIP instead of the certificate on the end web server. Hence, the certificate requires the correct Subject Alternate Name (s) to avoid browser certificate errors. 

# CLI syntax

Configure an access-proxy type of VIP. Disable client-cert so that it is not checked when an agentless client connects. 

```txt
config firewallvip edit<name> set type access-proxy set server-type https setextip <ipaddress> setextintf<interface> set client-cert disable setexportport setssl-certificate <certificate> next end 
```

Configure an access-proxy virtual host. End-users will connect to this destination to access the ZTNA web portal. Disable client-cert for this virtual host. 

config firewallaccess-proxy-virtual-hostedit"ztna-web-portal-fqdn"set host $<$ web portal host name or ip $>$ set client-cert disablenextend 

Configure an authentication scheme. Then configure an authentication rule with ztna-portal. 

config authentication rule edit <rule> set protocol ztna-portal set active-auth-method $<$ auth scheme $>$ next end 

Configure the ZTNA web portal: 

```txt
config ztna web-portal edit <name> set vip <vip name> set host <virtual host name> set auth-portal {enable | disable} set vip6 <virtual IPv6 name> set auth-rule <rule> next end 
```

# Command

# Description

vip <vip name> 

The access-proxy VIP associated with this portal. 

<table><tr><td>Command</td><td>Description</td></tr><tr><td>host &lt;virtual host name&gt;</td><td>The access-proxy virtual host object and FQDN defined for accessing this portal. This virtual host object should not conflict with other virtual host objects used in TCP forwarding and HTTP web services or with the SAML SP host.</td></tr><tr><td>auth-portal {enable | disable}</td><td>Enable/disable the authentication portal.</td></tr><tr><td>vip6 &lt;virtual IPv6 name&gt;</td><td>The access-proxy VIP6 associated with the ZTNA server and applications that this portal is allowing.</td></tr></table>


Create the web portal bookmarks:


```typescript
config ztna web-portal-bookmark edit <name> set users <users> set groups <groups> config bookmarks edit <name> set aptype {ftp | rdp | sftp | smb | ssh | telnet | vnc | web} set url <string> set host <name or IP> set description <description> set port <remote port> set sso {enable | disable} next end next end 
```

<table><tr><td>Command</td><td>Description</td></tr><tr><td>users &lt;users&gt;</td><td>The user(s) allowed to access the web-portal.</td></tr><tr><td>groups &lt;groups&gt;</td><td>The group(s) allowed to access the web-portal.</td></tr><tr><td>aplotype {ftp | rdp | sftp | smb | ssh | telnet | vnc | web}</td><td>Supported types of bookmarks: ftp, rdp, sftp, smb, ssh, telnet, vnc, web.</td></tr><tr><td>url &lt;url&gt;</td><td>For different types of applications, the URL used to define the destination.</td></tr><tr><td>host &lt;name or ip&gt;</td><td>For different types of applications, the host name or IP used to define the destination.</td></tr><tr><td>port &lt;remote port&gt;</td><td>Where applicable, define the port for the service.</td></tr><tr><td>sso {enable | disable}</td><td>Enable/disable the SSO user login and credentials to connect to the application, where applicable.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/ff7f7479f4af0472299f44ba87ead802c953a5eeb46409720985f88282328bb3.jpg)


Not all options are listed. Some options are available only for certain types of applications. 

Configure your proxy-policy to map to your web-portal. 

```txt
config firewall proxy-policy edit <id> set proxy ztna-proxy set active-auth-method <authentication rule> set ztna-proxy <web-portal> ... next end 
```

# Example

This example demonstrates connecting to a ZTNA web portal to gain access to protected resources. Authentication is performed with LDAP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/6acb69ada8ea39d58940b5257906acb0adee6c8d5655708d3a635fce7de193cd.jpg)


# Prerequisites:

l The Client can resolve: 

l The hostname web-portal.ztnademo.com to the VIP address 10.0.3.20 

l The server s1.ztnademo.com to the VIP address 10.0.3.20 

l The server s2.ztnademo.com to the VIP address 10.0.3.20 

l The FortiGate resolves: 

l s1.ztnademo.com to the real server IP of 10.88.0.7 

l s2.ztnademo.com to the real server IP of 10.88.0.3 

l The FortiGate has an LDAP connection and user group already created. 

# To configure from the CLI:

1. Configure a firewall VIP with external IP 10.0.3.20: 

```batch
config firewallvip edit"ZTNA-web-proxy" set type access-proxy set server-type https setextip10.0.3.20 setextinf "port3" 
```

```txt
set client-cert disable set export 443 set ssl-certificate "ztna-wildcard" next end 
```

2. Configure an access-proxy virtual host: 

The configuration here defines the virtual host used to access the ZTNA web portal, as well as the server certificate for the portal. It overrides the settings in the VIP. Ensure that client-cert is disabled. 

```javascript
config firewallaccess-proxy-virtual-hostedit"ztna-web-portal-fqdn"set host"web-portal.ztndemo.com"set client-cert disablenextend 
```

3. Configure the authentication scheme and rule: 

```shell
config authentication scheme
edit "ztna-web-portal-ldap"
set method basic
set user-database "LDAP-fortiad"
next
end
config authentication rule
edit "ztna-web-portal-rule"
set protocol ztna-portal
set ip-based disable
set active-auth-method "ztna-web-portal-ldap"
set web-auth-cookie enable
next
end 
```

4. Configure the ZTNA web-portal: 

Map the portal to the VIP, virtual host, and authentication rule that were previously created. 

```txt
config ztna web-portal edit "ztna-web-portal-ldap" setvip"ZTNA-web-proxy" set host"ztna-web-portal-fqdn" set auth-rule"ztna-web-portal-rule" next   
end 
```

5. Create web-portal bookmarks that will point to your internal resources: 

The groups setting defines the user group allowed access to the portal. 

```txt
config ztna web-portal-bookmark edit "bookmark" set groups "LDAP-Remote-Allowed-Group" config bookmarks 
```

```ruby
edit "Webserver" set url "https://s2.ztndemo.com:9043" next edit "Server-S1-Web" set sso enable set url "https://s1.ztndemo.com" next edit "Server-S1-SSh" set aptype ssh set sso enabled set host "10.88.0.7" set logon-user "admin" set logon-password <password> next edit "FortiGate-Internal-SSH" set aptype ssh set host "10.88.0.254" next edit "RDP" set aptype rdp set host "10.88.0.1" set port 3389 next end next end 
```

6. Create a full ZTNA policy (proxy-policy) to allow access to the new VIP: 

```html
config firewall proxy-policy edit0 set name"ZTNA-web-portal" set proxy ztna-proxy set ztna-proxy"ztna-web-portal-ldap" set srcintf"any" set srcaddr "all" set dstaddr "all" set action accept set schedule"always" set logtraffic all next end 
```

# Verification:

1. On the Client 10.0.3.2, access the portal on https://web-portal.ztnademo.com. 

2. When prompted, enter the LDAP user credentials. 

3. Once logged into the ZTNA Portal, choose the application bookmark to connect to. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/c252e5a232492c3922607c5ab112b77a04de16a2f1d8056fd7a63ca0c61407b2.jpg)


# ZTNA Portal

Powered by FiRTInET 

8m34s 

4.23MB√19.25kB个

D 

wnload FortiClient 

? 

tsmith - 

# Bookmarks

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9b5946c549cc7f5cf4c10021bd5d61f059f0f57b52f9c2491b0e04eec9be13d5.jpg)


Webserver 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7658ec7c23a8a089919f5d5199f46d4aaa74256624a2421e0cf989099ede65f1.jpg)


Server-S1-Web[ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/79fab23ca79eeaa775aa17fc579c8681208547bcd3b5c1469dc47f0f95c8abca.jpg)


Server-S1-SSh 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7a08f98ace9403db5dcdaddc014f39d5788f432e00c1e9f416277b64dce9ca4a.jpg)


FortiGate-Internal-SSH 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/19b541ac61df9099af4281c3b175be944cd06b6573fe64fdf5839a8be402195c.jpg)


RDP 

Click Webserver to access s2.ztnademo.com. A new tab opens up to the web page. 

5. Check the certificate to confirm it is signed by the CA certificate used in the VIP configurations. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/14f0cc02bbc1b39e1e16484e9a8fbc2a48ff4c0261e300f1f3d93ac541fcf165.jpg)


6. On the FortiGate, go to Log & Report $>$ ZTNA Traffic to view the latest traffic log. Alternatively, use these commands to view the logs from CLI: 

# execute log filter field subtype ztna 

# execute log display 

32 logs found. 

10 logs returned. 

1: date=2024-12-03 time=13:04:33 eventtime=1733259873399494172 tz="-0800" logid="0005000024" type $^ { \ast = }$ "traffic" subtype $^ { \prime = }$ "ztna" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd $=$ "root" srcip=10.0.3.2 srcport=1629 srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.20 dstport=443 dstintf="port2" dstintfrole $=$ "dmz" sessionid=6761 srcuuid="b458a65a-f759-51ea-d7df-

ef2e750026d1" service $=$ "HTTPS" proxyapptype="ztna-proxy" proto ${ } = 6$ action $\mid =$ "accept" policyid=2 policytype="proxy-policy" poluuid $=$ "b93f2588-b125-51ef-47b1-85fc99ba0ab1" policyname $^ { \ast = }$ "ZTNA-webportal" trandisp $^ { 1 = }$ "dnat" tranip=10.88.0.3 tranport $= 9 6 4 3$ appcat="unscanned" duration $^ { = 4 2 1 }$ gatewayid $^ { | = 1 }$ vip $^ { 1 = }$ "ZTNA-web-proxy" clientdevicemanageable $=$ "unknown" clientcert $=$ "no" wanin=303011 rcvdbyte=303011 wanout $\mathtt { \Lambda } = 5 4 6 \theta$ lanin $= 3 2 0 2$ sentbyte $= 3 2 0 2$ lanout=306669 

7. On the ZTNA Portal, connect to RDP. When prompted enter the credentials. 

8. Once successfully connected, users can press F8 for additional controls. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1a757fa9c7e6c54a0c658c64512df477888a1c321b30768bd2f56ec606cc9d6f.jpg)


9. Review the logs: 

# execute log filter field subtype ztna 

# execute log display 

35 logs found. 

10 logs returned. 

1: date=2024-12-03 time=16:24:50 eventtime=1733271890886450548 tz="-0800" logid="0005000024" type="traffic" subtype $=$ "ztna" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd $=$ "root" srcip=10.0.3.2 srcport $= 2 5 4 0$ srcintf="port3" srcintfrole $=$ "wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.20 dstport ${ _ { = 4 4 3 } }$ dstintf="port2" dstintfrole $^ { \ast = }$ "dmz" sessionid=8146 srcuuid="b458a65a-f759-51ea-d7dfef2e750026d1" service $=$ "HTTPS" proxyapptype="ztna-proxy" proto ${ } = 6$ action="accept" policyid=2 policytype="proxy-policy" poluuid="b93f2588-b125-51ef-47b1-85fc99ba0ab1" policyname $^ { \ast = }$ "ZTNA-webportal" trandisp $^ { 1 = }$ "dnat" tranip=10.88.0.1 tranport $\mathbf { \sigma } _ { \mathbf { \varepsilon } = 3 3 8 9 }$ appcat $=$ "unscanned" duration ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } _ { = \theta }$ gatewayid $^ { = 1 }$ vip $^ { 1 = }$ "ZTNA-web-proxy" clientdevicemanageable $^ { \ast = }$ "unknown" clientcert="no" wanin ${ } = 0$ rcvdbyte ${ \boldsymbol { \mathsf { \Pi } } } = { \boldsymbol { \mathsf { \theta } } }$ wanout ${ } = 0$ lanin $= 3 2 4 2$ sentbyte $= 3 2 4 2$ lanout ${ \tt = } 1 7 2 6$ 

# Additional troubleshooting and debugs:

If an issue occurs, you can troubleshoot by running these commands: 

```txt
diagnose wad debug enable category all # diagnose wad debug enable level verbose # diagnose debug enable 
```

A working connection will output the debugs indicating the web-portal matched the proper gateway. Then accessing the bookmark will output debugs for matching the bookmark. 

```txt
GET /XX/YY/ZZ/webservice?bmgroup=bookmark&bmname=Webserver&cookie=9DC408DF3F32C8805385A1204DED7F81  
HTTP/1.1  
Host: s2.ztnademo.com  
upgrade-insecure-requests: 1  
user-agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)  
Chrome/131.0.0.0 Safari/537.36  
accept:  
text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,a  
application/signed-exchange;v=b3;q=0.7  
sec FETCH-site: same-site  
sec Fetch-mode: navigate  
sec Fetch-user: ?1  
sec Fetch-dest: document  
sec-ch-UA: "Google Chrome";v="131", "Chromium";v="131", "Not_A Brand";v="24"  
sec-ch.ua-mobile: ?0  
sec-ch.ua-platform:"Windows"  
referer: https://web-portal.ztnademo.com/  
accept-encoding:gzip, deflate, br,zstd  
accept-language: en-US,en;q=0.9  
cookie: ZTPORTAL-EP-w8ICKTaqA8_EMoSCNDe_gyTAXEUw=430AAAAAAAAAAAAAAAAAKF1h1WrrQAbAnodkOtYbtu1vnZZ-  
qlaOhL_y-UZIXxCwqIplM3ujQ==DAAAAFB0iNTviC6zS6nUx9VNZ3yWCbkG  
priority: u=0, i 
```

```ini
[V][p:3472][s:6905][r:815] wad_httpmarker Uri :1533 path=/XX/YY/ZZ/webservice len=20   
[V][p:3472][s:6905][r:815] wad_httpparse_host :1911 host_len=15   
[I][p:3472][s:6905][r:815] wad_httpparse_host :1948 host=[15]s2.ztnademo.com   
[I][p:3472][s:6905][r:815] wad_http_str_CANonicalize :2468 enc=0   
path=/XX/YY/ZZ/webservice len=20 changes=0   
[I][p:3472][s:6905][r:815] wad_http_str_CANonicalize :2470 end=5   
path=bmgroup=bookmark&bmname=Webserver&cookie=9DC408DF3F32C8805385A1204DED7F81 len= 73 changes=0   
[V][p:3472][s:6905][r:815] wad:http_normalize.uri :2643 host_len=15 path_len=20 query_   
len=73   
[I][p:3472][s:6905][r:815] wad:http_reqdetect_special false, preflight=(null) :14025 captive portals detected:   
[I][p:3472][s:6905][r:815] wad_vs-proxy_match_gwy :4534 16059:ZTNA-web-proxy: matching gwy with vhost(_def_virtual_host_)   
[V][p:3472][s:6905][r:815] wad_vs-proxy_match_vhost :4653 16059:ZTNA-web-proxy: matching vhost by:s2.ztnademo.com   
[V][p:3472][s:6905][r:815] wad_vs-proxy_match_vhost :4656 16059:ZTNA-web-proxy: no host matched.   
[V][p:3472][s:6905][r:815] wad_vs_web Portal cookie lookup :8784 decode cookie_   
str=9DC408DF3F32C8805385A1204DED7F81 as cookie_val=1870837449, vd_id=0, vs_   
id=16059,gwy_id=1   
[I][p:3472][s:6905][r:815] wad_vs-proxy_match_gwy :4578 16059:ZTNA-web-proxy: Matched 
```

```txt
gwy(1) type(ztna-portal) via cookie in query 0x7fdeabcd2448  
...  
[I][p:3472][s:6905][r:815] wad_ztna portals match_user :79 matched cached grp:LDAP-Remote-Allowed-Group  
...  
[V][p:3472][s:6905][r:815] wad_httpreq_exec_ACT :13264 response is ready!  
[V][p:3472][s:6905][r:815] wad_httpmsg_start_setup_proc started from: reqResp_ready. :2280 msg(0x7fdeaa161048) proc-setup  
[V][p:3472][s:6905][r:815] wad_http_def_proc_MSG_plan processor reqResp_ready) :2242 msg(0x7fdeaa161048) setting up  
[V][p:3472][s:6905][r:815] wad:httpmsg_start_setup_proc started from: resp_forward. :2280 msg(0x7fdeaa4f4cf0) proc-setup  
[V][p:3472][s:6905][r:815] wad:httpdef_proc_MSG_plan processor (resp_forward) :2242 msg(0x7fdeaa4f4cf0) setting up  
[I][p:3472][s:6905][r:815] wad_dump_fwd_http Resp :3040 hreq=0x7fdeaa161048 Forward  
response from Internal:  
HTTP/1.1 303 See Other  
X-Content-Type-Options: nosniff  
X-Frame-Options: SAMEORIGIN  
X-XSS-Protection: 1; mode=block  
Strict-Transport-Security: max-age=31536000  
Content-Security-Policy: frame-ancestors 'self'; object-src 'self'; script-src 'self' https: 'unsafe-eval' 'unsafe在线' blob::;  
Connection: close  
Content-Type: text/html  
Cache-Control: no-cache  
Location: https://s2.ztnademo.com:443  
Content-Length: 133  
Set-Cookie: ZTNAWebPortal=9DC408DC3F32C8805385A1204DED7F81; Max-Age=3600; Path=/; HTTPOnly; Secure  
Set-Cookie: ZTNAWEB=bmgroup=bookmark&bmname=Webserver; Path=/; HTTPOnly; Secure
```

# ZTNA configuration examples

This section includes the following ZTNA configuration examples: 

l ZTNA HTTPS access proxy example on page 1566 

l ZTNA HTTPS access proxy with basic authentication example on page 1577 

l ZTNA TCP forwarding access proxy example on page 1585 

l ZTNA TCP forwarding access proxy with FQDN example on page 1592 

l ZTNA SSH access proxy example on page 1595 

l ZTNA application gateway with SAML authentication example on page 1602 

l ZTNA application gateway with SAML and MFA using FortiAuthenticator example on page 1607 

l Secure LDAP connection from FortiAuthenticator with zero trust tunnel example on page 1624 

l ZTNA IP MAC based access control example on page 1625 

l ZTNA IPv6 examples on page 1633 

l ZTNA Zero Trust application gateway example on page 1639 

l ZTNA SaaS application access control with Inline CASB on page 1640 

l ZTNA application gateway with KDC to access shared drives on page 1647 

l Custom replacement message for ZTNA virtual hosts on page 1653 

l ZTNA single sign-on with Entra ID on page 1656 

# ZTNA HTTPS access proxy example

In this example, an HTTPS access proxy is configured to demonstrate its function as a reverse proxy on behalf of the web server it is protecting. It verifies user identity, device identity, and trust context, before granting access to the protected source. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/81c35d396926407ed2cf54570333b63087c39bd7f0c95c91e295d2e2ece854d2.jpg)


This example shows access control that allows or denies traffic based on security posture tags. Traffic is allowed when the FortiClient endpoint is tagged as Low Importance using Classification tags, and denied when the endpoint is tagged with Malicious-File-Detected. 

This example assumes that the FortiGate EMS fabric connector is already successfully connected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/4018058110d0b8c38aebca98f8ae9e4b9d497d0181a3cebb32826d5c7ead3cb1.jpg)


To configure ZTNA in the GUI, go to System $>$ Feature Visibility and enable Zero Trust Network Access. 

# To configure a Zero Trust tagging rule on the FortiClient EMS:

1. Log in to the FortiClient EMS. 

2. Go to Zero Trust Tags $>$ Zero Trust Tagging Rules, and click Add. 

3. In the Name field, enter Malicious-File-Detected. 

4. In the Tag Endpoint As dropdown list, select Malicious-File-Detected. 

EMS uses this tag to dynamically group together endpoints that satisfy the rule, as well as any other rules that are configured to use this tag. 

5. Click Add Rule then configure the rule: 

a. For OS, select Windows. 

b. From the Rule Type dropdown list, select File and click the $^ +$ button. 

c. Enter a file name, such as C:\virus.txt. 

d. Click Save. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/4ff4df785e684c812e0dd9f8ffae9436259d64de56b638cb2ba51aa25296a1f9.jpg)


6. Click Save. 

# To configure FortiClient EMS to share classification tags:

1. Go to Administration $>$ Fabric Devices. 

2. Select the FortiGate device. 

3. Click Edit. 

4. Under Tag Types Being Shared, add Classification Tags. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d3b5161bbfa0fc879d3cec6ea297f1486a4da1e3e048baa1d4de7fcf8c20476f.jpg)


5. Click Save. 

# To configure a ZTNA server for HTTPS access proxy in the GUI:

1. Go to Policy & Objects $>$ ZTNA and select the ZTNA Server tab. 

2. Click Create New. 

3. Set Name to ZTNA-webserver. 

4. Set Interface to port3. The IP address and Port fields are automatically set to the IP of the selected interface and the default port of 443. 

a. Set External IP to 10.0.3.10. 

b. Set External port to 9443. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/6acd5cda42045c8ecaad645ba971ce4c3aed88944e6846d54e77e6abb1a606e1.jpg)


Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet. 

5. Select the Default certificate. Clients will be presented with this certificate when they connect to the access proxy VIP. 

6. Add server mapping: 

a. In the Service/server mapping table, click Create New. 

b. Set Service to HTTPS. 

c. Set Virtual Host to Any Host. 

d. Configure the path as needed. For example, to map to webserver.ztnademo.com/fortigate, enter /fortigate. 

e. In the Server section, set Address type to IP. 

f. Set IP address to 10.88.0.3. 

g. Set Port to 9443. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/69979c771592db5225ece2f721587ac9bfa57cd9462d9d642c6b3c2ccad20395.jpg)


h. Click OK. The server mapping is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/bbbd1fd995d1ceeb70b30c70e29e77e6bd394ba551cb6fa0e8eb8a0c2988d36a.jpg)


7. Click OK. 

# To configure simple ZTNA policies to allow and deny traffic based on security posture tags in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Create a rule to deny traffic: 

a. Click Create New. 

b. Set Name to ZTNA-Deny-malicious. 

c. Set Action to DENY. 

d. Set Type to ZTNA. 

e. Set Incoming Interface to port3. 

f. Set Source to all. 

g. Add the security posture tag Malicious-File-Detected. This tag is dynamically retrieved from EMS when you first created the Zero Trust Tagging Rule. 

h. Select the ZTNA server ZTNA-webserver. 

i. Enable Log Violation Traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/c0f8e7159f3b128d9b723d2ef7855245e9bf3570f01f0fb7963a37f8e0ef685a.jpg)


j. Click OK. 

3. Create a rule to allow traffic: 

a. Click Create New. 

b. Set Name to ZTNA-Allow-Simple. 

c. Set Type to ZTNA. 

d. Set Incoming Interface to port3. 

e. Set Source to all. This can also be set to specific IP addresses to only allow those addresses to connect to this HTTPS access proxy. 

f. Add the Class tag Low. 

g. Select the ZTNA server ZTNA-webserver. 

h. Configure the remaining options as needed. 

i. Click OK. 

4. On the firewall policy list, make sure that the deny rule (ZTNA-Deny-malicious) is above the allow rule (ZTNA-Allow-Simple). 

# To configure HTTPS access in the CLI:

1. Configure the access proxy VIP: 

```txt
config firewallvip edit"ZTNA-webserver" set type access-proxy setextip10.0.3.10 setextinf "port3" set server-type https setexport 9443 
```

```txt
set ssl-certificates "ztna-wildcard" next end 
```

2. Configure the server and path mapping: 

```txt
config firewallaccess-proxy edit"ZTNA-webserver" setvip"ZTNA-webserver" set log-blocked-traffic enable config api-gateway edit1 config realservers edit1 setip 10.88.0.3 set port 9443 next end next end next 
```

3. Configure ZTNA policies: 

```tcl
config firewall policy   
edit9 set name"ZTNA-Deny-Malicious" set srcintf "port3" set dstintf "any" set srcaddr "all" set dstaddr "ZTNA-webserver" set ztna-ems-tag"EMS1_ZTNA_Malicious-File-Detected" set schedule "always" set logtraffic all   
next   
edit 10 set name"ZTNA-Allow-Simple" set srcintf "port3" set dstintf "any" set action accept   
set srcaddr "all" set dstaddr "ZTNA-webserver"   
set ztna-ems-tag"EMS1_CLASS_Low"   
set schedule "always"   
set logtraffic all   
set nat enable   
next   
end 
```

For configuration examples using full ZTNA policy, see Configure a ZTNA policy on page 1513. 

# Testing the remote access to the HTTPS access proxy

After FortiClient EMS and FortiGate are configured, the HTTPS access proxy remote connection can be tested. 

# Access allowed:

1. On the remote Windows PC, open FortiClient. 

2. On the Zero Trust Telemetry tab, make sure that you are connected to the EMS server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/c0c4e2036ff192d2eb916b9075dc1ea25d350b06c5f2c7eab68b3345487a2d47.jpg)


It is not necessary to configure a ZTNA Destination on FortiClient for the HTTPS access proxy use case. In fact, configuring a ZTNA Destination rule for the website may interfere with its operation. 

3. Open a browser and enter the address of the server and the access port. When entering the FQDN, make sure that the DNS can resolve the address to the IP address of the FortiGate. In this example, webserver.ztnademo.com resolves to 10.0.3.10. 

4. The browser prompts for the client certificate to use. Select the EMS signed certificate, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/c9c56ab8dc1614de6109bb8b85d4837d172a753c46832fa3ecf6207f487c6e19.jpg)


The certificate is in the User Configuration store, under Personal $>$ Certificates. The details show the SN of the certificate, which matches the record on the FortiClient EMS and the FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/e491124c5ab9b62e41509c4b04f550546d3bb71d8c9d0dc332d5301401300ab6.jpg)


5. The client is verified by the FortiGate to authenticate your identity. 

6. The FortiGate matches your security posture by verifying your security posture tag and matching the corresponding ZTNA rule, and you are allowed access to the web server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d79ab0f1c17338565fbbf3bf27c99d261574c0f7cefcff665137c8ba24afc6d0.jpg)


# Access denied:

1. On the remote Windows PC, trigger the Zero Trust Tagging Rule by creating the file in C:\virus.txt. 

2. Open a browser and enter the address http://webserver.ztnademo.com:9443. 

3. The client is verified by the FortiGate to authenticate your identity. 

4. FortiGate checks your security posture. Because EMS has tagged the PC with the Malicious-File-Detected tag, it matches the ZTNA-Deny-malicious rule. 

5. You are denied access to the web server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/176466922eb301613a525ca7b30104615dea9aaaf966ac50f9f22b4c58c776a0.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/22eca400e96285d0f8825ff3ee5df0694e09c96360831aeabde17292113550f9.jpg)


# ZTNA Access Denied

2B8D4FF0E71FE7E064288FE1B4F87E25232092D0 ID: 9A016B5A6E914B42AD4168C066EB04CA 

# Logs and debugs

# Access allowed:

# diagnose endpoint ec-shm list Record 0: 

```txt
IP Address = 10.0.3.2  
MAC Address = 02:09:0f:00:03:03  
MAC list =  
VDOM = (-1)  
EMS serial number: FCTEMS8822001975  
EMS tenant id: 00000000000000000000000000  
Client cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0  
Public IP address: 34.23.223.220  
Quarantined: no  
Online status: online  
Registration status: registered  
On-net status: on-net  
Gateway Interface:  
FortiClient version: 7.2.0  
AVDB version: 1.0  
FortiClient app signature version: 23.544  
FortiClient vulnerability scan engine version: 2.34  
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA  
Host Name: WIN10-01  
OS Type: WIN64  
...  
Number of Routes: (0)  
online records: 1; offline records: 0; quarantined records: 0; out-of-sync records: 0 
```

```txt
diagnose test application fcnacd 7   
Entry #1: -UID:9A016B5A6E914B42AD4168C066EB04CA -EMS Fabric ID: FCTEMS8822001975:00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001   
#ID:O   
UID: 9A016B5A6E914B42AD4168C066EBO4CA   
State:sysinfo:1, tag:1, tagsz:1, out-of-sync:O   
Owner:   
Cert SN:2B8D4FFO71FE7E064288FE1B4F87E25232O92D   
online: Yes   
Route IP:O. O. O.   
vfid: 0   
has more:No   
Tags:   
idx:O,ttdl:1 name:Domain-Users   
idx:1,ttdl:1 name:Remote-Allowed   
idx:2,ttdl:1 name:Group-Membership-Domain-Users   
idx:3,ttdl:2 name:Low   
idx:4,ttdl:2 name:Remote   
idx:5,ttdl:1 name:all registered clients 
```

# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8822001975   
0000000000000000000000000000000000 Attr of type $= 0$ , length $= 83$ , value   
(ascii) $\equiv$ 9A016B5A6E914B42AD4168C066EB04CA   
Attr of type $= 4$ , length $= 0$ , value(ascii)=   
Attr of type $= 6$ , length $= 1$ , value(ascii)=true   
Attr of type $= 5$ , length $= 40$ , value(ascii) $\equiv$ 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0   
Attr of type $= 3$ , length $= 66$ , value(ascii) $\equiv$ ZTNA_Domain-Users_   
FCTEMS882200197500000000000000000000000000   
Attr of type $= 3$ , length $= 68$ , value(ascii) $\equiv$ ZTNA_Remote-Allowed_   
FCTEMS8822001975000000000000000000000000   
Attr of type $= 3$ , length $= 83$ , value(ascii) $\equiv$ ZTNA_Group-Membership-Domain-Users_   
FCTEMS882200197500000000000000000000   
Attr of type $= 3$ , length $= 58$ , value(ascii) $\equiv$ CLASS_Low_FCTEMS88220019750OoOoOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooOooo   
Attr of type $= 3$ , length $= 61$ , value(ascii) $\equiv$ CLASS_Remote_   
FCTEMS8822001975OoOoOoOoOoOoOoOoOoOoOoOoOoOoOOOOOOOOOO   
Attr of type $= 3$ , length $= 76$ , value(ascii) $\equiv$ ZTNA_all_REGISTERed_clients_   
FCTEMS8822001975OoOoOoOoOoOoOoOoOoOoOoOOOOOOOOOO 

```html
execute log filter category 0 # execute log filter field subtype ztna # execute log display 1: date=2023-05-03 time=00:42:22 eventtime=1683099742638807678 tz=-0700" logid="0005000024" type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=35553 srcinf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3 dstport=9443 dstinf="port2" dstintfrole="dmz" sessionid=7258 srcuuid="b458a65a-f759-51ea-d7dfef2e750026d1" service="tcp/9443" proxyapertype="http" proto=6 action="accept" policyid=10 
```

```txt
policypolicy="policy" poluuid="92d54e0e-e949-51ed-5dba-7b4724d33d52" policymname="ZTNA-Allow-Simple"
duration=599 gatewayid=1 realserverid=1 vip="ZTNA-webserver" accessproxy="ZTNA-webserver"
clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
clientdevicetags="EMS1_ZTNA_all_REGISTERed_clients/EMS1_CLASS_Remote" emsconnection="online"
wanin=301677 rcvbytes=301677 wanout=3177 lanin=2716 sentbyte=2716 lanout=302368
fctuid="9A016B5A6E914B42AD4168C066EB04CA" appcat="unscanned" 
```


Access denied:


```txt
diagnose test application fcnacd 7   
Entry #1: -UID:9A016B5A6E914B42AD4168C066EB04CA -EMS Fabric ID: FCTEMS8822001975:0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 9A016B5A6E914B42AD4168C066EB04CA   
- Sys upd time: 2023-05-03 07:32:24. 0367058   
- Tag upd time: 2023-05-03 07:45:20. 0034279   
1lsidx_mask = 0x0oOooOoo1   
#ID:O   
UID: 9Ao16B5A6E914B42AD4168C066EBO4CA   
State:sysinfo:1, tag:1, tagsz:1, out-of-sync:O   
Owner:   
Cert SN: 2B8D4FFO71FE7E064288FE1B4F87E25232O92D0   
online: Yes   
Route IP:O.O.O.O   
vfid: O   
has more:No   
Tags:   
idx:O,ttdl:1 name:Domain-Users   
idx:1,ttdl:1 name:Remote-Allowed   
idx:2,ttdl:1 name:Group-Membership-Domain-Users   
idx:3,ttdl:2 name:Low   
idx:4,ttdl:1 name:Malicious-File-Detected   
idx:5,ttdl:2 name:Remote   
idx:6,ttdl:1 name:all_REGISTERed_clients 
```

diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8822001975   
00000000000000000000000000000   
Attr of type $= 0$ , length $= 83$ , value(ascii) $\equiv$ 9A016B5A6E914B42AD4168C066EB04CA   
Attr of type $= 4$ , length $= 0$ , value(ascii)=   
Attr of type $= 6$ , length $= 1$ , value(ascii)=true   
Attr of type $= 5$ , length $= 40$ , value(ascii) $\equiv$ 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0   
Attr of type $= 3$ , length $= 66$ , value(ascii) $\equiv$ ZTNA_Domain-Users_   
FCTEMs88220019750000000000000000000000000   
Attr of type $= 3$ , length $= 68$ , value(ascii) $\equiv$ ZTNA_Remote-Allowed_   
FCTEMs882200197500000000000000000000000   
Attr of type $= 3$ , length $= 83$ , value(ascii) $\equiv$ ZTNA_Group-Membership-Domain-Users_   
FCTEMs88220019750000000000000000000   
Attr of type $= 3$ , length $= 58$ , value(ascii) $\equiv$ CLASS_Low_FCTEMS8822Oo1975OooOOOOOOOOOOOOOOOOOOOOOOOOOO   
Attr of type $= 3$ , length $= 77$ , value(ascii) $\equiv$ ZTNA_Malicious-File-Detected_   
FCTEMs8822Oo1975OooOOOOOOOOOOOOOOOOOOOOOO   
Attr of type $= 3$ , length $= 61$ , value(ascii) $\equiv$ CLASS_Remote_ 

FCTEMS88220019750000000000000000000000000000   
Attr of type $= 3$ , length $= 76$ , value(ascii) $\equiv$ ZTNA_all_REGISTERed_clients_   
FCTEMS882200197500000000000000000000000   
Response termination due to no more data 

```vba
execute log display 1: date=2023-05-03 time=00:46:26 eventtime=1683099986322746507 tz=-0700" logid="0005000024" type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=35731 srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10 dstport=9443 dstintf="root" dstintfrole="undefined" sessionid=7574 srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="96e98cb0-e937-51ed-3e8b-9ee64af51512" service="tcp/9443" proxyapertype="http" proto=6 action="deny" policyid=9 policytype="proxy-policy" poluuid="3aa15b1a-e949-51ed-6b93-77ca8d2c4d6e" policymname="ZTNA-Deny-Malicious" duration=0 vip="ZTNA-webserver" accessproxy="ZTNA-webserver" clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable" clientdevicetags="EMS1_ZTNA_all_REGISTERed_clients/EMS1_CLASS_ Remote" emsconnection="online" msg="Traffic denied because of proxy-policy action is deny. Matched tag: EMS1_ZTNA_Malicious-File-Detected" wanin=0 rcvbyte=0 wanout=0 lanin=2375 sentbyte=2375 lanout=2506 fctuid="9A016B5A6E914B42AD4168C066EB04CA" appcat="unscanned" crscore=30 craction=131072 crlevel="high" 
```

# ZTNA HTTPS access proxy with basic authentication example

This example expands on the previous example (ZTNA HTTPS access proxy example on page 1566), adding LDAP authentication to the ZTNA rule. Users are allowed based on passing the client certificate authentication check, user authentication, and security posture check. 

Users that are in the AD security group ALLOWED-VPN are allowed access to the access proxy. Users that are not part of this security group are not allowed access. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d81aa53a0d1a5b6affa333c28a04bcfb1c7ce298040037efc7524abc3a21f658.jpg)


This example assumes that the FortiGate EMS fabric connector is already successfully connected. 

LDAP/Active Directory Users and Groups: 

l Domain: fortiad.info 

l Users (Groups): 

l tsmith (Domain Users, Remote-Allowed) 

l lhansen (Domain Users) 

# To configure a secure connection to the LDAP server in the GUI:

1. Go to User & Authentication $>$ LDAP Servers and click Create New. 

2. Configure the following settings: 

<table><tr><td>Name</td><td>LDAP-fortiad</td></tr><tr><td>Server IP/Name</td><td>10.88.0.1</td></tr><tr><td>Server Port</td><td>636</td></tr><tr><td>Common Name Identifier</td><td>sAMAccountName</td></tr><tr><td>Distinguished Name</td><td>dc=fortiad,dc=info</td></tr><tr><td>Exchange server</td><td>Disabled</td></tr><tr><td>Bind Type</td><td>Regular
Enter theUsername and Password for LDAP binding and lookup.</td></tr><tr><td>Secure Connection</td><td>Enabled
• Set Protocol to LDAP
• Enable Certificate and select the CA certificate to validate the server certificate.</td></tr><tr><td>Server identity check</td><td>Optionally, enable to verify the domain name or IP address against the server certificate.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/3d0a7b414fb31013df59454f2ec4179981ceae879a703097a98c891a4e47330f.jpg)


3. Click Test Connectivity to verify the connection to the server. 

4. Click OK. 

# To configure a secure connection to the LDAP server in the CLI:

```batch
config user ldap edit "LDAP-fortiad" set server "10.88.0.1" set cnid "sAMAccountName" set dn "dc=fortiad,dc=info" set type regular set username "fortiad\Administrator" set password <password> set secure ldaps set ca-cert "CA_Cert_1" set port 636 next end 
```

# To configure a remote user group from the LDAP server in the GUI:

1. Go to User & Authentication $>$ User Groups and click Create New. 

2. Set the name to LDAP-Remote-Allowed-Group. 

3. Set Type to Firewall. 

4. In the Remote Groups table click Add: 

a. Set Remote Server to LDAP-fortiad. 

b. Locate the Remote-Allowed group, right-click on it, and click Add Selected. 

c. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/dda3867d17a886c0edfdd9befd79d6a6e3b0bad83e5cba43c32928047c528a8b.jpg)


5. Click OK. 

# To configure a remote user group from the LDAP server in the CLI:

```batch
config user group edit "LDAP-Remote-Allowed-Group" 
```

```txt
set member "LDAP-fortiad"  
config match  
edit 1  
set server-name "LDAP-fortiad"  
set group-name "CN=Remote-Allowed, CN=Users, DC=fortiad, DC=info"  
next  
end  
next  
end 
```

# Authentication scheme and rules

After the LDAP server and user group have been configured, an authentication scheme and rule must be configured. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7b67b5c1c26634aa51114350771d5e457161347afc1d513b50d35cbf212d1994.jpg)


To configure authentication schemes and rules in the GUI, go to System $>$ Feature Visibility and enable Explicit Proxy. 

# Authentication scheme

The authentication scheme defines the method of authentication that is applied. In this example, basic HTTP authentication is used so that users are prompted for a username and password the first time that they connect to a website through the HTTPS access proxy. 

# To configure an authentication scheme in the GUI:

1. Go to Policy & Objects $>$ Authentication and select the Authentication Schemes tab. 

2. Click Create New. 

3. Set the name to ZTNA-Auth-scheme. 

4. Set Method to Basic. 

5. Set User database to Other and select LDAP-fortiad as the LDAP server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5d25d36b4a6adce5d133073dc167ba79c40af22023121a042e32f6d4bc77e282.jpg)


6. Click OK. 

# To configure an authentication scheme in the CLI:

```txt
config authentication scheme edit "ZTNA-Auth-scheme" set method basic set user-database "LDAP-fortiad" next end 
```

# Authentication rule

The authentication rule defines the proxy sources and destination that require authentication, and what authentication scheme is applied. In this example, active authentication through the basic HTTP prompt is used and applied to all sources. 

# To configure an authentication rule in the GUI:

1. Go to Policy & Objects $>$ Authentication and click Create New. 

2. Set the name to ZTNA-Auth-rule. 

3. Set Source Address to all. 

4. Set Protocol to HTTP. 

5. Enable Authentication Scheme and select ZTNA-Auth-scheme. 

6. Click OK. 

# To configure an authentication rule in the CLI:

```txt
config authentication rule edit "ZTNA-Auth-rule" set srcaddr "all" set active-auth-method "ZTNA-Auth-scheme" next end 
```

# Applying the user group to a ZTNA policy

A user or user group must be applied to the ZTNA policy that you need to control user access to. The authenticated user from the authentication scheme and rule must match the user or user group in the ZTNA policy. 

In this example, the user group is applied to the two simple ZTNA policies that were configured in ZTNA HTTPS access proxy example on page 1566. 

# To apply a user group to the simple ZTNA policies in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Edit the ZTNA-Deny-malicious rule. 

3. Click in the Source field, select the User tab, select the LDAP-Remote-Allowed-Group group, then click Close. 

4. Click OK. 

5. Edit the ZTNA-Allow-Simple rule. 

6. Click in the Source field, select the User tab, select the LDAP-Remote-ALlowed-Group group, then click Close. 

7. Click OK. 

# To apply a user group to the simple ZTNA policies in the CLI:

```batch
config firewall policy  
edit9 set name"ZTNA-Deny-Malicious" set srcintf "port3" set dstintf "any" set srcaddr "all" set dstaddr "ZTNA-webserver" set ztna-ems-tag"EMS1_ZTNA_Malicious-File-Detected" set schedule "always" set logtraffic all set groups"LDAP-Remote-Allowed-Group"   
next edit 10 set name"ZTNA-Allow-Simple" set srcintf "port3" set dstintf "any" set action accept set srcaddr "all" set dstaddr "ZTNA-webserver" set ztna-ems-tag"EMS1_CLASS_Low" set schedule "always" set logtraffic all set nat enable set groups"LDAP-Remote-Allowed-Group"   
next end 
```

For configuration examples using full ZTNA policy, see Configure a ZTNA policy on page 1513. 

# Testing remote access to the HTTPS access proxy with user authentication

# Scenario 1: access allowed - user tsmith

1. On a remote Windows PC, open the FortiClient app, select the Zero Trust Telemetry tab, and confirm that you are connected to the EMS server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/af6282a0d06d95feb7ae701f9e580f4c0bafee699e8b1c20d89e00482d114f9c.jpg)


It is not necessary to configure a ZTNA Destination on the FortiClient for the HTTPS access proxy use case. In fact, configuring a ZTNA Destination rule for the website may interfere with its operation. 

2. In a browser, enter the address of the server and the access port. 

If entering an FQDN, make sure that DNS can resolve the address to the IP address of the FortiGate. In this example, webserver.ztnademo.com resolves to 10.0.3.10. 

3. When the browser asks for the client certificate to use, select the EMS signed certificate, then click OK. 

The client certificate is verified by the FortiGate to authenticate your identity. 

4. When prompted, enter the username tsmith and the password, and click Sign in. 

As tsmith is a member of the Remote-Allowed-Group group in Active Directory, it will match the LDAP-Remote-Allowed-Group user group. After the user authentication passes, the FortiGate performs a posture check on the ZTNA group. When that passes, you are allowed access to the website. 

# Verifying the results

# diagnose firewall auth list 

```txt
10.0.3.2, tsmith  
type: fw, id: 0, duration: 12, idled: 12  
expire: 288, allow- idle: 300  
packets: in 0 out 0, bytes: in 0 out 0  
group_id: 3  
group_name: LDAP-Remote-Allowed-Group 
```

```txt
diagnose test app fcnacd 7   
Entry #1: -UID:9A016B5A6E914B42AD4168C066EB04CA -EMS Fabric ID: FCTEMS8822001975:00000000000000 - Sys upd time: 2023-05-03 22:34:31.2279124 - Tag upd time: 2023-05-03 23:43:09.6251663   
llsidx_mask = 0x0000001   
#ID:0   
UID: 9A016B5A6E914B42AD4168C066EB04CA   
State:sysinfo:1, tag:1, tagsz:1, out-of-sync:0   
Owner:   
Cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0 online: Yes   
Route IP:0.0.0.0   
vfid: 0   
has more:No   
Tags:   
idx:O,ttdl:1 name:Domain-Users   
idx:1,ttdl:1 name:Remote-Allowed   
idx:2,ttdl:1 name:Group-Membership-Domain-Users   
idx:3,ttdl:2 name:Low   
idx:5,ttdl:2 name:Remote   
idx:6,ttdl:1 name:all registered clients 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5750c86fbc1d4ea138389f77463d2c8287abfdf1d6a2e18dffeecca9c134c2e0.jpg)


The user_name is the windows log in username learned by FortiClient. It might not match the username used in firewall user authentication. 

```txt
execute log filter category 0 # execute log filter field subtype ztna # execute log display 1: date=2023-05-03 time=16:49:37 eventtime=1683157776498494503 tz=-0700" logid="0005000024" type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=48054 srcinf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3 dstport=9443 dstinf="port2" dstintfrole="dmz" sessionid=19221 srcuuid="b458a65a-f759-51ea-d7dfef2e750026d1" service="tcp/9443" proxyapertype="http" proto=6 action="accept" policyid=10 policytype="policy" poluuid="92d54e0e-e949-51ed-5dba-7b4724d33d52" policymname="ZTNA-Allow-Simple" duration=149 user="tsmith" group="LDAP-Remote-Allowed-Group" authserver="LDAP-fortiad" gatewayid=1 realserverid=1 vip="ZTNA-webserver" accessproxy="ZTNA-webserver" clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable" clientdevicetags="EMS1_ZTNA_all_REGISTERed_clients/EMS1_CLASS_Remote" emsconnection="online" wanin=301802 rcvbyte=301802 wanout=3340 lanin=2876 sentbyte=2876 lanout=337447 fctuid="9A016B5A6E914B42AD4168C066EB04CA" appcat="unscanned" 
```

# Scenario 2: access denied – user lhansen

1. If scenario 1 has just been tested, log in to the FortiGate and deauthenticate the user: 

a. Go to Dashboard $>$ Assets & Identities and expand the Firewall Users widget. 

b. Right-click on the user tsmith and select deauthenticate. 

2. On a remote Windows PC, open the FortiClient app, select the Zero Trust Telemetry tab, and confirm that you are connected to the EMS server. 

3. In a browser, enter the address webserver.ztnademo.com. 

4. When the browser asks for the client certificate to use, select the EMS signed certificate, then click OK. This option might not appear if you have already selected the certificate when testing scenario 1. The client certificate is verified by the FortiGate to authenticate your identity. 

5. When prompted, enter the username lhansen and the password, and click Sign in. As lhansen is not a member of the Remote-Allowed group in Active Directory, it will not match the LDAP-Remote-Allowed-Group user group. Because no other policies are matched, this user is implicitly denied 

# Verifying the results

Go to Dashboard $>$ Assets & Identities, expand the Firewall Users widget, and confirm that user lhansen is listed, but no applicable user group is returned. 


# execute log display


```txt
1: date=2023-05-03 time=16:56:46 eventtime=1683158205537262334 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=48243
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9443 dstintf="root" dstintfrole="undefined" sessionid=19434 srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="96e98cb0-e937-51ed-3e8b-9ee64af51512" service="tcp/9443"
proxyapertype="http" proto=6 action="deny" policyid=0 policytype="proxy-policy" duration=10
user="lhausen" authserver="LDAP-fortiad" vip="ZTNA-webserver" accessproxy="ZTNA-webserver"
clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
clientdevicetags="EMS1_ZTNA_all_REGISTERed_clients/EMS1_CLASS_Remote" emsconnection="online"
msg="Traffic denied because of failed to match a proxy-policy" wanin=0 rcvbyte=0 wanout=0 
```

lanin $= 2 6 8 9$ sentbyte $^ { 1 = 2 6 8 9 }$ lanout=72739 fctuid="9A016B5A6E914B42AD4168C066EB04CA" appcat $=$ "unscanned" crscore $= 3 0$ craction=131072 crlevel $=$ "high" 

# ZTNA TCP forwarding access proxy example

In this example, a TCP forwarding access proxy (TFAP) is configured to demonstrate an HTTPS reverse proxy that forwards TCP traffic to the designated resource. The access proxy tunnels TCP traffic between the client and the FortiGate over HTTPS, and forwards the TCP traffic to the protected resource. It verifies user identity, device identity, and trust context, before granting access to the protected source. 

TCP forwarding access proxy supports communication between the client and the access proxy without SSL/TLS encryption. The connection still begins with a TLS handshake. The client uses the HTTP 101 response to switch protocols and remove the HTTPS stack. Further end to end communication between the client and server are encapsulated in the specified TCP port, but not encrypted by the access proxy. This improves performance by reducing the overhead of encrypting an already secured underlying protocol, such as RDP, SSH, or FTPS. Users should still enable the encryption option for end to end protocols that are insecure. 

In this example, RDP (Remote Desktop Protocol) and SMB (Server Message Block) protocol access are configured to one server, and SSH access to the other server. Encryption is disabled for RDP and SSH, and enabled for SMB. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/cc6c7cafc91fdc171ad62d51670bb38ff2032be470aca88f6b8043276b358d60.jpg)


FortiClient (Windows) must be running 7.0.3 or later to detect SMB. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9e365d6d585fbbd45e1677855d0e6186eb9dab4ec2f85d40220510c74c81ae86.jpg)


You cannot use ZTNA connection rules and TCP forwarding on a Windows 7 endpoint. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/779d26bbc4757d1e1282ffa9a4f52e361ae5f0cdad967691b129dbf0643e58f0.jpg)


This example assumes that the FortiGate EMS fabric connector is already successfully connected. 

# To configure the ZTNA server for TCP access proxy in the GUI:

1. Go to Policy & Objects $>$ ZTNA and select the ZTNA Server tab. 

2. Click Create New. 

3. Set Name to ZTNA-tcp-server. 

4. Set Interface to port3. The IP address and Port fields are automatically set to the IP address of the selected interface and the default port 443. 

a. Set External IP to 10.0.3.11. 

b. Set External port to 8443. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/f0488446be26c3a3977d22d6ad94052d0dddeee790c71ea72b594b9118fd97f4.jpg)


Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet. 

5. Select the Default certificate. Clients will be presented with this certificate when they connect to the access proxy VIP. 

6. Add server mapping: 

a. In the Service/server mapping table, click Create New. 

b. Set Service to TCP Forwarding. 

c. In the Server section, click Address and create a new address for the FortiAnalyzer server at 10.88.0.2. 

d. Set Ports to 22. 

e. Click OK. 

7. Click OK. 

8. Use the CLI to add another server for the winserver server at 10.88.0.1 with ports 445 and 3389 to correspond to SMB and RDP: 

```txt
config firewallaccess-proxy edit"ZTNA-tcp-server" config api-gateway edit1 config realservers edit0 set address "winserver" set mappedport 4453389 next end next end next 
```

9. In the GUI, edit the ZTNA server named ZTNA-tcp-server, and verify the server mapping for winserver. 

# To configure a simple ZTNA policy to allow traffic to the TCP access proxy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy, and click Create New. 

2. Set Name to ZTNA_remote. 

3. Set Type to ZTNA. 

4. Set Incoming Interface to port3. 

5. Set Source to all. 

6. Select the ZTNA server ZTNA-tcp-server. 

7. Configure the remaining options as needed. 

# 8. Click OK.


To configure the access proxy VIP in the CLI:


```txt
config firewallvip edit"ZTNA-tcp-server" set type access-proxy setextip10.0.3.11 setextinf"port3" set server-type https setexport 8443 setssl-certificate "Fortinet_SSL" next   
end 
```


To configure the server addresses in the CLI:


```txt
config firewalladdress edit"FAZ" set subnet 10.88.0.2 255.255.255.255 next edit"winserver" set subnet 10.88.0.1 255.255.255.255 next end 
```


To configure access proxy server mappings in the CLI:


```txt
config firewallaccess-proxy edit"ZTNA-tcp-server" setvip"ZTNA-tcp-server" config api-gateway edit1 seturl-map "/tcp" set service tcp-forwarding config realservers edit1 set address "FAZ" set mappedport 22 next edit2 set address "winserver" set mappedport4453389 next end next end next 
```

The mapped port (mappedport) restricts the mapping to the specified port or port range. If mappedport is not specified, then any port will be matched. 


To configure a ZTNA rule (proxy policy) in the CLI:


```txt
config firewall policy  
edit 11  
set name"ZTNA_remote"  
set srcintf "port3"  
set dstintf "any"  
set action accept  
set srcaddr "all"  
set dstaddr "ZTNA-tcp-server"  
set schedule "always"  
set logtraffic all  
set nat enable  
next  
end 
```

For configuration examples using full ZTNA policy, see Configure a ZTNA policy on page 1513. 

# Test the connection to the access proxy

Before connecting, users must have a ZTNA connection rule in FortiClient. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/db37729b132108455f2e34ad6739d69af98ac323781bcdca6eb2a27ec07dc403.jpg)


ZTNA TCP forwarding rules can be provisioned from the EMS server. See Provisioning ZTNA TCP forwarding rules via EMS for details. 

# To create a ZTNA Destination in FortiClient:

1. On the ZTNA Destination tab, click Add Destination. 

2. Set Destination Name to SSH-FAZ. 

3. Set Destination Host to 10.88.0.2:22. This is the real IP address and port of the server. 

4. Set Proxy Gateway to 10.0.3.11:8443. This is the access proxy address and port that are configured on the FortiGate. 

5. Leave Encryption disabled. This option determines whether or not the Client to FortiGate access proxy connection is encrypted in HTTPS. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/467577feaa68f9fa3990d91e79f3644f4101477f06e8e70587843f52294e8ef3.jpg)


6. Click Create. 

7. Create a second rule with the following settings: 

l Rule Name: RDP-winserver 

l Destination Host: 10.88.0.1:3389 

l Proxy Gateway: 10.0.3.11:8443 

l Encryption: Disabled 

8. Create a third rule with the following settings: 

l Rule Name: SMB-winserver 

l Destination Host: 10.88.0.1:445 

l Proxy Gateway: 10.0.3.11:8443 

l Encryption: Enabled 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d968374315943ad469f38fba85172c132cde0ec70abb3f66234be7e22ffccc32.jpg)


After creating the ZTNA connection rules, you can SSH, RDP, and SMB directly to the server IP address and port. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/219750007ad946156036b859b1d0dfd1d419857384e85bbf9c193553ecfe7b06.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d1bb9f508437b572766876bb6ea4bcb7fd8276fce0a753b5fadd4cb1e2cd8928.jpg)


# Logs

```txt
execute log filter category 0  
# execute log filter field subtype ztna  
# execute log display 
```

# SSH:

```html
1: date=2023-05-04 time=11:56:35 eventtime=1683226594376318600 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=62958
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.2
dstport=22 dstintf="port2" dstintfrole="dmz" sessionid=31382 srcuuid="b458a65a-f759-51ea-d7df-
```

```txt
ef2e750026d1" service="SSH" proxyapertype="http" proto=6 action="accept" policyid=11  
policytype="policy" poluuid="a63a424a-eea9-51ed-cf84-b36eec5d2195" policymname="ZTNA_remote"  
duration=178 gatewayid=1 vip="ZTNA-tcp-server" accessproxy="ZTNA-tcp-server"  
clientdevicemanageable="manageable" wanin=2821 rcvbyte=2821 wanout=2705 lanin=4556 sentbyte=4556  
lanout=5087 appcat="unscanned" 
```

# RDP:

```txt
1: date=2023-05-04 time=11:59:14 eventtime=1683226753600713941 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=63053
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1
dstport=3389 dstintf="port2" dstintfrole="dmz" sessionid=31513 srcuuid="b458a65a-f759-51ea-d7dfef2e750026d1" service="RDP" proxyapertype="http" proto=6 action="accept" policyid=11
policytype="policy" poluuid="a63a424a-eaa9-51ed-cf84-b36eec5d2195" policymname="ZTNA_remote"
duration=13 gatewayid=1 vip="ZTNA-tcp-server" accessproxy="ZTNA-tcp-server"
clientdevicemanageable="manageable" wanin=1588 rcvbyte=1588 wanout=1040 lanin=2893 sentbyte=2893
lanout=3854 appcat="unscanned" 
```

# SMB:

```txt
1: date=2023-05-04 time=12:15:07 eventtime=1683227707205696615 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=63113
srcinf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1
dstport=445 dstinf="port2" dstintfrole="dmz" sessionid=31635 srcuuid="b458a65a-f759-51ea-d7dfef2e750026d1" service="SMB" proxyapertype="http" proto=6 action="accept" policyid=11
policytype="policy" poluuid="a63a424a-eaa9-51ed-cf84-b36eec5d2195" policymname="ZTNA_remote"
duration=801 gatewayid=1 vip="ZTNA-tcp-server" accessproxy="ZTNA-tcp-server"
clientdevicemanageable="manageable" wanin=37670 rcvbyte=37670 wanout=27153 lanin=33484
sentbyte=33484 lanout=44429 appcat="unscanned" 
```

# ZTNA TCP forwarding access proxy with FQDN example

When defining ZTNA connection rules on FortiClient for TCP forwarding, it is sometimes desirable to configure the destination host address as an FQDN address instead of an IP address. Since the real servers are often servers in the corporate network, this layer of obfuscation prevents internal IPs from easily leaking to the public, and also makes the destination more easily recognizable by the end users. 

One obstacle to overcome is getting remote hosts to resolve an internal FQDN that is typically only resolvable by an internal DNS in the corporate network. This can be solved with the following: 

1. When an FQDN address is added in FortiClient’s ZTNA Destination, FortiClient will intercept connections destined for the FQDN address and replace the destination with a special IP address (such as 10.235.0.1). 

2. FortiClient listens to any traffic destined for the FQDN and its port and forwards the traffic using the TCP forwarding URL with FQDN to the ZTNA application gateway. 

3. The ZTNA application gateway will resolve the FQDN, matching the traffic to the ZTNA real server configuration with the same domain and address. 

4. If a valid ZTNA real server entry is found, traffic is forwarded to the real server. 

# Example

In this example, a FortiAnalyzer in the internal network is added to the FortiGate access proxy for TCP forwarding. A ZTNA Destination is configured on the FortiClient, with the destination host field pointing to the FQDN addresses of the internal servers. The FQDN address is also resolvable by the FortiGate and the same FQDN is used in the real server mapping. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/8d1e0b9aa20700fc285720643e2c0f92f4c9287fed64ce805b0320107fb4d740.jpg)


This example assumes that the FortiGate EMS Fabric connector is already successfully connected. 

This features requires a minimum FortiClient and FortiClient EMS version of 7.0.3. 

# To configure the TCP forwarding access proxy:

1. Go to Policy & Objects $>$ ZTNA and select the ZTNA Server tab. 

2. Click Create new. 

3. Set Name to ZTNA-webserver. 

4. Configure the network settings: 

a. Set Interface to WAN (port3). 

b. Set IP address to 10.0.3.10. 

c. Set Port to 9043. 

5. Select the Default certificate. Clients will be presented with this certificate when they connect to the application gateway VIP. 

6. Add server mapping: 

a. In the Service/server mapping table, click Create new. 

b. For Service, select TCP Forwarding. 

c. Under Server: 

i. For Address, create a new FQDN address called FAZ-FQDN for the FortiAnalyzer at fortianalyzer.ztnademo.com, then click OK. 

ii. Apply the new address object as the address for the new server. 

iii. Set Ports to 22. 

iv. Click OK. 

7. Click OK to complete. 

# To configure the ZTNA rule:

1. Go to Policy & Objects $>$ Proxy Policy. 

2. Click Create new. 

3. Set Name to ZTNA-Admin-Access. 

4. Set Incoming Interface to WAN (port3). 

5. Set Source to all. 

6. Set Destination to the same FAZ-FQDN address created before. 

7. Select the ZTNA server ZTNA-webserver. 

8. Configure the remaining options as needed. 

9. Click OK. 

# Testing the connection to the TCP forwarding access proxy

Before connecting, users must have a ZTNA Destination in FortiClient. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d0b65058d2037d1e63998e27cb652cfb49494136c485f28ed85bcb2f758d0a69.jpg)


ZTNA TCP forwarding rules can be provisioned from the EMS server. See FQDNbased ZTNA TCP forwarding services for more details. 

# To create the ZTNA rules in FortiClient and connect:

1. From the ZTNA Destination tab, click Add Destination. 

2. Create a rule for the FortiAnalyzer: 

a. Set Destination Name to SSH. 

b. Set Destination Host to fortianalyzer.ztnademo.com:22. 

c. Set Proxy Gateway to 10.0.3.10. 

d. Click Create. 

3. Upon creating the ZTNA rules, FortiClient now resolves fortianalyzer.ztnademo.com to a special address, overriding any DNS resolution for this host. From the Windows command prompt: 

```txt
> ping fortianalyzer.ztnademo.com  
Pinging fortianalyzer.ztnademo.com [10.235.0.1] with 32 bytes of data: 
```

Note that the ping will not be successful. 

4. FortiClient will listen to the traffic to this FQDN and forward them to the TCP forwarding access proxy. 

5. Have the remote user connect to fortianalyzer.ztnademo.com from Powershell. The connection will be successful. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d4f6ce2d09d37bedb7e254599f52293ef96109719689986350135b46b2d4925a.jpg)


From the FortiGate, go to Log & Report $>$ ZTNA Traffic to view the logs. Alternatively, use the CLI to display the most recent ZTNA logs: 

```txt
execute log filter category 0  
# execute log filter field subtype ztna  
# execute log display 
```

```txt
1: date=2024-09-16 time=12:02:24 eventtime=1726513343785273146 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=17805
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.2
dstport=22 dstintf="port2" dstintfrole="dmz" sessionid=56690 srcuuid="b458a65a-f759-51ea-d7dfef2e750026d1" service="SSH" proxyapertype="http" proto=6 action="accept" policyid=2
policypolicy="proxy-policy" poluuid="63e2dc6c-6f47-51ef-1470-bc6c947cfab9" policymname="ZTNA-Admin-Access" duration=909 user="tsmith" group="ZTNA-SAML-Admin" gatewayid=3 vip="ZTNA-webserver"
accessproxy="ZTNA-webserver" clientdevicemanageable="manageable" clientcert="yes" wanin=2797
rcvbyte=2797 wanout=2121 lanin=4154 sentbyte=4154 lanout=5953 appcat="unscanned" 
```

# ZTNA SSH access proxy example

ZTNA can be configured with SSH access proxy to provide a seamless SSH connection to the server. 

Advantages of using an SSH access proxy instead of a TCP forwarding access proxy include: 

l Establishing device trust context with user identity and device identity checks. 

l Applying SSH deep inspection to the traffic through the SSH related profile. 

l Performing optional SSH host-key validation of the server. 

l Using one-time user authentication to authenticate the ZTNA SSH access proxy connection and the SSH server connection. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/758c91e2a0042ed94cad18dd6558f20145100d85e58ef28974fc466f806c2387.jpg)


# Perform SSH host-key validation of the server

To act as a reverse proxy for the SSH server, the FortiGate must perform SSH host-key validation to verify the identity of the SSH server. The FortiGate does this by storing the public key of the SSH server in its SSH host-key configurations. When a connection is made to the SSH server, if the public key matches one that is used by the server, then the connection is established. If there is no match, then the connection fails. 

# One-time user authentication

SSH access proxy allows user authentication to occur between the client and the access proxy, while using the same user credentials to authenticate with the SSH server. The following illustrates how this works: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1ba16100e8de3e2f6de0f05308445f4a204fb78669f8dbcebfbaa486175d50a7.jpg)


1. The remote endpoint registers to FortiClient EMS and receives the client certificate. 

2. The remote endpoint tries to connect to the SSH access proxy. It must use the same username that is later used for access proxy authentication. 

3. The FortiGate challenges the endpoint with device identity validation. 

4. The remote endpoint provides the EMS issued certificate for device identification. 

5. The FortiGate challenges the endpoint with user authentication. For example, this could be done with basic or SAML authentication. 

6. The users enters their credentials on the remote endpoint. 

7. The FortiGate authenticates the user and collects the username. 

8. Using the FortiGate's CA or the customer's CA certificate, the FortiGate signs an SSH certificate and embeds the username in its principal. 

9. The FortiGate attempts to connect to the SSH server using the certificate authentication. 

10. The SSH server verifies the authenticity of the certificate, and matches the username principal against its authorized_keys file. 

11. If the username matches a record in the file, then the SSH connection is established. If no match is found, then the SSH connection fails. 

# Example

In this example, an SSH connection is established using SSH access proxy with host-key validation and one-time authentication. 

l The SSH server is a Linux based server that uses sshd to provide remote access 

l For SSH host-key validation, the public key of the SSH server has been imported into the FortiGate. 

l For one-time authentication using certificate authentication: 

l The SSH server must allow certificate authentication. 

l The SSH server must have the proper entry in its authorized_keys file that contains the user principal and the FortiGate CA's public key. 

l The entry is present in the user directory corresponding to the user that is trying to log in. 

# To pre-configure the Linux SSH server:

1. Retrieve the public key used for host-key validation: 

a. Locate the public key files in the SSH server: 

```shell
$ ls -la /etc/ssh/*.pub
-rw-r--r-- 1 root root 186 Mar 29 2020 /etc/ssh/ssh_host_ecDSA_key.pub
-rw-r--r-- 1 root root 106 Mar 29 2020 /etc/ssh/ssh_host_ed25519_key.pub
-rw-r--r-- 1 root root 406 Mar 29 2020 /etc/ssh/ssh_host_rsa_key.pub2 
```

b. Choose the public key file based on the hash type (in this case, ECDSA), and show it's content: 

```txt
$ cat /etc/ssh/ssh_host_ecDSA_key.pub ecDSA-sha2-nistp256 AAAAE2*******IpEik= 
```

This key will be used when configuring the FortiGate. 

2. Retrieve the FortiGate CA’s public key from the FortiGate: 

```txt
show full firewall ssh local-ca Fortinet_SSH_CA
config firewall ssh local-ca
edit "Fortinet_SSH_CA"
set password ENC <hidden password>
set private-key "--BEGIN OPENSSH PRIVATE KEY----<hidden private key>
------END OPENSSH PRIVATE KEY--------"
set public-key "ssh-rsa AAAAB3**********JLX1xj3"
set source built-in
next
end 
```

3. On the Linux server, enable the SSH service to use the authorized_keys file: 

a. Locate and edit the /etc/ssh/sshd_config file. 

b. Ensure that the AuthorizedKeysFile line is uncommented, for example: 

```htaccess
AuthorizedKeysFile .ssh/authorized_keys .ssh/authorized_keys2 
```

4. Allow remote SSH log in with certificate authentication and principal name: 

a. Log in to the SSH server using the account that will be granted remote SSH access (in this example: radCurtis): 

b. Locate the account's authorized_keys file in the ~/.ssh directory: 

```txt
$ ls -la ~/.ssh
total 12
drwxrwxr-x 2 radCurtis radCurtis 4096 Aug 10 19:14 .
drwxr-xr-x 5 radCurtis radCurtis 4096 Aug 10 19:13 ..
-rw-rw-r-- 1 radCurtis radCurtis 419 Aug 10 19:14 authorized_keys 
```

c. If the directory and file do not exist, create the directory: 

```txt
$ mkdir ~/.ssh 
```

d. Create an entry containing the following keywords and add them to the authorized_keys file: 

```txt
echo 'cert-authority,principals="radCurtis" ssh-rsa AAAAB3**********JLX1xj3' >> authorized_keys 
```

# Where:

l cert-authority - indicates that this entry is used in certificate authentication by validating the certificate using the public key provided in this entry. 

l principals $=$ "radCurtis" - indicates the user that must match with the username embedded in the SSH certificate. 

l ssh-rsa AAAAB3**********JLXlxj3 - indicates the FortiGate CA’s public key that is used to validate the SSH certificate. 

# 5. Restart the sshd service:

\( sudo systemdct1 stop sshd
\) sudo systemdct1 start sshd 

The SSH server can now accept SSH connection from radCurtis@<server $I P >$ , where the SSH certificate used by the FortiGate to log in contains radCurtis embedded as a principal. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/6f1ed38c70d764e30cf8818c37eb7880b815b7bcfc6fc78ee8c3e8eb43e28a76.jpg)


When a user connects from a SSH client using <username>@<server IP>, sshd will locate the authorized_keys file in the directory /home/<username>/.ssh/authorized_ keys. If the authorized_keys is not in that directory, authentication will fail on the SSH server side. 

If you suspect that authentication is failing on the SSH server, use the following commands to manually start sshd in debug mode to troubleshoot: 

$ sudo systemctl stop sshd 

$ /usr/sbin/sshd -ddd -p 22 

# To configure the FortiGate :

1. Configure a new VIP to allow access to the SSH access proxy over 192.168.2.87:443: 

```txt
config firewallvip edit"ZTNA_SSH" set type access-proxy setextip192.168.2.87 setextinf"any" set server-type https setexport443 setssl-certificate"Fortinet_SSL" next   
end 
```

2. Configure the address object for the SSH server: 

```txt
config firewalladdress edit"SSH_server" set subnet192.168.20.1255.255.255.255 
```

```txt
next end 
```

3. Configure the host-key that will be used to authenticate the SSH server. The public-key was retrieved when pre-configure the Linux SSH server (step 1b). 

config firewallsshhost-keyedit"ed25519"set type ECDSA set usage access-proxy set public-key "AAAAE2**********IpEik $=$ next   
end 

4. Configure the access proxy SSH client certificate: 

A CA certificate is assigned to sign the SSH certificate that will be used in the SSH authentication. The SSH certificate will have the username embedded in the certificate principal. 

```ruby
config firewallaccess-proxy-ssh-client-cert edit"ssh-access-proxy" set source-address enable set auth-ca "Fortinet_SSH_CA" next   
end 
```

5. Configure the access-proxy server setting: 

```txt
config firewallaccess-proxy edit"ZTNA_SSH" setvip"ZTNA_SSH" config api-gateway edit1 seturl-map"tcp" set service tcp-forwarding config realservers edit1 set address "SSH_server" set type ssh set ssh-client-cert"ssh-access-proxy" set ssh-host-key-validation enable set ssh-host-key "ed25519" next end next end next 
```

6. Configure the RADIUS setting, user setting, and user group to apply user authentication to the access proxy connection using RADIUS: 

```ruby
config user radius edit "Win2k16-Radius" set server "192.168.20.6" set secret ENC <secret> next   
end   
config user local edit "radCurtis" set type radius set radius-server "Win2k16-Radius" next   
end   
config user group edit "radius_group" set member "radCurtis" "Win2k16-Radius" next   
end 
```

7. Create the authentication scheme and rule to perform the authentication: 

```ruby
config authentication scheme
edit "basic_auth"
set method basic
set user-database "Win2k16-Radius"
next
end
config authentication rule
edit "ztna-basic"
set srcaddr "all"
set ip-based disable
set active-auth-method "basic_auth"
set web-auth-cookie enable
next
end 
```

8. Configure the full ZTNA policy to allow traffic to the SSH server, and apply user authentication, posture check, and a security profile where necessary: 

```txt
config firewall proxy-policy edit 5 set name"SSH-proxy" set proxy access-proxy set access-proxy"ZTNA_SSH" set srcintf "port1" set srcaddr "all" set dstaddr "all" set ztna-ems-tag"FCTEMS8821001056_ems138_av_tag" set action accept set schedule"always" set groups"radius_group" set utm-status enable set ssl-ssh-profile "custom-deep-inspection" 
```

```txt
next end 
```

# To check the results:

1. On the remote client, open FortiClient, go to the Zero Trust Telemetry tab, and make sure that it is connected to the EMS server. 

2. Go to the ZTNA Destination tab and click Add Destination. 

3. Configure the Destination, then click Create: 

<table><tr><td>Rule Name</td><td>SSH-Linux</td></tr><tr><td>Destination Host</td><td>192.168.20.1:22</td></tr><tr><td>Proxy Gateway</td><td>192.168.2.87:443</td></tr><tr><td>Mode</td><td>Transparent</td></tr><tr><td>Encryption</td><td>Disabled (recommended)</td></tr></table>

When Encryption is disabled, the connection between the client and FortiGate application gateway is not encapsulated in HTTPS after the client and FortiGate connection is established. This allows for less overhead, because SSH is already a secure connection. 

4. Open an SSH client, such as PuTTy, and make an SSH connection to radCurtis@192.168.20.1 on port 22. 

5. After device authentication is performed and passes in the background, FortiClient prompts the user to sign in. Enter the username, radCurtis, and password, then click Sign in. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5fbee88dabfc8923136bbcb14bf72ab02905da7195c6aaf38b8fad381dff7886.jpg)


After successful user authentication, the SSH connection is established without an additional log in. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/05aba4e30775ff06b09155e041d5b531809cd74e7e6f86de4a1c75160403a2e7.jpg)


6. On the FortiGate, check the logged in user: 

a. Go to Dashboard $>$ Assets & Identities and expand the Firewall Users widget. 

b. Check the WAD proxy user list: 

```txt
# diagnose wad user list
ID: 2, VDOM: root, IPv4: 10.10.10.25
user name : radCurtis
worker : 0
duration : 614
auth_type : Session
auth_method : Basic
pol_id : 5
g_id : 12
user_based : 0
expire : 53
LAN:
bytes_in=3403 bytes_out=5699
WAN:
bytes_in=3681 bytes_out=3132 
```

7. The successful connection is logged in the forward traffic logs after the SSH connection has disconnected: 

```html
execute log display 25 logs found. 10 logs returned. 1: date=2021-08-11 time=17:59:56 eventtime=1628729996110159120 tz=-0700" logid="0000000024" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.10.10.25 srcport=50627 srcintf="port1" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=192.168.20.1 dstport=22 dstintf="root" dstintfrole="undefined" sessionid=1926338 srcuuid="5445be2e-5d7b-51ea-e2c3-ae6b7855c52f" service="SSH" proto=6 action="accept" policyid=5 policytype="proxy-policy" poluuid="16fb5550-e976-51eb-e76c-d45e96 DFA5dc" policymname="SSH-proxy" duration=67 user="radCurtis" group="radius_group" authserver="Win2k16-Radius" wanin=3681 rcvdbyte=3681 wanout=3132 lanin=3403 sentbyte=3403 lanout=5699 appcat="unscanned" 
```

# ZTNA application gateway with SAML authentication example

SAML can be used with ZTNA as an authentication method. This allows user credentials to be stored remotely on an Identity Provider (IdP), with the FortiGate acting as the Service Provider (SP) to redirect users to the IdP for authentication. Once authenticated, the FortiGate as the trust broker can perform policy enforcement and authorization based on the SAML assertion that is returned. 

For a basic configuration: 

1. Configure a SAML SSO object on the FortiGate. 

2. Apply the SAML SSO object to an authentication scheme. 

3. Apply SAML to the ZTNA server object. 

4. Create a user group that uses the SAML SSO object as its remote authentication server. 

# 5. Apply the user group to a ZTNA policy.

For a more advanced configuration, the group attribute returned from the SAML assertion from the IdP can be ignored and instead, the authenticated user can be queried using a different method, such as LDAP, to acquire its user group. The returned user group is then used for authorization on the ZTNA policy. 

In this example, the configuration steps are: 

1. Configure a SAML SSO object on the FortiGate. 

2. Configure an LDAP server object on the FortiGate. 

3. Apply the SAML SSO object to an authentication scheme, with the user-database configured to the LDAP server object. 

4. Apply SAML to the ZTNA server object. 

5. Create a user group that uses the LDAP server object as its remote authentication server. 

6. Apply the user group to a ZTNA policy. 

# Example

In this example, an HTTPS access proxy is configured, and SAML authentication is applied to authenticate the client. The FortiGate acts as the SAML SP and a SAML authenticator serves as the IdP. In addition to verifying the user and device identity with the client certificate, the user is also authorized based on user credentials to establish a trust context before granting access to the protected resource. The user group returned from the SAML assertion is overridden by the group returned from querying the LDAP server directly. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/739647e176bda9fa9f81509b0913a2b27e858c52bf217164d89c4d3c57cfe144.jpg)


This example assumes that the FortiGate EMS fabric connector is already successfully connected. 

# To configure the access proxy VIP:

```txt
config firewallvip edit"ZTNA_server01" set type access-proxy setextip172.18.62.32 setextinf"any" set server-type https setexport 7831 setssl-certificate "Fortinet_SSL" next   
end 
```

# To configure access proxy server mappings:

```txt
config firewallaccess-proxy edit"ZTNA_server01" setvip"ZTNA_server01" config api-gateway edit 1 set service https config realservers edit 1 set ip 172.18.62.25 set port 443 next end next end next 
```

# To configure a SAML server:

```txt
config user saml  
edit "saml_ztna"  
set cert "Fortinet_CA_SSL"  
set entity-id "https://fgt9.myqalab.local:7831/samlap"  
set single-sign-on-uri "https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/login/"  
set single-login-uri "https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/login/"  
set idp-entity-id "http://MYQALAB.LOCAL/adfs/services/trust"  
set idp-single-sign-on-uri "https://myqalab.local/adfs/ls"  
set idp-single-login-uri "https://myqalab.local/adfs/ls"  
set idp-cert "REMOTE_Cert_4"  
set digest-method sha256  
set adfs-claim enable  
set user-claim-type upn  
set group-claim-type group-sid  
next  
end 
```

# To map the SAML server into an access proxy configuration:

```txt
config firewallaccess-proxy edit"ZTNA_server01" config api-gateway edit3 set service samlsp set saml-server "saml_ztna" next end next end 
```


To configure an LDAP server and an LDAP server group to verify user groups:


```txt
config user ldap edit "ldap-10.1.100.198" set server "10.1.100.198" set cnid "cn" set dn "dc=myqalab,dc=local" set type regular set username "cn=fosqa1,cn=users,dc=myqalab,dc=local" set password \*\*\*\*\*\*\* set group-search-base "dc=myqalab,dc=local" next end 
```

```txt
config user group edit "ldap-group-saml" set member "ldap-10.1.100.198" next end 
```


To configure the authentication rule and scheme to match the new SAML server:


```txt
config authentication rule  
edit "saml_ztna"  
set srcintf "port10"  
set srcaddr "all"  
set ip-based disable  
set active-auth-method "saml_ztna"  
set web-auth-robot enable  
next  
end 
```

```ruby
config authentication scheme
edit "saml_ztna"
set method saml
set saml-server "saml_ztna"
set saml-timeout 30
set user-database "ldap-10.1.100.198"
next
end 
```


To enable user group authentication in an access-proxy type firewall proxy-policy:


```txt
config firewall proxy-policy edit6 setname"ZTNA_remote" setproxyaccess-proxy setaccess-proxy"ZTNA_server01" setsrcintf"any" setsrcaddr"all" 
```

```txt
set dstaddr "all"  
set action accept  
set schedule "always"  
set groups "ldap-group-saml"  
set utm-status enable  
set ssl-ssh-profile "certificate-inspection"  
next  
end 
```

# Testing the connection

# To test the connection:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/ee4e4f411fd85a8703ae0dbca2e4700293e324166f2a393c387892f006f4e6ed.jpg)


It is not necessary to configure a ZTNA Destination on the FortiClient for the HTTPS access proxy use case. In fact, configuring a ZTNA Destination rule for the website may interfere with its operation. 

1. On a client PC, try to access the webpage through the HTTPS access proxy. For example, go to http://172.18.62.32:7831 in a browser. 

2. The client PC is prompted for a client certificate. After the certificate is validated, you are redirected to a SAML log in portal. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/476aa1053fd0cb39692c1707da16eb41d9bba53f0bf281f1fabe2b17798adf9d.jpg)


3. Enter your user credentials. The SAML server authenticates and sends a SAML assertion response message to the FortiGate. 

4. The FortiGate queries the LDAP server for the user group, and then verifies the user group against the groups or groups defined in the proxy policy. 

5. The user is proxied to the webpage on the real web server. 

# Logs and debugs

Use the following command to check the user information after the user has been authenticated: 

```txt
diagnose wad user list   
ID:7,VDOM:vdom1,IPv4:10.1.100.143   
user name test1@MYQALAB.local   
worker 0   
duration :124   
auth_type Session   
auth_method :SAML   
pol_id :6   
g_id :13   
user_based :0   
expire :no   
LAN: bytes_in=25953 bytes_out=14158   
WAN: bytes_in=8828 bytes_out=6830 
```

# Event log:

```txt
1: date=2021-03-24 time=19:02:21 eventtime=1616637742066893182 tz=-0700" logid="0102043025"
type="event" subtype="user" level="notice" vd="vdom1" logdesc="Explicit proxy authentication"
successful" srcip=10.1.100.143 dstip=172.18.62.32 authid="saml" user="test1@MYQALAB.local"
group="N/A" authproto="HTTP(10.1.100.143)" action="authentication" status="success"
reason="Authentication succeeded" msg="User test1@MYQALAB.local succeeded in authentication" 
```

# Traffic log:

```txt
1: date=2021-03-24 time=19:09:06 eventtime=1616638146541253587 tz=-0700" logid="000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.143 srcport=58084
srcintf="port10" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.18.62.25 dstport=443 dstintf="vdom1" dstintfrole="undefined" sessionid=8028
service="HTTPS" wanoptapertype="web-proxy" proto=6 action="accept" policyid=6 policytype="proxy-policy" poluuid="8dcef762-8d0b-51eb-82bf-bfbee59b89f2" duration=8 user="test1@MYQALAB.local"
group="ldap-group-saml" authserver="ldap-10.1.100.198" wanin=10268 rcvdbyte=10268 wanout=6723
lanin=7873 sentbyte=7873 lanout=10555 appcat="unscanned" 
```

# ZTNA application gateway with SAML and MFA using FortiAuthenticator example

ZTNA application gateway supports device verification using device certificates that are issued by EMS. To authenticate users, administrators can use either basic or SAML authentication. An advantage of SAML authentication is that multi-factor authentication (MFA) can be provided by the SAML Identity Provider (IdP). 

In these examples, a FortiAuthenticator is used as the IdP, and MFA is applied to user authentication for remote users accessing the web, RDP, and SSH resources over the ZTNA application gateway. It is assumed that the FortiGate EMS fabric connector has already been successfully connected. 

l Configuring FortiAuthenticator on page 1608 

l Configuring the FortiGate SAML settings on page 1612 

l Example 1 - Applying SAML and MFA to ZTNA HTTPS access proxy on page 1617 

l Example 2 - Applying SAML and MFA to a ZTNA TCP forwarding access proxy for RDP connections on page 1620 

l Example 3 - Applying SAML and MFA to a ZTNA SSH access proxy on page 1622 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/216d5b1831efb2b851e6e736acfeecdd93480021213432d3d634422e67c32b6d.jpg)


# DNS resolutions:

l webserver.ztnademo.com:9443 -> 10.0.3.10:9443 

l fac.ztnademo.com -> 10.0.3.7 

The FortiAuthenticator (FAC) integrates with Active Directory (AD) on the Windows Domain Controller, which is also acting as the EMS server. Users are synchronized from the AD to the FAC, and remote users are configured with token-based authentication. SAML authentication is configured on the FortiGate, pointing to the FAC as the SAML IdP. The SAML server is applied to the ZTNA application gateway authentication scheme and rule, to provide the foundation for applying user authentication on individual ZTNA policies. 

# Configuring FortiAuthenticator

First configure FortiAuthenticator to synchronize users from AD using LDAP, apply MFA to individual remote users, and be the IdP. 

# To create a remote authentication server pointing to the Windows AD:

1. Go to Authentication $>$ Remote Auth. Servers $>$ LDAP and click Create New. 

2. Configure the following: 

<table><tr><td>Name</td><td>FortiAD</td></tr><tr><td>Primary server name / IP</td><td>10.88.0.1</td></tr><tr><td>Port</td><td>389 (or another port if using LDAPS)</td></tr><tr><td>Based distinguished name</td><td>DC=fortiad,DC=info</td></tr><tr><td>Bind type</td><td>Regular</td></tr><tr><td>Username</td><td>&lt;user account used for LDAP bind&gt;</td></tr><tr><td>Password</td><td>&lt;password of user&gt;</td></tr><tr><td>Server Type</td><td>Microsoft Active Directory</td></tr><tr><td>User object class</td><td>person (default)</td></tr><tr><td>Username attribute</td><td>sAMAccountName (default)</td></tr><tr><td>Group object class</td><td>group (default)</td></tr><tr><td>Obtain group membership from</td><td>User attribute</td></tr><tr><td>Group membership attribute</td><td>memberOf (default)</td></tr><tr><td>Secure connection</td><td>Enable if using LDAP or STARTTLS</td></tr></table>

3. Click OK. 

4. Edit the FortiAD entry. 

5. At the bottom, click Import users. 

<table><tr><td colspan="4">Edit LDAP Server</td></tr><tr><td>Name:</td><td>FortiAD</td><td></td><td></td></tr><tr><td>Primary server name/IP:</td><td>10.88.0.1</td><td>Port:</td><td>389</td></tr><tr><td></td><td>Use Zero Trust tunnel [Please Select]✓</td><td></td><td></td></tr><tr><td colspan="4">Use secondary server</td></tr><tr><td>Base distinguished name:</td><td>DC=fortiAd.DC=info</td><td></td><td>Browse</td></tr><tr><td>Bind type:</td><td>Simple Regular</td><td></td><td></td></tr><tr><td>Username:</td><td>fadmin@fortiAd.info</td><td>Password:</td><td></td></tr><tr><td>Server type:</td><td>Microsoft Active Directory</td><td>OpenLDAP/GSuite</td><td>Novell eDirectory/Others Apply template</td></tr><tr><td colspan="4">Add supported domain names (used only if this is not a Windows Active Directory server)</td></tr><tr><td colspan="4">Query Elements</td></tr><tr><td>User object class:</td><td>person</td><td></td><td></td></tr><tr><td>Username attribute:</td><td>SAMAccountName</td><td></td><td></td></tr><tr><td>Group object class:</td><td>group</td><td></td><td></td></tr><tr><td>Obtain group memberships from:</td><td>User attribute</td><td>Group attribute</td><td></td></tr><tr><td>Group membership attribute:</td><td>memberOf</td><td></td><td></td></tr><tr><td colspan="4">Force use of administrator account for group membership lookups</td></tr><tr><td colspan="4">Secure Connection</td></tr><tr><td colspan="4">Enable</td></tr><tr><td colspan="4">Windows Active Directory Domain Authentication</td></tr><tr><td colspan="4">Enable</td></tr><tr><td></td><td></td><td>Import users</td><td>OK Cancel</td></tr></table>

6. On the Import Remote LDAP User screen, configure the following settings: 

a. For Remote LDAP Server, select FortiAD. 

b. For Action, select Import users. 

i. Click Go. 

ii. Select the users to import. 

iii. Click OK. 

The screen displays the users that are imported. 

<table><tr><td>Import</td><td>Export Users</td><td>Delete</td><td>Re-Enable</td><td></td><td></td><td></td><td></td></tr><tr><td>□</td><td>Username</td><td>Remote LDAP Server</td><td>Admin</td><td>Status</td><td>Token</td><td colspan="2">Token Requested</td></tr><tr><td>□</td><td>Ihansen</td><td>FortiAD (10.88.0.1)</td><td>⊗</td><td>⊗</td><td></td><td colspan="2">⊗</td></tr><tr><td>□</td><td>rkilombo</td><td>FortiAD (10.88.0.1)</td><td>⊗</td><td>⊗</td><td></td><td colspan="2">⊗</td></tr><tr><td>□</td><td>tsmith</td><td>FortiAD (10.88.0.1)</td><td>⊗</td><td>⊗</td><td>Email (tsmi...</td><td colspan="2">⊗</td></tr></table>

For more details, see LDAP in the FortiAuthenticator Administration Guide. 

# To configure a remote LDAP user to use MFA:

1. Go to Authentication $>$ User Management $>$ Remote Users, and edit a user. 

2. Enable One-Time Password (OTP) authentication. 

a. Set Deliver token codes from. 

b. Set Deliver token by. 

For this example, select FortiToken $>$ Mobile, select the Token from the drop-down list, and set the Activation delivery method to email. 

3. In the User Information section, add the email address that will be used for the FortiToken activation. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7611a67de38972f748aefa3c6088b379d78ac896f388717945f4f3e3ff701541.jpg)


4. Click OK. 

An activation email is sent to the user that they can use to install the token to their FortiToken Mobile app. 

For more details, see Remote users in the FortiAuthenticator Administration Guide. 

# To configure SAML IdP:

1. Go to Authentication $>$ SAML IdP $>$ General and enable Enable SAML Identity Provider portal. 

2. The Server address is the device FQDN or IP address (configured in the System Information widget at System $>$ Dashboard $>$ Status). In this example, it is fac.ztnademo.com. 

3. Set Username input format to username@realm. 

4. Click Add a realm in the Realms table: 

a. Set Realm to the just created LDAP realm (FortiAD). 

b. Optionally, enable Filter and select the required users groups. In this example, Sales is configured. 

5. Set Default IdP certificate to the certificate that will be used in the HTTPS connection to the IdP portal. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/52d94df83ca29ce56eb6b50a83df9da75979035602854bf7c30d1849635c3f66.jpg)


6. Click OK. 

7. Go to Authentication $>$ SAML IdP > Service Providers, and click Create New to create a service provider (SP) for the FortiGate SP. 

8. Configure the following, which must match what will be configured on the FortiGate: 

<table><tr><td>SP name</td><td>saml-service-provider</td></tr><tr><td>IdP prefix</td><td>ztna</td></tr><tr><td>Server certificate</td><td>Use default setting in SAML IdP &gt; General page.</td></tr><tr><td>SP entity ID</td><td>http://webserver.ztnademo.com:9443/remote/saml/metadata/</td></tr><tr><td>SP ACS (login) URL</td><td>https://webserver.ztnademo.com:9443/remote/saml/login</td></tr><tr><td>SP SLS (logout) URL</td><td>https://webserver.ztnademo.com:9443/remote/saml/loginout</td></tr><tr><td>Participate in single logout</td><td>Enable</td></tr></table>

Where the SP entity ID, SP ACS (login) URL, and SP SLS (logout) URL break down as follows: 

l webserver.ztnademo.com - The FQDN that resolves to the FortiGate SP. 

l 9443 - The port that is used to map to the FortiGate's SAML SP service. 

l /remote/saml - The custom, user defined fields. 

l /metadata, /login, and /logout - The standard convention used to identify the SP entity, log in portal, and log out portal. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/2fc47c9329213c254251ee8afdfde6d10a447e185d2e9806d59c657974db65fe.jpg)


9. Click OK. 

10. Edit the just created SP object and, under Assertion Attribute, click Add Assertion Attribute. 

11. Set SAML attribute to the username and set User attribute to Username, then click OK. 

12. Click OK. 

For more details, see Configuring SAML settings in the SAML Interoperability Guide. 

# Configuring the FortiGate SAML settings

On FortiGate, a SAML user is used to define the SAML SP and IdP settings. This user is then applied to the ZTNA proxy using an authentication scheme, rule, and settings. A ZTNA server is then created to allow access to the SAML SP server so that end users can reach the FortiGate SP's captive portal. The SAML user must then be added to a ZTNA policy to trigger authentication when accessing the ZTNA application gateway. 

# To create a new SAML user/server from the GUI:

1. On the FortiGate, go to User & Authentication $>$ Single Sign-On. 

2. Click Create New. 

3. Set Name to ZTNA-FAC-SAML. 

4. Set Address to webserver.ztnademo.com:9443. 

The Entity ID, Assertion consumer service URL and Single logout service URL will be updated. These should be the same URLs you inputted into FAC. 

5. Enable Certificate, then select the certificate used for the client. 

In this example, the ztna-wildcard certificate is a local certificate that is used to sign SAML messages that are exchanged between the client and the FortiGate SP. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/6b37404ca4ce4887876c1c0332cc2839da336ef79b85297893b0d4e4750babd8.jpg)


6. Use the settings from the Identity Provider to fill the custom Identity Provider Details. In this example, we select Fortinet Product, and fill in the fields as follows: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5f56687d9192741a06f0d038395b38d3615238905ae1b50d64d9ba5b30413b1e.jpg)


l Where the REMOTE_Cert_1 certificate is a remote certificate that is used to identify the IdP; in this example, fac.ztnademo.com. 

7. Set Attribute used to identify users to username. Attributes to identify users and groups are case sensitive. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9b60ddd9bee094eb8083e5fbbc8163b5a56a1888292727aa0b4b2f54e5b70b36.jpg)


8. Click Submit to save the settings. 

# To create a new SAML user/server from the CLI:

```txt
config user saml  
edit "ZTNA-FAC-SAML"  
set cert "ztna-wildcard"  
set entity-id "http://webserver.ztndemo.com:9443/remote/saml/metadata/"  
set single-sign-on-uri "https://webserver.ztndemo.com:9443/remote/saml/login"  
set single-login-uri "https://webserver.ztndemo.com:9443/remote/saml/login"  
set idp-entity-id "http://fac.ztndemo.com/saml-ldap/ztna/metadata/"  
set idp-single-sign-on-uri "https://fac.ztndemo.com/saml-ldap/ztna/login/"  
set idp-single-login-uri "https://fac.ztndemo.com/saml-ldap/ztna/login/"  
set idp-cert "REMOTE_Cert_1"  
set user-name "username"  
set digest-method sha1  
next  
end 
```

# To create a user group for the SAML user object:

1. Under User & Authentication $>$ User Groups, click Create New. 

2. Set Name to ztna-saml-users. 

3. Under Remote Groups, click Add. 

4. For Remote Server, select ZTNA-FAC-SAML. 

5. Click OK. 

6. Click OK again to save. 

# To apply the SAML server to proxy authentication from the GUI:

1. Go to Policy & Objects $>$ Authentication. 

2. Go to the Authentication Schemes tab and click Create New. 

3. Set the name to ZTNA-SAML-scheme. 

4. Set Method to SAML. 

5. Set SAML SSO server to ZTNA-FAC-SAML. 

6. Click OK. 

7. Go to Policy & Objects $>$ Authentication. 

8. Click Create New. 

9. Set the Name to ZTNA-SAML-rule. 

10. Set Source Address to all. 

11. Set Incoming interface to port3. 

12. Set Protocol to HTTP. 

13. Enable Authentication Scheme and select ZTNA-SAML-scheme. 

14. Set IP-based Authentication to Disable. 

15. Click OK. 

# To apply the SAML server to proxy authentication from the CLI:

```batch
config authentication scheme edit "ZTNA-SAML-scheme" set method saml set saml-server "ZTNA-FAC-SAML" next   
end   
config authentication rule edit "ZTNA-SAML-rule" set srcintf "port3" set srcaddr "all" set ip-based disable set active-auth-method "ZTNA-SAML-scheme" set web-auth-robot enable next   
end 
```

Assign an active authentication scheme and captive portal to serve the log in page for the SAML requests. 

# To configure the active authentication scheme and captive portal from the GUI:

1. Go to User & Authentication $>$ Authentication Settings. 

2. Enable Authentication scheme. 

3. Select ZTNA-SAML-scheme. 

4. Set Captive portal type to FQDN. 

5. Enable Captive portal. 

6. Select the firewall address webserver.ztnademo.com. If this has not be created, create this firewall address. 

7. Click Apply to save. 

# To configure the active authentication scheme and captive portal from the CLI:

```ruby
config firewalladdress edit"webserver.ztndemo.com" set type fqdn set fqdn "webserver.ztndemo.com" next   
end   
configauthentication setting set active-auth-scheme"ZTNA-SAML-scheme" set captive-portal"webserver.ztndemo.com"   
end 
```

# To configure a ZTNA application gateway to allow SAML authentication requests to the SP:

1. Configure the ZTNA server: 

a. Go to Policy & Objects $>$ ZTNA, select the ZTNA Server tab, and click Create New. 

b. Configure the following: 

<table><tr><td>Name</td><td>ZTNA-access</td></tr><tr><td>Interface</td><td>Any</td></tr><tr><td>IP address</td><td>10.0.3.10</td></tr><tr><td>Port</td><td>9443</td></tr><tr><td>SAML</td><td>Enabled</td></tr><tr><td>SAML SSO server</td><td>ZTNA-FAC-SAML</td></tr><tr><td>Default certificate</td><td>ztna-wildcard</td></tr></table>


c. Click OK. 



2. Define the full ZTNA policy to allow access to the ZTNA server: 



a. Go to Policy & Objects $>$ Proxy policy and click Create New. 



b. Configure the following: 


<table><tr><td>Name</td><td>ZTNA-Rule</td></tr><tr><td>Type</td><td>ZTNA</td></tr><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Source (Address)</td><td>all</td></tr><tr><td>Source (User)</td><td>ztna-saml-users</td></tr><tr><td>Destination</td><td>all</td></tr><tr><td>ZTNA Server</td><td>ZTNA-access</td></tr><tr><td>Action</td><td>Accept</td></tr><tr><td>Log Allowed Traffic</td><td>All Sessions</td></tr></table>


c. Click OK. 


# To configure a VIP and a firewall policy to forward IdP authentication traffic to the FortiAuthenticator:

Remote clients connect to the FortiAuthenticator IdP behind the FortiGate using a VIP. In this example, users connect to the FQDN fac.ztnademo.com that resolves to the VIP's external IP address. 

1. Configure the VIP to forward traffic to the FortiAuthenticator: 

a. Go to Policy & Objects $>$ Virtual IPs and navigate to the Virtual IP tab. 

b. Click Create new . 

c. Configure the following: 

<table><tr><td>Name</td><td>FAC-VIP</td></tr><tr><td>Interface</td><td>Any</td></tr><tr><td>External IP address/range</td><td>10.0.3.7</td></tr><tr><td>Map to &gt; IPv4 address/range</td><td>10.88.0.7</td></tr><tr><td>Port Forwarding</td><td>Enabled</td></tr><tr><td>Protocol</td><td>TCP</td></tr><tr><td>External service port</td><td>443</td></tr><tr><td>Map to IPv4 port</td><td>443</td></tr></table>

d. Click OK. 

2. Configure a firewall policy to allow VIP: 

a. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

b. Configure the following: 

<table><tr><td>Name</td><td>WAN_to_FAC</td></tr><tr><td>Schedule</td><td>Always</td></tr><tr><td>Action</td><td>Accept</td></tr><tr><td>Type</td><td>Standard</td></tr><tr><td>Incoming Interface</td><td>port3</td></tr><tr><td>Outgoing Interface</td><td>port2</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>ZTNA server</td><td>FAC-VIP</td></tr><tr><td>Service</td><td>HTTP. HTTPS</td></tr><tr><td>NAT</td><td>disabled</td></tr></table>

c. Click OK. 

# Example 1 - Applying SAML and MFA to ZTNA HTTPS access proxy

In this HTTPS access proxy example, two real servers are implemented with round robin load balancing performed between them. The HTTPS access proxy is configured on the same ZTNA server as was configured in the authentication step. The same ZTNA rule and firewall policy also apply. 

# To configure the ZTNA server for HTTPS access proxy with load balancing:

1. Go to Policy & Objects $>$ ZTNA and select the ZTNA Server tab. 

2. Edit the ZTNA-access server. 

3. In the Service/server mapping table, click Create New: 

a. Set Service to HTTPS. 

b. Set Virtual Host to Any Host. 

c. In the Server section, select IP: 

i. Set IP address to 10.88.0.3. 

ii. Set Port to 9443. 

iii. Click OK. 

4. Click OK. 

5. Use the CLI to configure the second server with IP 10.88.0.4. 

```txt
config firewallaccess-proxy edit"ZTNA-access" config api-gateway edit1 config realservers edit0 setip 10.88.0.4 set port <real server2port> next end next end next 
```

6. In the GUI, edit the ZTNA-access server and verify the server mapping. 

a. In the Service/server mapping table, edit the entry. The Load balancing option is visible, and additional real servers can be added by clicking Create new. 

b. Click Cancel. 

# Testing and verification:

From the remote endpoint, user Tom Smith attempts to connect to the web server over ZTNA: 

1. On the remote Windows computer, open FortiClient and register to the EMS server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/258be2ae14f938edec0281b15c3004674627ef29ff60bebefa74cdc53a78a3d4.jpg)


It is not necessary to configure a ZTNA Destination on the FortiClient for the HTTPS access proxy use case. In fact, configuring a ZTNA Destination rule for the website may interfere with its operation. 

2. Open a browser and attempt to connect to the web server at https://webserver.ztnademo.com:9443. 

3. Device authentication prompts the user for their device certificate. Select the certificate issued by EMS and click OK. 

4. FortiGate receives the SAML request and redirects the user to the IdP login screen. Enter the username and password for Tom Smith and click Login. 

5. A second prompt opens asking for the Token Code. Enter the code then click Verify. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/33dbfd816701297bf70de541936f375eea36bc3e7ea3993867149b44622fa1fa.jpg)



Not tsmith?Sign in asa differentuser


6. The FortiAuthenticator IdP verifies the login, then sends the SAML assertion back to the user. 

7. The browser redirects the assertion to the FortiGate SP, which decides if the user is allowed access. 

8. On a successful log in, FortiGate redirects the user to the web page that they are trying to access. 

# Logs and debugs:

On the FortiGate, a successful connection can be seen in Log & Report $>$ Forward Traffic log, or by using the CLI: 

```ini
# execute log filter category 0
# execute log filter field subtype srcip
# execute log display
...
2: date=2023-05-09 time=00:47:56 eventtime=1683618475812847145 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=17201
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.4
dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=141588 service="tcp/9443"
proxyapptype="http" proto=6 action="accept" policyid=1 policytype="proxy-policy" policyname="ZTNA-Rule" duration=83 user="tsmith" group="ztna-saml-users" authserver="ZTNA-FAC-SAML" gatewayid=1
realserverid=2 vip="ZTNA-access" accessproxy="ZTNA-access" clientdevicemanageable="manageable"
wanin=316227 rcvdbyte=316227 wanout=6477 lanin=14843 sentbyte=14843 lanout=315122
appcat="unscanned"
...
8: date=2023-05-09 time=00:46:09 eventtime=1683618369392379538 tz=-0700" logid="000500024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=17177
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=141526 service="tcp/9443"
proxyapptype="http" proto=6 action="accept" policyid=1 policytype="proxy-policy"
poluuid="08a04362-ee38-51ed-77fa-737e2656f04a" policymname="ZTNA-Rule" duration=63 user="tsmith"
group="ztna-saml-users" authserver="ZTNA-FAC-SAML" gatewayid=1 realserverid=1 vip="ZTNA-access"
accessproxy="ZTNA-access" clientdevicemanageable="manageable" wanin=313997 rcvdbyte=313997
wanout=4894 lanin=14676 sentbyte=14676 lanout=314865 appcat="unscanned"
...
10: date=2023-05-09 time=00:45:26 eventtime=1683618326285366024 tz=-0700" logid="000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.3.2 srcport=17181
srcintf="port3" srcintfrole="wan" dstip=10.0.3.7 dstport=443 dstintf="port2" dstintfrole="dmz"
srccountry="Reserved" dstcountry="Reserved" sessionid=141539 proto=6 action="client-rst"
policyid=6 policytype="policy" poluuid="2e840d4e-1184-51ec-63b9-9b805a8b7344" policymname="WAN_to_FAC"
service="HTTPS" trandisp="dnat" tranip=10.88.0.7 transport=443 duration=10 sentbyte=3449
rcvdbyte=4372 sentpkt=13 rcvdpkt=13 appcat="unscanned" 
```

Log number ten shows that authentication first passes through the WAN_to_FAC policy. Log numbers two and eight show the traffic allowed through the ZTNA proxy-policy over two successive sessions. Note that they have different destination IP addresses (dstip), indicating that ZTNA was performing server load balancing. 

Use the following command to show if the FortiGate's WAD process has an active record of the SAML user login: 

```txt
diagnose wad user list   
ID:8,VDOM:root,IPv4:10.0.3.2 user name : tsmith worker : 1 duration : 332 
```

```txt
auth_type : Session  
auth_method : SAML  
pol_id : 1  
g_id : 4  
user_based : 0  
expire : 390  
LAN:  
    bytes_in=29519 bytes_out=629987  
WAN:  
    bytes_in=958636 bytes_out=19201 
```

# Example 2 - Applying SAML and MFA to a ZTNA TCP forwarding access proxy for RDP connections

In this TCP forwarding access proxy example, RDP connections are allowed to be forwarded to the Windows/EMS server. Traffic to TCP/3389 is allowed through the ZTNA proxy. 

# To configure the ZTNA server for TCP forwarding on TCP/3389:

1. Create a firewall address for the Windows/EMS server: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Configure the following: 

```txt
Name winserver Interface any Type Subnet IP/Netmask 10.88.0.1/32 
```

d. Click OK. 

2. Go to Policy & Objects $>$ ZTNA and select the ZTNA Server tab. 

3. Edit the ZTNA-access server. 

4. In the Service/server mapping table, click Create New: 

a. Set Service to TCP Forwarding. 

b. In the Server section, set Address to winserver. 

c. Set Ports to 3389. 

d. Click OK. 

5. Click OK. 

# Testing and verification:

On the remote endpoint, manually configure a ZTNA destination to forward RDP traffic to the ZTNA application gateway. The rules can also be pushed from the EMS server; for details see Provisioning ZTNA TCP forwarding rules via EMS. 

Configure the ZTNA Destination: 

1. On the remote Windows computer, open FortiClient. 

2. Register to the EMS server. 

3. On the ZTNA Destination tab, click Add Destination to add a TCP forwarding rule. 

4. Configure the following: 

<table><tr><td>Rule Name</td><td>RDP-server</td></tr><tr><td>Destination Host</td><td>10.88.0.1:3389</td></tr><tr><td>Proxy Gateway</td><td>10.0.3.10:9443</td></tr><tr><td>Mode</td><td>Transparent</td></tr><tr><td>Encryption</td><td>Disabled Encryption can be enabled or disabled. When it is disabled, the client to access proxy connection is not encrypted in HTTPS. Because RDP is encrypted by default, disabling Encryption does not reduce security.</td></tr></table>

5. Click Create. 

Connect over RDP: 

1. On the remote PC, open a new RDP connection. 

2. Enter the IP address 10.88.0.1. By default, RDP session use port 3389. 

When the connection to the ZTNA application gateway is established, FortiGate will redirect the SAML login request to the FortiAuthenticator IdP. 

A FortiClient prompt will open with the FortiAuthenticator login screen. 

3. Enter the username and password then click Login. 

4. A second prompt opens asking for the Token Code. Enter the code from your FortiToken app, then click Verify. 

5. FortiAuthenticator verifies the token code, determines if the login is successful, then sends the SAML assertion back to the client. 

6. The client redirects the response back to the FortiGate SP. 

7. If the log in was successful, the user can now log on to the RDP session. 

# Logs and debugs:

On the FortiGate, a successful connection can be seen in Log & Report $>$ Forward Traffic log, or by using the CLI: 

```txt
execute log filter category 0 # execute log filter field srcip 10.0.3.2 # execute log display ... 8: date=2023-05-09 time=01:14:34 eventtime=1683620074907124357 tz=-0700" logid="0005000024" type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=17556 srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1 dstport=3389 dstintf="port2" dstintfrole="dmz" sessionid=142359 service="RDP" proxyapertype="http" proto=6 action="accept" policyid=1 policytype="proxy-policy" poluuid="08a04362-ee38-51ed-77fa-737e2656f04a" policyname="ZTNA-Rule" duration=85 user="smith" group="ztna-saml-users" gatewayid=3 rip="ZTNA-access" accessproxy="ZTNA-access" clientdevicemanageable="manageable" wanin=0 rcvbyte=0 wanout=0 lanin=3639 sentbyte=3639 lanout=3797 appcat="unscanned" 
```

```ini
9: date=2023-05-09 time=01:14:16 eventtime=1683620056835075857 tz=-0700" logid="000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.3.2 srcport=17571
srcintf="port3" srcintfrole="wan" dstip=10.0.3.7 dstport=443 dstintf="port2" dstintfrole="dmz"
srccountry="Reserved" dstcountry="Reserved" sessionid=142389 proto=6 action="client-rst"
policyid=6 policytype="policy" poluuid="2e840d4e-1184-51ec-63b9-9b805a8b7344" policymname="WAN_to_FAC" service="HTTPS" trandisp="dnat" tranip=10.88.0.7 tranport=443 duration=10 sentbyte=3368
rcvbyte=4376 sentpkt=13 rcvdpkt=13 appcat="unscanned" 
```

Use the following command to show if the FortiGate's WAD process has an active record of the SAML user login: 

```txt
diagnose wad user list   
ID:9,VDOM:root,IPv4:10.0.3.2 user name : tsmith worker : 1 duration : 164 auth_type : Session auth_method :SAML pol_id : 1 g_id : 4 user_based : 0 expire : no LAN: bytes_in=80950 bytes_out=233010 WAN: bytes_in=219973 bytes_out=58315 
```

# Example 3 - Applying SAML and MFA to a ZTNA SSH access proxy

In this SSH access proxy example, SSH connections can be forwarded to the FortiAnalyzer (10.88.0.2). 

# To configure the ZTNA server for SSH access proxy:

1. Create a firewall address for the web server: 

a. Go to Policy & Objects $>$ Addresses and select Address. 

b. Click Create new. 

c. Configure the following: 

<table><tr><td>Name</td><td>FAZ</td></tr><tr><td>Interface</td><td>any</td></tr><tr><td>Type</td><td>Subnet</td></tr><tr><td>IP/Netmask</td><td>10.88.0.2/32</td></tr></table>

d. Click OK. 

2. Go to Policy & Objects $>$ ZTNA and select the ZTNA Server tab. 

3. Edit the ZTNA-access server. 

4. In the Service/server mapping table, edit the TCP Forwarding entry: 

a. In the Servers table click Create New: 

i. Set Address to FAZ. 

ii. Set Ports to 22. 

iii. Optionally, enable Additional SSH Options to configure other SSH options as needed. 

iv. Click OK. 

b. Click OK. 

5. Click OK. 

# Testing and verification:

On the remote endpoint, manually configure ZTNA destination to forward SSH traffic to the ZTNA access proxy. The destination can also be pushed from the EMS server; for details see Provisioning ZTNA TCP forwarding rules via EMS. 

Configure the ZTNA Destination: 

1. On the remote Windows computer, open FortiClient. 

2. Register to the EMS server. 

3. On the ZTNA Destination tab, click Add Destination to add a TCP forwarding rule. 

4. Configure the following: 

<table><tr><td>Rule Name</td><td>SSH-FAZ</td></tr><tr><td>Destination Host</td><td>10.88.0.2:22</td></tr><tr><td>Proxy Gateway</td><td>10.0.3.10:9443</td></tr><tr><td>Mode</td><td>Transparent</td></tr><tr><td>Encryption</td><td>Disabled</td></tr></table>

5. Click Create. 

Connect over SSH: 

1. On the remote PC, open a new SSH connection. 

2. Enter the host admin@10.88.0.2 on port 22. 

When the connection to the ZTNA application is established, FortiGate will redirect the SAML login request to the FortiAuthenticator IdP. 

A FortiClient prompt will open with the FortiAuthenticator login screen. 

3. Enter the username and password then click Login. 

4. A second prompt opens asking for the Token Code. Enter the code from your FortiToken app, then click Verify. 

5. FortiAuthenticator verifies the token code, determines if the login is successful, then sends the SAML assertion back to the client. 

6. The client redirects the response back to the FortiGate SP. 

7. If the log in was successful, the user can now log on to the SSH session. 

# Logs and debugs:

On the FortiGate, a successful connection can be seen in Log & Report $>$ Forward Traffic log, or by using the CLI: 

```ini
# execute log filter category 0
# execute log filter field srcip 10.0.3.2
# execute log display
...
5: date=2023-05-09 time=10:06:04 eventtime=1683651963820802005 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=22536
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.2
dstport=22 dstintf="port2" dstintfrole="dmz" sessionid=151696 service="SSH" proxyapptype="http"
proto=6 action="accept" policyid=1 policytype="proxy-policy" policyname="ZTNA-Rule" duration=9
user="tsmith" group="ztna-saml-users" gatewayid=3 vip="ZTNA-access" accessproxy="ZTNA-access"
clientdevicemanageable="manageable" wanin=2981 rcvbyte=2981 wanout=2753 lanin=4663 sentbyte=4663
lanout=5247 appcat="unscanned" 
```

Use the following command to show if the FortiGate's WAD process has an active record of the SAML user login: 

```txt
# diagnose wad user list  
ID: 10, VDOM: root, IPv4: 10.0.3.2  
user name : tsmith  
worker : 1  
duration : 387  
auth_type : Session  
auth_method : SAML  
pol_id : 1  
g_id : 4  
user_based : 0  
expire : no  
LAN:  
    bytes_in=23261 bytes_out=14024  
WAN:  
    bytes_in=3242 bytes_out=2541 
```

# Secure LDAP connection from FortiAuthenticator with zero trust tunnel example

When an on-premise Active Directory or LDAP server must be accessed remotely, a secure connection is important. LDAP without security should not be exposed on the internet, as user information and passwords are transferred in plain text. 

This example describes how to configure a secure LDAP connection from a remote FortiAuthenticator to an on-premise AD server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/874d3623a831581f8e20cf7280c4b5f1f24a53a48aec3e10908aea463513edd4.jpg)


The on-premise FortiGate acts as a ZTNA application gateway to allow the FortiAuthenticator access to the AD using a TCP forwarding access proxy. Traditionally, this requires endpoints to have FortiClient installed with ZTNA destinations configured in order to connect and authenticate with a client certificate. In this scenario, the FortiAuthenticator will operate a local certificate authority, which generates a client certificate for the connection. The local root CA certificate is exported and installed on the FortiGate in order to authenticate and trust the client connection. This replaces the need for a FortiClient EMS server to manage the client certificate and act as the certificate authority. 

For detailed configuration steps, see Setting up a zero trust tunnel on the FortiAuthenticator page. 

# ZTNA IP MAC based access control example

In this example, firewall policies are configured that use security posture tags to control access between on-net devices and an internal web server. This mode does not require the use of the access proxy, and only uses security posture tags for access control. Traffic is passed when the FortiClient endpoint meets two conditions. 

1. It is tagged with the Domain-Users security posture tag, identifying the device as logged on to the Domain. 

2. It has the High importance classification tag indicating the device is High importance and low risk. 

Traffic is denied when the FortiClient endpoint is tagged with Malicious-File-Detected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/94e11e69fb014f1a9d978f3ece245f5b0a5fc7f6986178f65de66d2218e97030.jpg)


This example assumes that the FortiGate EMS fabric connector is already successfully connected. 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/efffced110aab001d67151475d7a58de0695b124416bdfd3fc6b26b36b43429f.jpg)


To configure ZTNA in the GUI, go to System $>$ Feature Visibility and enable Zero Trust Network Access. 

# To configure Zero Trust tagging rules on the FortiClient EMS:

1. Log in to the FortiClient EMS. 

2. Go to Zero Trust Tags $>$ Zero Trust Tagging Rules, and click Add. 

3. In the Name field, enter Malicious-File-Detected. 

4. In the Tag Endpoint As dropdown list, select Malicious-File-Detected. 

5. Click Add Rule then configure the rule: 

a. For OS, select Windows. 

b. From the Rule Type dropdown list, select File and click the $^ +$ button. 

c. Enter a file name, such as C:\virus.txt. 

d. Click Save. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/db557d90f9f86b6b7f8fe69bfb05494bf833fb24d76ca6d7b2b8b991e336e3a6.jpg)


6. Click Save. 

7. Click Add again to add another rule. 

8. In the Name field, enter Domain-Users. 

9. In the Tag Endpoint As dropdown list, enter Domain-Users and press Enter. 

10. Click Add Rule, then configure the rule: 

a. For OS, select Windows. 

b. From the Rule Type dropdown list, select User in AD Group. 

c. For AD Group, select the Domain-Users AD group. 

d. Click Save. 

# To configure a classification tag on the FortiClient EMS:

1. Go to Endpoint $>$ All Endpoints. 

2. Select the WIN10-01 computer that will be granted access. This computer should be already registered to FortiClient EMS. 

3. In the Summary tab, under Classification Tags, click Add and then set to High Importance. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/95170613bc72cdeeb52624b41e0cd1d19ce20a86ab450e7b19222cf421d9403f.jpg)


4. Go to Administration $>$ Fabric Devices. 

5. Select the connecting FortiGate, then click Edit. 

6. Under Tag Types Being Shared, add Classification Tags. 

7. Click Save. 

# To configure a firewall policy with IP/MAC based access control to deny traffic in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Set Name to block-internal-malicious-access. 

3. Set Action to DENY. 

4. Set Type to Standard. 

5. Set Incoming Interface to port1. 

6. Set Outgoing Interface to port2. 

7. Set Source to all. 

8. Set Security posture tag to EMS1_ZTNA_Malicious-File-Detected. 

9. Set Destination to the address of the Web server. If no address is created, create a new address object for 10.88.0.3/32. 

10. Set Service to ALL. 

11. Enable Log Violation Traffic. 

12. Configuring the remaining settings as needed. 

13. Click OK. 

# To configure a firewall policy with IP/MAC based access control to allow access in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Set Name to allow-internal-access. 

3. Set Action to ACCEPT. 

4. Set Type to Standard. 

5. Set Incoming interface to port1. 

6. Set Outgoing interface to port2. 

7. Set Source to all. 

8. Set Security posture tag to EMS1_ZTNA_Domain-Users, and set the And any of field to EMS1_CLASS_High. The secondary group of tags is used with a logical And operator. The secondary group tags can be same or different types than the primary group. 

9. Set Destination to the address of the Web server. 

10. Set Service to ALL. 

11. Enable Log allowed traffic and set it to All Sessions. 

12. Configuring the remaining settings as needed. 

13. Click OK. 

# To configure firewall policies with IP/MAC based access control to block and allow access in the CLI:

```txt
config firewall policy edit10 set name"block-internal-malicious-access" set srcintf "port1" 
```

```txt
set distintf "port2"   
set ztna-status enable   
set srcaddr "all"   
set dstaddr "Webserver"   
set ztna-ems-tag "EMS1_ZTNA_Malicious-File-Detected"   
set schedule "always"   
set service "ALL"   
set logtraffic all   
next   
edit 12   
set name "allow-internal-access"   
set srcintf "port1"   
set dstintf "port2"   
set action accept   
set ztna-status enable   
set srcaddr "all"   
set dstaddr "Webserver"   
set ztna-ems-tag "EMS1_ZTNA_Domain-Users"   
set ztna-ems-tag-secondary "EMS1_CLASS_High"   
set schedule "always"   
set service "ALL"   
set logtraffic all   
next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/96c8d96036f4f3e0d2d91604f64796c6c107e0e8c8a0040b0eb9074b37b34355.jpg)


When multiple tags are selected with set ztna-ems-tag <tags>, matching occurs using a logical OR operator. Any single tag that matches will return true. 

The set ztna-ems-tag-secondary <tags> command allows a second group of tags to be specified that is used with a logical And operator. The secondary group tags can be same or different types than the primary group. 

The set ztna-tags-match-logic {and | or} command does not change the logical operator. It is applied by WAD to tags selected for ZTNA proxy-policy. 

# Testing the access to the web server from the on-net client endpoint

# Access allowed:

1. On the WIN10-01 PC, open FortiClient. 

2. On the Zero Trust Telemetry tab, make sure that you are connected to the EMS server. 

3. Open a browser and enter the address of the server. 

4. The FortiGate matches your security posture by verifying your security posture tags and matching the corresponding allow-internal-access firewall policy, and you are allowed access to the web server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/f1a8813625a2bf2d403751be143e2e313a324516daecd28d71c2c2302d00d00c.jpg)


# Access denied:

1. On the WIN10-01 PC, trigger the Zero Trust Tagging Rule by creating the file in C:\virus.txt. 

2. Open a browser and enter the address of the server. 

3. FortiGate checks your security posture. Because EMS has tagged the PC with the Malicious-File-Detected tag, it matches the block-internal-malicious-access firewall policy. 

4. You are denied access to the web server. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/00541ba9f6ca9e958f9a82daa1798cf5e514b6b08524ccf04aaf59f885f5ba1e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5816ac4a37f9a02d44dce6c0fdca8b19adb34332fd1c81c7c3fb2a936b9f6961.jpg)


# This site can't be reached

webserver.ztnademo.com took too long to respond. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5779adbda2480e9eb14144048b67467f477f4830817dd4f184f566d87800e64e.jpg)


# Logs and debugs

# Access allowed:

diagnose endpoint ec-shm list   
Record 0: IP Address $= 10.0.1.2$ MAC Address $= 02:09:0f:00:01:02$ 

```txt
MAC list =  
VDOM = root (0)  
EMS serial number: FCTEMS8822001975  
EMS tenant id: 000000000000000000000000000  
Client cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0  
Public IP address: 34.23.223.220  
Quarantined: no  
Online status: online  
Registration status: registered  
On-net status: on-net  
Gateway Interface: port1  
FortiClient version: 7.2.0  
...  
Number of Routes: (1)  
Gateway Route #0:  
- IP:10.0.1.2, MAC: 02:09:0f:00:01:02, VPN: no  
- Interface:port1, VFID:0, SN: FGVM02TM22013111  
online records: 1; offline records: 0; quarantined records: 0; out-of-sync records: 0 
```

# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8822001975   
0000000000000000000000000000   
Attr of type $= 0$ , length $= 83$ , value(ascii) $\equiv$ 9A016B5A6E914B42AD4168C066EB04CA   
Attr of type $= 4$ , length $= 0$ , value(ascii)=   
Attr of type $= 6$ , length $= 1$ , value(ascii)=true   
Attr of type $= 5$ , length $= 40$ , value(ascii) $\equiv$ 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0   
Attr of type $= 3$ , length $= 66$ , value(ascii) $\equiv$ ZTNA_Domain-Users_   
FCTEMs8822001975000000000000000000000000   
Attr of type $= 3$ , length $= 68$ , value(ascii) $\equiv$ ZTNA_Remote-Allowed_   
FCTEMs882200197500000000000000000000000   
Attr of type $= 3$ , length $= 83$ , value(ascii) $\equiv$ ZTNA_Group-Membership-Domain-Users_   
FCTEMs8822001975000000000000000000000   
Attr of type $= 3$ , length $= 59$ , value(ascii) $\equiv$ CLASS_High_   
FCTEMs88220019750000000000000000000   
Attr of type $= 3$ , length $= 61$ , value(ascii) $\equiv$ CLASS_Remote_   
FCTEMs882200197500000000000000000 

```txt
diagnose firewalldynamiclist   
Listalldynamicaddresses:   
IPdynamicaddressesinVDOMroot(vfid:0): CMDBname:EMS1_CLASS_High   
TAGname:High   
EMS1_CLASS_High:ID(134) RANGE(10.0.1.0-10.0.0.255) ADDR(10.0.1.2)   
Total IP dynamic range blocks: 1.   
Total IP dynamic addresses:0.   
CMDBname:EMS1_ZTNA_Domain-Users 
```

```txt
TAG name: Domain-Users  
EMS1_ZTNA_Domain-Users: ID(186)  
RANGE(10.0.1.0-10.0.0.255)  
ADDR(10.0.1.2)  
Total IP dynamic range blocks: 1.  
Total IP dynamic addresses: 0. 
```

```txt
diagnose test application fcnacd 7   
Entry #1: -UID:9A016B5A6E914B42AD4168C066EB04CA -EMS Fabric ID:FCTEMS8822001975:0000000000000000000000000000000000000- Sys upd time: 2023-05-11 01:39:29.5936762 - Tag upd time: 2023-05-11 06:24:59.1435977   
llsidx_mask = 0x00000001   
#ID:0   
UID: 9A016B5A6E914B42AD4168C066EB04CA   
State:sysinfo:1, tag:1, tagsz:1, out-of-sync:O   
Owner:   
Cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0   
online: Yes   
Route IP:10.0.1.2   
vfid: 0   
has more:No   
Tags:   
idx:O, ttdl:1 name:Domain-Users   
idx:1, ttdl:1 name:Remote-Allowed   
idx:2, ttdl:1 name:Group-Membership-Domain-Users   
idx:3, ttdl:2 name:High   
idx:5, ttdl:2 name:Remote   
idx:6, ttdl:1 name:all_REGISTERed_clients 
```

```html
execute log filter field srcip 10.0.1.2 # execute log display 35: date=2023-05-10 time=23:22:14 eventtime=1683786134265076528 tz=-0700" logid="000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.1.2 srcport=14358 srcintf="port1" srcintfrole="undefined" dstip=10.88.0.3 dstport=9443 dstintf="port2" dstintfrole="dmz" srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="592fdb72-0775-51ec-AA79-94bd9894388c" srccountry="Reserved" dstcountry="Reserved" sessionid=177080 proto=6 action="server-rst" policyid=12 policytype="policy" poluuid="aaa1d38a-efc2-51ed-e820-ff7964c9bdeb" policymname="allow-internal-access" service="tcp/9443" trandisp="noop" duration=130 sentbyte=2821 rcvbyte=310602 sentpkt=31 rcvdpkt=222 appcat="unscanned" sentdelta=0 rcvddelta=40 
```

# Access denied:

```txt
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8822001975
000000000000000000000000000000
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=4, length=0, value(ascii)=
Attr of type=6, length=1, value(ascii)=true
Attr of type=5, length=40, value(ascii)=2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
Attr of type=3, length=66, value(ascii)=ZTNA_Domain-Users_ 
```

FCTEMS8822001975000000000000000000000000000000   
Attr of type $= 3$ ,length $= 68$ value(ascii) $\equiv$ ZTNA_Remote-Allowed_   
FCTEMS88220019750000000000000000000000000   
Attr of type $= 3$ , length $= 83$ ,value(ascii) $\equiv$ ZTNA_Group-Membership-Domain-Users_   
FCTEMS882200197500000000000000000000000   
Attr of type $= 3$ , length $= 59$ ,value(ascii) $\equiv$ CLASS_High_   
FCTEMS88220019750000000000000000000000   
Attr of type $= 3$ , length $= 77$ ,value(ascii) $\equiv$ ZTNA_Malicious-File-Detected_   
FCTEMS88220019750000000000000000000   
Attr of type $= 3$ , length $= 61$ ,value(ascii) $\equiv$ CLASS_Remote_   
FCTEMS88220019750OoOoOoOooOooOooOooOooOoo   
Attr of type $= 3$ , length $= 76$ ,value(ascii) $\equiv$ ZTNA_all_REGISTERed_clients_   
FCTEMS8822Oo1975OoOoOoOooOooOooOooOoo 

```txt
# diagnose firewall dynamic list
List all dynamic addresses:
...
CMDB name: EMS1_ZTNA_Malicious-File-Detected
TAG name: Malicious-File-Detected
EMS1_ZTNA_Malicious-File-Detected: ID(205)
RANGE(10.0.1.0-10.0.0.255)
ADDR(10.0.1.2)
Total IP dynamic range blocks: 1.
Total IP dynamic addresses: 0. 
```

```yaml
# diagnose test application fcnacd 7
Entry #1:
...
State: sysinfo:1, tag:1, tagsz:1, out-of-sync:0
Owner:
Cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
online: Yes
Route IP:10.0.1.2
vfid: 0
has more:No
Tags:
idx:0, tdl:1 name:Domain-Users
idx:1, tdl:1 name:Remote-Allowed
idx:2, tdl:1 name:Group-Membership-Domain-Users
idx:3, tdl:2 name:High
idx:4, tdl:1 name:Malicious-File-Detected
idx:5, tdl:2 name:Remote
idx:6, tdl:1 name:all_REGISTERed_clients 
```

```txt
# execute log filter field srcip 10.0.1.2
# execute log display 
```

```txt
1: date=2023-05-10 time=23:37:02 eventtime=1683787022146761572 tz=-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.1.2 srcport=14609
srcintf="port1" srcintfrole="undefined" dstip=10.88.0.3 dstport=9443 dstintf="port2"
dstintfrole="dmz" srcuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuid="592fdb72-0775-51ec-AA79-
94bd9894388c" srccountry="Reserved" dstcountry="Reserved" sessionid=177409 proto=6 action="deny" 
```

policyid=10 policytype $=$ "policy" poluuid $=$ "92938512-ef9a-51ed-6a39-bafb9147e9aa" policyname="blockinternal-malicious-access" service="tcp/9443" trandisp $=$ "noop" duration ${ \mathfrak { = } } { \mathfrak { \partial } }$ sentbyte ${ } = 0$ rcvdbyte ${ } = 0$ sentpkt ${ } = 0$ rcvdpkt ${ } = 0$ appcat $=$ "unscanned" crscore $= 3 0$ craction=131072 crlevel $=$ "high" 

# ZTNA IPv6 examples

IPv6 can be configured in ZTNA in several scenarios: 

l IPv6 Client — IPv6 Access Proxy — IPv6 Server 

l IPv6 Client — IPv6 Access Proxy — IPv4 Server 

l IPv4 Client — IPv4 Access Proxy — IPv6 Server 

These examples show the basic configuration for each scenario. It is assumed that the EMS fabric connector is already successfully connected. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/c1b44f1265a633f2e321d62a9ad0349ff50f7fed7a55025e256eb242e475bcc3.jpg)


# Example 1: IPv6 Client — IPv6 Access Proxy — IPv6 Server

# To configure the FortiGate:

1. Configure the IPv6 access proxy VIP: 

```txt
config firewallvip6 edit"zv6" set type access-proxy set extip 2000:172:18:62::66 set server-type https set exitport 6443 set ssl-certificate "cert" next   
end 
```

2. Configure a virtual host: 

```batch
config firewallaccess-proxy-virtual-hostedit"vhost_ipv6"setssl-certificatet"cert"set host"qa6.test.com" 
```

```txt
next end 
```

The client uses this address to connect to the access proxy. 

3. Configure an IPv6 access proxy and IPv6 api-gateway, apply the VIP6 and virtual host to it, and assign an IPv6 address to the realserver: 

```txt
config firewallaccess-proxy6 edit"zs6" setvip"zv6" config api-gateway6 edit1 set virtual-host "vhost_ipv6" config realservers edit 1 set ip2000:172:16:200::209 next end next end next 
```

4. Apply the IPv6 access proxy to a proxy policy: 

```txt
config firewall proxy-policy edit 1 set name"ztna_rule" set proxy access-proxy set access-proxy6"zs6" set srcintf "port2" set action accept set schedule"always" set logtraffic all set srcaddr6"all" set dstaddr6"all" set utm-status enable set ssl-ssh-profile "custom-deep-inspection" set webfilter-profile "monitor-all" next end 
```

5. Apply the IPv6 VIP to a firewall policy: 

```tcl
config firewall policy  
edit 4  
set name"ZTNA"  
set srcintf"port2"  
set dstintf"any"  
set action accept  
set srcaddr6"all"  
set dstaddr6"zv6" 
```

```txt
set schedule "always"  
set service "ALL"  
set inspection-mode proxy  
set logtraffic all  
set nat enable  
next  
end 
```

# To test the configuration:

1. On an IPv6 client, ensure that the address qa6.test.com resolves to the IPv6 VIP address of 2000:172:18:62::66. 

2. In a browser, connect to https://qa6.test.com:6443. 

3. After device certificate verification, the browser will open up the webpage on the IPv6 real server. 

4. In the Forward Traffic Log, the following log is available: 

```html
3: date=2021-06-25 time=13:38:18 eventtime=1624653498459580215 tz=-0700" logid="000000024"
type="traffic" subtype="forward" level="notice" vd="root" srcip=2000:10:1:100::214
srcport=55957 srcintf="port2" srcintfrole="undefined" dstcountry="Reserved"
srccountry="Reserved" dstip=2000:172:16:200::209 dstport=443 dstintf="root"
dstintfrole="undefined" sessionid=92406 service="HTTPS" proto=6 action="accept" policyid=1
policyType="proxy-policy" poluuid="7afdac8c-d5db-51eb-dfc6-67bb86e4bdcf" policymname="ztna_
rule" duration=5 wanin=2031 rcvbyte=2031 wanout=1332 lanin=1247 sentbyte=1247 lanout=950
appcat="unscanned" utmaction="allow" countweb=1 utmref=65445-0 
```

# Example 2: IPv6 Client — IPv6 Access Proxy — IPv4 Server

# To configure the FortiGate:

1. Configure the IPv6 access proxy VIP: 

```txt
config firewall1vip6 edit"zv6" set type access-proxy setextip2000:172:18:62::66 set server-type https setexport 6443 setssl-certificate "cert" next   
end 
```

2. Configure a virtual host: 

```ruby
config firewallaccess-proxy-virtual-hostedit"vhost_ipv6"setssl-certificatice"cert"set host"qa6.test.com"next  
end 
```

The client uses this address to connect to the access proxy. 

3. Configure an IPv6 access proxy and IPv6 api-gateway, apply the VIP6 and virtual host to it, and assign an IPv4 address to the realserver: 

```tcl
config firewall1access-proxy6 edit"zs6" setvip"zv6" config api-gateway6 edit 1 set virtual-host "vhost_ipv6" config realservers edit 1 set ip 172.16.200.209 next end next end next 
```

4. Apply the IPv6 access proxy to a proxy policy: 

```txt
config firewall1 proxy-policy edit 1 set name"ztna_rule" set proxy access-proxy setaccess-proxy6"zs6" set srcintf"port2" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set logtraffic all set srcaddr6 "all" set dstaddr6 "all" set utm-status enable set ssl-ssh-profile "custom-deep-inspection" set webfilter-profile "monitor-all" next end 
```

5. Apply the IPv6 VIP to a firewall policy: 

```tcl
config firewall policy  
edit 4  
set name"ZTNA"  
set srcintf"port2"  
set dstintf"any"  
set action accept  
set srcaddr6"all"  
set dstaddr6"zv6"  
set schedule"always"  
set service"ALL" 
```

```txt
setinspection-mode proxy set logtraffic all set nat enable next end 
```

# To test the configuration:

1. On an IPv6 client, ensure that the address qa6.test.com resolves to the IPv6 VIP address of 2000:172:18:62::66. 

2. In a browser, connect to https://qa6.test.com:6443. 

3. After device certificate verification, the browser will open up the webpage on the IPv4 real server. 

4. In the Forward Traffic Log, the following log is available: 

```html
2: date=2021-06-25 time=13:46:54 eventtime=1624654014129553521 tz=-0700" logid="0000000024"
type="traffic" subtype="forward" level="notice" vd="root" srcip=2000:10:1:100::214
srcport=60530 srcinf="port2" srcinfrole="undefined" dstcountry="Reserved"
srccountry="Reserved" dstip=172.16.200.209 dstport=443 dstinf="root" dstinfrole="undefined"
sessionid=219 service="HTTPS" proto=6 action="accept" policyid=1 policytype="proxy-policy"
poluid="7afdac8c-d5db-51eb-dfc6-67bb86e4bdef" policymname="ztna_rule" duration=5 wanin=2028
rcvbyte=2028 wanout=1321 lanin=1236 sentbyte=1236 lanout=947 appcat="unscanned"
utmaction="allow" countweb=1 utmref=65443-14 
```

# Example 3: IPv4 Client — IPv4 Access Proxy — IPv6 Server

# To configure the FortiGate:

1. Configure the IPv4 access proxy VIP: 

```txt
config firewallvip edit"zv4" set type access-proxy setextip172.18.62.66 setextinf“any” set server-type https setexport 4443 setssl-certificate "cert" next   
end 
```

2. Configure a virtual host: 

```txt
config firewallaccess-proxy-virtual-hostedit"vhost_ipv4"setssl-certificatice"cert"set host"qa.test.com"next  
end 
```

The client uses this address to connect to the access proxy. 

3. Configure an IPv4 access proxy and IPv6 api-gateway, apply the VIP and virtual host to it, and assign an IPv6 address to the realserver: 

```txt
config firewall1access-proxy edit"zs4" setvip"zv4" config api-gateway6 edit 1 set virtual-host "vhost_ipv4" config realservers edit 1 set ip2000:172:16:200::209 next end next end next 
```

4. Apply the IPv4 access proxy to a proxy policy: 

```txt
config firewall1 proxy-policy edit 1 set name"ztna_rule" set proxy access-proxy setaccess-proxy"zs4" set srcintf"port2" set srcaddr "all" set dstaddr "all" set action accept set schedule "always" set logtraffic all set srcaddr6 "all" set dstaddr6 "all" set utm-status enable set ssl-ssh-profile "custom-deep-inspection" set webfilter-profile "monitor-all" next end 
```

5. Apply the IPv4 VIP to a firewall policy: 

```tcl
config firewall policy  
edit 4  
set name"ZTNA"  
set srcintf"port2"  
set dstintf"any"  
set action accept  
set srcaddr"all"  
set dstaddr"zv4"  
set schedule"always"  
set service"ALL"  
set inspection-mode proxy 
```

```txt
set logtraffic all set nat enable next end 
```

# To test the configuration:

1. On an IPv4 client, ensure that the address qa6.test.com resolves to the IPv4 VIP address of 172.18.62.66. 

2. In a browser, connect to https://qa6.test.com:6443. 

3. After device certificate verification, the browser will open up the webpage on the IPv6 real server. 

4. In the Forward Traffic Log, the following log is available: 

```txt
1: date=2021-06-25 time=13:52:30 eventtime=1624654350689576485 tz=-0700" logid="000000024"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.206 srcport=53492
srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=2000:172:16:200::209 dstport=443 dstintf="root" dstintfrole="undefined" sessionid=726
service="HTTPS" proto=6 action="accept" policyid=1 policytype="proxy-policy"
poluid="7afdac8c-d5db-51eb-dfc6-67bb86e4bdef" policyname="ztna_rule" duration=0 wanin=1901
rcvbyte=1901 wanout=736 lanin=569 sentbyte=569 lanout=3040 appcat="unscanned"
utmaction="allow" countweb=1 utmref=65443-28 
```

# ZTNA Zero Trust application gateway example

The Zero Trust application gateway (ZTAG) for SaaS applications delivers Zero Trust Network Access (ZTNA) to companies that deploy SaaS applications and services in the cloud. A Zero Trust application gateway is deployed in the cloud, protecting resources on the private subnets by enforcing security and access control. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1169c85b6940d95284cce1979fbb46d8e6a796f8e36afcde5e741b586a4c65e6.jpg)


A Zero Trust application gateway can be deployed directly on AWS, Azure, and VMware. The deployment template can configure the necessary ZTNA settings to get the ZTNA configurations started. 

For more information, see the Zero Trust Application Gateway Admin Guide. 

# ZTNA SaaS application access control with Inline CASB

The FortiGate ZTNA application gateway can be configured to act as an inline cloud access security broker (CASB) by providing access control to software-as-a-service (SaaS) traffic using ZTNA access control rules and an inline CASB profile. A CASB sits between users and their cloud service to enforce security policies as they access cloud-based resources. 

The following components are required to use the ZTNA inline CASB feature: 

l The FortiGuard Inline CASB Database (ICDB) used by the FortiGate and FortiClient EMS. 

This database includes all FQDNs related to specific SaaS applications and corresponding FortiGuard packages for FortiOS and FortiClient. 

l A FortiGate ZTNA TCP forwarding access proxy configuration that specifies SaaS application destinations using application names defined in the ICDB. 

l ZTNA connection rules for SaaS traffic that are provisioned using FortiClient EMS (version 7.2.2 and later). 

l FortiClient (version 7.2.0 and later) installed on the user's machine to receive the ZTNA connection rules for SaaS traffic from FortiClient EMS. 

# Syntax

Users can configure the ZTNA application gateway using the SaaS proxy access type and conveniently specify SaaS application destinations by application name or by application group name without needing to manually search for and enter FQDNs specific to each SaaS application. This can be configured in the GUI or in the CLI. 

# To configure a ZTNA service/server mapping to use SaaS from the GUI:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1478c52800d8665989c3503199032679880c78cd56555b9b26b98b295ec638c1.jpg)


# To configure a ZTNA application gateway to use SaaS from the CLI:

```txt
config firewallaccess-proxy edit <name> config api-gateway edit <ID> seturl-map "/saas" set service saas set application <app1>[app2]... next end next end 
```

# Example

In this example, the FortiGate is configured as a ZTNA application gateway with a VIP of 10.0.3.15 and uses the SaaS access proxy type. SaaS application Gmail is allowed, but the action of uploading an attachment on Gmail is blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/382139936418d28021d02f0367bebf4705f484fdcc3d74241fb46a3f0a06e58b.jpg)


# To configure the ZTNA server object from in the GUI:

1. Go to Policy & Objects > ZTNA. 

2. Under ZTNA Server, click Create new. 

3. Input the following: 

<table><tr><td>Name</td><td>ZTNA-SaaS-Access</td></tr><tr><td>Interface</td><td>Any</td></tr><tr><td>IP Address</td><td>10.0.3.15</td></tr><tr><td>Port</td><td>443</td></tr><tr><td>Default Certificate</td><td>&lt;choose a default certificate&gt;</td></tr></table>

4. Under Service/server mapping, click Create new. 

a. Change the Service to SaaS (CASB). 

b. Pick your Application(s). In this case, we will use the gmail application. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/de7c174ed7cefad6a4b828338c95755c087417e387e371373be49ea66bae2838.jpg)



c. Click OK.


5. Click OK. 

# To configure the Inline CASB profile from the GUI:

1. Go to System $>$ Feature Visibility. 

2. Under Security Features, enable Inline-CASB. 

3. Go to Security Profiles $>$ Inline-CASB and click Create new. 

4. Name the new profile Gmail-CASB. 

5. Under SaaS Applications, click Create new. 

6. In Select application – select Gmail. 

7. Click Next 

8. In Choose CASB control – block uploading file by: 

a. Under Privilege Control, select upload-file, and Set Action to Block. 

b. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/0df59b1b08f42701618d2c018f7c25c134b56e8a17c49394e15933c057ab693d.jpg)


9. Click OK. 

# To configure the ZTNA policy from the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create new. 

3. Enter the following: 

<table><tr><td>Name</td><td>ZTNA-SaaS-Access</td></tr><tr><td>Type</td><td>ZTNA</td></tr><tr><td>Incoming Interface</td><td>WAN (port3)</td></tr><tr><td>Source</td><td>All</td></tr><tr><td>User/group</td><td>&lt;include, if needed&gt;</td></tr><tr><td>Security posture tag</td><td>&lt;include, if needed&gt;</td></tr><tr><td>ZTNA server</td><td>ZTNA-SaaS-Access</td></tr><tr><td>Inspection mode</td><td>Proxy-based</td></tr><tr><td>Inline-CASB</td><td>Enabled (Select Gmail-CASB)</td></tr><tr><td>SSL inspection</td><td>custom-deep-inspection</td></tr><tr><td>Log allowed traffic</td><td>Enabled (All sessions)</td></tr></table>

4. Click OK. 

5. Click OK to confirm the use of full SSL Inspection. Ensure that your clients trust the CA that is used in the SSL Inspection profile. 

Optionally, if user authentication is configured, the ZTNA rule (set users or set groups), configure the authentication scheme and rule (see Applying user authentication in the ZTNA Deployment guide). 

Before connecting, the users must have corresponding ZTNA Destinations in FortiClient. In FortiClient EMS, configure SaaS applications in Endpoint Profiles $>$ ZTNA Destinations and push application destinations to FortiClient. 

# To configure the FortiClient EMS:

1. On FortiClient EMS, go to Endpoint Profiles $>$ ZTNA Destinations. 

2. Edit the Default profile. 

3. Besides Name, click Advanced. 

4. Click the eye icon beside ZTNA Destination Profile to enable this profile to be viewed on the FortiClient. 

5. Under Destinations, click Add . The Add New Gateway dialog is displayed. 

6. In Proxy Gateway, enter the following: 

<table><tr><td>Enter the gateway proxy address</td><td>10.0.3.15:443</td></tr><tr><td>Select browser user-agent for SAML login</td><td>Use FortiClient embedded browser</td></tr><tr><td>Alias</td><td>gmail</td></tr></table>

7. Click Next. 

8. In Private Applications, click Next. 

9. In SaaS Applications, expand Google and then select gmail. 

<table><tr><td>ZTNA Destinations Profile</td><td>Expand All</td><td>Collapse All</td></tr><tr><td>Name</td><td>Default</td><td>Basic Advanced XML</td></tr><tr><td>General</td><td></td><td></td></tr><tr><td>Allow Personal Destinations</td><td></td><td></td></tr><tr><td>Enforce Valid Server Certificate</td><td></td><td></td></tr><tr><td>Notify user on error</td><td></td><td></td></tr><tr><td>Destinations</td><td></td><td></td></tr><tr><td>Destinations Grouped by Gateway</td><td>+ Filter or Search Destinations Grouped by Gateway</td><td>+ Add Expand Expand Collapse</td></tr><tr><td>Alias</td><td>Gateway Info</td><td></td></tr><tr><td>• google-apps</td><td>10.0.3.15:443</td><td>Private 9 SaaS 1</td></tr><tr><td>Destinations</td><td colspan="2">Move to Delete</td></tr><tr><td>□ Application</td><td>URL Type Status</td><td></td></tr><tr><td>□ gmail</td><td colspan="2">gmail.com SaaS N/A</td></tr><tr><td colspan="3">Showing: 1 Total: 1</td></tr></table>

10. Click Finish. 

11. Click Save. 

The FortiClient endpoints will synchronize the destination from EMS. 

# Testing and results

Once connected, the FortiClient retrieves the list of hosted ZTNA services, including the SaaS service, and adds corresponding ZTNA connection rules for the configured SaaS applications. 

Connect to Gmail from a browser. The traffic is allowed. 

After closing the session, the corresponding traffic logs can be viewed from the FortiGate GUI or from the CLI. 

```txt
execute log filter field subtype ztna 
```

```txt
exec log display 
```

```txt
61 logs found. 
```

```txt
10 logs returned. 
```

```txt
1: date=2024-07-17 time=16:10:04 eventtime=1721257803289978959 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=8726 srcintf="port3"
srcintfrole="wan" dstcountry="United States" srccountry="Reserved" dstip=172.217.14.238
dstport=443 dstintf="port3" dstintfrole="wan" sessionid=6589 srcuuid="b458a65a-f759-51ea-d7df-ref2e750026d1" service="HTTPS" proxyapertype="http" proto=6 action="accept" policyid=17
policytype="policy" poluuid="a9c0d3a6-4490-51ef-e074-b05fba951bc7" policymname="ZTNA-SaaS-Access"
duration=0 gatewayid=1 vip="ZTNA-SaaS-Access" accessproxy="ZTNA-SaaS-Access"
clientdevicemanageable="manageable" saasname="gmail" clientcert="yes" wanin=0 rcvbyte=0
wanout=556 lanin=4261 sentbyte=4261 lanout=3125 appcat="unscanned" 
```

Connect to Gmail from a browser again. This time, compose an email and attach a file. This action will be blocked. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/750a841682dbf2d0d130d7feb1382acdaa92c3c37e3add7f04c1a84fe841944e.jpg)


After closing the session, the corresponding UTM $>$ CASB logs can be viewed from the FortiGate GUI or from the CLI. 

```txt
exec log filter reset 
```

# exec log filter category utm-casb 

# exec log display 

1 logs found. 

1 logs returned. 

1: date=2024-07-17 time=16:15:24 eventtime=1721258124179495732 tz="-0700" logid="2500010000" type $=$ "utm" subtype $=$ "casb" eventtype $^ { 1 = }$ "casb" level $=$ "warning" vd $=$ "root" policyid=17 poluuid="a9c0d3a6-4490-51ef-e074-b05fba951bc7" policytype $=$ "policy" sessionid=6634 srcip=10.0.3.2 dstip=142.250.217.69 srcport=8770 dstport=443 srcintf $\stackrel { \cdot } { = }$ "port3" srcintfrole $=$ "wan" srcuuid="b458a65af759-51ea-d7df-ef2e750026d1" dstintf="port3" dstintfrole $^ { \ast = }$ "wan" proto ${ \boldsymbol { \mathbf { \mathit { \sigma } } } } _ { = 6 }$ url="https://mail.google.com/_/upload?authuser=0&dcp=asu-n" action $| =$ "block" profile="Gmail-CASB" saasapp="google-gmail" useractivity="google-gmail-upload-file" activitycategory $\mathbf { \bar { \mathbf { \Lambda } } } =$ "activity-control" msg="CASB access was blocked because it contained banned activity." 

# ZTNA application gateway with KDC to access shared drives

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9f99de8556cbeef099790a10270e6129a4b92a89f9e059f58b720b2d7c421499.jpg)


Fortinet technical support cannot troubleshoot third-party applications involved in this solution. 

Kerberos Key Distribution Center (KDC) proxy protocol can be used to remotely authenticate domain users and issue Kerberos tickets. A remote user can use the same Kerberos ticket to authenticate when remotely accessing shared drives through ZTNA application gateway. 

The following options are available when setting up ZTNA application gateway on TCP 445 for remote access to mapped drives: 

l Create the mapped drive using the server’s IP address, which uses Windows NT LAN Manager (NTLM) to authenticate users. 

l Create the mapped drive using the server’s FQDN (or DNS name), which requires Kerberos authentication. 

The preferred way to create mapped drives is using the server’s DNS name. KDC proxy protocol can be a reliable way to initiate Kerberos authentication for remote users to seamlessly access mapped drives and requires the following steps: 

1. Set up the KDC proxy service on a server. 

2. Set up the ZTNA application gateway for mapped drives. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/aa8c9c78ffc5a22bab87336cbe7049b585357523ea565c4795499e9fb8dd0af4.jpg)


The KDC Proxy only works for domain-joined workstations. 

# Setting up the KDC proxy service

The following steps are required to set up the KDC proxy service on a server: 

1. Deploy a server that is joined to the domain and create a trusted certificate. 

2. Configure the KDC proxy service on the server. 

3. Configure clients to use the KDC proxy. 

4. If client machines cannot retrieve group policy updates, configure registry keys on the clients. 

# Deploying a server and creating a certificate

Deploy a server that is joined to the domain. At a minimum, the server must have a public network interface with a domain name pointed to it. Clients will connect to the server over the internet. For networking, you can forward port 443 if necessary. 

Create a trusted certificate for the public domain name of the proxy endpoint: 

l Domain: fortitest.net 

l KDC proxy: kdcproxy.fortitest.net 

The KDC proxy service is present on the server, but not configured. 

# Configuring the KDC proxy service on the server

The KDC proxy service must be configured before it can be started. 

# To configure the server:

1. Start an elevated command prompt, and configure a URL ACL for the endpoint: 

netsh http add urlacl url=https://+:443/KdcProxy user $=$ "NT authority\Network Service" 

2. Associate the certificate created previously with the endpoint: 

netsh http add sslcert ipport=0.0.0.0:443 certhash=<thumbprint of your certificate> appid= {generated Guid} 

This association instructs HTTP.SYS to use the certificate when connections occur over HTTPS. For example: netsh http add sslcert ipport=0.0.0.0:443 certhash $=$ aaaabbbbccccddddeeeeffff0000111122223333 appid={aaaaaaaa-bbbb-cccc-ddddaaaabbbbcccc} 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/4fee8150ee6ef371bda915a023ddc1a473f20aee0db06fb48e14f01dec579c8a.jpg)


For appid you should generate a random GUID here. From PowerShell try [Guid]::NewGuid(). The certhash is the thumbprint of your certificate. If the certificate contains extensions for CRL or AIA, those URLs should be reachable from the remote client. 

3. If not using smart card certificates (or Windows Hello) for authentication, disable the certificate authentication requirement: 

```batch
REG ADD "HKLM\SYSTEM\CurrentControlSet\Services\KPSSVC\Settings" /v HttpsClientAuth /t REG_DWORD /d 0x0 /f 
```

4. Additionally if not using certificates, enable password authentication: 

```batch
REG_ADD "HKLM\System\CurrentControlSet\Services\KPSSVC\Settings" /v DisallowUnprotectedPasswordAuth /t REG_DWORD /d 0x0 /f 
```

5. Configure the KDC Proxy Service (KPSSVC) to start automatically: 

```txt
sc config kpssvc start=auto 
```

6. Start the service: 

```batch
net start kpssvc 
```

# Configuring clients to use a KDC proxy

Clients must be configured to use a KDC proxy. This can be done through GPO or through modifying the registry directly. The GPO path is: 

```powershell
Computer Configuration\Policies\Administrative Templates\System\Kerberos\Specify KDC proxy servers for Kerberos clients 
```

Enabling this policy requires setting a realm-to-value mapping. The realm is your domain name, starting with a period (for example ".fortitest.net"), or a "*" to include all domains in a wildcard format. The value is specially crafted: 

```txt
<https kdcproxy.fortitest.net:kdcproxy/> 
```

Deploy the policy, and reboot the client. Wait a while for caching to complete, and then log in. You should find users are now authenticating over the KDC proxy endpoint. 

To verify from a logged in session, launch a command prompt and try the following command: 

```txt
klist get krbtgt 
```

# Configuring registry keys on clients

If you are trying to deploy these settings on a client machine that cannot retrieve group policy updates, manually configure the registry keys for the client: 

```winregistry
[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos] "KdcProxyServer_Enabled"=dword:00000001 
```

```winregistry
[HKEY_LOCAL_  
MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\KdcProxy\ProxyServers]  
"\"=" <https kdcproxy.fortitest.net />" or ".fortitest.net"="<https kdcproxy.fortitest.net />" 
```

```winregistry
[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\Parameters] "NoRevocationCheck"=dword:00000000 
```

# Setting up the ZTNA application gateway for mapped drives

The following steps are required to set up ZTNA application gateway for mapped drives on the FortiGate: 

1. Configure FortiClient to have the ZTNA destination rule. 

2. Configure a ZTNA server and proxy policy on FortiGate. 

# Configuring a ZTNA destination rule on FortiClient

The ZTNA destination rule can be configured by using FortiClient EMS or by manually configuring FortiClient. The destination host matches the server’s FQDN on port 445, and the proxy gateway should be the FortiGate WAN port on the chosen external port. 

Another rule is required for the KDC proxy communication with the destination host defined as the FQDN of the KDC proxy server and port 443. 

The map network drive configuration should be the last step after configuring the FortiGate. The following example shows the mapped drive: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/f36cc0283de25ee660190d574e0205bbcb1b2d4121315e95a9037c8dd5286af8.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/020a1b394ea296b59cce7889799019e5358cc0cc8090c24210e86140aaf74042.jpg)


Map Network Drive 

What network folder would you like to map? 

Specify the drive letter for the connection and the folder that you want to connect to: 

Drive: 

Folder: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/19a9a25a73d85a64e5e5b24b76529a9d68478efe0ea714c8516720b6998171e7.jpg)


Wfileserver.fortitest.net\ems_share 

Example: \\server'share 

Reconnect at sign-in 

Connect using different credentials 

Connect to a Web site that you can use to store your documents and pictures. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/506e1250a864cce9c26d1573bd49bf4f2fd1e83c8d1157d3067bffe6026139c0.jpg)


Cancel 

The following example shows a ZTNA destination configured in FortiClient with the Proxy Gateway: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/4dcca3b7a36f8e4f644c70269821a7c2d274cdc1dfffc5ba08d7c0d9fcd2a45f.jpg)


The following example shows the registry settings: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/57b7f13c21de89bea406c739d568477cc3162e1aa52044f2044516edb50b59e5.jpg)


# Configuring FortiGate

A ZTNA server and a proxy policy are required to verify and forward the incoming requests on port 10445 to the file server on port 445 as well as to the KDC proxy server on port 443. 

# To configure the ZTNA server:

1. Go to Policy & Objects $>$ ZTNA and navigate to the ZTNA Server tab. 

2. Click Create new. 

3. Set the Name to Mapped Drive Using KDC. 

4. Set the Interface to FGT-WAN (port1). 

5. Set the IP address to 172.31.200.180. 

6. Set the Port to 10445. 

7. Set the Default certificate to FGT_Web. 

8. Click Create new for Service/server mapping. 

9. Configure the first real server: 

a. Set the Service to TCP Forwarding. 

b. Set the Virtual Host to Any Host. 

c. Set the Address to File-Server. 

d. Set the Ports to 445. 

e. Click OK. 

10. Configure the second real server in the CLI: 

```txt
config firewallaccess-proxy edit"MappedDriveUsingKDC" config api-gateway edit1 config realservers edit2 set address "KDC_Proxy Serverset mappedport 443 next end next end next 
```

11. Click OK. 

The following example shows the ZTNA server: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7b34bdf8ab93d0600eea6e4da3653b9accd69c1026e57438a12a2b2cf51a78f1.jpg)


# To configure the proxy policy:

1. Go to Policy & Objects $>$ Proxy Policy. 

2. Click Create new. 

3. Configure the following: 

Name 

Mapped Drive Using KDC 

<table><tr><td>Type</td><td>ZTNA</td></tr><tr><td>Incoming Interface</td><td>FGT-WAN (port1)</td></tr><tr><td>Source</td><td>all</td></tr><tr><td>Security Posture Tag</td><td>Any</td></tr><tr><td>Destination</td><td>FileServer
KDC_Proxy Servers</td></tr><tr><td>ZTNA Server</td><td>Mapped Drive Using KDC</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>Accept</td></tr><tr><td>Log Allowed Traffic</td><td>Enabled
All Sessions</td></tr><tr><td>Enable this policy</td><td>Enabled</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/0d433d55c540605de523461173237711e3d17d368a8db384ae0014b29eb8160a.jpg)


# 4. Click OK.

# Custom replacement message for ZTNA virtual hosts

Each ZTNA virtual host can be configured to display messages from a custom replacement message group. 

First create a replacement message group, and customize one ore more messages in the group. Then configure one or more ZTNA virtual hosts to use the replacement message group. 

```txt
config firewallaccess-proxy-virtual-hostedit<hostname> 
```

```txt
set replacemsg-group <replacemsg group> next end 
```

When a client fails a ZTNA check with the virtual host, the replacement message is displayed. 

# Example

In this example, a ZTNA virtual host named server1.ztna.local is mapped to a replacement message group named test-vhost, and the group includes a customized ZTNA Empty Certificate Error Page message. The message is customized with a Company Y logo. 

When clients fail a ZTNA check with the ZTNA virtual host (server1.ztna.local) because of an empty certificate, the custom replacement message is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/42bfb05f8317feeebe1edc41b83a26d39b44dff4c99242bc27c4d2925f8b49c3.jpg)


Go to System $>$ Feature Visibility and enable Replacement Message Groups. See Feature visibility on page 3855 for more information. 

# To customize replacement messages for ZTNA virtual hosts:

1. Upload a logo to the FortiGate to use in replacement messages: 

a. Go to System $>$ Replacement Messages and click Manage Images. 

b. Click Create New. 

c. Name and upload an image file. 

d. Click OK. The logo is uploaded to the FortiGate. 

2. Create a replacement message group named, for example, test-vhost: 

a. Go to System $>$ Replacement Message Groups and click Create New. 

b. Specify a name for the group, such as test-vhost. 

c. Set Group Type to Security. 

d. Click OK. 

3. Customize one or more messages in the test-vhost group: 

In this example, the ZTNA Empty Certificate Error Page message is edited to add a custom logo. 

a. Double-click the test-vhost replacement message group to open it for editing. 

b. Select the ZTNA Empty Certificate Error Page message and click Edit. 

c. In the right pane, edit the URL for the .logo section by typing the logo name to select the uploaded logo, for example, logo-company-y. 

```css
...
} .logo {
background: url(%IMAGE logo-company-y%)% no-repeat left center;
height: 267px;
object-fit: contain;
} 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9f184aec9be816607d6eaa1b535138cc40ef77bcdb0a33561fb0b27b5425ab71.jpg)


d. Click Save. A green checkmark is displayed in the Modified column to indicate a customized message. 

4. Configure a ZTNA server with a ZTNA virtual host named server1.ztna.local. See Configure a ZTNA server on page 1509. 

In the Service/server mapping, be sure to set Virtual Host to Specify, and enter the name or IP address of the host that the request must match. For example, if server1.ztna.local is entered as the host, then only requests to server1.ztna.local will match. 

5. Map the ZTNA virtual host to the replacement message group in the CLI. 

In this example, the ZTNA virtual host named server1.ztna.local is configured to use the test-vhost replacement message group. 

```txt
config firewallaccess-proxy-virtual-hostedit"server1.ztna.local"setreplacemsg-group"test-vhost"nextend 
```

6. Create a ZTNA policy to allow traffic to the ZTNA server. See Configure a ZTNA policy on page 1513. 

7. When a client fails to access the ZTNA virtual host named server1.ztna.local because of an empty certificate error, the following custom replacement message with the Company Y logo is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/6b90e85677c8bb68a1d6f5e052c6ca9c7089b12399701d96ec6abc35f697ebd4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/aceff3e164b4f4c7bb380a2574567cf0b87e39d06c02b932f82de531723b782a.jpg)


# Invalid ZTNA certificate

# ZTNA single sign-on with Entra ID

In this enhancement, Windows users signed in to their workstations using Microsoft Entra ID domain are automatically allowed access to ZTNA-protected TCP resources by using the same IdP login information. FortiGate queries Entra ID using the client’s login token to look up and validate the user. This allows single sign-on (SSO) and eliminates the extra step for each user to authenticate when they access a TCP application. 

# Prerequisites include:

l FortiClient 7.4.3 and later 

l FortiOS 7.6.1 and later 

l Domain configured on Microsoft Entra ID 

l Enterprise application configured on Microsoft Entra ID 

l Various permissions enabled in Microsoft Entra ID 

l Windows clients that are able to join to the Entra ID domain 

# Topology and communications

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9bfda920804f6d62a3066bfe8657c20a9de5776798e067dd04ea8fa0478ca350.jpg)


# Entra ID configurations

Create an Azure enterprise application to obtain Entra ID values. 

# To create an Azure enterprise application:

1. Click Create your own application, and select the Register an application to integrate with Microsoft Entra ID (App you're developing) option. 

# Browse Microsoft Entra Gallery

useseeb 

# Cloud platforms


Amazon Web Services (AWS)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/044b3ba11926f60b54dea9a2c1956ee8eeca8a349c03da1851b5aeb2ccef3d08.jpg)



Google Cloud Platform


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/8b031d05360af58ba7c77c888b09675d177e5f34655a42744e004a7157d0b49d.jpg)



Google Cloud



Oracle


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7b14ae33174834af308dfc16d967512863a4339d11ea90d0440f0e2327bff031.jpg)


# On-premises applications

# Add an on-premises application

# Create your own application

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/511050c98a6f558b33307bfe30a0b7d05d3f392e7fa7af180f501844af4ff3f9.jpg)


ZTNA_entra_ID 

What are you looking to do with your application? 

We found the following applications that may match your entry We recommend using gallery applications when possible. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/dd78df2a6b61becfc6c299458846a3f1b68445bf2f98327f4fce7bef89c4f4de.jpg)


Aventri 

Create 

2. Open the App registrations page, and locate your app. On the Overview page, you can obtain the Application (client) ID and the Directory (tenant) ID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/24b7a17bce32dceba39187f8fb4eb9a351d1457d8f9d7862093acbd51ebe518f.jpg)


In the this example, the values from the ZTNA_entra_ID app can be applied to the FortiClient EMS ZTNA Destinations profile in later steps: 

<table><tr><td>Entra ID portal field</td><td>Corresponding FortiClientXML profile element</td><td>Value</td></tr><tr><td>Application (client) ID</td><td>&lt;client_id&gt;</td><td>45d0ae67-e3f3-xxxx-xxxx-xxxxxxxxxx</td></tr><tr><td>Directory (tenant) ID</td><td>&lt;tenant_name&gt;</td><td>7c6bb73f-2328-xxxx-xxxx-xxxxxxxxxx</td></tr></table>

Users and groups can be assigned to the enterprise application. In this example, the user ztnauser@fosdevqa.onmicrosoft.com belongs to a group assigned to the ZTNA_entra_ID app. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/8beae52344c7b9044b97e2e31f72fc06ce5ad46bff325c2e8211837ecf3558bc.jpg)


The user belongs to the Entra ID domain that is used by the user workstation to join the domain. 

# FortiClient EMS configurations

In FortiClient EMS 7.4.3 and later, the client ID and tenant ID can be specified in the azure_app attribute in XML. 

# To configure FortiClient EMS:

1. Go to Endpoint Profiles $>$ ZTNA Destinations. 

2. Create a new profile or edit an existing one. 

3. Click XML, and then click Edit. 

4. Configure the profile as follows: 

Configure <client_id> and <tenant_name> with the Application (client) ID and Directory (tenant) ID values for the enterprise application in the Entra ID portal. 

Bold lines in the XML sample highlight key fields to support this feature: 

```xml
<fortclient_configuration>
    <ztna>
        ...
        <azure_AUTO_login>
            <enabled>1</enabled>
        <azure_app>
            <client_id>45d0ae67-e3f3-xxxx-xxxx-xxxxxxxxxxxx</client_id>
            <tenant_name>7c6bb73f-2328-xxxx-xxxx-xxxxxxxxxxxx</tenant_name>
        </azure_app>
    </azure_AUTO_login>
    ...
</azure_clientconfiguration> 
```


</ztna> <forticlient_configuration>


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/b6831a9a48a69c30c2b51df012afeb9c1afa74403836595a52af7ae7b2bc63bb.jpg)


Not shown here, but TCP forwarding destinations are defined in the ZTNA destination profile. 

# Windows endpoint configuration

The endpoint client should already be joined to the Entra ID domain. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/bb078ced5a3e29f4f78392e1f9de13a25c9726f8633e20ec789562bbf4b830d6.jpg)


Once logged in and FortiClient is registered to EMS, click the user avatar to display information about the user, including the login domain name. 

FortiClient - Zero Trust Fabric Agent 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/33f45bf5f5a210de912f95e8ae53a563a5735070c024fb6ce9912c108201685e.jpg)



ZTNAuser


ZERO TRUSTTELEMETRY 

REMOTE ACCESS 

ZTNA DESTINATION 

VULNERABILITY SCAN 

Notfcations 

Settings 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d3dcfdf7726b93a27a6a69f96675bfecd164aec42f9da85df97684f8a9defd6c.jpg)


Email 

Get personal info from 

√OS Updated 11/18/2024 11:19:11AM 

Status 

Hostname 

Domain 

Online/On-fabric 

WIN-CLIENT 

AzureAD 

Tags 

ZT EMS MGMT 

·ZT_OS_WIN 

ZT_FILE_TESTFILE 

·ZT_PO_AV_ENABLED 

# FortiGate configuration

FortiGate ZTNA server configurations remain the same. EMS connectivity and ZTNA server configurations are not explained in this topic. The major difference in FortiGate configurations is in the authentication scheme, rule, and user group. Therefore, the configuration process starts with authentication scheme and rule. 

# To configure the authentication scheme and rule:

1. Go to Policy & Objects $>$ Authentication, and click the Authentication Schemes tab. 

2. Click Create new. 

3. Enter the name. 

4. For method, click $^ +$ and select the method Microsoft Entra Single Sign-On. 

5. Create a new User External Identity Provider: 

a. Click the drop-down and click Create. 

b. Enter a name. 

c. Leave the default values of Microsoft Graph and v1.0, which are enabled by default. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/ce5953cc028a93fc7e8eeb9e8ec477a46886b8862cb10e41d61386419998f15a.jpg)



d. Click OK.


6. Select the newly created External Identity Provider. 

7. Click OK to save. 

8. Click the Authentication Rule tab. Click Create new. 

a. Configure the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Name of the rule</td></tr><tr><td>Source Address</td><td>all to apply this rule to all source traffic</td></tr><tr><td>Incoming Interface</td><td>any to apply this on any interface</td></tr><tr><td>Protocol</td><td>HTTP</td></tr><tr><td>Authentication Scheme</td><td>Disabled</td></tr><tr><td>IP-based Authentication</td><td>Enabled</td></tr><tr><td>SSO Authentication Scheme</td><td>Enabled. Set to the name of the new authentication scheme</td></tr><tr><td>Enable this rule</td><td>Enabled</td></tr></table>

b. Click OK to save. 

Next, you must configure the user group that is authorized to access the protected TCP application. The user group is queried against Entra ID using Microsoft Graph v1.0. 

# To configure the user group:

1. Go to User & Authentication $>$ User Groups, and click Create new. 

2. Enter a name. 

3. Keep type as default (Firewall). 

4. Under Remote Groups, click Add. 

a. For Remote Server, select the User External Identity Provider that was previously created. 

b. Optionally for Groups, specify the group name/ID corresponding to the user group object ID on Entra ID to filter by group. 

c. Click OK. 

5. Click OK to save. 

Finally, you must apply the user group to a ZTNA policy. In this example, a full ZTNA policy is configured. 

# To configure a full ZTNA policy:

1. Go to Policy & Objects $>$ Proxy Policy, and click Create new. 

2. Configure the following: 

<table><tr><td>Field</td><td>Value</td></tr><tr><td>Name</td><td>Name of the policy</td></tr><tr><td>Type</td><td>ZTNA</td></tr><tr><td>Incoming Interface</td><td>Interface used by FortiGate to listen for the ZTNA connections.</td></tr><tr><td>Source</td><td>Address: Specify the source, or select all to allow all traffic sources.
User: select the user group that was created in the previous step.</td></tr><tr><td>Security Posture Tag</td><td>Choose any tags that may be applicable.</td></tr><tr><td>Destination</td><td>Specify a destination server, or select all for all servers.</td></tr><tr><td>ZTNA Server</td><td>Specify the ZTNA server to allow access to.</td></tr><tr><td>Schedule</td><td>always</td></tr><tr><td>Action</td><td>ACCEPT</td></tr></table>

3. Configure other optional settings as needed. 

4. Click OK to save. 

# Sample CLI configurations

```txt
config user external-identity-provider edit "entra_id" set type ms-graph set version v1.0 next end config authentication scheme edit "entra_id" set method entra-sso set external-idp "entra_id" next end 
```

```txt
config authentication rule
edit "entra_id"
set srcaddr "all"
set dstaddr "all"
set ip-based disable
set sso-auth-method "entra_id"
set web-auth-cookie enable
next
end
config user group
edit "aad_group"
set member "entra_id"
config match
edit 1
set server-name "entra_id"
set group-name "22e10685-49d3-4af8-b75b-57f22cb8aa32"
next
end
next
end
config firewall proxy-policy
edit 3
set name "fzt"
set proxy access-proxy
set access-proxy "ztna_4"
set srcintf "port2"
set srcaddr "all"
set dstaddr "all"
set ztna-ems-tag "EMS7_ZTNA_ZT_os_LINUX" "EMS7_ZTNA_ZT_os_MAC" "EMS7_ZTNA_ZT_os_WIN"
set action accept
set schedule "always"
set logtraffic all
set srcaddr6 "all"
set dstaddr6 "all"
set groups "aad_group"
set ssl-ssh-profile "custom-deep-inspection"
next
end 
```

# Testing and verification

In this example, a user logged in to Windows as ztnauser@fosdevqa.onmicrosoft.com in the AzureAD domain attempts to access a host 172.16.200.209:22 through SSH. 

As the screenshot shows, the user can connect to the server through SSH without logging in again. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/71d52f67a881d18b6bcde64e08f0edab411f317ab0301cdc3d1cd79c5934131c.jpg)


From the FortiGate, go to Log & Report $>$ ZTNA Traffic to view corresponding traffic logs. Alternatively, use the CLI to run: 

```txt
execute log filter field subtype ztna # execute log display 1: date=2024-11-18 time=14:46:53 eventtime=1731970013042933838 tz=-0800" logid="0005000024" type="traffic" subtype="ztna" level="notice" vd="vdom1" srcip=10.1.100.214 srcport=51765 srcintf="port2" srcintfrole="lan" dstcountry="Reserved" srccountry="Reserved" dstip=172.18.62.66 dstport=4443 dstintf="port1" dstintfrole="lan" sessionid=100630 service="tcp/4443" proxyapertype="ztna-proxy" proto=6 action="accept" policyid=3 policytype="proxy-policy" poluuid="5a72570a-932a-51ef-4e9e-a2d01c654769" policymname="fzt" trandisp="dnat" tranip=172.16.200.209 tranport=22 appcat="unscanned" duration=121 user="ztnauser@fosdevqa.onmicrosoft.com" group="aad_group" gatewayid=2 vip="ztna_4" accessproxy="ztna_4" clientdeviceid="OD48C06390CA42D78158BE90C480A3F0" clientdevicemanageable="manageable" clientdeviceems="FCTEMS8821001322" clientdevicetags="ZT.PO_AV_ENABLED/ZT_os_WIN/ZT_FILE_TESTFILE/ZT_EMGMT/all_REGISTERed_clients" clientcert="yes" emsconnection="online" wanin=1729 rcvdbyte=1729 wanout=1412 lanin=6820 sentbyte=6820 lanout=4279 fctuid="OD48C06390CA42D78158BE90C480A3F0" unauthorized="ZTNAuser" unauthorizedsource="forticlient" srcdomain="fosdevqa.onmicrosoft.com" srcremote=204.101.161.19 
```

# ZTNA troubleshooting and debugging commands

The following debug commands can be used to troubleshoot ZTNA issues: 

<table><tr><td>Command</td><td>Description</td></tr><tr><td># diagnose endpoint fctems test-connectivity &lt;EMS&gt;</td><td>Verify FortiGate to FortiClient EMS connectivity.</td></tr><tr><td># execute fctems verify &lt;EMS&gt;</td><td>Verify the FortiClient EMS's certificate.</td></tr><tr><td># diagnose test application fcnacd 2</td><td>Dump the EMS connectivity information.</td></tr><tr><td># diagnose debug app fcnacd -1</td><td>Run real-time FortiClient NAC daemon debugs.</td></tr><tr><td># diagnose debug enable</td><td></td></tr><tr><td># diagnose endpoint ec-shm list &lt;ip&gt;&lt;mac&gt;&lt;EMS_transaction_number&gt;&lt;EMS Tenant_id&gt;</td><td>Show the endpoint record list. Optionally, add filters.</td></tr><tr><td># diagnose endpoint lls-comm send ztna find-uid &lt;uid&gt;&lt;EMS_transaction_number&gt;&lt;EMS Tenant_id&gt;</td><td>Query endpoints by client UID, EMS serial number, and EMS tenant ID.</td></tr><tr><td># diagnose endpoint lls-comm send ztna find-ip-vdom &lt;ip&gt;&lt;vdom&gt;</td><td>Query endpoints by the client IP-VDOM pair.</td></tr><tr><td># diagnose wad dev query-by uid &lt;uid&gt;&lt;EMS_transaction_number&gt;&lt;EMS Tenant_id&gt;</td><td>Query from WAD diagnose command by UID, EMS serial number, and EMS tenant ID.</td></tr><tr><td># diagnose wad dev query-by ipv4 &lt;ip&gt;</td><td>Query from WAD diagnose command by IP address.</td></tr><tr><td># diagnose firewall dynamic list</td><td>List EMS security posture tags and all dynamic IP and MAC addresses.</td></tr><tr><td># diagnose test application fcnacd 7</td><td>Check the FortiClient NAC daemon ZTNA and route cache.</td></tr><tr><td># diagnose test application fcnacd 8</td><td></td></tr><tr><td># diagnose wad worker policy list</td><td>Display statistics associated with application gateway rules.</td></tr><tr><td># diagnose wad debug enable category all</td><td>Run real-time WAD debugs.</td></tr><tr><td># diagnose wad debug enable level verbose</td><td></td></tr><tr><td># diagnose debug enable</td><td></td></tr><tr><td># diagnose debug reset</td><td>Reset debugs when completed.</td></tr><tr><td># diagnose wad user list</td><td>List the ZTNA/proxy users.</td></tr><tr><td># diagnose wad user clear &lt;id&gt;&lt;ip&gt;&lt;vdom&gt;</td><td>Clear a single ZTNA/proxy user.</td></tr><tr><td># diagnose wad user clear</td><td>Clear all ZTNA/proxy users.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/b614700b584ba10fcc120dced23b7b5a9fe2268886abcaf9271312490760b21e.jpg)


The WAD daemon handles proxy related processing. The FortiClient NAC daemon (fcnacd) handles FortiGate to EMS connectivity. 

# Troubleshooting usage and output

1. Verify the FortiGate to EMS connectivity and EMS certificate: 

# diagnose endpoint fctems test-connectivity WIN10-EMS Connection test was successful: 

```txt
execute fctems verify WIN10-EMS Server certificate already verified. 
```

```txt
diagnose test application fcnacd 2   
EMS context status:   
FortiClient EMS number 1: name: WIN10-EMS confirmed: yes fetched-serial-number: FCTEMS0000109188   
Websocket status: connected 
```

2. If fcnacd does not report the proper status, run real-time fcnacd debugs: 

```shell
diagnose debug app fcnacd -1  
# diagnose debug enable 
```

3. Verify the following information about an endpoint: 

l Network information 

l Registration information 

l Client certificate information 

l Device information 

l Vulnerability status 

l Relative position with the FortiGate 

```txt
# diagnose endpoint ec-shm list 10.6.30.214  
Record 0:  
IP Address = 10.6.30.214  
MAC Address = 00:0c:29:ba:1e:61  
MAC list = 00:0c:29:ba:1e:61;00:0c:29:ba:1e:6b;  
VDOM = root (0)  
EMS serial number: FCTEMS8821001322  
EMS tenant id: 000000000000000000000000000000  
Client cert SN: 17FF6595600A1AF53B87627AB4EBEDD032593E64  
Quarantined: no  
Online status: online  
Registration status: registered  
On-net status: on-net  
Gateway Interface: port2  
FortiClient version: 7.0.0  
AVDB version: 84.778  
FortiClient app signature version: 18.43  
FortiClient vulnerability scan engine version: 2.30  
FortiClient UID: 5FCFA3ECDE4D478C911D9232EC9299FD  
Host Name: ADPC  
...  
Number of Routes: (1)  
Gateway Route #0:  
- IP:10.1.100.214, MAC: 00:0c:29:ba:1e:6b, Indirect: no  
- Interface:port2, VFID:0, SN: FG5H1E5819902474  
online records: 1; offline records: 0; quarantined records: 0 
```

4. Query the endpoint information, include security posture tags, by UID or IP address: 

```txt
# diagnose endpoint lls-comm send ztna find-uid 5FCFA3ECDE4D478C911D9232EC9299FD  
FCTEMS8821001322 0000000000000000000000000000000  
UID: 5FCFA3ECDE4D478C911D9232EC9299FD  
EMS Fabric ID: FCTEMS8821001322:00000000000000000000000000  
status code:ok  
Domain: qa.wangd.com  
User: user1  
Cert SN:17FF6595600A1AF53B87627AB4EBEDD032593E64  
EMS SN: FCTEMS8821001322  
Routes(1):  
- route[0]: IP=10.1.100.214, VDom=root  
Tags(3):  
- tag[0]: name=ZT_os_WIN  
- tag[1]: name=all_REGISTERed_clients  
- tag[2]: name=Medium 
```

```txt
# diagnose endpoint lls-comm send ztna find-ip-vdom 10.1.100.214 root  
UID: 5FCFA3ECDE4D478C911D9232EC9299FD  
status code:ok  
Domain: qa.wangd.com  
User: user1  
Cert SN: 17FF6595600A1AF53B87627AB4EBEDD032593E64  
EMS SN: FCTEMS8821001322  
Routes(1):  
- route[0]: IP=10.1.100.214, VDom=root  
Tags(3):  
- tag[0]: name=ZT_os_WIN  
- tag[1]: name=all_REGISTERed_clients  
- tag[2]: name=Medium 
```

5. Query endpoint information from WAD by UID or IP address: 

```txt
# diagnose wad dev query-by uid 5FCFA3ECDE4D478C911D9232EC9299FD FCTEMS8821001322
000000000000000000000000000000
Attr of type=0, length=32, value(ascii)=5FCFA3ECDE4D478C911D9232EC9299FD
Attr of type=4, length=30, value(ascii)=MAC_FCTEMS8821001322_ZT_OS_WIN
Attr of type=4, length=26, value(ascii)=FCTEMS8821001322_ZT_OS_WIN
Attr of type=4, length=43, value(ascii)=MAC_FCTEMS8821001322_all_REGISTERed_clients
Attr of type=4, length=39, value(ascii)=FCTEMS8821001322_all_registered_clients
Attr of type=4, length=27, value(ascii)=MAC_FCTEMS8821001322_Medium
Attr of type=4, length=23, value(ascii)=FCTEMS8821001322_Medium
Attr of type=5, length=18, value(ascii)=FOSQA@qa.wangd.com
Attr of type=6, length=40, value(ascii)=17FF6595600A1AF53B87627AB4EBEDD032593E64 
```

```txt
# diagnose wad dev query-by ipv4 10.1.100.214  
Attr of type=0, length=32, value(ascii)=5FCFA3ECDE4D478C911D9232EC9299FD  
Attr of type=4, length=30, value(ascii)=MAC_FCTEMS8821001322_ZT_OS_WIN  
Attr of type=4, length=26, value(ascii)=FCTEMS8821001322_ZT_OS_WIN  
Attr of type=4, length=43, value(ascii)=MAC_FCTEMS8821001322_all_REGISTERed_clients  
Attr of type=4, length=39, value(ascii)=FCTEMS8821001322_allRegistered_clients  
Attr of type=4, length=27, value(ascii)=MAC_FCTEMS8821001322_Medium  
Attr of type=4, length=23, value(ascii)=FCTEMS8821001322_Medium 
```

```txt
Attr of type=5, length=18, value(ascii) = FOSQA@qa.wangd.com  
Attr of type=6, length=40, value(ascii) = 17FF6595600A1AF53B87627AB4EBEDD032593E64 
```

6. List all the dynamic ZTNA IP and MAC addresses learned from EMS: 

```txt
diagnose firewalldynamictask   
Listalldynamicaddressess:   
FCTEMS0000109188_all.registered_clients:ID(51) ADDR(172.17.194.209) ADDR(192.168.40.8)   
...   
FCTEMS0000109188_Low:ID(78) ADDR(172.17.194.209) ADDR(192.168.40.8)   
...   
FCTEMS0000109188_Malicious-File-Detected:ID(190) ADDR(172.17.194.209) ADDR(192.168.40.8)   
... 
```

7. Check the FortiClient NAC daemon ZTNA and route cache: 

```json
# diagnose test application fcnacd 7  
ZTNA Cache:  
-uid 5FCFA3ECDE4D478C911D9232EC9299FD: { "tags": [ "ZT_0S_WIN", "all_REGISTERed_clients", "Medium"], "domain": "qa.wangd.com", "user_name": "user1", "client_cert(sn): "17FF6595600A1AF53B87627AB4EBEDD032593E64", "owner": "FOSQA@qa.wangd.com", "gateway-route_list": [ { "gateway_info": { "fgt(sn): "FG5H1E5819902474", "interface": "port2", "vdom": "root" }, "route_info": [ { "ip": "10.1.100.214", "mac": "00-0c-29-ba-1e-6b", "route_type": "direct" } ] ], "ems(sn": "FCTEMS8821001322")} 
```

```txt
# diagnose test application fcnacd 8  
IP-VfID Cache:  
IP: 10.1.100.206, vfid: 0, uid: 3DED29B54386416E9888F2DCBD2B9D21  
IP: 10.1.100.214, vfid: 0, uid: 5FCFA3ECDE4D478C911D9232EC9299FD 
```

8. Troubleshoot WAD with real-time debugs to understand how the proxy handled a client request: 

```txt
# diagnose wad debug enable category all
# diagnose wad debug enable level verbose
# diagnose debug enable
[0x7fbd7a46bb60] Received request from client: 10.10.10.20:56312
GET / HTTP/1.1 Host: 192.168.2.86:8443 Connection: keep-alive Cache-Control: max-age=0
Upgrade-Insecure-Requests: 1 User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)
AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36 Edg/89.0.774.57
Accept:
text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9 Sec-Fetch-Site: none Sec-Fetch-Mode: navigate Sec-Fetch-User:
?1 Sec-Fetch-Dest: document Accept-Encoding: gzip, deflate, br Accept-Language: en-US,en;q=0.9
[p:29957][s:458767][r:1] wad_http Marker Uri(1269): path=/len=1
[p:29957][s:458767][r:1] wad_httpparse_host(1641): host_len=17 
```

```ini
[p:29957][s:458767][r:1] wad_http_scan_host(1677): len=12  
[p:29957][s:458767][r:1] wad_http_scan_host(1686): len=4  
[p:29957][s:458767][r:1] wad_http_str_CANonicalize(2180): path=/len=1 changes=0  
[p:29957][s:458767][r:1] wad_http_str_CANonicalize(2189): path=/len=1 changes=0  
[p:29957][s:458767][r:1] wad_http_normalize.uri(2232): host_len=12 path_len=1 query_len=0  
[p:29957][s:458767][r:1] wad_vsishly match_gwy(2244): 6:WIN2K16-P1: matching gwy with vhost(_def_virtualseport_)  
[p:29957][s:458767][r:1] wad_vsishly match_vhost(2293): 6:WIN2K16-P1: matching vhost by: 192.168.2.86  
[p:29957][s:458767][r:1] wad_vsishly matchmap_find(477): Empty matcher!  
[p:29957][s:458767][r:1] wad_vsishly match_vhost(2296): 6:WIN2K16-P1: no host matched.  
[p:29957][s:458767][r:1] wad_vsishly match_gwy(2263): 6:WIN2K16-P1: matching gwy by (/) with vhost(_def_virtualseport_).  
[p:29957][s:458767][r:1] wad_patternishly_search(1210): pattern-match succ:/  
[p:29957][s:458767][r:1] wad_vsishly match_gwy(2271): 6:WIN2K16-P1: Matched gwy(1) type (https).  
[p:29957][s:458767][r:1] wad:http_checkDst_ovrd(776): 6:WIN2K16-P1:1: Found server: 192.168.20.6:443  
[p:29957][s:458767][r:1] wad:httpreq_execact(9296): dst_addr_type=3 wc_nontp=0 sec_web=1 web_cache=0 req_bypass=0  
[p:29957][s:458767][r:1] wad:httpreq_check_policy(8117): starting policy matching(vs_pol= 1):10.10.10.20:56312->192.168.20.6:443  
[p:29957][s:458767][r:1] wad_fw_addr match_ap(1524): matching ap:WIN2K16(7) withvip addr:WIN2K16-P1(10)  
[p:29957][s:458767][r:1] wad_fw_addr match_ap(1524): matching ap:WIN2K16-P1(10) withvip addr:WIN2K16-P1(10)  
[p:29957][s:458767][r:1] wad:httpreq_policy_set(6811): match pid=29957 policy-id=2 vd=0 in_ if=3, out_if=7 10.10.10.20:56312 -> 192.168.20.6:443  
[p:29957][s:458767][r:1] wad_cifs_profile_init(93): CIFS Profile 0x7fbd7a5bf200 [] of type 0 created  
[p:29957][s:458767][r:1] wad:httpreq ProcPolicy(6622): web_cache(http/https=0/0, fwd_ svv=<nil>.  
[p:29957][s:458767][r:1] wad_auth_inc_user_count(1668): increased user count, quota:128000, n_ shared_user:=2, vd_used:=2, vd_max:=0, vd_guarantee:=0  
[p:29957][s:458767][r:1] _wad_fmem_open(563): fmem=0xaee3e8, fmem_name='cmem 336 bucket', elm sz=336, block sz=73728, overhead=20, type=advanced  
[p:29957][s:458767][r:1] _wad_hauth_user_node_hold(2107): wad_hauth_user_node_alloc (1568): holding node 0x7fbd76d48060  
mapping user_node:=0x7fbd76d48060, user_ip:=0x7fbd7a5b408(0), user:=0x7fbd7a5cf420(0)  
[p:29957][s:458767][r:1] _wad_hauth_user_node_hold(2107): wad_user_node.stats_hold (483): holding node 0x7fbd76d48060  
[p:29957][s:458767][r:1] _wad_hauth_user_node_hold(2107): wad:http_session_upd_user_node (4813): holding node 0x7fbd76d48060  
[p:29957][s:458767][r:1] wad:httpreq ProcPolicy(6698): policy result:vf_id=0;0 sec_ profile=0x7fbd7a5bef00 set_cookie=0  
[p:29957][s:458767][r:1] wad:http_urlfilter_check(381): uri_norm=1 invalid_host=0 invalid_url=0 scan-hdr/body:=1/0 url local:=0 block:=0 user-cat:=0 allow:=0 ftgd:=0 keyword:=0 wisp:=0 [p:29957][s:458767][r:1] wad:httpreq Proc_waf(1309): req:=0x7fbd7a46bb60 ssl deeply Scan=1 proto:=0 exempt:=0 waf=(nil) body_len:=0 ua=Chrome/89.0.4389.90 skip Scan=0 [p:29957][s:458767][r:1] wad:httpreq Proc ANTiphish(5376): Processing antiphish request [p:29957][s:458767][r:1] wad:httpreq Proc ANTiphish(5379): No profile 
```

```txt
[p:29957][s:458767][r:1] wad_http_connect_server(4696): http session 0x7fbd7a532ac8 req=0x7fbd7a46bb60  
[p:29957][s:458767][r:1] wad_http_srv_still_good(4575):srv((nil)) nontp(0) dst_type(3) req: dst:192.168.20.6:443, proto:10)  
hcs: dst:N/A:0, proto:1) 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/660e08fd0f674ecac7e7498aca347edc05304ac53dcf2f86be21af55589749de.jpg)


Always reset the debugs after using them: 

# diagnose debug reset 

# ZTNA troubleshooting scenarios

This topic describes how to troubleshoot common FortiClient endpoint IP/MAC access control issues for the following topologies: 

l ZTNA access control on page 1671 

l IP/MAC based access control on page 1673 

# ZTNA access control

In this topology, FortiClient endpoints use an SSL encrypted connection to the FortiGate application gateway to access protected resources. FortiGate works with FortiClient EMS to use a combination of IP/MAC addresses and security posture tags to control FortiClient endpoint access to resources. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/94efb14b5a098babf54a4d68aa721778357d00e689632c059d677b1cd093dedb.jpg)


This section describes how to handle the following errors: 

l Invalid ZTNA certificate on page 1671 

l ZTNA policy mismatch on page 1672 

# Invalid ZTNA certificate

When FortiClient attempts to access a server protected by ZTNA, an Invalid ZTNA certificate error is shown. This error often appears when the serial number for the ZTNA certificate differs between the endpoint and the FortiGate. 

1. Check the serial number for the ZTNA certificate on the endpoint and the FortiGate: 

a. On the endpoint, check the serial number for the certificate. 

b. On the FortiGate, check the serial number for the client certificate by running the following command: 

# diagnose endpoint ec-shm list 

2. If the serial number for the ZTNA certificate differs between the endpoint and the FortiGate, and the serial number on the FortiGate is comprised of zeros, check the following: 

a. For FortiClient, make sure that the endpoint is running FortiClient 7.0 or later. FortiClient versions earlier than 7.0 do not support ZTNA. 

b. For FortiClient EMS, make sure that ZTNA is enabled. Check the profile on EMS and the endpoint’s summary information. 

c. For licensing, make sure that you have a ZTNA agent license entitlement. Only some license types support ZTNA. 

3. If the serial numbers still do not match, deregister FortiClient from EMS, and then connect FortiClient to EMS again to trigger a new certificate signing request. 

# ZTNA policy mismatch

In most cases, FortiGate denies incoming ZTNA requests because the endpoint FortiClient does not meet the tagging criteria configured in the ZTNA rule and is considered a policy mismatch. 

1. On the FortiGate, look at the ZTNA event logs and the forwarded logs. 

2. Run the following commands on the ZTNA server: 

# diagnose wad debug enable category policy 

# diagnose wad debug enable level verbose 

# diagnose debug enable 

The command output contains incoming ZTNA requests and the FortiGate process for matching the connection to a ZTNA rule. 

3. Verify the zero trust tags for the endpoint: 

l On FortiClient, verify the applied tags. Click the avatar to view the zero trust tags. 

l On FortiClient EMS, verify the endpoint’s tags. Go to the endpoint list and click the endpoint. 

l On FortiGate, verify the tags using the following commands: 

l Display ZTNA cache data for all endpoints: 

# diagnose test application fcnacd 7 

l Display ZTNA cache data for an individual endpoint: 

# diagnose wad dev query-by uid <UID> <EMS S/N> <tenant ID> 

4. If the tagging information differs between FortiGate and EMS, examine the EMS tag exchange communication between FortiGate and EMS by looking at the cmNotify and python logs in the debug diagnostics for EMS. 

For more information about FortiClient EMS diagnostics, see Generate Diagnostic Log in the FortiClient EMS Administration Guide. 

# IP/MAC based access control

In the following ZTNA topology, FortiClient endpoints use VPN to access resources. FortiGate works with FortiClient EMS to use a combination of IP/MAC addresses and security posture tags to control FortiClient endpoint access to resources. 

For more information, see ZTNA IP MAC based access control example on page 1625. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/60755458b0306600dbf9c7e7bb39c52f09e4c14eefadd848f2487d5821a2ae94.jpg)


# Security posture tag information missing on the FortiGate

If the IP address for the FortiClient endpoint is not associated with a security posture tag on the FortiGate, a firewall policy mismatch occurs, and the FortiGate denies network access to the FortiClient endpoint. 

The following workflow summarizes how FortiGate retrieves the IP address and tags for the FortiClient endpoint to help you better understand how to troubleshoot the situation: 

1. FortiClient establishes a VPN connection to the FortiGate. 

2. FortiGate uses the API to pass FortiClient’s UUID and VPN IP address to FortiClient EMS. 

3. FortiGate requests system information and tags from FortiClient based on the response from EMS. 

Based on the workflow, start troubleshooting before the FortiClient endpoint attempts to establish a VPN connection to FortiGate. On FortiGate, run the following commands: 

```txt
diagnose debug application fcnacd -1 
```

```markdown
# diagnose debug console timestamp enable 
```

```txt
diagnose endpoint filter show-large-data yes 
```

```txt
diagnose debug enable 
```

The following outputs illustrate how to examine the command output. The output can differ between environments. The outputs help illustrate how to understand the communication between FortiGate and FortiClient EMS. 

In the following output, FortiGate’s VPN daemon sends FortiClient’s UUID and the VPN IP address to FortiClient EMS using the API. The NAC daemon makes the API call to send the details to FortiClient EMS: 

```txt
2022-10-17 08:50:41 [fcems_call_vpn_client Gateway_call:1147] VPN act connect (UID: 3358095CFDCB414B9EDA49ADE79AF428, Interface: port1, IP: 10.212.134.200, VDom: root, FortiGate-SN: FGVM02TM22018374) added to EMS FortiClientEMS (FCITEMS8821003330:000000000000000000000000000000000)   
2022-10-17 08:50:41 [ec_ezworker_baseprep_resolution:373] Outgoing interface index 0 for 2 (FortiClientEMS).   
2022-10-17 08:50:41 [ec_ezworker Prep_data_url:98] request (206): 
```

```jsonl
{"sn_list":"FGVM02TM22018374","uid_list": {"uid":"3358095CFDCB414B9EDA49ADE79AF428","ip":"10.212.134.200","is delete":false,"vdom":"root","interface":"port1","sn":"F GVM02TM22018374"}], "is_snapshot":false}   
"   
2022-10-17 08:50:41 [ec\_ez\_worker\_prep\_data\_url:176] Full URL: https://172.31.200.183/api/v1/fgt/gateway_details/vpn   
2022-10-17 08:50:41 [ec_ems_context_submit_work:498] Call submitted successfully. obj-id: 7, desc: REST API to send updated regarding VPN updates., entry: api/v1/fgt/gateway details/vpn.   
2022-10-17 08:50:41 [ec_dacon submit_sock_call:49] sent 244,244   
2022-10-17 08:50:42 [Renew_resolution:219] called.   
2022-10-17 08:50:42 [ec\_ez\_worker\_process:347] Processing call for obj-id: 7, entry: "api/v1/fgt/gateway_details/vpn"   
2022-10-17 08:50:42 [ec\_ez\_worker\_process:366] reply:   
{"result": {"retval": 1, "message": "FortiGate VPN connection details updated successfully"}}   
"" 
```

The following example from the fcmNotify.log file on FortiClient EMS shows how FortiClient EMS interprets the information sent from FortiGate: 

```txt
2022-10-26 11:59:37,817 DEBUG emslogger 6 7 [VPN Gateway Details]: Request made with params:{'is_snapshot': False, 'sn_list': ['FG10E0TB20903081', 'FG10E0TB20903034'], 'uid_list': ['{uid': 'D997B2A7A78E4E6F832309FF97FC2215', 'vdom': 'root', 'interface': 'EXT', 'sn': 'FG10E0TB20903081', 'ip': '10.1.18.61', 'is_delete': False}]}.   
2022-10-26 11:59:38,281 DEBUG emslogger 6 7 [Sysinfo c44cc74b1185431491f71c133c097f00 Certificate user: FG10E0TB20903081]: Request with SN [FG10E0TB20903034,FG10E0TB20903081] success. Returned 1 endpoints. uid_offset: D997B2A7A78E4E6F832309FF97FC2215, updated_after: 2022-10-26   
15:59:37.8237471, is_final: True   
2022-10-26 11:59:38,543 DEBUG ems logger 6 7 [UID-Tags e6ecc42c058e48b2b71cf7d65ecd432c Certificate user: FG10E0TB20903081]: Request with SN [FG10E0TB20903034,FG10E0TB20903081] success.   
uid_offset: D997B2A7A78E4E6F832309FF97FC2215, updated_after: 2022-10-26 15:59:37.8227461, is_ final: True 
```

FortiGate uses the information from FortiClient EMS to make a targeted API call to FortiClient EMS to retrieve both system information and tag information (with the means of uid_offset and updated_after parameters) for the endpoint. The following is the API call to retrieve the tags from FortiClient EMS: 

```txt
https://172.31.200.182/api/v1/report/fct/uidTags?sn_list[]=FGVM02TM22018374&updated_after=2022-10-17 15:59:37.8227461&uid_offset=3358095CFDCB414B9EDA49ADE79AF428 
```

The following in an example of the API call and subsequent communication between FortiGate and FortiClient EMS to retrieve tags for the FortiClient endpoint IP address: 

```txt
2022-10-17 08:50:42 [ec\_ez\_worker\_base\_prep\_resolver:373] Outgoing interface index 0 for 2 (FortiClientEMS).  
2022-10-17 08:50:42 [ec\_ez\_worker\_prep\_data_url:98] request (26): 
```

sn_list[] $\equiv$ FGVM02TM22018374   
""   
2022-10-17 08:50:42 [ec\_ez\_worker\_prep\_data\_url:176] Full URL:   
https://172.31.200.183/api/v1/report/fct/uidtags?sn_list[] $\equiv$ FGVM02TM22018374   
2022-10-17 08:50:42 [ec_ems_context_submit_work:498] Call submitted successfully. obj-id: 13, desc: REST API to get updates of tags associated with FCT UID., entry: api/v1/report/fct/uidTags.   
2022-10-17 08:50:43 [ec\_ez\_worker\_process:347] Processing call for obj-id: 12, entry: "api/v1/report/fct-tags"   
2022-10-17 08:50:43 [ec\_ez\_worker\_process:366] reply:   
{"result": {"retval": 1, "message": "Returned FCT incremental tags information.",}, "data": {"tag_ uid_offset": "F200BAC5-352C-41AD-9BC2-C6D177D391B1", "updated_after":"2022-10-17   
15:52:20.4951668", "is_zipped": true, "is_final": true, "unzipped_size": 3508, "data": "eJzFl0tv4zYUhf9KoXVuwadIZsfnYBYTFegwsygKQbGYVKgsGZKcJg3mv/c66SNAa04BF87GgERa59Mhe ... BLXtfB2IRdYii2Qx9/uI6+scMw/XrUzcMp/B3U5zwm"}   
""   
2022-10-17 08:50:43 [fcems_json_unzip:285] unzipped:   
{"command_version":2,"serial":"FCTEMS8821003330","device_type":"fortiems","commands": {["command":"update","addresses": ["uuid":"814CA385-A346-4028-91FE-06011FFBC8A1","tag_propertyss": {"name":"vul-enabled","type":"zero_trust"], "type":"ipblock","values": [], {"uuid":"814CA385-A346- 4028- . . . -93B7-E15BB3007AEC","tag_propertyss": {"name":"FortiESNAC.exe","type":"zero_trust}}, {uuid":"82DF3EC6-9D1B-4200-A3C6-366D9AFF4EDO", "tag_propertyss": {"name":"IPSEC_ Allowed","type":"zero_trust}}]}]]} 

# Other useful CLI commands

Output the JSON-formatted list of FortiGate interfaces (gateways) with IP and MAC addresses. This is the list that FortiGate sends to EMS so that EMS can identify the endpoints that are directly connected to the firewall: 

# diagnose endpoint fctems json gateway-mac-request 

Makes EMS execute API calls to the EMS API endpoints on demand: 

# diagnose test application fcnacd 5 

Send the gateway list to EMS on demand. It could be useful to execute diagnose test application fcnacd 5 right after command during troubleshooting, as EMS will have an updated list of firewall interfaces: 

# diagnose test application fcnacd 99 

For more commands, see ZTNA troubleshooting and debugging commands on page 1665. 

# ZTNA troubleshooting with error messages

As part of the troubleshooting process, one essential step is to utilize the error messages displayed on the client endpoints to deduce the issue encountered. This is particularly important when accessing a resource from a web browser. 

When a problem is encountered, the user is likely to see a replacement message. 

For example, if a FortiGate is configured with a deny policy when matching a specific security posture tag called ZTNA_ZT_FILE_CERTFILE, and the endpoint client hit the deny policy because it matched this tag, an access denied message is would be shown. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/346f7459cf072b19e60f0313f8fa0894974875946692a90e5f5e59d6dd14ec72.jpg)


# Access Denied by ZTNA Policy

# ZTNA_ZT_FILE_CERTFILE

EMS 

The replacement message includes all or a subset of the following information: 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>Title</td><td>Short summary of the issue</td></tr><tr><td>Subtitle</td><td>Additional details of the issue</td></tr><tr><td>Error Code</td><td>Code based on Error codes and replacement messages</td></tr><tr><td>Error Message</td><td>Specific error behavior encountered</td></tr><tr><td>User name</td><td>If the policy has user group defined, display the username</td></tr><tr><td>Certificate Information</td><td>The SN of the FortiClient endpoint certificate</td></tr><tr><td>Device Information</td><td>The Device ID of the FortiClient endpoint</td></tr><tr><td>Destination</td><td>The destination in which the client is trying to reach</td></tr><tr><td>EMS Information</td><td>Information about the EMS server including: 
• Server SN
• Tenant ID</td></tr><tr><td>Request Time</td><td>When the request was made</td></tr></table>

# Correlating with FortiGate ZTNA event logs

The replacement message information helps administrators correlate the event with the ZTNA event logs. If multiple EMS servers or tenants are used, the information helps pinpoint the relevant EMS server or tenant. Administrators can find the specific firewall policy that was matched to determine if the violation is legitimate, or if there is a misconfiguration. 

For example, the following replacement message and log show that a user named mjohnson attempted to match a policy on the FortiGate against the ZTNA-webserver access proxy but was unable to match a policy that authorized its access due to no user group matched. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/bebfcfd235192d394ff4fdaa1fbf6696b3b051f95a34e26306748483bc69ec40.jpg)


# ZTNA Policy Denied

Message: 

Device Information: 

Request 

# execute log filter field subtype ztna 

# execute log display 

1 logs found. 

1 logs returned. 

1: date=2025-07-15 time=17:06:06 eventtime=1752624366166875160 tz="-0700" logid="0005000024" 

type="traffic" subtype $\mid =$ "ztna" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd="root" srcip=10.0.3.2 srcport=50177 

srcintf $\stackrel { \cdot } { = }$ "port3" srcintfrole $=$ "wan" dstcountry="Reserved" srccountry $=$ "Reserved" dstip=10.0.3.10 dstport ${ _ { = 9 6 4 3 } }$ dstintf="root" dstintfrole="undefined" sessionid $= \pm 3 5 1 2$ srcuuid $=$ "1a4694b6-6106-51f0- d0c6-2c91f714c2ec" service $=$ "tcp/9043" proxyapptype="http" proto $^ { 1 = 6 }$ action="deny" policyid ${ } = 0$ policytype="proxy-policy" appcat $=$ "unscanned" duration ${ \mathfrak { n } } { \mathfrak { \partial } }$ user $=$ "mjohnson" vip $^ { 1 = }$ "ZTNA-webserver" accessproxy="ZTNA-webserver" clientdevicemanageable $=$ "manageable" clientcert $=$ "yes" msg="Traffic denied because failed to match a policy or proxy-policy" wanin ${ \mathsf { \Omega } } = { \mathsf { \Omega } }$ rcvdbyte ${ } = 0$ wanout ${ } = 0$ lanin=2051 sentbyte=2051 lanout $= 3 6 1 4$ crscore $= 3 0$ craction=131072 crlevel $=$ "high" 

# Additional Examples

# Issue attempting to reach a destination

A client tries to access the destination 172.16.200.208:443, but the destination cannot be reached from the FortiGate. Before this enhancement, this resulted in a non-ZTNA replacement message, stating 504 Gateway Timeout: remote server did not respond to the proxy. 

After this enhancement, a ZTNA Connection Error replacement message with Error Code 024 is displayed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5cf559906bef79cdabf9a1b394643f16cd53e393cce3ebf31839fe26d8d8af2a.jpg)


# ZTNA Connection Error

1749492345:2025-06-0911:05:45 PDT 

# DNS resolution when matching a wildcard domain

A FortiGate has a real server definition for TCP forwarding using a wildcard domain match: 

```txt
config firewallaccess-proxyedit"ztna"setvip"ztna"edit2 
```

```txt
seturl-map"/tcp"   
set service tcp-forwarding   
config realservers edit1 set address "ftnttest.com" setdomain"*.ftnttest.com" next end next end next 
```

When the endpoint client requests the TCP forwarding resource that matches the wildcard domain, but this address cannot be resolved by the FortiGate, a ZTNA Connection Error replacement message with Error Code 025 is displayed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/8a629eb6f2e293555983e063a246836a99cd076fcc84de1e9b89a108ba1272d4.jpg)


# ZTNA Connection Error

Error 

ZTNAconnectionfailed due to a DNS issue. 

Information: N/A. 

Request 

Time: 

Additionally, on FortiClient, the Error History indicates a 504 Gateway Timeout when accessing the resource: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/8f21f52503946a6d8f8b6f5cefed2760f1a0197cd350ae9bea87939f17df4b8a.jpg)


# Tag(s) matched a deny policy

A FortiGate is configured with a deny policy when matching a specific security posture tag called ZTNA_ZT_ FILE_CERTFILE. An Access Denied by ZTNA policy replacement message with Error Code 064 is displayed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/54e02ca7a9215efbd25772dfa71709e28fc5b5d2ee5a3ac6361477b914a91d26.jpg)


# Access Denied by ZTNA Policy

# ZTNA_ZT_FILE_CERTFILE

EMS 

Information:00000000000000000000000000000000. 

Time: 

# Tag(s) matched one or more deny policy

A FortiGate is configured with one or more deny policies, without any allow policies for ZTNA traffic. Client matches one of more of the deny policies based on its tags. An Access Denied by ZTNA policy replacement message with Error Code 064 is displayed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/2f4b2524b7d0440745760a5228834bf3dac2dad1104b14bfefc7d7ca0a6fa906.jpg)


# Access Denied by ZTNA Policy

No policy is configured to allow traffic. 

ZTNA_ZT_FILE_CERTFILE, 

ZTNA_ZT_EMS_MGMT, 

ZTNA_all_registered_clients 

Information: 

EMS 

Information:00000000000000000000000000000000. 

# Client tags do not match any allowed ZTNA policy

One or more allow ZTNA policies are configured, with tags that are required for each policy. Client tags do not match the tag criteria in the allowed ZTNA policy, resulting in an implicit deny. An Access Denied by ZTNA policy replacement message with Error Code 065 is displayed, along with the missing attributes/tags that would have matched a policy. 

ZTNA policy configuration: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/4bae9f0f8793434b481a8906943bd371c5fdd1c4d17811ae978dbfc77c4f9692.jpg)


FortiClient tags: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/dba8ca0c79ab739ae6994441945a6439959b55e628b0864ff9b40929aca9cedf.jpg)



Replacement Message:


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/806ce267784262fb861f83aead992fec671ccc98406aef7f6a14e99155226d82.jpg)


# Access Denied by ZTNA Policy

Missing attributes: 

Detected Ubuntu Box, 

Detected Mac Device 

Message: 

Device 

Information: 

EMS 

Information:00000000000000000000000000000000. 

Request 

Time: 

1749753906:2025-06-12 11:45:06 PDT 

Log message: 

```txt
1: date=2025-06-12 time=11:45:06 eventtime=1749753906319108035 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=20444
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9043 dstintf="root" dstintfrole="undefined" sessionid=1989 srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="617b9fe2-4753-51f0-781e-613b9b51f53e" service="tcp/9043"
proxyapptype="ztna-proxy" proto=6 action="deny" policyid=0 policytype="policy" appcat="unscanned"
duration=0 vip="ZTNA-webserver" ripincomingip=10.0.3.10 accessproxy="ZTNA-webserver"
clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
clientdeviceems="FCTEMS8824006771" clientdevicetags="Vulnerable-Device/Windows-Device/all_
registered_clients/Domain-User" clientcert="yes" emsconnection="online" msg="Traffic denied
because failed to match a policy or proxy-policy" wanin=0 rcvbyte=0 wanout=0 lanin=3720
sentbyte=3720 lanout=3452 fctuid="9A016B5A6E914B42AD4168C066EB04CA" crscore=30 craction=131072
crlevel="high" 
```

# Client tags match a negated tag in an allowed ZTNA policy

One or more allow ZTNA policies are configured, with negated tag(s) that are required for each policy. For example, the negated Vulnerable-Device, Mac-Device, and Linux-box tags are applied to a ZTNA policy: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/3b9bb16643985b4968923ad8871a1c03abddf1dc10fca89100aa945ab28177f9.jpg)


The same client from Example 5 with a Vulnerable-Device tag attempts to connect to a ZTNA resource. An Access Denied by ZTNA policy replacement message with Error Code 065 is displayed, along with the tag matching the negate tag on the allowed policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1064184b7ae0db5762567644cc1101d928411623690c663bcdc463ff07f7db14.jpg)


# Access Denied by ZTNA Policy

# ZTNA_Vulnerable-Device

Message: 

Device 

Information: 

EMS 

Information: 00000000000000000000000000000000. 

Request 

Time: 

# Log message:

```txt
1: date=2025-06-12 time=11:53:26 eventtime=1749754406771205939 tz=-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=20560
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9043 dstintf="root" dstintfrole="undefined" sessionid=2095 srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="617b9fe2-4753-51f0-781e-613b9b51f53e" service="tcp/9043"
proxyapptype="ztna-proxy" proto=6 action="deny" policyid=0 policytype="policy" appcat="unscanned"
duration=0 vip="ZTNA-webserver" ripincomingip=10.0.3.10 accessproxy="ZTNA-webserver"
clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
clientdeviceems="FCTEMS8824006771" clientdevicetags="Vulnerable-Device/Windows-Device/all registered clients/Domain-User" clientcert="yes" emsconnection="online" msg="Traffic denied because failed to match a policy or proxy-policy" wanin=0 rcvbyte=0 wanout=0 lanin=3624
sentbyte=3624 lanout=3452 fctuid="9A016B5A6E914B42AD4168C066EB04CA" crscore=30 craction=131072
crlevel="high" 
```

# Policy and Objects

This section contains topics on configuring policies and traffic shaping: 

l Policies on page 1685 

l Address objects on page 1873 

l Protocol options on page 1926 

l Traffic shaping on page 1932 

l Internet Services on page 2002 

# Policies

The firewall policy is the axis around which most features of the FortiGate revolve. Many firewall settings end up relating to or being associated with the firewall policies and the traffic they govern. Any traffic going through a FortiGate has to be associated with a policy. These policies are essentially discrete compartmentalized sets of instructions that control the traffic flow going through the firewall. These instructions control where the traffic goes, how it is processed, if it is processed, and whether or not it is allowed to pass through the FortiGate. 

When the firewall receives a connection packet, it analyzes the source address, destination address, and service (by port number). It also registers the incoming interface, the outgoing interface it needs to use, and the time of day. Using this information, the FortiGate firewall attempts to locate a security policy that matches the packet. If a policy matches the parameters, then the FortiGate takes the required action for that policy. If it is Accept, the traffic is allowed to proceed to the next step. If the action is Deny or a match cannot be found, the traffic is not allowed to proceed. 

The two basic actions at the initial connection are either Accept or Deny: 

l If the action is Accept, the policy permits communication sessions. There may be other packet processing instructions, such as requiring authentication to use the policy or restrictions on the source and destination of the traffic. 

l If the action is Deny, the policy blocks communication sessions, and you can optionally log the denied traffic. If no security policy matches the traffic, the packets are dropped. A Deny security policy is needed when it is required to log the denied traffic, also called violation traffic. 

One other action can be associated with the policy: 

l IPsec: this is an Accept action that is specifically for IPsec VPNs. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5c4580a337dd2164db675a091d685aa476c914eb2be85a97230f726ea3eb82a9.jpg)


Each field in a firewall policy that accepts multiple inputs, such as srcaddr and dstaddr, can accept as many inputs as there are unique objects created. The maximum number of objects depends on the model. See the Maximum Values Table for more details. 

The following topics provide information on the available types of policies and configuration instructions: 

l Firewall policy on page 1686 

l NGFW policy on page 1712 

l Local-in policy on page 1729 

l DoS policy on page 1745 

l Telemetry policy on page 1753 

l Access control lists on page 1755 

l Interface policies on page 1756 

The following topics provide instructions on configuring policies: 

l Source NAT on page 1757 

l Destination NAT on page 1784 

l Examples and policy actions on page 1809 

# Firewall policy

The firewall policy is the axis around which most of the other features of the FortiGate firewall revolve. A large portion of the settings in the firewall at some point will end up relating to or being associated with the firewall policies and the traffic that they govern. Any traffic going through a FortiGate unit has to be associated with a policy. These policies are essentially discrete compartmentalized sets of instructions that control the traffic flow going through the firewall. These instructions control where the traffic goes, how it’s processed, if it’s processed, and even whether or not it’s allowed to pass through the FortiGate. 

The following topics provide information on the firewall policy and configuration: 

l Firewall policy parameters on page 1686 

l Configurations in the GUI on page 1687 

l Configurations in the CLI on page 1697 

l Policy views on page 1703 

l Policy match on page 1707 

l Services on page 1707 

# Firewall policy parameters

For traffic to flow through the FortiGate firewall, there must be a policy that matches its parameters: 

l Incoming interface(s) 

l Outgoing interface(s) 

l Source address(es) 

l Destination address(es) 

l User(s) identity 

l Service(s) 

l Schedule 

Traffic parameters are checked against the configured policies for a match. If the parameters do not match any configured policies, the traffic is denied. 

Traffic flow initiated from each direction requires a policy, that is, if sessions can be initiated from both directions, each direction requires a policy. 

Just because packets can go from point A to point B on port X does not mean that the traffic can flow from point B to point A on port X. A policy must be configured for each direction. 

When designing a policy, there is often reference to the traffic flow, but most communication is two-way so trying to determine the direction of the flow might be confusing. If traffic is HTTP web traffic, the user sends a request to the website, but most of the traffic flow will be coming from the website to the user or in both directions? For the purposes of determining the direction for a policy, the important factor is the direction of the initiating communication. The user is sending a request to the website, so this is the initial communication; the website is responding so the traffic is from the user's network to the Internet. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1e423f25c3cbc2e4d78da33f6e51afc13d35c1ab549c0ed4dab466f97feadfc6.jpg)


FortiOS does not perform a reverse-path check on reply traffic that matches an allowed session based on the IP tuple. The request traffic can be sent on one interface and the reply traffic could return on another interface. 

# Configurations in the GUI

Firewall policies can be created in the GUI by configuring the necessary parameters. 

<table><tr><td>Schedule</td><td>The time frame that is applied to the policy. This can be something as simple as a time range that the sessions are allowed to start, such as between 8:00 AM and 5:00 PM. Something more complex like business hours that include a break for lunch and time of the session's initiation may need a schedule group because it will require multiple time ranges to make up the schedule.</td></tr><tr><td>Incoming interface (s)</td><td>This is the interface or interfaces by which the traffic is first connected to the FortiGate unit. The exception being traffic that the FortiGate generates itself. This is not limited to the physical Ethernet ports found on the device. The incoming interface can also be a logical or virtual interface such as a VPN tunnel, a Virtual WAN link, or a wireless interface.
The FortiLink interface cannot be added into a firewall policy in the GUI. Instead, when you need to apply the FortiLink interface as a source, such as when you want to allow access to a syslog or SNMP server, create the firewall policy from the CLI.</td></tr><tr><td>Outgoing interface (s)</td><td>This is the interface or interfaces used by traffic leaving a port once it has been processed by the firewall. Similar to incoming interfaces, it is not limited to only physical interfaces.</td></tr><tr><td>Source address(es)</td><td>The addresses that a policy can receive traffic from can be wide open or tightly controlled. For a public web server that the world at large should be able to access, the best choice will be all. If the destination is a private web server that only the branch offices of a company should be able to access, or a list of internal computers that are the only ones allowed to access an external resource, then a group of preconfigured addresses is the better strategy</td></tr><tr><td>User/group</td><td>This parameter is based on a user identity that can be from a number of authentication authorities. It will be an account or group that has been set up in advance that can be selected from the drop down menu. The exception to this is the feature that allows the importing of LDAP Users. When the feature is used, a small wizard window will appear to guide the user through the setup. The caveat is that the LDAP server object in the User &amp; Authentication &gt; LDAP Servers section has to be already configured to allow the use of this import feature.</td></tr><tr><td>Destination address(es)</td><td>In the same way that the source address may need to be limited, the destination address can be used as a traffic filter. When the traffic is destined for internal resources, the specific address of the resource can be defined to better protect the other resources on the network. One of the specialized destination address options is to use a Virtual IP address. If the destination address doesn’t need to be internal, you can define policies that are only for connecting to specific addresses on the Internet.</td></tr><tr><td>Internet service(s)</td><td>In this context, an Internet service is a combination of one or more addresses and one or more services associated with a service found on the Internet such as an update service for software.</td></tr><tr><td>Service</td><td>The services chosen represent the TCP/IP suite port numbers that will most commonly be used to transport the named protocols or groups of protocols. This is different than Application Control which looks more closely at the packets to determine the actual protocol used to create them.A case where either side can initiate the communication, like between two internal interfaces on the FortiGate unit, would be a more likely situation to require a policy for each direction.</td></tr></table>

# Displaying logic between firewall policy objects in the GUI

The FortiOS GUI can display the logical AND relationship in firewall policies between source and destination objects, including security posture tags when enabled, to help you configure firewall policies. 

# To display the logic in firewall policies in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy, and click Create New. The Create New Policy pane opens. 

2. In the Source & Destination section, click Show Logic. 

l The labels Any of and And any of appear to clarify how the objects are used to match traffic. The And any of label indicates a logical AND relationship between the objects. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/34b595cfcc51c9feb6004c07f118ad884e7eca181004ec0737aa04cc54aad9d0.jpg)


# 3. Enable Security posture tag:

l The labels And any of appear, indicating a logical AND relationship between the two security posture tag objects. 

l The first security posture tag group is required when Security posture tag is enabled and is considered the primary tag group. 

l A second security posture tag group is optional when Security posture tag is enabled and is considered the secondary tag group. 

l Within each of the tag groups, there is a logical OR relationship between the tags when multiple tags are used. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/67dcf17e7b8f8016e759d04f3614056dc1db0521378f5a486efc3123c29c53de.jpg)


4. In the Destination list, select one or more destinations to display And any of between the Destination and Service fields. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/3087a80ea72dfa6b17e3e3239e105e7f6d7abbae76c4f3e842734a8be7787517.jpg)


Following is the logic of using the mandatory and optional fields in the Source & Destination section, based on the following configurations: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/722586083273f39e1fbc72c2b8d6eeab7015c3eb9bf581c76f14476452e0712d.jpg)


Traffic must match all criteria below: 

l Any Source: either Windows-Client OR Mac-Clients 

l Any User/group: either LDAP-Administrator, LDAP-Finance, OR LDAP-Sales 

l The primary Security posture tag: Non-Critical 

l Any secondary security posture tags: either all_registered_clients OR Domain-Users 

l Any Destination: either Webserver1 OR Webserver2 

l Any Service: Either DNS, HTTP, OR HTTPS 

# Enabling advanced policy options in the GUI

Advanced policy options can be enabled so that you can configure the options in the GUI. 

# To enable advanced policy options:

```txt
config system settings set gui-advanced-policy enable end 
```

Advanced policy options are now available when creating or editing a policy in the GUI: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/89979ea9f04b04573a0520f76b1871eec27b295b308d66a6498a72cfe4466085.jpg)


# To enable configuring TCP sessions without SYN:

```txt
config system settings set tcp-session-without-syn enable end 
```

TCP sessions without SYN can now be configured when creating or editing a policy in the GUI: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/e078278c0bddb94679851fd345091deee3736bb972ab5ec07d4fa3ed55cdca10.jpg)


# Inspection mode per policy

When configuring a firewall policy, you can select a Flow-based or Proxy-basedInspection Mode. The default setting is Flow-based. 

# To configure inspection mode in a policy:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Create a new policy, or edit an existing policy. 

# 3. Configure the policy as needed.

a. If you change the Inspection Mode to Proxy-based, the Proxy HTTP(S) traffic option displays. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/3c54fdf2a90ad7120f683b2e0ec9f46598c96a26f85259364a53000d35c57e49.jpg)


b. In the Security Profiles section, if no security profiles are enabled, the default SSL Inspection is noinspection. If you enable any security profile, the SSL Inspection should be changed certificateinspection, deep-inspection, or a custom inspection profile. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/6c4617d0a727573dfc09026d591e57a20d4c9d3060b54f5ffa488360a4bb9cc7.jpg)


# To see the inspection mode changes using the CLI:

```tcl
config firewall policy  
edit 1  
set srcintf "wan2"  
set dstintf "wan1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always" 
```

```txt
set service "ALL" set inspection-mode proxy set nat enable next end 
```

To see the HTTP and SSH policy redirect settings when inspection mode is set to proxy using the CLI: 

```txt
config firewall policy  
edit 1  
set srcintf "wan2"  
set dstintf "wan1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set inspection-mode proxy  
set http-policy-redirect enable  
set ssh-policy-redirect enable  
set nat enable  
next  
end 
```

To see the default SSL-SSH policy set to no inspection using the CLI: 

```txt
config firewall policy edit 1 show fu | grep ssl-ssh-profile set ssl-ssh-profile "no-inspection" next end 
```

# Add Policy change summary and Policy expiration to Workflow Management

Two options, Policy change summary and Policy expiration, are included in Workflow Management. Policy change summary enforces an audit trail for changes to firewall policies. Policy expiration allows administrators to set a date for the firewall policy to be disabled. 

There are three states for the Policy change summary: 

l Disable: users will not be prompted to add a summary when editing a policy. 

l Required: the Policy change summary will be enabled and will require users to add a summary when editing or creating a firewall policy. 

l Optional: the Policy change summary will be enabled but users can leave the summary empty, if preferred, when editing or creating a firewall policy. 

There are three states for Policy expiration: 

l Disable: the firewall policy will not expire. This is the default setting for Policy expiration. 

l Default: the firewall policy will expire after the default number of days. 

l Specify: the firewall policy will expire at a set date and time. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/c532791f2d1e35f445704eff885b2ee29f174aca9942392ccb14f90699d33983.jpg)


The default value for Policy expiration is 30 days. This number can be changed in the CLI or in System $>$ Settings in the GUI to any value between zero and 365 days. If the default value is set to zero, the Default state will disable the Policy expiration. 

# To configure the firewall policy change summary and default expiration in the GUI:

1. Go to System $>$ Feature Visibility. 

2. Enable Workflow Management. 

3. Click Apply. 

4. Go to System $>$ Settings. 

5. In the Workflow Management section, set Policy change summary to Required. Policies expire by default is enabled by default with an Expire after value of 30. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1952e98311335300b082e07bd7d0678cb9a2474da79d5d58d9b905068275f8ba.jpg)


6. Click Apply. 

# To configure firewall policy expiration in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Name the policy and configure the necessary parameters. 

3. Set Policy expiration to Specify. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9a7f8b52225e30693cf1eec654e1dd655d63061002b2b2fe4e02d19dc33dc5c3.jpg)


4. Select the date and time for the policy to expire from the Expiration date fields. 

5. Click OK. The Workflow Management - Summarize Changes pane opens. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/59cb9349ea104b24d7ec2fc080d7d7492ae791c8a9d8b399bcf202f469e64a24.jpg)


6. In the Change summary field, enter details about the changes made to the policy. These details can be referred to later for auditing purposes. 

7. Click OK. 

# To configure the firewall policy change summary in the CLI:

```txt
config system settings set gui-enforce-change-summary {disable | require | optional} end 
```

# To configure the policy expiration default value in the CLI:

```txt
config system settings set default-policy-expiry-days <integer> end 
```

# To configure firewall policy expiration in the CLI:

```ruby
config firewall policy edit <id> set policy-expiry{enable|disable} set policy-expiry-date<YYYY-MM-DD HH:MM:SS> next   
end 
```

Policy change summaries are used to track changes made to a firewall policy. The Audit Trail allow users to review the policy change summaries, including the date and time of the change and which user made the change. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/498e7997b45fe86c30a43f8e4958fb4b05012c02149646d3e7a2933dacbcc224.jpg)


The Audit Trail is only supported by FortiGate models with disk logging. 

# To review the audit trail in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Select the policy you want to review and click Edit. 

3. In the right-side banner (or on the Info tab if shown), click Audit Trail. The Audit trail for Firewall Policy pane opens and displays the policy change summaries for the selected policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/0b80eb6dfd77f489c7ddb19a0c8f77188b46c5ac13956f53e72d11e29d6b96fe.jpg)


4. Select an entry to review the details of the change made. 

5. When you are done reviewing the Audit Trail, click Close. 

6. Click Cancel to exit the Edit Policy page. 

# Configurations in the CLI

Firewall policies can be created in the CLI by configuring the necessary parameters. See Configurations in the GUI on page 1687 for more information on the various parameters. 

<table><tr><td>Parameter</td><td>Definition</td></tr><tr><td>srcintf</td><td>Incoming (ingress) interface.</td></tr><tr><td>dstintf</td><td>Outgoing (egress) interface.</td></tr><tr><td>srcaddr</td><td>Source IPv4 address and address group names.</td></tr><tr><td>dstaddr</td><td>Destination IPv4 address and address group names.</td></tr><tr><td>internet-service</td><td>Enable/disable use of Internet Services for this policy. If enabled,destination address and service are not used.</td></tr><tr><td>schedule</td><td>Schedule name.</td></tr><tr><td>service</td><td>Service and service group names.</td></tr><tr><td>anti-replay</td><td>Enable/disable checking of TCP flags per policy.</td></tr><tr><td>match-vip</td><td>Enable/disable matching of VIPs when used in a policy with a deny action.</td></tr><tr><td>auto-asic-offload</td><td>Enable/disable hardware acceleration. Available on select FortiGate models with Secure Processing Unit (SPU) hardware only.</td></tr><tr><td>tcp-mss-sender</td><td>Sender TCP maximum segment size (MSS).</td></tr><tr><td>tcp-mss-receiver</td><td>Receiver TCP maximum segment size (MSS).</td></tr><tr><td>session-ttl</td><td>Time-to-live (TTL) in seconds for session accepted by this policy.</td></tr></table>

# Firewall anti-replay option per policy

When the global anti-replay option is disabled, the FortiGate does not check TCP flags in packets. The per policy anti-replay option overrides the global setting. This allows you to control whether or not TCP flags are checked per policy. 

# To enable the anti-replay option so TCP flags are checked using the CLI:

```txt
config firewall policy edit 1 set name"policyid-1" set srcintf"wan2" set dstintf"wan1" set srcaddr "all" set dstaddr "all" set action accept set schedule"always" set service"ALL" set anti-replay enable set logtraffic all set nat enable next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/2fba7e9335bd668412b21d0cffcd41b8072c7bc424b91d70afb19bfed9edf0b3.jpg)


If the source IP address is either on the same network as or on a different subnet from the firewall's interface that will do the traffic redirection: 

l If allow-traffic-redirect is enabled, then the traffic will be redirected without the need for a policy, based only on the routing decision. 

l If allow-traffic-redirect is disabled, then the traffic must be matched by an IPv4 policy before being forwarded over the same interface that it entered on. If no IPv4 policy matches the traffic, then it will match the implicit deny policy and will be dropped. 

config system global set allow-traffic-direct $\cdot$ disable} end 

When an IPv4 policy is needed to forward the traffic over the same interface that it came from, then anti-replay must be disabled for TCP traffic so that the traffic will not be dropped as replayed traffic. 

Starting in FortiOS 7.6.5, allow-traffic-redirect is disabled by default. After upgrading, the setting will be disabled, even if it was enabled before the upgrade. 

# Deny matching with a policy with a virtual IP applied

Preventing hosts with specific source addresses from accessing a server behind the FortiGate may be required in some cases. For this scenario, you should have previously configured a firewall policy with a virtual IP (VIP) object applied to it to allow such access. See Destination NAT on page 1784 for details. 

When denying traffic destined for a typical firewall policy without a VIP applied, you would simply configure a new firewall policy with an action of deny and with specific source addresses above the firewall policy that you want to prevent these hosts from accessing. However, the FortiGate matches firewall policies with VIPs applied differently than typical firewall policies. Policies with VIPs applied have priority over typical firewall policies. 

Therefore, to block specific source traffic destined for a firewall policy specified with an action of accept and with a VIP applied, you should configure set match-vip enable on the firewall policy with a deny action that has been configured to match traffic before the firewall policy with the VIP applied. By default, new deny action firewall policies have match-vip enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/e69b2638dc7ea0dfeba966b69ac46c1b223c567c49df99f8d6e90502ab74ed95.jpg)


If the policy action is set to accept, match-vip cannot be enabled. 


To block VIP traffic in a deny policy:


```txt
config firewall policy  
edit 1  
set name"deny-policy-1"  
set srcintf "wan1"  
set dstintf "lan1"  
set srcaddr "src-hosts-to-deny-access"  
set dstaddr "all"  
set action "deny"  
set schedule "always"  
set service "all"  
set match-vip enable  
next  
edit 2  
set name"vip-policy-1"  
set srcintf "wan1"  
set dstintf "lan1"  
set srcaddr "all"  
set dstaddr "vip-object-1"  
set action "accept"  
set schedule "always"  
set service "ALL"  
next  
end 
```

Alternatively, to block access to a firewall policy with a VIP applied, you can configure a new VIP object configured with set src-filter <range>. Configure a new firewall policy with a deny action and with this new VIP applied, and then configure this policy to match traffic before the firewall policy with the same VIP applied with an action of accept. In this case, the firewall policy can simply have set match-vip disable. 

# To specify a VIP with source addresses specified with a deny policy:

```txt
config firewallallvip edit“vip-with-srcaddr-to-deny” 
```

```txt
setextip"10.1.100.199" setextintf"wan1" setmappedip"172.16.200.55" setsrc-filter"1.1.1.1/24" next   
end   
config firewall policy edit 3 set name "deny-policy-3" set srcintf"wan1" set dstintf"lan1" set srcaddr"all" setdstaddr"vip-with-srcaddr-to-deny" set action"deny" set match-vip disable set schedule"always" set service"ALL" next edit 2 set name "vip-policy-1" set srcintf"wan1" set dstintf"lan1" set srcaddr"all" setdstaddr"vip-object-1" set action"accept" set match-vip disable set schedule"always" set service"ALL" next   
end 
```

# Hardware acceleration

Hardware acceleration is supported on select FortiGate devices and is enabled by default on all firewall policies to ensure optimal performance when processing network traffic traversing the FortiGate. See the Hardware Acceleration Reference Manual for details. 

Typically, hardware acceleration on a specific firewall policy is disabled for one of two purposes: 

l To allow CLI commands such as the packet sniffer and debug flow to display all traffic matching the policy since traffic offloaded by SPU hardware on a FortiGate device is not visible by those CLI tools. 

l To troubleshoot any possible issues arising by using hardware acceleration. 

# To disable hardware acceleration in an IPv4 firewall policy:

```txt
config firewall policy edit1 set auto-asic-offload disable next end 
```

# To disable hardware acceleration in an IPv6 firewall policy:

```txt
config firewall policy6 edit 1 set auto-asic-offload disable next end 
```

# To disable hardware acceleration in a multicast firewall policy:

```txt
config firewallmulticast-policy edit1 setauto-asic-offload disable next end 
```

# TCP Maximum Segment Size (MSS)

The TCP maximum segment size (MSS) is the maximum amount of data that can be sent in a TCP segment. The MSS is the MTU size of the interface minus the 20 byte IP header and 20 byte TCP header. By reducing the TCP MSS, you can effectively reduce the MTU size of the packet. 

The TCP MSS can be configured in a firewall policy, or directly on an interface. See Interface MTU packet size on page 209 for details on configuring TCP MSS directly on an interface. 

# To configure TCP MSS in a firewall policy:

```txt
config firewall policy  
edit <policy ID>  
set srcintf "internal"  
set dstintf "wan1"  
set srcaddr "10.10.10.6"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set tcp-mss-sender 1448  
set tcp-mss-receiver 1448  
next  
end 
```

# Adjusting session time-to-live (TTL)

A session is a communication channel between two devices or applications across the network. Sessions allow FortiOS to inspect and act on a sequential group of packets in a session all at once instead of inspecting each packet individually. Each session has an entry in the session table that includes important information about the session. 

The session time-to-live (TTL) parameter determines how long a session of a particular protocol such as TCP, UDP, or ICMP remains in the session table. To ensure proper operation of some devices or 

applications, the session TTL parameter may need to be increased or decreased to allow sessions to remain active in the session table for a longer or shorter duration, respectively. 

# To configure a modified session TTL in a firewall policy:

```txt
config firewall policy  
edit <policy ID>  
set srcintf "internal"  
set dstintf "wan1"  
set srcaddr "10.10.10.6"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set session-ttl 1800  
next  
end 
```

The session TTL can be set to zero or never to ensure a session never times out. See No session timeout on page 1836 for details. 

Session TTL should only be set to zero or never after careful consideration of: 

l The connected device’s or application’s requirements for sessions to always stay alive 

l The expectation that a connected device or application will use the same session determined by traffic using a fixed source port, fixed destination port, fixed source IP address, and fixed destination IP address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/f97d1f2309a759a3565e6e2012938e5021a286e70ee336c9e36399ed7dd1108b.jpg)


When session TTL is set to zero or never, then sessions will not be cleared from the session table or expire after a specified time unless the CLI commands diagnose system session filter <filter> and diagnose system session clear are used. If this setting is used in the case when traffic through a firewall policy can generate numerous unique sessions, then this may have unintended consequences to the FortiGate’s memory usage and performance due to the session table constantly growing and not clearing out idle sessions. 

# To disable session TTL in a firewall policy:

```txt
config firewall policy  
edit <policy ID>  
set srcintf "internal"  
set dstintf "wan1"  
set srcaddr "10.10.10.6"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set session-ttl never  
next  
end 
```

# Policy views

In Policy & Objects policy list pages, there are three policy views: Interface Pair View, Sequence Grouping View, and By Sequence. For large policy tables (thousands of policies), the By Sequence view will load the fastest. 

Interface Pair View displays the policies in the order that they are checked for matching traffic, grouped by the pairs of incoming and outgoing interfaces in collapsible sections. The Interface Pair View can be used when a policy is configured with multiple interfaces. Right-click on any pair name and click Expand All or Collapse All to expand or collapse all of the pairs. 

When a policy is inserted, the Incoming and Outgoing interfaces are automatically filled in, and you can confirm the location of the new policy in the right-side gutter before clicking OK to insert the policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d82166099955160c8fc8b7aaad8c0f7184fab2ad0c92d731e829ac6a899a8326.jpg)


When a single policy is selected, an inline menu opens below the row. The More dropdown menu includes the same expanded list of options that are available in the right-click menu. When multiple policies are selected, the top menu bar changes to show buttons that are applicable to the multiple selections and you can click View selected to show only the selected policies on the page. 

By Sequence displays policies in the order that they are checked for matching traffic without any grouping. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/4050e4f99cc4dab45d920e520e7c078ca8421e4028764ee19b6916044a1149aa.jpg)


Policies can then be moved by their policy ID before or after another specified policy ID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/c3bfcdcbe4a10f7e989f3b75efdfe71e457be223dbb9e334181cfcf3251e2bf8.jpg)


Moving policies by ID is only available when viewing the Firewall Policy page in By Sequence or Sequence Grouping View. 

# To move a policy by policy ID:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Select the policy you want to move. 

3. Select More $>$ Move by ID. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/f110e26a322531acaff05c4fd63604b5b42ee7e20233698f8bc102f1017ef880.jpg)


The Move by ID pane is displayed. 

4. Define the new location of the policy: 

a. Select whether the policy should be moved Above or Below the policy ID you will define in the next step. 

b. In the Destination policy ID field, enter the ID of the destination policy or select it from the dropdown menu. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1d61972b6f9201cdcbb91b0fc0cc39f35fca531c361a91d8570af9c61559d02c.jpg)


5. If you do not want to automatically view the new location of the policy, disable Jump to policy after move. This feature is enabled by default. 

6. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/4f86a657c8faecd0519fcc44d15c5b1f61e4a8279df5aef463f46891b5d6de1b.jpg)


If Workflow Management is enabled in System $>$ Feature Visibility, the Workflow Management - Summarize Changes pane is displayed. Enter a Change summary then click OK to continue. 

The policy will be moved to the new location. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/a30e07ec7d844674be45d2613b55dd63d328bf3ca349c5382f752a5841e2b7df.jpg)


# Filtering on policy list statistics

Statistics filtering on mutable policy lists allows users to refine policies based on key metrics such as Bytes, Packets, Hit Count, and Last Used. Statistics filters have been implemented in the Firewall Policy, SSL Inspection & Authentication Policy, and Security Policy pages. However, the available filters differ depending on the page. 

This provides more precise control for identifying high-impact or frequently used policies, improving efficiency in policy management and troubleshooting. 

The following example demonstrates filtering the firewall policies table so that only policies with traffic greater than or equal to 40 MB are displayed. 

# To filter the policy list based on policy statistics:

1. Go to Policy & Objects $>$ Firewall Policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5675cafd6af4893bcc371a4c42bcf63bbb7974d736ef53acd09e3d0334a6696c.jpg)


2. In the Search field, select the $^ +$ . The Filterable Columns list is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/b5c0b435688bf3ee36275a6a7d122c282a36b0e81ef2e795b355875151ae2435.jpg)


# 3. Select Bytes. A filter definitions dialog is displayed.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/cf613450c34b0b13d873143383815c2d65423aeb2a5952725823dd9923d0a452.jpg)


# 4. Define the filter parameters:

a. Select $> =$ to define the parameter range. 

b. Enter 40 into the value field. 

c. Select the unit dropdown list and select MB. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1b4fad57ee46ee716192b62c13d1276fe49f94f6e6c0fb75495ed1d1d67669f2.jpg)


# 5. Click Apply. The filter parameters will be applied to the table.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/86f4f13d0cb013b981b9fd61c4899a3a0e4ab0d63501cb4f31eff6684643634f.jpg)


# Policy match

Firewall policy match is based on the Source_interfaces/Protocol/Source_Address/Destination_Address that matches the source-port and dst-port of the protocol. Use this tool to find out which policy matches specific traffic from a number of policies. After completing the match, the matching firewall policy is highlighted on the policy list page. 

The Policy match tool has the following requirements: 

l Transparent mode does not support policy match function. 

l When executing the policy match, you need to confirm whether the relevant route required for the policy work already exists. 

# Sample configuration

This example uses the TCP protocol to show how policy match works: 

1. On a Policy & Objects policy list page, click Policy match and enter the traffic parameters. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/8de9e2686f5eed36aab5ea525603b5c24a361a398ed7c60e82ade9ca498fc81d.jpg)


2. Click Find matching policy to display the policy match results. 

# Services

Services represent typical traffic types and application packets that pass through the FortiGate. Services include the service protocol type (TCP, UDP, ICMP, and so on), address, category, and logical destination port. Services can then be applied in a firewall policy to represent the TCP/IP suite port numbers that will most commonly be used to transport the named protocols or groups of protocols. Likewise, security profiles use service definitions to match session types. 

The following services are available: 

l Predefined services on page 1708 

l Custom services on page 1710 

l Service groups on page 1711 

# Predefined services

Firewall policies can be configured with default, predefined services that have been created for common traffic types. Predefined services can be edited, cloned, and deleted from the Policy & Objects $>$ Services list. Cloning a services allows you to create a copy of the service parameters and edit it to create a similar service while still maintaining the existing service. 

# To clone a service:

1. Go to Policy & Objects $>$ Services. 

2. Go to the Services tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/adb084ecc4b776cbfaa8212a39e38dc8af594b8e70abd07f6b6aac398a7a9dce.jpg)


3. Select the service you want to clone. 

4. Click Clone. The New Service page is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/b1a7259ccf17aaa3403667a67adced6e477ab33375114e27f3318c8f07d08909.jpg)


5. Edit the service details as needed. 

6. Click OK. 

# To edit a service:

1. Go to Policy & Objects $>$ Services. 

2. Go to the Services tab and select the service that you need to edit. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1eb8a9d6e2edad64e983dee30006c78b81a5769e9622317ae44b23b9fe1a443d.jpg)


3. Click Edit. The Edit Service page is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/59caf926dc450bd63136ef591c82281c106f59bf9c1964e81d205a30566bee4f.jpg)


4. Edit the service details as needed. 

5. Click OK. 

# Custom services

You can create new, customized services in the Policy & Objects $>$ Services page and the CLI. When creating a custom service, the ports, IP addresses, and protocols must be known for proper configuration. Once a service has been created, it must be applied to a firewall policy to take effect. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/033cdf4069dc93849d366993ea89dee4635b2e5b9f62c4cc9009ba0af3802624.jpg)


Custom services can also be created while configuring a new firewall policy. 

# To configure a custom service in the GUI:

1. Go to Policy & Objects $>$ Services. 

2. Go to the Services tab and click Create new. 

3. Configure the service parameters as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/ec92c8665a444c1614cf2625047f06b653905e47c8eccdb0fd7e0c1b0f61a0d8.jpg)


# 4. Click OK.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/4d89d5a3aa21cbd9f772b8ae9be5c237e74d4954b900a3ddc30db5e54011a2b5.jpg)


Custom services can be configured in the CLI for TCP/UDP/UDP-Lite/SCTP, ICMP, ICMP6, and IP protocols. Service parameters are dependent on the protocol type. See config firewall service custom in the CLI Reference guide for more information. 

# To configure a custom service in the CLI:

```txt
config firewallservicecustom edit<name> setprotocolTCP/UDP/UDP-Lite/SCTP set tcp-portrange <destination port range> set udp-portrange <destination port range> set udplite-portrange <destination port range> set sctp-portrange <destination port range> next   
end 
```

# Service groups

Service groups are a collection of services and other service groups, allowing multiple services to be applied in a firewall policy at once. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/af4cebd223ce63e05119d01469b15b0e7e097a6f5ec4ad8b8f6310d0f9aabfaf.jpg)


Service groups can be cloned and edited in the Service Groups tab using the same process as services. See Predefined services on page 1708. 

# To configure a service group in the GUI:

1. Go to Policy & Objects $>$ Services. 

2. Go to the Service Groups tab and click Create new. The New Service Group page is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/6e2bbcdb044e229fd4eafc3f713e484ede3bdb96d3a5c2af1c5e72e24594f1a6.jpg)


3. Enter the Name of the group. 

4. (Optional) Enter a comment and select a color for the service group. 

5. Select the group type. 

6. Click the Members field and select the services and service groups to include in the group. 

7. Click OK. 

# To configure a service group in the CLI:

```txt
config firewalll service group edit<name> set fabric-object{enable| disable} set member<service name1>,<service name2> set proxy{enable| disable} next   
end 
```

# NGFW policy

Profile-based next-generation firewall (NGFW) mode is the traditional mode where you create a profile (antivirus, web filter, and so on) and then apply the profile to a policy. 

In policy-based NGFW mode, you allow applications and URL categories to be used directly in security policies, without requiring web filter or application control profiles. However, it is possible to select and apply web filter URL categories and groups. 

In policy-based mode: 

l Central NAT is always enabled. If no Central SNAT policy exists, you must create one. See Central SNAT on page 1768 for more information. 

l Pre-match rules are defined separately from security policies, and define broader rules, such as SSL inspection and user authentication. 

l The IPsec wizard is not supported. 

l Only flow mode security profiles are supported; no proxy-based inspection. 

l These profiles can be configured in the GUI: 

l AntiVirus 

l Web Filter 

l DNS Filter 

l Intrusion Prevention 

l File Filter 

l Email Filter 

l Virtual Patching 

l These profiles can only be configured in the CLI: 

l DLP 

If your FortiGate operates in NAT mode, rather than enabling source NAT in individual NGFW policies, go to Policy & Objects $>$ Central SNAT and add source NAT policies that apply to all matching traffic. In many cases, you may only need one SNAT policy for each interface pair. 

The NGFW mode is set per VDOM, and it is only available when the VDOM inspection mode is flow-based. You can operate your entire FortiGate or individual VDOMs in NGFW policy mode. The application default port can be set as a service port in the NGFW mode using the default-app-port-as-service option. 

Inspection mode is configured on a per-policy basis in NGFW mode. This gives you more flexibility when setting up different policies. 

In NGFW mode, administrators can configure a security policy in learn mode to monitor traffic. See Learn mode in security policies in NGFW mode on page 1724 for more information. 

# Other limitations

l When a change is made to a policy, existing sessions are not re-evaluated; only new sessions are reevaluated. 

l In the Security Policy view, there is no Policy match option. 

l No Application signature page. 

l Some application signatures requiring large scan-range are not supported. 

l Webfilter FortiGuard Category based configurations are configured directly in the Security Policy. There are no options to configure the actions Warning or Allow user to override block categories. 

l No Web Profile overrides. 

l No Workflow mode. 

l No support for HA session pickup upon HA failover. 

l No support for configuring a static URL filter directly within the security policy. 

# Enabling policy-based NGFW mode

# To enable policy-based NGFW mode without VDOMs in the GUI:

1. Go to System $>$ Settings. 

2. In NGFW Mode, select Policy-based. 

3. Click Apply. 

# To enable policy-based NGFW mode with VDOMs in the GUI:

1. Go to System $>$ VDOM . 

2. Double-click a VDOM to edit the settings. 

3. In NGFW Mode, select Policy-based. 

4. Click OK. 

To enable policy-based NGFW mode without VDOMs in the CLI: 

```txt
config system settings set ngfw-mode policy-based end 
```

To enable policy-based NGFW mode with VDOMs in the CLI: 

```txt
config vdom  
edit <vdom>  
    config system settings  
    set ngfw-mode policy-based  
    end  
    next  
end 
```

# Hit count

When you edit a security policy, you can view the hit count for the last seven days. The hit count offers a rolling tally of how many times over the previous seven days a policy has been triggered, providing comprehensive, dynamic insight into policy usage patterns. 

# To view the hit count in the GUI:

1. Go to Policy & Objects $>$ Security Policy. 

2. Select a security policy, and click Edit. The Last 7 Days chart displays the hit count for the policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7c9a7ae6707ffa908c1669b6b2e522f3c0f8e68589008f70105024bcd837c7b3.jpg)


# To view the hit count in the CLI:

1. Check the hit counter for a policy. The following example checks the hit count for the security policy with ID 1: 

```txt
diagnose ips pme policy stats [357] vdom:2 policy:1 "" first hit: 2024-06-26 10:22:56 last hit: 2024-07-03 10:28:38 hit count: 6 (1 0 0 1 1 1 1 1) 
```

# Security and SSL Inspection & Authentication policies

Security policies work with SSL Inspection & Authentication policies to inspect traffic. To allow traffic from a specific user or user group, both Security and SSL Inspection & Authentication policies must be configured. A default SSL Inspection & Authentication policy with the certificate-inspection SSL Inspection profile is preconfigured. Traffic will match the SSL Inspection & Authentication policy first. If the traffic is allowed, packets are sent to the IPS engine for application, URL category, user, and user group match, and then, if enabled, UTM inspection (antivirus, IPS, DLP, and email filter) is performed. 

SSL Inspection & Authentication policies are used to pre-match traffic before sending the packets to the IPS engine: 

l There are no schedule or action options; traffic matching the policy is always redirected to the IPS engine. 

l SSL inspection, formerly configured in the VDOM settings, is configured in an SSL Inspection & Authentication policy. 

l Users and user groups that require authentication must be configured in an SSL Inspection & Authentication policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/5069b5546d847f34b97448eaf7c23839410f85e712aff72500f010e61217992c.jpg)


Security policies work with SSL Inspection & Authentication policies to inspect traffic: 

l Applications and URL categories can be configured directly in the policy. 

l Users and user groups that require authentication must also be configured in a security policy. 

l The available actions are Accept or Deny. 

l The Service option can be used to enforce the standard port for the selected applications. 

l UTM inspection is configured in a security policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/92b007aaea7cec679faeb0e4b0322c2f989c817cd2b056d3fa07cd35b8fd807f.jpg)


# To configure policies for Facebook and Gmail access in the CLI:

1. Configure an SSL Inspection & Authentication policy: 

```txt
config firewall policy edit 1 set name"Policy-1" set srcintf"port18" set dstintf"port17" set srcaddr"all" set dstaddr"all" set service "ALL" set ssl-ssh-profile "new-deep-inspection" set groups"Dev"HR"QA"SYS" next end 
```

2. Configure security policies: 

```txt
config firewall security-policy edit 2 set name"allow-QA-Facebook" set srcintf "port18" set dstintf "port17" set srcaddr "all" set dstaddr "all" set action accept set schedule"always" set application 15832 set groups"Dev"QA" next edit 4 set name"allow-QA-Email" set srcintf "port18" set dstintf "port17" set srcaddr "all" set dstaddr "all" set action accept set schedule"always" set url-category 23 set groups"QA" next end 
```

# Logs

In the application control and web filter logs, securityid maps to the security policy ID. 

Application control log: 

```txt
date=2024-06-17 time=16:35:47 logid="1059028704" type="utm" subtype="app-ctrl"  
eventtype="signature" level="information" vd="vd1" eventtime=1560814547702405829 tz=-0700"  
iid=15832 user="Jack" group="QA" srcip=10.1.100.102 dstip=157.240.3.29 srcport=56572 dstport=443  
srcintf="port18" srcintfrole="undefined" dstintf="port17" dstintfrole="undefined" proto=6  
service="P2P" direction="incoming" policyid=1 sessionid=42445 appcat="Social Media" app="Facebook"  
action="pass" hostname="external-sea1-1.xx.fbcdn.net" incidentserialno=1419629662 url="/"  
securityid=2 msg="SocialMedia: Facebook," apprisk="medium" scertcname "*.facebook.com"  
scertissuer="DigiCert SHA2 High Assurance Server CA" 
```

Web filter log: 

```html
date=2024-06-17 time=16:42:41 logid="0317013312" type="utm" subtype="webfilter" eventtype="ftgdAllow" level="notice" vd="vd1" eventtime=1560814961418114836 tz=-0700" policyid=4 sessionid=43201user="Jack" group="QA" srcip=10.1.100.102 srcport=56668 srcintf="port18" srcintfrole="undefined" dstip=172.217.3.165 dstport=443 dstintf="port17" dstintfrole="undefined" proto=6 service="HTTPS"hostname="mail.google.com" action="passthrough" requype="direct" url="/"/sentbyte=709 rcvdbyte=0 direction="outgoing" msg="URL belongs to an allowed category in policy" method="domain" cat=23 catdesc="Web-based Email" securityid=4 
```

Traffic logs: 

```txt
date=2024-06-17 time=16:35:53 logid="0000000013" type="traffic" subtype="forward" level="notice" vd="vd1" eventtime=1560814553778525154 tz=-0700" srcip=10.1.100.102 srcport=56572 srcintf="port18" srcintfrole="undefined" dstip=157.240.3.29 dstport=443 dstintf="port17" dstintfrole="undefined" poluuid="b740d418-8ed3-51e9-5a7b-114e99ab6370" sessionid=42445 proto=6 action="server-rst" user="Jack" group="QA" policyid=1 policytype="consolidated" centralnatid=1 service="HTTPS" dstcountry="United States" srccountry="Reserved" trandisp="snat" transip=172.16.200.2 transport=56572 duration=6 sentbyte=276 rcvdbyte=745 sentpkt=5 rcvdpkt=11 appid=15832 app="Facebook" appcat="Social Media" apprisk="medium" utmaction="allow" countapp=1 utmref=65531-294 
```

```txt
2: date=2024-06-17 time=16:47:45 logid="000000013" type="traffic" subtype="forward"
level="notice" vd="vd1" eventtime=1560815265058557636 tz=-0700" srcip=10.1.100.102 srcport=56668
srcintf="port18" srcintfrole="undefined" dstip=172.217.3.165 dstport=443 dstinf="port17"
dstintfrole="undefined" poluuid="b740d418-8ed3-51e9-5a7b-114e99ab6370" sessionid=43201 proto=6
action="timeout" user="Jack" group="QA" policyid=1 policytype="consolidated" centralnatid=1
service="HTTPS" dstcountry="United States" srccountry="Reserved" trandisp="snat"
transip=172.16.200.2 transport=56668 duration=303 sentbyte=406 rcvbyte=384 sentpkt=4 rcvdpkt=4
appcat="unscanned" utmaction="allow" countweb=1 utmref=65531-3486 
```

# Other NGFW policy-based mode options

You can combine Application Control and Web Filter in the same NGFW mode policy. 

The following security profiles can be used in NGFW policy-based mode: 

l AntiVirus 

l Web Filter 

l DNS Filter 

l Intrusion Prevention 

l File Filter 

l Email Filter 

l Virtual Patching 

l DLP (CLI only) 

Logging can also be enabled in security policies. 

# NGFW policy mode application default service

In NGFW policy-based mode, the application default service enforces applications running only on their default service port. The applications specified in the policy are monitored, and if traffic is detected from a nonstandard port, it is blocked, and a log entry is recorded with a port-violation event type. 

If you are not using the default ports, and need to pick specific services, select Specify to select the required services. 

# Example

In this example, the standard port is enforced for HTTPS traffic using the HTTP.Audio application. 

First, an SSL Inspection & Authentication policy is created do to traffic pre-match, and then a security policy is created to allow the HTTP.Audio application when using the default port. Fetching an MP3 file from an HTTP server using port 443 is allowed, but is blocked when using a nonstandard port, such as 8443. 

# To enforce the HTTP.Audio application using the default port in the GUI:

1. Create a new SSL Inspection & Authentication policy, or use the default policy. 

2. Go to Policy & Objects $>$ Security Policy, and click Create New. 

3. Enter a name for the policy, such as allow_HTTP.Audio. 

4. Configure the ports as needed. 

5. Set Service to App Default. 

6. In the Application field, select HTTP.Audio. 

7. Set the Action to Accept. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/d53a005b155e308519660e98b2f040adefe1b96c9a115f13033b00e594664b90.jpg)


8. Click OK. 

# To enforce the HTTP.Audio application using the default port in the CLI:

1. Create a firewall policy: 

```tcl
config firewall policy edit 1 set name "consolidated_all" set srcintf "port13" set dstintf "port14" set srcaddr "all" set dstaddr "all" set service "ALL" 
```

```txt
set ssl-ssh-profile "new-deep-inspection" next end 
```


2. Create a security policy:


```txt
config firewall security-policy edit 1 set name"allow(HTTP.Audio" set srcintf"port13" set dstintf"port14" set srcaddr "all" set dstaddr "all" set enforce-default-app-port enable set action accept set schedule"always" set logtraffic all set application 15879 next end 
```

The application logs show logs with an event type of port-violation for traffic on port 8443 that is blocked, and an event type of signature for traffic on port 443 that is allowed. 

Blocked: 

```html
2: date=2024-06-18 time=16:15:40 logid="1060028736" type="utm" subtype="app-ctrl" eventtype="port-violation" level="warning" vd="vd1" eventtime=1560899740218875746 tz=-0700" appid=15879 srcip=10.1.100.22 dstip=172.16.200.216 srcport=52680 dstport=8443 srcintf="port13" srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" proto=6 service="HTTPS" direction="incoming" policyid=1 sessionid=5041 appcat="Video/Audio" app="HTTP.Audio" action="block" hostname="172.16.200.216" incidentserialno=1906780850 url="/app_data/story.mp3" securityid=2 msg="Video/Audio: HTTP.Audio," apprisk="elevated" 
```

Allowed: 

```html
1: date=2024-06-18 time=16:15:49 logid="1059028704" type="utm" subtype="app-ctrl"
eventtype="signature" level="information" vd="vd1" eventtime=1560899749258579372 tz=-0700"
appid=15879 srcip=10.1.100.22 dstip=172.16.200.216 srcport=54527 dstport=443 srcintf="port13"
srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" proto=6 service="HTTPS"
direction="incoming" policyid=1 sessionid=5064 appcat="Video/Audio" app="HTTP.AUDIO" action="pass"
hostname="172.16.200.216" incidentserialno=1139663486 url="/app_data/story.mp3" securityid=2
msg="Video/Audio: HTTP.Audio," apprisk="elevated" 
```

# Add option to set application default port as a service port

The default-app-port-as-service option can be used in NGFW mode to set the application default port as a service port. This allows applications to match the policy and be blocked immediately the first time that 

traffic hits the firewall. When this option is enabled, the NGFW policy aggregates the ports used by the applications in the policy and performs a pre-match on the traffic. 

```txt
config system settings set default-app-port-as-service {enable | disable} end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/b972041f4c1de902da92c770df44336f124472b9b7436b9c6cd96532e60e79ae.jpg)


This option can be configured on a per-VDOM level. 

This setting is enabled by default on new installations. When upgrading, the setting is disabled to retain the previous behavior. 

# To configure the application default port as service port:

1. Configure the VDOM settings: 

```txt
config system settings  
set vdom-type traffic  
set opmode nat  
set ngfw-mode policy-based  
set block-land-attack disable  
set default-app-port-as-service enable  
set application-bandwidth-tracking disable  
end 
```

2. Configure the NGFW policy: 

```txt
config firewall security-policy edit 1 set name "test" set srcintf "port2" set dstintf "port1" set srcaddr "all" set dstaddr "all" set internet-service-src disable set enforce-default-app-port enable set action accept next end 
```

# Sample logs

The following logging behavior occurs in NGFW mode with default-app-port-as-service: 

l When default-app-port-as-service and enforce-default-app-port are enabled, traffic that does not match the default port is blocked immediately. Only a traffic log is generated. 

# Log with SSH and FTP traffic:

1: date=2024-06-24 time=11:16:36 eventtime=1645730197145603994 tz="-0800" logid="0000000013" type $=$ "traffic" subtype $=$ "forward" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd="vd1" srcip=10.1.100.12 srcport=40402 srcintf="port2" srcintfrole="undefined" dstip=172.16.200.55 dstport $^ { = 2 1 }$ dstintf="port1" dstintfrole $=$ "undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=6811 proto=6 action="deny" policyid ${ } = 0$ policytype $^ { \ast = }$ "security-policy" poluuid="7ed35582-95a2-51ec-0d21- 4093cb91e67b" policyname $^ { \ast = }$ "Default" centralnatid=1 service $=$ "FTP" trandisp="snat" transip=172.16.200.4 transport $= 4 6 4 0 2$ duration ${ \tt = } 1 \theta$ sentbyte ${ } = 0$ rcvdbyte ${ } = 0$ sentpkt ${ } = 0$ rcvdpkt=0 appcat="unscanned" 

# Log with SSH and FTP traffic with port 2121:

1: date=2024-06-24 time=11:19:20 eventtime=1645730360685614031 tz="-0800" logid="0000000013" type="traffic" subtype $=$ "forward" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd="vd1" srcip=10.1.100.12 srcport=41362 srcintf="port2" srcintfrole="undefined" dstip=172.16.200.55 dstport $= 2 1 2 1$ dstintf="port1" dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=7213 proto=6 action $=$ "deny" policyid ${ } = 0$ policytype $=$ "security-policy" poluuid="7ed35582-95a2-51ec-0d21- 4093cb91e67b" policyname $^ { \ast = }$ "Default" centralnatid $^ { = 1 }$ service $=$ "tcp/2121" trandisp $=$ "snat" transip=172.16.200.4 transport $scriptstyle = 4 1 3 6 2$ duration $^ { 1 = 9 }$ sentbyte $\mathtt { \Gamma } = 6 \theta$ rcvdbyte ${ } = 0$ sentpkt $^ { = 1 }$ rcvdpkt ${ } = 0$ appcat="unscanned" 

l When default-app-port-as-service is disabled and enforce-default-app-port is enabled, traffic that does not match the default port is not blocked immediately. Application and traffic logs are generated. 

# Traffic log with SSH and FTP traffic:

1: date=2024-06-24 time=11:21:51 eventtime=1645730511325606916 tz="-0800" logid="0000000013" type="traffic" subtype $=$ "forward" level $=$ "notice" vd="vd1" srcip=10.1.100.12 srcport=40408 srcintf="port2" srcintfrole="undefined" dstip=172.16.200.55 dstport $^ { = 2 1 }$ dstintf="port1" dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=7522 proto=6 action $=$ "deny" policyid ${ } = 0$ policytype $=$ "security-policy" poluuid $=$ "7ed35582-95a2-51ec-0d21- 4093cb91e67b" policyname $^ { \ast = }$ "Default" centralnatid=1 service $=$ "FTP" trandisp="snat" transip=172.16.200.4 transport $\scriptstyle = 4 6 4 6 8$ duration $^ { = 1 4 }$ sentbyte $\mathtt { = 1 6 4 }$ rcvdbyte $\mathord {  } 1 7 1$ sentpkt $^ { = 3 }$ rcvdpkt=2 appid=15896 app $^ { 1 = }$ "FTP" appcat $=$ "Network.Service" apprisk $=$ "elevated" utmaction $=$ "block" countapp $^ { = 1 }$ utmref=65501-0 

# Application log with SSH and FTP traffic:

2: date=2024-02-24 time=11:21:39 eventtime $=$ 1645730499338228209 tz="-0800" logid="1059028705" type $=$ "utm" subtype $=$ "app-ctrl" eventtype $=$ "signature" level $=$ "warning" vd $=$ "vd1" appid=15896 srcip=10.1.100.12 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved" srcport=40408 dstport $^ { = 2 1 }$ srcintf="port2" srcintfrole $=$ "undefined" dstintf="port1" dstintfrole $=$ "undefined" proto ${ \ = } 6$ service $^ { \ast = }$ "FTP" direction="outgoing" policyid ${ } = 0$ sessionid=7522 action="block" appcat $=$ "Network.Service" app $^ { 1 = }$ "FTP" incidentserialno=188744239 msg="Network.Service: FTP" apprisk $=$ "elevated" 

# Traffic log with SSH and FTP traffic with port 2121:

1: date=2024-06-24 time=11:24:25 eventtime=1645730665235613912 tz="-0800" logid="0000000013" type $=$ "traffic" subtype $=$ "forward" level $\mathbf { \Psi } _ { \cdot } =$ "notice" vd="vd1" srcip=10.1.100.12 srcport=41366 srcintf="port2" srcintfrole="undefined" dstip=172.16.200.55 dstport $= 2 1 2 1$ dstintf="port1" dstintfrole $=$ "undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=7876 proto=6 action="deny" policyid ${ } = 0$ policytype $^ { \ast = }$ "security-policy" poluuid="7ed35582-95a2-51ec-0d21- 4093cb91e67b" policyname $^ { \ast = }$ "Default" centralnatid=1 service="tcp/2121" trandisp="snat" transip=172.16.200.4 transport=41366 duration $^ { = 1 1 }$ sentbyte $= 1 1 2$ rcvdbyte $_ { : = 1 7 1 }$ sentpkt $^ { = 2 }$ rcvdpkt=2 appid=15896 app="FTP" appcat="Network.Service" apprisk $=$ "elevated" utmaction $=$ "block" countapp $^ { 1 = 1 }$ utmref=65500-0 

# Application log with SSH and FTP traffic with port 2121:

2: date $=$ 2024-06-24 time=11:24:16 eventtime $=$ 1645730656426052412 tz="-0800" logid="1060028736" type $^ { \ast = }$ "utm" subtype $=$ "app-ctrl" eventtype $^ { \ast = }$ "port-violation" level $\mathbf { \Psi } _ { \cdot } =$ "warning" vd="vd1" appid=15896 srcip=10.1.100.12 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved" srcport=41366 dstport $= 2 1 2 1$ srcintf="port2" srcintfrole $=$ "undefined" dstintf="port1" dstintfrole $=$ "undefined" proto ${ \ = } 6$ service $^ { \ast = }$ "FTP" direction $=$ "outgoing" policyid ${ } = 0$ sessionid=7876 action="block" appcat $=$ "Network.Service" app $^ { 1 = }$ "FTP" incidentserialno=188744241 msg="Network.Service: FTP, non-default port used: 2121" apprisk $\mathbf { \varepsilon } =$ "elevated" 

# Application logging in NGFW policy mode

In NGFW policy mode, if an application, application category, or application group is selected on a security policy, and traffic logging is set to UTM or All, then application control logs will be generated. In addition, when a signature is set to the ACCEPT action under a security policy, all corresponding child signatures will be assessed and logged as well. 

Under NGFW, with default-app-port-as-service enabled, enable APP Default. The traffic which doesn't match the default port will be blocked immediately, and there is only traffic log generated. 

Under NGFW, with default-app-port-as-service disabled, enable APP Default. The traffic which doesn't match the default port will not be blocked immediately, and there is app and traffic logs generated. 

# To verify application logging:

1. Go to Policy & Objects $>$ Security Policy and configure a new policy for YouTube. 

2. Set Application to YouTube. 

3. Set Action to ACCEPT and Log Allowed Traffic to Security Events. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/dd6f4682daa63963cd40a3f123f1f54123e8d13845c9fbe0b80252634f5036f4.jpg)


4. Configure the remaining settings as required, then click OK. 

5. On a client system, play some YouTube videos. 

6. On FortiOS, go to Log & Report $>$ Security Events and view the Application Control logs. 

There are logs not only for YouTube, but also for YouTube_Video.Play, YouTube_Video.Access, and so on, as verified from the Application Name column. 

<table><tr><td>Date/Time</td><td>Source</td><td>Destination</td><td>Application Name</td><td>Action</td><td>Application User</td><td></td></tr><tr><td>2020/06/26 16:55:50</td><td>10.1.100.199</td><td>209.52.146.47 (r4----sn-uxa0n-t8gs googlevideo.com)</td><td>YouTubeVIDEOPLAY</td><td>pass</td><td></td><td>Video Play</td></tr><tr><td>2020/06/26 16:55:50</td><td>10.1.100.199</td><td>209.52.146.47 (r4----sn-uxa0n-t8gs googlevideo.com)</td><td>YouTube</td><td>pass</td><td></td><td></td></tr><tr><td>2020/06/26 16:55:50</td><td>10.1.100.199</td><td>209.52.146.47 (r4----sn-uxa0n-t8gs googlevideo.com)</td><td>YouTube_HD Streaming</td><td>pass</td><td></td><td>HD Streaming</td></tr><tr><td>2020/06/26 16:55:50</td><td>10.1.100.199</td><td>209.52.146.47 (r4----sn-uxa0n-t8gs googlevideo.com)</td><td>YouTube</td><td>pass</td><td></td><td></td></tr><tr><td>2020/06/26 16:55:49</td><td>10.1.100.199</td><td>216.58.193.78 (www.youtube.com)</td><td>YouTube_Channel_ID</td><td>pass</td><td>10.1.100.199</td><td>Channel ID: UCX</td></tr><tr><td>2020/06/26 16:55:49</td><td>10.1.100.199</td><td>209.52.189.76 (r1----sn-uxa0n-t8gl.googlevideo.com)</td><td>YouTubeVIDEOPlay</td><td>pass</td><td></td><td>Video Play</td></tr><tr><td>2020/06/26 16:55:49</td><td>10.1.100.199</td><td>209.52.189.76 (r1----sn-uxa0n-t8gl.googlevideo.com)</td><td>YouTubeVIDEOPlay</td><td>pass</td><td>10.1.100.199</td><td>Video Play: Can</td></tr><tr><td>2020/06/26 16:55:49</td><td>10.1.100.199</td><td>209.52.189.76 (r1----sn-uxa0n-t8gl.googlevideo.com)</td><td>YouTube_HD Streaming</td><td>pass</td><td></td><td>HD Streaming</td></tr><tr><td>2020/06/26 16:55:49</td><td>10.1.100.199</td><td>209.52.189.76 (r1----sn-uxa0n-t8gl.googlevideo.com)</td><td>YouTube</td><td>pass</td><td></td><td></td></tr><tr><td>2020/06/26 16:55:49</td><td>10.1.100.199</td><td>209.52.189.76 (r1----sn-uxa0n-t8gl.googlevideo.com)</td><td>YouTube</td><td>pass</td><td></td><td></td></tr><tr><td>2020/06/26 16:55:49</td><td>10.1,100.199</td><td>216.58.193.78 (www.youtube.com)</td><td>YouTubeVIDEOAccess</td><td>pass</td><td></td><td>Video Access</td></tr><tr><td>2020/06/26 16:55:33</td><td>10.1.100.199</td><td>172.217.14.225 (yt3.ggptc.com)</td><td>YouTube</td><td>pass</td><td></td><td></td></tr><tr><td>2020/06/26 16:55:31</td><td>10.1.100.199</td><td>216.58.193.86 (lytimg.com)</td><td>YouTube</td><td>pass</td><td></td><td></td></tr><tr><td>2020/06/26 16:55:31</td><td>10.1.100.199</td><td>216.58.193.78 (www.youtube.com)</td><td>YouTube</td><td>pass</td><td></td><td></td></tr></table>

# Learn mode in security policies in NGFW mode

In NGFW mode, administrators can configure a security policy in learn mode to monitor traffic that passes through the source and destination interfaces. The learn mode uses a special prefix in the policymode and profile fields in traffic and UTM logs for use by FortiAnalyzer and the Policy Analyzer Management Extension Application (MEA) that is available with FortiManager. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/8d91a5d2e6ca81b1308fcd8bb3e3f4e2532acd80bc4c7093769023c0c8ee6184.jpg)


When enabled on FortiManager, Policy Analyzer MEA works with security policies in learning mode to analyze logs sent from a managed FortiGate to FortiAnalyzer. Based on the analyzed traffic, FortiManager administrators can choose to automatically create a policy in FortiManager for the managed FortiGate. For more information about Policy Analyzer MEA, see the Policy Analyzer Administration Guide. 

The following limitations apply when learn mode is enabled in a security policy: 

l Only interfaces with device-identification enable can be used as source interfaces in a security policy with learning mode enabled. 

l Incoming and outgoing interfaces do not support any. 

l Internet service is not supported. 

l NAT46 and NAT64 are not supported. 

l Users and groups are not supported. 

l Some negate options are not supported. 

# To enable learn mode in the GUI:

1. Enable policy-based NGFW mode: 

a. Go to System $>$ Settings. 

b. Set the NGFW Mode to Policy-based and click Apply. 

2. Go to Policy & Objects $>$ Security Policy, and open a security policy for editing. 

3. Set the Policy Mode to Learn Mode. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7d869628f42146ca30b147ce32403c6295d5d6efa38ed9ff43e868151b4d701d.jpg)


4. Select an Incoming Interface. 

5. Select an Outgoing Interface. 

6. (Optional) Type a comment in the Comments box. 

7. Toggle on Enable this policy. 

8. Click OK to save the security policy. 

# To enable learn mode in the CLI:

1. Enable policy-based NGFW mode: 

```txt
config system settings set ngfw-mode policy-based end 
```

2. Enable learn mode in a security policy: 

```txt
config firewall security-policyedit <id> set learning-mode enable next   
end 
```

# To view learn mode fields in logs in the CLI:

1. Filter and view fields in traffic logs: 

# execute log filter category 0 

# execute log display 

1 logs found. 

1 logs returned. 

```html
1: date=2022-03-21 time=10:21:11 eventtime=1647883271150012188 tz=-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.41 srcport=43296
srcintf="port24" srcintfrole="undefined" dstip=172.16.200.55 dstport=80 dstintf="port17"
dstintfrole="wan" srccountry="Reserved" dstcountry="Reserved" sessionid=33934 proto=6
policymode="learn" action="accept" policyid=99 policytype="security-policy" poluuid="6e3f7f54-a932-51ec-73ba-8282cff0b73c" policymname="Security-policy-99" centralnatid=3 service="HTTP"
trandisp="snat" transip=172.16.200.9 transport=43296 duration=1 sentbyte=412 rcvbyte=529
sentpkt=6 rcvpkt=4 appid=15893 app="HTTP.BROWSER" appcat="Web Client" apprisk="medium"
utmaction="allow" countweb=1 countav=1 countips=3 countapp=1 crscore=50 craction=2
srchwvendor="VMware" devtype="Computer" osname="Debian" mastersrcmac="00:0c:29:b5:92:8d"
srcmac="00:0c:29:b5:92:8d" srcserver=0 utmref=65534-0 
```

2. Filter and view fields in UTM logs: 

# execute log filter category 2 

# execute log display 

1 logs found. 

1 logs returned. 

1: date=2022-03-21 time=10:21:09 eventtime=1647883270101403283 tz="-0700" logid="0211008193" 

```txt
type="utm" subtype="virus" eventtype="infected" level="notice" vd="root" policyid=99  
poluuid="6e3f7f54-a932-51ec-73ba-8282cff0b73c" policytype="security-policy" policymode="learn" msg="File is infected." action="monitored" service="HTTP" sessionid=33934 srcip=10.1.100.41  
dstip=172.16.200.55 srcport=43296 dstport=80 srccountry="Reserved" dstcountry="Reserved"  
srcintf="port24" srcintfrole="undefined" dstintf="port17" dstintfrole="wan" proto=6  
direction="incoming" filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" virucat="Virus" dtype="av-engine" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE"  
virsid=2172 url="http://172.16.200.55/virus/eicar.com" profile="learn-av" agent="curl/7.35.0"  
httpmethod="GET"  
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"  
analyticssubmit="false" crscore=50 cfrac=2 crlevel="critical" rawdata="Response-Content-Type=application/x-msdos-program" 
```

# 3. Filter and view fields in UTM-IPS logs:

# execute log filter category 4 

# execute log display 

3 logs found. 

3 logs returned. 

```html
1: date=2022-03-21 time=10:21:09 eventtime=1647883270101485354 tz=-0700" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="info" srcip=10.1.100.41 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved" srcintf="port24" srcintfrole="undefined" dstintf="port17" dstintfrole="wan" sessionid=33934 action="detected" proto=6 service="HTTP" policyid=99 poluuid="6e3f7f54-a932-51ec-73ba8282cff0b73c" policytype="security-policy" policymode="learn" attack="Eicar.Virus.Test.File" srcport=43296 dstport=80 agent="curl/7.35.0" httpmethod="GET" direction="incoming" attackid=29844 profile="learn-ips" ref="http://www.fortinet.com/ids/VID29844" incidentserialno=158335134 attackcontextid="2/2" attackcontext="YW0NCg0KWDVPIVALQEFQWzRcUFpYNTQoUF4pN0NDKdT9JEVJQ0FSLVNUQU5EQVJELUFOVEIWSVJVUy1 URVNULUZJTEUhJEgrSCo8L1BBQ0tFVD4=" 
```

```html
2: date=2022-03-21 time=10:21:09 eventtime=1647883270101484791 tz=-0700" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="info" srcip=10.1.100.41 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved" srcintf="port24" srcintfrole="undefined" dstintf="port17" dstintfrole="wan" sessionid=33934 action="detected" proto=6 service="HTTP" policyid=99 poluuid="6e3f7f54-a932-51ec-73ba-8282cfd0b73c" policytype="security-policy" policymode="learn" attack="Eicar.Virus.Test.File" srcport=43296 dstport=80 agent="curl/7.35.0" httpmethod="GET" direction="incoming" attackid=29844 profile="learn-ips" ref="http://www.fortinet.com/ids/VID29844" incidentserialno=158335134 attackcontextid="1/2" attackcontext="PFBBVFRFUK5TPiBYNU8hUCVAQVBbNFxQWlg1NChQXik3Q0MpN30kRULDQVIItU1RBTKBUKQtQU5USVZJU1VTLVRFU1QrKlMRSEKScCTIKjytNYU8hUCVAQVBbNFxQWlg1NChQXik3Q0MpN30kRULDQVIItU1RBTKBUKQtQU5USVZJU1VTLVRFU1QrKlMRSEKScCTIKjwVUEFUVESTIM+CjxVUkk+IDwvVVJPgo8SEVBREVPsiBIVFRQLzEuMSAYMDAgT0sNCKR hdGU6IE1vbiwgMjEgTWFyIDIwMjIgMTc6MjE6MTAgR01UDOpTZXJ2ZXI6IEFwYWNoZS8yLjQuMTggKFVIDw50dSkNCKxhc 3QtTw9kawZpZWQ6IFRodSwgMDEgRVjIDIwMTyMDE6MjY6MZugR01UDOpFVGFnOiAiNDQntNTQyOGViNJU4MDk3YSINCKf jY2VwdC1SYw5nZXM6IGJ5dGVzDQpDb250Zw50LUx1bmd0aDogNjGnNckNvbnRlbnQtVHlwZTagYXBwbGljYXRpb24veC1tc 2Rvcy1wcm9ncmFtDQoNCjwvSEVBREVPso8Qk9EW4t4gwDVPIVAIQEFOWzRcUFpYNTQoUF4pN0NDKTd9JEVJJQ0FSLVNUQU5 
```

EQVJELUFOVElWSVJVUy1URVNULUZJTEUhJEgrSCo8L0JPRFk+CjxQQUNLRVQ+IEhUVFAvMS4xIDIwMCBPSw0KRGF0ZTogT W9uLCAyMSBNYXIgMjAyMiAxNzoyMToxMCBHTVQNClNlcnZlcjogQXBhY2hlLzIuNC4xOCAoVWJ1bnR1KQ0KTGFzdC1Nb2R pZmllZDogVGh1LCAwMSBEZWMgMjAxNiAwMToyNjozNSBHTVQNCkVUYWc6ICI0NC01NDI4ZWI2NTgwOTdhIg0KQWNjZXB0L VJhbmdlczogYnl0ZXMNCkNvbnRlbnQtTGVuZ3RoOiA2OA0KQ29udGVudC1UeXBlOiBhcHBsaWNhdGlvbi94LW1zZG9zLXB yb2dy" 

3: date=2022-03-21 time=10:21:09 eventtime=1647883270101483279 tz="-0700" logid="0419016384" type="utm" subtype $=$ "ips" eventtype $^ { 1 = }$ "signature" level $=$ "alert" vd="root" severity $=$ "info" srcip=10.1.100.41 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved" srcintf="port24" srcintfrole $^ { \ast = }$ "undefined" dstintf="port17" dstintfrole="wan" sessionid=33934 action $| =$ "detected" proto ${ } = 6$ service $=$ "HTTP" policyid $= 9 9$ poluuid $=$ "6e3f7f54-a932-51ec-73ba-8282cfd0b73c" policytype $^ { \ast = }$ "security-policy" policymode $=$ "learn" attack $\equiv$ "Eicar.Virus.Test.File" srcport=43296 dstport $\mathtt { \_ 8 0 }$ hostname $=$ "172.16.200.55" url $=$ "/virus/eicar.com" agent $\mathbf { \sigma } =$ "curl/7.35.0" httpmethod="GET" direction $=$ "incoming" attackid=29844 profile $=$ "learn-ips" ref="http://www.fortinet.com/ids/VID29844" incidentserialno=158335134 msg $=$ "file_transfer: Eicar.Virus.Test.File" attackcontextid="0/2" rawdataid="1/1" rawdata $=$ "Response-Content-Type $=$ application/x-msdos-program" 

Filter and view fields in UTM-webfilter logs: 

# execute log filter category 3 

# execute log display 

2 logs found. 

2 logs returned. 

2: date=2022-03-21 time=10:21:09 eventtime=1647883270100329681 tz="-0700" logid="0319013317" type $=$ "utm" subtype $=$ "webfilter" eventtype $^ { \ast = }$ "urlmonitor" level $=$ "notice" vd="root" policyid=99 poluuid $=$ "6e3f7f54-a932-51ec-73ba-8282cfd0b73c" policytype $=$ "security-policy" policymode $=$ "learn" sessionid=33934 srcip=10.1.100.41 srcport=43296 srccountry $=$ "Reserved" srcintf="port24" srcintfrole $=$ "undefined" dstip=172.16.200.55 dstport $\mathtt { \Gamma } = 8 \theta$ dstcountry="Reserved" dstintf="port17" dstintfrole $=$ "wan" proto ${ } = 6$ httpmethod $=$ "GET" service $=$ "HTTP" hostname $^ { \prime = }$ "172.16.200.55" agent="curl/7.35.0" profile $=$ "learn-webf" action $\mid =$ "passthrough" reqtype="direct" url ${ } . = { }$ "http://172.16.200.55/virus/eicar.com" sentbyte $^ { \circ 9 2 }$ rcvdbyte ${ } = 0$ direction $=$ "outgoing" msg="URL has been visited" ratemethod $=$ "domain" cat $= 2 5 5$ catdesc $=$ "Unknown" 

# Dynamic address tags

Tags for dynamic addresses, including EMS (normal and local EMS tags), FortiVoice, and FortiNAC can be used as the source or destination address in security policies. Once these tags are used in security policies, run diagnose ips pme dynamic-address list to show the addresses that are used in the policy. The following example uses an EMS tag. 

# To apply an EMS tag object to a security policy in the GUI:

1. Go to Policy & Objects $>$ Security Policy. 

2. Click Create new or edit an existing policy. 

3. In the Source field, click the $^ +$ and select EMS1_ZTNA_ZT_OS_WIN. 

4. Configure the other settings as needed. 

5. Click OK. 

# To apply an EMS tag object to a security policy in the CLI:

# 1. Configure the policy:

```txt
config firewall security-policy edit 1 set name"ddd" set srcintf "port8" set dstintf "port7" set srcaddr "EMS1_ZTNA_ZT_0S_WIN" set dstaddr "all" set action accept set schedule"always" set logtraffic all next end 
```

2. Verify which IP addresses are used in the policy: 

```txt
diagnose ips pme dynamic-address list EMS1_ZTNA_ZT OSXWIN [vdom=0 type=IP]: 
```

# Local-in policy

While security profiles control traffic flowing through the FortiGate, local-in policies control inbound traffic that is going to a FortiGate interface. 

Administrative access traffic (HTTPS, PING, SSH, and others) can be controlled by allowing or denying the service in the interface settings. Trusted hosts can be configured under an administrator to restrict the hosts that can access the administrative service. 

Local-in policies allow administrators to granularly define the source and destination addresses, interface, and services. Traffic destined for the FortiGate interface specified in the policy that meets the other criteria is subject to the policies action. 

Local-in policies can be used to restrict administrative access or other services, such as VPN, that can be specified as services. You can define source addresses or address groups to restrict access from. For example, by using a geographic type address you can restrict a certain geographic set of IP addresses from accessing the FortiGate. An IP Address external feed can also be used as either a source or destination address; see Applying an IP address external feed in a local-in policy on page 4384 for more information. 

Local-in policies can also use virtual patching to mitigate known vulnerabilities targeted at the FortiGate. Vulnerability rules are scanned on local-in traffic on the specified interface, and all matched local-in traffic is dropped accordingly. See Virtual patching on the local-in management interface on page 1854 for more information. 

This topic includes the following sections: 

l Default local-in policy on page 1730 

l Configuring the local-in policy on page 1730 

l Implicit deny rule on page 1735 

l Additional options on page 1737 

l Logging local traffic per local-in policy on page 1739 

# Default local-in policy

The default local-in policy has internet service source enabled for Malicious-Malicious.Server, Tor-Exit.Node, and Tor-Relay.Node ISDB sources. This policy is designed to utilize these three sources to identify known malicious threat actors and prevent them from accessing any interface on the FortiGate on any service and port. 

The default local-in policy is automatically added when a FortiGate is in factory default setting, or a new VDOM is created. Resetting your device to factory default settings is not recommended, so you can manually add the policy on FortiOS versions that support ISDB as a local-in policy source (7.4.4 and higher). 

# To manually add the policy:

```txt
config firewalllocal-in-policy edit1 set intf"any" set dstaddr"all" set internet-service-src enable set internet-service-src-name "Malicious-Malicious.Server" "Tor-Exit Node" "TorRelay.Node" set service"ALL" set schedule"always" next end 
```

# To view the malicious sources that are blocked:

1. Go to Policy & Objects $>$ Internet Service Database and select the Internet Service tab. 

2. Search for Malicious-Malicious.Server, Tor-Exit.Node, or Tor-Relay.Node. 

3. Hover over the entry and, in the pop-up, click View/Edit Entries. 

The listed addresses are the sources that will be blocked. 

# Configuring the local-in policy

Local-in policies can be configured in the GUI and CLI. 

# To create an IPv4 local-in policy in the GUI:

1. Go to Policy & Objects $>$ Local-In Policy. 

2. Go to the Local-In Policy tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/3bac1db83e4bff3bbd122340b3951a15aed4e84dca46891a878f44444e1ad855.jpg)


3. Click Create new. The Create New Local-In Policy pane is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/eff7f24e7edfbc867b069c9fd2130c282e28baa4db4d5ef84822f987097954b2.jpg)


4. Configure the policy parameters. 

5. Click OK. 

# To create an IPv6 local-in policy in the GUI:

1. Go to Policy & Objects $>$ Local-In Policy. 

2. Go to the IPv6 Local-In Policy tab. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/6a385a58b71b16d2495d3ae7e492d8579afeadf6544dbec65e6f1ed17e342088.jpg)


3. Click Create new. The Create New IPv6 Local-In Policy pane is displayed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/29fcae954ea9166e0689e8cd0549ea4495909a49f9b5c7943a493771ec5f7d26.jpg)


4. Configure the policy parameters. 

5. Click OK. 

# To configure a local-in policy using the CLI:

```txt
config firewallall{local-in-policy|local-in-policy6} edit<policy_number> set intf <interface> set srcaddr <source_address> [source_address] ... set dstaddr <destination_address> [destination_address] ... set action {accept | deny} set service <service_name> [service_name] ... set schedule <schedule_name> set virtual-patch {enable | disable} set comments <string> next end 
```

# Example 1

In this example, a local-in policy will be configured to prevent the source subnet 10.10.10.0/24 from pinging port1, but allow administrative access for PING on port1. 

# To configure the local-in policy for admin access in the CLI:

```txt
config firewalladdress edit"10.10.10.0" set subnet 10.10.10.0255.255.255.0 next   
end   
configfirewalllocal-in-policy edit1 setintf"port1" set srcaddr "10.10.10.0" 
```

```batch
set dstaddr "all"  
set service "PING"  
set schedule "always"  
next  
end 
```

# To configure the local-in policy for admin access:

1. Configure the firewall address: 

a. Go to Policy & Objects $>$ Addresses. 

b. Click Create new. 

c. Enter a name for the address. 

d. Set Type to Subnet. 

e. Set IP/Netmask to 10.10.10.0/24. 

f. Click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/11b8d82297ce65ea20c6b0119635dc2da149e266f7a81ff8ed1d85d3da53df0e.jpg)


2. Configure the local-in policy: 

a. Go to Policy & Objects $>$ Local-In Policy. 

b. Click Create new. 

c. Configure the following: 

i. Set Interface to port1. 

ii. Set Source to the address created previously. 

iii. Set Destination to all. 

iv. Set Schedule to always. 

v. Set Service to PING. 

vi. Set Action to DENY. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/ed97e4870ba46cf76f803e462e026745154c751de64d5ad99114706144a3dbcd.jpg)



d. Click OK.


# To test the configuration:

1. From the PC at 10.10.10.12, start a continuous ping to port1: 

```batch
ping 192.168.2.5 -t 
```

2. On the FortiGate, enable debug flow: 

```python
diagnose debug flow filter addr 10.10.10.12  
# diagnose debug flow filter proto 1  
# diagnose debug enable  
# diagnose debug flow trace start 10 
```

3. The output of the debug flow shows that traffic is dropped by local-in policy 1: 

```python
id=20085 trace_id=1 func=print_pkt_detail line=5746 msg="vd-root:0 received a packet (proto=1, 10.10.10.12:1->192.168.2.5:2048) from port1. type=8, code=0, id=1, seq=128." id=20085 trace_id=1 func=init_ip_session_common line=5918 msg="allocate a new session-0017c5ad" id=20085 trace_id=1 func=vf_ip-route_input_common line=2615 msg="find a route: flag=8000000 gw-192.168.2.5 via root" id=20085 trace_id=1 func=fw_local_inhandler line=474 msg="iprope_in_check() check failed on policy 1, drop" 
```

# Example 2

The following example demonstrates how to enable virtual patching on the port2 interface using a local-in policy. For information on enabling virtual patching in the CLI and observing the outcomes, see Virtual patching on the local-in management interface on page 1854. 

# To enable virtual patching:

1. Go to Policy & Objects $>$ Local-In Policy. 

2. Click Create new. 

3. Configure the following: 

a. Set Interface to port2. 

b. Set Source to all. 

c. Set Destination to all. 

d. Set Schedule to always. 

e. Set Service to ALL. 

f. Set Action to ACCEPT. 

g. Enable Virtual patching. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/07797b1d5ee4fbcb80d3b3b50c62defc7b46aa0578ff745212c5b3c405b0b04c.jpg)


4. Click OK. 

# Implicit deny rule

If a local-in-policy is not functioning correctly and traffic that should be blocked is being allowed through, the issue may be that the implicit deny local-in-policy has not been created. Unlike IPv4 policies, there is no default implicit deny policy. The implicit deny policy should be placed at the bottom of the list of local-inpolicies. Local-in-policies are created for each interface, but if you want to create a general implicit deny rule for all interfaces for a specific service, source, address, or destination address, use the any interface. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/95e10e22fdcee2f3f94ab05981eee4d656bc2841f357f89bc40c1f77a0114f99.jpg)


When you define a local-in policy, if no action is set manually, then the action will default to deny. 

For example, to allow only the source subnet 172.16.200.0/24 to ping port1: 

```ruby
config firewalladdressedit"172.16.200.0"set subnet 172.16.200.0 255.255.255.0next   
end   
config firewalllocal-in-policyedit2 set intf "port1" set srcaddr "172.16.200.0" set dstaddr "all" set action accept set service "PING" set schedule "always" next edit3 set intf "port1" set srcaddr "all" set dstaddr "all" set service "PING" set schedule "always" next   
end 
```

# To test the configuration:

1. From the PC at 172.16.200.2, start a continuous ping to port1: 

```batch
ping 172.16.200.1 -t 
```

2. On the FortiGate, enable debug flow: 

```txt
diagnose debug flow filter proto 1  
# diagnose debug enable  
# diagnose debug flow trace start 10 
```

3. The output of the debug flow shows that ping traffic coming from the 172.16.200.0 subnet is allowed: 

```txt
id=65308 trace_id=25 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet (proto=1, 172.16.200.2:5->172.16.200.1:2048) tun_id=0.0.0.0 from port1. type=8, code=0, id=5, seq=0."  
id=65308 trace_id=25 func=init_ip_session_common line=6121 msg="allocate a new session-00029409, tun_id=0.0.0.0"  
id=65308 trace_id=25 func\_vf_ip-route_input_rcu line=2012 msg="find a route: flag=80000000 gw-0.0.0.0 via root"  
id=65308 trace_id=25 func=ip_session confirming_final line=3189 msg="npu_state=0x0, hook=1"  
id=65308 trace_id=26 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet(prot=1, 172.16.200.1:5->172.16.200.2:0) tun_id=0.0.0.0 from local. type=0, code=0, id=5, seq=0."  
id=65308 trace_id=26 func=resolve_ip_tuple_fast line=6027 msg="Find an existing session, id-00029409, reply direction"  
id=65308 trace_id=27 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet(prot=1, 172.16.200.2:5->172.16.200.1:2048) tun_id=0.0.0.0 from port1. type=8, code=0, id=5, seq=1."  
id=65308 trace_id=27 func=resolve_ip_tuple_fast line=6027 msg="Find an existing session, id-
```

```txt
00029409, original direction"  
id=65308 trace_id=28 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet(prot=1, 172.16.200.1:5->172.16.200.2:0) tun_id=0.0.0.0 from local. type=0, code=0, id=5, seq=1." 
```

4. From the PC at 172.20.120.13, start a continuous ping to port1: 

```batch
ping 172.16.200.1 -t 
```

5. The output of the debug flow shows that ping traffic coming from subnets other than 172.16.200.0 is dropped by local-in policy 3: 

```txt
id=65308 trace_id=21 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet (proto=1, 172.20.120.13:1->172.16.200.1:2048) tun_id=0.0.0.0 from port2. type=8, code=0, id=1, seq=8."  
id=65308 trace_id=21 func=init_ip_session_common line=6121 msg="allocate a new session-0002929d, tun_id=0.0.0.0"  
id=65308 trace_id=21 func=_vf_ip-route_input_rcu line=2012 msg="find a route: flag=8000000 gw-0.0.0.0 via root"  
id=65308 trace_id=21 func__iprope_tree_check line=520 msg="gnum-100004, use int hash, slot=51, len=2"  
id=65308 trace_id=21 func=fw_local_inhandler line=545 msg="iprope_in_check() check failed on policy 3, drop" 
```

# Additional options

To disable or re-enable the local-in policy, use the set status {enable | disable} command. 

To dedicate the interface as an HA management interface, use the set ha-mgmt-intf-only enable command. 

# Example:

```txt
config firewalllocal-in-policy edit1 setha-mgmt-intf-onlyenable setintfport4 setsrcaddrall setdstaddrall setserviceALL set schedulealways setactionaccept setstatus enable next   
end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/de5b13256b37536dd1289f05354ec3ee278a81fe6a5415dd030996e238858687.jpg)


If a user tries to set the HA reserved management interface during the local-in policy an error is generated. Use the set ha-mgmt-intf-only enable command to avoid the error. 

# TTL policies

You can configure a time-to-live (TTL) policy to block attack traffic with high TTLs. This feature only applies to local-in traffic and does not apply to traffic passing through the FortiGate. You can use srcintf to set the interface that the local-in traffic hits. See config firewall ttl-policy. 

# To configure a TTL policy using the CLI:

```txt
config firewalltalk-policy editid> setstatus{enable|disable} setaction{accept|deny} setsrcintf<interface> setsrcaddr<source_address>[source_address]... setservice<service_name>[service_name]... setschedule<schedule_name> setttl<value/range> next end 
```

# Internet service as source addresses

An internet service can be used as the source address in a local-in policy. This allows for more flexibility and control when managing local traffic, enhancing network security and efficiency. 

```txt
config firewalllocal-in-policy editid> set internet-service-src{enable| disable} set internet-service-src-name string> set internet-service-src-group string> set internet-service-src-custom string> set internet-service-src-custom-group string> set internet-service-src-negate{enable| disable} next end 
```

internet-service-src {enable | Enable/disable use of Internet Services in source for this local-in policy. If disable} enabled, the source address is not used. 

internet-service-src-name Internet Service source name. <string> 

internet-service-src-group  Internet Service source group name. <string> 

internet-service-src-custom Custom Internet Service source name. <string> 

internet-service-src-custom- Custom Internet Service source group name. group <string> 

internet-service-src-negate When enabled, internet-service-src specifies what the service must {enable | disable} NOT be. 

# Logging local traffic per local-in policy

Local traffic logging can be configured for each local-in policy. This enables more precise and targeted logging by focusing on specific local-in policies that are most relevant to your needs. 

Logging can be configured per local-in policy in the Log & Report $>$ Log Settings page or by using the following commands: 

```txt
config log setting
    set local-in-policy-log {enable | disable}
end
config firewall1 local-in-policy
    edit <id>
        set logtraffic {enable | disable}
    next
end
config firewall1 local-in-policy6
    edit <id>
        set logtraffic {enable | disable}
    next
end 
```

If per policy local-in traffic logging is enabled, the allowed traffic, denied unicast traffic, and denied broadcast traffic logging does not need to be configured for the log settings. When traffic logging is enabled for the local-in policy, the denied unicast traffic and denied broadcast traffic logs will be included. 

# To log local traffic per local-in policy in the GUI:

1. Enable local-in traffic logging per policy: 

a. Go to Log & Report $>$ Log Settings. 

b. Go to the Global Settings tab. 

c. Set Local traffic logging to Specify. 

d. Enable Log local-in traffic and set it to Per policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/665f1f2f61b953a1b8460d6f3f47a762372368724968117d80c0280df7da5297.jpg)


2. Log traffic in a local-in policy: 

a. Go to Policy & Objects $>$ Local-In Policy. 

b. Select whether you want to configure a Local-In Policy or IPv6 Local-In Policy. 

c. Create a new policy or edit an existing policy. 

d. Enable traffic logging: 

l For policies with the Action set to ACCEPT, enable Log allowed traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/fe7164a49f2706bc14399c7bc9c991941a685dfe8d2b9a4c02eff14b8df90eaa.jpg)


l For policies with the Action set to DENY, enable Log violation traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/32044db8af1d6686f13be03d532caa2cd26fe1aaee400390dd79130e5eb0a350.jpg)


If traffic logging is enabled in the local-in policy, log denied unicast traffic and log denied broadcast traffic logs will display in Log & Report $>$ Local Traffic. 

# To log local traffic per local-in policy in the CLI:

1. Enable logging local-in traffic per policy: 

```txt
config log setting set local-in-policy-log enable end 
```

2. Enable local traffic logging in the policy: 

```txt
config firewall local-in-policy edit 1 set logtraffic enable next   
end   
config firewall local-in-policy6 edit 2 set logtraffic enable next   
end 
```

3. Review local logs. Traffic is logged for the local-in policies and denied unicast traffic and denied broadcast traffic logs are included. 

```html
date=2024-04-17 time=12:32:02 eventtime=1713382322595245756 tz=-0700" logid="0001000014" type="traffic" subtype="local" level="notice" vd="vdom1" srcip=2000:10:1:100::11 identifier=28808 srcintf="port1" srcintfrole="undefined" dstip=2000:172:16:200::5 dstintf="vdom1" dstintfrole="undefined" sessionid=317 proto=58 action="deny" policyid=1 policytype="local-in-policy6" poluuid="a07ee45a-fcf0-51ee-7740-806252a3d358" srccountry="Reserved" dstcountry="Reserved" service="PING6" trandisp="noop" app="PING6" duration=0 sentbyte=0 rcvdbyte=0 sentpkt=0 rcvdpkt=0 appcat="unscanned" crscore=5 craction=262144 crlevel="low" msg="Connection Failed" 
```

```html
date=2024-04-17 time=14:32:15 eventtime=1713389535257923782 tz=-0700" logid="0001000014" type="traffic" subtype="local" level="notice" vd="vdom1" srcip=10.1.100.11 identifier=5747 srcintf="port1" srcintfrole="undefined" dstip=172.16.200.5 dstintf="vdom1" dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=11134 proto=1 action="deny" policyid=1 policytype="local-in-policy" poluuid="c9b22eda-fc51-51ee-c116-1f07e0898ea3" service="TIMESTAMP" trandisp="noop" app="TIMESTAMP" duration=0 sentbyte=0 rcvbyte=0 sentpkt=0 rcvdpkt=0 appcat="unscanned" crscore=5 craction=262144 crlevel="low" msg="Connection Failed" 
```

```html
date=2024-04-17 time=14:35:29 eventtime=1713389729517452423 tz=-0700" logid="0001000014" type="traffic" subtype="local" level="notice" vd="vdom1" srcip=10.1.100.11 identifier=29479 srcintf="port1" srcintfrole="undefined" dstip=10.1.100.255 dstintf="unknown-0" dstintfrole="undefined" replysrcintf="vdom1" srccountry="Reserved" dstcountry="Reserved" sessionid=11180 proto=1 action="deny" policyid=1 policytype="local-in-policy" poluid="c9b22eda-fc51-51ee-c116-1f07e0898ea3" service="PING" trandisp="noop" app="PING" duration=0 sentbyte=0 rcvbyte=0 sentpkt=0 rcvdpkt=0 appcat="unscanned" msg="Connection Failed" 
```

# Global logging

Local-in traffic can also continue to be logged globally instead of per policy. To configure global local-in traffic logging in the CLI, disable local-in-policy-log. 

# To configure global local traffic logging in the GUI:

1. Enable local-in traffic logging per policy: 

a. Go to Log & Report $>$ Log Settings. 

b. Go to the Global Settings tab. 

c. Set Local traffic logging to Specify. 

d. Enable Log local-in traffic and set it to Global. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/28992321ec1f58579a73e4e2740a3faa57211cde86b75237d80e7f93e24eb09c.jpg)


e. Enable the log events that should be globally logged. 

2. Review logging in a local-in policy: 

a. Go to Policy & Objects $>$ Local-In Policy. 

b. Select whether you want to configure a Local-In Policy or IPv6 Local-In Policy. 

c. Create a new policy or edit an existing policy. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/bc9c12a5c69ef51658964c983c64d2b89327bb1a8f34813d7045be991a4cf5ef.jpg)



Log allowed traffic and Log violation traffic will be set to Custom and cannot be changed in the policy.


# DoS policy

A Denial of Service (DoS) policy examines network traffic arriving at a FortiGate interface for anomalous patterns, which usually indicates an attack. 

A denial of service occurs when an attacking system starts an abnormally large number of sessions with a target system. The large number of sessions slows down or disables the target system, preventing legitimate users from using it. 

DoS policies are checked before security policies, preventing attacks from triggering more resource intensive security protection and slowing down the FortiGate. 

# DoS anomalies

Predefined sensors are setup for specific anomalous traffic patterns. New DoS anomalies cannot be added by the user. 

The predefined anomalies that can be used in DoS policies are: 

<table><tr><td>Anomaly</td><td>Description</td><td>Recommended Threshold</td></tr><tr><td>tcp_syn_flood</td><td>If the SYN packet rate of new TCP connections, including retransmission, to one destination IP address exceeds the configured threshold value, the action is executed. *</td><td>2000 packets per second.</td></tr><tr><td>tcp_port_scan</td><td>If the SYN packet rate of new TCP connections, including retransmission, from one source IP address exceeds the configured threshold value, the action is executed.</td><td>1000 packets per second.</td></tr><tr><td>tcp_src_session</td><td>If the number of concurrent TCP connections from one source IP address exceeds the configured threshold value, the action is executed.</td><td>5000 concurrent sessions.</td></tr><tr><td>tcp.dst_session</td><td>If the number of concurrent TCP connections to one destination IP address exceeds the configured threshold value, the action is executed.</td><td>5000 concurrent sessions.</td></tr><tr><td>udp_flood</td><td>If the UDP traffic to one destination IP address exceeds the configured threshold value, the action is executed.</td><td>2000 packets per second.</td></tr><tr><td>udp_scan</td><td>If the UDP sessions setup rate originating from one source IP address exceeds the configured threshold value, the action is executed.</td><td>2000 sessions per second.</td></tr><tr><td>udp_src_session</td><td>If the number of concurrent UDP connections from one source IP address exceeds the configured threshold value, the action is executed.</td><td>5000 concurrent sessions.</td></tr><tr><td>udp.dst_session</td><td>If the number of concurrent UDP connections to one destination IP address exceeds the configured threshold value, the action is executed.</td><td>5000 concurrent sessions.</td></tr><tr><td>icmp_flood</td><td>If the number of ICMP packets sent to one destination IP address exceeds the configured threshold value, the action is executed.</td><td>250 packets per second.</td></tr><tr><td>icmp_sweep</td><td>If the ICMP sessions setup rate originating from one source IP address exceeds the configured threshold value, the action is executed.</td><td>100 sessions per second.</td></tr><tr><td>icmp_src_session</td><td>If the number of concurrent ICMP connections from one source IP address exceeds the configured threshold value, the action is executed.</td><td>300 concurrent sessions</td></tr><tr><td>icmp.dst_session</td><td>If the number of concurrent ICMP connections to one destination IP address exceeds the configured threshold value, the action is executed.</td><td>1000 concurrent sessions</td></tr><tr><td>ip_src_session</td><td>If the number of concurrent IP connections from one source IP address exceeds the configured threshold value, the action is executed.</td><td>5000 concurrent sessions.</td></tr><tr><td>ip.dst_session</td><td>If the number of concurrent IP connections to one destination IP address exceeds the configured threshold value, the action is executed.</td><td>5000 concurrent sessions.</td></tr><tr><td>sctp_flood</td><td>If the number of SCTP packets sent to one destination IP address exceeds the configured threshold value, the action is executed.</td><td>2000 packets per second</td></tr><tr><td>sctp_scan</td><td>If the number of SCTP sessions originating from one source IP address exceeds the configured threshold value, the action is executed.</td><td>1000 packets per second</td></tr><tr><td>sctp_src_session</td><td>If the number of concurrent SCTP connections from one source IP address exceeds the configured threshold value, the action is executed.</td><td>5000 concurrent sessions</td></tr><tr><td>sctp.dst_session</td><td>If the number of concurrent SCTP connections to one destination IP address exceeds the configured threshold value, the action is executed.</td><td>5000 concurrent sessions</td></tr></table>


* The NP7 and NP6XLite have hardware modules that can provide tcp_syn-flood protection using the SYN cookies mechanism. The modules activate the mechanism by sending a reply in the hardware only after the tcp_syn_flood threshold is exceeded. DoS-offloading is required; see DoS policy hardware acceleration for more information. 


For thresholds based on the number of concurrent sessions, blocking the anomaly will not allow more than the number of concurrent sessions to be set as the threshold. 

For example, if the period for a particular anomaly is 60 seconds, such as those where the threshold is measured in concurrent sessions, after the 60 second timer has expired the number of allowed sessions that match the anomaly criteria is reset to zero. This means that, if you allow 10 sessions through before blocking, after the 60 seconds has elapsed, another 10 sessions will be allowed. The attrition of sessions from expiration should keep the allowed sessions from reaching the maximum. 

For rate based thresholds, where the threshold is measured in packets per second, the Block action prevents anomalous traffic from overwhelming the firewall in two ways: 

l continuous: Block packets once an anomaly is detected, and continue to block packets while the rate is above the threshold. This is the default setting. 

l periodical: After an anomaly is detected, allow the configured number of packets per second. 

For example, if a DoS policy is configured to block icmp_flood with a threshold of 10pps, and a continuous ping is started at a rate of 20pps for 1000 packets: 

l In continuous mode, the first 10 packets are passed before the DoS sensor if triggered, and then the remaining 990 packets are blocked. 

l In periodical mode, 10 packets are allowed to pass per second, so 500 packets are blocked in the 50 seconds during which the ping is occuring. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/f907d96a146e4d3c07bd7038271eeb65dc20f4f96d0c6a502db83e37678a563e.jpg)


The actual numbers of passed and blocked packets may not be exact, as fluctuations in the rates can occur, but the numbers should be close to the defined threshold. 

# To configure the block action for rate based anomaly sensors:

```txt
config ips global
set anomaly-mode {continuous | periodical}
end 
```

# DoS policies

A DoS policy can be configured to use one or more anomalies. 

# To configure a DoS policy in the GUI:

1. Go to Policy & Objects $>$ IPv4 DoS Policy or Policy & Objects $>$ IPv6 DoS Policy and click Create New. If the option is not visible, enable DoS Policy in Feature Visibility. See Feature visibility on page 3855 for details. 

2. Configure the following: 

<table><tr><td>Name</td><td>Enter a name for the policy.</td></tr><tr><td>Incoming Interface</td><td>Enter the interface that the policy applies to.</td></tr><tr><td>Source Address</td><td>Enter the source address.</td></tr><tr><td>Destination Address</td><td>Enter the destination address.
This is the address that the traffic is addressed to. In this case, it must be an address that is associated with the firewall interface. For example, it could be an interface address, a secondary IP address, or the address assigned to a VIP address.</td></tr><tr><td>Service</td><td>Select the services or service groups.
The ALL service can used or, to optimize the firewall resources, only the services that will be answered on an interface can be used.</td></tr><tr><td>L3 Anomalies</td><td>Configure the anomalies:</td></tr><tr><td>L4 Anomalies</td><td>•Logging: Enable/disable logging for specific anomalies or all of them. Anomalous traffic will be logged when the action is Block or Monitor.
•Action: Select the action to take when the threshold is reached:
•Disable: Do not scan for the anomaly.
•Block: Block the anomalous traffic.
•Monitor: Allow the anomalous traffic, but record a log message if logging is enabled.
•Threshold: The number of detected instances that triggers the anomaly action.</td></tr><tr><td>Comments</td><td>Optionally, enter a comment.</td></tr></table>

3. Enable the policy, then click OK. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/ebe810600788d59d842b9e4b1f761727e34b71f82237a82e51e0cee5bf010dc9.jpg)


The quarantine option is only available in the CLI. See Quarantine on page 1750 for information. 


To configure a DoS policy in the GUI:


```txt
config firewalldDoS-policy edit 1 set name"Flood" set interface "port1" set srcaddr "all" set dstaddr "all" set service "ALL" config anomaly edit "icmp_flood" set status enable set log enable set action block set quarantine attacker set quarantine-expiry 1d1h1m set quarantine-log enable set threshold 100 next end next end   
name <string> Enter a name for the policy.   
interface <string> Enter the interface that the policy applies to.   
srcaddr <string> Enter the source address.   
dstaddr <string> Enter the destination address. This is the address that the traffic is addressed to. In this case, it must be an address that is associated with the firewall interface. For example, it could be an interface address, a secondary IP address, or the address assigned to a VIP address.   
service <string> Enter the services or service groups. The ALL service can used or, to optimize the firewall resources, only the services that will be answered on an interface can be used.   
status {enable | disable} Enable/disable this anomaly.   
log {enable | disable} Enable/disable anomaly logging.When enabled,a log is generated whenever the anomaly action is triggered, regardless of which action is configured.   
action{pass|block} Set the action to take when the threshold is reached: pass:Allow traffic,but record a log message if logging is enabled. 
```

<table><tr><td>quarantine {none | attacker}</td><td>• block: Block traffic if this anomaly is found. 
Set the quarantine method (see Quarantine on page 1750): 
• none: Disable quarantine. 
• attacker: Block all traffic from the attacker&#x27;s IP address, and add the attacker&#x27;s IP address to the banned user list.</td></tr><tr><td>quarantine-expiry
&lt;#########d##h##m&gt;</td><td>Set the duration of the quarantine, in days, hours, and minutes
(#########d##h##m) (1m - 364d23h59m, default = 5m). This option is available if quarantine is set attacker.</td></tr><tr><td>quarantine-log {enable | disable}</td><td>Enable/disable quarantine logging (default = disable). This option is available if quarantine is set attacker.</td></tr><tr><td>threshold &lt;integer&gt;</td><td>The number of detected instances - packets per second or concurrent session number - that triggers the anomaly action.</td></tr></table>

# Quarantine

Quarantine is used to block any further traffic from a source IP address that is considered a malicious actor or a source of traffic that is dangerous to the network. Traffic from the source IP address is blocked for the duration of the quarantine, and the source IP address is added to the banned user list. 

The banned user list is kept in the kernel, and used by Antivirus, Data Loss Prevention (DLP), DoS, and Intrusion Prevention System (IPS). Any policies that use any of these features will block traffic from the attacker's IP address. 

# To view the quarantined user list:

```markdown
# diagnose user banned-ip list  
src-ip-addr created expires cause  
192.168.2.205 Wed Nov 25 12:47:54 2020 Wed Nov 25 12:57:54 2020 DOS 
```

# Troubleshooting DoS attacks

The best way to troubleshoot DoS attacks is with Anomaly logs and IPS anomaly debug messages. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7fc6068856851dcca8841ca7231b5a556ae2c18b5dc6db67fc9a8ace46ac3192.jpg)


# To test an icmp_flood attack:

1. From the Attacker, launch an icmp_flood with 50pps lasting for 3000 packets. 

2. On the FortiGate, configure continuous mode and create a DoS policy with an icmp_flood threshold of 30pps: 

```txt
config firewalldDoS-policy edit1 
```

```txt
set name icmpFlood   
set interface "port1"   
set srcaddr "all"   
set dstaddr "all"   
set service "ALL"   
config anomaly edit "icmp_flood" set status enable set log enable set action block set threshold 30 next end next end 
```

3. Configure the debugging filter: 

```txt
diagnose ips anomaly config   
DoS sensors in kernel vd 0:   
DoS id 1 proxy 0 0 tcp_syn_flood status 0 log 0 nac 0 action 0 threshold 2000 ... 7 udp.dst_session status 0 log 0 nac 0 action 0 threshold 5000 8 icmp_flood status 1 log 1 nac 0 action 7 threshold 30 9 icmp_sweep status 0 log 0 nac 0 action 0 threshold 100 ...   
total # DoS sensors: 1. 
```

```txt
diagnoseipsanomalyfilterid8 
```

4. Launch the icmp_flood from a Linux machine. This example uses Nmap: 

```txt
$ sudo nping --icmp --rate 50 -c 3000 192.168.2.50
SENT (0.0522s) ICMP [192.168.2.205 > 192.168.2.50 Echo request (type=8/code=0) id=8597 seq=1]
IP [ttl=64 id=47459 iplen=28 ]
...
Max rtt: 11.096ms | Min rtt: 0.028ms | Avg rtt: 1.665ms
Raw packets sent: 3000 (84.000KB) | Rcvd: 30 (840B) | Lost: 2970 (99.00%)
Nping done: 1 IP address pinged in 60.35 seconds 
```

5. During the attack, check the anomaly list on the FortiGate: 

```txt
diagnose ips anomaly list   
list nids meter: id=icmp_flood ip=192.168.2.50 dos_id=1 exp=998 pps=46 freq=50   
total # of nids meters: 1. 
```

```txt
id=icmp_flood 
```

```txt
The anomaly name. 
```

<table><tr><td>ip=192.168.2.50</td><td>The IP address of the host that triggered the anomaly. It can be either the client or the server.
For icmp_flood, the IP address is the destination IP address. For icmp_sweep, it would be the source IP address.</td></tr><tr><td>dos_id=1</td><td>The DoS policy ID.</td></tr><tr><td>exp=998</td><td>The time to be expired, in jiffies (one jiffy = 0.01 seconds).</td></tr><tr><td>pps=46</td><td>The number of packets that had been received when the diagnose command was executed.</td></tr><tr><td>freq=50</td><td>For session based anomalies, freq is the number of sessions.
For packet rate based anomalies (flood, scan):
• In continuous mode: freq is the greater of pps, or the number of packets received in the last second.
• In periodic mode: freq is the pps.</td></tr></table>

6. Go to Log & Report $>$ Security Events and download the Anomaly logs: 

```html
date=2020-11-20 time=14:38:39 eventtime=1605911919824184594 tz=-0800" logid="0720018433" type="utm" subtype="anomaly" eventtype="anomaly" level="alert" vd="root" severity="critical" srcip=192.168.2.205 srccountry="Reserved" dstip=192.168.2.50 srcintf="port1" srcintfrole="undefined" sessionid=0 action="clear_session" proto=1 service="PING" count=1307 attack="icmp_flood" icmpid="0x2195" icmptype="0x08" icmpcode="0x00" attackid=16777316 policyid=1 policytype="DoS-policy" ref="http://www.fortinet.com/ids/VID16777316" msg="anomaly: icmp_flood, 31 > threshold 30, repeats 28 times" crscore=50 craction=4096 crlevel="critical" 
```

```html
date=2020-11-20 time=14:39:09 eventtime=1605911949826224056 tz=-0800" logid="0720018433" type="utm" subtype="anomaly" eventtype="anomaly" level="alert" vd="root" severity="critical" srcip=192.168.2.205 srccountry="Reserved" dstip=192.168.2.50 srcintf="port1" srcintfrole="undefined" sessionid=0 action="clear_session" proto=1 service="PING" count=1497 attack="icmp_flood" icmpid="0x2195" icmptype="0x08" icmpcode="0x00" attackid=16777316 policyid=1 policytype="DoS-policy" ref="http://www.fortinet.com/ids/VID16777316" msg="anomaly: icmp_flood, 50 > threshold 30, repeats 1497 times" crscore=50 traction=4096 crlevel="critical" 
```

# Analysis

In the first log message: 

<table><tr><td>msg=&quot;anomaly: icmp_flood, 31 &gt; threshold 30</td><td>At the beginning of the attack, a log is recorded when the threshold of 30pps is broken.</td></tr><tr><td>repeats 28 times</td><td>The number of packets that has exceeded the threshold since the last time a log was recorded.</td></tr><tr><td>srcip=192.168.2.205 dstip=192.168.2.50</td><td>The source and destination IP addresses of the attack.</td></tr><tr><td>action=&quot;clear_session&quot;</td><td>Equivalent to block.
If action was set to monitor and logging was enabled, this would be action=&quot;detected&quot;.</td></tr></table>

In the second log message: 

l Because it is an ongoing attack, the FortiGate generates one log message for multiple packets every 30 seconds.. 

l It will not generate a log message if: 

l The same attack ID happened more than once in a five second period, or 

l The same attack ID happened more than once in a 30 second period and the actions are the same and have the same source and destination IP addresses. 

msg="anomaly: icmp_flood, ${ \mathfrak { s o } } >$ threshold 30 

In the second before the log was recorded, 50 packets were detected, exceeding the configured threshold. 

repeats 1497 times 

The number of packets that has exceeded the threshold since the last time a log was recorded 

# Telemetry policy

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with FortiTelemetry enabled on the System $>$ Feature Visibility page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 123. See also FortiTelemetry Administration Guide. 

A telemetry type of firewall policy must be created on the FortiTelemetry Controller to send monitoring tasks to the agents. 

The telemetry firewall policy has type set to Telemetry, source set to telemetry addresses or telemetry address groups, and a telemetry profile selected. FortiTelemetry Controller uses the following firewall policy configuration elements to automatically create a monitor task for agents: 

l FortiTelemetry agent from the policy source 

l Applications to monitor from the telemetry profile 

FortiOS automatically places the telemetry policy at the top of the policy table for you. This position allows the policy to function correctly. 

You must also allow the monitor traffic from FortiGate. 

# To configure a telemetry policy in the GUI:

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New to create a new firewall policy. 

3. Configure the following settings: 

<table><tr><td>Name</td><td>Enter a name for the policy.</td></tr><tr><td>Action</td><td>Set the action to Accept to send monitoring tasks to the agents.</td></tr><tr><td>Type</td><td>Select Telemetry as the policy type.</td></tr><tr><td>Incoming Interface</td><td>Choose the FortiGate port that is used to connect to the FortiTelemetry agent(s).</td></tr><tr><td>Outgoing Interface</td><td>Select the outgoing interface.</td></tr></table>

4. Set Source to one or more telemetry addresses or address groups. 

See Telemetry addresses and address groups on page 1919 for more information. 

a. Click Source, and select Telemetry Address to display a list of telemetry addresses and telemetry address groups. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/77f7ea3037a69f9992b74882926002189cf6bbf6fd4d48c03fa0a32deebc1f50.jpg)


b. Select one or more addresses or address groups. 

c. Click Close when done. 

5. Set Telemetry to a telemetry security profile configured on the FortiGate. 

See Telemetry profile on page 2253 for more information. 

6. Click OK to save the policy. A message is displayed: 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1533ed4a3b0ae2d70ae4275e5eca743a67c2d4b59ff6aaacc7224bed9dee24c1.jpg)


7. Click OK to continue. The policy is saved and displayed at the top of the policy table. 

The Type column displays Telemetry. 

# To configure a FortiTelemetry policy in the CLI:

1. Use the following commands to configure a telemetry policy in the CLI: 

```tcl
config firewall policy  
edit"3"  
show  
configfirewall policy  
edit3  
setname"FTLPolicyWin136"  
setuuid2a86e78c-d9c9-51ef-33d5-6ddd81cfcc63 
```

```txt
set srcintf "port3"  
set dstintf "port1"  
set action accept  
set srcaddr "FTLWIN4665500001"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set telemetry-profile "default"  
set logtraffic all  
set nat enable  
set comments "FTLPolicyWin136"  
next  
end 
```

# Access control lists

An access control list (ACL) is a granular, targeted blocklist that is used to block IPv4 and IPv6 packets on a specified interface based on the criteria configured in the ACL policy. 

On FortiGate models with ports that are connected through an internal switch fabric with TCAM capabilities, ACL processing is offloaded to the switch fabric and does not use CPU resources. VLAN interfaces that are based on physical switch fabric interfaces are also supported. Interfaces that are connected through an internal switch fabric usually have names prefixed with port or lan, such as port1 or lan2; other interfaces are not supported. 

The packets will be processed by the CPU when offloading is disabled or not possible, such as when a port on a supported model does not connect to the internal fabric switch. 

ACL is supported on the following FortiGate models: 

l 100D, 100E, 100EF, 101E 

l 140D, 140D-POE, 140E, 140E-POE 

l 1500D, 1500DT 

l 3000D, 3100D, 3200D, 3700D, 3800D 

l All 300E and larger E-series models 

l All 100F and larger F-series models 

# Example

To block all IPv4 and IPv6 telnet traffic from port2 to Company_Servers: 

```tcl
config firewallacl  
edit1  
setinterface"port2"  
setsrcaddr"all"  
setdstaddr"Company_Servers"  
setservice"TELNET"  
next 
```

```txt
end   
config firewallacl6 edit1 setinterface"port2" set srcaddr"all" set dstaddr"Company_Servers_v6" set service "TELNET" next   
end 
```

# Diagnose commands

# To check the number of packets dropped by an ACL:

```txt
diagnose firewallaclcounter ACL id 1 dropped 0 packets 
```

```txt
diagnose firewallaclcounter6 ACL id 2 dropped 0 packets 
```

# To clear the packet drop counters:

```markdown
# diagnose firewallaclclearcounter 
```

```txt
diagnose firewallaclclearcounter6 
```

# Interface policies

Interface policies are implemented before the security policies and are only flow-based. They are configured in the CLI. 

This feature allows you to attach a set of IPS policies with the interface instead of the forwarding path, so packets can be delivered to IPS before entering the firewall. This feature is used for following IPS deployments: 

l One-Arm: By defining interface policies with IPS and DoS anomaly checks and enabling sniff-mode on the interface, the interface can be used for one-arm IDS. 

l IPv6 IPS: IPS inspection can be enabled through interface IPv6 policy. 

l Scan traffic that is destined to the FortiGate. 

l Scan and log traffic that are silently dropped or flooded by Firewall or Multicast traffic. 

IPS sensors can be assigned to an interface policy. Both incoming and outgoing packets are inspected by IPS sensor (signature). 

# To configure an interface policy:

```txt
config firewallinterface-policy edit1 setstatus enable set comments'testinterface policy #1' set logtraffic utm set interface"port2" set srcaddr all set dstaddr all set service"ALL" setapplication-list-status disable setips-sensor-status disable setdsri disable setav-profile-status enable setav-profile default set webfilter-profile-status disable next end 
```

# Source NAT

Network Address Translation (NAT) is the process that enables a single device, such as a router or firewall, to act as an agent between the internet or public network and a local or private network. This agent acts in real-time to translate the source or destination IP address of a client or server on the network interface. Source IP translation enables a single, public address to represent a significantly larger number of private addresses. Destination IP translation enables the firewall to translate a public, destination address to a private address. So we don't have to configure a real public IP address for the server deployed in a private network. 

NAT can be subdivided into two types: 

l Source NAT (SNAT) 

l Destination NAT (DNAT) 

This section is about SNAT. Three NAT working modes are supported: static SNAT, dynamic SNAT, and central SNAT. For information about DNAT, see Destination NAT on page 1784. 

The following topics provide instructions on configuring policies with source NAT: 

l Static SNAT on page 1758 

l Dynamic SNAT on page 1759 

l Central SNAT on page 1768 

l Configuring an IPv6 SNAT policy on page 1779 

l SNAT policies with virtual wire pairs on page 1781 

l Configuring PCP port mapping with SNAT and DNAT on page 1859 

# Static SNAT

In static SNAT all internal IP addresses are always mapped to the same public IP address. This is a port address translation, Since we have 60416 available port numbers, this one public IP address can handle the conversion of 60,416 internal IP addresses to the same service, where a service is defined by a specified protocol, destination IP address, and destination port. 

<table><tr><td>Internal Source IP</td><td>Source Port</td><td>Translated Source IP</td><td>Translated Source Port</td></tr><tr><td>10.1.100.1</td><td>11110</td><td>172.16.200.1</td><td>5117</td></tr><tr><td>10.1.100.1</td><td>11111</td><td>172.16.200.1</td><td>5118</td></tr><tr><td>10.1.100.2</td><td>11112</td><td>172.16.200.1</td><td>5119</td></tr><tr><td>......</td><td>......</td><td>172.16.200.1</td><td>......</td></tr><tr><td>......</td><td>......</td><td>172.16.200.1</td><td>65533</td></tr></table>

FortiGate firewall configurations commonly use the Outgoing Interface address. 

# Sample configuration

The following example of static SNAT uses an internal network with subnet 10.1.100.0/24 (vlan20) and an external/ISP network with subnet 172.16.200.0/24 (vlan30). 

When the clients in internal network need to access the servers in external network, We need to translate IP addresses from 10.1.100.0/24 to an IP address 172.16.200.0/24, In this example, we implement static SNAT by creating a firewall policy. 

# To configure static NAT:

1. Go to Policy & Objects $>$ Firewall Policy and click Create New. 

2. Configure the required policy parameters. 

3. Enable NAT and select Use Outgoing Interface Address. For packets that match this policy, its source IP address is translated to the IP address of the outgoing interface. 

4. The default setting for Source Port Translation is When Port Conflicts, which uses the original source port unless there is a conflict. If required, set it to Always to always change the source port for Source NAT, or Never to prevent Source NAT from changing a session's source port. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/56d0df42340f23e7160429f02e790f8d8df795d4bebe8ddbe65d7e03ec87ff16.jpg)


5. Click OK. 

# Dynamic SNAT

Dynamic SNAT maps the private IP addresses to the first available public address from a pool of addresses. In the FortiGate firewall, this can be done by using IP pools. IP pools is a mechanism that allows sessions leaving the FortiGate firewall to use NAT. An IP pool defines a single IP address or a range of IP addresses to be used as the source address for the duration of the session. These assigned addresses are used instead of the IP address assigned to that FortiGate interface. 

# IP pool types

FortiGate uses four types of IPv4 IP pools. This topic focuses on some of the differences between them. 

# Overload

This type of IP pool is similar to static SNAT mode. We need to define an external IP range that contains one or more IP addresses. When there is only one IP address it is almost the same as static SNAT, the outgoing interface address is used. When it contains multiple IP addresses, it is equivalent to an extended mode of static SNAT. 

For instance, if we define an overload type IP pool with two external IP addresses (172.16.200.1— 172.16.200.2), since there are 60,416 available port numbers per IP, this IP pool can handle 60, $4 1 6 ^ { \ast } 2$ internal IP addresses to the same service, where a service is defined by a specific protocol, destination IP address, and destination port. 

<table><tr><td>Original Source IP</td><td>Original Source Port</td><td>Translated Source IP</td><td>Translated Source Port</td></tr><tr><td>10.1.100.1</td><td>11110</td><td>172.16.200.1</td><td>5117</td></tr><tr><td>10.1.100.2</td><td>11111</td><td>172.16.200.1</td><td>5118</td></tr><tr><td>......</td><td>......</td><td>172.16.200.1</td><td>......</td></tr><tr><td>......</td><td>......</td><td>172.16.200.1</td><td>65533</td></tr><tr><td>......</td><td>......</td><td>172.16.200.2</td><td>5117</td></tr><tr><td>......</td><td>......</td><td>......</td><td>......</td></tr><tr><td>......</td><td>......</td><td>172.16.200.2</td><td>65533</td></tr></table>

The mapped IP address can be calculated from the source IP address. The index number of the address in the pool is the remainder of the source IP address, in decimal, divided by the number addresses in the pool. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/531d17f82862c83743c4f99cc6a5363bbab3b8338e3a28a8c0e5af174bc6c644.jpg)


To calculate the decimal value of the source IP address, either use an online calculator, or use the following equation: 

$$
a. b. c. d = a ^ {*} (2 5 6) ^ {3} + b ^ {*} (2 5 6) ^ {2} + c ^ {*} (2 5 6) + d
$$

For example: 

$$
1 9 2. 1 6 8. 0. 1 = 1 9 2 * (2 5 6) ^ {3} + 1 6 8 * (2 5 6) ^ {2} + 0 * (2 5 6) + 1 = 3 2 3 2 2 3 5 5 2 1
$$

If there is one IP pool, where: 

l $P _ { 1 } =$ the first address in the IP pool 

l $R _ { 1 } =$ the number of IP addresses in the IP pool 

l $X =$ the source IP address as a decimal number 

l $Y =$ the mapped IP address 

Then the equation to determine the mapped address is: 

$$
Y = P _ {1} + X \bmod R _ {1}
$$

For example: 

<table><tr><td>IP pool</td><td>Source IP address</td></tr><tr><td>172.26.73.20 to 172.26.73.90</td><td>192.168.1.200</td></tr></table>

1. Convert the source IP address to a decimal number: 

$$
1 9 2 * (2 5 6) ^ {3} + 1 6 8 * (2 5 6) ^ {2} + 1 * (2 5 6) + 2 0 0 = 3 2 3 2 2 3 5 9 7 6
$$

2. Determine the number of IP addresses in the pool: 

$$
1 7 2. 2 6. 7 3. 9 0 - 1 7 2. 2 6. 7 3. 2 0 = 7 1
$$

3. Find the remainder of the source IP address divided by the number of addresses in the pool: 

$$
3 2 3 2 2 3 5 9 7 6 \mod 7 1 = 2 6
$$

4. Add the remainder to the first IP address in the pool: 

$$
1 7 2. 2 6. 7 3. 2 0 + 2 6 = 1 7 2. 2 6. 7 3. 4 6
$$

So, the mapped IP address is 172.26.73.46. 

If there are multiple IP pools, the calculation is similar to when there is only one pool. 

If there are two IP pools, where: 

l $P _ { 1 } =$ the first address in the first IP pool 

l $P _ { 2 } =$ the first address in the second IP pool 

l $R _ { 1 } =$ the number of IP addresses in the first IP pool 

l $R _ { 2 } =$ the number of IP addresses in the second IP pool 

l $X =$ the source IP address as a decimal number 

l $Y =$ the mapped IP address 

Then the equations to determine the mapped address are: 

$$
\text {I f} X \bmod \left(R _ {1} + R _ {2}\right) > = R _ {1}, \text {t h e n} Y = P _ {2} + X \bmod R _ {2}
$$

$$
\text {I f} X \bmod \left(R _ {1} + R _ {2}\right) <   R _ {1}, \text {t h e n} Y = P _ {1} + X \bmod R _ {1}
$$

For example: 

<table><tr><td>IP pools</td><td>Source IP address</td></tr><tr><td>pool01: 172.26.73.20 to 172.26.73.90</td><td>192.168.1.200</td></tr><tr><td>pool02: 172.26.75.50 to 172.26.75.150</td><td></td></tr></table>

1. Convert the source IP address to a decimal number: 

$$
1 9 2 * (2 5 6) ^ {3} + 1 6 8 * (2 5 6) ^ {2} + 1 * (2 5 6) + 2 0 0 = 3 2 3 2 2 3 5 9 7 6
$$

2. Determine the total number of IP addresses in the pools: 

$$
(1 7 2. 2 6. 7 3. 9 0 - 1 7 2. 2 6. 7 3. 2 0) + (1 7 2. 2 6. 7 5. 5 0 - 1 7 2. 2 6. 7 5. 1 5 0) = 7 1 + 1 0 1 = 1 7 2
$$

3. Find the remainder of the source IP address divided by the number of addresses in the pools: 

$$
3 2 3 2 2 3 5 9 7 6 \bmod 1 7 2 = 1 0 8
$$

4. The remainder is greater than the number of addresses in pool01, so the address is selected from pool02 and the remainder is recalculated based only on pool02: 

$$
3 2 3 2 2 3 5 9 7 6 \mod 1 0 1 = 4 0
$$

5. Add the new remainder to the first IP address in pool02: 

$$
1 7 2. 2 6. 7 5. 5 0 + 4 0 = 1 7 2. 2 6. 7 5. 9 0
$$

So, the mapped IP address is 172.26.75.90. 

# One-to-one

This type of IP pool means that the internal IP address and the external (translated) IP address match oneto-one. The port address translation (PAT) is disabled when using this type of IP pool. For example, if we define a one-to-one type IP pool with two external IP addresses (172.16.200.1 - 172.16.200.2), this IP pool only can handle two internal IP addresses. 

# Fixed port range

For the overload and one-to-one IP pool types, we do not need to define the internal IP range. For the fixed port range type of IP pool, we can define both internal IP range and external IP range. Since each external IP address and the number of available port numbers is a specific number, if the number of internal IP addresses is also determined, we can calculate the port range for each address translation combination. So we call this type fixed port range. This type of IP pool is a type of port address translation (PAT). 

For instance, if we define one external IP address (172.16.200.1) and ten internal IP addresses (10.1.100.1- 10.1.100.10), we have translation IP+Port combination like following table: 

<table><tr><td>Original Source IP</td><td>Original Source Port</td><td>Translated Source IP</td><td>Translated Source Port Range</td></tr><tr><td>10.1.100.1</td><td>......</td><td>172.16.200.1</td><td>5117~11157</td></tr><tr><td>10.1.100.2</td><td>......</td><td>172.16.200.1</td><td>11158~17198</td></tr><tr><td>10.1.100.3</td><td>......</td><td>172.16.200.1</td><td>......</td></tr><tr><td>10.1.100.4</td><td>......</td><td>172.16.200.1</td><td>......</td></tr><tr><td>10.1.100.5</td><td>......</td><td>172.16.200.1</td><td>......</td></tr><tr><td>10.1.100.6</td><td>......</td><td>172.16.200.1</td><td>......</td></tr><tr><td>10.1.100.7</td><td>......</td><td>172.16.200.1</td><td>......</td></tr><tr><td>10.1.100.8</td><td>......</td><td>172.16.200.1</td><td>......</td></tr><tr><td>10.1.100.9</td><td>......</td><td>172.16.200.1</td><td>53445~59485</td></tr><tr><td>10.1.100.10</td><td>......</td><td>172.16.200.1</td><td>59486~65526</td></tr></table>

Custom port ranges, NAT64, and full cone NAT are supported. See Full cone NAT for fixed port range IP pools on page 1870 for more information about full cone NAT. 

# Port block allocation

This type of IP pool is also a type of port address translation (PAT). It gives users a more flexible way to control the way external IPs and ports are allocated. Users need to define Block Size/Block Per User and external IP range. Block Size means how many ports each Block contains. Block per User means how many blocks each user (internal IP) can use. 

The following is a simple example: 

l External IP Range: 172.16.200.1—172.16.200.1 

l Block Size: 128 

l Block Per User: 8 

Result: 

l Total-PBAs: 472 (60416/128) 

l Maximum ports can be used per User (Internal IP Address): 1024 $1 2 8 ^ { * } 8 )$ 

l How many Internal IP can be handled: 59 (60416/1024 or 472/8) 

Custom port ranges are supported. 

A randomized port selection algorithm is also supported. The algorithm makes the port allocation process less predictable, which enhances security. The port-random option is available with: 

l The config firewall central-snat-map command: 

```txt
config firewall central-snat-map edit1 set port-preserve disable set port-random{enable|disable} next end 
```

l The config firewall policy command: 

```txt
config firewall policy  
edit1  
set port-preserve disable  
set port-random{enable|disable}  
next  
end 
```

port-random {enable | disable} 

Enable/disable random source port selection for source NAT (default = disable). 

Available when port-preserve is disabled. 

Interim logs can be configured for port block allocation (PBA) NAT logging. This enables continuous access to PBA event logs during an ongoing session, and provides comprehensive logging throughout a session's lifespan. 

PBA event logs are generated periodically based on the configured time interval: 

```txt
config firewall1 IPPool edit pba-ippool set type port-block-allocation set pba-interim-log <integer> next end 
```

For example, when the PBA interim log interval is set to 600 seconds, event logs are obtained every ten minutes: 

l Configure the PBA IP pool with a time interval: 

```batch
config firewall1ppool edit"pba-ippool" set type port-block-allocation set startup 172.16.200.151 set endip 172.16.200.151 
```

```txt
set block-size 64 set num-blocks-per-user 1 set pba-interim-log 600 next end 
```

l Check the event logs: 

```txt
execute log display 
```

2 logs found. 

2 logs returned. 

```html
1: date=2024-02-04 time=13:34:04 eventtime=1707082444264865326 tz=-0800" logid="0100022024"
type="event" subtype="system" level="notice" vd="vdom1" logdesc="IP pool PBA interim log"
action="ippool-interim" saddr="10.1.100.42" nat=172.16.200.151 portbegin=5117 portend=5180
poolname="pba-ippool" duration=1200 msg="IPpool interim" 
```

```txt
2: date=2024-02-04 time=13:24:03 eventtime=1707081844204865060 tz=-0800" logid="0100022024"
type="event" subtype="system" level="notice" vd="vdom1" logdesc="IP pool PBA interim log"
action="ippool-interim" saddr="10.1.100.42" nat=172.16.200.151 portbegin=5117 portend=5180
poolname="pba-ippool" duration=600 msg="IPpool interim" 
```

# Sample configuration

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/c870f7a89cb451f8e267a4a47e6ba64d7952740f7c0c57d6c8e918a3c931da73.jpg)


When an IP pool object is created with ARP Reply enabled, the object does not need to be referenced in any policies before a FortiGate interface starts responding to ARP requests for the addresses in the IP pool. 

# To configure overload IP pool in the GUI:

1. In Policy & Objects $>$ IP Pools, click IP Pool. 

2. Click Create new. 

3. Set Type to Overload. 

4. Enter the external IP range separated by a hyphen (172.16.200.1-172.16.200.1). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/911fe2d8e1077db6b485714703d6ac6214ffa6fee97d69bbde66a048aebb0b8f.jpg)


5. Click OK. 

# To configure overload IP pool in the CLI:

```txt
config firewall1ppool edit"Overload-ippool" set startup 172.16.200.1 set endip 172.16.200.1 next   
end 
```

# To configure one-to-one IP pool using the GUI:

1. In Policy & Objects $>$ IP Pools, click IP Pool. 

2. Click Create new. 

3. Set Type to One-to-One. 

4. Enter the external IP range separated by a hyphen (172.16.200.1-172.16.200.2). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/4f14ab060c5091e6e99d70caa2224d6b5864fded9b4bbf1beaccb4d6a8312135.jpg)


5. Click OK. 

# To configure one-to-one IP pool in the CLI:

```txt
config firewall1ppool edit "One-to-One-ippool" set type one-to-one set startup 172.16.200.1 set endip 172.16.200.2 next   
end 
```

# To configure fixed port range IP pool in the GUI:

1. In Policy & Objects > IP Pools, click IP Pool. 

2. Click Create new. 

3. Set Type to Fixed Port Range. 

4. Enter the external IP range separated by a hyphen 172.16.200.1-172.16.200.1). 

5. Enter the internal IP range separated by a hyphen 10.1.100.1-10.1.100.10). 

6. (Optional) Enter the start port and end port numbers. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/66eb5c8f81b562e32222ab7a6519c789c5a7f2a1081dcf8dc50c736ea5780519.jpg)


# 7. Click OK.

# To configure fixed port range IP pool in the CLI:

```txt
config firewall1 IPPool edit"FPR-ippool" set type fixed-port-range set startup 172.16.200.1 set endip 172.16.200.1 set startport 5117 set endpoint 65533 set source-startip 10.1.100.1 set source-endip 10.1.100.10 next   
end 
```

# To configure NAT64 FPR IP pools in the GUI:

1. Go to Policy & Objects > IP Pools. 

2. Select the IP Pool tab and click Create New. 

3. Set the following options: 

<table><tr><td>Name</td><td>Enter a name.</td></tr><tr><td>Type</td><td>Select Fixed Port Range.</td></tr><tr><td>External IP Range</td><td>Enter the IP address range.</td></tr><tr><td>NAT64</td><td>Enable.</td></tr><tr><td>IPv6 Source Prefix</td><td>Enter the source IPv6 network to be translated.</td></tr><tr><td>Custom IPv6 Prefix Length</td><td>Enter the subnet length of a single deterministic NAT64 client.</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/1bdc60516883f13a7c993bc523987e5b8fd7ff2a94566de5047de0eabfffd140.jpg)


4. Set the remaining options as needed and click OK. 

# To configure NAT64 FPR IP pools in the CLI:

```txt
config firewall1 IPPool edit "test-new-fpr64-ippool" set type fixed-port-range set startup 172.16.202.0 set endip 172.16.202.3 set startport 1024 set endpoint 65535 set nat64 enable set source-prefix6 2000:10:1:100::/64 set client-prefix-length 68 set tcp-session-quota 20 set udp-session-quota 20 set icmp-session-quota 10 next   
end 
```

# To configure port block allocation IP pool in the GUI:

1. In Policy & Objects $>$ IP Pools, click IP Pool. 

2. Click Create new. 

3. Set Type to Port Block Allocation. 

4. Enter the external IP range separated by a hyphen 172.16.200.1-172.16.200.1). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/942e7846ff4d2add887b2917743e8a2719b880058b69b4769a2bc00f4497d2b0.jpg)


# 5. Click OK.

# To configure port block allocation IP pool in the CLI:

```txt
config firewall1ppool editPBA-ippool set type port-block-allocation set startup 172.16.200.1 set endip 172.16.200.1 set startport 5117 set endpoint 65533 set block-size 128 set num-blocks-per-user 8 next   
end 
```

# IP pools and VIPs as local IP addresses

IP pools and VIPs are considered local IP addresses if responding to ARP requests on these external IP addresses is enabled (set arp-reply enable, by default). In this case, the FortiGate is considered a destination for those IP addresses and can receive reply traffic at the application layer successfully. 

However, as a side-effect, once an IP pool or VIP has been configured, even if it is never used in a firewall policy, the FortiGate considers it as a local address and will not forward traffic based on the routing table. Therefore, any unused IP pools or VIPs should be deleted to prevent any unexpected behavior. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/84b4e02be994eb92f8f5638a2a0a414ad397208eae9b61b95b9b122eb4665136.jpg)


For a history of behavior changes related to IP pools and VIPs, see Technical Tip: IP pool and virtual IP behavior changes in FortiOS 6.4, 7.0, 7.2, and 7.4. 

# Central SNAT

The central SNAT table enables you to define and control (with more granularity) the address translation performed by FortiGate. With the NAT table, you can define the rules for the source address or address group, and which IP pool the destination address uses. 

FortiGate reads the NAT rules from the top down until it hits a matching rule for the incoming address. This enables you to create multiple NAT policies that dictate which IP pool is used based on source address, destination address, and source port. NAT policies can be rearranged within the policy list. NAT policies are applied to network traffic after a security policy. 

The central SNAT table allows you to create, edit, delete, and clone central SNAT entries. 

# Central SNAT notes

l The central NAT feature is not enabled by default. 

l If central NAT is enabled, the NAT option under IPv4 policies is skipped and SNAT must be done via central-snat-map. The firewall policy list and dialog boxes have messages and redirection links to show this information. 

l If NGFW mode is policy-based, then it is assumed that central NAT (specifically SNAT) is enabled implicitly. 

# Sample configuration

# To enable central SNAT from the GUI:

1. In System $>$ Settings, under System Operations Settings, enable Central SNAT. 

2. Click Apply. 

# To enable or disable central SNAT using the CLI:

```txt
config system settings set central-nat {enable | disable} end 
```

When central NAT is enabled, Policy & Objects displays the Central SNAT section. 

The Central SNAT policy has many options: 

<table><tr><td>Field</td><td>Description</td></tr><tr><td>Type</td><td>Specify whether you are performing SNAT on IPv4 or IPv6. This option only appears when IPv6 is enabled under Feature Visibility.</td></tr><tr><td>Incoming Interface</td><td>Specify one or more interfaces for the ingress traffic.</td></tr><tr><td>Outgoing Interface</td><td>Specify one or more interfaces for the egress traffic.</td></tr><tr><td>Source Address</td><td>Specify the address or address group of the source.</td></tr><tr><td>Destination Address</td><td>Specify the address or address group of the destination.</td></tr><tr><td>NAT</td><td>Enable or disable to perform NAT. When disabled, no source address translation will occur.</td></tr><tr><td>IP Pool Configuration</td><td>Use outgoing interface address: 
• Use the address of the outgoing interfaces as source address.
Use Dynamic IP Pool: 
• Choose an IP Pool to perform source NAT.</td></tr><tr><td>Protocol</td><td>Choose from any, TCP, UDP, SCTP, or specify the protocol number to match. For example, for ICMP, click specify with the protocol number 1.</td></tr><tr><td>Explicit port mapping</td><td>Enable in order to match this NAT policy only when the following ports are a match: 
• Choose an original source port from one to 65535. NAT'd port will be chosen by the FortiGate based on the IP Pool configuration.
Explicit port mapping cannot apply to some protocols which do not use ports, such as ICMP. When enabling a NAT policy which uses Explicit port mapping, always consider that ICMP traffic will not match this policy.
When using IP Pools, only the Overload type IP Pool allows Explicit port mapping. When Explicit port mapping is applied, you must define an original source port range and a translated sort port range. The source port will map one to one with the translated port.
Refer to Dynamic SNAT to understand how each IP Pool type works.</td></tr><tr><td>Comments</td><td>Enter comments for this NAT policy.</td></tr><tr><td>Enable this policy</td><td>Enable or disable this policy.</td></tr></table>

# To configure central SNAT using the CLI:

```typescript
config firewall central-snat-map edit <policyID number> set status {enable | disable} set orig-addr <valid address object preconfigured on the FortiGate> set srcintf <name of interface on the FortiGate> set dst-addr <valid address object preconfigured on the FortiGate> set dstintf <name of interface on the FortiGate> set protocol <integer for protocol number> set dst-port <integer for destination port or port range> set orig-port <integer for original port number> set nat-port <integer for translated port number> set comments <string> next end 
```

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/a0397d61ec7f8b4b45d1dbcd9b75b001152bd65877b7b820352968bfb7354582.jpg)


Setting the destination port for traffic matching is available when the protocols are TCP, UDP, or SCTP. 

The following examples demonstrate configuring central SNAT: 

l Example one: Apply SNAT to all traffic on page 1770 

l Example two: Apply an IP pool to all TCP traffic on page 1770 

l Example three: Apply an IP pool to all traffic with a specific original port range on page 1772 

l Example four: Create two central SNAT rules on page 1773 

l Example five: Fine-tuning source port behavior on page 1775 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/8ff034421000b3f3af55b691ceb57a275fd769ea358ee64b4ad2d0462c23f19e.jpg)


IP address external feed objects can also be used as the source address of central SNAT policies. See Apply external feed connectors as source addresses in central SNAT on page 4401. 

# Example one: Apply SNAT to all traffic

Apply SNAT to all traffic from port2 to port3. 

# To configure from the CLI:

```txt
config firewall central-snat-map edit 1 set srcinf "port3" set dstinf "port2" set orig-addr "all" set dst-addr "all" next end 
```

# Example two: Apply an IP pool to all TCP traffic

Apply an IP pool to all traffic from port3 to port2 that are TCP. NAT all other traffic using the outgoing interface IP. 

# To configure from the CLI:

```batch
config firewall1ppool edit"Overload-IPPOOL" set startup 192.168.2.201 set endip 192.168.2.202 next   
end   
config firewall central-snat-map edit 1 set srcintf "port3" set dstintf "port2" set orig-addr "all" set dst-addr "all" set protocol 6 set nat-ippool "Overload-IPPOOL" next 
```

```txt
edit 2 set srcintf "port3" set dstintf "port2" set orig-addr "all" set dst-addr "all" next end 
```

# To collect session table output from the CLI:

```txt
diagnose sys session list 
```

The TCP session (protocol 6) is NAT’d with Overload-IPPOOL to 192.168.2.201: 

session info: proto=6 proto_state=05 duration=14 expire=0 timeout=3600 flags=00000000 socktype=0   
socketport $\equiv 0$ av_idx $=$ 0 use $= 3$ origin-shaper $=$ reply-shaper $=$ per_ip_shaper $=$ class_id $\equiv 0$ ha_id $\equiv 0$ policy_dir $\equiv 0$ tunnel=/ vlan_cos $\coloneqq 0 / 255$ state $\equiv$ may_dirty   
statistic(bytes/packets/allow_err): org $\equiv$ 860/7/1 reply $\equiv$ 555/8/1 tuples $= 2$ tx speed(Bps/kbps): 60/0 rx speed(Bps/kbps): 38/0   
orgin->sink: org pre->post, reply pre->post dev $= 9 - > 6 / 6 - > 9$ gwy $\equiv$ 192.168.2.1/192.168.0.10   
hook $\equiv$ post dir $\equiv$ org act $\equiv$ snat 192.168.0.10:49531->23.57.57.114:443(192.168.2.201:61776)   
hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 23.57.57.114:443->192.168.2.201:61776(192.168.0.10:49531)   
pos/(before,after) $0 / (0,0)$ , $0 / (0,0)$ dst_mac $\equiv$ 04:d5:90:5f:a2:2a   
misc $\equiv$ 0 policy_id $= 2$ auth_info $\equiv$ 0 ck_client_info $\equiv$ 0 vd $= 0$ serial $\equiv$ 00011065 tos $\equiv$ ff/ff app_list $\equiv$ 0 app $\equiv$ 0 url_cat $= 0$ sdwan_mbr_seq $\equiv$ 0 sdwan_service_id $= 0$ rpdb_link_id $=$ 00000000 rpdb_svc_id $=$ 0 ngfwid=n/a   
npu_state $= 0\times 040000$ 

A UDP session (protocol 17) is NAT’d to the outgoing interface IP address 192.168.2.86: 

session info: proto=17 proto_state=01 duration=16 expire=163 timeout=0 flags=0000000 socktype=0   
socketport $\equiv 0$ av_idx $=$ 0 use $= 3$ origin-shaper=   
reply-shaper=   
per_ip_shaper=   
class_id $\equiv 0$ ha_id $\equiv 0$ policy_dir $\equiv 0$ tunnel=/ helper $\equiv$ dns-udp vlan_cost $\equiv 0 / 255$ state $\equiv$ may_dirty   
statistic(bytes/packets/allow_err): org $= 59 / 1 / 1$ reply $= 187 / 1 / 1$ tuples $= 2$ tx speed(Bps/kbps): 3/0 rx speed(Bps/kbps): 11/0   
orgin->sink: org pre->post, reply pre->post dev $= 9 - > 6 / 6 - > 9$ gwy $= 192.168.2.1 / 192.168.0.10$ hook $\equiv$ post dir $\equiv$ org act $\equiv$ snat 192.168.0.10:52177->4.2.2.1:53(192.168.2.86:61770)   
hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 4.2.2.1:53->192.168.2.86:61770(192.168.0.10:52177)   
dst_mac $\equiv 04$ :d5:90:5f:a2:2a   
misc $=$ O policy_id $= 2$ auth_info $=$ O chk_client_info $=$ O vd $=$ O   
serial $=$ 00011061 tos $=$ ff/ff app_list $=$ O app $=$ O url_cat $=$ O   
sdwan_mbr_seq $=$ O sdwan_service_id $=$ O 

```shell
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a  
npu_state=0x040000 
```

# Example three: Apply an IP pool to all traffic with a specific original port range

Apply an IP Pool to all traffic from port3 to port2 that have a specific original port range, mapping the ports to the same NAT'd port range. Nat all other traffic using the outgoing interface IP. 

# To configure from the CLI:

```tcl
config firewall central-snat-map  
edit 1  
set srcintf "port3"  
set dstintf "port2"  
set orig-addr "all"  
set dst-addr "all"  
set orig-port 50000-65535  
set nat-ippool "Overload-IPPOOL"  
set nat-port 50000-65535  
next  
edit 2  
set srcintf "port3"  
set dstintf "port2"  
set orig-addr "all"  
set dst-addr "all"  
next  
end 
```

# To collect session table output from the CLI:

```txt
diagnose sys session list 
```

Traffic with original port in the range between 50000-65535 will be NAT'd with the Overload type IP Pool. The mapped port is in the same port range: 

session info: proto=17 proto_state=01 duration=3 expire=176 timeout=0 flags=0000000 socktype=0   
socketport $=$ 0 av_idx $=$ 0 use $= 3$ origin-shaper $\equiv$ reply-shaper $\equiv$ per_ip_shaper $\equiv$ class_id $=$ 0 ha_id $=$ 0 policy_dir $=$ 0 tunnel=/ helper=dns-udp vlan_cost=0/255   
state $\equiv$ may_dirty   
statistic(bytes/packets/allow_err): org $= 71 / 1 / 1$ reply $= 123 / 1 / 1$ tuples $= 2$ tx speed(Bps/kbps): 23/0 rx speed(Bps/kbps): 40/0   
orgin->sink: org pre->post, reply pre->post dev $= 9 - > 6 / 6 - > 9$ gwy $= 192.168.2.1 / 192.168.0.10$ hook $\equiv$ post dir $\equiv$ org act $\equiv$ snat 192.168.0.10:52540->4.2.2.1:53(192.168.2.201:52540)   
hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 4.2.2.1:53->192.168.2.201:52540(192.168.0.10:52540)   
dst_mac $= 04$ d5:90:5f:a2:2a   
misc $=$ O policy_id $= 2$ auth_info $=$ O chk_client_info $=$ O vd $=$ O   
serial $= 00011399$ tos $=$ ff/ff app_list $=$ O app $=$ O url_cat $=$ O 

sdwan_mbr_seq $= 0$ sdwan_service_id $= 0$ rpdb_link_id $= 00000000$ rpdb_svc_id $= 0$ ngfwid $\equiv n / a$ npu_state $= 0\times 040000$ 

Traffic with original port outside the range of 50000-65535 will be NAT'd to the outgoing interface IP: 

session info: proto=6 proto_state=01 duration=3 expire=3597 timeout=3600 flags=00000000 socktype=0   
socket $= 0$ avidx $\coloneqq 0$ use $= 3$ origin-shaper $=$ reply-shaper $=$ per_ip_shaper $=$ class_id $= 0$ ha_id $= 0$ policy_dir $= 0$ tunnel=/vlan_cost $= 0 / 255$ state $\equiv$ may_dirty   
statistic(bytes/packets/allow_err): org $= 2262 / 10 / 1$ reply $= 2526 / 11 / 1$ tuples $= 2$ tx speed(Bps/kbps): 741/5 rx speed(Bps/kbps): 828/6   
orgin->sink: org pre->post, reply pre->post dev $= 9 - > 6 / 6 - > 9$ gwy $= 192.168.2.1 / 192.168.0.10$ hook $\equiv$ post dir $\equiv$ org act $\equiv$ snat 192.168.0.10:49805->142.250.68.66:443(192.168.2.86:62214)   
hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 142.250.68.66:443->192.168.2.86:62214(192.168.0.10:49805)   
pos/(before,after) $0 / (0,0)$ , $0 / (0,0)$ dst MAC $= 04$ :d5:90:5f:a2:2a   
misc $= 0$ policy_id $= 2$ auth_info $= 0$ chk_client_info $= 0$ vd $= 0$ serial $= 0001139a$ tos $\equiv$ ff/ff app_list $\equiv 0$ app $\equiv 0$ url_cat $= 0$ sdwan_mbr_seq $\equiv 0$ sdwan_service_id $= 0$ rpdb_link_id $= 00000000$ rpdb_svc_id $= 0$ ngfwid=n/a   
npu_state $= 0x040000$ 

Protocols which do not use ports, such as ICMP, will be NAT'd to the outgoing interface IP: 

session info: proto=1 proto_state=00 duration=7 expire=59 timeout=0 flags=00000000 socktype=0   
socketport $= 0$ av_idx $= 0$ use $= 3$ origin-shaper $\equiv$ reply-shaper $\equiv$ per_ip_shaper $\equiv$ class_id $= 0$ ha_id $= 0$ policy_dir $= 0$ tunnel=/ vlan_cos $= 0 / 255$ state $\equiv$ may_dirty   
statistic(bytes/packets/allow_err): org $= 480 / 8 / 1$ reply $= 480 / 8 / 1$ tuples $= 2$ tx speed(Bps/kbps):66/0 rx speed(Bps/kbps):66/0   
orgin->sink: org pre->post, reply pre->post dev $= 9 - > 6 / 6 - > 9$ gwy $= 192.168.2.1 / 192.168.0.10$ hook $\equiv$ post dir $\equiv$ org act $\equiv$ smat 192.168.0.10:1->4.2.2.1:8(192.168.2.86:62209)   
hook $\equiv$ pre dir $\equiv$ reply act $\equiv$ dnat 4.2.2.1:62209->192.168.2.86:0(192.168.0.10:1)   
dst MAC $= 04$ d5:90:5f:a2:2a   
misc $= 0$ policy_id $= 2$ auth_info $= 0$ chk_client_info $= 0$ vd $= 0$ serial $= 0001138b$ tos $=$ ff/ff app_list $= 0$ app $= 0$ url_cat $= 0$ sdwan_mbr_seq $= 0$ sdwan_service_id $= 0$ rpdb_link_id $= 00000000$ rpdb_svc_id $= 0$ ngfwid=n/a   
npu_state $= 0\times 040000$ 

# Example four: Create two central SNAT rules

In the following example, two central SNAT rules will be created: 

l Rule 3 will have a destination port set and IP pool test-ippool4-3 applied. 

l Rule 5 will have IP pool test-ippool4-1 applied but will not set the destination port. 

Example traffic will then be passed to see how the rule is matched. 

# To test central SNAT rule destination port support:

1. Configure central SNAT rule 3 with the destination port range specified: 

```txt
config firewall1 ippool edit "test-ippool4-3" set startup 172.16.200.150 set endip 172.16.200.150 next   
end   
config firewall central-snat-map edit 3 set srcintf "port24" set dstintf "port17" set orig-addr "all" set dst-addr "all" set protocol 6 set nat-ippool "test-ippool4-3" set dst-port 80-443 next   
end 
```

2. Configure central SNAT rule 5: 

```txt
config firewall1 ippool edit "test-ippool4-1" set startup 172.16.200.151 set endip 172.16.200.151 next   
end   
config firewall central-snat-map edit 5 set srcintf "port24" set dstintf "port17" set orig-addr "all" set dst-addr "all" set nat-ippool "test-ippool4-1" next   
end 
```

3. Send HTTP traffic to pass through the FortiGate that is expected to match central SNAT rule 3. IP pool test-ippool4-3 will perform source NAT. 

4. Check the session to review for expected behavior: 

```txt
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=2 expire=3599 timeout=3600 flags=00000000  
socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper= 
```

```txt
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty f00  
statistic(bytes/packets/allow_err): org=1800/31/1 reply=77304/60/1 tuples=2  
tx speed(Bps/kbps): 602/4 rx speed(Bps/kbps): 25854/206  
origin->sink: org pre->post, reply pre->post dev=24->17/17->24 gwy=172.16.200.55/10.1.100.42  
hook=post dir=org act=snat 10.1.100.42:46731->172.16.200.55:80(172.16.200.150:46731)  
hook=pre dir=reply act=dnat 172.16.200.55:80->172.16.200.150:46731(10.1.100.42:46731)  
pos/(before,after) 0/(0,0), 0/(0,0)  
misc=0 policy_id=99 pol_uuididx=15864 auth_info=0 chk_client_info=0 vd=0  
serial=00003c37 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x400001 no_offload  
no_ofld_reason: disabled-by-policy  
total session 1 
```

5. Send PING traffic to pass through the FortiGate that is expected to match central SNAT rule 5. IP pool test-ippool4-1 will perform source NAT. 

6. Check the session to review for expected behavior: 

```txt
# diagnose sys session list  
session info: proto=1 proto_state=00 duration=2 expire=59 timeout=0 flags=00000000 socktype=0  
sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=log may_dirty f00  
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2  
tx speed(Bps/kbps): 99/0 rx speed(Bps/kbps): 99/0  
origin->sink: org pre->post, reply pre->post dev=24->17/17->24 gwy=172.16.200.55/10.1.100.42  
hook=post dir=org act=snat 10.1.100.42:36732->172.16.200.55:8(172.16.200.151:36732)  
hook=pre dir-reply act=dnat 172.16.200.55:36732->172.16.200.151:0(10.1.100.42:36732)  
misc=0 policy_id=99 pol_uuid_idx=15864 auth_info=0 chk_client_info=0 vd=0  
serial=00003f62 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x400001 no_offload  
no_ofld_reason: disabled-by-policy  
total session 1 
```

# Example five: Fine-tuning source port behavior

FortiOS supports maintaining or altering the original source port in SNAT using the port-preserve command: 

l When port-preserve is enabled, SNAT will use the original source port if it is not already in use. This is the default. 

l When port-preserve is disabled, SNAT will always change the source port to use the next higher, available port in the range. When the highest available port is reached, the counter will roll back to the first available port in the range. This allows ports to remain free until the counter rolls back to them. 

The port-preserve command is available for the central SNAT or for firewall policies when NAT is enabled. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/3ab8f9caf261b92f6f57f62f22e64ce1d21bcba6268982de2fd31d5644f9eb29.jpg)


Only ports within the source port range of 5117 to 65533 will be preserved. Anything below 5117 will be translated to a port higher than 5117 based on the internal SNAT source port algorithm. If your source port is less than 5117 and you want to preserve it, explicit port mapping must be used. For more information, see Explicit port mapping on page 1769. 

# To configure source port behavior for central SNAT:

```txt
config firewall central-snat-map edit 1 set port-preserve {enable | disable} next end 
```

# To preserve the original source port in a firewall policy:

1. Enable original source port preservation in the policy: 

```txt
config firewall policy  
edit2 set srcinf "port7"  
set dstinf "port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set nat enable  
set port-preserve enable  
next  
end 
```

2. Check the session after the first traffic passes through the FortiGate: 

```python
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=7 expire=3594 timeout=3600 refresh_dir=both  
flags=00000000 socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty src-vis  
statistic(bytes/packets/allow_err): org=165/3/1 reply=112/2/1 tuples=2  
tx speed(Bps/kbps): 21/0 rx speed(Bps/kbps): 14/0  
origin->sink: org pre->post, reply pre->post dev=15->9/9->15 gwy=0.0.0.0/10.2.2.1  
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:2156(172.16.200.199:5162)  
hook=pre dir-reply act=dnat 172.16.200.155:2156->172.16.200.199:5162(10.1.100.42:20042)  
po/(before,after) 0/(0,0), 0/(0,0)  
src_mac=94:ff:3c:6e:d2:90 dst_mac=00:0c:29:3d:83:02  
misc=0 policy_id=2 pol_uuididx=16000 auth_info=0 chk_client_info=0 vd=1 
```

```txt
serial=0001cf04 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=00000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: mac-host-check disabled-by-policy  
total session: 1 
```

SNAT uses source port 5162. 

3. Clear the old session. 

4. Send traffic again with the same source port from the client. 

5. Check the new session: 

```ini
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=4 expire=3598 timeout=3600 refresh_dir=both  
flags=0000000 socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty src-vis  
statistic(bytes/packets/allow_err): org=165/3/1 reply=112/2/1 tuples=2  
tx speed(Bps/kbps): 41/0 rx speed(Bps/kbps): 28/0  
origin->sink: org pre->post, reply pre->post dev=15->9/9->15 gwy=0.0.0.0/10.2.2.1  
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:2156(172.16.200.199:5162)  
hook=pre dir=reply act=dnat 172.16.200.155:2156->172.16.200.199:5162(10.1.100.42:20042)  
pos/(before,after) 0/(0,0), 0/(0,0)  
src_mac=94:ff:3c:6e:d2:90 dst_mac=00:0c:29:3d:83:02  
misc=0 policy_id=2 pol_uuididx=16000 auth_info=0 chk_client_info=0 vd=1  
serial=0001d0bf tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: mac-host-check disabled-by-policy  
total session: 1 
```

The same source port has been used. 

# To alter the original source port in a firewall policy:

1. Disable original source port preservation in the policy: 

```tcl
config firewall policy  
edit2  
set srcintf"port7"  
set dstintf"port1"  
set action accept  
set srcaddr "all"  
set dstaddr "all"  
set schedule "always"  
set service "ALL"  
set nat enable  
set port-preserve disable 
```

```txt
next end 
```

2. Check the session after the first traffic passes through the FortiGate: 

```ini
# diagnose sys session list  
session info: proto=6 proto_state=05 duration=34 expire=113 timeout=3600 refresh_dir=both  
flags=0000000 socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty  
statistic(bytes/packets/allow_err): org=269/5/1 reply=164/3/1 tuples=2  
tx speed(Bps/kbps): 4/0 rx speed(Bps/kbps): 2/0  
origin->sink: org pre->post, reply pre->post dev=15->9/9->15 gwy=0.0.0.0/10.2.2.1  
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:2156(172.16.200.199:5149)  
hook=pre dir=reply act=dnat 172.16.200.155:2156->172.16.200.199:5149(10.1.100.42:20042)  
pos/(before,after) 0/(0,0), 0/(0,0)  
src_mac=94:ff:3c:6e:d2:90 dst MacDonald=0:0c:29:3d:83:02  
misc=0 policy_id=2 pol_uuididx=16000 auth_info=0 chk_client_info=0 vd=1  
serial=0004a004 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
total session: 1 
```

SNAT uses source port 5149. 

3. Clear the old session. 

4. Send traffic again with the same source port from the client. 

5. Check the new session: 

```ini
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=3 expire=3597 timeout=3600 refresh_dir=both  
flags=00000000 socktype=0 socketport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cost=0/255  
state=may_dirty  
statistic(bytes/packets/allow_err): org=165/3/1 reply=112/2/1 tuples=2  
tx speed(Bps/kbps): 49/0 rx speed(Bps/kbps): 33/0  
origin->sink: org pre->post, reply pre->post dev=15->9/9->15 gwy=0.0.0.0/10.2.2.1  
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:2156(172.16.200.199:5151)  
hook=pre dir=reply act=dnat 172.16.200.155:2156->172.16.200.199:5151(10.1.100.42:20042)  
pos/(before,after) 0/(0,0), 0/(0,0)  
src_mac=94:ff:3c:6e:d2:90 dst_mac=00:0c:29:3d:83:02  
misc=0 policy_id=2 pol_uuididx=16000 auth_info=0 chk_client_info=0 vd=1  
serial=0004a1a5 tos=ff/ff app_list=0 app=0 url_cat=0  
rpcdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00001 no_offload 
```

```yaml
no_ofld_reason: disabled-by-policy total session: 1 
```

A new source port has been used. 

6. Clear the old session again. 

7. Send traffic again with the same source port from the client. 

8. Check the new session: 

```ini
# diagnose sys session list  
session info: proto=6 proto_state=01 duration=20 expire=3581 timeout=3600 refresh_dir=both  
flags=00000000 socktype=0 sockport=0 avidx=0 use=3  
origin-shaper=  
reply-shaper=  
per_ip_shaper=  
class_id=0 ha_id=0 policy_dir=0 tunnel=/vlan_cos=0/255  
state=may_dirty  
statistic(bytes/packets/allow_err): org=165/3/1 reply=112/2/1 tuples=2  
tx speed(Bps/kbps): 8/0 rx speed(Bps/kbps): 5/0  
origin->sink: org pre->post, reply pre->post dev=15->9/9->15 gwy=0.0.0.0/10.2.2.1  
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:2156(172.16.200.199:5153)  
hook=pre dir=reply act=dnat 172.16.200.155:2156->172.16.200.199:5153(10.1.100.42:20042)  
pos/(before,after) 0/(0,0), 0/(0,0)  
src_mac=94:ff:3c:6e:d2:90 dst MacDonald=00:0c:29:3d:83:02  
misc=0 policy_id=2 pol_uuid_addr=16000 auth_info=0 chk_client_info=0 vd=1  
serial=0004a519 tos=ff/ff app_list=0 app=0 url_cat=0  
rpdb_link_id=0000000 ngfwid=n/a  
npu_state=0x00001 no_offload  
no_ofld_reason: disabled-by-policy  
total session: 1 
```

Another new source port has been used. 

# Configuring an IPv6 SNAT policy

IPv4 and IPv6 central SNAT maps are displayed in the same table. 

# To configure an IPv6 policy with central SNAT in the GUI:

1.  Enable central SNAT: 

a. In the Global VDOM, go to System $>$ VDOM. 

b. Select a VDOM and click Edit. The Edit Virtual Domain Settings pane opens. 

c. Enable Central SNAT. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/ba49b3e1adf7a841a38a56a068280d9394b2f59a40b4aa70523884b0e9d3d61e.jpg)



d. Click OK.


2. In the VDOM with central SNAT enabled (FG-traffic in this example), go to Policy & Objects > Central SNAT and click Create New. 

3. Configure the policy settings: 

a. For Type, select IPv6. 

b. Enter the interface, address, and IP pool information. 

c. Configure the remaining settings as needed. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/c560d559e1c9783db1603fe4fec1c076c1ae2d8566162c03f6f77dbbf2745e52.jpg)



d. Click OK.


The matching SNAT traffic will be handled by the IPv6 central SNAT map. 

# To configure an IPv6 policy with central SNAT in the CLI:

1. Enable central SNAT: 

```txt
config vdom edit FG-traffic 
```

```txt
config system settings set central-nat enable end next   
end 
```

2. Create an IPv6 central SNAT policy: 

```tcl
config vdom  
edit FG-traffic  
config firewall central-snat-map  
edit 2  
set type ipv6  
set srcintf "wan2"  
set dstintf "wan1"  
set orig-addr6 "all"  
set dst-addr6 "all"  
set nat-ippool6 "test-ippool6-1"  
next  
end  
next 
```

3. Verify the SNAT traffic: 

```txt
(FG-traffic) # diagnose sniffer packet any icmp6 4   
interfaces=[any]   
filters=[icmp6]   
3.602891 wan2 in 2000:10:1:100::41 -> 2000:172:16:200::55: icmp6: echo request seq 0   
3.602942 wan1 out 2000:172:16:200::199 -> 2000:172:16:200::55: icmp6: echo request seq 0   
3.603236 wan1 in 2000:172:16:200::55 -> 2000:172:16:200::199: icmp6: echo reply seq 0   
3.603249 wan2 out 2000:172:16:200::55 -> 2000:10:1:100::41: icmp6: echo reply seq 0   
4.602559 wan2 in 2000:10:1:100::41 -> 2000:172:16:200::55: icmp6: echo request seq 1   
4.602575 wan1 out 2000:172:16:200::199 -> 2000:172:16:200::55: icmp6: echo request seq 1   
4.602956 wan1 in 2000:172:16:200::55 -> 2000:172:16:200::199: icmp6: echo reply seq 1   
4.602964 wan2 out 2000:172:16:200::55 -> 2000:10:1:100::41: icmp6: echo reply seq 1   
^C   
8 packets received by filter   
O packets dropped by kernel 
```

# SNAT policies with virtual wire pairs

Source NAT (SNAT) can be configured in IPv4 and IPv6 policies with virtual wire pair (VWP) interfaces, and between VWP interfaces when central NAT is enabled. 

# To configure a policy using SNAT and a VWP interface when central NAT is disabled:

1. Create the VWP interface: 

```txt
config system virtual-wire-pair edit "test-vw-1" 
```

```txt
set member "port1" "port4" next end 
```

2. Create the IP pool. The IP pool must have a different subnet than the VWP peers. 

```batch
config firewall ippool  
edit"wp-pool-1"  
set startup 172.16.222.99  
set endip 172.16.222.100  
next  
end 
```

3. Configure the firewall policy: 

```txt
config firewall policy edit 88 set srcintf"port4" set dstintf"port1" set srcaddr"all" set dstaddr"all" set action accept set schedule"always" set service "ALL" set logtraffic all set nat enable set ippool enable set poolname "vwp-pool-1" next end 
```

4. Verify the IP pool functions as expected and traffic passes through: 

```txt
diagnose sniffer packet any icmp 4   
interfaces=[any]   
filters=[icmp]   
23.438095 port4 in 172.16.200.11 -> 172.16.200.156: icmp: echo request   
23.438126 port1 out 172.16.222.100 -> 172.16.200.156: icmp: echo request   
23.438492 port1 in 172.16.200.156 -> 172.16.222.100: icmp: echo reply   
23.438501 port4 out 172.16.200.156 -> 172.16.200.11: icmp: echo reply   
24.439305 port4 in 172.16.200.11 -> 172.16.200.156: icmp: echo request   
24.439319 port1 out 172.16.222.100 -> 172.16.200.156: icmp: echo request   
24.439684 port1 in 172.16.200.156 -> 172.16.222.100: icmp: echo reply   
24.439692 port4 out 172.16.200.156 -> 172.16.200.11: icmp: echo reply   
8 packets received by filter   
0 packets dropped by kernel 
```

# To configure a SNAT between VWP interfaces when central NAT is enabled:

1. Enable central NAT: 

```txt
config system settings set central-nat enable end 
```

2. Create the VWP interface: 

```txt
config system virtual-wire-pair edit "test-vw-1" set member "port1" "port4" next end 
```

3. Create the IP pool. The IP pool must have a different subnet than the VWP peers. 

```txt
config firewall ippool edit"wp-pool-1" set startup 172.16.222.99 set endip 172.16.222.100 next   
end 
```

4. Configure the SNAT policy: 

```txt
config firewall central-snat-map edit2 set srcintf"port4" set dstintf"port1" set orig-addr "all" set dst-addr "all" set nat-ippool "vwp-pool-1" next end 
```

5. Configure the firewall policy: 

```txt
config firewall policy  
edit 90  
set srcintf "port4"  
set dstintf "port1"  
set srcaddr "all"  
set dstaddr "all"  
set action accept  
set schedule "always"  
set service "ALL"  
set logtraffic all  
next  
end 
```

# Destination NAT

Network Address Translation (NAT) is the process that enables a single device, such as a router or firewall, to act as an agent between the internet or public network and a local or private network. This agent acts in real-time to translate the source or destination IP address of a client or server on the network interface. NAT can be subdivided into two types: 

l Source NAT (SNAT) 

l Destination NAT (DNAT) 

This section is about DNAT. For information about SNAT, see Source NAT on page 1757. 

A virtual IP (VIP) maps external IP addresses to internal IP addresses for DNAT. See Configuring VIPs on page 1784 and Configuring VIP groups on page 1787. 

The following types of VIPs can be created: 

<table><tr><td>Static VIP</td><td>A virtual IP that maps an IP address or range to another IP address or range. Custom settings can allow the VIP to be filtered by Source Address and/or services, so that the VIP only applies to the filtered traffic. See Static virtual IPs on page 1788.</td></tr><tr><td>Static VIP with services</td><td>A virtual IP that defines services for a single port number mapping. See Virtual IP with services on page 1790.</td></tr><tr><td>Static VIP with port forwarding</td><td>A virtual IP that hides the port number for an internal server or maps several internal servers to the same public IP address. See Virtual IPs with port forwarding on page 1792. See also .</td></tr><tr><td>FQDN-based VIP</td><td>A virtual IP mapped to an FQDN. See Configure FQDN-based VIPs on page 1805.</td></tr><tr><td>Virtual server load balancing</td><td>A special type of virtual IP used to implement server load balancing. See Virtual server load balance on page 1793. Virtual IPs can also be used for server load balance multiplexing. See Virtual server load balance multiplexing on page 1803.</td></tr><tr><td>Central DNAT</td><td>Where DNAT is configured by creating virtual IPs and selecting the VIPs in firewall policies, central NAT is not configured in the firewall policy. Central NAT is enabled in System Settings. When enabled, the Policy &amp; Objects tree displays the Central SNAT policy option. Use the Central SNAT policy to configure VIPs as separate objects. During use, FortiGate reads the enabled NAT rules from the top down, until it locates a matching rule. See Central DNAT on page 1806.</td></tr></table>

See also Configuring PCP port mapping with SNAT and DNAT on page 1859. 

# Configuring VIPs

Virtual IPs can be configured for IPv4 and IPv6. After creating the VIP, add it to a firewall policy. 

FortiOS does not check whether VIPs overlap. As a result, you can configure multiple VIPs with the same external interface and IP. However, you can view overlapping VIPs in the security rating report. See Viewing VIP overlap in security rating reports on page 1786. 

# To configure a VIP in the GUI:

1. Go to Policy & Objects $>$ Virtual IPs. 

2. Select the Virtual IP tab, and click Create New. 

3. Configure the following settings: 

<table><tr><td>Name</td><td>Enter a name for the VIP.</td></tr><tr><td>Comments</td><td>Enter a description of the VIP.</td></tr><tr><td>Color</td><td>Click Change to select a color for the VIP.</td></tr><tr><td>Network</td><td></td></tr><tr><td>Interface (extintf)</td><td>The external interface that the firewall policy source interface must match.
For example, if the external interface is port1, then the VIP can be used in a policy from port1 to port3, but not in a policy from port2 to port3.
If the external interface is any, then the VIP can be used in any firewall policy.</td></tr><tr><td>Type (type)</td><td>• Static NAT - Use an external IP address or address range.
• FQDN - Use an external IP or FQDN address.
• load-balance (CLI only) - Load balance traffic.
• server-load-balance - Load balance traffic across multiple servers. SSL processing can be offloaded to the FortiGate. This type of VIP is configure from Policy &amp; Objects &gt; Virtual Servers.
• dns-translation (CLI only) - DNS translation.
• access-proxy - Used for ZTNA. See ZTNA HTTPS access proxy example on page 1566 for details.</td></tr><tr><td>External IP address/range (extip)</td><td>In a static NAT VIP, the external IP address is the IP address that the FortiGate listens for traffic on.
When the external interface is not any, 0.0.0.0 can be used to make the external IP address equivalent to the external interface's IP address.
The external IP address is also used to perform SNAT for the mapped server when the server outbound traffic with a destination interface that matches the external interface. The firewall policy must also have NAT enabled.</td></tr><tr><td>Map to</td><td></td></tr><tr><td>IPv4 address/range (mappedip)</td><td>The IPv4 address or range that the internal resource is being mapped to.</td></tr><tr><td>IPv6 address/range (ipv6-mappedip)</td><td>The IPv6 address or range that the internal resource is being mapped to.</td></tr><tr><td>Optional Filters</td><td>Enable to access additional options.</td></tr><tr><td>Source address (src-filter)</td><td>Restrict the source IP address, address range, or subnet that is allowed to access the VIP.</td></tr><tr><td>Services (service)</td><td>Set the services that are allowed to be mapped.</td></tr><tr><td>Port Forwarding (portforward)</td><td>Enable port forwarding and display additional options.
Enable port forwarding to specify the port (mappedport) to map to.</td></tr><tr><td>Protocol (protocol)</td><td>Select the protocol to use when forwarding packets to the port.</td></tr><tr><td>Port Mapping Type</td><td>• One to one - Each external service port is mapped to one port. A range is allowed, but the number of ports should be the same.
• Many to Many - The port mapping can be one to one, one to many, or many to one. There are no restrictions on how many external ports must map to internal ports.</td></tr><tr><td>External service port (exportport)</td><td>Enter the external service port range to be mapped to a port range on the destination network.</td></tr><tr><td>Map to IPv4 port (mappedport)</td><td>Enter the mapped IPv4 port range on the destination network.</td></tr><tr><td>Map to IPv6 port (ipv6-mappedport)</td><td>Enter the mapped IPv6 port range on the destination network.</td></tr></table>

4. Click OK to save the VIP. 

# Viewing VIP overlap in security rating reports

There is no overlap check for VIPs, so there are no constraints when configuring multiple VIPs with the same external interface and IP. A new security rating report alerts users of any VIP overlaps. 

# To configure two VIPs with the same external interface and IP:

```txt
config firewallvip edit"test-vip44-1" setextip10.1.100.154 setmappedip"172.16.200.156" setextinf "port24"   
next edit"test-vip44-1Clone" setextip10.1.100.154 setmappedip"172.16.200.156" setextinf "port24" setsrc-filter 10.1.100.11 
```

next end 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/fcdc927a692591d22b8b0da17495f8358d6b65aa1b34d2be37ef03a0cc305f19.jpg)


No error message appears regarding the overlapping VIPs. 

# To view the security rating report:

1. Go to Security Fabric $>$ Security Rating and click the Optimization scorecard. 

2. Expand the Failed section. The Virtual IP Overlap results show an overlap (test-vip44-1 and test-vip44-1_ clone) on the root FortiGate. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9a5946e138be758e8d0e76b7838f2578aa7b68cec9658a19cb1c836f8727c744.jpg)


# Configuring VIP groups

Virtual IP addresses (VIPs) can be organized into groups. After creating the VIP group, add it to a firewall policy. 

VIP groups are useful when multiple VIPs are used together in firewall policies. If the VIP group members change, or a group member's settings change (such as the IP address, port, or port mapping type), then those changes are automatically updated in the corresponding firewall policies. 

The following table summarizes which VIP types are allowed and not allowed to be members of a VIP group: 

<table><tr><td>Group type</td><td>VIP types allowed as members</td><td>VIP types not allowed as members</td></tr><tr><td>IPv4</td><td>• Static NAT
• Load balance
• DNS translation</td><td>• Access proxy
• Server load balance</td></tr><tr><td></td><td>• FQDN</td><td></td></tr><tr><td>IPv6</td><td>• Static NAT</td><td>• Access proxy
• Server load balance</td></tr></table>

Different VIP types can be added to the same group. 

# To configure a VIP group in the GUI:

1. Go to Policy & Objects $>$ Virtual IPs. 

2. Navigate to the Virtual IP Group or IPv6 Virtual IP Group tab. 

3. Click Create new. 

4. Enter a name. 

5. Optionally, enter additional information in the Comments field. 

6. For IPv4 groups, select the Interface. Select a specific interface if all of the VIPs are on the same interface; otherwise, select any. 

7. Click the $^ +$ in the Members field and select the members to add to the group. 

8. Click OK. 

# To configure an IPv4 VIP group in the CLI:

```txt
config firewallvipgrp edit <name> set interface <name> set member <vip1> <vip2> ... next end 
```

# To configure an IPv6 VIP group in the CLI:

```txt
config firewall1vipgrp6 edit <name> set member <vip1> <vip2> ... next end 
```

# Static virtual IPs

Static Virtual IPs (VIP) are used to map external IP addresses to internal IP addresses. This is also called destination NAT, where a packet's destination is being NAT'd, or mapped, to a different address. 

Static VIPs are commonly used to map public IP addresses to resources behind the FortiGate that use private IP addresses. A static one-to-one VIP is when the entire port range is mapped. A port forwarding VIP is when the mapping is configured on a specific port or port range. 

When Central NAT is enabled, DNAT is no longer configured on the Policy & Objects $>$ Virtual IPs page and is instead configured on the Policy & Objects $>$ DNAT & Virtual IPs page. See Central DNAT on page 1806 for more information. 

# Sample configuration

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/abbd69123c89a2ec83a50a852b064c4126b718080947e3e175bea8cce0fb761f.jpg)


# To create a virtual IP in the GUI:

1. Go to Policy & Objects $>$ Virtual IPs or, if Central NAT is enabled, Policy & Objects $>$ DNAT & Virtual IPs. 

2. Select the Virtual IP or IPv6 Virtual IP tab based on the IP versions used. 

3. Click Create new. 

4. Enter a unique name for the virtual IP. 

5. Enter values for the external IP address/range and map to IPv4/IPv6 address/range fields. 

6. Click OK. 

# To create a virtual IP in the CLI:

```ruby
config firewallvip edit"Internal_PeWebServer" setextip10.1.100.199 setextinf "any" setmappedip"172.16.200.55" next   
end 
```

# To apply a virtual IP to policy in the CLI:

```txt
config firewall policy edit8 setname"Example_Virtual_IP_in_Policy" set srcintf"wan2" set dstintf"internal" set srcaddr"all" set dstaddr "Internal_WebServer" set action accept set schedule"always" set service"ALL" set nat enable next end 
```

# IP pools and VIPs as local IP addresses

IP pools and VIPs are considered local IP addresses if responding to ARP requests on these external IP addresses is enabled (set arp-reply enable, by default). In this case, the FortiGate is considered a destination for those IP addresses and can receive reply traffic at the application layer successfully. 

However, as a side-effect, once an IP pool or VIP has been configured, even if it is never used in a firewall policy, the FortiGate considers it as a local address and will not forward traffic based on the routing table. Therefore, any unused IP pools or VIPs should be deleted to prevent any unexpected behavior. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/7df622d62271637e252759886dca5c6d356d8df6b98b7805390bc82fc9342a77.jpg)


For a history of behaviour changes related to IP pools and VIPs, see Technical Tip: IP pool and virtual IP behaviour changes in FortiOS 6.4, 7.0, 7.2, and 7.4. 

# Virtual IP with services

Virtual IP with services is a more flexible virtual IP mode. This mode allows users to define services to a single port number mapping. 

This topic shows how to use virtual IP with services enabled. This example has one public external IP address. We map TCP ports 8080, 8081, and 8082 to an internal WebServer TCP port 80. This allows remote connections to communicate with a server behind the firewall. 

# Sample configuration

# To create a virtual IP with services in the GUI:

1. Go to Policy & Objects $>$ Virtual IPs and select the Virtual IP tab. 

2. Click Create new. 

3. Enter a unique name for the virtual IP. 

4. Configure the fields in the Network section. For example: 

l Set Interface to any. 

l Set External IP Address/Range to 10.1.100.199. 

l Set Mapped IP Address/Range to 172.16.200.55. 

5. Enable Optional Filters and then enable Services. 

6. In the Services field, add TCP ports 8080, 8081, 8082. See Internet service customization on page 2024 for information about creating a custom port range service. 

7. Enable Port Forwarding and set Map to IPv4 port to 80. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/a51a51d3209e9e17791b9805fda69eb415db4d0e0520249f7999cb8566e7005b.jpg)


8. Click OK. 

# To see the results:

1. Apply the above virtual IP to the firewall policy. 

2. The results are: 

l Access 10.1.100.199:8080 from external network and FortiGate maps to 172.16.200.55:80 in internal network. 

l Access 10.1.100.199:8081 from external network and FortiGate maps to 172.16.200.55:80 in internal network. 

l Access 10.1.100.199:8082 from external network and FortiGate maps to 172.16.200.55:80 in internal network. 

# To create a virtual IP with services in the CLI:

```ruby
config firewallvip edit"WebServer_VIP_Services" set service "TCP_8080-8082" setextip10.1.100.199 setextinf"any" set portforward enable setmappedip"172.16.200.55" set mappedport 80 next   
end 
```

# Virtual IPs with port forwarding

If you need to hide the internal server port number or need to map several internal servers to the same public IP address, enable port-forwarding for Virtual IP. 

This topic shows how to use virtual IPs to configure port forwarding on a FortiGate unit. This example has one public external IP address. We map TCP ports 8080, 8081, and 8082 to different internal WebServers' TCP port 80. This allows remote connections to communicate with a server behind the firewall. 

# Sample configuration

# To create a virtual IP with port forwarding in the GUI:

1. Go to Policy & Objects $>$ Virtual IPs and select the Virtual IP tab. 

2. Click Create new. 

3. Enter a unique name for the virtual IP. 

4. Configure the fields in the Network section. For example: 

l Set Interface to any. 

l Set External IP Address/Range to 10.1.100.199. 

l Set Mapped IP Address/Range to 172.16.200.55. 

5. Leave Optional Filters disabled. 

6. Enable Port Forwarding and configure the fields. For example: 

l Set Protocol to TCP. 

l Set External Service Port to 8080. 

l Set Map to IPv4 port to 80. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/66815bc5c539890a4b53763a611d4ac238d8d0dd097a24d1b3376b1fd0095054.jpg)


# 7. Click OK.

8. Follow the above steps to create two additional virtual IPs. 

a. For one virtual IP: 

l Use a different Mapped IP Address/Range, for example 172.16.200.56. 

l Set External Service Port to 8081. 

l Use the same Map to IPv4 port number: 80. 

b. For the other virtual IP: 

l Use a different Mapped IP Address/Range, for example 172.16.200.57. 

l Set External Service Port to 8082. 

l Use the same Map to IPv4 port number: 80. 

9. Create a Virtual IP Group and put the above three virtual IPs into that group: 

a. Go to Policy & Objects $>$ Virtual IPs and select the Virtual IP Group tab. 

b. Click Create new. 

c. Enter a name for the group. 

d. Add the three previously created virtual IPs as members. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/2819da079f7d909a557c9129da242449f157f75678eca02f457770bbceb6bf6e.jpg)


e. Click OK. 

# To see the results:

1. Apply the above virtual IP to the Firewall policy. 

2. The results are: 

l Access 10.1.100.199:8080 from external network and FortiGate maps to 172.16.200.55:80 in internal network. 

l Access 10.1.100.199:8081 from external network and FortiGate maps to 172.16.200.56:80 in internal network. 

l Access 10.1.100.199:8082 from external network and FortiGate maps to 172.16.200.57:80 in internal network 

# Virtual server load balance

This topic shows a special virtual IP type: virtual server. Use this type of VIP to implement server load balancing. 

The FortiOS server load balancing contains all the features of a server load balancing solution. You can balance traffic across multiple backend servers based on multiple load balancing schedules including: 

l Static (failover) 

l Round robin 

l Weighted (to account for different sized servers or based on the health and performance of the server including round trip time and number of connections) 

The load balancer supports HTTP, HTTPS, IMAPS, POP3S, SMTPS, SSL/TLS, and generic TCP/UDP and IP protocols. Session persistence is supported based on the SSL session ID based on an injected HTTP cookie, or based on the HTTP or HTTPS host. SSL/TLS load balancing includes protection from protocol downgrade attacks. Server load balancing is supported on most FortiGate devices and includes up to 10,000 virtual servers on high-end systems. 

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 111 for more information. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/33fa763b917f1b350b14a354db49c9cc801c0383b94fe36f0d731d9b1b709e0c.jpg)


The following models do not support load balancing of Layer 7 protocols (HTTP, HTTPS, IMAPS, POP3S, SMTPS and SSL): FortiGate 40F, 60F and its variants. 

FortiOS HTTP and HTTPS server load balancing does not support load balancing based on URL routing. You can use FortiWeb server pools or FortiADC server load balancing to load balance sessions to two or more URL based routes. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/ec0c6d4e879d7ed6d1350e1fc42d852b9c1fbd9427ede01460f0c64943da688d.jpg)


A policy with proxy-based inspection can accept all types of protocols configured in the Virtual Server object. However, a policy with flow-based inspection can only accept TCP/UDP/IP types in the Virtual Server object. 

# Sample topology

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/90319c939e0313de0944a7a22c7dd395e82501f2162f91ffd5d08f1461633d75.jpg)


# SSL/TLS offloading

FortiGate SSL/TLS offloading is designed for the proliferation of SSL/TLS applications. The key exchange and encryption/decryption tasks are offloaded to the FortiGate unit where they are accelerated using FortiASIC technology which provides significantly more performance than a standard server or load balancer. This frees up valuable resources on the server farm to give better response to business operations. Server load balancing offloads most SSL/TLS versions including SSL 3.0, TLS 1.0, TLS 1.2, and TLS 1.3, and supports full mode or half mode SSL offloading with DH key sizes up to 4096 bits. 

FortiGate SSL offloading allows the application payload to be inspected before it reaches your servers. This prevents intrusion attempts, blocks viruses, stops unwanted applications, and prevents data loss. SSL/TLS content inspection supports TLS versions 1.0, 1.1, 1.2, and 1.3 and SSL versions 1.0, 1.1, 1.2, and 3.0. 

The certificate used for SSL/TLS offloading by the virtual server configuration may contain multiple domain names, including wildcard domains. This certificate is returned to clients attempting to connect to the real server behind the FortiGate. 

# Virtual server requirements

When creating a new virtual server, you must configure the following options: 

l Virtual Server Type. 

l Load Balancing Methods. 

l Health check monitoring (optional). 

l Session persistence (optional). 

l Virtual Server IP (External IP Address). 

l Virtual Server Port (External Port). 

l Real Servers (Mapped IP Address & Port). 

# Virtual server types

Select the protocol to be load balanced by the virtual server. If you select a general protocol such as IP, TCP, or UDP, the virtual server load balances all IP, TCP, or UDP sessions. If you select specific protocols such as HTTP, HTTPS, or SSL, you can apply additional server load balancing features such as Persistence and HTTP Multiplexing. 

<table><tr><td>HTTP</td><td>Select HTTP to load balance only HTTP sessions with the destination port number that matches the Virtual Server Port setting. Change Virtual Server Port to match the destination port of the sessions to be load balanced (usually port 80 for HTTP sessions). You can enable HTTP Multiplexing. You can also set Persistence to HTTP Cookie to enable cookie-based persistence.</td></tr><tr><td>HTTPS</td><td>Select HTTPS to load balance only HTTPS sessions with the destination port number that matches the Virtual Server Port setting. Change Virtual Server Port to match the destination port of the sessions to be load balanced (usually port 443 for HTTPS sessions). You can enable HTTP Multiplexing. You can also set Persistence to HTTP Cookie to enable cookie-based persistence, or you can set Persistence to SSL Session ID.</td></tr><tr><td>IMAPS</td><td>Select IMAPS to load balance only IMAPS sessions with the destination port number that matches the Virtual Server Port setting. Change Virtual Server Port to match the destination port of the sessions to be load balanced (usually port 993 for IMAPS sessions). You can also set Persistence to SSL Session ID.</td></tr><tr><td>POP3S</td><td>Select POP3S to load balance only POP3S sessions with the destination port number that matches the Virtual Server Port setting. Change Virtual Server Port to match the destination port of the sessions to be load balanced (usually port 995 for POP3S sessions). You can also set Persistence to SSL Session ID.</td></tr><tr><td>SMTPS</td><td>Select SMTPS to load balance only SMTPS sessions with the destination port number that matches the Virtual Server Port setting. Change Virtual Server Port to match the destination port of the sessions to be load balanced (usually port 465 for SMTPS sessions). You can also set Persistence to SSL Session ID.</td></tr><tr><td>SSL</td><td>Select SSL to load balance only SSL sessions with the destination port number that matches the Virtual Server Port setting. Change Virtual Server Port to match the destination port of the sessions to be load balanced. You can also set Persistence to SSL Session ID.</td></tr><tr><td>TCP</td><td>Select TCP to load balance only TCP sessions with the destination port number that matches the Virtual Server Port setting. Change Virtual Server Port to match the destination port of the sessions to be load balanced.</td></tr><tr><td>UDP</td><td>Select UDP to load balance only UDP sessions with the destination port number that matches the Virtual Server Port setting. Change Virtual Server Port to match the destination port of the sessions to be load balanced.</td></tr><tr><td>IP</td><td>Select IP to load balance all sessions accepted by the security policy that contains this virtual server.</td></tr></table>

# Load balancing methods

The load balancing method defines how sessions are load balanced to real servers. 

All load balancing methods do not send traffic to real servers that are down or not responding. FortiGate can only determine if a real server is not responding by using a health check monitor. You should always add at least one health check monitor to a virtual server or to real servers; otherwise load balancing might try to distribute sessions to real servers that are not functioning. 

<table><tr><td>Static</td><td>The traffic load is statically spread evenly across all real servers. Sessions are not assigned according to how busy individual real servers are. This load balancing method provides some persistence because all sessions from the same source address always go to the same real server. Because the distribution is stateless, so if a real server is added, removed, or goes up or down, the distribution is changed and persistence might be lost.</td></tr><tr><td>Round Robin</td><td>Directs new requests to the next real server. This method treats all real servers as equals regardless of response time or the number of connections. This method does not direct requests to real servers that down or non responsive.</td></tr><tr><td>Weighted</td><td>Real servers with a higher weight value receive a larger percentage of connections. Set the real server weight when adding a real server.</td></tr><tr><td>Least Session</td><td>Directs requests to the real server that has the least number of current connections. This method works best in environments where the real servers or other equipment you are load balancing all have similar capabilities. This load balancing method uses the FortiGate session table to track the number of sessions being processed by each real server. The FortiGate unit cannot detect the number of sessions actually being processed by a real server.</td></tr><tr><td>Least RTT</td><td>Directs sessions to the real server with the lowest round trip time. The round trip time is determined by a ping health check monitor. The default is 0 if no ping health check monitors are added to the virtual server.</td></tr><tr><td>First Alive</td><td>Directs sessions to the first live real server. This load balancing schedule provides real server failover protection by sending all sessions to the first live real server. If a real server fails, all sessions are sent to the next live real server. Sessions are not distributed to all real servers so all sessions are processed by the first real server only.</td></tr><tr><td>HTTP Host</td><td>Load balances HTTP host connections across multiple real servers using the host&#x27;s HTTP header to guide the connection to the correct real server.</td></tr></table>

# Health check monitoring

In the FortiGate GUI, you can configure health check monitoring so that the FortiGate unit can verify that real servers are able respond to network connection attempts. If a real server responds to connection attempts, the load balancer continues to send sessions to it. If a real server stops responding to connection attempts, the load balancer assumes that the server is down and does not send sessions to it. The health check monitor configuration determines how the load balancer tests real servers. You can use a single health check monitor for multiple load balancing configurations. You can configure TCP, HTTP, DNS, and ping health check monitors. You usually set the health check monitor to use the same protocol as the traffic being load balanced to it. For example, for an HTTP load balancing configuration, you would normally use an HTTP health check monitor. 

# Session persistence

Use persistence to ensure a user is connected to the same real server every time the user makes an HTTP, HTTPS, or SSL request that is part of the same user session. For example, if you are load balancing HTTP and HTTPS sessions to a collection of eCommerce web servers, when users make a purchase, they will be starting multiple sessions as they navigate the eCommerce site. In most cases, all the sessions started by this user during one eCommerce session should be processed by the same real server. Typically, the HTTP protocol keeps track of these related sessions using cookies. HTTP cookie persistence ensure all sessions that are part of the same user session are processed by the same real server. 

When you configure persistence, the FortiGate unit load balances a new session to a real server according to the load balance method. If the session has an HTTP cookie or an SSL session ID, the FortiGate unit sends all subsequent sessions with the same HTTP cookie or SSL session ID to the same real server. 

# Real servers

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/9b808c214086b5e645ff26e4e89f5a9328d915ba8e786a4459794ca6836e2a99.jpg)


Starting in FortiOS 7.6.4, certificate verification of the real server is enabled by default. You can manually adjust the setting using the following CLI command: 

```txt
config realservers edit <id> set verify-cert {enable | disable} next end 
```

Add real servers to a load balancing virtual server to provide information the virtual server requires to send sessions to the server. A real server configuration includes the IP address of the real server and port number the real server receives sessions on. The FortiGate unit sends sessions to the real server’s IP address using the destination port number in the real server configuration. 

When configuring a real server, you can also specify the weight (if the load balance method is set to Weighted) and you can limit the maximum number of open connections between the FortiGate unit and the real server. If the maximum number of connections is reached for the real server, the FortiGate unit automatically switches all further connection requests to other real servers until the connection number drops below the limit. Setting Maximum Connections to 0 means that the FortiGate unit does not limit the number of connections to the real server. 

# Sample of HTTP load balancing to three real web servers

This example describes the steps to configure the load balancing configuration below. In this configuration, a FortiGate unit is load balancing HTTP traffic from the Internet to three HTTP servers on the internal network. HTTP sessions are accepted at the wan1 interface with destination IP address 172.20.120.121 on TCP port 8080, and forwarded from the internal interface to the web servers. When forwarded, the destination address of the session is translated to the IP address of one of the web servers. 

This load balancing configuration also includes session persistence using HTTP cookies, round-robin load balancing, and TCP health monitoring for the real servers. Ping health monitoring consists of the FortiGate unit using ICMP ping to ensure the web servers can respond to network traffic. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/3d03de07315baf890d00c131dce329130da513d37215f6d44f3d07701357f06e.jpg)


# General steps:

1. Create a health check monitor. 

A ping health check monitor causes the FortiGate to ping the real servers every 10 seconds. If one of the servers does not respond within 2 seconds, the FortiGate unit will retry the ping 3 times before assuming that the HTTP server is not responding. 

2. Create a load balance virtual server with three real servers. 

3. Add the load balancing virtual server to a policy as the destination address. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/3bdf20c6a7c8e15f87bfb70fddef487827b73d0c4f6793cd4398331dd12dcd87.jpg)


To see the virtual servers and health check monitors options in the GUI, Load Balance must be selected in Feature Visibility $>$ Additional Features. See Feature visibility on page 3855 on page 1 for details. 

# Configure a load balancing virtual server in the GUI

# To create a health check monitor:

1. Go to Policy & Objects $>$ Health Check. 

2. Click Create New. 

3. Set the following: 

l Name to Ping-mon-1 

l Type to Ping 

l Interval to 10 seconds 

l Timeout to 2 seconds 

l Retry to 3 attempt(s) 

New Health Check Monitor 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/0019538ca1cbaf11b915af7883dc22a95ec47f51a0136ff41dc6fb73bec57910.jpg)


4. Click OK. 

# To create a virtual server:

1. Go to Policy & Objects $>$ Virtual Servers. 

2. Click Create New. 

3. Set the following: 

l Name to Vserver-HTTP-1 

l Type to HTTP 

l Interface to wan1 

l Virtual Server IP to 172.20.120.121 

l Virtual Server Port to 8080 

l Load Balance Method to Round Robin 

l Persistence to HTTP Cookie 

l Health Check to Ping-mon-1 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/c9d2d01d5412c761e5a6b6dacf4b520225e5f5e9155d3cc44bf77fde76483fb1.jpg)


4. In the Real Servers table, click Create New. 

5. Set the following for the first real server: 

l Type to IP 

l IP Address to 10.31.101.30 

l Port to 80 

l Max Connections to 0 

l Mode to Active 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-27/042e74bb-5714-47f3-8799-65552f351863/a4919a93bc7e21d10232ced32dd608b9dfb33003a2eca58e4225af3ff5edfffe.jpg)


6. Click OK. Configure two more real servers with IP addresses 10.31.101.40 and 10.31.101.50, and the same settings as the first real server. 

7. Click OK. 

To create a security policy that includes the load balance virtual server as the destination address: 

1. Go to Policy & Objects $>$ Firewall Policy. 

2. Click Create New. 